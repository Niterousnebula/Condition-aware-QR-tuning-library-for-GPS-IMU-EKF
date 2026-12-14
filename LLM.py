"""The LLM builder for condition-aware GPS-IMU EKF Q/R tuning: an OPRO-style proposer (the model sees the scored
history and proposes new settings) and its client, a llama-server on this machine. Only LLM.py and LLM_config.py are LLM-specific (paper 1's layout: one file and one config per
optimizer); the filter, the scores and the library search are imported from qrlib. Run from the repository root,
with the server running (main.py starts it; LLM_config.py shows the command), e.g.:
    python LLM.py --seeds 11 --datasets rig/carC_outages_s0
which is python -m qrlib --builders llm ... (results in results/main/seed_<s>/<drive>/).
"""
import json
import sys
import time
import urllib.request

import numpy as np
from scipy.stats import qmc

import LLM_config as cfg
from qrlib import config as C

SYSTEM = ("You are an expert in Kalman filter tuning for GPS/IMU navigation. You propose noise settings for an "
          "extended Kalman filter, see how they score, and propose better ones. Reply with JSON only: a short "
          "reasoning (at most four sentences) about what the GPS condition and the scores imply, then the settings.")


# --- the client ---
def check_server():
    """Raise a clear error when the configured llama-server is not answering."""
    base = cfg.URL.split("/v1/")[0]
    try:
        with urllib.request.urlopen(base + "/health", timeout=5) as r:
            ok = r.status == 200
    except Exception:                                        # noqa: BLE001 - any failure means "not running"
        ok = False
    if not ok:
        raise RuntimeError(f"no LLM server at {base} (start llama-server first, see URL in LLM_config.py)")


def chat(system, user, seed, temperature, schema):
    """One sampled reply from llama-server's OpenAI-compatible endpoint on this machine (nothing leaves it),
    decoded under the JSON schema's grammar, so it always parses. Returns (text, n_prompt, n_new); after
    cfg.RETRIES failed attempts ("", 0, 0), which the proposer counts as unparsed."""
    body = {"model": cfg.MODEL, "temperature": float(temperature), "top_p": cfg.TOP_P, "seed": int(seed),
            "max_tokens": int(cfg.MAX_NEW_TOKENS), "chat_template_kwargs": {"enable_thinking": bool(cfg.THINKING)},
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "response_format": {"type": "json_schema", "json_schema": {"name": "settings", "schema": schema}}}
    req = urllib.request.Request(cfg.URL, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    for attempt in range(cfg.RETRIES + 1):          # a slow or dropped call must not end an overnight run
        try:
            with urllib.request.urlopen(req, timeout=cfg.TIMEOUT_S) as r:
                out = json.loads(r.read())
            use = out.get("usage", {})
            return (out["choices"][0]["message"].get("content") or "", int(use.get("prompt_tokens", 0)),
                    int(use.get("completion_tokens", 0)))
        except Exception as e:                          # noqa: BLE001 - timeout, connection reset, bad JSON
            print(f"    LLM call failed ({type(e).__name__}: {e}); attempt {attempt + 1} of {cfg.RETRIES + 1}",
                  flush=True)
    return "", 0, 0


# --- the proposer ---
def _fmt(theta, free):
    return "[" + ", ".join(f"{v:.2f}" for v in np.asarray(theta)[free]) + "]"


def _jitter_unique(cands, tried, info, rng, tol=0.05):
    out = []
    for c in cands:
        c = info["clip"](c)
        for _ in range(5):
            if all(np.abs((c - t)[info["free"]]).max() > tol for t in tried + out):
                break
            c = info["clip"](c + rng.normal(0, 0.15, len(c)) * info["free"])
        out.append(c)
    return out


class Proposer:
    """OPRO-style: the model sees the scored history and proposes new settings. The proposed builder adds four
    things a plain metaheuristic has no use for: (1) the reply is decoded under a JSON schema, so every proposal
    parses; (2) explore, then refine: the temperature falls from LLM_TEMPERATURE to
    LLM_TEMP_END over the rounds and the prompt asks for bold moves early and small steps late; (3) a trust
    region in the later rounds (after LLM_TR_START of the rounds): the box shrinks around the best setting by
    LLM_TR_SHRINK per round, the model proposes inside it, and LLM_TR_LOCAL_SHARE of the round's budget are
    local Gaussian steps inside it; (4) the slow loop's coasting drift of the best candidates is shown next to
    their score (build.search fills h["coast"]), so the model weighs outages as well as the GPS score;
    (5) a wide start: cfg.WIDE_START of round 1 is a Latin hypercube over the whole box, as BO's first round,
    since the seeds alone (THETA0 and the library entries) kept the model's proposals near THETA0."""
    name = "llm"

    @staticmethod
    def phase(history, info):
        R = max(1, int(info.get("rounds", 1)))
        r = max(h["round"] for h in history) + 1                    # the round being proposed (1..R)
        frac = (r - 1) / max(1, R - 1)
        temp = cfg.TEMPERATURE + (cfg.TEMP_END - cfg.TEMPERATURE) * frac
        r_tr = int(np.ceil(cfg.TR_START * R)) + 1                  # first trust-region round
        tr = R > 1 and r >= r_tr
        radius = max(cfg.TR_MIN, cfg.TR_RADIUS0 * cfg.TR_SHRINK ** (r - r_tr)) if tr else None
        return r, R, temp, radius

    def prompt(self, history, K, info, lo, hi, refine):
        free = info["free"]
        names = [n for n, f in zip(C.PARAM_NAMES, free) if f]
        lines = [f"- {n}: {m}, default {d:.2f}, allowed [{a:.2f}, {b:.2f}]"
                 for n, m, d, a, b, f in zip(C.PARAM_NAMES, C.PARAM_MEANING, info["theta0"], lo, hi, free) if f]
        vel = "with" if info["has_vel"] else "without"
        best = sorted(history, key=lambda h: h["score"])[:cfg.HISTORY]
        coast = any("coast" in h for h in best)

        def row(h):
            d = {"setting": json.loads(_fmt(h["theta"], free)),
                 "score": round(float(h["score"]), 3) if np.isfinite(h["score"]) else "diverged"}
            if "coast" in h:
                d["coast_drift_m"] = round(float(h["coast"]), 2) if np.isfinite(h["coast"]) else "diverged"
            return json.dumps(d)
        tried = "\n".join(row(h) for h in best)
        lib = ""
        if info.get("library"):
            lib = "Settings already chosen for other GPS conditions of this drive:\n" + "\n".join(
                f"- {lab} (GPS noise ~{e['sigma_h']:.1f} m): {_fmt(e['theta'], free)}, score {e['score']:.3f}"
                for lab, e in info["library"].items()) + "\n\n"
        coast_txt = (f"coast_drift_m (shown for the best settings): how far the filter drifts, in metres, after "
                     f"{C.SLOW_GAP_S:.0f} s without any GPS fix; it decides how the filter bridges GPS outages. "
                     f"Among settings whose scores are within a few percent, prefer the lower coast_drift_m.\n\n"
                     if coast else "")
        task = (f"Refine: the allowed ranges above are a trust region around the best setting. Propose {K} new "
                f"settings inside it, small steps (0.02-0.3 in log10) around the best few, each different from "
                f"those tried." if refine else
                f"Propose {K} new settings, each different from those tried, that you expect to score lower than "
                f"the best. Mix refinements of the best with bolder moves.")
        return (
            f"Filter: 16-state GPS/IMU EKF, {info['imu_hz']:.0f} Hz IMU, {info['gps_hz']:.1f} Hz GPS {vel} "
            f"velocity. Parameters are log10 of variances or PSDs, not of standard deviations: log_r_xy = "
            f"log10(sigma_axis^2), with sigma_axis = sigma_h / sqrt(2) for white GPS noise (e.g. log_r_xy = 1.0 "
            f"means sigma_axis = 3.2 m, 2.0 means 10 m). In this order {names}:\n" + "\n".join(lines) + "\n\n"
            f"GPS condition to tune for: {info['label']}. Estimated horizontal GPS white noise sigma_h = "
            f"{info['sigma_h']:.2f} m (2-axis standard deviation; this receiver's normal level: "
            f"{info['sigma_nominal']:.2f} m). The estimate sees only the fix-to-fix (white) part of the GPS "
            f"error, not slowly varying errors.\n\n" + lib +
            f"Score: RMS in metres of the filter's prediction error against each new GPS fix, over "
            f"{info['n_windows']} window(s) of {info['window_s']:.0f} s in this condition. Lower is better.\n\n"
            + coast_txt + f"Tried so far (best first):\n{tried}\n\n" + task +
            f' Reply in JSON: {{"reasoning": "<at most four sentences>", "settings": [[{", ".join(names)}], ...]}}'
            f" with {len(names)} numbers per setting.")

    @staticmethod
    def schema(K, nf):
        return {"type": "object", "required": ["reasoning", "settings"],
                "properties": {"reasoning": {"type": "string", "maxLength": 600},
                               "settings": {"type": "array", "minItems": K, "maxItems": K,
                                            "items": {"type": "array", "minItems": nf, "maxItems": nf,
                                                      "items": {"type": "number"}}}}}

    def propose(self, history, K, info, rng):
        free = info["free"]
        nf = int(free.sum())
        r, R, temp, radius = self.phase(history, info)
        best = min(history, key=lambda h: h["score"])["theta"]
        lo, hi = np.array(info["lo"], float), np.array(info["hi"], float)
        n_local = 0
        if radius is not None:                                       # trust region around the best
            lo = np.where(free, np.maximum(lo, best - radius), lo)
            hi = np.where(free, np.minimum(hi, best + radius), hi)
            n_local = int(round(K * cfg.TR_LOCAL_SHARE))
        n_wide = int(round(K * cfg.WIDE_START)) if r == 1 else 0
        k_llm = K - n_local - n_wide
        box = lambda th: np.clip(info["clip"](th), lo, hi)
        user = self.prompt(history, k_llm, info, lo, hi, refine=radius is not None)
        t0 = time.time()
        text, n_in, n_out = chat(SYSTEM, user, seed=int(rng.integers(1 << 31)), temperature=temp,
                                 schema=self.schema(k_llm, nf))
        seconds = time.time() - t0
        try:
            vecs = [np.asarray(v, float) for v in json.loads(text)["settings"] if len(v) == nf]
        except Exception:                                            # noqa: BLE001 - empty reply (failed call)
            vecs = []
        parsed = []
        for v in vecs[:k_llm]:
            if not np.all(np.isfinite(v)):
                continue
            th = info["theta0"].copy()
            th[free] = v
            parsed.append(box(th))
        n_parsed = len(parsed)
        while len(parsed) < k_llm:                                   # unusable reply: fill near the best
            parsed.append(box(best + rng.normal(0, 0.3 if radius is None else radius / 2, len(best)) * free))
        for _ in range(n_local):                                     # the trust region's local steps
            parsed.append(box(best + rng.normal(0, radius / 2, len(best)) * free))
        for u in (qmc.LatinHypercube(nf, seed=rng).random(n_wide) if n_wide else []):   # the wide start
            th = np.array(best, float)
            th[free] = lo[free] + u * (hi[free] - lo[free])
            parsed.append(box(th))
        tried = [h["theta"] for h in history]
        c = [box(x) for x in _jitter_unique(parsed, tried, info, rng, tol=0.05 if radius is None else 0.01)]
        return np.array(c), {"prompt": user, "reply": text, "n_parsed": n_parsed, "n_filled": k_llm - n_parsed,
                             "n_asked": k_llm, "n_local": n_local, "n_wide": n_wide, "temperature": temp,
                             "trust_radius": radius, "tokens_in": n_in, "tokens_out": n_out, "seconds": seconds}


if __name__ == "__main__":
    from qrlib.__main__ import main
    main(["--builders", "llm", *sys.argv[1:]])
