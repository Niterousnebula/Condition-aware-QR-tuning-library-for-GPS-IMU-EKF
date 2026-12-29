"""Every setting of the Q/R library pipeline."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "results" / "main"          # the main scenario; ablations in results/<name>/
# Standard tuning as in [1]: for these builders the static entry ("Static (gwo)", one Q/R for the whole drive, plain
# displacement gate) takes the best score (no CLOSE_TOL), so it is the optimizer as published. Their library and online
# update use the full suite ("Library + online update (gwo)" = the full GWO system).
PLAIN_STATIC = ("gwo", "bo")
TRACE_HZ = 10.0                  # traces saved for the figures
# Seed 0 (noise draw 0, the drives of [1]) was the development draw: every design choice was made on it, and
# draws 1-20 ran under earlier designs (6-10 with half their noise power colored, since dropped; 11-15 showed
# the hard jump gate's failure, and the soft gate below was found on them; 16-20 ran this suite on 2026-12-09,
# and the LLM's wide start and the plain default EKF came after looking at them). Draws 1-20 also gave every
# drive the same noise values (make_noisy_gps.SHARED_UP_TO). Draws 21-25 (2026-12-13 design, all four noise models)
# won 39 of 60 cells; their losses led to the drift gate, CLOSE_TOL and the corrected rig GPS speed, developed on
# draws 101-105. The reported runs use draws 26-30, written the day before this design was frozen (2026-12-21); no choice used them.
# Stamped into every run folder (run.json); a folder with another stamp counts as not done, so results of an
# older design are never mixed into the tables. Change it whenever a change alters results.
DESIGN = "2026-12-21 drift gate, closest-to-THETA0 pick, corrected rig GPS speed, draws 26-30"
SEEDS = (26, 27, 28, 29, 30)     # python -m qrlib --seeds; each seed reruns every builder (LLM sampling too)
# seed k runs on noise draw k of the degraded sections (make_noisy_gps.py, data.draw_of), so the spread over
# seeds covers the GPS noise, not only the search

# Paper 1's benchmark drives (D:\EKF main.py, scenario "benchmark"): the two iNav-WHU drives with their degraded
# GPS sections (~5 m, ~15 m, full outage at 25/50/75 % of the path) and the three car drives of our own rig (IMU
# 100 Hz, GNSS 0.5 Hz; sections matched to the car's speed, make_noisy_gps.py TIMED). ETH is left out as in
# paper 1: any outage long enough to matter (65-130 s for 76.2 m of its slow flight) drifts by hundreds of metres.
# An earlier home drive is not used: its IMU hung loose off the board and its reference was a phone track.
DATASETS = ("inavwhu/playground00_outages_s0", "inavwhu/street00_outages_s0", "rig/carA_outages_s0", "rig/carB_outages_s0", "rig/carC_outages_s0",
            "ppc/nagoya_run1", "urbannav/odaiba_660_1241")   # the last two: real GPS only, no sections

# Train = start .. midway between the end of the 5 m section and the start of the 15 m section; test = rest
SPLIT_FRAC = 0.375      # a drive without sections (PPC, UrbanNav: real GPS only) splits here, about where the
                        # sectioned drives split (between their 25 % and 50 % sections)
SPLIT_AFTER_SECTION = 0          # index of the last section inside the training part

# Search space (log10) around THETA0. R (the GPS, which is what changes between conditions): +- 3 decades; the
# D:\EKF benchmark's +- 2 caps iNav-WHU's log_r_xy at 1.78, while on its 15 m sections the truth's best is
# ~2.8-3.0. Q (the IMU): +- 3 decades, as in paper 1. A GPS-only score sees Q's effect
# (coasting) only in part and its picks at +- 3 could drift 35-37 m in 30 s without GPS on iNav-WHU (12-16 m at
# +- 1; coast_check in score_check.py, a standalone design check outside main.py); CLOSE_TOL guards against it. At +- 1 GWO's car entries sat on
# the bounds (gyro PSD +1, gyro bias walk -1) in 7 of 9 searches, so the range was binding. --narrow-q: +- 1.
Q_SPAN, R_SPAN = 3.0, 3.0
PARAM_NAMES = ("log_q_acc", "log_q_gyro", "log_q_ba", "log_q_bg", "log_r_xy", "log_r_z", "log_r_vel")
PARAM_MEANING = ("accelerometer white noise PSD, (m/s^2)^2/Hz per axis", "gyroscope white noise PSD, (rad/s)^2/Hz per axis",
                 "accelerometer bias random walk PSD, (m/s^2)^2/s per axis",
                 "gyroscope bias random walk PSD, (rad/s)^2/s per axis",
                 "GPS horizontal position noise variance, m^2 per axis (east, north)",
                 "GPS vertical position noise variance, m^2", "GPS velocity noise variance, (m/s)^2 per axis")
GATE = "fix"                     # displacement plausibility gate (the only gate used):
GATE_VMAX = 6.0                  # a fix within GATE_VMAX * dt + GATE_MARGIN of the last accepted one is plausible;
GATE_MARGIN = 25.0               # m/s and m (ETH's ground truth tops out near 5 m/s; its raw fixes are off by <= 25 m)

# Vehicle motion model, for drives whose meta says platform "ground_vehicle" (iNav-WHU; the rig cars set nhc and
# zupt false in their meta: the IMU mounting is not known well enough; PPC and UrbanNav set only zupt).
# Non-holonomic constraint: the velocity in the vehicle frame has no lateral and no vertical part, a pseudo-
# measurement at NHC_HZ with noise NHC_SIGMA (m/s); the lateral noise also grows with speed by the mounting's yaw
# uncertainty (meta mount_yaw_sd_deg: v sin(sd)). Zero-velocity update (meta zupt): while an IMU-only detector
# says the vehicle stands still (gyro and accelerometer std over STILL_WINDOW_S below STILL_FACTOR x their values
# at the static start), velocity = 0 with ZUPT_SIGMA. The gyro bias starts at the static start's mean rate.
# None of this is tuned by the library: it is part of the filter, the same for every method.
NHC_HZ, NHC_SIGMA = 10.0, 0.3
ZUPT_SIGMA = 0.05
STILL_WINDOW_S, STILL_FACTOR = 1.0, 2.0
STATIC_START_S = (1.0, 8.0)      # the static start used for the stop thresholds and the initial gyro bias

# GPS condition detector (GPS fixes only, causal)
DECIDE_S = 1.0                   # a decision every second
COND_WINDOW_S = 15.0             # fixes of the last 15 s
COND_MIN_FIXES = 6
OUTAGE_GAP_S = 2.0               # no fix for max(2 s, 5 nominal intervals) -> outage
OUTAGE_GAP_INTERVALS = 5
RECOVERY_S = 30.0                # the first 30 s after an outage
NOISE_BINS = (("nominal", 2.5), ("moderate", 8.0), ("heavy", 25.0), ("extreme", float("inf")))  # sigma_h upper edges, m
HYSTERESIS = 1.2                 # the window keeps its bin until sigma_h leaves it by 20 % (iNav's 15 m noise sits
                                 # at ~20 m, near the 25 m edge, and flickered into extreme)
HOLD_S = 2.0                    # a cleaner noise condition must hold this long before the library switches back
# Plausibility trigger: at least JUMP_Y of the last JUMP_N fixes jump off the line through the two fixes before
# them by more than a noisier bin's edge (in sigma_h units) -> switch to that bin at once. JUMP_N = 0: off
JUMP_N, JUMP_Y = 7, 4
# Jump gate (soft): under a noise condition in JUMP_GATE_LABELS, every fix is fused with its GPS variance raised
# to at least the noise its own jump implies (per axis jump^2 / 2 horizontally, (1.5 jump)^2 / 2 vertically; the
# GPS velocity keeps its R). At 10 Hz a clean fix barely changes (its jump is the drive's own small noise); at
# the rig's 0.5 Hz a turn alone makes a clean fix jump several metres, so those fixes get less weight too. The first
# noisy fixes of a section, which arrive before the detector can say so, get a large R at once instead of the
# entry's small one. It replaces a hard gate (drop a fix beyond the 99 % jump at the bin edge), which on draws
# 11-15 let 1-4 m jumps through at a 5 cm R on iNav (velocity kicked by ~3 m/s, 15 m section up to 99 m) and on
# the rig (0.5 Hz fixes, no motion model) dropped every fix for 8-10 s at the onset (drift ~110 m). Heavy and
# extreme are not gated: their settings already give the fixes little weight.
# Used by the library methods and their search; the baseline and static settings keep the plain gate.
R_VERT = 1.5                     # vertical GPS noise / horizontal, for every R floor (data.r_floor) and the jump gate
JUMP_GATE_LABELS = ("nominal", "moderate")
SEVERITY = ("nominal", "moderate", "heavy", "extreme")
# Drift gate: a GPS error that drifts slowly (correlated, ramp) has no jitter, so the detector calls it nominal. A
# reference filter (THETA0 with the GPS position variances DRIFT_R decades up, so it follows the IMU and the motion
# model and GPS only slowly; it rejects a fix farther than DRIFT_MARGIN + DRIFT_RATE x (time since its last accepted
# fix) from its prediction) measures each fix's distance d from that prediction. Through the jump gate the fix then
# gets a variance of at least d^2 / 2 per horizontal axis x DRIFT_TAU / fix interval: an error that lasts DRIFT_TAU
# is the same one in that many fixes, so together they may weigh as one. Only on drives with the non-holonomic
# constraint: without it the IMU drifts faster than the GPS error and cannot judge it. GPS and IMU only, causal.
# DRIFT_TAU: the drives' own GPS error stays correlated for 20-40 s. Set on development draws 101-103.
DRIFT_R, DRIFT_MARGIN, DRIFT_RATE, DRIFT_TAU = 3.0, 3.0, 0.3, 30.0

# GPS-only score with simulated dropouts: in the scoring windows of the entries that must coast (nominal, recovery,
# the one-setting entry; build.search) the fixes from 5 to 10 s into each 15 s are hidden, so the score also measures the prediction after coasting on the IMU (what Q decides)
SCORE_KIND = "innovation"        # "innovation": |z - p_pred|; "delta" (ablation): GPS displacement vs predicted;
# "truth" (--truth variant): position error against the ground truth, for the GPS-only vs truth table
# displacement. The delta score was no better in two seed-0 ablations (2026-11-26, -28), so innovation it is.
# No NIS (consistency) term: GPS error drifts slowly, so NIS against GPS is low for every setting in range and
# a term pushing it to 1 only lowered Q, costing up to 15 % true error in R/Q sweeps on the training windows.
SCORE_DROPOUT = True
# The pick of an offline search: of the candidates within CLOSE_TOL of the best score, the one closest to THETA0
# (build.closest). The GPS-only score is nearly flat in Q on several drives (iNav-WHU: 0.25 at its best, 0.28 at
# THETA0), so the plain best had Q up to 3 decades off at random, and a too large Q follows a drifting GPS again.
# Set on development draws 101-103 (5, 10 and 20 % tried, 20 % best); it replaced a re-rank of the near-best by their
# drift over a 30 s coast. Offline searches only (the online update searches R alone). --no-close: off (ablation).
CLOSEST, CLOSE_TOL = True, 0.20
# The coasting drift shown to the LLM (LLM_config.COAST_SHOW), GPS only: from each window's start SLOW_ON_S with GPS,
# SLOW_GAP_S with every fix hidden, then |fix - prediction| over the next SLOW_EVAL_S.
SLOW_ON_S, SLOW_GAP_S, SLOW_EVAL_S = 10.0, 30.0, 2.0
SCORE_DROP_EVERY, SCORE_DROP_AT, SCORE_DROP_S = 15.0, 5.0, 5.0

# Score windows and budgets
WINDOW_S = 30.0                  # each candidate is scored on windows of 30 s
MAX_WINDOWS = 6                  # per condition (offline)
MIN_WINDOW_S = 15.0              # a shorter run of one condition is not used
BUILD_ROUNDS, BUILD_K = 8, 8     # offline build and the static entry: 8 rounds of 8 proposals (+ seeds)
# The offline searches of every builder and every noise draw of a drive run in lockstep, one batched rollout per
# round for all of them (evaluate.prebuild, runner.Lockstep), as paper 1 ran its seeds side by side. GWO and BO
# on the GPU (~1,000 filters per pass); the LLM alone on the CPU (~80 filters per pass, faster there), its
# replies coming at the same time from the server's parallel slots. Same scores up to rounding.
BATCH_BUILD = True
# Drives run side by side, one process each (python -m qrlib --jobs): the single-filter runs (reference, test
# part, online update) are sequential CPU work, and the LLM server answers 8 requests at once ~5x faster than
# one after another. Each process gets an equal share of the CPU threads.
PARALLEL_DRIVES = 5
# Initialization mode (default): the library is built during the drive, from its start to the split, causally.
# Each time a condition completes a new WINDOW_S window (its first MAX_WINDOWS), its entry is re-tuned with
# INIT_ROUNDS rounds of BUILD_K on its windows so far, and used from then on. INIT_MODE = False: offline build.
INIT_MODE = False                # offline build on the training part (default); True: --init-mode ablation
INIT_ROUNDS = 2
# Online update. From the first decision of an unseen noise condition its R is set at once from the detector's
# noise estimate (per-axis horizontal variance >= sigma_h^2 / 2, the latest of the slow
# window's and the trigger's estimates within the run; vertical 1.5x), on top of the fallback rule; after UPDATE_S
# the search refines it on those UPDATE_S seconds; the refined entry takes effect after the search's measured
# compute time.
UPDATE_S = 20.0                  # online: an unseen condition is tuned on its first 20 s
# (the instant R covers those 20 s). The update searches R only (Q stays at the setting
# in force: tens of noisy fixes cannot judge the IMU's noise), and once found, the filter re-processes that
# window with the new setting, so it is used from the state it was scored from (causal fixed-lag re-filtering).
UPDATE_RECOVERY_S = 20.0         # recovery lasts RECOVERY_S = 30 s and its GPS is clean: 20 s suffice
# The online R search stays within +- UPDATE_R_SPAN decades of the R in force (the instant entry): unbounded
# (+- R_SPAN around THETA0) it picked R at +3 on 20 s of heavy noise, i.e. GPS off, and the filter drifted.
UPDATE_R_SPAN = 1.0
# How far a noise condition's online R may rise above the instant R. Without motion updates (ETH: aerial; home:
# mount too uncertain for NHC) not at all: the GPS-only score on 20 s favours a larger R, and the filter then
# drifts (home, cap +1: 15 m section 18.6 m, normal GPS 8.8 m; cap 0: 17.2 m, 7.2 m; seed 0, LLM). With NHC /
# ZUPT the filter coasts well and a larger R pays off: +0.5 keeps the +1 cap's gain on iNav-WHU (street LLM
# 3.47 m vs 4.24 m at cap 0) without its worst picks.
UPDATE_R_UP = 0.0
UPDATE_R_UP_MOTION = 0.5
UPDATE_ROUNDS, UPDATE_K = 3, 8
SEED = 0
NOISE_MODELS = ("white", "gm", "ramp", "t3")
NOISE_MODEL = "white"          # GPS error model of the noise sections (python -m qrlib --noise); draws: make_noisy_gps.py
# The builders' own settings are in GWO_config.py, BO_config.py and LLM_config.py at the repository root.
