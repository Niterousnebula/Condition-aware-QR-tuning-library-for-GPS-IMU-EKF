"""Rebuild processed_data/rig/car{A,B,C} with each GPS fix's own speed and course.

The rig logger wrote a fix when its GGA sentence arrived, before that epoch's RMC sentence, so gps.csv holds the
speed and course of the fix before (2 s old at 0.5 Hz). This pairs every fix with the RMC of its own UTC time from
gps_nmea.csv and runs the drive adapter of [1] again: the velocity channel changes, and the ground truth with it
(its place along the road uses the speed). The IMU is the same. Car A keeps its 10 s cut. Afterwards write the
noise draws: python make_noisy_gps.py (and --noise gm, ramp, t3).

    python fix_rig_speed.py [path of the BTP1 repository, default D:/EKF; it is only read]"""
import json
import shutil
import sys
import tempfile
from pathlib import Path

import pandas as pd

from ekf.data import PROCESSED_DIR

KNOT = 0.514444                                          # m/s


def own_speed(raw):
    """gps.csv with speed_mps and course_deg from the RMC of each fix's own UTC time."""
    gps, nmea = pd.read_csv(raw / "gps.csv"), pd.read_csv(raw / "gps_nmea.csv")
    s = nmea.sentence[nmea.sentence.str.contains("RMC") & (nmea.checksum_ok == 1)]
    rmc = s.str.split(",", expand=True).drop_duplicates(1).set_index(1)
    utc = gps.gps_utc.str.replace(":", "")
    if not utc.isin(rmc.index).all():
        raise SystemExit(f"{raw}: {(~utc.isin(rmc.index)).sum()} fixes have no RMC sentence of their own")
    gps["speed_mps"] = utc.map(pd.to_numeric(rmc[7], errors="coerce")) * KNOT
    gps["course_deg"] = utc.map(pd.to_numeric(rmc[8], errors="coerce"))
    return gps


def trim(src, dst, cut_s):
    """The drive without its first cut_s seconds, times from the first kept IMU sample."""
    d = {f: pd.read_csv(src / f"{f}.csv") for f in ("imu", "gps", "gt")}
    t0 = d["imu"].t[d["imu"].t >= cut_s].iloc[0]
    for f, x in d.items():
        x = x[x.t >= t0].copy()
        x["t"] -= t0
        x.to_csv(dst / f"{f}.csv", index=False)
        d[f] = x
    return {"imu_samples": len(d["imu"]), "gps_samples": len(d["gps"]), "gt_samples": len(d["gt"]),
            "imu_duration_s": float(d["imu"].t.iloc[-1])}


def main():
    btp1 = Path(sys.argv[1] if len(sys.argv) > 1 else "D:/EKF")
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(btp1))
    from data_pipeline import core
    with tempfile.TemporaryDirectory() as tmp:
        for car in ("carA", "carB", "carC"):
            raw, built = Path(tmp) / "raw" / "rig" / car, Path(tmp) / "out" / "rig" / car
            shutil.copytree(btp1 / "raw_data" / "rig" / car, raw)
            own_speed(raw).to_csv(raw / "gps.csv", index=False)
            core.write(core.load(f"rig/{car}", raw_root=Path(tmp) / "raw"), out_root=Path(tmp) / "out")
            out = PROCESSED_DIR / "rig" / car
            old, new = (json.loads((p / "meta.json").read_text()) for p in (out, built))
            meta = {**old, **{k: new[k] for k in ("gt_osm_matching", "gnss_fixes_dropped", "gps_origin_lat_lon_alt",
                                                  "imu_samples", "gps_samples", "gt_samples", "imu_duration_s") if k in new},
                    "gps_speed": "each fix's own RMC sentence (fix_rig_speed.py)"}
            if "start_trim" in old:
                full = out / "untrimmed"
                for f in built.iterdir():
                    shutil.copy2(f, full / f.name)
                meta.update(trim(built, out, old["start_trim"]["cut_s"]))
            else:
                for f in ("imu", "gps", "gt"):
                    shutil.copy2(built / f"{f}.csv", out / f"{f}.csv")
            (out / "meta.json").write_text(json.dumps(meta, indent=2))
            print(f"rig/{car}: {meta['gps_samples']} fixes, {meta['gt_samples']} truth samples")


if __name__ == "__main__":
    main()
