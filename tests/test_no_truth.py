"""The paper's central claim: no step of a system reads the ground truth. Builds the library and one-Q/R entry
of car C (white noise) and of a robot drive under a ramp error (which the drift gate must see) twice with smoke budgets, once with the truth blanked (every truth array NaN), and checks they are identical.

    python tests/test_no_truth.py        (a few minutes on the CPU)"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from qrlib import build, config as C, data as D, evaluate as E  # noqa: E402

CASES = (("rig/carC_outages_s0", "white"), ("inavwhu/street00_outages_s0", "ramp"))


def blank_truth(load):
    def wrapped(*a, **k):
        data, sections = load(*a, **k)
        data = {key: (np.full_like(v, np.nan) if "true" in key and key != "t_true" else v) for key, v in data.items()}
        return data, sections
    return wrapped


def entries(prep):
    keys = ("drive", "t_dec_tr", "lab_tr", "st_tr", "states", "nominal_sig")
    drive, t_dec, lab, st, states, sig = (prep[k] for k in keys)
    lib = build.build_library(drive, t_dec, lab, st, "gwo", states, sig, lambda *_: None, rounds=1, K=2, max_windows=2)
    static = build.build_static(drive, st, "gwo", states, sig, lambda *_: None, rounds=1, K=2, max_windows=2)
    return {**{k: (np.asarray(v["theta"]), v["score"]) for k, v in lib.items()},
            "static": (np.asarray(static["theta"]), static["score"])}


def check(drive, noise):
    C.NOISE_MODEL = noise
    quiet, load = lambda *_: None, D.load
    prep = E.prepare(drive, smoke=True, device="cpu", log=quiet)
    with_truth = entries(prep)
    D.load = blank_truth(load)
    blind = E.prepare(drive, smoke=True, device="cpu", log=quiet)
    without = entries(blind)
    D.load = load
    assert ("drift" in prep["data"]) == (noise == "ramp")           # the gate runs on the robot drives only
    if noise == "ramp":
        assert np.array_equal(prep["data"]["drift"], blind["data"]["drift"])
        assert (prep["data"]["drift"] > C.DRIFT_MARGIN).any(), "the drift gate flagged no fix of a ramp error"
    assert with_truth.keys() == without.keys(), (with_truth.keys(), without.keys())
    for k in with_truth:
        assert np.array_equal(with_truth[k][0], without[k][0]) and with_truth[k][1] == without[k][1], k
    print(f"ok: {drive} ({noise}): {len(with_truth)} entries identical with the ground truth blanked "
          f"({', '.join(with_truth)})")


def check_closest():
    info = {"label": "nominal", "theta0": np.zeros(7), "free": np.array([True] * 6 + [False])}
    h = [{"theta": np.full(7, d), "score": s} for d, s in ((0.0, 2.0), (3.0, 1.0), (1.0, 1.15), (0.5, float("inf")))]
    assert build.closest(h, info, lambda *_: None)[0] is h[2]        # near-best and closer, not the best, not THETA0


def main():
    C.SEED = C.SEEDS[0]
    check_closest()
    for drive, noise in CASES:
        check(drive, noise)


if __name__ == "__main__":
    main()
