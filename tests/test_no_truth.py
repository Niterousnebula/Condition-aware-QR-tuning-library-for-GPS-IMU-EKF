"""The paper's central claim: no step of a system reads the ground truth. Builds car C's library and one-Q/R entry
twice with smoke budgets, once with the truth blanked (every truth array NaN), and checks they are identical.

    python tests/test_no_truth.py        (about a minute on the CPU)"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from qrlib import build, config as C, data as D, evaluate as E  # noqa: E402

DRIVE = "rig/carC_outages_s0"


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


def main():
    C.SEED = C.SEEDS[0]
    quiet = lambda *_: None
    with_truth = entries(E.prepare(DRIVE, smoke=True, device="cpu", log=quiet))
    D.load = blank_truth(D.load)
    without = entries(E.prepare(DRIVE, smoke=True, device="cpu", log=quiet))
    assert with_truth.keys() == without.keys(), (with_truth.keys(), without.keys())
    for k in with_truth:
        assert np.array_equal(with_truth[k][0], without[k][0]) and with_truth[k][1] == without[k][1], k
    print(f"ok: {len(with_truth)} entries identical with the ground truth blanked ({', '.join(with_truth)})")


if __name__ == "__main__":
    main()
