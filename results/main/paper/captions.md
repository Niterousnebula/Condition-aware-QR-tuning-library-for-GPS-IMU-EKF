# Figure captions

Shaded bands mark the injected GPS sections (5 m noise, 15 m noise, outage), at their exact start and end.
Figures 2, 4, 5 and 7 show one noise draw (the lowest reported, draw 21); figures 3 and 6 cover all draws.

- **Fig. 1 (fig1_pipeline)**: the system. Top row, the filter: GPS fixes go to the condition detector (GPS fixes
  only), which selects the library's entry for the EKF. Bottom row, the tuning: GWO, BO or the LLM proposes
  Q/R settings scored on GPS fixes only. Filled boxes are the four additions: the condition library, the
  plausibility filter (soft jump gate: each fix's R raised to its jump; jump trigger switches to a noisier entry), the slow loop
  (offline: near-best candidates re-ranked by a 30 s coast) and the online update (a new condition gets an
  instant R from the detector, then an R search after 20 s).
- **Fig. 2 (fig2_detector)**: estimated GPS noise and the detected condition against the true sections, whole
  drive, noise draw 21.
- **Fig. 3 (fig3_headline)**: raw GPS, the default EKF (THETA0) and the GWO, BO and LLM systems: horizontal
  RMSE in the 15 m section, on normal GPS, in the 30 s from the first fix after the outage (recovery) and
  during the outage; mean and standard deviation over the noise draws. Raw GPS has no fixes in the outage.
  Each panel has its own scale (the rig cars run without a motion model, so their outage errors are large).
- **Fig. 4 (fig4_test_error)**: horizontal error over the test part, noise draw 21: the default EKF
  (THETA0) and the GWO, BO and LLM systems. Errors below 1 cm are off the axis. Means over all draws: Fig. 3.
- **Fig. 5 (fig5_onset)**: horizontal error at the start of the 15 m section, noise draw 21 (solid line:
  where the noise starts): THETA0, the library without the plausibility filter, with the true condition, and
  as deployed (detected condition).
- **Fig. 6 (fig6_library)**: the library's horizontal GPS noise setting per condition, in decades above
  THETA0, per tuner and noise draw (R rises with the GPS noise). +3 decades is the search bound.
- **Fig. 7 (fig7_initialization)**: initialization-mode ablation, noise draw 21: horizontal error from the
  drive start to the split, THETA0 against the library built while driving; ticks mark re-tunings. Errors
  below 1 cm are off the axis.
