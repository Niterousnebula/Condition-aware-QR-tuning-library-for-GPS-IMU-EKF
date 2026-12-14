"""Bayesian Optimization as a library builder, ported from paper 1 (D:\\EKF\\BO.py, BO_config.py; the math is in
D:\\EKF\\BAYESIAN_OPTIMIZATION.md). Only BO.py and BO_config.py are BO-specific. A Gaussian process (Matern-5/2,
one length scale per parameter, fitted by maximum marginal likelihood) models y = log(score) over the free parameters mapped into the unit cube; each round
the next K settings are the ones with the highest expected improvement, picked one at a time with the Kriging
believer. Only the budget differs from paper 1 (K = 8 per round, not 100): the first round is a Latin hypercube
design (paper 1's initial design, the seeds playing THETA0's part), every later round is one EI batch.
Run from the repository root: python BO.py --seeds 11 --datasets rig/carC_outages_s0 (python -m qrlib --builders bo).
"""
import sys

import numpy as np
from scipy.linalg import cho_solve, cholesky, solve_triangular
from scipy.optimize import minimize
from scipy.special import erfcx
from scipy.stats import norm, qmc

import BO_config as cfg

SQRT5 = np.sqrt(5.0)


def matern52(A, B, ell, sf2):
    """k(a, b) = sf2 (1 + sqrt5 r + 5/3 r^2) exp(-sqrt5 r), r = |(a - b) / ell|. A: n x d, B: m x d."""
    diff = (A[:, None, :] - B[None, :, :]) / ell
    r = np.sqrt(np.maximum(np.sum(diff * diff, axis=-1), 0.0))
    return sf2 * (1.0 + SQRT5 * r + (5.0 / 3.0) * r * r) * np.exp(-SQRT5 * r)


class GaussianProcess:
    """GP regression on inputs in [0, 1]^d and standardised targets; hyperparameters [log ell_1..d, log sf2,
    log sn2] maximise the log marginal likelihood (L-BFGS-B, analytic gradient)."""

    def __init__(self, X, y, rng, warm=None, restarts=cfg.GP_RESTARTS):
        self.X = np.asarray(X, float)
        self.y_mean, self.y_std = float(np.mean(y)), float(np.std(y)) or 1.0
        self.y = (np.asarray(y, float) - self.y_mean) / self.y_std
        n, d = self.X.shape
        self.d = d
        self._D2 = (self.X[:, None, :] - self.X[None, :, :]) ** 2
        lo = np.r_[np.full(d, np.log(cfg.LENGTH_SCALE_BOUNDS[0])), np.log(cfg.SIGNAL_VAR_BOUNDS[0]),
                   np.log(cfg.NOISE_VAR_BOUNDS[0])]
        hi = np.r_[np.full(d, np.log(cfg.LENGTH_SCALE_BOUNDS[1])), np.log(cfg.SIGNAL_VAR_BOUNDS[1]),
                   np.log(cfg.NOISE_VAR_BOUNDS[1])]
        starts = [np.r_[np.full(d, np.log(0.3)), 0.0, np.log(1e-2)]]
        if warm is not None and len(warm) == len(lo):
            starts.insert(0, np.clip(warm, lo, hi))
        starts += [rng.uniform(lo, hi) for _ in range(restarts)]
        best = None
        for p0 in starts:
            try:
                res = minimize(self._nll, p0, jac=True, method="L-BFGS-B", bounds=list(zip(lo, hi)),
                               options={"maxiter": 200})
            except np.linalg.LinAlgError:
                continue
            if best is None or res.fun < best.fun:
                best = res
        if best is None:
            raise RuntimeError("GP hyperparameter fit failed from every start")
        self.params = best.x
        self._factor(self.params)

    def _unpack(self, p):
        return np.exp(p[:self.d]), np.exp(p[self.d]), np.exp(p[self.d + 1])

    def _nll(self, p):
        ell, sf2, sn2 = self._unpack(p)
        n = len(self.y)
        S = self._D2 / ell ** 2
        r = np.sqrt(np.maximum(S.sum(-1), 0.0))
        e = np.exp(-SQRT5 * r)
        Kf = sf2 * (1.0 + SQRT5 * r + (5.0 / 3.0) * r * r) * e
        K = Kf + (sn2 + 1e-10) * np.eye(n)
        L = cholesky(K, lower=True)
        alpha = cho_solve((L, True), self.y)
        nll = 0.5 * self.y @ alpha + np.log(np.diag(L)).sum() + 0.5 * n * np.log(2 * np.pi)
        W = cho_solve((L, True), np.eye(n)) - np.outer(alpha, alpha)
        g = np.empty_like(p)
        dk_common = sf2 * (5.0 / 3.0) * (1.0 + SQRT5 * r) * e
        for i in range(self.d):
            g[i] = 0.5 * np.sum(W * (dk_common * S[:, :, i]))
        g[self.d] = 0.5 * np.sum(W * Kf)
        g[self.d + 1] = 0.5 * sn2 * np.trace(W)
        return nll, g

    def _factor(self, p):
        self.ell, self.sf2, self.sn2 = self._unpack(p)
        K = matern52(self.X, self.X, self.ell, self.sf2) + (self.sn2 + 1e-10) * np.eye(len(self.y))
        self.L = cholesky(K, lower=True)
        self.alpha = cho_solve((self.L, True), self.y)

    def posterior(self, Cand):
        Ks = matern52(Cand, self.X, self.ell, self.sf2)
        mu = Ks @ self.alpha
        V = solve_triangular(self.L, Ks.T, lower=True)
        var = np.maximum(self.sf2 - np.sum(V * V, axis=0), 1e-12)
        return mu, var, V


def log_expected_improvement(mu, var, y_best, xi):
    """log EI for minimisation, accurate where EI itself underflows."""
    s = np.sqrt(var)
    z = (y_best - xi - mu) / s
    out = np.empty_like(z)
    a, b = z >= -1.0, (z < -1.0) & (z >= -1e3)
    c = z < -1e3
    out[a] = np.log(norm.pdf(z[a]) + z[a] * norm.cdf(z[a]))
    out[b] = norm.logpdf(z[b]) + np.log1p(z[b] * np.sqrt(np.pi / 2) * erfcx(-z[b] / np.sqrt(2)))
    out[c] = norm.logpdf(z[c]) - 2.0 * np.log(-z[c])
    return out + np.log(s)


def select_batch(gp, Cand, q, y_best, xi):
    """q points of the pool by sequential EI with the Kriging believer (a pivoted Cholesky of the posterior
    covariance over the pool; one column per pick)."""
    mu, var, V = gp.posterior(Cand)
    U = np.zeros((q, len(Cand)))
    chosen = []
    for t in range(q):
        score = log_expected_improvement(mu, var, y_best, xi)
        score[chosen] = -np.inf
        j = int(np.argmax(score))
        chosen.append(j)
        col = matern52(Cand, Cand[j:j + 1], gp.ell, gp.sf2)[:, 0] - V.T @ V[:, j]
        col -= U[:t].T @ U[:t, j]
        U[t] = col / np.sqrt(max(var[j], 1e-12))
        var = np.maximum(var - U[t] ** 2, 1e-12)
    return np.array(chosen)


def to_targets(scores):
    """y = log(score); a failed run (inf) gets the worst working value + BO_FAILED_PENALTY_LOG."""
    s = np.asarray(scores, float)
    bad = ~np.isfinite(s) | (s <= 0)
    y = np.log(np.where(bad, 1.0, s))
    worst = y[~bad].max() if (~bad).any() else 0.0
    y[bad] = worst + cfg.FAILED_PENALTY_LOG
    return y


def candidate_pool(U_obs, y, rng, d):
    """Scrambled Sobol points over the cube plus Gaussian perturbations of the best points so far."""
    sob = qmc.Sobol(d, scramble=True, seed=rng).random(cfg.POOL_GLOBAL)
    top = U_obs[np.argsort(y)[:cfg.LOCAL_TOP_K]]
    per = max(1, cfg.POOL_LOCAL // (len(top) * len(cfg.LOCAL_SIGMAS)))
    local = [np.clip(c + rng.normal(0.0, s, (per, d)), 0.0, 1.0) for c in top for s in cfg.LOCAL_SIGMAS]
    return np.vstack([sob, *local])


class Proposer:
    """Batch BO as in paper 1 on the search's free parameters and box (info["lo"], info["hi"], info["free"]).
    Round 1: a Latin hypercube of K points; later rounds: K points by expected improvement under a GP fitted
    to every setting scored so far (the seeds included)."""
    name = "bo"

    def __init__(self):
        self.warm, self.rounds = None, 0

    def propose(self, history, K, info, rng):
        free = np.asarray(info["free"], bool)
        lo, hi = np.asarray(info["lo"], float)[free], np.asarray(info["hi"], float)[free]
        span, d = np.maximum(hi - lo, 1e-12), int(free.sum())
        best = min(history, key=lambda h: h["score"])["theta"]
        self.rounds += 1
        X = np.array([np.asarray(h["theta"], float)[free] for h in history])
        y = to_targets([h["score"] for h in history])
        U_obs = np.clip((X - lo) / span, 0.0, 1.0)
        U_obs, keep = np.unique(np.round(U_obs, 9), axis=0, return_index=True)   # repeated seeds: once
        y = y[keep]
        if self.rounds == 1 or len(y) < 3:
            U_next = qmc.LatinHypercube(d, seed=rng).random(K)
        else:
            gp = GaussianProcess(U_obs, y, rng, warm=self.warm)
            self.warm = gp.params
            y_best = float(gp.posterior(U_obs)[0].min())
            pool = candidate_pool(U_obs, y, rng, d)
            U_next = pool[select_batch(gp, pool, K, y_best, cfg.EI_XI)]
        out = []
        for u in U_next:
            th = np.array(best, dtype=float)
            th[free] = lo + u * span
            out.append(info["clip"](th))
        return np.array(out), {}


if __name__ == "__main__":
    from qrlib.__main__ import main
    main(["--builders", "bo", *sys.argv[1:]])
