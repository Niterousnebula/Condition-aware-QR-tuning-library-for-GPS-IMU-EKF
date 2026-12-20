"""The batched 16-state GPS-IMU EKF used by the Q/R library (PyTorch, float64, CPU or GPU).

Strapdown prediction (quaternion helpers in ekf/filter.py), Jacobians built from the constant matrices of
ekf.gpu._basis, Joseph-form GPS update and quaternion normalisation after every prediction and update. On top
of that:

* Q_c and R can change at every decision and differ per batch element (the library's settings);
* every batch element can start at its own IMU step from its own state (scoring windows, chained runs);
* the displacement plausibility gate (a fix is used only if it lies within GATE_VMAX * dt + GATE_MARGIN of
  the last accepted fix) and the jump gate (z_jump / jump_max, qrlib.data.fix_jumps);
* simulated GPS dropouts for the score (z_drop) and the innovation log the score is computed from.

"""
import numpy as np
import torch

from ekf.filter import G_NAV, MAX_POSITION, N_STATES, init_state, measurement_channels
from ekf.gpu import _basis

from . import config as C

DTYPE = torch.float64


def q_r_from_log(log_q, log_r, channels):
    """log10 noise -> Q_c (B x 12) and the R variances of the used channels (B x m).

    log_q = [acc, gyro, bias-acc RW, bias-gyro RW]; log_r = [xy, z, vel], the layout of theta (base_logs).
    """
    q = 10.0 ** log_q
    Q_c = q.repeat_interleave(3, dim=1)
    r = 10.0 ** log_r
    R6 = torch.stack([r[:, 0], r[:, 0], r[:, 1], r[:, 2], r[:, 2], r[:, 2]], dim=1)
    return Q_c, R6[:, channels]


class Stream:
    """One data segment on the GPU: IMU inputs, the GPS fixes after each prediction, truth at IMU times."""

    def __init__(self, data, device="cuda", x0=None):
        dev = self.device = torch.device(device)
        T = lambda a: torch.as_tensor(np.asarray(a, dtype=float), dtype=DTYPE, device=dev)
        t_imu, t_gps = data["t_imu"], data["t_gps"]
        self.data = data
        self.gate_vmax = data.get("max_speed_ms") or C.GATE_VMAX     # a car drive sets its own top speed
        self.n = n = len(t_imu)
        self.channels = measurement_channels(data)
        self.m = m = len(self.channels)
        self.ch = torch.as_tensor(self.channels, device=dev)
        # soft jump gate: per-axis variance >= jump^2 / 2 horizontally, (R_VERT jump)^2 / 2 vertically (as
        # data.r_floor); the GPS velocity keeps its R
        self.jump_r_scale = T(np.array([1.0, 1.0, C.R_VERT ** 2, 0.0, 0.0, 0.0])[self.channels])
        z_all = np.hstack([data["p_gps"], data["v_gps"]])[:, self.channels]

        # schedule: the first fix sets x0; fixes with t <= t_imu[k] follow prediction k
        j, n_gps = 1, len(t_gps)
        while j < n_gps and t_gps[j] <= t_imu[0]:
            j += 1
        slots = [[] for _ in range(n - 1)]
        for k in range(1, n):
            while j < n_gps and t_gps[j] <= t_imu[k]:
                slots[k - 1].append(j)
                j += 1
        self.U = U = max(1, max(len(s) for s in slots))
        z = np.zeros((n - 1, U, m))
        zt = np.zeros((n - 1, U))
        zm = np.zeros((n - 1, U), dtype=bool)
        zi = np.full((n - 1, U), -1, dtype=np.int64)            # index of the fix in data["t_gps"]
        for s, idx in enumerate(slots):
            for u, jj in enumerate(idx):
                z[s, u], zt[s, u], zm[s, u], zi[s, u] = z_all[jj], t_gps[jj], True, jj
        self.z, self.zt, self.zm = T(z), T(zt), torch.as_tensor(zm, device=dev)
        self.zi = zi

        self.t = T(t_imu)
        self.a, self.w, self.dt = T(data["accel"][:-1]), T(data["gyro"][:-1]), T(np.diff(t_imu))

        # truth at IMU times (linear interpolation), for score_check.py's design check only
        t_true, p_true = data["t_true"], data["p_true"]
        p = np.column_stack([np.interp(t_imu, t_true, p_true[:, i]) for i in range(3)])
        self.p_true = T(p)

        x_init, P0 = init_state(data)
        # vehicle motion model (ground vehicles only)
        self.motion = data.get("platform") == "ground_vehicle"
        if self.motion:
            dt_med = float(np.median(np.diff(t_imu)))
            self.nhc_every = max(1, int(round(1.0 / (C.NHC_HZ * dt_med))))
            self.M = T(data.get("imu_to_vehicle", np.eye(3)))
            self.sin_mount = float(np.sin(np.radians(data.get("mount_yaw_sd_deg", 1.0))))
            static = (t_imu >= t_imu[0] + C.STATIC_START_S[0]) & (t_imu < t_imu[0] + C.STATIC_START_S[1])
            if x0 is None:
                x_init = x_init.copy()
                st = data.get("static_imu")                       # another drive's static start (meta)
                x_init[13:16] = (data["gyro"][static] if st is None else st["gyro"][
                    (st["t"] >= st["t"][0] + C.STATIC_START_S[0]) & (st["t"] < st["t"][0] + C.STATIC_START_S[1])]
                ).mean(axis=0)                                     # gyro bias from the static start
            still = np.zeros(n - 1, dtype=bool)
            if data.get("zupt"):
                still = still_mask(t_imu, data["gyro"], data["accel"], static)[1:]   # step k ends at sample k+1
            self.still = torch.as_tensor(still, device=dev)
            self.nhc = bool(data.get("nhc", True))
            self.motion_updates = self.nhc or bool(data.get("zupt"))
        self.x0, self.P0 = T(x_init if x0 is None else x0), T(P0)
        self.theta0 = np.asarray(data["theta0"], dtype=float)
        self.g_nav = T(G_NAV)
        self.I3 = torch.eye(3, dtype=DTYPE, device=dev)
        self.I4 = torch.eye(4, dtype=DTYPE, device=dev)
        self.I16 = torch.eye(N_STATES, dtype=DTYPE, device=dev)
        self.c_omega, self.c_xi, self.c_left, self.c_dra, self.c_rot = (T(c) for c in _basis())

    def add_draws(self, datas):
        """Several noise draws of this drive on one stream: zD (D x (n-1) x U x m), draw d's fixes in the same
        slots (the draws share the IMU and the fix times, make_noisy_gps.py; checked here). Lets the searches
        of every draw share one batched rollout (rollout's draw argument)."""
        zs = []
        for d in datas:
            if not (np.array_equal(d["t_gps"], self.data["t_gps"]) and np.array_equal(d["t_imu"], self.data["t_imu"])):
                raise ValueError("noise draws with different fix or IMU times cannot share a stream")
            z_all = np.hstack([d["p_gps"], d["v_gps"]])[:, self.channels]
            z = np.zeros((self.n - 1, self.U, self.m))
            ok = self.zi >= 0
            z[ok] = z_all[self.zi[ok]]
            zs.append(z)
        self.zD = torch.as_tensor(np.stack(zs), dtype=DTYPE, device=self.device)


def _rolling_std(x, n):
    """Norm of the per-axis std over the trailing n samples (causal; NaN for the first n - 1)."""
    c1 = np.cumsum(np.vstack([np.zeros((1, x.shape[1])), x]), 0)
    c2 = np.cumsum(np.vstack([np.zeros((1, x.shape[1])), x * x]), 0)
    s1, s2 = c1[n:] - c1[:-n], c2[n:] - c2[:-n]
    out = np.full(len(x), np.nan)
    out[n - 1:] = np.sqrt(np.maximum(s2 / n - (s1 / n) ** 2, 0.0).sum(1))
    return out


def still_mask(t, gyro, accel, static):
    """IMU-only stop detector: gyro and accelerometer std over the last STILL_WINDOW_S both below STILL_FACTOR
    times their median over the static start. Causal; per IMU sample."""
    n = max(2, int(round(C.STILL_WINDOW_S / float(np.median(np.diff(t))))))
    gs, as_ = _rolling_std(gyro, n), _rolling_std(accel, n)
    g0, a0 = np.nanmedian(gs[static]), np.nanmedian(as_[static])
    return (gs < C.STILL_FACTOR * g0) & (as_ < C.STILL_FACTOR * a0)


# ---------------------------------------------------------------------------
# One step, functional
# ---------------------------------------------------------------------------
def _normalize(S, x, P):
    q = x[:, 6:10]
    norm = torch.linalg.vector_norm(q, dim=1, keepdim=True)
    q_bar = q / norm
    x = torch.cat([x[:, :6], q_bar, x[:, 10:]], dim=1)
    J = (S.I4 - q_bar.unsqueeze(2) * q_bar.unsqueeze(1)) / norm.unsqueeze(2)
    Tm = S.I16.expand(x.shape[0], -1, -1).clone()
    Tm[:, 6:10, 6:10] = J
    P = Tm @ P @ Tm.transpose(1, 2)
    return x, 0.5 * (P + P.transpose(1, 2))


def predict(S, x, P, a_m, w_m, dt, Q_c):
    """Strapdown state prediction, P = F P F' + Q and quaternion normalisation, for B elements with their own dt."""
    B = x.shape[0]
    dt = dt.view(B, 1)
    dt3 = dt.view(B, 1, 1)
    p, v, q, b_a, b_g = x[:, 0:3], x[:, 3:6], x[:, 6:10], x[:, 10:13], x[:, 13:16]
    a = a_m - b_a
    w = w_m - b_g
    R_nb = ((q.unsqueeze(2) * q.unsqueeze(1)).reshape(B, 16) @ S.c_rot).view(B, 3, 3)
    acc_nav = (R_nb @ a.unsqueeze(2)).squeeze(2) + S.g_nav
    n = torch.linalg.vector_norm(w, dim=1, keepdim=True)
    n_safe = torch.where(n > 0, n, torch.ones_like(n))
    n3 = n_safe.view(B, 1, 1)
    Om = (w @ S.c_omega).view(B, 4, 4)
    angle = n.view(B, 1, 1) * dt3
    half = 0.5 * angle
    Phi_q = torch.where(angle < 1e-9, S.I4 + 0.5 * Om * dt3,
                        torch.cos(half) * S.I4 + (torch.sin(half) / n3) * Om)
    dRa_dq = ((q.unsqueeze(2) * a.unsqueeze(1)).reshape(B, 12) @ S.c_dra).view(B, 3, 4)
    Xi = (q @ S.c_xi).view(B, 4, 3)
    small = (n * dt) < 1e-6
    h = 0.5 * n_safe * dt
    s = torch.sin(h) / n_safe
    ds_dn = (0.5 * dt * torch.cos(h) * n_safe - torch.sin(h)) / (n_safe * n_safe)
    u = w / n_safe
    top = torch.where(small, -0.25 * dt * dt * w, -0.5 * dt * torch.sin(h) * u)
    low = torch.where(small.view(B, 1, 1), 0.5 * dt3 * S.I3,
                      s.view(B, 1, 1) * S.I3 + ds_dn.view(B, 1, 1) * (w.unsqueeze(2) * u.unsqueeze(1)))
    d_dq = torch.cat([top.unsqueeze(1), low], dim=1)
    dq_dw = (q @ S.c_left).view(B, 4, 4) @ d_dq

    F = S.I16.expand(B, -1, -1).clone()
    F[:, 0:3, 3:6] = S.I3 * dt3
    F[:, 0:3, 6:10] = 0.5 * dt3 * dt3 * dRa_dq
    F[:, 0:3, 10:13] = -0.5 * dt3 * dt3 * R_nb
    F[:, 3:6, 6:10] = dRa_dq * dt3
    F[:, 3:6, 10:13] = -R_nb * dt3
    F[:, 6:10, 6:10] = Phi_q
    F[:, 6:10, 13:16] = -dq_dw
    G = torch.zeros(B, N_STATES, 12, dtype=DTYPE, device=x.device)
    G[:, 3:6, 0:3] = -R_nb
    G[:, 6:10, 3:6] = -0.5 * Xi
    G[:, 10:13, 6:9] = S.I3
    G[:, 13:16, 9:12] = S.I3
    Q = ((G * Q_c.unsqueeze(1)) @ G.transpose(1, 2)) * dt3

    x_new = torch.cat([p + v * dt + 0.5 * acc_nav * dt * dt, v + acc_nav * dt,
                       (Phi_q @ q.unsqueeze(2)).squeeze(2), b_a, b_g], dim=1)
    P_new = F @ P @ F.transpose(1, 2) + Q
    return _normalize(S, x_new, P_new)


def update(S, x, P, z, R, has_fix, t_now, t_last, gate, p_fix=None):
    """Joseph-form GPS update, applied where has_fix and, with gate="fix", the fix lies within
    GATE_VMAX * (t_now - t_last) + GATE_MARGIN of the last accepted fix p_fix (horizontal). Returns x, P, t_last,
    p_fix and a dict with this update's innovation, NIS and masks."""
    ch = S.ch
    B = x.shape[0]
    PHT = P.index_select(2, ch)
    Sm = PHT.index_select(1, ch) + torch.diag_embed(R)
    SI, info = torch.linalg.inv_ex(Sm)
    K = PHT @ SI
    y = z - x.index_select(1, ch)
    x_new = x + (K @ y.unsqueeze(2)).squeeze(2)
    KH = torch.zeros(B, N_STATES, N_STATES, dtype=DTYPE, device=x.device)
    KH[:, :, ch] = K
    I_KH = S.I16 - KH
    P_new = I_KH @ P @ I_KH.transpose(1, 2) + (K * R.unsqueeze(1)) @ K.transpose(1, 2)
    x_new, P_new = _normalize(S, x_new, P_new)
    nis = ((y.unsqueeze(1) @ SI) @ y.unsqueeze(2)).view(-1)

    use = has_fix & (info == 0)
    if gate == "fix":
        d = torch.linalg.vector_norm(z[:, 0:2] - p_fix, dim=1)
        plausible = d <= S.gate_vmax * (t_now - t_last) + C.GATE_MARGIN
        use = use & plausible
    elif gate == "innovation":                          # the drift gate's reference filter (runner.gps_drift)
        use = use & (torch.linalg.vector_norm(y[:, 0:2], dim=1) <= C.DRIFT_MARGIN + C.DRIFT_RATE * (t_now - t_last))
    x = torch.where(use.view(B, 1), x_new, x)
    P = torch.where(use.view(B, 1, 1), P_new, P)
    t_last = torch.where(use, t_now, t_last)
    if p_fix is not None:
        p_fix = torch.where(use.view(B, 1), z[:, 0:2], p_fix)
    return x, P, t_last, p_fix, {"y": y, "nis": nis, "used": use}


def _pseudo_update(S, x, P, y, H, r, mask):
    """Joseph-form update with a pseudo-measurement (residual y: B x m, Jacobian H: B x m x 16, variances r:
    B x m), applied where mask."""
    B = x.shape[0]
    PHT = P @ H.transpose(1, 2)
    Sm = H @ PHT + torch.diag_embed(r)
    SI, info = torch.linalg.inv_ex(Sm)
    K = PHT @ SI
    x_new = x + (K @ y.unsqueeze(2)).squeeze(2)
    I_KH = S.I16 - K @ H
    P_new = I_KH @ P @ I_KH.transpose(1, 2) + (K * r.unsqueeze(1)) @ K.transpose(1, 2)
    x_new, P_new = _normalize(S, x_new, P_new)
    ok = mask & (info == 0)
    return torch.where(ok.view(B, 1), x_new, x), torch.where(ok.view(B, 1, 1), P_new, P)


def motion_update(S, x, P, nhc, zupt):
    """Vehicle motion model. nhc (B,): the velocity in the vehicle frame, M R_nb^T v, has no lateral and no
    vertical part (lateral noise NHC_SIGMA^2 + (|v| sin(mount yaw sd))^2); zupt (B,): velocity = 0."""
    B = x.shape[0]
    if bool(nhc.any()):
        q, v = x[:, 6:10], x[:, 3:6]
        R_nb = ((q.unsqueeze(2) * q.unsqueeze(1)).reshape(B, 16) @ S.c_rot).view(B, 3, 3)
        g = (R_nb.transpose(1, 2) @ v.unsqueeze(2)).squeeze(2)               # velocity in the IMU frame
        C4 = S.c_rot.view(4, 4, 3, 3)                                       # R[l, m] = q_i q_j C4[i, j, l, m]
        dg_dq = torch.einsum("bj,kjlm,bl->bmk", q, C4 + C4.transpose(0, 1), v)   # B x 3 x 4
        Mv = S.M[1:3]                                                       # lateral, vertical rows
        H = torch.zeros(B, 2, N_STATES, dtype=DTYPE, device=x.device)
        H[:, :, 3:6] = Mv @ R_nb.transpose(1, 2)
        H[:, :, 6:10] = Mv @ dg_dq
        y = -(Mv @ g.unsqueeze(2)).squeeze(2)
        speed = torch.linalg.vector_norm(v, dim=1)
        r = torch.stack([C.NHC_SIGMA ** 2 + (speed * S.sin_mount) ** 2,
                         torch.full_like(speed, C.NHC_SIGMA ** 2)], dim=1)
        x, P = _pseudo_update(S, x, P, y, H, r, nhc)
    if bool(zupt.any()):
        H = torch.zeros(B, 3, N_STATES, dtype=DTYPE, device=x.device)
        H[:, :, 3:6] = S.I3
        x, P = _pseudo_update(S, x, P, -x[:, 3:6], H, torch.full((B, 3), C.ZUPT_SIGMA ** 2, dtype=DTYPE,
                                                                  device=x.device), zupt)
    return x, P


def rollout(S, s0, x, P, n_steps, log_q, log_r, policy=None, gate=False, decide_every=1, keep_nis=False,
            z_drop=None, t_last0=None, p_fix0=None, keep_innov=False, z_jump=None, jump_max=None, draw=None, sage_b=None, sage0=None):
    """Run B filters from their own start steps s0 (B,) for n_steps IMU predictions.

    log_q (B x 4), log_r (B x 3): the base noise in log10. With a policy (callable () -> (dlog_q, dlog_r)),
    the noise in force is base + delta, decided every decide_every steps; a policy with a jump_max attribute
    also sets the jump gate's limit then. z_drop (B x n_steps) hides the fixes of a step (the score's
    simulated dropouts). t_last0 / p_fix0 continue the gate's memory (time and position of the last accepted
    fix) from an earlier rollout, so a run can be split into pieces without the gate noticing. keep_innov
    logs, for every fix, the horizontal innovation |z - H x_pred| before the update, used or not, and the
    displacement error |(z - z_prev) - (p_pred - p_post_prev)| against the last used fix (valid from the
    second used fix of the rollout). z_jump
    ((n-1) x U, one value per fix slot, sigma_h units) and jump_max (B,): a fix with z_jump > jump_max is fused
    with its GPS variance raised to at least z_jump^2 / 2 per horizontal axis and (1.5 z_jump)^2 / 2 vertically
    (S.jump_r_scale; the soft jump gate; the GPS velocity keeps its R).
    draw (B,): each element's noise draw on a stream with several (Stream.add_draws): its fixes come from
    S.zD[draw] and its jumps from z_jump[draw] (z_jump then D x (n-1) x U); the times are shared.
    sage_b (forgetting factor b, off by default): Sage-Husa adaptive R. The GPS variance in force starts at the
    base R (or at sage0, {"R": B x m, "k": B}, from an earlier rollout) and after each used fix becomes
    (1-d) R + d diag(y y^T - H P- H^T), d = (1-b)/(1-b^(k+1)), k the fixes used so far, floored at 1e-2 x the base R.

    Returns a dict with pos (n_steps+1, B, 3), failed (B), the final x, P, t_last,
    p_fix, the Q/R in force (with a policy) and optionally every update's NIS and innovation.
    """
    dev = S.device
    B = x.shape[0]
    s0 = torch.as_tensor(s0, device=dev).long().view(B)
    if draw is not None:
        draw = torch.as_tensor(draw, device=dev).long().view(B)
    t_last = S.t[s0].clone() if t_last0 is None else t_last0.clone()
    p_fix = x[:, 0:2].detach().clone() if p_fix0 is None else p_fix0.clone()
    innov_log, nis_log, qr_log = [], [], []
    # displacement score: the post-update residual z - p at the last used fix (horizontal), per element
    r_prev = torch.zeros(B, 2, dtype=DTYPE, device=dev)
    r_ok = torch.zeros(B, dtype=torch.bool, device=dev)
    failed = torch.zeros(B, dtype=torch.bool, device=dev)
    pos = [x[:, 0:3]]
    lq, lr = log_q, log_r
    Q_c, R = q_r_from_log(lq, lr, S.ch)
    if sage_b is not None:
        sage = {"R": R.clone(), "k": torch.zeros(B, dtype=DTYPE, device=dev)} if sage0 is None else dict(sage0)
        R_floor = 1e-2 * R
    for i in range(n_steps):
        if policy is not None and i % decide_every == 0:
            dq, dr = policy()
            lq, lr = log_q + dq, log_r + dr
            Q_c, R = q_r_from_log(lq, lr, S.ch)
            if getattr(policy, "jump_max", None) is not None:
                jump_max = policy.jump_max
        if policy is not None:
            qr_log.append(torch.cat([lq, lr], dim=1).detach())
        s = s0 + i
        x, P = predict(S, x, P, S.a[s], S.w[s], S.dt[s], Q_c)
        if S.motion and S.motion_updates:
            tick = (torch.remainder(s, S.nhc_every) == 0) & ~failed
            x, P = motion_update(S, x, P, tick & S.nhc, tick & S.still[s])
        for u in range(S.U):
            has = S.zm[s, u]
            if z_drop is not None:
                has = has & ~z_drop[:, i]
            if not bool(has.any()):
                continue
            t_now = S.zt[s, u]
            z_su = S.z[s, u] if draw is None else S.zD[draw, s, u]
            R_su = R
            if z_jump is not None and jump_max is not None:      # soft jump gate: R raised to the fix's jump
                j = (z_jump[s, u] if draw is None else z_jump[draw, s, u]).expand(B)
                R_su = torch.where((j > jump_max).view(B, 1),
                                   torch.maximum(R, (j * j / 2.0).view(B, 1) * S.jump_r_scale), R)
            if sage_b is not None:
                R_su = sage["R"]
                hpht = torch.diagonal(P.index_select(1, S.ch).index_select(2, S.ch), dim1=1, dim2=2)
            x, P, t_last, p_fix, up = update(S, x, P, z_su, R_su, has & ~failed, t_now, t_last, gate, p_fix)
            used = up["used"]
            if sage_b is not None:
                d = ((1 - sage_b) / (1 - sage_b ** (sage["k"] + 1))).view(B, 1)
                R_new = torch.maximum((1 - d) * sage["R"] + d * (up["y"] ** 2 - hpht), R_floor)
                sage = {"R": torch.where(used.view(B, 1), R_new, sage["R"]), "k": sage["k"] + used}
            if keep_nis:
                nis_log.append((S.zt[s, u].detach(), up["nis"].detach(), used))
            if keep_innov:
                y2 = up["y"][:, 0:2]
                # (z_k - z_prev) - (p_pred_k - p_post_prev) = y_k - r_prev: GPS displacement since the last used
                # fix against the filter's predicted displacement; a slowly varying GPS error cancels in it
                innov_log.append((S.zt[s, u].detach(), torch.linalg.vector_norm(y2, dim=1).detach(),
                                  has & ~failed, torch.linalg.vector_norm(y2 - r_prev, dim=1).detach(),
                                  has & ~failed & r_ok))
                r_prev = torch.where(used.view(B, 1), z_su[:, 0:2] - x[:, 0:2], r_prev)
                r_ok = r_ok | used
        bad = ~torch.isfinite(x).all(dim=1) | (x[:, 0:3].abs().amax(dim=1) > MAX_POSITION)
        failed = failed | bad
        pos.append(x[:, 0:3])
    out = {"pos": torch.stack(pos), "failed": failed, "x": x, "P": P, "t_last": t_last, "p_fix": p_fix}
    if sage_b is not None:
        out["sage"] = sage
    if keep_innov:
        out["innov_log"] = innov_log
    if keep_nis:
        out["nis_log"] = nis_log
    if qr_log:
        out["qr"] = torch.stack(qr_log, dim=1)                 # B x n_steps x 7 (log10 Q4, R3)
    return out


def base_logs(theta, B, device):
    """log_q (B x 4), log_r (B x 3) tensors from a 7-vector theta (log10 of Q4 then R3), or B x 7 thetas."""
    th = torch.as_tensor(np.asarray(theta, dtype=float), dtype=DTYPE, device=device)
    th = th.expand(B, -1) if th.dim() == 1 else th
    return th[:, :4].contiguous(), th[:, 4:7].contiguous()
