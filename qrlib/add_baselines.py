"""Bring finished runs' baselines up to date without running the tuners again: add the Sage-Husa row to runs
that predate it, and rescore Raw GPS with its last fix held through gaps and the outage (evaluate.RAW_GPS).

    python -m qrlib.add_baselines --root results/main --seeds 26 27 28 29 30 --datasets rig/carC_outages_s0 ...
"""
import argparse
import json
from pathlib import Path

import pandas as pd
import torch

from . import config as C, evaluate, runs


def missing(root, seeds, datasets):
    """(seed, dataset) pairs with a finished run whose baselines are out of date."""
    out = []
    for s in seeds:
        for ds in datasets:
            d = Path(root) / f"seed_{s}" / runs.slug(ds)
            if runs.is_done(d) and (
                    json.loads((d / "run.json").read_text()).get("raw_gps") != evaluate.RAW_GPS
                    or not (pd.read_csv(d / "metrics.csv").method == evaluate.SAGE_HUSA).any()):
                out.append((s, ds))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(C.OUT))
    ap.add_argument("--seeds", nargs="+", type=int, default=list(C.SEEDS))
    ap.add_argument("--datasets", nargs="+", required=True)
    ap.add_argument("--noise", default="white", choices=C.NOISE_MODELS)
    a = ap.parse_args()
    C.NOISE_MODEL = a.noise
    device = "cuda" if torch.cuda.is_available() else "cpu"
    for s, ds in missing(a.root, a.seeds, a.datasets):
        evaluate.refresh_baselines(Path(a.root) / f"seed_{s}" / runs.slug(ds), ds, s, device)


if __name__ == "__main__":
    main()
