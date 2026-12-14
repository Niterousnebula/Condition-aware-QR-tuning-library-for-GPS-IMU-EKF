"""A library of Q/R settings, one entry per GPS condition, built by GWO, BO or an LLM and switched online.

Pipeline per dataset:
  train part (normal GPS + the 5 m section)  --builder (GWO.py / BO.py / LLM.py)-->  library {condition: Q/R}
  test part (normal GPS, the 15 m section, the outage)  --GPS condition detector + library-->  Q/R in force
  unseen condition on the test part  --builder on the last seconds, GPS-only score-->  new library entry

Nothing in building or switching sees ground truth: settings are scored by how well the filter predicts the
next GPS fix (runner.score_candidates). Ground truth is used only by evaluate.py (metrics) and by the
standalone design check score_check.py (tests/test_no_truth.py checks the library does not depend on it).
"""
import sys
from pathlib import Path

# the builders' files (GWO.py, BO.py, LLM.py and their configs) sit at the repository root, as in paper 1
_ROOT = str(Path(__file__).resolve().parent.parent)
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)
