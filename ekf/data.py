"""Loading a processed dataset: processed_data/<id>/ (IMU in SI units, GPS and ground truth in ENU, time rebased
to the first IMU sample; a channel a source does not have is NaN). load_data returns one dictionary of numpy arrays:
t_imu, accel, gyro, t_gps, p_gps, v_gps, t_true, p_true, motion, plus the dataset id and its theta0."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = REPO_ROOT / "processed_data"
DEFAULT_DATASET = "eth"


class DatasetNotReady(ValueError):
    """The dataset lacks something a GPS-aided EKF tuned against ground truth needs."""


def load_data(dataset=DEFAULT_DATASET, processed_dir=PROCESSED_DIR, allow_unready=False, require_gt=True):
    """Read processed_data/<dataset>/ into the dictionary the filter uses.

    A dataset that is not processed yet raises FileNotFoundError. One the pipeline marked not
    ekf_ready (no GPS, no ground truth, too short, ...) raises DatasetNotReady, unless
    allow_unready is set, which still needs a GPS file to exist. A ground-truth file is also
    required unless require_gt is False (for plotting a run without scoring it): the ground
    truth arrays are then empty and nothing that scores against them can be used.
    """
    folder = Path(processed_dir) / dataset
    if not (folder / "meta.json").is_file():
        raise FileNotFoundError(f"dataset {dataset!r} is not in {processed_dir}")
    meta = json.loads((folder / "meta.json").read_text())
    # A derived dataset (make_noisy_gps.py) holds only its own gps.csv; IMU and truth come from its source.
    source = Path(processed_dir) / meta["derived_from"] if "derived_from" in meta else folder
    ready = meta.get("ekf_ready", {})
    if not ready.get("ready") and not allow_unready:
        raise DatasetNotReady(f"dataset {dataset!r} is not ready for the EKF: " + "; ".join(ready.get("reasons", [])))
    for name in ("gps", "gt") if require_gt else ("gps",):
        if not ((folder if name == "gps" else source) / f"{name}.csv").is_file():
            raise DatasetNotReady(f"dataset {dataset!r} has no {name}.csv, so the EKF cannot run on it")

    imu = pd.read_csv(source / "imu.csv")
    gps = pd.read_csv(folder / "gps.csv")
    gt_path = source / "gt.csv"
    gt = pd.read_csv(gt_path) if gt_path.is_file() else pd.DataFrame(columns=["t", "e", "n", "u"], dtype=float)
    data = {
        "t_imu": imu["t"].to_numpy(),
        "accel": imu[["ax", "ay", "az"]].to_numpy(),
        "gyro": imu[["wx", "wy", "wz"]].to_numpy(),
        "t_gps": gps["t"].to_numpy(),
        "p_gps": gps[["e", "n", "u"]].to_numpy(),
        "v_gps": gps[["ve", "vn", "vu"]].to_numpy(),
        "t_true": gt["t"].to_numpy(),
        "p_true": gt[["e", "n", "u"]].to_numpy(),
        "motion": gt["motion"].to_numpy() if "motion" in gt.columns else np.full(len(gt), "unknown"),
        "dataset": dataset,
        # top platform speed for the plausibility rule (a car drive sets it; the walking-speed drives keep the default)
        "max_speed_ms": meta.get("max_speed_ms"),
        # vehicle motion model (qrlib.aekf): "ground_vehicle" gets the non-holonomic constraint and, with zupt, the
        # zero-velocity update; imu_to_vehicle rows are the vehicle's forward, right, down axes in the IMU frame
        "platform": meta.get("platform", "unknown"),
        "imu_to_vehicle": np.asarray(meta.get("imu_to_vehicle", np.eye(3)), dtype=float),
        "mount_yaw_sd_deg": float(meta.get("mount_yaw_sd_deg", 1.0)),
        "zupt": bool(meta.get("zupt", False)),
        "nhc": bool(meta.get("nhc", True)),
    }
    if meta.get("static_start_from"):      # a drive that starts moving: the static start of another drive of the
        other = pd.read_csv(Path(processed_dir) / meta["static_start_from"] / "imu.csv")   # same sensor
        other = other[other["t"] < other["t"].iloc[0] + STATIC_WINDOW_S]
        data["static_imu"] = {"t": other["t"].to_numpy(), "accel": other[["ax", "ay", "az"]].to_numpy(),
                              "gyro": other[["wx", "wy", "wz"]].to_numpy()}
    data["theta0"] = dataset_theta0(data, gps, meta)
    return data


THETA0_ETH = np.array([0.2, -3.0, -5.0, -8.0, 1.0, 1.5, 0.0])   # hand-set from the ETH sensor
STATIC_WINDOW_S = 10.0     # every ekf_ready dataset starts at rest (the pipeline checks it)


def dataset_theta0(data, gps, meta):
    """THETA0 for one dataset, from its own sensors, so its search is centred on its own noise.

    ETH keeps the hand-set THETA0 (built from the same statistics). Any other source: white-noise
    densities from the IMU's first STATIC_WINDOW_S seconds (variance x sample interval) and position
    variances from the receiver's reported sigmas (std_e/std_n/std_u) when the GPS file has them.
    The bias random walks and r_vel keep the ETH values. Noise added by make_noisy_gps.py
    (meta["gps_noise"]) is added to R, white and Gauss-Markov alike.
    """
    theta = THETA0_ETH.copy()
    if meta.get("derived_from", meta.get("id", data["dataset"])) != DEFAULT_DATASET:
        st = data.get("static_imu") or {"t": data["t_imu"], "accel": data["accel"], "gyro": data["gyro"]}
        t = st["t"]
        still = t < t[0] + STATIC_WINDOW_S
        dt = float(np.median(np.diff(t)))
        theta[0] = np.log10(st["accel"][still].var(axis=0).mean() * dt)
        theta[1] = np.log10(st["gyro"][still].var(axis=0).mean() * dt)
        if {"std_e", "std_n", "std_u"} <= set(gps.columns):
            theta[4] = np.log10(((gps["std_e"] ** 2 + gps["std_n"] ** 2) / 2).mean())
            theta[5] = np.log10((gps["std_u"] ** 2).mean())
    noise = meta.get("gps_noise", {})
    gm2 = noise.get("gm_sigma_m", 0.0) ** 2
    theta[4] = np.log10(10 ** theta[4] + noise.get("sigma_h_m", 0.0) ** 2 + gm2)
    theta[5] = np.log10(10 ** theta[5] + noise.get("sigma_u_m", 0.0) ** 2 + gm2)
    theta[6] = np.log10(10 ** theta[6] + noise.get("sigma_vel_ms", 0.0) ** 2)
    return theta
