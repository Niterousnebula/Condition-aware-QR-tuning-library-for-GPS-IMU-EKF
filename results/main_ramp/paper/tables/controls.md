## Controls, test part, horizontal RMSE (m), mean ± std over noise draws

| Drive                    | Method                   | 15 m section   | Normal GPS     | 30 s from the first fix after the outage   | Outage           | NIS / dof       |
|:-------------------------|:-------------------------|:---------------|:---------------|:-------------------------------------------|:-----------------|:----------------|
| i2Nav-Robot playground00 | GWO, one Q/R (no suite)  | 15.34 ± 0.96   | 1.96 ± 0.24    | 1.72 ± 0.38                                | 57.63 ± 21.29    | 17.76 ± 6.44    |
| i2Nav-Robot playground00 | BO, one Q/R (no suite)   | 15.22 ± 1.05   | 1.92 ± 0.19    | 1.71 ± 0.55                                | 12.78 ± 18.62    | 11.23 ± 4.30    |
| i2Nav-Robot playground00 | Detector R, no tuning    | 15.21 ± 1.02   | 2.33 ± 0.11    | 1.47 ± 0.02                                | 2.50 ± 0.78      | 2.60 ± 0.24     |
| i2Nav-Robot playground00 | Sage-Husa adaptive R [3] | 30.00 ± 35.74  | 77.01 ± 115.39 | 90.80 ± 176.97                             | 94.69 ± 195.55   | 3.27 ± 5.88     |
| i2Nav-Robot street00     | GWO, one Q/R (no suite)  | 15.01 ± 0.24   | 1.40 ± 0.14    | 1.03 ± 0.30                                | 26.26 ± 36.32    | 24.73 ± 3.39    |
| i2Nav-Robot street00     | BO, one Q/R (no suite)   | 14.98 ± 0.23   | 1.32 ± 0.03    | 0.90 ± 0.01                                | 6.75 ± 4.85      | 72.28 ± 29.05   |
| i2Nav-Robot street00     | Detector R, no tuning    | 14.96 ± 0.19   | 2.07 ± 0.17    | 0.89                                       | 2.27 ± 0.13      | 1.77 ± 0.19     |
| i2Nav-Robot street00     | Sage-Husa adaptive R [3] | 14.99 ± 0.28   | 92.27 ± 54.83  | 87.92 ± 54.36                              | 93.19 ± 60.33    | 8.73 ± 3.32     |
| Rig car A                | GWO, one Q/R (no suite)  | 15.21 ± 1.80   | 5.11 ± 0.25    | 3.07 ± 0.14                                | 179.18 ± 51.67   | 1.40 ± 0.82     |
| Rig car A                | BO, one Q/R (no suite)   | 15.61 ± 2.24   | 6.13 ± 1.18    | 3.01 ± 0.14                                | 246.02 ± 59.47   | 15.36 ± 14.68   |
| Rig car A                | Detector R, no tuning    | 15.23 ± 2.53   | 7.55 ± 0.52    | 4.95 ± 0.10                                | 458.65 ± 24.13   | 2.78 ± 0.16     |
| Rig car A                | Sage-Husa adaptive R [3] | 25.04 ± 3.39   | 31.03 ± 0.25   | 69.25 ± 2.76                               | 530.51 ± 4.39    | 0.34 ± 0.01     |
| Rig car B                | GWO, one Q/R (no suite)  | 13.46 ± 2.51   | 9.62 ± 3.53    | 5.88 ± 3.16                                | 257.04 ± 143.51  | 6.27 ± 2.92     |
| Rig car B                | BO, one Q/R (no suite)   | 14.70 ± 1.98   | 8.14 ± 2.12    | 4.61 ± 2.05                                | 554.16 ± 895.59  | 139.61 ± 255.21 |
| Rig car B                | Detector R, no tuning    | 14.19 ± 2.17   | 7.48 ± 0.16    | 4.05 ± 0.07                                | 188.68 ± 20.31   | 0.83 ± 0.08     |
| Rig car B                | Sage-Husa adaptive R [3] | 21.77 ± 8.25   | 70.72 ± 13.46  | 302.08 ± 83.09                             | 1470.04 ± 143.97 | 1.30 ± 0.05     |
| Rig car C                | GWO, one Q/R (no suite)  | 16.14 ± 2.22   | 7.82 ± 1.31    | 4.57 ± 0.94                                | 196.26 ± 108.44  | 3.40 ± 2.59     |
| Rig car C                | BO, one Q/R (no suite)   | 17.33 ± 3.16   | 7.17 ± 0.57    | 4.44 ± 1.43                                | 199.44 ± 75.09   | 5.30 ± 5.74     |
| Rig car C                | Detector R, no tuning    | 16.47 ± 1.91   | 9.96 ± 0.45    | 5.99 ± 0.40                                | 597.69 ± 8.99    | 2.71 ± 0.16     |
| Rig car C                | Sage-Husa adaptive R [3] | 23.45 ± 1.15   | 52.42 ± 5.78   | 41.06 ± 10.15                              | 475.69 ± 27.48   | 1.47 ± 0.23     |
