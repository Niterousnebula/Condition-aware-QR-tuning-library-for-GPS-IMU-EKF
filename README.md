# Library-Based, Condition-Aware Q/R Tuning for GPS-IMU Kalman Filters

## Abstract

An extended Kalman filter (EKF) fuses Global Positioning System (GPS) fixes with an inertial measurement unit (IMU). It needs two noise settings: Q for the IMU and R for the GPS. The right values change when the GPS gets worse. Engineers usually tune them once, offline, against a reference trajectory. A vehicle in service has no such trajectory. We build the Suite: a filter that tunes itself from GPS fixes alone. It keeps a library of Q/R settings, one for each GPS condition: nominal, moderate noise, heavy noise, and recovery after an outage. It detects the condition from the geometry of the fixes and switches library entries online. It also checks each fix for a sudden jump and for a slow drift away from the vehicle's momentum, and gives a suspect fix less weight. When it meets a condition with no entry, it sets R from its own noise estimate at once. A short search then refines that entry while the vehicle drives. A GPS-only score ranks every setting: it compares each fix with the filter's prediction, using short simulated dropouts. Among settings with nearly the same score, the one closest to the default wins. No step of building, switching or updating reads the ground truth. Any black-box optimizer (one that sees only scores) can fill the library. We compare three at the same budget: the Grey Wolf Optimizer (GWO), Bayesian optimization (BO), and a 9-billion-parameter large language model (LLM) prompted as an optimizer. We test on two public drives (i2Nav-Robot, 1 Hz GPS, 200 Hz IMU) and three drives from our own rig (0.5 Hz GPS, 100 Hz IMU). Each drive has a 5 m noise section in the training part, and a 15 m noise section and a complete outage in the unseen test part. We use five noise draws that were fixed after the design was frozen. The benchmark covers degraded GPS only: noise and outages. The system sees nothing but GPS and IMU, so under good GPS it has little to correct.

The Suite with a given tuner is called a system: the GWO, BO and LLM systems differ only in the tuner. With the best tuner in each cell, the system beats both raw GPS and the default EKF (THETA0) on the mean root-mean-square error (RMSE) in 12 of 15 cells. Over the 15 cells, the geometric-mean RMSE reduction against the default EKF is 17 % for the LLM system, 17 % for the GWO system and 16 % for the BO system. Against raw GPS, which holds its last fix through the outage, the reductions are 53–54 % for all three. These numbers are for white noise. Over four types of GPS noise (white, heavy-tailed, correlated and ramp; 60 cells), the best system beats both in 39 cells: the gain holds under heavy-tailed noise and vanishes in the 15 m section when the error drifts slowly. The three tuners perform alike, so the gain comes from the Suite, which works with any of them. With five drives, the tests have little power, and the Holm-adjusted p-values (p-values corrected for the number of tests) do not reach 0.05.

**Keywords:** Kalman filter tuning, GNSS/INS integration, noise covariance, adaptive filtering, context-aware
navigation, Bayesian optimization, Grey Wolf Optimizer, large language models.

## 1. Introduction

A GPS fix is right on average but noisy. It can also vanish under bridges, trees and buildings. The IMU is smooth and fast, but its error grows without bound when integrated. An EKF fuses the two. Two matrices set how: Q sets how far the filter trusts its IMU-based prediction, and R sets how far it trusts a fix. If R is too small, the filter follows every noisy fix. If R is too large, it ignores good fixes and drifts.

The best Q and R change with conditions. Clean GPS needs a small R. Noisy GPS needs a large one. An outage needs a Q that limits drift while the filter coasts. Most work tunes one setting for the whole drive. It does so by hand, or with an optimizer that compares the output with a reference trajectory [1]. Two gaps remain. A vehicle in service has no reference trajectory. And one setting must balance clean GPS, noisy GPS and outages.

Adaptive filters close part of the first gap. They re-estimate R (or Q) from the innovations, the gaps between fixes and predictions, as they run [2, 3, 4]. They keep no memory between conditions. A condition that returns is learned again from scratch, and the estimate follows each change with a lag. Context-aware filters close part of the second gap. They classify the GPS condition and change the filter's rules [5, 6]. Their settings are set by hand or learned from labeled data. Their detectors read receiver indicators that not every receiver reports.

This paper follows our earlier study [1]. It keeps the filter of [1] and extends its tuning to changing GPS conditions. It also removes the need for a reference trajectory. We combine the two ideas and need no ground truth, except in the ground-truth-tuned variant (`--truth`, Section 4.4), which serves as a reference. We ask three questions:

- **RQ1.** Does a GPS-only library of Q/R settings lower the error under degraded GPS, compared with the default filter and with one tuned setting for the whole drive? The library is switched by a GPS-only condition detector and extended while driving. The degraded GPS here is an unseen 15 m noise level and a complete outage.
- **RQ2.** At the same number of filter runs, does the choice of tuner matter? We compare an LLM, which reads what each parameter means, with GWO and BO, which treat the parameters as plain numbers.
- **RQ3.** Which parts of the system produce the gain?

Our contributions are the parts of one Suite, and its evaluation:

1. **A GPS-only Q/R library** with online switching and an online update. It holds one setting per GPS condition. It is built offline on the training part and extended while driving. No step uses ground truth.
2. **A condition detector and a plausibility filter that read only the fixes.** The detector estimates the noise from the geometry of the fixes, with a median-based estimate. The plausibility filter tests each fix for a sudden jump and, on drives with a motion model, for a slow drift away from the vehicle's momentum. It down-weights implausible fixes, and it switches to a noisier entry within a few fixes of a noise onset. Neither needs receiver indicators.
3. **A GPS-only score with a guarded pick.** An innovation score, with simulated dropouts, ranks the candidates. It is nearly flat in Q, so of the near-best candidates the one closest to the default setting wins.
4. **A budget-matched comparison of three tuners** (GWO, BO, an LLM) inside the same system.
5. **A held-out protocol.** Noise draws were fixed after the design was frozen. The drive is the statistical unit. Holm-corrected tests were named before the run. The protocol covers two public drives and three of our own.

## 2. Related work

**Offline tuning against a cost.** Search methods tune Q and R offline, against the error to a reference trajectory. Our earlier study [1] compared a genetic algorithm, particle swarm optimization, differential evolution and GWO [7] on the same 16-state filter. GWO was the strongest of the four. Bayesian optimization (BO) tunes a filter against the normalized estimation error squared (NEES), which needs the true state. It can also tune against the normalized innovation squared (NIS), which does not [8, 9]. Abbeel et al. learn the covariances by gradient methods, from data that include the true state [10]. A patent by Goodall and El-Sheimy tunes a GPS-IMU filter by reinforcement learning. It scores the filter by its drift during simulated GPS outages, against a reference solution [11]. Each of these returns one setting for the whole drive. Most need a reference trajectory.

**Noise covariance estimation and adaptive filters.** Mehra estimated Q and R from the correlation of the innovations [2, 12]. Autocovariance least squares made the estimate better posed [13]. Duník et al. surveyed and compared the family [14]. Sage-Husa filters [3] and innovation-based adaptive estimation for GPS-IMU filters [4] re-estimate R as the filter runs, from a moving window or a fading memory. These methods need no ground truth, as ours does. They adapt a few terms of R (or Q). Our method searches a full setting against a score. We compare against a Sage-Husa baseline (Section 4.4).

**Multiple-model and context-aware filters.** The interacting multiple model filter runs a fixed bank of models and mixes them by their likelihoods [15]. Its models are set by hand. Other context-aware GPS-IMU filters read receiver indicators. Zhang and Hsu sort each epoch (each time step) into one of four GPS quality classes. They use a random forest on the receiver's accuracy estimates and satellite count. The forest is trained on labels from the error against ground truth, and R is set per class [5]. Wang et al. scale R by position dilution of precision (PDOP, a measure of satellite geometry), satellite count and a quality factor. They bridge outages with a neural network that predicts the GPS position increments [6]. Filters that gate or down-weight a fix whose innovation is too large [16, 17] test it against the filter's own prediction. That prediction is itself wrong when the filter is mis-tuned.

**Learned filters.** Neural networks predict the Kalman gain [18], the measurement noise of a dead-reckoning filter [19], or the process noise. The last is learned by reinforcement learning, with a reward based on the position error [20]. These methods need training data, mostly with a reference trajectory. Their output is not a setting that a person can read or check.

**LLMs as optimizers.** A large language model (LLM) can act as a black-box optimizer when the scored history is shown in its prompt [21]. This approach is called optimization by prompting (OPRO). LLMs paired with genetic programming have discovered new Kalman filter variants [22]. An LLM-guided search has tuned the noise parameters together with the structure of the update, on radar, lidar and pedestrian-tracking tasks [23]. We found no use of an LLM to tune the Q/R of a GPS-IMU filter.

## 3. Method

![The system](docs/figures/architecture.png)

*Fig. 1. The Suite. Sensor data are processed and THETA0 is set. A tuner (GWO, BO or an LLM) fills the Q/R library of the condition-aware EKF, one entry per GPS condition from nominal to outage. The GPS-only score J ranks every setting, so no step needs ground truth. While driving, the detector picks an entry for each fix, the plausibility filter weighs each fix, and a new condition gets its own entry through the online update. Badges 1–3 mark the three contributions.*

### 3.1 The filter

The state is $x = [p, v, q, b_a, b_g] \in \mathbb{R}^{16}$. It holds position and velocity in a local east-north-up frame, the attitude quaternion, and the accelerometer and gyroscope biases. The IMU drives the prediction:

$$\dot p = v,\qquad \dot v = C(q)\,(\tilde f - b_a) + g,\qquad \dot q = \tfrac12\, q \otimes (\tilde\omega - b_g),
\qquad \dot b_a = w_a,\qquad \dot b_g = w_g .$$

A Q/R setting is seven base-10 logarithms,

$$\theta = (\log q_{f},\ \log q_{\omega},\ \log q_{ba},\ \log q_{bg},\ \log r_{xy},\ \log r_{z},\ \log r_{v}),$$

the white-noise densities of the accelerometer and gyroscope, their bias random walks, and the GPS variances
of horizontal position (per axis), height and velocity. Q follows from the densities and the IMU interval. R
is diagonal, $R = \mathrm{diag}(r_{xy}, r_{xy}, r_z)$, with $r_v$ on the velocity rows when the receiver reports
velocity. THETA0 ($\theta_0$) is the default setting of a drive (Section 4.1). Every search is centered on it.
Each fix $z_k$ updates the filter in Joseph form, which keeps the covariance symmetric and positive:

$$K = P^-H^\top (HP^-H^\top + R)^{-1},\qquad x^+ = x^- + K(z_k - Hx^-),\qquad
P^+ = (I-KH)P^-(I-KH)^\top + KRK^\top .$$

On the i2Nav-Robot drives, the filter also applies the vehicle's motion model. The model assumes no sideways or vertical velocity in the vehicle frame. It also sets zero velocity while an IMU-only detector says the vehicle stands still. On PPC and UrbanNav only this zero-velocity update is on, for every method; without it the filter drifts through the long gaps these cars spend parked. On the rig, these are switched off, because the IMU's mounting is not known well enough. In the systems, in their searches and in the controls, a fix is fused only if it lies within $v_{max}\,\Delta t + 25$ m of the last accepted fix (the distance check of [1]). The default EKF has no such check and fuses every fix, as THETA0 did in [1]. The motion model is part of the filter for every method. The filter (`qrlib/aekf.py`) runs many settings in parallel (batched PyTorch, double precision). When it was written, it matched the reference implementation of [1] to $1.4\times10^{-14}$ m. That reference (a filterpy EKF) is no longer in the repository.

### 3.2 The GPS-only score

**Fast score.** A candidate $\theta$ runs on the windows $W_c$ of condition $c$ (up to six 30 s windows). Each window starts from the state that a THETA0 run with the distance check has at the window start. The score is the root-mean-square horizontal innovation:

$$J(\theta) = \Big(\frac{1}{N}\sum_{k \in W_c} \big\lVert z^{xy}_k - \hat p^{\,xy}_{k|k-1}(\theta)\big\rVert^2\Big)^{1/2}.$$

If the GPS error $n_k$ in $z_k = p_k + n_k$ is white, it is independent of the prediction, so
$\mathbb{E}\lVert z_k - \hat p_{k|k-1}\rVert^2 = \mathbb{E}\lVert p_k - \hat p_{k|k-1}\rVert^2 +
\mathbb{E}\lVert n_k\rVert^2$: the score is the true prediction error plus a constant that is the same for
every candidate, and it ranks candidates as their true error would. Real GPS error is correlated in time,
which weakens this argument. Section 4.3 describes the noise models. The benchmark covers all four. To make the score sensitive to Q, we hide
the fixes from 5 to 10 s into every 15 s. The first fix after each gap then measures a 5 s coast on the IMU. Only
the entries that must coast are scored this way: the nominal entry (in force when an outage begins), the recovery
entry that follows it, and the one-setting entry. A noisy-GPS entry is scored on every fix, since its job is the noise.
On the rig, at 0.5 Hz, hiding fixes would leave a 30 s window with 10 fixes, and the score would then measure the IMU's coast.

**The pick.** The score is nearly flat in Q on several drives: on i2Nav-Robot playground00 the best candidate scored 0.25 and THETA0 0.28. Its plain best then has a Q anywhere in the ±3 decades, and a Q that is far too large makes the filter follow a drifting GPS. So each offline search ends with a guarded pick. Of the candidates whose score is within 20 % of the best, the one closest to THETA0 wins (Euclidean distance in decades over the tuned parameters). It follows the idea of the one-standard-error rule in model selection: take the simplest model that is about as good as the best. THETA0 is itself a candidate, so a setting leaves it only for a clear gain. The score uses only the training part. The GWO and BO controls with one Q/R take the plain best, as in [1].

### 3.3 The condition detector

Every second, the detector labels the GPS condition from the fixes received so far (`qrlib/data.py`). It reports *outage* if no fix has come for $\max(2\ \mathrm{s}, 5\Delta t_{GPS})$. It reports *recovery* for the 30 s after an outage, unless the fixes then read noisier than nominal. Otherwise it reports a noise level. For each fix, it takes the residual from the line through the two neighboring fixes,

$$r_k = \frac{z_k - (a_k z_{k-1} + b_k z_{k+1})}{\sqrt{1 + a_k^2 + b_k^2}},\qquad
a_k = \frac{t_{k+1}-t_k}{t_{k+1}-t_{k-1}},\quad b_k = \frac{t_k-t_{k-1}}{t_{k+1}-t_{k-1}},$$

This removes the motion to first order and leaves the noise at unit scale. Over the residuals of the last
15 s (at least 6), the horizontal noise is

$$\hat\sigma_h = \Big(\sum_{e,n} \big(1.4826\ \mathrm{MAD}(r)\big)^2\Big)^{1/2},$$

where MAD is the median absolute deviation (the median distance from the median) of the east or north residuals. The estimate falls into one of four bins: *nominal* (< 2.5 m), *moderate* (< 8 m), *heavy* (< 25 m) or *extreme*. A bin is kept until $\hat\sigma_h$ leaves it by 20 %. A switch to a cleaner bin must hold for 2 s.

### 3.4 The plausibility filter

The plausibility filter is the part of the Suite that decides how much weight each fix gets. It has three rules. Two catch a sudden change, and one catches a slow drift.

The detector's 15 s window reacts slowly to a noise onset. A faster test uses each fix's *jump*: its distance from the
line through the two fixes before it. The jump is known as soon as the fix arrives:

$$j_k = \frac{\lVert z_k - \big((1+c_k) z_{k-1} - c_k z_{k-2}\big)\rVert}{0.833\sqrt{1 + (1+c_k)^2 + c_k^2}},\qquad
c_k = \frac{t_k - t_{k-1}}{t_{k-1}-t_{k-2}} .$$

For white noise of level $\sigma_h$, the jump follows a Rayleigh distribution with median $\sigma_h$ (hence the 0.833). Two rules use it, and the third extends it to slow drift:

- **Jump weighting.** Under nominal or moderate GPS, every fix is fused with its noise variance raised to at least
  the noise its own jump implies: $R_{xy,k} = \max(R_{xy}, j_k^2/2)$ per horizontal axis and
  $R_{z,k} = \max(R_z, (1.5\,j_k)^2/2)$; the GPS velocity keeps its $R$. A clean fix barely changes, because its jump
  is the drive's own small noise. The first fixes of a noisy stretch arrive before the detector can name the condition.
  They get a large $R$ at once, instead of the entry's small one. No fix is dropped. On a car with a 0.5 Hz
  receiver and no motion model, a few seconds without GPS drift further than the noisy fixes would take it.
  Heavy and extreme GPS are left alone, since their settings already give the fixes little weight.
- **Jump trigger.** When at least 4 of the last 7 fixes jump beyond a noisier bin's edge, the label moves to
  that bin at once. The trigger goes up to heavy. Extreme is left to the window.
- **GPS momentum check.** A moving vehicle has momentum: its position cannot slide sideways by metres while the IMU and
  the motion model say it drove straight. A GPS error that drifts slowly (Gauss-Markov, ramp) does exactly that. It has
  no jitter and no jumps, so the detector calls it nominal and the filter would follow it. The Suite therefore carries a
  momentum reference: the same filter on THETA0, with its GPS position variances raised by 3 decades. It follows the IMU
  and the motion model, and GPS only slowly. It ignores a fix farther from its prediction than 3 m plus 0.3 m per second
  since the last fix it accepted. Let $d_k$ be the horizontal distance of fix $k$ from this prediction. The jump weighting
  then uses

$$j_k \leftarrow \max\big(j_k,\ d_k\sqrt{\tau/\Delta t_{GPS}}\big),\qquad \tau = 30\ \mathrm{s}.$$

  An error that lasts for $\tau$ is the same error in $\tau/\Delta t_{GPS}$ fixes, so together they may weigh as one. Training
  decisions at a fix with $d_k$ > 3 m are left out of the nominal entry's windows. The check needs a motion model, so it is
  active on the i2Nav-Robot drives. On the rig, without one, the IMU drifts faster than the GPS error and cannot judge it.
  It reads GPS and IMU only, and it is causal.

The default EKF and the Sage-Husa baseline have none of the three rules.

### 3.5 The library

The library holds one setting for each noise condition seen in the training part. Recovery gets its entry online. Online, the filter uses the entry for the detected condition. A noise condition with no entry copies the nearest cleaner entry and raises its GPS variances. Each variance goes up to at least THETA0's value. The horizontal variance goes up to at least $\varepsilon_{c-1}^2/2$ per axis, and the vertical variance to at least $(1.5\varepsilon_{c-1})^2/2$, where $\varepsilon_{c-1}$ is the lower edge of the condition's bin (8 m for heavy). So an unseen, noisier condition never trusts GPS more than a cleaner one. If no cleaner entry exists, it copies the nearest noisier entry. After its search, a noisy-GPS entry's variances are raised to at least $\hat\sigma_h^2/2$ per horizontal axis and $(1.5\hat\sigma_h)^2/2$ vertically. Here $\hat\sigma_h$ is the detector's median estimate over the training decisions with that condition (for an online entry, over its window). On few windows, the GPS-only score tends to pick a variance below the noise it was tuned on. The floor guards against that. Outages have no fixes to score, so they get no entry. During an outage, and during a recovery with no entry yet, the filter uses the nominal entry (THETA0 if there is none).

**Algorithm 1: offline build (training part).**

```text
input : training part, tuner T, budget of R rounds of K proposals, THETA0
labels <- detector over the training part
for each noise condition c in labels (nominal, moderate, heavy, extreme):
    W_c <- up to 6 windows of 30 s labeled c (runs shorter than 15 s are not used)
    H   <- {THETA0 and the entries built so far, each with its score}
    for r = 1..R:
        Theta <- T.propose(H, K, info about c)          # K settings inside the search box
        H     <- H + {(theta, J(theta)) for theta in Theta}
    S <- candidates of H within 20 % of the best score
    library[c] <- the member of S closest to THETA0
return library
```

### 3.6 The online update

When the detector reports a noise condition with no entry, an instant entry takes over. It is the fallback setting, with its horizontal variance raised to $\hat\sigma_h^2/2$ per axis (the latest of the window's and the trigger's estimates) and its vertical variance raised to at least $(1.5\hat\sigma_h)^2/2$. After 20 s of the condition (for recovery, 20 s of its 30 s), a search refines the entry. It runs 3 rounds of 8 and tunes R only, since Q describes the IMU, which does not change with the GPS. The search stays within one decade below the instant R. On drives with a motion model, it reaches up to 0.5 decades above it. The new entry takes effect after the search's measured compute time has passed. Recovery has no instant R, so for recovery the search stays within one decade of the entry in force. The filter then re-runs from the window's start to the moment the entry takes effect. It starts from the saved state and uses the new entry. This is causal fixed-lag re-filtering: positions already output are kept. The entry is stored, so a returning condition reuses it.

**Algorithm 2: online switching and update (test part).**

```text
input : library L, tuner T, fallback rule F, THETA0
for every second t:
    c <- detector(fixes up to t), raised by the jump trigger
    if c is a noise condition and c not in L and no entry is pending for c:
        L[c] <- F(L, c) with r_xy >= sigma_h^2 / 2            # instant entry
        start a timer for c
    if the timer for c reaches 20 s:
        run a 3 x 8 R-only search on those 20 s, from the state saved at their start
        k_apply <- t + measured search time
    at k_apply: L[c] <- refined entry; re-filter from the window start to k_apply; continue from k_apply
    run the filter for one second with L[c] (plausibility filter under nominal and moderate)
```

### 3.7 The tuners

All three tuners get the same search box: THETA0 $\pm$ 3 decades for Q, as in [1], and a wider box for R, wider than its $\pm$ 2. They also get the same starting settings (THETA0 and the entries built so far), and the same budget. Offline, that is 8 rounds of 8 proposals: 64 filter runs beyond the starting settings, plus at most 8 slow-loop coasts. Online, it is 3 rounds of 8. One exception favors the LLM. Before each offline round, it also coasts up to 3 of the best candidates, so that its prompt can show their drift. That adds up to 24 more coast runs. `tables/tuner_cost.md` counts them.

**GWO** (`GWO.py`), as in [1, 7], uses a pack of 8 wolves. The pack starts with the scored starting settings, and the rest are drawn uniformly at random. Each round, every wolf moves toward the three best settings found so far
($\alpha, \beta, \delta$):

$$X' = \tfrac13\sum_{l\in\{\alpha,\beta,\delta\}} \big(X_l - A_l\,\lvert C_l X_l - X\rvert\big),\qquad
A_l = a(2u_1 - 1),\ C_l = 2u_2,\ u_1, u_2 \sim U(0,1),$$

Here $g$ is the current round, and $a = 2(1 - g/(R+1))$ falls from 1.78 to 0.22 over the $R = 8$ offline rounds (from 1.5 to 0.5 online).

**BO** (`BO.py`), as in [1]. A Gaussian process (a statistical model that gives a predicted value and an uncertainty at each point) models $\log J$ over the box, mapped to the unit cube. It uses a Matérn-5/2 kernel and one length scale per parameter. Its hyperparameters are fitted by maximum marginal likelihood. Round 1 is a Latin hypercube, a spread-out sample, of 8 points. Each later round takes 8 points with the highest expected improvement [24, 25]. These come from a pool of Sobol points and perturbations of the best points. The 8 points are chosen one at a time, using the Kriging believer, which assumes each chosen point returns its predicted value. A failed run gets the worst log score so far, plus one.

**LLM** (`LLM.py`). The model is Qwen3.5-9B [26], run at 4-bit precision on a llama.cpp server [27], with hidden reasoning off. It is prompted in the OPRO style [21].

**Algorithm 3: one LLM round.**

```text
prompt <- the filter and what each parameter means, with units and bounds
          + the condition c and its sigma_h, and the other library entries
          + the best 12 settings so far with their scores
          + the coasting drift (30 s without GPS) of the best 3
temperature <- from 0.8 down to 0.3 over the rounds (explore, then refine)
if round >= ceil(R/2) + 1:                       # trust region around the best setting
    radius <- max(0.05, 0.5 * 0.5^(round - ceil(R/2) - 1)) decades
    ask for K/2 settings inside it; add K/2 Gaussian steps (sd = radius / 2)
elif round == 1:                                 # wide start, as BO's first round
    ask for K/2 settings inside the box; add K/2 from a Latin hypercube over the box
else:
    ask for K settings inside the box
reply  <- decode under a JSON schema (every proposal parses), clip to the box
```

## 4. Experimental setup

### 4.1 Drives

| Drive | Platform | IMU | GPS | Length | Ground truth |
|---|---|---|---|---|---|
| i2Nav-Robot playground00 [28] | wheeled robot | ADIS16465, 200 Hz | u-blox F9P, single point, 1 Hz, position only | 1327 s, 1.7 km | reference trajectory of the data set |
| i2Nav-Robot street00 [28] | wheeled robot | ADIS16465, 200 Hz | u-blox F9P, single point, 1 Hz, position only | 1401 s, 1.7 km | reference trajectory of the data set |
| Rig car A | car | own logger, 100 Hz | 0.5 Hz, position and horizontal velocity | 542 s, 6.7 km | route marked while driving (below) |
| Rig car B | car | own logger, 100 Hz | 0.5 Hz, position and horizontal velocity | 450 s, 4.2 km | route marked while driving |
| Rig car C | car | own logger, 100 Hz | 0.5 Hz, position and horizontal velocity | 414 s, 3.7 km | route marked while driving |
| PPC nagoya_run1 | car | ADIS16505-2, 100 Hz | RTKLIB single point, 1 Hz | 1530 s, 4.5 km | Applanix POS LV |
| UrbanNav odaiba (660–1241 s) | car | Tamagawa TAG264, 50 Hz | RTKLIB single point, 1 Hz | 581 s, 3.2 km | Applanix POS LV620 |

**PPC and UrbanNav.** These two public car drives keep their real GPS: no added noise and no outage. They split into training and test parts at the fix nearest 37.5 % of the drive (`qrlib.config.SPLIT_FRAC`) with no real GPS gap over 5 s within 30 s either side, so the test part never starts while the filter coasts. That puts PPC's split at 721 s and UrbanNav's at 271 s. Their receivers have real gaps of up to 111 s (PPC) and 79 s (UrbanNav). Gaps inside the test part stay in its RMSE. So they give overall RMSE only, with no 15 m, outage or recovery numbers. Their draws differ only in the tuners' randomness. They are not part of the benchmark or of the gm, ramp and t3 suites: they are a check on real GPS (Section 7).

**i2Nav-Robot.** We use two sequences from the i2Nav-Robot data set of Wuhan University [28]. They were recorded on a wheeled robot on campus. [1] and our code call them iNav-WHU.

**Rig.** We recorded three car drives with our own low-cost logger. We marked the roads followed as waypoints during each drive. That gave the ground truth while driving. The ground truth is the OpenStreetMap center line of those roads [29], interpolated at 10 Hz. The position along the road comes from the undegraded fixes and the receiver's Doppler speed (the speed that the receiver measures from the shift in signal frequency). The truth is accurate to a few meters, not centimeters (Section 7). The logger stored each fix with the speed and course of the fix before it, 2 s old. `fix_rig_speed.py` pairs each fix with its own speed sentence from the raw log. Results before 2026-12-21, and the rig drives of earlier draws, had the old speed. We cut the first 10 s of car A, because the car was turning at 17°/s when the filter started. Cars A and B have no usable static start. Their initial gyroscope bias and THETA0's IMU noise densities therefore come from the static start of car C. Car C was recorded with the same rig on the same day.

**THETA0.** The default setting of each drive. It is the center of every search. It takes the IMU white-noise densities from the static start. It takes the GPS variances from the receiver's reported accuracy where the receiver gives one (i2Nav-Robot), and from the values of [1] otherwise. It takes the bias walks and velocity variance from [1]. THETA0 does not include the noise added in the sections.

### 4.2 Degraded sections, split and noise draws

Each drive has three degraded GPS sections, centered at 25, 50 and 75 % of the path, as in [1]. They carry about 5 m of added noise, about 15 m, and a complete outage. On i2Nav-Robot, each section covers 76.2 m of travel. At these slow speeds that takes 52–65 s, and the outages last 54 s and 61 s. The rig cars move at 9–12 m/s. At that speed, 76.2 m holds only 3–4 fixes at 0.5 Hz, too few for the 15 s detector window. So on the rig, each section covers the distance the car travels in 50 s at its average speed (456–619 m; 25–84 s; outages 31–41 s). A section that starts less than 30 s after the previous one ends is moved later. Vertical noise is 1.5 times the horizontal level per axis. On the rig, the sections also add white noise to the GPS velocity, at 0.5 and 1.5 m/s per axis.

**Split.** Each drive is split midway between the 5 m section and the 15 m section. The training part holds nominal GPS and the 5 m section. The test part holds nominal GPS, the 15 m section and the outage. Training never sees the 15 m level or the outage. So every library entry for them comes from the fallback rule and the online update.

**Development and held-out draws.** The sections of [1] are one noise draw, draw 0. The rig drives, which [1] did not use, get a draw 0 of their own. We made the design choices on draw 0, using its error against the ground truth. We also made them on draws run under earlier designs. None of those earlier draws is reported:

- Draws 6–10 tested half of the noise power as colored noise (Section 4.3).
- Draws 11–15 compared a hard version of the jump weighting with the soft one. The hard version dropped a fix whose jump passed the 99th percentile for noise at the bin edge. It let 1–4 m jumps through at a 5 cm $R$ on the i2Nav-Robot drives, and it dropped every fix for 8–10 s on the rig cars. The soft version of Section 3.4 was the one chosen on those draws.
- Draws 16–20 ran an earlier design on 2026-12-09. Three changes followed from them: the LLM's first round became half a Latin hypercube (Section 3.7); the default EKF lost the distance check (Section 3.1); and each drive got its own noise. Draws 1–20 had given every drive the same noise values.

- Draws 21–25 ran the design frozen on 2026-12-13, over all four noise types. The best system beat both references in 39 of 60 cells. Its losses led to three changes: the GPS momentum check (Section 3.4), the closest-to-THETA0 pick (Section 3.2), and the corrected rig GPS speed (Section 4.1). Draws 101–103 were used to develop them. Draws 104–105 then checked the result on the rig cars under white, Gauss-Markov and ramp noise, with GWO and BO: the best system won 19 of 27 cells, and the Suite with no tuning 12.

The current design was frozen on 2026-12-21. The reported results use draws 26–30. They have the same sections, with new noise, and each drive has its own. `make_noisy_gps.py` wrote them after the freeze, and they were never run before it. The primary tests and Table 2 are those named on 2026-12-13. Run $k$ uses draw $k$ and its own search seed (`--seeds` selects both), so the spread covers both the GPS noise and the search. The ablations use draws 26–28. The draws share the drives and sections of the development draws. So they guard against tuning to the noise values, not to the drives, the section places or the shape of the four noise models.

### 4.3 Added noise

The noise sections add noise to the real fixes. The main run uses white Gaussian noise, as [1] did. Each draw is therefore a new realization of the experiment of [1], and draw 0 reproduces it exactly. White noise is the case most favorable to a GPS-only score (Section 3.2). In one early trial, with half the added noise power, a first-order Gauss-Markov error (30 s correlation time) gave the tuned systems a higher error than the default EKF in the 15 m section. Raising R does not average out an error that drifts. And the IMU drifts once GPS is trusted less.

We therefore implemented three more error models (`make_noisy_gps.py --noise`). Each replaces the white noise of the 5 m and 15 m sections. It is not added on top. Each has the section's noise level: $\sigma_h$ is the horizontal standard deviation of the section (5 m or 15 m), split over the two axes, and the vertical standard deviation is 1.5 times the per-axis horizontal one. Gauss-Markov and Student-t errors have the same per-axis standard deviation as the white noise. The ramp has the same root-mean-square value as the white noise over the section: $\sigma_h$ over both horizontal axes together, and the vertical standard deviation over the vertical axis. Each model tests a different weakness:

| Model | `--noise` | Error | Why |
|---|---|---|---|
| White | `white` | Independent Gaussian error at every fix (the default, as in [1]) | The case of [1] |
| Gauss-Markov | `gm` | First-order Gauss-Markov error per axis, 30 s correlation time | Correlated drift, which raising R does not average out |
| Ramp | `ramp` | A slow bias that grows linearly from 0 to $\sqrt{3}$ times the section's noise level over the section, in a random horizontal direction. The height drifts the same way, to $\sqrt{3}$ times the vertical standard deviation, up or down at random | A slow bias that the detector cannot see as jitter |
| Student-t | `t3` | Heavy-tailed error: Student-t with 3 degrees of freedom | Heavy tails: occasional large outliers |

Each model has draws 26–30 of every drive, for example in `processed_data/rig/carC_gm_s26/`. `python main.py` (GWO and BO) and `python llm_main.py` (the LLM) run each model as its own scenario, with the same draws, drives and tuners as the main run. It writes `results/main_<model>/`, with its tables in `results/main_<model>/paper/`. One model alone: `python -m qrlib --noise <model>` (Appendix A). Section 5 gives the results.

### 4.4 Methods

| Method | What it is |
|---|---|
| Raw GPS | The fixes themselves. Scored over time like a filter: each truth sample takes the latest fix's error, and through a gap (the outage, or a real gap over 3 fix intervals) the last fix is held in place |
| Default EKF (THETA0) | The filter with THETA0 throughout, every fix fused, as in [1] |
| GWO system | The full Suite (library, detector, plausibility filter, guarded pick, online update), GWO as the tuner |
| BO system | The full Suite, BO as the tuner |
| LLM system | The full Suite, the LLM as the tuner |
| Sage-Husa (adaptive R) | The classical adaptive-R baseline [3] (below) |

Four controls isolate parts of the gain. **GWO, one Q/R** and **BO, one Q/R** use the tuner as in [1], with one setting for the whole drive. They use the same GPS-only score, without the Suite. **Detector R, no tuning** uses THETA0 with only the instant R from the detector's noise estimate. It shows what the detector gives alone, with no search. **Suite, no tuning** is the Suite with THETA0 in place of the tuned library. The gap between it and a system is what the tuning adds. Table 4 counts its cells next to those of the systems.

**Sage-Husa baseline.** This is the default EKF (THETA0 for Q, every fix fused) with R adapted online. After each fused fix, R becomes $(1-d)\,R + d\,\mathrm{diag}(y y^\top - H P^- H^\top)$, with $d = (1-b)/(1-b^{k+1})$, forgetting factor $b = 0.98$, $y$ the innovation and $k$ the fixes fused so far. It does this for every measured GPS channel (on the rig, the velocity channels too). R is floored at $10^{-2}$ times the THETA0 value. The estimate is carried across the split between the training and test parts. It uses no ground truth and no search. It differs from Detector R: Sage-Husa updates R at every fused fix as a fading-memory estimate from the innovations, and Detector R takes a median noise estimate from the geometry of the fixes. Sage-Husa is a row of the methods of every run, and it appears in the controls table (code in `qrlib/evaluate.py`, check in `tests/test_sage_husa.py`).

**Ground-truth-tuned variant.** `python -m qrlib --truth` runs the same systems with every score replaced by the position error against the ground truth: the offline score and the online update. It is not deployable, since it reads the truth. It shows how much error GPS-only tuning gives up against tuning with the truth. Results go to `results/main_truth/`. `python main.py` runs it for GWO and BO, and `python llm_main.py` for the LLM, each right after the main run. To run it alone, use the commands of Appendix A. The report writes `tables/truth.md`. It compares GPS-only and truth tuning on the same drives and budgets: the 15 cells (drive x section) per tuner, each tuned both ways. Draws are paired: a draw counts only if both runs finished it.

### 4.5 Metrics and statistics

We measure horizontal root-mean-square error (RMSE) against the ground truth on the test part. We report it in four parts: the 15 m section; the outage, up to the first fix after it; the 30 s from that fix (recovery); and nominal GPS, which is the rest of the test part. The ground truth is read for these metrics only, except in the ground-truth-tuned variant (`--truth`), which also reads it to tune.

The five noise draws add new noise to the same trajectory. So they are not independent tests of the method. For each drive and comparison, we report the RMSE reduction as the geometric mean of the RMSE ratio over the draws. The 95 % t-interval over the draws is in `tables/effects.md`. For inference, the drive is the unit. Each drive's mean log ratio over its draws enters a one-sample t-test across the five drives. The primary family was named at the freeze (Section 4.2). It has fifteen tests: each of the three systems against the default EKF, and the LLM system against the GWO and BO systems, at the three GPS sections (5 m, 15 m and outage). The tests are Holm-adjusted, which means the p-values are corrected for the number of tests (`tables/tests.md`). The 5 m section lies in the training part, so its numbers are in-sample. Each system runs over the training part from the drive start, switching its library by the detected condition. The library was tuned on those fixes, never on their truth. The 15 m section and the outage are out-of-sample. With five drives, these tests have little power. We report them with the per-drive effects, split by data set (i2Nav-Robot, rig), and not in place of them.

Table 2 answers the headline question for each drive and section. It is descriptive, with no test: does each system beat both raw GPS and the default EKF? It gives the mean RMSE over the draws, the reduction against each reference, and the number of draws on which the system beats both. During the outage, raw GPS holds its last fix, so its error grows as the vehicle moves away from it.

### 4.6 Hardware and cost

Everything ran on one laptop with an AMD Ryzen CPU and an NVIDIA RTX 4060 Laptop GPU (8 GB). A GPU step costs about the same for 48 filters as for 384. The CPU's cost grows with the batch, so the work is split by batch size.

GWO and BO run first, drive by drive. For all five noise draws, their offline searches run in lockstep. These cover the library entries and the one-Q/R entry. Each draw has its own random stream. Each round, the candidates from all draws go to the GPU as one batch: about 750 filters on a rig car, and 1,800 on i2Nav-Robot. One GPU stream carries every draw, since the draws share the IMU and the fix times. [1] ran its seeds side by side in the same way. The LLM runs after them, on every draw and drive. It runs through llama.cpp on the GPU, with Qwen3.5-9B at 4-bit quantization (Q4_K_M), 8 parallel slots, and a shared 16,384-token context. The LLM's searches also run in lockstep over the draws. They score on the CPU, at about 80 filters a round, because the CPU is faster there. Their requests reach the server together, which speeds things up: 8 requests at once return about 4.9 times the tokens per second of one at a time (137 against 28, measured). Long single-filter runs (the test part and the online update) run on the CPU for every tuner. The five drives run side by side, one process each, with an equal share of the CPU threads.

Batching changes the order of floating-point sums only. Batched and one-at-a-time scores agree to $10^{-15}$. Batched LLM requests can change the model's replies, as any change of batch on a GPU can. A fixed sampling seed does not make the replies repeatable to the token.

We report the search cost of each tuner per run, as filter runs and, for the LLM, the coasting runs behind its hints (`tables/tuner_cost.md`). We report the LLM's tokens and time per round (`tables/llm_cost.md`). Wall time is not comparable across tuners, since GWO and BO share their GPU batches. An online update takes a few seconds with GWO or BO, and about 30 s with the LLM. The evaluation charges that time (Section 3.6).

## 5. Results

> **Status, 2026-12-21.** The numbers in this section, the abstract and the conclusion come from the design of 2026-12-13 on draws 21–25. Sections 3 and 4 describe the new design (GPS momentum check, closest-to-THETA0 pick, corrected rig GPS speed; Section 4.2). Its results on draws 26–30 replace these once `main.py` and `llm_main.py` have run.

These results use noise draws 21–25 on five drives: i2Nav-Robot playground00 and street00, and rig cars A, B and C. Each drive has three sections: the 5 m section (training part, in-sample), the unseen 15 m section, and the outage (both in the test part). That gives 15 cells for each of the four noise types. Tables 1 to 3 are the white-noise run, for which the primary tests were named; Table 4 covers all four types. Table 1 gives the mean RMSE and its spread over the draws. Table 2 compares each system with raw GPS and the default EKF in each cell. Table 3 gives the primary tests. The tables and figures below are written by `python -m qrlib.report`.

With the best tuner in each cell, the system beats both raw GPS and the default EKF (THETA0) on the mean in 12 of 15 cells. The other three are all on the rig. In car A's 15 m section and car B's 5 m section, no system beats the default EKF's mean. In car C's outage, every system beats the default EKF, but raw GPS's held fix is closer (285 m against 348 m for the best system). In car B's 5 m section, raw GPS has an unusually low error of 5.67 m, on a short, fast stretch of 17 fixes. So every filter, THETA0 included, sits above raw GPS there.

Over the 15 cells, the geometric-mean RMSE reduction against the default EKF is 17 % for the LLM system, 17 % for the GWO system and 16 % for the BO system. Against raw GPS, the reductions are 53–54 % for all three; over the 10 noise cells alone, they are 40 % (LLM), 42 % (GWO) and 39 % (BO).

The largest gains come in the unseen 15 m section and in the outage. In the 15 m section, the i2Nav-Robot drives show reductions of 33 to 56 % against the default EKF. In the outage, the largest gain is 56 % on rig car A, with the GWO system.

Table 3 gives the primary tests, with the drive as the unit. Each system improves on the default EKF in 4 of 5 drives in every section. The mean reduction across drives ranges from +8 % to +33 %. With five drives the intervals are wide, and the Holm-adjusted p-values do not reach the 5 % level. More drives will give these tests more power.

The three tuners perform alike. The LLM system does not differ from the GWO system or the BO system: all six comparisons have p ≥ 0.27. The gain comes from the system, not from the tuner. The system works with any of the three tuners.

**Sage-Husa.** Across the five drives, the systems' error is 74–75 % lower than the Sage-Husa baseline's in the 15 m section, and 77–78 % lower in the outage. All five drives improve in both. These comparisons are not in the primary family, so they carry no corrected p-value.

**All four noise types.** White noise alone would not show that the system generalizes, so the benchmark runs every drive, draw and tuner under white, Student-t, Gauss-Markov and ramp errors (Table 4). Over the 60 cells (5 drives, 3 sections, 4 noise types), the best system's mean beats both raw GPS and the default EKF in 39. Averaged over the four types, the error is 13–15 % lower than the default EKF's in the 15 m section and 15–25 % lower in the outage. All these intervals include zero.

The gain depends on the type of noise. It holds under heavy-tailed noise (25–30 % in the 15 m section). It vanishes there when the error drifts slowly, under Gauss-Markov and ramp errors (−3 to +2 %). The detector reads jitter between fixes, and a slow drift has almost none. The primary tests (Table 3) were named for the white-noise run; the average over the four types was added after the results were known, so Table 4 is descriptive.

**Tuning with the ground truth.** It gives no measurable advantage over tuning with GPS alone. Against the default EKF, the truth-tuned systems reduce the error by 15–18 % in the 15 m section and 18–28 % in the outage, and win 11 of 15 cells.

**One setting or a library?** In the 15 m section, the systems' error is 14–28 % lower than that of one tuned Q/R for the whole drive. In the outage there is no consistent difference (−11 to +13 %). The online update accounts for 6–10 % in the 15 m section and almost nothing in the outage. All these intervals include zero.

<!-- RESULTS:START -->
Noise draws 21, 22, 23, 24, 25. Horizontal RMSE in metres, mean ± std over the draws, at the three GPS sections: the 5 m section (training part: in-sample, its fixes were used to tune the library, never its truth), the unseen 15 m section and the outage (test part).

**Table 1. Benchmark: GWO, BO and LLM systems at 5 m, 15 m and the outage.**

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 4.84 ± 0.12                   | 15.71 ± 0.71   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 2.16 ± 0.21                   | 7.71 ± 1.04    | 3.47 ± 2.13     |
| i2Nav-Robot playground00 | GWO system           | 1.97 ± 0.78                   | 4.90 ± 1.69    | 2.72 ± 0.95     |
| i2Nav-Robot playground00 | BO system            | 1.78 ± 0.71                   | 5.19 ± 1.63    | 2.27 ± 0.93     |
| i2Nav-Robot playground00 | LLM system           | 1.90 ± 0.88                   | 5.20 ± 1.52    | 2.38 ± 0.58     |
| i2Nav-Robot street00     | Raw GPS              | 5.30 ± 0.19                   | 14.36 ± 1.26   | 44.06           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 2.76 ± 0.41                   | 6.93 ± 1.30    | 2.25 ± 0.02     |
| i2Nav-Robot street00     | GWO system           | 2.24 ± 0.68                   | 3.43 ± 1.88    | 1.89 ± 1.70     |
| i2Nav-Robot street00     | BO system            | 2.24 ± 0.73                   | 3.52 ± 1.64    | 3.40 ± 1.80     |
| i2Nav-Robot street00     | LLM system           | 2.36 ± 0.67                   | 3.07 ± 1.45    | 1.62 ± 0.25     |
| Rig car A                | Raw GPS              | 8.36 ± 0.47                   | 14.64 ± 2.67   | 384.77          |
| Rig car A                | Default EKF (THETA0) | 9.36 ± 0.69                   | 10.61 ± 1.53   | 456.56 ± 73.37  |
| Rig car A                | GWO system           | 7.04 ± 1.05                   | 13.10 ± 2.16   | 201.91 ± 68.68  |
| Rig car A                | BO system            | 9.38 ± 2.45                   | 17.42 ± 8.85   | 231.52 ± 144.36 |
| Rig car A                | LLM system           | 7.25 ± 1.17                   | 13.04 ± 0.99   | 236.48 ± 90.81  |
| Rig car B                | Raw GPS              | 5.67 ± 0.65                   | 15.93 ± 2.12   | 286.55          |
| Rig car B                | Default EKF (THETA0) | 6.36 ± 0.28                   | 10.57 ± 1.42   | 198.36 ± 14.70  |
| Rig car B                | GWO system           | 7.28 ± 0.95                   | 9.64 ± 2.98    | 235.17 ± 144.13 |
| Rig car B                | BO system            | 7.71 ± 1.92                   | 8.63 ± 2.27    | 137.76 ± 78.32  |
| Rig car B                | LLM system           | 8.89 ± 2.55                   | 9.53 ± 2.64    | 352.55 ± 181.28 |
| Rig car C                | Raw GPS              | 10.79 ± 0.52                  | 14.58 ± 1.70   | 284.57          |
| Rig car C                | Default EKF (THETA0) | 11.51 ± 0.73                  | 10.29 ± 1.20   | 596.46 ± 4.93   |
| Rig car C                | GWO system           | 10.37 ± 0.51                  | 9.09 ± 1.24    | 552.79 ± 412.46 |
| Rig car C                | BO system            | 10.39 ± 0.46                  | 9.34 ± 1.02    | 410.37 ± 244.91 |
| Rig car C                | LLM system           | 10.70 ± 0.45                  | 9.27 ± 1.45    | 348.26 ± 206.46 |

**Table 2. Does each system beat raw GPS and the default EKF (THETA0)?** Descriptive, no test. Mean RMSE over the draws, reduction against each (+ = lower error), draws on which it beats both (raw GPS holds its last fix through gaps and the outage).

| Drive                    | Section                     |   Raw GPS |   Default EKF | LLM system                                             | GWO system                                             | BO system                                              |
|:-------------------------|:----------------------------|----------:|--------------:|:-------------------------------------------------------|:-------------------------------------------------------|:-------------------------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part) |      4.84 |          2.16 | 1.90 (GPS +61 %, EKF +12 %); beats both on 4/5 draws   | 1.97 (GPS +59 %, EKF +9 %); beats both on 4/5 draws    | 1.78 (GPS +63 %, EKF +18 %); beats both on 4/5 draws   |
| i2Nav-Robot playground00 | 15 m section                |     15.71 |          7.71 | 5.20 (GPS +67 %, EKF +33 %); beats both on 5/5 draws   | 4.90 (GPS +69 %, EKF +36 %); beats both on 5/5 draws   | 5.19 (GPS +67 %, EKF +33 %); beats both on 5/5 draws   |
| i2Nav-Robot playground00 | Outage                      |     44.06 |          3.47 | 2.38 (GPS +95 %, EKF +31 %); beats both on 3/5 draws   | 2.72 (GPS +94 %, EKF +22 %); beats both on 2/5 draws   | 2.27 (GPS +95 %, EKF +35 %); beats both on 2/5 draws   |
| i2Nav-Robot street00     | 5 m section (training part) |      5.3  |          2.76 | 2.36 (GPS +56 %, EKF +14 %); beats both on 4/5 draws   | 2.24 (GPS +58 %, EKF +19 %); beats both on 5/5 draws   | 2.24 (GPS +58 %, EKF +19 %); beats both on 4/5 draws   |
| i2Nav-Robot street00     | 15 m section                |     14.36 |          6.93 | 3.07 (GPS +79 %, EKF +56 %); beats both on 5/5 draws   | 3.43 (GPS +76 %, EKF +50 %); beats both on 5/5 draws   | 3.52 (GPS +76 %, EKF +49 %); beats both on 5/5 draws   |
| i2Nav-Robot street00     | Outage                      |     44.06 |          2.25 | 1.62 (GPS +96 %, EKF +28 %); beats both on 5/5 draws   | 1.89 (GPS +96 %, EKF +16 %); beats both on 4/5 draws   | 3.40 (GPS +92 %, EKF -51 %); beats both on 1/5 draws   |
| Rig car A                | 5 m section (training part) |      8.36 |          9.36 | 7.25 (GPS +13 %, EKF +23 %); beats both on 5/5 draws   | 7.04 (GPS +16 %, EKF +25 %); beats both on 5/5 draws   | 9.38 (GPS -12 %, EKF -0 %); beats both on 3/5 draws    |
| Rig car A                | 15 m section                |     14.64 |         10.61 | 13.04 (GPS +11 %, EKF -23 %); beats both on 0/5 draws  | 13.10 (GPS +10 %, EKF -24 %); beats both on 0/5 draws  | 17.42 (GPS -19 %, EKF -64 %); beats both on 0/5 draws  |
| Rig car A                | Outage                      |    384.77 |        456.56 | 236.48 (GPS +39 %, EKF +48 %); beats both on 5/5 draws | 201.91 (GPS +48 %, EKF +56 %); beats both on 5/5 draws | 231.52 (GPS +40 %, EKF +49 %); beats both on 5/5 draws |
| Rig car B                | 5 m section (training part) |      5.67 |          6.36 | 8.89 (GPS -57 %, EKF -40 %); beats both on 0/5 draws   | 7.28 (GPS -28 %, EKF -14 %); beats both on 0/5 draws   | 7.71 (GPS -36 %, EKF -21 %); beats both on 0/5 draws   |
| Rig car B                | 15 m section                |     15.93 |         10.57 | 9.53 (GPS +40 %, EKF +10 %); beats both on 3/5 draws   | 9.64 (GPS +39 %, EKF +9 %); beats both on 3/5 draws    | 8.63 (GPS +46 %, EKF +18 %); beats both on 5/5 draws   |
| Rig car B                | Outage                      |    286.55 |        198.36 | 352.55 (GPS -23 %, EKF -78 %); beats both on 1/5 draws | 235.17 (GPS +18 %, EKF -19 %); beats both on 3/5 draws | 137.76 (GPS +52 %, EKF +31 %); beats both on 4/5 draws |
| Rig car C                | 5 m section (training part) |     10.79 |         11.51 | 10.70 (GPS +1 %, EKF +7 %); beats both on 4/5 draws    | 10.37 (GPS +4 %, EKF +10 %); beats both on 5/5 draws   | 10.39 (GPS +4 %, EKF +10 %); beats both on 4/5 draws   |
| Rig car C                | 15 m section                |     14.58 |         10.29 | 9.27 (GPS +36 %, EKF +10 %); beats both on 5/5 draws   | 9.09 (GPS +38 %, EKF +12 %); beats both on 4/5 draws   | 9.34 (GPS +36 %, EKF +9 %); beats both on 4/5 draws    |
| Rig car C                | Outage                      |    284.57 |        596.46 | 348.26 (GPS -22 %, EKF +42 %); beats both on 2/5 draws | 552.79 (GPS -94 %, EKF +7 %); beats both on 2/5 draws  | 410.37 (GPS -44 %, EKF +31 %); beats both on 2/5 draws |

**Table 3. Primary tests** (named before the run): RMSE reduction across the drives (each drive's geometric mean over its draws; positive = lower error), 95 % t-interval, one-sample t-test across drives, Holm-adjusted over the family.

| Comparison                         | Metric                      | All drives       | Drives improved   |     p | i2Nav-Robot        | Rig               |   p (Holm) |
|:-----------------------------------|:----------------------------|:-----------------|:------------------|------:|:-------------------|:------------------|-----------:|
| GWO system vs Default EKF (THETA0) | 5 m section (training part) | +12 % [-8, +28]  | 4/5               | 0.151 | +17 % [-59, +57]   | +8 % [-54, +46]   |          1 |
| GWO system vs Default EKF (THETA0) | 15 m section                | +24 % [-25, +54] | 4/5               | 0.198 | +49 % [-333, +94]  | +2 % [-59, +39]   |          1 |
| GWO system vs Default EKF (THETA0) | Outage                      | +28 % [-9, +53]  | 4/5               | 0.094 | +24 % [-336, +87]  | +31 % [-112, +77] |          1 |
| BO system vs Default EKF (THETA0)  | 5 m section (training part) | +8 % [-13, +26]  | 4/5               | 0.317 | +22 % [+17, +25]   | -2 % [-43, +28]   |          1 |
| BO system vs Default EKF (THETA0)  | 15 m section                | +20 % [-38, +54] | 4/5               | 0.317 | +46 % [-350, +93]  | -3 % [-140, +56]  |          1 |
| BO system vs Default EKF (THETA0)  | Outage                      | +33 % [-12, +59] | 4/5               | 0.097 | +5 % [-3506, +97]  | +47 % [+6, +70]   |          1 |
| LLM system vs Default EKF (THETA0) | 5 m section (training part) | +8 % [-22, +30]  | 4/5               | 0.469 | +17 % [+7, +26]    | +1 % [-104, +52]  |          1 |
| LLM system vs Default EKF (THETA0) | 15 m section                | +24 % [-28, +55] | 4/5               | 0.219 | +49 % [-889, +97]  | +1 % [-60, +39]   |          1 |
| LLM system vs Default EKF (THETA0) | Outage                      | +28 % [-34, +61] | 4/5               | 0.22  | +25 % [-31, +58]   | +29 % [-308, +88] |          1 |
| LLM system vs GWO system           | 5 m section (training part) | -5 % [-17, +6]   | 1/5               | 0.27  | -0 % [-117, +54]   | -8 % [-34, +13]   |          1 |
| LLM system vs GWO system           | 15 m section                | -0 % [-6, +5]    | 2/5               | 0.845 | -0 % [-129, +56]   | -1 % [-3, +2]     |          1 |
| LLM system vs GWO system           | Outage                      | -1 % [-52, +34]  | 2/5               | 0.974 | +2 % [-217, +70]   | -3 % [-224, +68]  |          1 |
| LLM system vs BO system            | 5 m section (training part) | -1 % [-21, +16]  | 1/5               | 0.923 | -6 % [-13, +1]     | +3 % [-58, +40]   |          1 |
| LLM system vs BO system            | 15 m section                | +5 % [-10, +17]  | 3/5               | 0.417 | +6 % [-120, +59]   | +4 % [-40, +34]   |          1 |
| LLM system vs BO system            | Outage                      | -7 % [-121, +48] | 2/5               | 0.801 | +22 % [-5085, +99] | -32 % [-541, +73] |          1 |

**Table 4. All four GPS error models** (Section 4.3). Descriptive, no test. RMSE reduction against the default EKF across the drives (positive = lower error), 95 % t-interval; pooled rows average each drive over the models first. Last column: drive x model cells where the best system's mean beats both raw GPS and the default EKF.

| Noise        | Section                     | LLM system vs default EKF   | GWO system vs default EKF   | BO system vs default EKF   | Best system beats both   |
|:-------------|:----------------------------|:----------------------------|:----------------------------|:---------------------------|:-------------------------|
| White        | 5 m section (training part) | +8 % [-22, +30]             | +12 % [-8, +28]             | +8 % [-13, +26]            | 4/5                      |
| White        | 15 m section                | +24 % [-28, +55]            | +24 % [-25, +54]            | +20 % [-38, +54]           | 4/5                      |
| White        | Outage                      | +28 % [-34, +61]            | +28 % [-9, +53]             | +33 % [-12, +59]           | 4/5                      |
| Student-t    | 5 m section (training part) | +6 % [-50, +41]             | +15 % [-15, +37]            | +20 % [-9, +41]            | 3/5                      |
| Student-t    | 15 m section                | +25 % [-76, +68]            | +30 % [-42, +66]            | +29 % [-36, +63]           | 4/5                      |
| Student-t    | Outage                      | +28 % [-33, +61]            | +38 % [-5, +64]             | +44 % [+1, +69]            | 5/5                      |
| Gauss-Markov | 5 m section (training part) | +3 % [-11, +15]             | +6 % [-5, +15]              | +4 % [-8, +14]             | 0/5                      |
| Gauss-Markov | 15 m section                | +2 % [-16, +18]             | +1 % [-16, +16]             | +1 % [-19, +18]            | 3/5                      |
| Gauss-Markov | Outage                      | +20 % [-39, +54]            | +16 % [-108, +66]           | +13 % [-115, +65]          | 5/5                      |
| Ramp         | 5 m section (training part) | -0 % [-15, +13]             | +5 % [-11, +19]             | +7 % [-7, +19]             | 2/5                      |
| Ramp         | 15 m section                | -0 % [-10, +9]              | -1 % [-8, +6]               | -3 % [-8, +1]              | 2/5                      |
| Ramp         | Outage                      | -25 % [-221, +52]           | +15 % [-221, +78]           | -20 % [-270, +61]          | 3/5                      |
| All four     | 5 m section (training part) | +4 % [-21, +24]             | +10 % [-5, +22]             | +10 % [-3, +21]            | 9/20                     |
| All four     | 15 m section                | +14 % [-23, +39]            | +15 % [-17, +38]            | +13 % [-19, +36]           | 13/20                    |
| All four     | Outage                      | +15 % [-45, +51]            | +25 % [-43, +61]            | +21 % [-52, +59]           | 17/20                    |

Per-drive effects, controls, ablations, tuner and LLM cost, detector: `results/main/paper/tables/all.md`.

**Fig. 2. Detected GPS condition against the true sections**

![Fig. 2. Detected GPS condition against the true sections](docs/figures/fig2_detector.png)

**Fig. 3. RMSE per drive and method, mean and std over the draws**

![Fig. 3. RMSE per drive and method, mean and std over the draws](docs/figures/fig3_headline.png)

**Fig. 4. Error over the test part, draw 21**

![Fig. 4. Error over the test part, draw 21](docs/figures/fig4_test_error.png)

**Fig. 5. Onset of the 15 m section, with and without the plausibility filter**

![Fig. 5. Onset of the 15 m section, with and without the plausibility filter](docs/figures/fig5_onset.png)

**Fig. 6. The library's horizontal GPS variance per condition**

![Fig. 6. The library's horizontal GPS variance per condition](docs/figures/fig6_library.png)

**Fig. 7. Error during the initialization period**

![Fig. 7. Error during the initialization period](docs/figures/fig7_initialization.png)

<!-- RESULTS:END -->

## 6. Ablation study

Each ablation removes or replaces one part of the LLM system.

| Ablation | What changes | Question it answers |
|---|---|---|
| One Q/R for the whole drive | No library, no online update (the guarded pick stays, unlike the GWO and BO controls) | Does one setting per condition beat one per drive? |
| Without plausibility filter | None of its three rules (no online update) | What do the jump and momentum rules add? |
| Without online update | The library as built offline | What does tuning while driving add? |
| True condition | The true section label replaces the detector (no online update) | How close is the detector to perfect? (upper bound) |
| Best score wins | No guarded pick: the best score wins, not the closest to THETA0 of the near-best | What does staying close to the default add? |
| One-step score | No simulated dropouts in the score | Do the short dropouts make the score sensitive to Q? |
| Displacement score | Fix-to-fix displacement error replaces the innovation | Is the innovation the right GPS-only score? |
| Initialization mode | The library is built causally while driving, from the drive start: each entry re-tuned with 2 rounds of 8 whenever its condition completes a new 30 s window | Can the system start with no training part? |
| Q over ±1 decade | Narrower Q search | Does the wide Q range help once the guarded pick limits it? |

The first four ablations run inside every main run, on all five draws. The other five are separate runs on the first three reported draws (26–28). Each is compared with the full system on the same draws (`tables/ablation.md`).

## 7. Discussion and future scope

The results support the design on the drives and sections tested. The points below define the scope of the evidence and where it leads next.

- **Synthetic degradation.** The main run adds white noise to real fixes. Under Gauss-Markov and ramp errors the gain in the 15 m section vanishes (Section 5). Real multipath and blockage in urban canyons have heavier tails, and they depend on the satellites in view. The PPC drive and the UrbanNav drive [30] below are a first check on such data.
- **Good GPS is outside the benchmark.** The system reads GPS and IMU only, so it has no better source to correct a good fix with. Outside the noise and outage sections, over all seven drives, the systems match the default EKF (1 to 4 % higher error, intervals including zero), and their error is 19–23 % higher than that of raw GPS. The benefit is under degraded GPS.
- **Real GPS check.** On PPC and UrbanNav, with no added noise or outage, the systems show no clear gain over the default EKF: 5.8–6.9 m against 6.0 m on PPC, and 3.0–3.4 m against 2.9 m on UrbanNav (raw GPS: 6.4 m and 3.2 m). One tuned Q/R for the whole drive is lower on both (5.2–5.7 m and 2.7–2.8 m). These drives' zero-velocity update (Section 3.1) was turned on, and the car speed limit of the distance check was corrected, after a first run had shown their errors.
- **Rig ground truth.** The rig truth is a road center line, accurate to a few meters across the road. Its along-road part uses the undegraded fixes. It ranks methods under the added noise and the outage, where errors are larger. Meter-level differences on nominal GPS are best judged on the i2Nav-Robot drives, whose truth is the data set's own reference trajectory. The true-condition ablation labels everything outside the sections as nominal. That also assumes the raw rig GPS is clean there. The detector agrees with those labels 82–85 % of the time on the rig and 97–98 % on i2Nav-Robot; part of the rig difference reflects real variation in the raw rig GPS.
- **Rig motion model.** The rig filter runs without the motion model (Section 3.1). Its outage errors are therefore in the hundreds of metres for every method; they rank the methods, and a motion model (below) is the way to bring them down.
- **Few drives.** Five drives on two platforms set the power of the drive-level tests. The per-drive effects carry most of the evidence.
- **Adaptive-filter baseline.** We compare with a Sage-Husa adaptive-R baseline [3] (Section 5). Like the default EKF, it fuses every fix. We do not compare with innovation-based adaptive filters [4]. The Detector R control is the nearest one: R set from a median-based noise estimate, with no search.
- **Hyperparameters.** We set the detector bins, window lengths and budgets on draw 0, using its ground truth, and on the earlier draws of Section 4.2. The GPS momentum check and the 20 % tolerance were set on draws 101–103. The reported draws reuse the drives and sections of draw 0 with new noise only. So they guard against tuning to draw 0's noise; new drives would extend that guard to the drives themselves.
- **Compute.** The LLM's online update takes about 30 s on a laptop GPU. The evaluation charges that time. Real-time use would need a smaller on-vehicle model or a distilled proposer.

**Future scope.** These are the directions for future work:

- **Correlated GPS noise.** The system gains nothing in the 15 m section under Gauss-Markov and ramp errors (Section 5). The GPS momentum check (Section 3.4) was added for this, on drives with a motion model; the rig still needs one.
- **More noise draws and drives.** Five draws on five drives set the current power of the tests. More draws, new section layouts and new drives would give the tests more power, and would show how far the gains carry.
- **A motion model for the rig.** A mount fitted from GPS speed and the IMU, with no ground truth, and a non-holonomic constraint active only during GPS gaps, cut the plain filter's outage error by 37–63 % on two of the three cars. The tuned systems gained less from it. Next steps are a measured mount, and tuning the systems with the constraint on.
- **Choosing Q for outages.** On the rig, the tuners do find Q/R settings that coast well. The GPS-only coast score ranks them with a rank correlation of about 0.1 to 0.7 against the true outage error. The rig's training part holds few clean coasts. A better GPS-only proxy for the outage would close much of this gap.

## 8. Conclusion

We built the Suite, a filter that tunes its own Q and R from GPS fixes alone. It keeps a library of settings, one for each GPS condition. It switches between them as the condition changes, and it extends the library while driving. No step reads the ground truth. Across five drives, the system with the best tuner in each cell beats both raw GPS and the default EKF on the mean in 12 of 15 cells under white noise and outages, and in 39 of 60 cells over four noise types. The gain does not carry over to slowly drifting GPS errors. Under good GPS, it gives no measurable gain. Over the 15 cells, the geometric-mean RMSE falls by 16 % to 17 % against the default EKF, across the three tuners. The three tuners perform alike, so the gain comes from the Suite, which works with each of them. With five drives, the Holm-adjusted tests do not reach the 5 % level. More drives and more noise draws are the next step to strengthen the statistics.

## Data and code availability

Code: this repository. The i2Nav-Robot drives are public [28]. The rig drives and their degraded copies are in `processed_data/rig/`. Car A's untrimmed original is in `processed_data/rig/carA/untrimmed/`. The commands below rebuild every reported number.

## Appendix A. Reproducing

```powershell
pip install -r requirements.txt
python make_noisy_gps.py     # noise draws 26-30 of every drive (checks that i2Nav-Robot draw 0 reproduces [1])
python make_noisy_gps.py --noise gm      # the same draws with Gauss-Markov error (also ramp, t3)
python main.py --plan          # what is done, what is left, rough time; runs nothing
python main.py                 # all but the LLM: GWO+BO on white noise, with truth tuning and on gm/ramp/t3, the Sage-Husa baseline, the tables and figures
python llm_main.py             # the LLM in the same scenarios, the ablations, the tables and figures (run it before or after main.py, not alongside)
python main.py --plots-only    # rebuild the tables and figures
python main.py --smoke         # a short pipeline check (rig car C, GWO and BO, no LLM) -> results_smoke/
python main.py --no-seed-batch # no lockstep over the draws, one drive at a time (slower, same results)
python reset.py                # delete the results (lists them, then asks; --smoke, --all, --yes)
```

### Running it on another machine

The branch `collab` holds the latest version, with all seven drives and the noise draws, so nothing has to be generated first:

```powershell
git clone -b collab <URL of this repository> qr-library
cd qr-library
pip install torch --index-url https://download.pytorch.org/whl/cu126
pip install -r requirements.txt
python main.py --smoke         # a short check that the setup works
python main.py                 # then the full run
```

- **On an HPC node, use `hpc_run.ipynb`.** It sets up the project, runs the short check, runs both halves in the background, resumes after a session ends, and packs the results.
- **`main.py` needs no LLM.** The last full run took about 17 h on an RTX 4060 laptop; `--plan` prints a lower figure from an older timing. It can be stopped and restarted.
- **`llm_main.py` needs llama.cpp's `llama-server` and `Qwen_Qwen3.5-9B-Q4_K_M.gguf`.** Start the server with the command below and leave it running, or set the two paths in `LLAMA_SERVER` in `main.py`. Run it after `main.py`, not alongside.
- **Draws 26–30 are the final test.** Do not change `qrlib/config.py` or the method after seeing their results, and report them as they come out.
- **`fix_rig_speed.py` is already applied.** It needs the raw logs of [1] and does not have to be run again.

`main.py` starts the LLM server when the first LLM step begins. The GWO and BO step before it has the GPU to itself. The server stops at the end:

```text
llama-server -m Qwen_Qwen3.5-9B-Q4_K_M.gguf --alias qwen35-9b -c 16384 --port 8070 -np 8 --cache-ram 0
```

Each step runs in its own process. If the run is interrupted, it resumes: a finished draw and drive is skipped. An LLM run adds its rows to the folder that the GWO/BO run wrote. A run folder stamped with an older design (`qrlib.config.DESIGN`) counts as unfinished, so results from different designs never mix. A failed step is logged, and the other steps still run. Results go to `results/<scenario>/`, as in [1]: `main`, `main_truth`, `main_<model>` for a noise model, and one folder per ablation. The log is `results/main/main.log`. The session record is `results/main/main_manifest.json`. Each step can also run on its own. Each drive then runs in its own process and logs to `run_<drive>.log`. Use `--jobs 1` to run one drive at a time:

```powershell
python -m qrlib --seeds 26 27 28 29 30 --builders gwo bo      # main run, GWO and BO -> results/main/seed_<s>/<drive>/
python -m qrlib --seeds 26 27 28 29 30 --builders llm         # main run, the LLM, added to the same folders
python -m qrlib --truth --seeds 26 27 28 29 30 --builders gwo bo   # truth tuning, GWO and BO -> results/main_truth/
python -m qrlib --truth --seeds 26 27 28 29 30 --builders llm      # truth tuning, the LLM, added to the same folders
python -m qrlib --noise gm --seeds 26 27 28 29 30 --builders gwo bo   # other noise model (gm, ramp, t3) -> results/main_gm/
python -m qrlib --seeds 26 27 28 --builders llm --init-mode    # ablation -> results/initmode/
python -m qrlib --seeds 26 27 28 --builders llm --delta-score  # ablation -> results/delta/
python -m qrlib --seeds 26 27 28 --builders llm --no-close     # ablation -> results/noclose/
python -m qrlib --seeds 26 27 28 --builders llm --onestep      # ablation -> results/onestep/
python -m qrlib --seeds 26 27 28 --builders llm --narrow-q     # ablation -> results/narrowq/
python -m qrlib.report                                      # tables and figures -> results/main/paper/
```

Each tuner also runs on its own, as the optimizers of [1] did. This is the same as `python -m qrlib --builders <tuner>`:

```powershell
python GWO.py --seeds 26 --datasets rig/carC_outages_s0
python BO.py --seeds 26 --datasets rig/carC_outages_s0
python LLM.py --seeds 26 --datasets rig/carC_outages_s0      # needs the server above
```

**Hyperparameters.** Each hyperparameter is in `qrlib/config.py` (shared), or in the tuner's own `GWO_config.py`, `BO_config.py` or `LLM_config.py`. Each one has its reason written next to it. The main ones are:

| Hyperparameter | Value |
|---|---|
| Decision interval; detector window | 1 s; 15 s (at least 6 fixes) |
| Noise bins (upper edges of $\hat\sigma_h$) | 2.5, 8, 25 m; hysteresis 20 %; switch back after 2 s |
| Jump weighting; jump trigger | soft, $R \ge j^2/2$ per horizontal axis and $(1.5j)^2/2$ vertical, per fix, nominal and moderate; 4 of 7 fixes |
| GPS momentum check | reference: THETA0 with R +3 decades; ignores fixes beyond 3 m + 0.3 m/s; $\tau$ = 30 s |
| Distance check (all methods but the default EKF and Sage-Husa) | $v_{max}\Delta t$ + 25 m; $v_{max}$ 6 m/s (i2Nav-Robot), 30 m/s (all cars: rig, PPC, UrbanNav) |
| Score windows | up to 6 of 30 s per condition; fixes hidden 5–10 s into every 15 s |
| Guarded pick | closest to THETA0 among the candidates within 20 % of the best score |
| Search box | THETA0 ± 3 decades (Q and R) |
| Offline budget | 8 rounds of 8 per entry, plus the starting settings |
| Online update | after 20 s; 3 rounds of 8, R only, −1 to +0.5 decades (motion model) or 0 (none) around the instant R |
| GWO | 8 wolves, $a$ from 1.78 to 0.22, best-so-far leaders |
| BO | Matérn-5/2 Gaussian process with one length scale per parameter, on the log score, 3 restarts; Latin hypercube, then batches by log expected improvement ($\xi$ = 0.01), Kriging believer; pool 2048 Sobol + about 3000 local |
| LLM | Qwen3.5-9B Q4_K_M; temperature 0.8 to 0.3, top-p 0.95, ≤ 900 new tokens; JSON schema; round 1 half Latin hypercube; trust region from round 5 of 8 offline, round 3 of 3 online (0.5 decades, halved, ≥ 0.05) |
| Noise draws | 26–30 reported, 26–28 for the ablations (0 and the earlier draws of Section 4.2 for development); white, as in [1], each drive its own. `gm`, `ramp` and `t3` draws also exist (Section 4.3) |

**Figures** (`results/main/paper/figures/`, PNG and PDF; captions in `captions.md`):

| Figure | Shows |
|---|---|
| Fig. 1 | The system |
| Fig. 2 | Estimated GPS noise and detected condition against the true sections |
| Fig. 3 | Raw GPS, default EKF and the three systems per drive and metric, mean and spread over draws |
| Fig. 4 | Error over the test part (first reported draw): default EKF and the three systems |
| Fig. 5 | Error at the onset of the 15 m section, with and without the plausibility filter |
| Fig. 6 | The library's horizontal GPS variance per condition, per tuner and draw |
| Fig. 7 | Error during the initialization period, against THETA0, with the re-tunings |

Shaded bands mark the GPS sections at their exact start and end.

## Appendix B. Repository layout

| Path | Holds |
|---|---|
| `main.py` | The whole experiment in one resumable command |
| `hpc_run.ipynb` | The full run as a notebook for a Linux GPU node |
| `reset.py` | Deletes generated results |
| `fix_rig_speed.py` | Rebuilds the rig drives with each GPS fix's own speed |
| `make_noisy_gps.py` | The noise draws of the degraded sections (`--noise white`, `gm`, `ramp` or `t3`) |
| `GWO.py`, `GWO_config.py` | The GWO tuner and its settings |
| `BO.py`, `BO_config.py` | The BO tuner and its settings |
| `LLM.py`, `LLM_config.py` | The LLM tuner (prompt, trust region) and its llama.cpp server client, and their settings |
| `qrlib/config.py` | The shared hyperparameters, with the reason for each value |
| `qrlib/aekf.py` | The batched EKF: per-decision Q/R, motion model, distance check, jump weighting, simulated dropouts |
| `qrlib/data.py` | Drives, split, condition detector, jump trigger and its limits |
| `qrlib/runner.py` | Checkpoints, the scores, the GPS momentum reference, the switching policy, library lookup |
| `qrlib/build.py` | Offline build with the guarded pick, initialization mode (ablation), the one-Q/R entry, the search loop |
| `qrlib/evaluate.py` | One drive end to end: every method, the online update, metrics, traces |
| `qrlib/add_baselines.py` | Brings finished runs' baselines up to date without running the tuners again: adds Sage-Husa, rescores raw GPS with its last fix held in gaps |
| `qrlib/report.py` | Tables, tests and figures |
| `qrlib/score_check.py` | A standalone design check, outside `main.py`: does the GPS-only score rank settings as the ground truth does? |
| `ekf/` | Data loading (`data.py`), the initial state and quaternion helpers (`filter.py`, `gpu.py`). The filter itself is `qrlib/aekf.py` |
| `tests/` | Checks: `test_no_truth.py`, `test_sage_husa.py`, `test_truth_score.py` |
| `processed_data/` | The drives with their degraded GPS sections |
| `results/<scenario>/` | Runs: `main`, `main_truth`, `main_<model>` and one folder per ablation (`results_smoke/` for `--smoke`) |
| `research/` | Literature map and reference check |

## References

[1] Anonymous, "Joint tuning of Q and R in a GPS-IMU EKF," preprint (authors withheld).

[2] R. K. Mehra, "On the identification of variances and adaptive Kalman filtering," *IEEE Trans. Autom. Control*, vol. AC-15, no. 2, pp. 175–184, Apr. 1970, doi: 10.1109/TAC.1970.1099422.

[3] A. P. Sage and G. W. Husa, "Adaptive filtering with unknown prior statistics," in *Proc. Joint Automatic Control Conf. (JACC)*, 1969, pp. 760–769.

[4] A. H. Mohamed and K. P. Schwarz, "Adaptive Kalman filtering for INS/GPS," *J. Geodesy*, vol. 73, no. 4, pp. 193–203, 1999, doi: 10.1007/s001900050236.

[5] G. Zhang and L.-T. Hsu, "Intelligent GNSS/INS integrated navigation system for a commercial UAV flight control system," *Aerosp. Sci. Technol.*, vol. 80, pp. 368–380, Sep. 2018, doi: 10.1016/j.ast.2018.07.026.

[6] J. Wang, R. Li, R. Tu, G. Zhang, J. Hong, and F. Li, "RBF neural network-aided robust adaptive GNSS/INS integrated navigation algorithm in urban environments," *Sensors*, vol. 25, no. 23, Art. no. 7286, 2025, doi: 10.3390/s25237286.

[7] S. Mirjalili, S. M. Mirjalili, and A. Lewis, "Grey wolf optimizer," *Adv. Eng. Softw.*, vol. 69, pp. 46–61, Mar. 2014, doi: 10.1016/j.advengsoft.2013.12.007.

[8] Z. Chen, C. Heckman, S. Julier, and N. Ahmed, "Weak in the NEES?: Auto-tuning Kalman filters with Bayesian optimization," in *Proc. 21st Int. Conf. Inf. Fusion (FUSION)*, Cambridge, U.K., Jul. 2018, pp. 1072–1079, doi: 10.23919/ICIF.2018.8454982.

[9] Z. Chen, N. Ahmed, S. Julier, and C. Heckman, "Kalman filter tuning with Bayesian optimization," arXiv:1912.08601, Dec. 2019.

[10] P. Abbeel, A. Coates, M. Montemerlo, A. Y. Ng, and S. Thrun, "Discriminative training of Kalman filters," in *Proc. Robotics: Science and Systems (RSS)*, Cambridge, MA, USA, Jun. 2005, doi: 10.15607/RSS.2005.I.038.

[11] C. Goodall and N. El-Sheimy, "System and method for intelligent tuning of Kalman filters for INS/GPS navigation applications," U.S. Patent 9 593 952 B2, Mar. 14, 2017.

[12] R. K. Mehra, "Approaches to adaptive filtering," *IEEE Trans. Autom. Control*, vol. AC-17, no. 5, pp. 693–698, Oct. 1972, doi: 10.1109/TAC.1972.1100100.

[13] B. J. Odelson, M. R. Rajamani, and J. B. Rawlings, "A new autocovariance least-squares method for estimating noise covariances," *Automatica*, vol. 42, no. 2, pp. 303–308, 2006, doi: 10.1016/j.automatica.2005.09.006.

[14] J. Duník, O. Straka, O. Kost, and J. Havlík, "Noise covariance matrices in state-space models: A survey and comparison of estimation methods—Part I," *Int. J. Adapt. Control Signal Process.*, vol. 31, no. 11, pp. 1505–1543, Nov. 2017, doi: 10.1002/acs.2783.

[15] H. A. P. Blom and Y. Bar-Shalom, "The interacting multiple model algorithm for systems with Markovian switching coefficients," *IEEE Trans. Autom. Control*, vol. 33, no. 8, pp. 780–783, Aug. 1988, doi: 10.1109/9.1299.

[16] L. Wang, K. Zhi, B. Li, and Y. Zhang, "Dynamically adjusting filter gain method for suppressing GNSS observation outliers in integrated navigation," *J. Navig.*, vol. 71, no. 6, pp. 1396–1412, Nov. 2018, doi: 10.1017/S0373463318000334.

[17] Y. Dong, D. Wang, L. Zhang, Q. Li, and J. Wu, "Tightly coupled GNSS/INS integration with robust sequential Kalman filter for accurate vehicular navigation," *Sensors*, vol. 20, no. 2, Art. no. 561, 2020, doi: 10.3390/s20020561.

[18] G. Revach, N. Shlezinger, X. Ni, A. L. Escoriza, R. J. G. van Sloun, and Y. C. Eldar, "KalmanNet: Neural network aided Kalman filtering for partially known dynamics," *IEEE Trans. Signal Process.*, vol. 70, pp. 1532–1547, 2022, doi: 10.1109/TSP.2022.3158588.

[19] M. Brossard, A. Barrau, and S. Bonnabel, "AI-IMU dead-reckoning," *IEEE Trans. Intell. Veh.*, vol. 5, no. 4, pp. 585–595, Dec. 2020, doi: 10.1109/TIV.2020.2980758.

[20] X. Gao, H. Luo, B. Ning, F. Zhao, L. Bao, Y. Gong, Y. Xiao, and J. Jiang, "RL-AKF: An adaptive Kalman filter navigation algorithm based on reinforcement learning for ground vehicles," *Remote Sens.*, vol. 12, no. 11, Art. no. 1704, 2020, doi: 10.3390/rs12111704.

[21] C. Yang, X. Wang, Y. Lu, H. Liu, Q. V. Le, D. Zhou, and X. Chen, "Large language models as optimizers," in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2024, arXiv:2309.03409.

[22] V. Saketos, S. Kaltenbach, S. Litvinov, and P. Koumoutsakos, "Data-driven discovery of interpretable Kalman filter variants through large language models and genetic programming," in *Applications of Evolutionary Computation* (LNCS). Cham, Switzerland: Springer, 2026, pp. 200–216, doi: 10.1007/978-3-032-23607-4_13.

[23] V. Saketos and M. Xiao, "The Kalman Evolve: Closing the gap in Kalman filtering via interpretable algorithm discovery," arXiv:2605.26830, May 2026.

[24] D. R. Jones, M. Schonlau, and W. J. Welch, "Efficient global optimization of expensive black-box functions," *J. Global Optim.*, vol. 13, no. 4, pp. 455–492, Dec. 1998, doi: 10.1023/A:1008306431147.

[25] J. Snoek, H. Larochelle, and R. P. Adams, "Practical Bayesian optimization of machine learning algorithms," in *Adv. Neural Inf. Process. Syst. (NIPS)*, vol. 25, 2012.

[26] Qwen Team, "Qwen3.5," model release, Alibaba Cloud, 2026. https://huggingface.co/Qwen

[27] G. Gerganov et al., "llama.cpp," software, 2023–2026. https://github.com/ggml-org/llama.cpp

[28] H. Tang, T. Zhang, L. Wang, X. Ding, M. Yuan, Z. Xiang, J. Chen, Y. Bian, S. Liu, Y. Wang, G. Wang, and X. Niu, "i2Nav-Robot: A large-scale indoor-outdoor robot dataset for multi-sensor fusion navigation," arXiv:2508.11485, 2025. Data: https://github.com/i2Nav-WHU/i2Nav-Robot

[29] OpenStreetMap contributors, "OpenStreetMap," 2026. https://www.openstreetmap.org

[30] L.-T. Hsu, F. Huang, H.-F. Ng, G. Zhang, Y. Zhong, X. Bai, and W. Wen, "Hong Kong UrbanNav: An open-source multisensory dataset for benchmarking urban navigation algorithms," *NAVIGATION: J. Inst. Navig.*, vol. 70, no. 4, Art. no. navi.602, 2023, doi: 10.33012/navi.602.
