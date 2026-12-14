"""Grey Wolf Optimizer as a library builder for condition-aware GPS-IMU EKF Q/R tuning.

Only GWO.py and GWO_config.py are GWO-specific (paper 1's layout: one file and one config per optimizer). The
filter, the GPS-only scores and the library search are imported from qrlib; the search (qrlib.build.search)
asks Proposer for K settings a round and scores them. Run from the repository root, e.g.:
    python GWO.py --seeds 11 --datasets rig/carC_outages_s0
    python GWO.py --smoke
which is python -m qrlib --builders gwo ... (results in results/main/seed_<s>/<drive>/).
"""
import sys

import numpy as np

import GWO_config as cfg
from qrlib import config as C


class Proposer:
    """Grey Wolf Optimizer as in paper 1 (D:\\EKF\\GWO.py, the best of GA / PSO / DE / GWO there): alpha, beta
    and delta are the three best wolves found so far (paper 1's _update_leaders), every wolf moves to the mean of
    its three encircling steps L - A |C L - w| (A = 2 a r1 - a, C = 2 r2), and a = 2 (1 - g / (R + 1)) after
    generation g of R rounds (1.78 to 0.22 for 8 rounds, paper 1's schedule). The pack (K wolves, matched budget; paper 1 used 100) starts from the best settings
    scored so far (the seeds, THETA0 included) filled with uniform random wolves; only scored wolves lead."""
    name = "gwo"

    def __init__(self):
        self.pack, self.costs, self.gen, self.leads = None, None, 0, []

    def propose(self, history, K, info, rng):
        if self.pack is None:
            best = sorted(history, key=lambda h: h["score"])[:K]
            self.pack = [np.asarray(h["theta"], dtype=float) for h in best]
            self.costs = [h["score"] for h in best]
            while len(self.pack) < K:
                self.pack.append(info["clip"](rng.uniform(info["lo"], info["hi"])))
                self.costs.append(np.inf)                  # not scored yet: moves, but cannot lead
        else:
            scored = history[-K:]                          # the pack moved last round; these are its scores
            self.pack = [np.asarray(h["theta"], dtype=float) for h in scored]
            self.costs = [h["score"] for h in scored]
        self.gen += 1
        a = max(0.0, cfg.A0 * (1.0 - self.gen / (info.get("rounds", C.BUILD_ROUNDS) + 1)))
        wolves, costs = np.array(self.pack), np.array(self.costs)
        pool = self.leads + [(w, c) for w, c in zip(wolves, costs) if np.isfinite(c)]
        self.leads = sorted(pool, key=lambda wc: wc[1])[:cfg.LEADERS]               # the best three so far
        lead = [w for w, _ in self.leads] or [wolves[0]]
        leaders = np.array((lead * 3)[:3])                # fewer than three scored: the best leads twice
        new = []
        for w in wolves:
            steps = []
            for lead in leaders:
                A = 2.0 * a * rng.random(w.size) - a
                Cc = 2.0 * rng.random(w.size)
                steps.append(lead - A * np.abs(Cc * lead - w))
            new.append(info["clip"](np.mean(steps, axis=0)))
        return np.array(new), {}


if __name__ == "__main__":
    from qrlib.__main__ import main
    main(["--builders", "gwo", *sys.argv[1:]])
