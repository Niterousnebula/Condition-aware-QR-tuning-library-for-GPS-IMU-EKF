"""The --truth score of THETA0 on one window equals the horizontal RMSE of the rollout's positions against the ground
truth interpolated at the step times, over the window's steps before its end; the GPS-only score differs from it.

    python tests/test_truth_score.py        (under a minute on the CPU)"""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from qrlib import aekf, config as C, evaluate as E, runner  # noqa: E402


def main():
    C.SEED = C.SEEDS[0]
    prep = E.prepare("rig/carC_outages_s0", smoke=True, device="cpu", log=lambda *_: None)
    drive, states = prep["drive"], prep["states"]
    a = min(states)
    s0, s1 = a, min(a + int(30 / np.median(np.diff(drive.t))), drive.S.n - 1)
    th = drive.theta0[None]
    gps = runner.score_candidates(drive, th, [(s0, s1)], {s0: states[s0]}, drop=False)[0][0]
    C.SCORE_KIND = "truth"
    got = runner.score_candidates(drive, th, [(s0, s1)], {s0: states[s0]}, drop=False)[0][0]
    st = states[s0]
    lq, lr = aekf.base_logs(th, 1, drive.S.device)
    with torch.no_grad():
        out = aekf.rollout(drive.S, [s0], st["x"], st["P"], s1 - s0, lq, lr, gate=C.GATE, t_last0=st["t_last"],
                           p_fix0=st["p_fix"])
    d = drive.data
    pos = out["pos"][1:, 0, :2].numpy()                       # position after each step, at t[s0 + 1 .. s1]
    t = drive.t[s0 + 1:s1 + 1]
    truth = np.column_stack([np.interp(t, d["t_true"], d["p_true"][:, i]) for i in range(2)])
    k = t < drive.t[s1]                                       # steps before the window's end
    want = np.sqrt(np.mean(((pos - truth)[k] ** 2).sum(1)))
    assert abs(got - want) < 1e-6 * max(1.0, want), (got, want)
    assert abs(got - gps) > 1e-6, (got, gps)
    print(f"ok: truth score {got:.4f} m equals the RMSE from the rollout positions (GPS-only score {gps:.4f})")


if __name__ == "__main__":
    main()
