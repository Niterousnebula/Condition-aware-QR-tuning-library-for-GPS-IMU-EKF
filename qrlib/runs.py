"""Run-folder bookkeeping, without torch: the parent processes (main.py, python -m qrlib --jobs) only check what
is done and must not hold PyTorch's ~1.8 GB of committed memory while the drives run."""
import json

from . import config as C


def slug(ds):
    return ds.replace("/", "__")


def run_json(out_dir):
    """run.json of a finished run of the current design (metrics.csv, stamped with C.DESIGN), else None."""
    f = out_dir / "run.json"
    if not (out_dir / "metrics.csv").exists() or not f.exists():
        return None
    try:
        r = json.loads(f.read_text())
    except ValueError:
        return None
    return r if r.get("design") == C.DESIGN else None


def is_done(out_dir, builders=None):
    """A finished run of the current design, with every builder in builders (None: any)."""
    r = run_json(out_dir)
    return r is not None and (builders is None or set(builders) <= set(r.get("builders", [])))
