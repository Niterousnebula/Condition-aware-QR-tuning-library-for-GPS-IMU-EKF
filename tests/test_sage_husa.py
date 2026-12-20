"""Sage-Husa adaptive R (aekf.rollout sage_b): on, R follows the GPS noise (grows more than 10x into the 15 m
section), and evaluate.default_ekf carries it across the train/test split (its R at the end of the drive equals
that of one continuous run). Run on ETH: the default EKF is consistent there; on the rig cars its own innovations
(~10 m) already put R near 300 m^2 before the section, so the 10x cannot show.

    python tests/test_sage_husa.py        (CPU, about a minute)"""
import sys
from pathlib import Path

import numpy as np
import torch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from qrlib import data as D, evaluate as E, runner  # noqa: E402


def main():
    data, sections = D.load("eth_outages_s0")
    drive = runner.Drive(data, D.t_split(sections, data), device="cpu")
    n0, n1 = (drive.step(t) for t in (sections[1]["t_start_s"] - 1, sections[1]["t_end_s"]))
    table = lambda n: np.repeat(drive.theta0[None, None], n, 1)
    continuous = lambda s_to: runner.run_test(drive, runner.initial_state(drive), table(s_to // drive.decide + 1),
                                              s_from=0, s_to=s_to, keep=False, gate=None, sage_b=E.SAGE_HUSA_B)
    mean_r = lambda out: out["sage"]["R"][0, :2].mean().item()

    r0, r1 = mean_r(continuous(n0)), mean_r(continuous(n1))
    assert np.isfinite(r1) and r1 > 10 * r0, (r0, r1)

    # default_ekf: train part, then the test part from its end state with its R estimate carried over, so its
    # test-part positions are those of one continuous run; without the carried R they differ
    whole = continuous(drive.S.n - 1)["pos"][drive.i_split:]
    pos = E.default_ekf(drive, E.SAGE_HUSA_B)[1]["pos"]
    assert torch.allclose(pos, whole, atol=1e-6), (pos - whole).abs().max()
    start = {k: v for k, v in runner._state(continuous(drive.i_split)).items() if k != "sage"}
    n_te = (drive.S.n - 1 - drive.i_split) // drive.decide + 1
    cold = runner.run_test(drive, start, table(n_te), gate=None, sage_b=E.SAGE_HUSA_B)["pos"]
    assert (cold - whole).abs().max() > 1e-3, "the carried R estimate has no effect"
    print(f"ok: horizontal R {r0:.3g} -> {r1:.3g} m^2 in the 15 m section; default_ekf carries it over the split")


if __name__ == "__main__":
    main()
