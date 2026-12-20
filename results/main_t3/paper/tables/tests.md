## Primary comparisons (named before the run): reduction across the 5 drives (each drive's mean over its draws), 95 % t-interval across drives, one-sample t-test across drives, Holm-adjusted over the 15 tests

| Comparison                         | Metric                      | All drives        | Drives improved   |     p | i2Nav-Robot         | Rig                |   p (Holm) |
|:-----------------------------------|:----------------------------|:------------------|:------------------|------:|:--------------------|:-------------------|-----------:|
| GWO system vs Default EKF (THETA0) | 5 m section (training part) | +15 % [-15, +37]  | 4/5               | 0.203 | +26 % [-876, +94]   | +7 % [-55, +44]    |      1     |
| GWO system vs Default EKF (THETA0) | 15 m section                | +30 % [-42, +66]  | 4/5               | 0.23  | +62 % [-23, +88]    | -4 % [-70, +36]    |      1     |
| GWO system vs Default EKF (THETA0) | Outage                      | +38 % [-5, +64]   | 4/5               | 0.064 | +36 % [-1773, +98]  | +40 % [-129, +84]  |      0.9   |
| BO system vs Default EKF (THETA0)  | 5 m section (training part) | +20 % [-9, +41]   | 4/5               | 0.113 | +33 % [-738, +95]   | +10 % [-38, +42]   |      1     |
| BO system vs Default EKF (THETA0)  | 15 m section                | +29 % [-36, +63]  | 4/5               | 0.22  | +59 % [+40, +72]    | -3 % [-73, +39]    |      1     |
| BO system vs Default EKF (THETA0)  | Outage                      | +44 % [+1, +69]   | 4/5               | 0.046 | +18 % [-10865, +99] | +57 % [+33, +72]   |      0.697 |
| LLM system vs Default EKF (THETA0) | 5 m section (training part) | +6 % [-50, +41]   | 4/5               | 0.739 | +25 % [-775, +94]   | -10 % [-189, +58]  |      1     |
| LLM system vs Default EKF (THETA0) | 15 m section                | +25 % [-76, +68]  | 2/5               | 0.4   | +64 % [-61, +92]    | -21 % [-132, +37]  |      1     |
| LLM system vs Default EKF (THETA0) | Outage                      | +28 % [-33, +61]  | 4/5               | 0.212 | +50 % [-241, +93]   | +8 % [-220, +74]   |      1     |
| LLM system vs GWO system           | 5 m section (training part) | -11 % [-35, +9]   | 0/5               | 0.21  | -2 % [-15, +10]     | -18 % [-88, +26]   |      1     |
| LLM system vs GWO system           | 15 m section                | -8 % [-25, +7]    | 2/5               | 0.244 | +4 % [-31, +30]     | -16 % [-37, +1]    |      1     |
| LLM system vs GWO system           | Outage                      | -17 % [-88, +27]  | 2/5               | 0.418 | +22 % [-231, +82]   | -53 % [-81, -30]   |      1     |
| LLM system vs BO system            | 5 m section (training part) | -18 % [-45, +5]   | 0/5               | 0.1   | -11 % [-19, -4]     | -22 % [-116, +31]  |      1     |
| LLM system vs BO system            | 15 m section                | -5 % [-31, +15]   | 2/5               | 0.552 | +11 % [-169, +71]   | -18 % [-40, +1]    |      1     |
| LLM system vs BO system            | Outage                      | -29 % [-224, +49] | 2/5               | 0.485 | +39 % [-1106, +97]  | -112 % [-398, +10] |      1     |
