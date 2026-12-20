## Primary comparisons (named before the run): reduction across the 5 drives (each drive's mean over its draws), 95 % t-interval across drives, one-sample t-test across drives, Holm-adjusted over the 15 tests

| Comparison                         | Metric                      | All drives        | Drives improved   |     p | i2Nav-Robot           | Rig               |   p (Holm) |
|:-----------------------------------|:----------------------------|:------------------|:------------------|------:|:----------------------|:------------------|-----------:|
| GWO system vs Default EKF (THETA0) | 5 m section (training part) | +6 % [-5, +15]    | 4/5               | 0.189 | -0 % [-3, +3]         | +10 % [-13, +28]  |          1 |
| GWO system vs Default EKF (THETA0) | 15 m section                | +1 % [-16, +16]   | 2/5               | 0.834 | -0 % [-30, +22]       | +3 % [-54, +38]   |          1 |
| GWO system vs Default EKF (THETA0) | Outage                      | +16 % [-108, +66] | 3/5               | 0.622 | -74 % [-237, +10]     | +48 % [-47, +82]  |          1 |
| BO system vs Default EKF (THETA0)  | 5 m section (training part) | +4 % [-8, +14]    | 4/5               | 0.42  | +1 % [-1, +4]         | +5 % [-30, +31]   |          1 |
| BO system vs Default EKF (THETA0)  | 15 m section                | +1 % [-19, +18]   | 2/5               | 0.867 | -1 % [-22, +16]       | +3 % [-64, +42]   |          1 |
| BO system vs Default EKF (THETA0)  | Outage                      | +13 % [-115, +65] | 4/5               | 0.7   | -61 % [-111477, +100] | +42 % [-58, +79]  |          1 |
| LLM system vs Default EKF (THETA0) | 5 m section (training part) | +3 % [-11, +15]   | 2/5               | 0.609 | -1 % [-12, +9]        | +5 % [-36, +33]   |          1 |
| LLM system vs Default EKF (THETA0) | 15 m section                | +2 % [-16, +18]   | 3/5               | 0.71  | -1 % [-42, +28]       | +5 % [-53, +41]   |          1 |
| LLM system vs Default EKF (THETA0) | Outage                      | +20 % [-39, +54]  | 4/5               | 0.319 | +11 % [-24, +36]      | +26 % [-240, +84] |          1 |
| LLM system vs GWO system           | 5 m section (training part) | -3 % [-9, +2]     | 0/5               | 0.178 | -1 % [-8, +6]         | -5 % [-21, +8]    |          1 |
| LLM system vs GWO system           | 15 m section                | +1 % [-1, +4]     | 3/5               | 0.282 | -1 % [-10, +7]        | +3 % [-1, +6]     |          1 |
| LLM system vs GWO system           | Outage                      | +5 % [-94, +54]   | 2/5               | 0.844 | +49 % [-38, +81]      | -42 % [-131, +12] |          1 |
| LLM system vs BO system            | 5 m section (training part) | -1 % [-4, +1]     | 1/5               | 0.314 | -2 % [-10, +5]        | -0 % [-6, +5]     |          1 |
| LLM system vs BO system            | 15 m section                | +1 % [-2, +4]     | 3/5               | 0.274 | +0 % [-17, +14]       | +2 % [-4, +8]     |          1 |
| LLM system vs BO system            | Outage                      | +9 % [-93, +57]   | 3/5               | 0.746 | +45 % [-27445, +100]  | -27 % [-155, +37] |          1 |
