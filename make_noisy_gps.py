"""Write more noise draws of the degraded drives: processed_data/<drive>_outages_s<seed>/ (gps.csv, meta.json).

The sections are those of [1] (make_noisy_gps.py --sections in the BTP1 repository): 76.2 m of travel at 25,
50 and 75 % of the path, about 5 m and 15 m of added white noise and a complete outage. The placement is fixed
by the path; the seed draws the noise. Seed 0 reproduces the drives of [1] exactly (checked on every run of
this script), so seeds 1, 2, ... are further noise realisations of the same experiment. The IMU and ground
truth come from the clean drive; meta.json keeps every field of the seed-0 drive (platform, motion model) and
replaces the section record.

The own-rig car drives (TIMED) have no drive in [1]: their seed 0 is written here too, and their sections are
matched to the car's speed: each covers the distance the car travels in SECTION_S seconds at its average speed
over the drive (path length / duration; about 450-600 m), instead of 76.2 m. At 9-13 m/s, 76.2 m takes 6-8 s,
only 3-4 fixes at the rig's 0.5 Hz GNSS, too short for the condition detector's 15 s window. Each is centred
where [1] centres its section (25, 50 and 75 % of the path), and a section that would start less than
MIN_GAP_S after the previous one ends is moved later along the path (car C's outage, which would otherwise
start 5 s after its 15 m section). Their GPS velocity (east, north; the rig has no vertical) gets
the same added noise.

    python make_noisy_gps.py                 # the reported draws (qrlib.config.SEEDS) of every drive
    python make_noisy_gps.py --seeds 6 7
"""
import argparse
import json
import zlib

import numpy as np
import pandas as pd

import ekf
from ekf.data import PROCESSED_DIR
from qrlib import config as C

SECTION_M = 76.2
SECTIONS = ({"kind": "noise", "sigma_h_m": 5.0, "at": 0.25},
            {"kind": "noise", "sigma_h_m": 15.0, "at": 0.50},
            {"kind": "outage", "at": 0.75})
SECTION_S = 50.0                 # TIMED sections: the car's average speed x this, in metres of travel
SHARED_UP_TO = 20                # draws 1-20 were seeded by the draw number alone, so every drive got the same noise
                                 # values; they are kept as written. Later draws also seed by the drive (noise_seed).
MIN_GAP_S = 30.0                 # clean GPS between two TIMED sections, at least the recovery period
# Fields added to a TIMED drive's meta. A car without a known IMU mount: the ground-vehicle model only for the
# gyro bias from the static start (no NHC, no ZUPT, as on the home drive), and a car's top speed for the
# displacement gate. Car A is already moving when its recording starts (its first 10 s, with a 17 deg/s turn, are
# cut from processed_data/rig/carA; the originals are in its untrimmed/), and car B's start is not still either
# (gyro 10-25 deg/s from 2 to 8 s while the GNSS reads 0 m/s; it rolls off at ~7 s), so both take their
# static-start statistics (THETA0's IMU noise, the initial gyro bias) from car C: the same rig and sensor, still
# for its first 12 s (gyro 1-5 deg/s), recorded 25 and 15 min later.
_CAR = {"platform": "ground_vehicle", "nhc": False, "zupt": False, "max_speed_ms": 30.0}
TIMED = {"rig/carA": {**_CAR, "static_start_from": "rig/carC"}, "rig/carB": {**_CAR, "static_start_from": "rig/carC"},
         "rig/carC": _CAR}


def base_of(drive):
    """'inavwhu/street00_outages_s0' -> 'inavwhu/street00'."""
    return drive.rsplit("_outages_s", 1)[0]


def noise_seed(base, seed):
    return seed if seed <= SHARED_UP_TO else [seed, zlib.crc32(base.encode())]


GM_TAU_S = 30.0


def position_noise(model, rng, axis, t, t0, t1):
    """Added position error (n fixes x 3) of one noise section; every model has white's per-axis std `axis`
    (ramp: RMS over the section)."""
    n = len(t)
    if model == "white":
        return rng.normal(0.0, 1.0, (n, 3)) * axis
    if model == "t3":                                  # Student-t nu=3 has std sqrt(3)
        return rng.standard_t(3, (n, 3)) / np.sqrt(3.0) * axis
    if model == "gm":                                  # 1st-order Gauss-Markov per axis, started stationary
        w = rng.normal(0.0, 1.0, (n, 3))
        x = np.empty_like(w)
        x[:1] = w[:1]
        for k in range(1, n):
            phi = np.exp(-(t[k] - t[k - 1]) / GM_TAU_S)
            x[k] = phi * x[k - 1] + np.sqrt(1.0 - phi ** 2) * w[k]
        return x * axis
    ang = rng.uniform(0.0, 2.0 * np.pi)                # ramp: slow bias, linear 0 -> sqrt(3) sigma_h
    dirn = np.array([np.cos(ang), np.sin(ang), rng.choice([-1.0, 1.0])])
    return np.sqrt(3.0) * ((t - t0) / (t1 - t0))[:, None] * dirn * axis * [np.sqrt(2.0), np.sqrt(2.0), 1.0]   # RMS: x,y sigma_h; z axis[2]


def draw(base, seed, model="white"):
    """The degraded GPS of `base` for `seed` and its section record (the algorithm of [1])."""
    data = ekf.load_data(base, processed_dir=PROCESSED_DIR)
    t, p = data["t_true"], data["p_true"][:, :2]
    s = np.r_[0.0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    gps = pd.read_csv(PROCESSED_DIR / base / "gps.csv")
    rng = np.random.default_rng(noise_seed(base, seed))
    keep = np.ones(len(gps), bool)
    has_vel = bool(np.isfinite(gps[["ve", "vn", "vu"]].to_numpy()).all()) or base in TIMED   # NaN vu stays NaN

    def err(mask):
        tf, pf = gps["t"].to_numpy()[mask], gps.loc[mask, ["e", "n"]].to_numpy()
        if not len(tf):
            return float("nan")
        e = np.hypot(*(pf[:, i] - np.interp(tf, data["t_true"], data["p_true"][:, i]) for i in range(2)))
        return float(np.sqrt(np.mean(e ** 2)))

    out, t_prev = [], -np.inf
    for sec in SECTIONS:
        if base in TIMED:
            length = s[-1] / (t[-1] - t[0]) * SECTION_S
            s0 = max(sec["at"] * s[-1] - length / 2, float(np.interp(t_prev + MIN_GAP_S, t, s)))
            s1 = s0 + length
            t0, t1 = (float(v) for v in np.interp([s0, s1], s, t))
            t_prev = t1
        else:
            s0, s1 = sec["at"] * s[-1] - SECTION_M / 2, sec["at"] * s[-1] + SECTION_M / 2
            t0, t1 = (float(v) for v in np.interp([s0, s1], s, t))
        inside = ((gps["t"] >= t0) & (gps["t"] <= t1)).to_numpy()
        raw = err(inside)
        if sec["kind"] == "noise":
            axis = sec["sigma_h_m"] / np.sqrt(2) * np.array([1.0, 1.0, 1.5])
            gps.loc[inside, ["e", "n", "u"]] += position_noise(model, rng, axis, gps["t"].to_numpy()[inside], t0, t1)
            if has_vel:
                gps.loc[inside, ["ve", "vn", "vu"]] += rng.normal(0.0, 0.1 * sec["sigma_h_m"], (inside.sum(), 3))
            degraded = err(inside)
        else:
            keep &= ~inside
            degraded = float("nan")
        out.append({**sec, "t_start_s": t0, "t_end_s": t1, "duration_s": t1 - t0, "start_m": float(s0),
                    "length_m": float(s1 - s0), "n_fixes": int(inside.sum()), "raw_gps_rmse_h_m": raw,
                    "degraded_gps_rmse_h_m": degraded,
                    **({"model": model} if model != "white" and sec["kind"] == "noise" else {})})
    return gps[keep], out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--seeds", type=int, nargs="+", default=list(C.SEEDS))
    ap.add_argument("--noise", choices=C.NOISE_MODELS, default="white", help="GPS error model of the noise sections; "
                    "non-white draws go to <base>_<model>_s<seed>")
    ap.add_argument("--drives", nargs="+", default=[d for d in C.DATASETS if d.endswith("_outages_s0")])
    a = ap.parse_args()
    for drive in a.drives:
        base = base_of(drive)
        ref = PROCESSED_DIR / f"{base}_outages_s0"
        seeds = list(a.seeds)
        tag = "outages" if a.noise == "white" else a.noise
        if base in TIMED:                              # no drive of [1]: seed 0 (the development draw) too
            seeds = sorted({0, *seeds} if a.noise == "white" else seeds)
            meta0 = {**json.loads((PROCESSED_DIR / base / "meta.json").read_text()), **TIMED[base],
                     "derived_from": base,
                     "gps_sections": {"duration_s": SECTION_S, "note": "sections by duration, not 76.2 m of "
                                      "travel (make_noisy_gps.py TIMED)"}}
        else:
            g0, _ = draw(base, 0)                      # seed 0 must reproduce the drive of [1] exactly
            old = pd.read_csv(ref / "gps.csv")
            if g0.shape != old.shape or not np.allclose(g0.to_numpy(float), old.to_numpy(float), equal_nan=True):
                raise SystemExit(f"{base}: seed 0 does not reproduce {ref}; not writing other draws")
            meta0 = json.loads((ref / "meta.json").read_text())
        for seed in seeds:
            gps, sections = draw(base, seed, a.noise)
            new = PROCESSED_DIR / f"{base}_{tag}_s{seed}"
            new.mkdir(parents=True, exist_ok=True)
            gps.to_csv(new / "gps.csv", index=False)
            meta = {**meta0, "id": f"{base}_{tag}_s{seed}", "gps_samples": int(len(gps)),
                    "gps_sections": {**meta0["gps_sections"], "seed": seed, "noise_seed": noise_seed(base, seed),
                                     "sections": sections}}
            (new / "meta.json").write_text(json.dumps(meta, indent=2))
            print(f"{new.relative_to(PROCESSED_DIR)}: " + "; ".join(
                f"{x['kind']} {x['n_fixes']} fixes, GPS {x['raw_gps_rmse_h_m']:.2f} -> {x['degraded_gps_rmse_h_m']:.2f} m"
                for x in sections))


if __name__ == "__main__":
    main()
