"""Running the filter: one Stream per drive, checkpoints of a reference run, scoring candidates on windows
with the GPS-only score (--truth: the position error against the ground truth), and the piecewise online run that follows the library."""
import threading

import numpy as np
import torch

from . import aekf, config as C
from . import data as D

DT = aekf.DTYPE


class Drive:
    """A whole drive on one Stream, split at t_split (train: steps < i_split, test: steps >= i_split)."""

    def __init__(self, data, t_split, device="cuda"):
        self.data = data
        self.S = aekf.Stream(data, device=device)
        self.t = data["t_imu"]
        self.i_split = int(np.searchsorted(self.t, t_split))
        self.theta0 = np.asarray(data["theta0"], dtype=float)
        self.has_vel = {3, 4} <= set(self.S.channels.tolist())
        self.free = np.array([True] * 6 + [self.has_vel])        # log_r_vel is unused without GPS velocity
        span = np.array([C.Q_SPAN] * 4 + [C.R_SPAN] * 3)
        self.lo, self.hi = self.theta0 - span, self.theta0 + span
        self.decide = max(1, int(round(C.DECIDE_S / float(np.median(np.diff(self.t))))))
        self.z_jump = self._z_jump(data)

    def _z_jump(self, data):
        jumps = D.fix_jumps(data)                                     # per fix, from GPS only
        if "drift" in data:                                           # the drift gate (gps_drift)
            jumps = np.maximum(jumps, data["drift"] * np.sqrt(C.DRIFT_TAU / D.nominal_dt(data)))
        zi = self.S.zi
        return torch.as_tensor(np.where(zi >= 0, jumps[np.maximum(zi, 0)], 0.0), dtype=DT, device=self.S.device)

    def add_draws(self, datas):
        """Carry the noise draws datas (same IMU and fix times) on this drive's stream, so the searches of all of
        them can share one batched rollout: their requests name their draw (index into datas)."""
        self.S.add_draws(datas)
        self.z_jumpD = torch.stack([self._z_jump(d) for d in datas])

    def step(self, t):
        return int(np.clip(np.searchsorted(self.t, t), 0, self.S.n - 1))

    def clip(self, theta):
        th = np.clip(np.asarray(theta, dtype=float), self.lo, self.hi)
        th[..., ~self.free] = self.theta0[~self.free]
        return th


def _state(out):
    st = {k: out[k].detach() for k in ("x", "P", "t_last", "p_fix")}
    if "sage" in out:
        st["sage"] = {k: v.detach() for k, v in out["sage"].items()}
    return st


def initial_state(drive):
    S = drive.S
    x, P = S.x0.unsqueeze(0).clone(), S.P0.unsqueeze(0).clone()
    return {"x": x, "P": P, "t_last": S.t[[0]].clone(), "p_fix": x[:, 0:2].clone()}


@torch.no_grad()
def checkpoints(drive, theta, steps):
    """Run theta from the drive's initial state and keep the state at each step of steps. Returns {step: state}."""
    st = initial_state(drive)
    lq, lr = aekf.base_logs(theta, 1, drive.S.device)
    out_states, s = {}, 0
    for target in sorted(set(int(v) for v in steps)):
        if target > s:
            o = aekf.rollout(drive.S, [s], st["x"], st["P"], target - s, lq, lr, gate=C.GATE,
                             t_last0=st["t_last"], p_fix0=st["p_fix"])
            st, s = _state(o), target
        out_states[target] = st
    return out_states


def _truth_sums(out, S, s0, n_steps, lo, hi):
    """C.SCORE_KIND "truth" (--truth): per element the sum of squared horizontal position errors against the ground
    truth (at IMU times) over the steps whose time is in [lo, hi), and their count. lo, hi: (B,) times."""
    idx = torch.as_tensor(np.asarray(s0), device=S.device).long().view(-1, 1) + torch.arange(1, n_steps + 1, device=S.device)
    idx = torch.clamp(idx, max=S.n - 1)
    T = S.t[idx]
    e2 = ((out["pos"][1:].transpose(0, 1)[..., :2] - S.p_true[idx][..., :2]) ** 2).sum(-1)
    H = (T >= lo.view(-1, 1)) & (T < hi.view(-1, 1))
    return torch.where(H, e2, torch.zeros_like(e2)).sum(1).cpu().numpy(), H.sum(1).cpu().numpy().astype(float)


@torch.no_grad()
def score_candidates(drive, thetas, windows, states, jump_max=None, drop=True):
    """GPS-only score of each candidate over every fix in every window, the filter switching to the candidate
    at the window start from the stored state. C.SCORE_KIND "innovation" (default): RMS of |z_k - p_pred_k|
    (horizontal); "delta" (ablation): RMS of the displacement error |(z_k - z_prev) - (p_pred_k - p_post_prev)|,
    the GPS displacement since the last used fix against the filter's predicted displacement.

    windows: list of (s_start, s_end) steps; states: {s_start: state}. jump_max: the jump gate's limit for the
    condition being tuned (None or inf: no jump gate). Returns scores (K,) and failed (K,).
    E|z - p_pred|^2 = E|p_true - p_pred|^2 + sigma_gps^2 for white GPS noise, so within one window the score
    ranks candidates as their prediction error against the truth would, without the truth.
    Simulated dropouts (C.SCORE_DROPOUT and drop=True): the fixes of SCORE_DROP_S seconds from SCORE_DROP_AT s
    into every SCORE_DROP_EVERY s of the window are hidden, so the score also holds the prediction after the filter
    coasted on the IMU (the first fix after each gap). That is what Q decides; one-step predictions alone
    rewarded settings that follow smooth GPS with drifting bias estimates.
    """
    return score_many(drive, [(thetas, windows, states, jump_max, None, drop)])[0]


@torch.no_grad()
def score_many(drive, reqs):
    """score_candidates for several requests (thetas, windows, states, jump_max[, draw[, drop]]) in one batched rollout,
    each with its own windows, states and jump gate, and on a stream with several noise draws
    (Drive.add_draws) its own draw. Returns [(scores, failed)] per request."""
    S = drive.S
    draws = _draws(reqs, 4, lambda r: len(np.atleast_2d(r[0])) * len(r[1]))
    drops = np.concatenate([np.full(len(np.atleast_2d(r[0])) * len(r[1]), r[5] if len(r) > 5 else True) for r in reqs])
    reqs = [(np.atleast_2d(r[0]), r[1], r[2], r[3]) for r in reqs]
    s0 = np.concatenate([[w[0] for w in wins] * len(th) for th, wins, _, _ in reqs])
    n_steps = min(max(w[1] - w[0] for _, wins, _, _ in reqs for w in wins), S.n - 1 - int(s0.max()))
    cat = lambda key: torch.cat([st[w[0]][key].to(S.device) for th, wins, st, _ in reqs for w in wins * len(th)],
                                dim=0)
    th = np.concatenate([np.repeat(t, len(wins), axis=0) for t, wins, _, _ in reqs])
    B = len(th)
    lq, lr = aekf.base_logs(th, B, S.device)
    out = aekf.rollout(S, s0, cat("x"), cat("P"), n_steps, lq, lr, gate=C.GATE, t_last0=cat("t_last"),
                       p_fix0=cat("p_fix"), keep_innov=True, z_drop=drop_mask(drive, s0, n_steps, drops), draw=draws,
                       **_jump_many(drive, [(jm, len(t) * len(wins)) for t, wins, _, jm in reqs], draws is not None))
    t_end = torch.as_tensor(np.concatenate([[S.t[min(w[1], S.n - 1)].item() for w in wins] * len(t)
                                            for t, wins, _, _ in reqs]), dtype=DT, device=S.device)
    if C.SCORE_KIND == "truth":
        sq_all, n_all = _truth_sums(out, S, s0, n_steps, torch.full_like(t_end, -np.inf), t_end)
    elif out["innov_log"]:
        iy, ih = (3, 4) if C.SCORE_KIND == "delta" else (1, 2)
        T = torch.stack([e[0] for e in out["innov_log"]])
        Y = torch.stack([e[iy] for e in out["innov_log"]])
        H = torch.stack([e[ih] for e in out["innov_log"]]) & (T < t_end.view(1, -1))
        sq_all = torch.where(H, Y * Y, torch.zeros_like(Y)).sum(0).cpu().numpy()
        n_all = H.sum(0).cpu().numpy().astype(float)
    else:
        sq_all = n_all = None
    failed_all = out["failed"].cpu().numpy()
    res, i = [], 0
    for t, wins, _, _ in reqs:
        K, M = len(t), len(wins)
        sl = slice(i, i + K * M)
        i += K * M
        if sq_all is None:
            score = np.full(K, np.nan)
        else:
            score = np.sqrt(sq_all[sl].reshape(K, M).sum(1) / np.maximum(n_all[sl].reshape(K, M).sum(1), 1))
        failed = failed_all[sl].reshape(K, M).any(1) | ~np.isfinite(score)
        res.append((np.where(failed, np.inf, score), failed))
    return res


@torch.no_grad()
def slow_score_candidates(drive, thetas, windows, states, jump_max=None, s_max=None):
    """The GPS-only coasting score shown to the LLM. From each window's start the filter runs SLOW_ON_S with GPS, then
    SLOW_GAP_S with every fix hidden (IMU, plus the motion model on ground vehicles), and is scored by the RMS of
    |z - p_pred| over the fixes of the next SLOW_EVAL_S: how far it drifted while coasting. Windows whose horizon
    would pass s_max (the training part's end) are left out. Returns scores (K,), or None if no window fits."""
    return slow_many(drive, [(thetas, windows, states, jump_max, s_max)])[0]


@torch.no_grad()
def slow_many(drive, reqs):
    """slow_score_candidates for several requests (thetas, windows, states, jump_max, s_max[, draw]) in one
    batched rollout. Returns [scores or None] per request."""
    S = drive.S
    t_gap0, t_gap1 = C.SLOW_ON_S, C.SLOW_ON_S + C.SLOW_GAP_S
    # at least 3 fixes after the coast: at the rig's 0.5 Hz, SLOW_EVAL_S = 2 s held 0 or 1 fix
    horizon = t_gap1 + max(C.SLOW_EVAL_S, 3.0 * D.nominal_dt(drive.data))
    parts = []                                         # (thetas, starts, states, jump_max) or None per request
    for r in reqs:
        thetas, windows, states, jump_max, s_max = r[:5]
        s_max = S.n - 1 if s_max is None else s_max
        starts = [w[0] for w in windows if drive.step(float(S.t[w[0]]) + horizon) < s_max]
        parts.append((np.atleast_2d(thetas), starts, states, jump_max) if starts else None)
    live = [q for q in parts if q is not None]
    sized = {id(r): len(q[0]) * len(q[1]) for r, q in zip(reqs, parts) if q is not None}
    draws = _draws([r for r in reqs if id(r) in sized], 5, lambda r: sized[id(r)])
    if not live:
        return [None] * len(reqs)
    n_steps = max(drive.step(float(S.t[s]) + horizon) - s for _, starts, _, _ in live for s in starts)
    s0 = np.concatenate([starts * len(th) for th, starts, _, _ in live])
    cat = lambda key: torch.cat([st[s][key].to(S.device) for th, starts, st, _ in live for s in starts * len(th)],
                                dim=0)
    th = np.concatenate([np.repeat(t, len(starts), axis=0) for t, starts, _, _ in live])
    lq, lr = aekf.base_logs(th, len(th), S.device)
    s0t = torch.as_tensor(s0, device=S.device).long().view(-1, 1)
    idx = torch.clamp(s0t + torch.arange(n_steps, device=S.device).view(1, -1), max=S.n - 2)
    since = S.t[idx + 1] - S.t[s0t]                    # step i's fixes arrive by t[s0 + i + 1]
    drop = (since >= t_gap0) & (since < t_gap1)
    out = aekf.rollout(S, s0, cat("x"), cat("P"), n_steps, lq, lr, gate=C.GATE, t_last0=cat("t_last"),
                       p_fix0=cat("p_fix"), keep_innov=True, z_drop=drop, draw=draws,
                       **_jump_many(drive, [(jm, len(t) * len(st)) for t, st, _, jm in live], draws is not None))
    if not out["innov_log"]:
        return [None] * len(reqs)
    t0 = S.t[s0t.view(-1)].view(1, -1)
    if C.SCORE_KIND == "truth":                        # the same eval interval, all IMU steps, against the truth
        sq_all, n_all = _truth_sums(out, S, s0, n_steps, t0.view(-1) + t_gap1, t0.view(-1) + horizon)
    else:
        T = torch.stack([e[0] for e in out["innov_log"]])
        Y = torch.stack([e[1] for e in out["innov_log"]])
        H = torch.stack([e[2] for e in out["innov_log"]]) & (T - t0 >= t_gap1) & (T - t0 < horizon)
        sq_all = torch.where(H, Y * Y, torch.zeros_like(Y)).sum(0).cpu().numpy()
        n_all = H.sum(0).cpu().numpy().astype(float)
    failed_all = out["failed"].cpu().numpy()
    res, i = [], 0
    for q in parts:
        if q is None:
            res.append(None)
            continue
        K, M = len(q[0]), len(q[1])
        sl = slice(i, i + K * M)
        i += K * M
        n = n_all[sl].reshape(K, M).sum(1)
        score = np.sqrt(sq_all[sl].reshape(K, M).sum(1) / np.maximum(n, 1))
        failed = failed_all[sl].reshape(K, M).any(1) | (n == 0)
        res.append(np.where(failed, np.inf, score))
    return res


def drop_mask(drive, s0, n_steps, on=None):
    """The score's simulated GPS dropouts (B x n_steps, True = hide the fixes of that step), None when off.
    on (B,): which elements get them (default all)."""
    if not C.SCORE_DROPOUT or (on is not None and not np.any(on)):
        return None
    S = drive.S
    s0 = torch.as_tensor(np.asarray(s0), device=S.device).long().view(-1, 1)
    idx = torch.clamp(s0 + torch.arange(n_steps, device=S.device).view(1, -1), max=S.n - 2)
    phase = torch.remainder(S.t[idx + 1] - S.t[s0], C.SCORE_DROP_EVERY)   # step i's fixes arrive by t[s0+i+1]
    mask = (phase >= C.SCORE_DROP_AT) & (phase < C.SCORE_DROP_AT + C.SCORE_DROP_S)
    return mask if on is None else mask & torch.as_tensor(np.asarray(on, dtype=bool), device=S.device).view(-1, 1)


def _jump_args(drive, jump_max, B):
    if jump_max is None or not np.isfinite(jump_max):
        return {}
    return {"z_jump": drive.z_jump, "jump_max": torch.full((B,), float(jump_max), dtype=DT, device=drive.S.device)}


def _jump_many(drive, parts, multi=False):
    """_jump_args for a batch made of parts [(jump_max, n_elements)]; inf where a part has no jump gate. multi:
    the batch spans noise draws (Drive.add_draws), so each draw's own jumps."""
    lims = [float(jm) if jm is not None else np.inf for jm, _ in parts]
    if not np.isfinite(lims).any():
        return {}
    vals = np.concatenate([np.full(n, v) for v, (_, n) in zip(lims, parts)])
    return {"z_jump": drive.z_jumpD if multi else drive.z_jump,
            "jump_max": torch.as_tensor(vals, dtype=DT, device=drive.S.device)}


def _draws(reqs, i, size):
    """Per-element noise draws of a batch whose requests may carry a draw at position i (None: single draw)."""
    if not any(len(r) > i and r[i] is not None for r in reqs):
        return None
    return np.concatenate([np.full(size(r), r[i] if len(r) > i and r[i] is not None else 0) for r in reqs])


class Lockstep:
    """Runs several searches, each in its own thread, and scores whatever they ask for in one batched rollout:
    once every live search waits for a score, their requests go out together. On the GPU a rollout's time
    hardly grows with the batch (8.6 s for 48 or 384 filters over 30 s of car C, 11.6 s for 1536; the CPU:
    3.0, 7.9, 22 s), so N searches in lockstep cost about as much as one. Use fast / slow as the search's
    scorers (signatures of score_candidates / slow_score_candidates; their drive argument is ignored). With a
    drive that carries several noise draws (Drive.add_draws), view(d) gives draw d's scorers, so the searches
    of every draw share each rollout too (as paper 1 ran its seeds side by side: ~1,000 filters per pass)."""

    def __init__(self, drive):
        self.drive, self.cv = drive, threading.Condition()
        self.pending, self.results, self.live = {}, {}, 0

    def fast(self, drive, thetas, windows, states, jump_max=None, draw=None, drop=True):
        return self._ask("fast", (thetas, windows, states, jump_max, draw, drop))

    def slow(self, drive, thetas, windows, states, jump_max=None, s_max=None, draw=None):
        return self._ask("slow", (thetas, windows, states, jump_max, s_max, draw))

    def view(self, draw):
        """fast / slow for noise draw `draw` of the drive (an object a search takes as its batch)."""
        ls = self

        class View:
            fast = staticmethod(lambda drive, *a, **k: ls.fast(drive, *a, draw=draw, **k))
            slow = staticmethod(lambda drive, *a, **k: ls.slow(drive, *a, draw=draw, **k))
        return View()

    def _ask(self, kind, req):
        with self.cv:
            ticket = object()
            self.pending[ticket] = (kind, req)
            self._flush()
            while ticket not in self.results:
                self.cv.wait()
            out = self.results.pop(ticket)
        if isinstance(out, BaseException):
            raise out
        return out

    def _flush(self):
        """With the lock held: score the pending requests once every live search has one in."""
        if not self.pending or len(self.pending) < self.live:
            return
        batch, self.pending = self.pending, {}
        for kind, fn in (("fast", score_many), ("slow", slow_many)):
            items = [(t, r) for t, (k, r) in batch.items() if k == kind]
            if not items:
                continue
            try:
                outs = fn(self.drive, [r for _, r in items])
            except Exception as e:                     # every waiting search gets the error, none hangs
                outs = [e] * len(items)
            for (t, _), o in zip(items, outs):
                self.results[t] = o
        self.cv.notify_all()

    def run(self, jobs):
        """Run the callables jobs in lockstep; returns their results in order (re-raises the first error)."""
        out, errs = [None] * len(jobs), []

        def work(i, f):
            try:
                out[i] = f()
            except BaseException as e:
                errs.append(e)
            finally:
                with self.cv:
                    self.live -= 1
                    self._flush()

        self.live = len(jobs)
        threads = [threading.Thread(target=work, args=(i, f), daemon=True) for i, f in enumerate(jobs)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        if errs:
            raise errs[0]
        return out


class PiecewisePolicy:
    """Q/R in force at each decision, from a per-decision theta table (n_dec x B x 7), and the jump gate's
    limit from jump_table (n_dec x B)."""

    def __init__(self, table, base, jump_table=None):
        self.table, self.base, self.k = table, base, 0
        self.jump_table, self.jump_max = jump_table, None

    def __call__(self):
        k = min(self.k, len(self.table) - 1)
        th = self.table[k]
        self.k += 1
        if self.jump_table is not None:
            self.jump_max = self.jump_table[k]
        d = th - self.base
        return d[:, :4], d[:, 4:7]


def active_labels(labels, hold_decisions):
    """The condition the library follows: a noisier condition, outage and recovery switch at once; a cleaner
    noise condition only after it held hold_decisions decisions."""
    sev = {s: i for i, s in enumerate(C.SEVERITY)}
    out, cur, cand, n = [], labels[0], labels[0], 0
    for lab in labels:
        if lab in ("outage", "recovery"):
            cur, cand, n = lab, lab, 0
        elif lab != cur:
            n = n + 1 if lab == cand else 1
            cand = lab
            noisier = cur in sev and sev[lab] > sev[cur]
            if noisier or n >= hold_decisions or cur in ("outage", "recovery"):
                cur, n = lab, 0
        else:
            n = 0
        out.append(cur)
    return out


def lookup(library, label, theta0):
    """The library's entry for label, a noisy-GPS entry with R raised to at least its own noise estimate
    (data.r_floor of its sigma_h). A noise condition without one takes the nearest cleaner entry with its R
    raised to at least THETA0's and to the condition's lower bin edge: an unseen noisier condition never trusts
    GPS more than a cleaner one or the default. Else the nearest noisier entry. Anything else takes nominal,
    else THETA0."""
    if label in library:
        th, sig = library[label]["theta"], library[label].get("sigma_h", np.nan)
        if label in C.SEVERITY[1:] and np.isfinite(sig) and sig > 0:
            th = np.array(th, dtype=float)
            th[4:6] = np.maximum(th[4:6], D.r_floor(sig))
        return th, label
    if label in C.SEVERITY:
        i = C.SEVERITY.index(label)
        for j in range(i - 1, -1, -1):
            if C.SEVERITY[j] in library:
                th = np.array(library[C.SEVERITY[j]]["theta"], dtype=float)
                th[4:7] = np.maximum(th[4:7], theta0[4:7])
                th[4:6] = np.maximum(th[4:6], D.r_floor(C.NOISE_BINS[i - 1][1]))
                return th, C.SEVERITY[j] + " (R >= THETA0)"
        for j in range(i + 1, len(C.SEVERITY)):
            if C.SEVERITY[j] in library:
                return library[C.SEVERITY[j]]["theta"], C.SEVERITY[j]
    if "nominal" in library:
        return library["nominal"]["theta"], "nominal"
    return theta0, "theta0"


def instant_theta(drive, library, label, sigma_h):
    """The online update's instant entry for an unseen noise condition: the fallback setting with the
    GPS variances raised to at least data.r_floor(sigma_h)."""
    th = np.array(lookup(library, label, drive.theta0)[0], dtype=float)
    if np.isfinite(sigma_h) and sigma_h > 0:
        th[4:6] = np.maximum(th[4:6], D.r_floor(sigma_h))
    return drive.clip(th)


def apply_instant(drive, tab, active, stats, library, k_from, k_to):
    """tab with the instant entry at every decision of [k_from, k_to) whose noise condition has no library
    entry yet; its sigma_h is the latest estimate, within the current run of that condition, of the slow
    window's and the trigger's estimates (causal): the latest one, since the running maximum of a noisy estimate
    overshoots (at 0.5 Hz the car moves ~20 m between fixes and inflates single estimates)."""
    tab = tab.copy()
    sig = np.fmax(stats["sigma_h"], stats.get("sigma_fast", np.full(len(active), np.nan)))
    sig_now, prev = np.nan, None
    k0 = k_from
    while k0 > 0 and active[k0 - 1] == active[k_from]:      # the run may have started before k_from
        k0 -= 1
    for k in range(k0, k_to):
        lab = active[k]
        if lab != prev:
            sig_now, prev = np.nan, lab
        if np.isfinite(sig[k]):
            sig_now = sig[k]
        if k >= k_from and lab in C.SEVERITY and lab not in library:
            tab[k] = instant_theta(drive, library, lab, sig_now)
    return tab


def tables_for(drive, active, library, n_dec):
    """The setting in force at each decision (n_dec x 7) and the entry used, following the active condition;
    THETA0 while the library is empty."""
    if not library:
        return np.repeat(drive.theta0[None], n_dec, 0), ["theta0"] * n_dec
    th, used = [], []
    for k in range(n_dec):
        t, lab = lookup(library, active[k], drive.theta0)
        th.append(t)
        used.append(lab)
    return np.array(th), used


def jumps_for(active):
    """The jump gate's limit at each decision, from the condition the library follows."""
    return np.array([D.jump_limit(lab) for lab in active])


@torch.no_grad()
def gps_drift(drive):
    """Each fix's horizontal distance (m) from the drift gate's reference filter (C.DRIFT_R), run from the drive
    start; 0 for a fix it never saw or once it failed."""
    th = np.array(drive.theta0)
    th[4:6] += C.DRIFT_R
    st = initial_state(drive)
    out = aekf.rollout(drive.S, [0], st["x"], st["P"], drive.S.n - 1, *aekf.base_logs(th, 1, drive.S.device),
                       gate="innovation", t_last0=st["t_last"], keep_innov=True)
    d = np.zeros(len(drive.data["t_gps"]))
    d[drive.S.zi[drive.S.zi >= 0]] = [float(e[1]) if bool(e[2]) else 0.0 for e in out["innov_log"]]
    return d


def cat_states(states):
    """One batched state from a list of single states."""
    return {k: torch.cat([s[k] for s in states], dim=0) for k in states[0]}


@torch.no_grad()
def run_test(drive, start, tables, s_from=None, s_to=None, keep=True, jumps=None, gate=C.GATE, sage_b=None):
    """One rollout over [s_from, s_to) for B filters, each following its own per-decision theta table
    (B x n_dec x 7) and, with jumps (B x n_dec, inf = off), its jump gate limit; gate=None fuses every fix (no
    distance gate either: the default EKF); sage_b: Sage-Husa adaptive R (aekf.rollout), its state
    continued from start["sage"]. Returns positions (n+1, B, 3),
    the Q/R in force, the end state and the NIS log."""
    S = drive.S
    s_from = drive.i_split if s_from is None else s_from
    s_to = S.n - 1 if s_to is None else s_to
    tables = np.asarray(tables)
    B = tables.shape[0]
    base = np.repeat(drive.theta0[None], B, 0)
    tb = torch.as_tensor(np.transpose(tables, (1, 0, 2)), dtype=DT, device=S.device)
    jt = None
    if jumps is not None:
        jt = torch.as_tensor(np.transpose(np.asarray(jumps, dtype=float)), dtype=DT, device=S.device)
    pol = PiecewisePolicy(tb, torch.as_tensor(base, dtype=DT, device=S.device), jt)
    lq, lr = aekf.base_logs(base, B, S.device)
    rep = lambda v: v.expand(B, *v.shape[1:]).clone() if v.shape[0] == 1 else v
    out = aekf.rollout(S, [s_from] * B, rep(start["x"]), rep(start["P"]), s_to - s_from, lq, lr, policy=pol,
                       gate=gate, decide_every=drive.decide, t_last0=rep(start["t_last"]),
                       p_fix0=rep(start["p_fix"]), keep_nis=keep, z_jump=drive.z_jump if jt is not None else None,
                       sage_b=sage_b, sage0=start.get("sage") and {k: rep(v) for k, v in start["sage"].items()})
    return out
