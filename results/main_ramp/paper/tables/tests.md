## Primary comparisons (named before the run): reduction across the 5 drives (each drive's mean over its draws), 95 % t-interval across drives, one-sample t-test across drives, Holm-adjusted over the 15 tests

| Comparison                         | Metric                      | All drives        | Drives improved   |     p | i2Nav-Robot              | Rig               |   p (Holm) |
|:-----------------------------------|:----------------------------|:------------------|:------------------|------:|:-------------------------|:------------------|-----------:|
| GWO system vs Default EKF (THETA0) | 5 m section (training part) | +5 % [-11, +19]   | 2/5               | 0.434 | -2 % [-36, +23]          | +9 % [-32, +38]   |          1 |
| GWO system vs Default EKF (THETA0) | 15 m section                | -1 % [-8, +6]     | 2/5               | 0.743 | -1 % [-6, +5]            | -1 % [-22, +17]   |          1 |
| GWO system vs Default EKF (THETA0) | Outage                      | +15 % [-221, +78] | 4/5               | 0.748 | -71 % [-186377604, +100] | +47 % [-100, +86] |          1 |
| BO system vs Default EKF (THETA0)  | 5 m section (training part) | +7 % [-7, +19]    | 4/5               | 0.243 | -2 % [-44, +28]          | +12 % [-15, +33]  |          1 |
| BO system vs Default EKF (THETA0)  | 15 m section                | -3 % [-8, +1]     | 0/5               | 0.131 | -0 % [-4, +3]            | -5 % [-16, +5]    |          1 |
| BO system vs Default EKF (THETA0)  | Outage                      | -20 % [-270, +61] | 2/5               | 0.679 | -157 % [-1902221, +100]  | +28 % [-112, +75] |          1 |
| LLM system vs Default EKF (THETA0) | 5 m section (training part) | -0 % [-15, +13]   | 3/5               | 0.995 | -2 % [-42, +27]          | +1 % [-46, +33]   |          1 |
| LLM system vs Default EKF (THETA0) | 15 m section                | -0 % [-10, +9]    | 3/5               | 0.94  | -0 % [-2, +2]            | -0 % [-31, +23]   |          1 |
| LLM system vs Default EKF (THETA0) | Outage                      | -25 % [-221, +52] | 2/5               | 0.552 | -146 % [-2313, +75]      | +21 % [-244, +82] |          1 |
| LLM system vs GWO system           | 5 m section (training part) | -5 % [-12, +1]    | 1/5               | 0.087 | +0 % [-5, +5]            | -9 % [-15, -3]    |          1 |
| LLM system vs GWO system           | 15 m section                | +1 % [-2, +3]     | 4/5               | 0.58  | +1 % [-7, +7]            | +1 % [-7, +8]     |          1 |
| LLM system vs GWO system           | Outage                      | -47 % [-230, +35] | 1/5               | 0.257 | -45 % [-16134668, +100]  | -49 % [-93, -14]  |          1 |
| LLM system vs BO system            | 5 m section (training part) | -7 % [-17, +2]    | 0/5               | 0.095 | -0 % [-2, +1]            | -12 % [-27, +1]   |          1 |
| LLM system vs BO system            | 15 m section                | +3 % [-4, +9]     | 3/5               | 0.303 | +0 % [-5, +5]            | +5 % [-13, +20]   |          1 |
| LLM system vs BO system            | Outage                      | -4 % [-82, +40]   | 2/5               | 0.854 | +4 % [-72345, +100]      | -10 % [-161, +54] |          1 |
