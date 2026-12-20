## Controls, test part, horizontal RMSE (m), mean ± std over noise draws

| Drive                    | Method                   | 15 m section    | Normal GPS      | 30 s from the first fix after the outage   | Outage           | NIS / dof       |
|:-------------------------|:-------------------------|:----------------|:----------------|:-------------------------------------------|:-----------------|:----------------|
| i2Nav-Robot playground00 | GWO, one Q/R (no suite)  | 6.27 ± 1.31     | 1.70 ± 0.21     | 1.54 ± 0.11                                | 2.08 ± 0.82      | 3.61 ± 2.20     |
| i2Nav-Robot playground00 | BO, one Q/R (no suite)   | 5.88 ± 1.34     | 1.98 ± 0.57     | 1.47 ± 0.11                                | 3.35 ± 2.04      | 10.12 ± 20.78   |
| i2Nav-Robot playground00 | Detector R, no tuning    | 10.36 ± 3.80    | 1.43 ± 0.07     | 1.48 ± 0.01                                | 2.09 ± 0.48      | 0.71 ± 0.27     |
| i2Nav-Robot playground00 | Sage-Husa adaptive R [3] | 228.66 ± 361.35 | 214.27 ± 403.57 | 267.00 ± 526.00                            | 266.50 ± 498.52  | 9.17 ± 11.12    |
| i2Nav-Robot street00     | GWO, one Q/R (no suite)  | 5.70 ± 1.24     | 1.50 ± 0.12     | 1.67 ± 0.54                                | 4.01 ± 2.79      | 4.37 ± 2.51     |
| i2Nav-Robot street00     | BO, one Q/R (no suite)   | 5.54 ± 1.03     | 1.52 ± 0.16     | 1.69 ± 0.55                                | 6.10 ± 4.31      | 2.71 ± 2.61     |
| i2Nav-Robot street00     | Detector R, no tuning    | 6.66 ± 1.35     | 1.28 ± 0.05     | 0.89                                       | 2.25 ± 0.01      | 0.57 ± 0.18     |
| i2Nav-Robot street00     | Sage-Husa adaptive R [3] | 64.00 ± 51.21   | 34.22 ± 22.07   | 43.72 ± 57.43                              | 40.21 ± 48.79    | 5.87 ± 2.73     |
| Rig car A                | GWO, one Q/R (no suite)  | 11.58 ± 1.84    | 5.08 ± 0.32     | 3.04 ± 0.11                                | 177.78 ± 85.83   | 5.52 ± 6.15     |
| Rig car A                | BO, one Q/R (no suite)   | 11.31 ± 0.86    | 6.04 ± 1.41     | 2.97 ± 0.10                                | 150.47 ± 63.64   | 29.35 ± 19.86   |
| Rig car A                | Detector R, no tuning    | 12.47 ± 2.38    | 7.51 ± 0.17     | 4.88 ± 0.11                                | 484.79 ± 40.16   | 2.74 ± 0.12     |
| Rig car A                | Sage-Husa adaptive R [3] | 22.20 ± 1.29    | 30.72 ± 0.12    | 70.45 ± 1.30                               | 530.81 ± 3.66    | 0.34            |
| Rig car B                | GWO, one Q/R (no suite)  | 11.58 ± 5.89    | 10.02 ± 3.61    | 6.69 ± 3.21                                | 314.57 ± 130.75  | 59.99 ± 118.44  |
| Rig car B                | BO, one Q/R (no suite)   | 14.21 ± 6.48    | 6.77 ± 0.30     | 3.75 ± 0.38                                | 277.53 ± 190.36  | 96.93 ± 104.75  |
| Rig car B                | Detector R, no tuning    | 10.13 ± 2.93    | 7.14 ± 0.15     | 3.97 ± 0.02                                | 206.07 ± 10.09   | 0.80 ± 0.07     |
| Rig car B                | Sage-Husa adaptive R [3] | 17.24 ± 3.94    | 64.74 ± 18.24   | 249.45 ± 106.40                            | 1344.79 ± 122.15 | 1.25 ± 0.13     |
| Rig car C                | GWO, one Q/R (no suite)  | 9.19 ± 1.72     | 7.01 ± 0.57     | 5.49 ± 0.78                                | 227.65 ± 67.35   | 7.42 ± 12.03    |
| Rig car C                | BO, one Q/R (no suite)   | 9.05 ± 3.40     | 7.35 ± 0.92     | 5.75 ± 0.90                                | 238.85 ± 59.80   | 77.37 ± 167.50  |
| Rig car C                | Detector R, no tuning    | 10.12 ± 1.60    | 8.69 ± 0.56     | 5.94 ± 0.18                                | 595.44 ± 7.13    | 2.73 ± 0.13     |
| Rig car C                | Sage-Husa adaptive R [3] | 17.08 ± 0.93    | 54.43 ± 4.09    | 41.20 ± 2.34                               | 463.12 ± 24.43   | 1.06 ± 0.07     |
| PPC nagoya_run1          | GWO, one Q/R (no suite)  | –               | 5.22 ± 0.45     | –                                          | –                | 6.54 ± 10.97    |
| PPC nagoya_run1          | BO, one Q/R (no suite)   | –               | 5.61 ± 0.29     | –                                          | –                | 22.36 ± 28.75   |
| PPC nagoya_run1          | Detector R, no tuning    | –               | 6.09            | –                                          | –                | 0.99            |
| PPC nagoya_run1          | Sage-Husa adaptive R [3] | –               | 7.03            | –                                          | –                | 0.94            |
| UrbanNav odaiba          | GWO, one Q/R (no suite)  | –               | 2.72 ± 0.02     | –                                          | –                | 1.62 ± 1.07     |
| UrbanNav odaiba          | BO, one Q/R (no suite)   | –               | 2.81 ± 0.04     | –                                          | –                | 121.71 ± 146.72 |
| UrbanNav odaiba          | Detector R, no tuning    | –               | 2.95            | –                                          | –                | 0.58            |
| UrbanNav odaiba          | Sage-Husa adaptive R [3] | –               | 2.65            | –                                          | –                | 0.90            |
