"""One dataset end to end: build the libraries on the training part, run every method on the test part,
score against ground truth (only here), write results/main/seed_<s>/<dataset>/."""
import json
import time

import numpy as np
import pandas as pd
import torch

from . import build, config as C, data as D, runner, runs


DETECTOR_R = "Detector R (no tuning)"
UNTUNED = "Suite (no tuning)"
SAGE_HUSA = "Sage-Husa (adaptive R)"
RAW_GPS = "last fix held until the next"           # how the Raw GPS row is scored (metrics), stamped in run.json
RAW_FIX_ERROR = "Raw GPS (fix error)"              # the scoring before 2026-12-30, kept as its own row (metrics)
RAW_GAP_FIXES = 3                                  # a gap: more than this many nominal fix intervals without a fix
SAGE_HUSA_B = 0.98                                 # forgetting factor of the classical adaptive-R filter [3]


def _jsonable(v):
    if isinstance(v, dict):
        return {k: _jsonable(x) for k, x in v.items()}
    if isinstance(v, (list, tuple)):
        return [_jsonable(x) for x in v]
    if isinstance(v, np.ndarray):
        return v.tolist()
    if isinstance(v, (np.floating, np.integer)):
        return v.item()
    return v


def self_update_run(drive, start, labels, stats, library0, proposer_name, nominal_sig, n_dec, log,
                    rounds=C.UPDATE_ROUNDS, K=C.UPDATE_K):
    """The library follows the detected condition. A noise condition it has no entry for gets an instant entry
    at once (R from the detector's noise estimate, runner.apply_instant); once it (or a
    recovery) has lasted UPDATE_S, a search on those UPDATE_S seconds from this run's own state at their start,
    scored on GPS only (R only), replaces it. The window is then
    filtered again with the new entry from that same state, so the entry is used from the state it was scored
    from; the positions already output for the window are kept (causal). Outages get no entry (no fixes)."""
    library = {k: dict(v) for k, v in library0.items()}
    need = lambda lab: int(round((C.UPDATE_RECOVERY_S if lab == "recovery" else C.UPDATE_S) / C.DECIDE_S))
    s_of = lambda k: drive.i_split + k * drive.decide
    # triggers depend only on the labels and on which entries exist, so they are known in advance
    triggers, have, run_lab, run_n = [], set(library), None, 0
    for k, lab in enumerate(labels):
        run_n = run_n + 1 if lab == run_lab else 1
        run_lab = lab
        n_need = need(lab)
        if lab not in have and lab != "outage" and run_n == n_need:
            triggers.append((k - n_need + 1, k, lab))
            have.add(lab)
    pos, qr, nis, used_all, events = [], [], [], [], []
    state, k_from = start, 0
    bounds = sorted({b for kw, kt, _ in triggers for b in (kw, kt)} | {n_dec})
    pending = {kt: (kw, lab) for kw, kt, lab in triggers}
    applies = {}                                       # decision -> [(kw, lab, entry)] that take effect there
    saved = {}
    while bounds:
        k_to = bounds.pop(0)
        if k_to > k_from:
            tab, used = runner.tables_for(drive, labels, library, n_dec)
            tab = runner.apply_instant(drive, tab, labels, stats, library, k_from, k_to)
            s_to = min(s_of(k_to), drive.S.n - 1)
            out = runner.run_test(drive, state, tab[None, k_from:k_to], s_from=s_of(k_from), s_to=s_to,
                                  jumps=runner.jumps_for(labels)[None, k_from:k_to])
            pos.append(out["pos"][1:] if pos else out["pos"])
            qr.append(out["qr"][0])
            nis += out["nis_log"]
            used_all += used[k_from:k_to]
            state = runner._state(out)
            k_from = k_to
        saved[k_to] = state
        if k_to in pending:
            kw, lab = pending[k_to]
            win_s = [(drive.t[s_of(kw)], drive.t[s_of(k_to)])]
            sig = float(np.nanmedian(stats["sigma_h"][kw:k_to + 1]))
            info = build.prompt_info(drive, lab, sig, nominal_sig, win_s, library)
            in_force = np.asarray(runner.lookup(library, lab, drive.theta0)[0], dtype=float)
            if lab in C.SEVERITY:                           # the instant entry in force at the trigger
                in_force = runner.apply_instant(drive, np.repeat(in_force[None], n_dec, 0), labels, stats,
                                                library, k_to - 1, k_to)[k_to - 1]
            free_r = drive.free & np.array([False] * 4 + [True] * 3)      # Q stays at the setting in force
            # R stays within UPDATE_R_SPAN decades of the setting in force (the instant R from the detector's
            # noise estimate): 20 s of noisy fixes cannot tell IMU drift from GPS noise, and unbounded the
            # search turned GPS off (R at +3) and the filter coasted on for the rest of the condition. For a
            # noise condition R may rise at most UPDATE_R_UP above the instant R (the measured noise): the
            # GPS-only score on a short window favours a larger R, which then lingers past the condition
            # while the detector catches up (home, 0.5 Hz: 10 fixes per window). With motion updates (NHC /
            # ZUPT) the filter coasts well and a larger R pays off, so it may rise UPDATE_R_UP_MOTION
            coasts = drive.S.motion and drive.S.motion_updates
            up = (C.UPDATE_R_UP_MOTION if coasts else C.UPDATE_R_UP) if lab in C.SEVERITY else C.UPDATE_R_SPAN
            lo, hi = info["lo"].copy(), drive.hi.copy()
            lo[4:] = np.maximum(lo[4:], in_force[4:] - C.UPDATE_R_SPAN)
            hi[4:] = np.maximum(np.minimum(hi[4:], in_force[4:] + up), lo[4:])
            info.update(free=free_r, theta0=in_force, lo=lo, hi=hi,
                        clip=lambda th, f=free_r, b=in_force, lo=lo, hi=hi:
                        drive.clip(np.clip(np.where(f, th, b), lo, hi)))
            seeds = [in_force, drive.theta0] + [v["theta"] for v in library.values()]
            log(f"  online {proposer_name}: new condition '{lab}' at t = {win_s[0][1]:.0f} s")
            entry = build.search(drive, win_s, {s_of(kw): saved[kw]}, proposer_name, rounds, K, seeds, info, log)
            entry["online_at_s"] = win_s[0][1]
            # the entry takes effect once its search has run (its measured compute time on this
            # machine, the LLM's included); until then the instant entry stays in force
            delay = int(np.ceil(entry["seconds"] / C.DECIDE_S))
            k_apply = min(k_to + delay, n_dec)
            applies.setdefault(k_apply, []).append((kw, lab, entry))
            if k_apply > k_to and k_apply not in bounds:
                bounds = sorted(bounds + [k_apply])
            events.append({"label": lab, "t_s": win_s[0][1], "score": entry["score"],
                           "theta": entry["theta"].tolist(), "in_force": in_force.tolist(),
                           "search_s": entry["seconds"], "applied_t_s": float(drive.t[min(s_of(k_apply), drive.S.n - 1)])})
        for kw, lab, entry in applies.pop(k_to, []):
            library[lab] = entry
            if k_to < n_dec:                            # re-filter from the window start (outputs stay)
                tab, _ = runner.tables_for(drive, labels, library, n_dec)
                tab = runner.apply_instant(drive, tab, labels, stats, library, kw, k_to)
                out = runner.run_test(drive, saved[kw], tab[None, kw:k_to], s_from=s_of(kw),
                                      s_to=min(s_of(k_to), drive.S.n - 1), keep=False,
                                      jumps=runner.jumps_for(labels)[None, kw:k_to])
                state = runner._state(out)
                saved[k_to] = state
    return {"pos": torch.cat(pos).cpu().numpy()[:, 0], "qr": torch.cat(qr).cpu().numpy(), "nis": nis,
            "used": used_all, "events": events, "library": library}


def default_ekf(drive, sage_b=None):
    """The default EKF of [1]: THETA0 for the whole drive, run from the drive start to its end with every fix
    fused (no distance gate, no jump gate, no other part of the system). Returns its positions over the training
    part and its rollout over the test part (positions, NIS log), continued from its own state at the split.
    sage_b: the same filter with Sage-Husa adaptive R (the baseline of [3]), its R estimate carried over the split."""
    th = drive.theta0[None, None]
    n_tr = (drive.i_split + drive.decide - 1) // drive.decide
    n_dec = (drive.S.n - 1 - drive.i_split + drive.decide - 1) // drive.decide
    o = runner.run_test(drive, runner.initial_state(drive), np.repeat(th, n_tr, 1), s_from=0, s_to=drive.i_split,
                        keep=False, gate=None, sage_b=sage_b)
    pos_tr = o["pos"].cpu().numpy()[:, 0]
    return pos_tr, runner.run_test(drive, runner._state(o), np.repeat(th, n_dec, 1), gate=None, sage_b=sage_b)


def sage_husa(drive, sections):
    """The Sage-Husa baseline's metrics row and its positions over the test part."""
    _, out = default_ekf(drive, SAGE_HUSA_B)
    nis = nis_over_dof(drive, out["nis_log"])
    pos = out["pos"].cpu().numpy()[:, 0]
    m, _, _ = metrics(drive, sections, pos, None if nis is None else nis[0])
    return {"method": SAGE_HUSA, **m, "switches": 0}, pos


def refresh_baselines(out_dir, dataset, seed, device="cpu", log=print):
    """Bring a finished run's baselines up to date without running the tuners again: add the Sage-Husa row and
    trace if the run predates it, and rescore the two raw GPS rows (RAW_GPS, RAW_FIX_ERROR) if run.json is not
    stamped with RAW_GPS. Returns False if nothing changed."""
    met = pd.read_csv(out_dir / "metrics.csv")
    rj = json.loads((out_dir / "run.json").read_text())
    need_sh, need_raw = not (met.method == SAGE_HUSA).any(), rj.get("raw_gps") != RAW_GPS
    if not (need_sh or need_raw):
        return False
    C.SEED = seed
    data, sections = D.load(D.draw_of(dataset, seed))
    drive = runner.Drive(data, D.t_split(sections, data), device=device)
    if need_raw:
        rows = pd.DataFrame([{"dataset": dataset, **r, "rmse_moderate_5m": raw_5m(drive, sections, r["method"])}
                             for r in raw_rows(drive, sections)])
        met = pd.concat([rows, met[~met.method.isin(rows.method)]], ignore_index=True)[met.columns]
        log(f"  {dataset} draw {seed}: raw GPS rescored, {RAW_GPS} (all {rows.rmse_all[0]:.3g} m)")
    if need_sh:
        row, pos = sage_husa(drive, sections)
        i = int(np.flatnonzero(met.method == "Baseline THETA0")[0]) + 1 if (met.method == "Baseline THETA0").any() else len(met)
        met = pd.concat([met.iloc[:i], pd.DataFrame([{"dataset": dataset, **row}]), met.iloc[i:]], ignore_index=True)
        with np.load(out_dir / "traces.npz") as z:
            tr = dict(z)
        tr[SAGE_HUSA] = pos[::_every(drive)]
        np.savez_compressed(out_dir / "traces.npz", **tr)
        log(f"  {dataset} draw {seed}: Sage-Husa added (15 m {row['rmse_heavy_15m']:.3g} m)")
    met.to_csv(out_dir / "metrics.csv", index=False)
    (out_dir / "run.json").write_text(json.dumps({**rj, "raw_gps": RAW_GPS}, indent=1))
    return True


def nis_over_dof(drive, nis_log):
    """Mean NIS / dof of the used updates, per batch element."""
    if not nis_log:
        return None
    N = torch.stack([n for _, n, _ in nis_log])
    U = torch.stack([u for _, _, u in nis_log]).to(N.dtype)
    return ((N * U).sum(0) / U.sum(0).clamp(min=1) / drive.S.m).cpu().numpy()


def _rmse(e):
    """RMSE of the errors e; NaN when there are none, inf when the filter diverged (a non-finite position)."""
    return np.nan if not len(e) else np.inf if not np.isfinite(e).all() else float(np.sqrt(np.mean(e ** 2)))


def metrics(drive, sections, pos, nis=None, raw=None):
    """Horizontal RMSE on the test part, overall and per part, against the ground truth. raw: score the fixes
    instead of pos, as "Raw GPS" (each fix held in place until the next one, as a receiver shows it) or as
    RAW_FIX_ERROR (the latest fix's own error between fixes, so the way travelled since it is not charged;
    held only through a gap)."""
    d = drive.data
    t_split = drive.t[drive.i_split]
    tt, pt = d["t_true"], d["p_true"]
    if raw:                                            # at every truth sample of the test part, as the filters
        tg, pg = d["t_gps"], d["p_gps"]
        m = (tt >= t_split) & (tt <= drive.t[-1]) & (tt >= tg[0])
        terr = tt[m]
        i = np.searchsorted(tg, terr, side="right") - 1
        nxt = np.r_[tg[1:], np.inf][i]
        in_gap = (nxt - tg[i] > RAW_GAP_FIXES * D.nominal_dt(d)) & (terr - tg[i] > RAW_GAP_FIXES * D.nominal_dt(d))
        if raw != RAW_FIX_ERROR:
            in_gap[:] = True
        fix_err = pg - np.column_stack([np.interp(tg, tt, pt[:, k]) for k in range(3)])
        err = np.where(in_gap[:, None], pg[i] - pt[m], fix_err[i])
    else:
        t = drive.t[drive.i_split:drive.i_split + len(pos)]
        m = (tt >= t[0]) & (tt <= t[-1])
        terr = tt[m]
        est = np.column_stack([np.interp(terr, t, pos[:, i]) for i in range(3)])
        err = est - pt[m]
    eh = np.hypot(err[:, 0], err[:, 1])
    none = np.zeros(len(terr), bool)
    if not sections:                                   # real GPS only: no 15 m, outage or recovery part
        parts = {"all": ~none, "heavy_15m": none, "outage": none, "recovery_30s": none, "outside": ~none}
        out = {f"rmse_{k}": _rmse(eh[v]) for k, v in parts.items()}
        if nis is not None:
            out["nis_over_dof"] = float(nis)
        return out, terr, eh
    heavy, outage = sections[1], sections[2]
    # the outage lasts until the first fix after the section (the filter coasts until then); recovery is the
    # RECOVERY_S from that fix, so it measures how the filter pulls back, not the drift carried into it
    after = d["t_gps"][d["t_gps"] >= outage["t_end_s"]]
    t_back = float(after[0]) if len(after) else float(outage["t_end_s"])
    parts = {"all": np.ones(len(terr), bool),
             "heavy_15m": (terr >= heavy["t_start_s"]) & (terr < heavy["t_end_s"]),
             "outage": (terr >= outage["t_start_s"]) & (terr < t_back),
             "recovery_30s": (terr >= t_back) & (terr < t_back + C.RECOVERY_S)}
    parts["outside"] = ~(parts["heavy_15m"] | parts["outage"] | parts["recovery_30s"])
    out = {f"rmse_{k}": _rmse(eh[v]) for k, v in parts.items()}
    if nis is not None:
        out["nis_over_dof"] = float(nis)
    return out, terr, eh


def raw_rows(drive, sections):
    """The two raw GPS rows of metrics.csv, without their 5 m section (raw_5m)."""
    return [{"method": k, **metrics(drive, sections, None, raw=k)[0]} for k in ("Raw GPS", RAW_FIX_ERROR)]


def raw_5m(drive, sections, raw):
    """Horizontal RMSE of raw GPS in the 5 m section (training part): at every truth sample with the last fix held
    ("Raw GPS"), or at the fixes only (RAW_FIX_ERROR)."""
    if not sections:
        return np.nan
    d, s5 = drive.data, sections[C.SPLIT_AFTER_SECTION]
    tt, pt, tg = d["t_true"], d["p_true"], d["t_gps"]
    if raw != RAW_FIX_ERROR:
        m = (tt >= s5["t_start_s"]) & (tt < s5["t_end_s"]) & (tt >= tg[0])
        err = (d["p_gps"][np.searchsorted(tg, tt[m], side="right") - 1] - pt[m])[:, :2]
        return _rmse(np.hypot(err[:, 0], err[:, 1]))
    m = (tg >= s5["t_start_s"]) & (tg < s5["t_end_s"]) & (tg >= tt[0]) & (tg <= tt[-1])
    err = d["p_gps"][m][:, :2] - np.column_stack([np.interp(tg[m], tt, pt[:, i]) for i in range(2)])
    return float(np.sqrt(np.mean(np.sum(err ** 2, axis=1)))) if m.any() else np.nan


def train_metrics(drive, sections, pos):
    """Horizontal RMSE over the training part (the initialization period): overall, in its 5 m section,
    in the first 10 s of that section and outside it."""
    d = drive.data
    t = drive.t[:len(pos)]
    tt, pt = d["t_true"], d["p_true"]
    m = (tt >= t[0]) & (tt <= t[-1])
    terr = tt[m]
    est = np.column_stack([np.interp(terr, t, pos[:, i]) for i in range(2)])
    eh = np.hypot(*(est - pt[m][:, :2]).T)
    s5 = sections[C.SPLIT_AFTER_SECTION] if sections else {"t_start_s": np.inf, "t_end_s": np.inf}
    in5 = (terr >= s5["t_start_s"]) & (terr < s5["t_end_s"])
    parts = {"all": np.ones(len(terr), bool), "moderate_5m": in5,
             "moderate_5m_first10s": in5 & (terr < s5["t_start_s"] + 10.0), "outside": ~in5}
    return {f"train_rmse_{k}": _rmse(eh[v]) for k, v in parts.items()}


def _every(drive):
    return max(1, int(round(1.0 / (C.TRACE_HZ * float(np.median(np.diff(drive.t)))))))


def _merge_old(out_dir, builders, df, df_init, traces, init_traces):
    """A run with other builders already in out_dir (e.g. GWO and BO first, then the LLM): keep their rows and
    traces, the ones this run made (its builders and the shared methods, recomputed identically) win."""
    r = runs.run_json(out_dir)
    if r is None:
        return list(builders), df, df_init, traces, init_traces
    old = [b for b in r.get("builders", []) if b not in builders]
    if not old:
        return list(builders), df, df_init, traces, init_traces
    keep = lambda new, path: pd.concat([pd.read_csv(path).loc[lambda d: ~d.method.isin(new.method)], new],
                                       ignore_index=True)
    df, df_init = keep(df, out_dir / "metrics.csv"), keep(df_init, out_dir / "init.csv")
    for name, new in (("traces.npz", traces), ("init_traces.npz", init_traces)):
        f = out_dir / name
        if f.exists():
            with np.load(f) as z:
                for k in z.files:
                    new.setdefault(k, z[k])
    return old + list(builders), df, df_init, traces, init_traces


def saved_refs(out_dir, draw):
    """The default EKF's and Sage-Husa's rows and traces from a finished run of the same design, seed and draw in
    out_dir (e.g. GWO and BO's, before the LLM's run): no tuner touches them, so they need no second run. None if
    anything is missing."""
    r = runs.run_json(out_dir)
    files = [out_dir / f for f in ("init.csv", "traces.npz", "init_traces.npz")]
    if r is None or r.get("draw") != draw or r.get("seed") != C.SEED or not all(f.exists() for f in files):
        return None
    read = lambda f: pd.read_csv(f, float_precision="round_trip").drop(columns="dataset").set_index("method", drop=False)
    met, init = read(out_dir / "metrics.csv"), read(files[0])
    names = ("Baseline THETA0", SAGE_HUSA)
    with np.load(files[1]) as z, np.load(files[2]) as zi:
        if not (set(names) <= set(met.index) and set(names) <= set(z.files) and "THETA0" in init.index
                and "THETA0" in zi.files):
            return None
        m5 = float(met.loc[names[0], "rmse_moderate_5m"])
        met = met.drop(columns="rmse_moderate_5m")
        return {"rows": [met.loc[n].dropna().to_dict() for n in names], "m5": m5,
                "init_row": init.loc["THETA0"].dropna().to_dict(),
                "traces": {n: z[n] for n in names}, "init_trace": zi["THETA0"]}


PREP_KEYS = ('draw', 'data', 'sections', 't_split', 'drive', 'rounds', 'K', 'maxw', 'irounds', 'urounds', 'uK', 'n_tr', 'n_dec', 't_dec_tr', 't_dec_te', 'lab_tr', 'act_tr', 'act_det', 'st_tr', 'st_te', 'act_orc', 'act_nf', 'nominal_sig', 'states', 'start0')


def prepare(dataset, smoke=False, device="cpu", log=print):
    """Everything a run needs before its tuners: the noise draw of C.SEED, the split, the detector over the whole
    drive, and the THETA0 reference run over the training part with its states (window starts, split)."""
    draw = D.draw_of(dataset, C.SEED)                  # seed k: noise draw k of the same sections
    data, sections = D.load(draw)
    if draw != dataset:
        log(f"  noise draw: {draw}")
    t_split = D.t_split(sections, data)
    drive = runner.Drive(data, t_split, device=device)
    rounds, K, maxw = (1, 2, 2) if smoke else (C.BUILD_ROUNDS, C.BUILD_K, C.MAX_WINDOWS)
    irounds = 1 if smoke else C.INIT_ROUNDS
    urounds, uK = (1, 2) if smoke else (C.UPDATE_ROUNDS, C.UPDATE_K)
    log(f"=== {dataset}: split at {t_split:.0f} s (step {drive.i_split} of {drive.S.n}), decision every "
        f"{drive.decide} IMU steps; library: {'initialization mode' if C.INIT_MODE else 'offline build'}")

    # decisions every drive.decide IMU steps from the drive start (training part), then over the test part
    n_tr = (drive.i_split + drive.decide - 1) // drive.decide
    n_dec = (drive.S.n - 1 - drive.i_split + drive.decide - 1) // drive.decide
    t_dec_tr = drive.t[drive.decide * np.arange(n_tr)]
    t_dec_te = drive.t[drive.i_split + drive.decide * np.arange(n_dec)]
    lab_all, st_all = D.detect(data, np.concatenate([t_dec_tr, t_dec_te]))
    hold = int(round(C.HOLD_S / C.DECIDE_S))
    act_all = runner.active_labels(lab_all, hold)
    lab_tr = lab_all[:n_tr]
    act_tr, act_det = act_all[:n_tr], act_all[n_tr:]
    if drive.S.motion and drive.S.nhc:
        data["drift"] = runner.gps_drift(drive)
        drive.z_jump = drive._z_jump(data)
        # GPS that drifts is no reference: no nominal entry is tuned on a window with such fixes
        k = np.searchsorted(t_dec_tr, data["t_gps"][(data["drift"] > C.DRIFT_MARGIN) & (data["t_gps"] < t_split)]) - 1
        clean = np.where((np.array(lab_tr) == "nominal") & np.isin(np.arange(n_tr), k), "drift", lab_tr).tolist()
        if build.condition_windows(t_dec_tr, clean, drive.t[0], t_split, "nominal", maxw):   # else keep them: an
            lab_tr = clean                              # entry from some drifting fixes beats none
    st_tr = {k: v[:n_tr] for k, v in st_all.items()}
    st_te = {k: v[n_tr:] for k, v in st_all.items()}
    act_orc = D.oracle(sections, t_dec_te)
    jn = C.JUMP_N                                      # ablation: the detector without the jump trigger
    C.JUMP_N = 0
    try:
        act_nf = runner.active_labels(D.detect(data, np.concatenate([t_dec_tr, t_dec_te]))[0], hold)[n_tr:]
    finally:
        C.JUMP_N = jn
    sig_nom = st_tr["sigma_h"][np.array(lab_tr) == "nominal"]
    nominal_sig = float(np.nanmedian(sig_nom)) if np.isfinite(sig_nom).any() else float("nan")

    # reference THETA0 run over the training part (distance gate on, as every search's): the states the searches
    # start from (static entry, offline build) and the systems' state at the split
    starts = {drive.step(a) for a, _ in build.tiles(drive.t[0], drive.t[drive.i_split - 1])} | {drive.i_split}
    if not C.INIT_MODE:
        for label in C.SEVERITY:
            starts |= {drive.step(a) for a, _ in build.condition_windows(t_dec_tr, lab_tr, drive.t[0], drive.t[drive.i_split - 1],
                                                                         label, maxw)}
    tr0 = time.time()
    states = runner.checkpoints(drive, drive.theta0, sorted(starts))
    log(f"  reference run over the training part: {time.time() - tr0:.0f} s")
    start0 = states[drive.i_split]
    return {k: v for k, v in locals().items() if k in PREP_KEYS}


def batch_builders(builders):
    """The builders whose offline searches prebuild runs in lockstep over the drive's draws: all of them, unless
    BATCH_BUILD is off or in initialization mode (built causally, draw by draw)."""
    return list(builders) if C.BATCH_BUILD and not C.INIT_MODE else []


def prebuild(dataset, preps, builders, log=print):
    """Lockstep batching, as paper 1 ran its seeds side by side. The offline searches (library entries and one-Q/R
    entry) of every builder and every noise draw of one drive run in lockstep (runner.Lockstep), each in its own
    thread with its own random stream, and each round's candidates from all of them go out as one batched
    rollout on a GPU stream that carries every draw (Drive.add_draws): about 750 filters per pass on a rig car,
    1,800 on i2Nav-Robot. A GPU pass costs about the same for 48 filters as for 384, the CPU's grows with the
    batch, so this is where the GPU pays. The LLM alone runs on the CPU (~80 filters a pass); there the gain is
    that its threads' requests reach the server together and share its parallel slots. Each search scores
    exactly as it would alone (to rounding).
    preps: {seed: prepare() result}. Returns {seed: {builder: (library, one-Q/R entry)}}."""
    g0 = time.time()
    seeds = list(preps)
    p0 = preps[seeds[0]]
    # the LLM alone proposes ~80 filters a round: the CPU is faster than a GPU pass at that size
    device = "cuda" if torch.cuda.is_available() and set(builders) - {"llm"} else "cpu"
    drive_g = runner.Drive(p0["data"], p0["t_split"], device=device)
    drive_g.add_draws([preps[s]["data"] for s in seeds])
    ls = runner.Lockstep(drive_g)
    jobs, keys = [], []
    for d, s in enumerate(seeds):
        p, view = preps[s], ls.view(d)
        for b in builders:
            jobs.append(lambda p=p, b=b, view=view, s=s: build.build_library(
                p["drive"], p["t_dec_tr"], p["lab_tr"], p["st_tr"], b, p["states"], p["nominal_sig"], log,
                rounds=p["rounds"], K=p["K"], max_windows=p["maxw"], batch=view, seed=s))
            jobs.append(lambda p=p, b=b, view=view, s=s: build.build_static(
                p["drive"], p["st_tr"], b, p["states"], p["nominal_sig"], log, rounds=p["rounds"], K=p["K"],
                max_windows=p["maxw"], batch=view, seed=s))
            keys.append((s, b))
    res = ls.run(jobs)
    out = {s: {} for s in seeds}
    for i, (s, b) in enumerate(keys):
        out[s][b] = (res[2 * i], res[2 * i + 1])
    log(f"  {dataset}: offline searches of {', '.join(builders)} for draws {seeds} batched on the {device} in "
        f"{(time.time() - g0) / 60:.1f} min")
    del drive_g, ls
    if device == "cuda":
        torch.cuda.empty_cache()
    return out


def run(dataset, builders=("llm", "gwo", "bo"), smoke=False, device="cuda", log=print, out_dir=None, prep=None,
        prebuilt=None, reuse=True):
    """One (seed, drive): every method on the test part. prep: prepare()'s result (made here if None);
    prebuilt: {builder: (library, one-Q/R entry)} built already (prebuild: all draws in lockstep).
    reuse: take the default EKF and Sage-Husa from a finished run in out_dir (saved_refs); False under --force."""
    t0 = time.time()
    out_dir = (C.OUT / runs.slug(dataset)) if out_dir is None else out_dir
    out_dir.mkdir(parents=True, exist_ok=True)
    prep = prepare(dataset, smoke, device, log) if prep is None else prep
    (draw, data, sections, t_split, drive, rounds, K, maxw, irounds, urounds, uK, n_tr, n_dec, t_dec_tr, t_dec_te, lab_tr, act_tr, act_det, st_tr, st_te, act_orc, act_nf, nominal_sig, states, start0) = (prep[k] for k in PREP_KEYS)
    prebuilt = prebuilt or {}
    ref = saved_refs(out_dir, draw) if reuse else None
    if ref is None:
        pos0_tr, out0 = default_ekf(drive)             # the default EKF, THETA0 (no gate), from the drive start
        init_rows = [{"method": "THETA0", **train_metrics(drive, sections, pos0_tr)}]
    else:
        log("  default EKF and Sage-Husa: reused from the finished run")
        init_rows = [ref["init_row"]]

    libs = {}
    for b in builders:
        if b in prebuilt:
            (lib, static), st_b, ev = prebuilt[b], start0, []
        elif C.INIT_MODE:
            lib, st_b, pos_b, ev = build.init_mode(drive, t_dec_tr, act_tr, st_tr, b, log, rounds=irounds, K=K,
                                                   max_windows=maxw, tune=[a if l != "drift" else l for a, l in zip(act_tr, lab_tr)])
            init_rows.append({"method": f"Initialization mode ({b})", **train_metrics(drive, sections, pos_b),
                              "tunings": len(ev)})
        else:
            lib = build.build_library(drive, t_dec_tr, lab_tr, st_tr, b, states, nominal_sig, log, rounds=rounds,
                                      K=K, max_windows=maxw)
            st_b, ev = start0, []
        if b not in prebuilt:
            static = build.build_static(drive, st_tr, b, states, nominal_sig, log, rounds=rounds, K=K,
                                        max_windows=maxw)
        libs[b] = {"library": lib, "static": static, "init_events": ev}
        (out_dir / f"library_{b}.json").write_text(json.dumps(_jsonable(libs[b]), indent=1))
        libs[b]["start"] = st_b
        if C.INIT_MODE:
            libs[b]["pos_init"] = pos_b
        log(f"  {b} library: " + ", ".join(f"{k} {v['score']:.3f} (THETA0 {v['seed_score']:.3f})"
                                           for k, v in lib.items()) + f"; static {static['score']:.3f}")
    # fixed methods, one batched rollout; library methods continue from their own state at the split
    off = np.full(n_dec, np.inf)                       # controls and static: the distance gate only
    # control without tuning: THETA0 with R raised to the detector's noise estimate (the online update's instant
    # rule, runner.apply_instant, on an empty library), so a gain in the unseen 15 m condition can be told apart
    # from the R that the detector alone supplies
    names = [DETECTOR_R]
    tabs = [runner.apply_instant(drive, np.repeat(drive.theta0[None], n_dec, 0), act_det, st_te, {}, 0, n_dec)]
    jmps, sts = [off], [start0]
    # the suite without the tuning: the same control with the systems' jump weighting and GPS momentum check
    names.append(UNTUNED)
    tabs.append(tabs[0])
    jmps.append(runner.jumps_for(act_det))
    sts.append(start0)
    for b in builders:
        lib, static = libs[b]["library"], libs[b]["static"]
        names.append(f"Static ({b})")
        tabs.append(np.repeat(np.asarray(static["theta"])[None], n_dec, 0))
        jmps.append(off)
        sts.append(start0)
        names.append(f"Library ({b})")
        tabs.append(runner.tables_for(drive, act_det, lib, n_dec)[0])
        jmps.append(runner.jumps_for(act_det))
        sts.append(libs[b]["start"])
        names.append(f"Library, true condition ({b})")
        tabs.append(runner.tables_for(drive, act_orc, lib, n_dec)[0])
        jmps.append(runner.jumps_for(act_orc))
        sts.append(libs[b]["start"])
        names.append(f"Library, no plausibility filter ({b})")
        tabs.append(runner.tables_for(drive, act_nf, lib, n_dec)[0])
        jmps.append(off)
        sts.append(libs[b]["start"])
    r0 = time.time()
    out = runner.run_test(drive, runner.cat_states(sts), np.stack(tabs), jumps=np.stack(jmps))
    log(f"  test part, {len(names)} fixed methods: {time.time() - r0:.0f} s")
    pos_all = out["pos"].cpu().numpy()
    rows, traces = raw_rows(drive, sections), {}
    if ref is None:
        nis = nis_over_dof(drive, out0["nis_log"])
        m, _, _ = metrics(drive, sections, out0["pos"].cpu().numpy()[:, 0], None if nis is None else nis[0])
        rows.append({"method": "Baseline THETA0", **m, "switches": 0})
        traces["Baseline THETA0"] = out0["pos"].cpu().numpy()[:, 0]
        del out0
        row, traces[SAGE_HUSA] = sage_husa(drive, sections)
        rows.append(row)
    else:
        rows += ref["rows"]
    nis = nis_over_dof(drive, out["nis_log"])
    for i, name in enumerate(names):
        m, _, _ = metrics(drive, sections, pos_all[:, i], None if nis is None else nis[i])
        m["switches"] = int((np.abs(np.diff(tabs[i], axis=0)).max(1) > 0).sum())
        rows.append({"method": name, **m})
        traces[name] = pos_all[:, i]
    del out
    torch.cuda.empty_cache()

    # The 5 m section lies in the training part: each system also runs over it from the drive start, switching
    # its library by the detected condition (the online update has nothing to add there: both conditions have
    # entries). In-sample: the library was tuned on these fixes (never on their truth).
    m5 = {**{k: raw_5m(drive, sections, k) for k in ("Raw GPS", RAW_FIX_ERROR)},
          "Baseline THETA0": ref["m5"] if ref else train_metrics(drive, sections, pos0_tr)["train_rmse_moderate_5m"]}
    if C.INIT_MODE:
        pos_tr = {b: libs[b]["pos_init"] for b in builders}
    else:
        r0 = time.time()
        o = runner.run_test(drive, runner.initial_state(drive),
                            np.stack([runner.tables_for(drive, act_tr, libs[b]["library"], n_tr)[0] for b in builders]
                                     + [runner.apply_instant(drive, np.repeat(drive.theta0[None], n_tr, 0), act_tr, st_tr, {}, 0, n_tr)]),
                            s_from=0, s_to=drive.i_split, keep=False,
                            jumps=np.stack([runner.jumps_for(act_tr)] * (len(builders) + 1)))
        pos_tr = {b: o["pos"][:, i].cpu().numpy() for i, b in enumerate(builders)}
        m5[UNTUNED] = train_metrics(drive, sections, o["pos"][:, -1].cpu().numpy())["train_rmse_moderate_5m"]
        del o
        log(f"  training part (5 m section), {len(builders)} systems: {time.time() - r0:.0f} s")
    for b in builders:
        m5[f"Library + online update ({b})"] = train_metrics(drive, sections, pos_tr[b])["train_rmse_moderate_5m"]

    # self-updating library
    events = {}
    for b in builders:
        r0 = time.time()
        su = self_update_run(drive, libs[b]["start"], act_det, st_te, libs[b]["library"], b, nominal_sig, n_dec,
                             log, rounds=urounds, K=uK)
        name = f"Library + online update ({b})"
        nis = nis_over_dof(drive, su["nis"])
        m, _, _ = metrics(drive, sections, su["pos"], None if nis is None else nis[0])
        rows.append({"method": name, **m, "online_entries": len(su["events"])})
        traces[name] = su["pos"]
        events[b] = su["events"]
        (out_dir / f"online_{b}.json").write_text(json.dumps(_jsonable(
            {"events": su["events"], "library": su["library"]}), indent=1))
        log(f"  {name}: {time.time() - r0:.0f} s, {len(su['events'])} new entries")

    df = pd.DataFrame(rows)
    df["rmse_moderate_5m"] = df.method.map(m5)          # training part, in-sample (above)
    df.insert(0, "dataset", dataset)
    df_init = pd.DataFrame(init_rows)
    df_init.insert(0, "dataset", dataset)
    ev = _every(drive)                                 # traces for the figures at ~TRACE_HZ
    tr = {"t": drive.t[drive.i_split:][::ev], **(ref["traces"] if ref else {}),
          **{k: v[::ev] for k, v in traces.items()}, "t_dec": t_dec_te,
          "labels_detected": np.array(act_det), "labels_true": np.array(act_orc),
          "labels_no_filter": np.array(act_nf), "sigma_h": st_te["sigma_h"]}
    itr = {"t": drive.t[:drive.i_split + 1][::ev], "THETA0": ref["init_trace"] if ref else pos0_tr[::ev],
           **{b: libs[b]["pos_init"][::ev] for b in builders if "pos_init" in libs[b]}, "t_dec": t_dec_tr,
           "labels_detected": np.array(act_tr), "sigma_h": st_tr["sigma_h"]}
    all_b, df, df_init, tr, itr = _merge_old(out_dir, builders, df, df_init, tr, itr)
    df.to_csv(out_dir / "metrics.csv", index=False)
    df_init.to_csv(out_dir / "init.csv", index=False)
    np.savez_compressed(out_dir / "traces.npz", **tr)
    np.savez_compressed(out_dir / "init_traces.npz", **itr)
    (out_dir / "run.json").write_text(json.dumps({"design": C.DESIGN, "draw": draw, "seed": C.SEED,
                                                  "q_span": C.Q_SPAN, "builders": all_b, "raw_gps": RAW_GPS},
                                                 indent=1))
    (out_dir / "results.md").write_text(
        f"# {dataset}\n\n## Test part\n\nHorizontal RMSE in m.\n\n"
        + df.drop(columns="dataset").to_markdown(index=False, floatfmt=".3g")
        + "\n\n## Training part (initialization period)\n\n"
        + df_init.drop(columns="dataset").to_markdown(index=False, floatfmt=".3g") + "\n", encoding="utf-8")
    log(df_init.drop(columns="dataset").to_string(index=False, float_format=lambda v: f"{v:.3g}"))
    log(df.drop(columns="dataset").to_string(index=False, float_format=lambda v: f"{v:.3g}"))
    log(f"  done in {(time.time() - t0) / 60:.1f} min")
    return df, df_init
