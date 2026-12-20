# Q/R library: paper tables
Root: results\main_ramp; seeds 21, 22, 23, 24, 25; main builder llm.

## Does each full system beat raw GPS and the default EKF (THETA0)? Mean RMSE (m) over the noise draws, reduction against each (+ = lower error), draws on which it beats both (raw GPS holds its last fix through gaps and the outage)

| Drive                    | Section                     |   Raw GPS |   Default EKF | LLM system                                             | GWO system                                             | BO system                                               |
|:-------------------------|:----------------------------|----------:|--------------:|:-------------------------------------------------------|:-------------------------------------------------------|:--------------------------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part) |      5    |          5.02 | 4.99 (GPS +0 %, EKF +0 %); beats both on 2/5 draws     | 5.02 (GPS -1 %, EKF -0 %); beats both on 2/5 draws     | 4.98 (GPS +0 %, EKF +1 %); beats both on 2/5 draws      |
| i2Nav-Robot playground00 | 15 m section                |     15.1  |         15.21 | 15.22 (GPS -1 %, EKF -0 %); beats both on 1/5 draws    | 15.38 (GPS -2 %, EKF -1 %); beats both on 0/5 draws    | 15.31 (GPS -1 %, EKF -1 %); beats both on 1/5 draws     |
| i2Nav-Robot playground00 | Outage                      |     44.06 |          2.5  | 13.77 (GPS +69 %, EKF -450 %); beats both on 1/5 draws | 23.51 (GPS +47 %, EKF -839 %); beats both on 0/5 draws | 34.27 (GPS +22 %, EKF -1268 %); beats both on 1/5 draws |
| i2Nav-Robot street00     | 5 m section (training part) |      5.28 |          5    | 5.22 (GPS +1 %, EKF -5 %); beats both on 0/5 draws     | 5.21 (GPS +1 %, EKF -4 %); beats both on 0/5 draws     | 5.22 (GPS +1 %, EKF -4 %); beats both on 0/5 draws      |
| i2Nav-Robot street00     | 15 m section                |     14.83 |         14.96 | 15.01 (GPS -1 %, EKF -0 %); beats both on 0/5 draws    | 15.01 (GPS -1 %, EKF -0 %); beats both on 0/5 draws    | 14.99 (GPS -1 %, EKF -0 %); beats both on 0/5 draws     |
| i2Nav-Robot street00     | Outage                      |     44.06 |          2.27 | 19.75 (GPS +55 %, EKF -769 %); beats both on 3/5 draws | 1.37 (GPS +97 %, EKF +40 %); beats both on 5/5 draws   | 5.67 (GPS +87 %, EKF -149 %); beats both on 3/5 draws   |
| Rig car A                | 5 m section (training part) |      7.3  |          9.06 | 7.81 (GPS -7 %, EKF +14 %); beats both on 3/5 draws    | 7.17 (GPS +2 %, EKF +21 %); beats both on 3/5 draws    | 7.20 (GPS +1 %, EKF +21 %); beats both on 3/5 draws     |
| Rig car A                | 15 m section                |     14.82 |         15.23 | 17.48 (GPS -18 %, EKF -15 %); beats both on 0/5 draws  | 16.74 (GPS -13 %, EKF -10 %); beats both on 0/5 draws  | 16.70 (GPS -13 %, EKF -10 %); beats both on 0/5 draws   |
| Rig car A                | Outage                      |    384.77 |        458.65 | 221.26 (GPS +42 %, EKF +52 %); beats both on 5/5 draws | 147.23 (GPS +62 %, EKF +68 %); beats both on 5/5 draws | 313.98 (GPS +18 %, EKF +32 %); beats both on 4/5 draws  |
| Rig car B                | 5 m section (training part) |      5.94 |          7.26 | 8.50 (GPS -43 %, EKF -17 %); beats both on 0/5 draws   | 7.60 (GPS -28 %, EKF -5 %); beats both on 0/5 draws    | 7.17 (GPS -21 %, EKF +1 %); beats both on 0/5 draws     |
| Rig car B                | 15 m section                |     15.17 |         14.19 | 13.36 (GPS +12 %, EKF +6 %); beats both on 4/5 draws   | 13.86 (GPS +9 %, EKF +2 %); beats both on 3/5 draws    | 14.59 (GPS +4 %, EKF -3 %); beats both on 1/5 draws     |
| Rig car B                | Outage                      |    286.55 |        188.68 | 295.68 (GPS -3 %, EKF -57 %); beats both on 0/5 draws  | 171.40 (GPS +40 %, EKF +9 %); beats both on 3/5 draws  | 235.12 (GPS +18 %, EKF -25 %); beats both on 2/5 draws  |
| Rig car C                | 5 m section (training part) |     10.36 |         11.92 | 11.80 (GPS -14 %, EKF +1 %); beats both on 0/5 draws   | 10.64 (GPS -3 %, EKF +11 %); beats both on 1/5 draws   | 10.61 (GPS -2 %, EKF +11 %); beats both on 0/5 draws    |
| Rig car C                | 15 m section                |     16.36 |         16.47 | 15.81 (GPS +3 %, EKF +4 %); beats both on 1/5 draws    | 16.08 (GPS +2 %, EKF +2 %); beats both on 1/5 draws    | 17.28 (GPS -6 %, EKF -5 %); beats both on 0/5 draws     |
| Rig car C                | Outage                      |    284.57 |        597.69 | 443.84 (GPS -56 %, EKF +26 %); beats both on 0/5 draws | 335.03 (GPS -18 %, EKF +44 %); beats both on 1/5 draws | 306.92 (GPS -8 %, EKF +49 %); beats both on 1/5 draws   |

## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 5.00 ± 0.16                   | 15.10 ± 0.98   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 5.02 ± 0.19                   | 15.21 ± 1.02   | 2.50 ± 0.78     |
| i2Nav-Robot playground00 | GWO system           | 5.02 ± 0.23                   | 15.38 ± 0.84   | 23.51 ± 25.69   |
| i2Nav-Robot playground00 | BO system            | 4.98 ± 0.20                   | 15.31 ± 0.97   | 34.27 ± 41.83   |
| i2Nav-Robot playground00 | LLM system           | 4.99 ± 0.18                   | 15.22 ± 1.14   | 13.77 ± 18.14   |
| i2Nav-Robot street00     | Raw GPS              | 5.28 ± 0.75                   | 14.83 ± 0.25   | 44.06           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 5.00 ± 0.86                   | 14.96 ± 0.19   | 2.27 ± 0.13     |
| i2Nav-Robot street00     | GWO system           | 5.21 ± 0.76                   | 15.01 ± 0.27   | 1.37 ± 0.48     |
| i2Nav-Robot street00     | BO system            | 5.22 ± 0.75                   | 14.99 ± 0.24   | 5.67 ± 6.44     |
| i2Nav-Robot street00     | LLM system           | 5.22 ± 0.75                   | 15.01 ± 0.25   | 19.75 ± 39.16   |
| Rig car A                | Raw GPS              | 7.30 ± 2.53                   | 14.82 ± 0.94   | 384.77          |
| Rig car A                | Default EKF (THETA0) | 9.06 ± 2.20                   | 15.23 ± 2.53   | 458.65 ± 24.13  |
| Rig car A                | GWO system           | 7.17 ± 1.88                   | 16.74 ± 2.40   | 147.23 ± 40.94  |
| Rig car A                | BO system            | 7.20 ± 2.22                   | 16.70 ± 2.70   | 313.98 ± 159.87 |
| Rig car A                | LLM system           | 7.81 ± 2.63                   | 17.48 ± 4.22   | 221.26 ± 71.63  |
| Rig car B                | Raw GPS              | 5.94 ± 1.64                   | 15.17 ± 2.31   | 286.55          |
| Rig car B                | Default EKF (THETA0) | 7.26 ± 1.93                   | 14.19 ± 2.17   | 188.68 ± 20.31  |
| Rig car B                | GWO system           | 7.60 ± 1.29                   | 13.86 ± 2.73   | 171.40 ± 26.70  |
| Rig car B                | BO system            | 7.17 ± 2.36                   | 14.59 ± 2.89   | 235.12 ± 93.35  |
| Rig car B                | LLM system           | 8.50 ± 2.87                   | 13.36 ± 1.82   | 295.68 ± 106.44 |
| Rig car C                | Raw GPS              | 10.36 ± 1.57                  | 16.36 ± 3.41   | 284.57          |
| Rig car C                | Default EKF (THETA0) | 11.92 ± 1.29                  | 16.47 ± 1.91   | 597.69 ± 8.99   |
| Rig car C                | GWO system           | 10.64 ± 1.57                  | 16.08 ± 3.47   | 335.03 ± 117.84 |
| Rig car C                | BO system            | 10.61 ± 1.47                  | 17.28 ± 3.47   | 306.92 ± 40.60  |
| Rig car C                | LLM system           | 11.80 ± 1.22                  | 15.81 ± 3.77   | 443.84 ± 128.09 |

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

## RMSE reduction (positive = lower error) per drive: geometric mean over the noise draws, 95 % t-interval over the draws

| Drive                    | Metric                                   | GWO system vs Default EKF (THETA0)   | BO system vs Default EKF (THETA0)   | LLM system vs Default EKF (THETA0)   | LLM system vs GWO system   | LLM system vs BO system   | GWO system vs GWO, one Q/R (no suite)   | BO system vs BO, one Q/R (no suite)   | LLM system vs Detector R, no tuning   |
|:-------------------------|:-----------------------------------------|:-------------------------------------|:------------------------------------|:-------------------------------------|:---------------------------|:--------------------------|:----------------------------------------|:--------------------------------------|:--------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part)              | -0 % [-1, +1]                        | +1 % [+0, +1]                       | +0 % [-0, +1]                        | +1 % [-1, +2]              | -0 % [-1, +1]             | –                                       | –                                     | –                                     |
| i2Nav-Robot playground00 | 15 m section                             | -1 % [-3, +1]                        | -1 % [-2, +1]                       | +0 % [-1, +1]                        | +1 % [-2, +4]              | +1 % [-1, +3]             | -0 % [-2, +1]                           | -1 % [-2, +1]                         | +0 % [-1, +1]                         |
| i2Nav-Robot playground00 | Normal GPS                               | -24 % [-59, +4]                      | -0 % [-13, +11]                     | -15 % [-44, +8]                      | +7 % [-13, +24]            | -14 % [-51, +13]          | -48 % [-103, -8]                        | -22 % [-45, -3]                       | -15 % [-44, +8]                       |
| i2Nav-Robot playground00 | 30 s from the first fix after the outage | -51 % [-200, +24]                    | -3 % [-7, -0]                       | -15 % [-63, +18]                     | +24 % [-47, +60]           | -11 % [-60, +22]          | -30 % [-163, +35]                       | +8 % [-31, +36]                       | -15 % [-63, +18]                      |
| i2Nav-Robot playground00 | Outage                                   | -409 % [-3676, +31]                  | -418 % [-6073, +56]                 | -195 % [-1640, +50]                  | +42 % [-491, +94]          | +43 % [-641, +96]         | +78 % [-69, +97]                        | -95 % [-3294, +89]                    | -195 % [-1640, +50]                   |
| i2Nav-Robot street00     | 5 m section (training part)              | -5 % [-8, -1]                        | -5 % [-9, -1]                       | -5 % [-8, -1]                        | -0 % [-0, +0]              | -0 % [-0, +0]             | –                                       | –                                     | –                                     |
| i2Nav-Robot street00     | 15 m section                             | -0 % [-1, +1]                        | -0 % [-1, +1]                       | -0 % [-1, +1]                        | +0 % [-0, +0]              | -0 % [-0, +0]             | +0 % [-0, +0]                           | -0 % [-0, +0]                         | -0 % [-1, +1]                         |
| i2Nav-Robot street00     | Normal GPS                               | +7 % [-1, +15]                       | +9 % [-0, +17]                      | +6 % [-4, +15]                       | -1 % [-4, +1]              | -3 % [-5, -1]             | -37 % [-56, -20]                        | -43 % [-48, -38]                      | +6 % [-4, +15]                        |
| i2Nav-Robot street00     | 30 s from the first fix after the outage | +0 % [+0, +1]                        | -0 % [-1, +1]                       | -2 % [-9, +4]                        | -3 % [-10, +4]             | -2 % [-9, +5]             | +12 % [-21, +35]                        | +1 % [-0, +2]                         | -2 % [-9, +4]                         |
| i2Nav-Robot street00     | Outage                                   | +43 % [+1, +67]                      | -28 % [-606, +77]                   | -106 % [-1597, +75]                  | -261 % [-2119, +41]        | -61 % [-651, +65]         | +84 % [-30, +98]                        | +45 % [-346, +93]                     | -106 % [-1597, +75]                   |
| Rig car A                | 5 m section (training part)              | +21 % [+14, +28]                     | +21 % [+10, +31]                    | +16 % [-22, +42]                     | -7 % [-44, +21]            | -7 % [-69, +32]           | –                                       | –                                     | –                                     |
| Rig car A                | 15 m section                             | -10 % [-32, +8]                      | -10 % [-28, +6]                     | -13 % [-64, +22]                     | -3 % [-27, +16]            | -3 % [-53, +30]           | -10 % [-27, +5]                         | -7 % [-19, +4]                        | -13 % [-64, +22]                      |
| Rig car A                | Normal GPS                               | -8 % [-55, +24]                      | -29 % [-115, +22]                   | -37 % [-100, +6]                     | -26 % [-58, -1]            | -6 % [-156, +56]          | -60 % [-123, -15]                       | -61 % [-202, +14]                     | -37 % [-100, +6]                      |
| Rig car A                | 30 s from the first fix after the outage | +39 % [+37, +41]                     | +39 % [+34, +42]                    | +42 % [+36, +47]                     | +4 % [-4, +12]             | +5 % [-9, +17]            | +2 % [-5, +8]                           | -1 % [-11, +8]                        | +42 % [+36, +47]                      |
| Rig car A                | Outage                                   | +69 % [+56, +78]                     | +37 % [-8, +64]                     | +54 % [+29, +70]                     | -48 % [-202, +27]          | +26 % [-53, +65]          | +18 % [-34, +50]                        | -20 % [-156, +43]                     | +54 % [+29, +70]                      |
| Rig car B                | 5 m section (training part)              | -6 % [-47, +23]                      | +3 % [-7, +11]                      | -15 % [-28, -4]                      | -8 % [-56, +25]            | -18 % [-23, -14]          | –                                       | –                                     | –                                     |
| Rig car B                | 15 m section                             | +3 % [-7, +12]                       | -2 % [-9, +5]                       | +6 % [-10, +19]                      | +3 % [-24, +24]            | +7 % [-13, +24]           | -2 % [-42, +26]                         | +2 % [-8, +11]                        | +6 % [-10, +19]                       |
| Rig car B                | Normal GPS                               | -15 % [-32, +0]                      | -23 % [-42, -6]                     | -36 % [-54, -21]                     | -19 % [-36, -3]            | -11 % [-32, +7]           | +6 % [-62, +45]                         | -15 % [-72, +23]                      | -36 % [-54, -21]                      |
| Rig car B                | 30 s from the first fix after the outage | -13 % [-66, +23]                     | +3 % [-27, +27]                     | -23 % [-109, +28]                    | -8 % [-165, +56]           | -27 % [-158, +37]         | +13 % [-138, +68]                       | +9 % [-67, +51]                       | -23 % [-109, +28]                     |
| Rig car B                | Outage                                   | +10 % [-22, +33]                     | -17 % [-87, +26]                    | -49 % [-144, +9]                     | -65 % [-193, +7]           | -27 % [-210, +48]         | +19 % [-142, +73]                       | +5 % [-618, +88]                      | -49 % [-144, +9]                      |
| Rig car C                | 5 m section (training part)              | +11 % [+6, +16]                      | +11 % [+7, +15]                     | +1 % [-7, +9]                        | -11 % [-24, -0]            | -11 % [-23, -1]           | –                                       | –                                     | –                                     |
| Rig car C                | 15 m section                             | +4 % [-14, +18]                      | -4 % [-19, +9]                      | +6 % [-15, +23]                      | +2 % [-2, +6]              | +9 % [-18, +30]           | +1 % [-25, +22]                         | +1 % [-6, +7]                         | +6 % [-15, +23]                       |
| Rig car C                | Normal GPS                               | +10 % [-4, +23]                      | +26 % [+18, +32]                    | +5 % [-10, +17]                      | -6 % [-16, +2]             | -28 % [-39, -19]          | -15 % [-52, +12]                        | -4 % [-25, +14]                       | +5 % [-10, +17]                       |
| Rig car C                | 30 s from the first fix after the outage | +28 % [-4, +49]                      | +49 % [+43, +55]                    | +21 % [-15, +46]                     | -9 % [-51, +21]            | -56 % [-145, +0]          | +4 % [-62, +43]                         | +29 % [-7, +53]                       | +21 % [-15, +46]                      |
| Rig car C                | Outage                                   | +46 % [+20, +64]                     | +49 % [+39, +58]                    | +28 % [-2, +49]                      | -34 % [-81, +1]            | -41 % [-98, -0]           | -86 % [-213, -10]                       | -66 % [-172, -1]                      | +28 % [-2, +49]                       |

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

## Search cost per run (library, one-Q/R entry and online updates)

| Drive                    | Tuner   |   Candidates scored | Coasting runs   | Search minutes   |
|:-------------------------|:--------|--------------------:|:----------------|:-----------------|
| i2Nav-Robot playground00 | GWO     |                 157 | 8.00            | 20.05            |
| i2Nav-Robot playground00 | BO      |                 157 | 8.00            | 20.01            |
| i2Nav-Robot playground00 | LLM     |                 157 | 39.00 ± 1.87    | 49.58 ± 1.09     |
| i2Nav-Robot street00     | GWO     |                 157 | 8.00            | 23.13 ± 0.01     |
| i2Nav-Robot street00     | BO      |                 157 | 8.00            | 23.09 ± 0.01     |
| i2Nav-Robot street00     | LLM     |                 157 | 41.60 ± 3.58    | 53.56 ± 0.59     |
| Rig car A                | GWO     |                 157 | 8.00            | 6.28 ± 0.01      |
| Rig car A                | BO      |                 157 | 8.00            | 6.24 ± 0.01      |
| Rig car A                | LLM     |                 157 | 40.60 ± 2.70    | 40.56 ± 1.39     |
| Rig car B                | GWO     |                 157 | 7.80 ± 0.45     | 5.72             |
| Rig car B                | BO      |                 157 | 7.80 ± 0.45     | 5.69             |
| Rig car B                | LLM     |                 157 | 40.00 ± 1.73    | 36.93 ± 0.62     |
| Rig car C                | GWO     |                 157 | 8.00            | 6.22             |
| Rig car C                | BO      |                 157 | 5.40 ± 3.71     | 6.12 ± 0.14      |
| Rig car C                | LLM     |                 157 | 36.60 ± 1.52    | 38.90 ± 0.97     |

## Ablations (LLM builder), test part RMSE (m)

| Drive                    | Variant                                                            | 15 m section   | Normal GPS   | 30 s from the first fix after the outage   | Outage          | Draws              |
|:-------------------------|:-------------------------------------------------------------------|:---------------|:-------------|:-------------------------------------------|:----------------|:-------------------|
| i2Nav-Robot playground00 | Full LLM system                                                    | 15.22 ± 1.14   | 2.72 ± 0.62  | 1.75 ± 0.57                                | 13.77 ± 18.14   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without online update                                              | 15.22 ± 1.14   | 2.72 ± 0.62  | 1.75 ± 0.57                                | 13.77 ± 18.14   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | One Q/R for the whole drive (no library, no online update)         | 15.32 ± 0.96   | 1.78 ± 0.03  | 1.50 ± 0.01                                | 19.38 ± 27.64   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without plausibility filter (no online update)                     | 15.22 ± 1.14   | 2.35 ± 0.72  | 1.73 ± 0.53                                | 37.68 ± 51.19   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | True condition instead of detector (no online update; upper bound) | 13.98 ± 2.53   | 2.05 ± 0.16  | 1.48 ± 0.01                                | 3.48 ± 1.29     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Full LLM system                                                    | 15.01 ± 0.25   | 1.94 ± 0.03  | 0.91 ± 0.05                                | 19.75 ± 39.16   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without online update                                              | 15.01 ± 0.25   | 1.94 ± 0.03  | 0.91 ± 0.05                                | 19.75 ± 39.16   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | One Q/R for the whole drive (no library, no online update)         | 15.00 ± 0.25   | 1.43 ± 0.11  | 0.90 ± 0.03                                | 19.77 ± 39.72   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without plausibility filter (no online update)                     | 15.01 ± 0.25   | 1.41 ± 0.05  | 0.91 ± 0.05                                | 19.85 ± 39.02   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | True condition instead of detector (no online update; upper bound) | 12.98 ± 1.13   | 1.67 ± 0.08  | 0.89                                       | 1.99 ± 0.25     | 21, 22, 23, 24, 25 |
| Rig car A                | Full LLM system                                                    | 17.48 ± 4.22   | 10.73 ± 3.31 | 2.90 ± 0.21                                | 221.26 ± 71.63  | 21, 22, 23, 24, 25 |
| Rig car A                | Without online update                                              | 17.48 ± 4.22   | 10.75 ± 3.35 | 2.90 ± 0.21                                | 221.26 ± 71.63  | 21, 22, 23, 24, 25 |
| Rig car A                | One Q/R for the whole drive (no library, no online update)         | 17.19 ± 3.62   | 8.18 ± 4.86  | 3.13 ± 0.23                                | 233.73 ± 54.43  | 21, 22, 23, 24, 25 |
| Rig car A                | Without plausibility filter (no online update)                     | 17.39 ± 4.22   | 10.05 ± 4.82 | 2.95 ± 0.25                                | 238.63 ± 81.12  | 21, 22, 23, 24, 25 |
| Rig car A                | True condition instead of detector (no online update; upper bound) | 18.40 ± 4.09   | 8.89 ± 1.76  | 2.84 ± 0.15                                | 171.06 ± 80.58  | 21, 22, 23, 24, 25 |
| Rig car B                | Full LLM system                                                    | 13.36 ± 1.82   | 10.25 ± 1.02 | 5.30 ± 2.06                                | 295.68 ± 106.44 | 21, 22, 23, 24, 25 |
| Rig car B                | Without online update                                              | 13.36 ± 1.82   | 10.23 ± 1.01 | 5.30 ± 2.06                                | 295.68 ± 106.44 | 21, 22, 23, 24, 25 |
| Rig car B                | One Q/R for the whole drive (no library, no online update)         | 14.45 ± 0.98   | 7.15 ± 1.13  | 3.67 ± 1.20                                | 353.12 ± 164.13 | 21, 22, 23, 24, 25 |
| Rig car B                | Without plausibility filter (no online update)                     | 13.54 ± 1.66   | 8.51 ± 1.75  | 5.29 ± 2.07                                | 319.30 ± 137.92 | 21, 22, 23, 24, 25 |
| Rig car B                | True condition instead of detector (no online update; upper bound) | 13.01 ± 2.75   | 9.33 ± 0.75  | 5.25 ± 2.05                                | 320.18 ± 54.41  | 21, 22, 23, 24, 25 |
| Rig car C                | Full LLM system                                                    | 15.81 ± 3.77   | 9.58 ± 1.32  | 4.91 ± 1.48                                | 443.84 ± 128.09 | 21, 22, 23, 24, 25 |
| Rig car C                | Without online update                                              | 15.81 ± 3.77   | 9.58 ± 1.32  | 4.91 ± 1.48                                | 443.84 ± 128.09 | 21, 22, 23, 24, 25 |
| Rig car C                | One Q/R for the whole drive (no library, no online update)         | 16.07 ± 3.59   | 7.57 ± 1.40  | 4.65 ± 1.76                                | 581.89 ± 391.69 | 21, 22, 23, 24, 25 |
| Rig car C                | Without plausibility filter (no online update)                     | 15.83 ± 3.78   | 8.29 ± 1.30  | 5.02 ± 1.43                                | 438.54 ± 130.44 | 21, 22, 23, 24, 25 |
| Rig car C                | True condition instead of detector (no online update; upper bound) | 16.64 ± 1.03   | 9.30 ± 0.87  | 4.88 ± 1.52                                | 435.17 ± 107.31 | 21, 22, 23, 24, 25 |

## LLM cost

| Drive                    |   LLM calls per run | Prompt tokens per call   | Reply tokens per call   | Settings parsed   | Seconds per call   | LLM minutes per run   |
|:-------------------------|--------------------:|:-------------------------|:------------------------|:------------------|:-------------------|:----------------------|
| i2Nav-Robot playground00 |                  19 | 1202.55 ± 6.84           | 325.83 ± 3.05           | 100 %             | 36.81 ± 2.28       | 11.66 ± 0.72          |
| i2Nav-Robot street00     |                  19 | 1207.11 ± 3.87           | 330.86 ± 3.33           | 100 %             | 40.56 ± 3.61       | 12.84 ± 1.14          |
| Rig car A                |                  19 | 1320.39 ± 3.97           | 357.97 ± 2.47           | 100 %             | 53.39 ± 4.10       | 16.91 ± 1.30          |
| Rig car B                |                  19 | 1321.27 ± 3.40           | 357.26 ± 5.01           | 100 %             | 51.69 ± 3.02       | 16.37 ± 0.96          |
| Rig car C                |                  19 | 1323.43 ± 4.86           | 359.62 ± 3.74           | 100 %             | 48.63 ± 3.02       | 15.40 ± 0.96          |

## Condition detector (noise draw 21)

| Drive                    | Agreement, test part   | Agreement, initialization   |   Onset delay, 5 m (s) |   Onset delay, 15 m (s) |   Without trigger, 15 m (s) |
|:-------------------------|:-----------------------|:----------------------------|-----------------------:|------------------------:|----------------------------:|
| i2Nav-Robot playground00 | 92.6 %                 | 88.3 %                      |                    nan |                     nan |                         nan |
| i2Nav-Robot street00     | 92.0 %                 | 89.1 %                      |                    nan |                     nan |                         nan |
| Rig car A                | 77.0 %                 | 63.5 %                      |                    nan |                     nan |                         nan |
| Rig car B                | 82.3 %                 | 73.8 %                      |                    nan |                     nan |                         nan |
| Rig car C                | 79.1 %                 | 61.5 %                      |                     88 |                     nan |                         nan |
