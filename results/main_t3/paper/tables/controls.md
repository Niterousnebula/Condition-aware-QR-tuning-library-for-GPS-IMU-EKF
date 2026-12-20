## Controls, test part, horizontal RMSE (m), mean ± std over noise draws

| Drive                    | Method                   | 15 m section    | Normal GPS      | 30 s from the first fix after the outage   | Outage           | NIS / dof       |
|:-------------------------|:-------------------------|:----------------|:----------------|:-------------------------------------------|:-----------------|:----------------|
| i2Nav-Robot playground00 | GWO, one Q/R (no suite)  | 5.40 ± 2.36     | 1.91 ± 0.58     | 1.55 ± 0.04                                | 3.61 ± 1.57      | 1.89 ± 1.02     |
| i2Nav-Robot playground00 | BO, one Q/R (no suite)   | 4.19 ± 0.88     | 1.58 ± 0.07     | 1.48 ± 0.12                                | 3.69 ± 2.46      | 2.06 ± 2.23     |
| i2Nav-Robot playground00 | Detector R, no tuning    | 5.68 ± 2.12     | 1.37 ± 0.02     | 1.47 ± 0.01                                | 2.03 ± 0.60      | 0.52 ± 0.33     |
| i2Nav-Robot playground00 | Sage-Husa adaptive R [3] | 191.86 ± 183.90 | 114.93 ± 133.15 | 121.89 ± 167.42                            | 127.92 ± 168.23  | 7.67 ± 3.64     |
| i2Nav-Robot street00     | GWO, one Q/R (no suite)  | 3.28 ± 1.08     | 1.39 ± 0.13     | 1.28 ± 0.27                                | 5.15 ± 3.43      | 2.05 ± 0.80     |
| i2Nav-Robot street00     | BO, one Q/R (no suite)   | 3.23 ± 0.84     | 1.39 ± 0.16     | 1.26 ± 0.31                                | 5.90 ± 3.42      | 1.00 ± 0.31     |
| i2Nav-Robot street00     | Detector R, no tuning    | 3.40 ± 0.82     | 1.29 ± 0.11     | 0.89                                       | 2.25 ± 0.01      | 0.30 ± 0.09     |
| i2Nav-Robot street00     | Sage-Husa adaptive R [3] | 43.06 ± 32.05   | 23.56 ± 29.76   | 23.82 ± 40.69                              | 31.73 ± 42.96    | 5.30 ± 5.58     |
| Rig car A                | GWO, one Q/R (no suite)  | 12.16 ± 2.19    | 5.05 ± 0.58     | 3.07 ± 0.07                                | 233.57 ± 36.36   | 4.51 ± 3.60     |
| Rig car A                | BO, one Q/R (no suite)   | 10.99 ± 2.39    | 5.17 ± 0.32     | 2.99 ± 0.04                                | 195.65 ± 68.16   | 22.39 ± 19.47   |
| Rig car A                | Detector R, no tuning    | 13.47 ± 1.67    | 7.82 ± 0.63     | 4.94 ± 0.07                                | 466.78 ± 21.91   | 2.71 ± 0.09     |
| Rig car A                | Sage-Husa adaptive R [3] | 22.04 ± 3.17    | 30.93 ± 0.21    | 71.19 ± 1.19                               | 533.02 ± 2.93    | 0.34            |
| Rig car B                | GWO, one Q/R (no suite)  | 9.87 ± 2.70     | 8.29 ± 2.51     | 5.18 ± 2.54                                | 213.23 ± 104.61  | 7.09 ± 4.00     |
| Rig car B                | BO, one Q/R (no suite)   | 11.36 ± 0.76    | 6.80 ± 0.68     | 3.51 ± 0.54                                | 343.24 ± 169.90  | 112.57 ± 136.31 |
| Rig car B                | Detector R, no tuning    | 8.64 ± 1.17     | 7.22 ± 0.32     | 4.02 ± 0.05                                | 200.79 ± 16.29   | 0.87 ± 0.10     |
| Rig car B                | Sage-Husa adaptive R [3] | 16.97 ± 5.77    | 64.98 ± 24.19   | 253.17 ± 143.34                            | 1389.53 ± 183.89 | 1.25 ± 0.17     |
| Rig car C                | GWO, one Q/R (no suite)  | 7.74 ± 0.43     | 7.44 ± 0.68     | 5.75 ± 0.26                                | 119.85 ± 85.05   | 6.35 ± 10.92    |
| Rig car C                | BO, one Q/R (no suite)   | 9.26 ± 1.69     | 7.35 ± 1.19     | 5.41 ± 1.15                                | 216.90 ± 129.56  | 65.08 ± 93.34   |
| Rig car C                | Detector R, no tuning    | 9.46 ± 1.19     | 8.86 ± 0.30     | 5.84 ± 0.15                                | 597.28 ± 3.36    | 2.76 ± 0.14     |
| Rig car C                | Sage-Husa adaptive R [3] | 16.49 ± 2.01    | 52.95 ± 5.83    | 39.24 ± 4.19                               | 467.65 ± 15.69   | 1.09 ± 0.26     |
