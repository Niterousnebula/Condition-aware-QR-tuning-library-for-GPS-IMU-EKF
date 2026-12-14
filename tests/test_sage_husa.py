"""Sage-Husa adaptive R (aekf.rollout sage_b): off by default and bit-identical when off; on, R follows the
GPS noise (grows more than 10x into the 15 m section). Run on ETH: the default EKF is consistent there; on the
rig cars its own innovations (~10 m) already put R near 300 m^2 before the section, so the 10x cannot show.

    python tests/test_sage_husa.py        (CPU, about a minute)"""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from qrlib import aekf, data as D, evaluate as E, runner  # noqa: E402


def main():
    data, sections = D.load("eth_outages_s0")
    drive = runner.Drive(data, D.t_split(sections), device="cpu")
    st = runner.initial_state(drive)
    lq, lr = aekf.base_logs(drive.theta0, 1, drive.S.device)
    roll = lambda n, st, **k: aekf.rollout(drive.S, [0], st["x"], st["P"], n, lq, lr, gate=None, **k)
    n0, n1 = (drive.step(t) for t in (sections[1]["t_start_s"] - 1, sections[1]["t_end_s"]))

    # (a) the option off changes nothing
    a, b = roll(n0, st), roll(n0, st, sage_b=None)
    assert torch.equal(a["pos"], b["pos"]) and "sage" not in b

    # (b) R just before the section and at its end (the rollout continues from the state of the first piece)
    before = roll(n0, st, sage_b=E.SAGE_HUSA_B)
    mid = aekf.rollout(drive.S, [n0], before["x"], before["P"], n1 - n0, lq, lr, gate=None, t_last0=before["t_last"],
                       p_fix0=before["p_fix"], sage_b=E.SAGE_HUSA_B, sage0=before["sage"])
    r0, r1 = before["sage"]["R"][0, :2].mean().item(), mid["sage"]["R"][0, :2].mean().item()
    assert np.isfinite(r1) and r1 > 10 * r0, (r0, r1)
    print(f"ok: off is identical; horizontal R {r0:.3g} -> {r1:.3g} m^2 in the 15 m section")


if __name__ == "__main__":
    main()
