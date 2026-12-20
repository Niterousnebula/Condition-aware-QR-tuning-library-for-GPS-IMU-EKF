## Controls, test part, horizontal RMSE (m), mean ± std over noise draws

| Drive                    | Method                   | 15 m section    | Normal GPS      | 30 s from the first fix after the outage   | Outage           | NIS / dof     |
|:-------------------------|:-------------------------|:----------------|:----------------|:-------------------------------------------|:-----------------|:--------------|
| i2Nav-Robot playground00 | GWO, one Q/R (no suite)  | 17.25 ± 6.46    | 1.70 ± 0.22     | 1.50 ± 0.02                                | 4.67 ± 1.85      | 15.22 ± 15.19 |
| i2Nav-Robot playground00 | BO, one Q/R (no suite)   | 17.26 ± 6.36    | 1.69 ± 0.22     | 1.58 ± 0.18                                | 11.95 ± 14.27    | 35.19 ± 49.71 |
| i2Nav-Robot playground00 | Detector R, no tuning    | 18.64 ± 4.69    | 1.89 ± 0.31     | 1.49 ± 0.05                                | 5.74 ± 3.27      | 1.60 ± 0.40   |
| i2Nav-Robot playground00 | Sage-Husa adaptive R [3] | 336.53 ± 364.08 | 248.10 ± 317.93 | 282.60 ± 349.16                            | 278.25 ± 310.16  | 11.37 ± 11.26 |
| i2Nav-Robot street00     | GWO, one Q/R (no suite)  | 11.59 ± 3.67    | 1.45 ± 0.33     | 1.22 ± 0.65                                | 30.64 ± 41.54    | 50.58 ± 81.42 |
| i2Nav-Robot street00     | BO, one Q/R (no suite)   | 11.42 ± 3.57    | 1.27 ± 0.05     | 0.90 ± 0.03                                | 10.64 ± 13.41    | 48.11 ± 59.29 |
| i2Nav-Robot street00     | Detector R, no tuning    | 11.11 ± 4.01    | 1.54 ± 0.17     | 0.89                                       | 2.23 ± 0.02      | 2.01 ± 0.74   |
| i2Nav-Robot street00     | Sage-Husa adaptive R [3] | 98.28 ± 153.17  | 42.21 ± 38.93   | 62.45 ± 56.33                              | 58.27 ± 52.18    | 8.76 ± 7.81   |
| Rig car A                | GWO, one Q/R (no suite)  | 13.19 ± 2.51    | 5.01 ± 0.59     | 3.07 ± 0.13                                | 164.72 ± 78.43   | 1.67 ± 1.36   |
| Rig car A                | BO, one Q/R (no suite)   | 13.02 ± 2.32    | 5.25 ± 0.41     | 2.95 ± 0.04                                | 241.55 ± 77.06   | 11.19 ± 3.69  |
| Rig car A                | Detector R, no tuning    | 13.07 ± 2.37    | 7.26 ± 0.26     | 4.93 ± 0.20                                | 460.62 ± 78.19   | 2.71 ± 0.17   |
| Rig car A                | Sage-Husa adaptive R [3] | 21.69 ± 1.53    | 30.63 ± 0.11    | 69.94 ± 2.29                               | 530.64 ± 5.84    | 0.34          |
| Rig car B                | GWO, one Q/R (no suite)  | 11.51 ± 8.68    | 9.85 ± 3.45     | 6.40 ± 2.64                                | 185.05 ± 81.14   | 9.59 ± 6.71   |
| Rig car B                | BO, one Q/R (no suite)   | 15.88 ± 6.27    | 6.11 ± 0.17     | 3.23 ± 0.64                                | 190.23 ± 150.76  | 14.29 ± 12.22 |
| Rig car B                | Detector R, no tuning    | 13.56 ± 7.59    | 7.10 ± 0.06     | 4.03 ± 0.06                                | 202.09 ± 21.87   | 0.81 ± 0.05   |
| Rig car B                | Sage-Husa adaptive R [3] | 23.22 ± 4.76    | 74.76 ± 12.91   | 320.02 ± 78.49                             | 1475.29 ± 112.77 | 1.34 ± 0.06   |
| Rig car C                | GWO, one Q/R (no suite)  | 14.05 ± 5.18    | 6.44 ± 0.81     | 4.36 ± 1.33                                | 190.60 ± 14.61   | 3.58 ± 2.99   |
| Rig car C                | BO, one Q/R (no suite)   | 13.36 ± 5.02    | 6.88 ± 1.26     | 4.63 ± 1.65                                | 249.69 ± 60.87   | 16.19 ± 10.14 |
| Rig car C                | Detector R, no tuning    | 14.63 ± 2.75    | 9.41 ± 0.22     | 5.95 ± 0.27                                | 599.34 ± 4.68    | 2.76 ± 0.07   |
| Rig car C                | Sage-Husa adaptive R [3] | 21.06 ± 6.10    | 54.47 ± 4.43    | 43.94 ± 3.00                               | 478.31 ± 30.70   | 1.08 ± 0.21   |
