## Primary comparisons (named before the run): reduction across the 5 drives (each drive's mean over its draws), 95 % t-interval across drives, one-sample t-test across drives, Holm-adjusted over the 15 tests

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
