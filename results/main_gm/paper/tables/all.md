# Q/R library: paper tables
Root: results\main_gm; seeds 21, 22, 23, 24, 25; main builder llm.

## Does each full system beat raw GPS and the default EKF (THETA0)? Mean RMSE (m) over the noise draws, reduction against each (+ = lower error), draws on which it beats both (raw GPS holds its last fix through gaps and the outage)

| Drive                    | Section                     |   Raw GPS |   Default EKF | LLM system                                             | GWO system                                             | BO system                                              |
|:-------------------------|:----------------------------|----------:|--------------:|:-------------------------------------------------------|:-------------------------------------------------------|:-------------------------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part) |      3.87 |          4    | 4.07 (GPS -5 %, EKF -2 %); beats both on 0/5 draws     | 4.02 (GPS -4 %, EKF -0 %); beats both on 1/5 draws     | 3.96 (GPS -2 %, EKF +1 %); beats both on 1/5 draws     |
| i2Nav-Robot playground00 | 15 m section                |     17.04 |         17.39 | 18.44 (GPS -8 %, EKF -6 %); beats both on 0/5 draws    | 18.33 (GPS -8 %, EKF -5 %); beats both on 2/5 draws    | 18.22 (GPS -7 %, EKF -5 %); beats both on 1/5 draws    |
| i2Nav-Robot playground00 | Outage                      |     44.06 |          7.85 | 6.21 (GPS +86 %, EKF +21 %); beats both on 3/5 draws   | 30.75 (GPS +30 %, EKF -292 %); beats both on 3/5 draws | 13.53 (GPS +69 %, EKF -72 %); beats both on 3/5 draws  |
| i2Nav-Robot street00     | 5 m section (training part) |      6.06 |          6.12 | 6.17 (GPS -2 %, EKF -1 %); beats both on 1/5 draws     | 6.15 (GPS -2 %, EKF -0 %); beats both on 2/5 draws     | 6.12 (GPS -1 %, EKF -0 %); beats both on 3/5 draws     |
| i2Nav-Robot street00     | 15 m section                |     11.28 |         11.03 | 10.72 (GPS +5 %, EKF +3 %); beats both on 2/5 draws    | 10.60 (GPS +6 %, EKF +4 %); beats both on 3/5 draws    | 10.71 (GPS +5 %, EKF +3 %); beats both on 3/5 draws    |
| i2Nav-Robot street00     | Outage                      |     44.06 |          2.23 | 2.05 (GPS +95 %, EKF +8 %); beats both on 5/5 draws    | 18.33 (GPS +58 %, EKF -722 %); beats both on 2/5 draws | 19.83 (GPS +55 %, EKF -790 %); beats both on 1/5 draws |
| Rig car A                | 5 m section (training part) |      7.53 |          9.11 | 7.71 (GPS -2 %, EKF +15 %); beats both on 2/5 draws    | 7.62 (GPS -1 %, EKF +16 %); beats both on 3/5 draws    | 7.78 (GPS -3 %, EKF +15 %); beats both on 3/5 draws    |
| Rig car A                | 15 m section                |     13.09 |         13.05 | 14.62 (GPS -12 %, EKF -12 %); beats both on 0/5 draws  | 14.85 (GPS -13 %, EKF -14 %); beats both on 3/5 draws  | 15.11 (GPS -15 %, EKF -16 %); beats both on 2/5 draws  |
| Rig car A                | Outage                      |    384.77 |        460.17 | 225.03 (GPS +42 %, EKF +51 %); beats both on 5/5 draws | 170.19 (GPS +56 %, EKF +63 %); beats both on 5/5 draws | 244.28 (GPS +37 %, EKF +47 %); beats both on 4/5 draws |
| Rig car B                | 5 m section (training part) |      4.68 |          6.36 | 7.23 (GPS -55 %, EKF -14 %); beats both on 0/5 draws   | 6.28 (GPS -34 %, EKF +1 %); beats both on 0/5 draws    | 6.89 (GPS -47 %, EKF -8 %); beats both on 0/5 draws    |
| Rig car B                | 15 m section                |     15.12 |         13.58 | 13.15 (GPS +13 %, EKF +3 %); beats both on 4/5 draws   | 13.49 (GPS +11 %, EKF +1 %); beats both on 3/5 draws   | 13.29 (GPS +12 %, EKF +2 %); beats both on 3/5 draws   |
| Rig car B                | Outage                      |    286.55 |        202.04 | 309.86 (GPS -8 %, EKF -53 %); beats both on 1/5 draws  | 187.22 (GPS +35 %, EKF +7 %); beats both on 4/5 draws  | 202.49 (GPS +29 %, EKF -0 %); beats both on 3/5 draws  |
| Rig car C                | 5 m section (training part) |     10.42 |         12    | 11.36 (GPS -9 %, EKF +5 %); beats both on 1/5 draws    | 10.96 (GPS -5 %, EKF +9 %); beats both on 1/5 draws    | 11.19 (GPS -7 %, EKF +7 %); beats both on 2/5 draws    |
| Rig car C                | 15 m section                |     15.09 |         14.61 | 11.46 (GPS +24 %, EKF +22 %); beats both on 3/5 draws  | 11.65 (GPS +23 %, EKF +20 %); beats both on 4/5 draws  | 11.60 (GPS +23 %, EKF +21 %); beats both on 3/5 draws  |
| Rig car C                | Outage                      |    284.57 |        598.63 | 363.18 (GPS -28 %, EKF +39 %); beats both on 1/5 draws | 278.62 (GPS +2 %, EKF +53 %); beats both on 3/5 draws  | 275.08 (GPS +3 %, EKF +54 %); beats both on 2/5 draws  |

## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 3.87 ± 0.33                   | 17.04 ± 6.33   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 4.00 ± 0.34                   | 17.39 ± 5.54   | 7.85 ± 5.32     |
| i2Nav-Robot playground00 | GWO system           | 4.02 ± 0.36                   | 18.33 ± 7.84   | 30.75 ± 39.98   |
| i2Nav-Robot playground00 | BO system            | 3.96 ± 0.34                   | 18.22 ± 6.96   | 13.53 ± 20.72   |
| i2Nav-Robot playground00 | LLM system           | 4.07 ± 0.36                   | 18.44 ± 6.77   | 6.21 ± 3.30     |
| i2Nav-Robot street00     | Raw GPS              | 6.06 ± 2.57                   | 11.28 ± 3.23   | 44.06           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 6.12 ± 2.48                   | 11.03 ± 4.14   | 2.23 ± 0.05     |
| i2Nav-Robot street00     | GWO system           | 6.15 ± 2.69                   | 10.60 ± 2.88   | 18.33 ± 36.53   |
| i2Nav-Robot street00     | BO system            | 6.12 ± 2.82                   | 10.71 ± 2.71   | 19.83 ± 36.07   |
| i2Nav-Robot street00     | LLM system           | 6.17 ± 2.64                   | 10.72 ± 3.38   | 2.05 ± 0.08     |
| Rig car A                | Raw GPS              | 7.53 ± 1.07                   | 13.09 ± 2.21   | 384.77          |
| Rig car A                | Default EKF (THETA0) | 9.11 ± 1.48                   | 13.05 ± 2.21   | 460.17 ± 81.05  |
| Rig car A                | GWO system           | 7.62 ± 2.01                   | 14.85 ± 2.72   | 170.19 ± 24.65  |
| Rig car A                | BO system            | 7.78 ± 1.75                   | 15.11 ± 3.06   | 244.28 ± 119.58 |
| Rig car A                | LLM system           | 7.71 ± 2.24                   | 14.62 ± 2.07   | 225.03 ± 93.68  |
| Rig car B                | Raw GPS              | 4.68 ± 1.67                   | 15.12 ± 6.82   | 286.55          |
| Rig car B                | Default EKF (THETA0) | 6.36 ± 1.87                   | 13.58 ± 7.60   | 202.04 ± 21.78  |
| Rig car B                | GWO system           | 6.28 ± 1.82                   | 13.49 ± 6.76   | 187.22 ± 113.28 |
| Rig car B                | BO system            | 6.89 ± 1.82                   | 13.29 ± 5.77   | 202.49 ± 90.65  |
| Rig car B                | LLM system           | 7.23 ± 3.19                   | 13.15 ± 6.74   | 309.86 ± 89.24  |
| Rig car C                | Raw GPS              | 10.42 ± 0.85                  | 15.09 ± 4.14   | 284.57          |
| Rig car C                | Default EKF (THETA0) | 12.00 ± 0.89                  | 14.61 ± 2.71   | 598.63 ± 3.75   |
| Rig car C                | GWO system           | 10.96 ± 0.68                  | 11.65 ± 2.58   | 278.62 ± 90.65  |
| Rig car C                | BO system            | 11.19 ± 1.13                  | 11.60 ± 3.91   | 275.08 ± 94.91  |
| Rig car C                | LLM system           | 11.36 ± 0.92                  | 11.46 ± 2.85   | 363.18 ± 69.96  |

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

## RMSE reduction (positive = lower error) per drive: geometric mean over the noise draws, 95 % t-interval over the draws

| Drive                    | Metric                                   | GWO system vs Default EKF (THETA0)   | BO system vs Default EKF (THETA0)   | LLM system vs Default EKF (THETA0)   | LLM system vs GWO system   | LLM system vs BO system   | GWO system vs GWO, one Q/R (no suite)   | BO system vs BO, one Q/R (no suite)   | LLM system vs Detector R, no tuning   |
|:-------------------------|:-----------------------------------------|:-------------------------------------|:------------------------------------|:-------------------------------------|:---------------------------|:--------------------------|:----------------------------------------|:--------------------------------------|:--------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part)              | -0 % [-7, +6]                        | +1 % [-3, +5]                       | -2 % [-7, +3]                        | -1 % [-3, +0]              | -3 % [-4, -1]             | –                                       | –                                     | –                                     |
| i2Nav-Robot playground00 | 15 m section                             | -3 % [-18, +11]                      | -3 % [-14, +7]                      | -4 % [-19, +9]                       | -2 % [-23, +16]            | -1 % [-15, +11]           | -5 % [-20, +8]                          | -5 % [-13, +3]                        | +4 % [-22, +25]                       |
| i2Nav-Robot playground00 | Normal GPS                               | -14 % [-85, +30]                     | -23 % [-99, +24]                    | -8 % [-23, +5]                       | +5 % [-63, +45]            | +12 % [-51, +49]          | -23 % [-101, +25]                       | -34 % [-117, +18]                     | -5 % [-15, +4]                        |
| i2Nav-Robot playground00 | 30 s from the first fix after the outage | -11 % [-62, +24]                     | -12 % [-70, +26]                    | +2 % [-2, +6]                        | +12 % [-25, +37]           | +13 % [-28, +40]          | -12 % [-58, +20]                        | -9 % [-69, +30]                       | +0 % [-4, +4]                         |
| i2Nav-Robot playground00 | Outage                                   | -83 % [-1356, +77]                   | +4 % [-922, +91]                    | +13 % [-51, +50]                     | +52 % [-433, +96]          | +10 % [-713, +90]         | -162 % [-2309, +71]                     | +18 % [-1013, +94]                    | -14 % [-269, +65]                     |
| i2Nav-Robot street00     | 5 m section (training part)              | +0 % [-7, +7]                        | +1 % [-5, +8]                       | -0 % [-4, +4]                        | -0 % [-6, +5]              | -2 % [-7, +3]             | –                                       | –                                     | –                                     |
| i2Nav-Robot street00     | 15 m section                             | +1 % [-26, +23]                      | +0 % [-30, +23]                     | +1 % [-9, +10]                       | -0 % [-25, +20]            | +1 % [-24, +21]           | +7 % [-7, +20]                          | +5 % [-14, +21]                       | +2 % [-7, +11]                        |
| i2Nav-Robot street00     | Normal GPS                               | -3 % [-18, +11]                      | +3 % [-11, +15]                     | -7 % [-40, +18]                      | -4 % [-24, +12]            | -10 % [-26, +4]           | -10 % [-38, +13]                        | -16 % [-39, +4]                       | -6 % [-42, +21]                       |
| i2Nav-Robot street00     | 30 s from the first fix after the outage | -13 % [-49, +14]                     | -11 % [-44, +15]                    | +1 % [-0, +2]                        | +12 % [-14, +33]           | +10 % [-16, +31]          | +10 % [-18, +31]                        | -10 % [-45, +17]                      | +1 % [-0, +2]                         |
| i2Nav-Robot street00     | Outage                                   | -65 % [-1578, +84]                   | -170 % [-1849, +63]                 | +8 % [+5, +12]                       | +44 % [-477, +95]          | +66 % [-151, +95]         | +66 % [-391, +98]                       | -14 % [-140, +46]                     | +8 % [+4, +12]                        |
| Rig car A                | 5 m section (training part)              | +18 % [+6, +28]                      | +15 % [-0, +29]                     | +17 % [-1, +33]                      | -0 % [-18, +15]            | +2 % [-21, +21]           | –                                       | –                                     | –                                     |
| Rig car A                | 15 m section                             | -13 % [-54, +16]                     | -15 % [-39, +5]                     | -12 % [-20, -5]                      | +1 % [-26, +22]            | +2 % [-21, +21]           | -13 % [-69, +25]                        | -15 % [-40, +5]                       | -12 % [-20, -5]                       |
| Rig car A                | Normal GPS                               | +2 % [-48, +36]                      | -10 % [-71, +29]                    | -28 % [-58, -4]                      | -31 % [-82, +5]            | -17 % [-113, +36]         | -42 % [-107, +2]                        | -52 % [-143, +5]                      | -28 % [-58, -4]                       |
| Rig car A                | 30 s from the first fix after the outage | +41 % [+36, +46]                     | +39 % [+33, +44]                    | +43 % [+38, +47]                     | +2 % [-2, +6]              | +6 % [-2, +13]            | +6 % [-2, +13]                          | -2 % [-9, +5]                         | +43 % [+38, +46]                      |
| Rig car A                | Outage                                   | +63 % [+54, +70]                     | +51 % [+16, +71]                    | +55 % [+12, +77]                     | -22 % [-162, +43]          | +7 % [-29, +33]           | -11 % [-96, +37]                        | +4 % [-108, +56]                      | +55 % [+13, +76]                      |
| Rig car B                | 5 m section (training part)              | +1 % [-26, +23]                      | -8 % [-40, +16]                     | -10 % [-34, +9]                      | -12 % [-61, +23]           | -2 % [-54, +33]           | –                                       | –                                     | –                                     |
| Rig car B                | 15 m section                             | -3 % [-20, +12]                      | -4 % [-32, +18]                     | +1 % [-29, +24]                      | +4 % [-15, +19]            | +5 % [-16, +21]           | -30 % [-115, +21]                       | +17 % [+5, +28]                       | +1 % [-29, +24]                       |
| Rig car B                | Normal GPS                               | -5 % [-20, +8]                       | -11 % [-26, +2]                     | -14 % [-27, -3]                      | -9 % [-31, +9]             | -3 % [-26, +16]           | +21 % [-35, +54]                        | -29 % [-48, -13]                      | -14 % [-27, -3]                       |
| Rig car B                | 30 s from the first fix after the outage | -2 % [-63, +36]                      | -0 % [-54, +34]                     | -15 % [-91, +31]                     | -13 % [-175, +54]          | -15 % [-168, +51]         | +30 % [-96, +75]                        | -27 % [-95, +17]                      | -15 % [-91, +30]                      |
| Rig car B                | Outage                                   | +17 % [-43, +52]                     | +8 % [-59, +47]                     | -47 % [-134, +7]                     | -77 % [-180, -12]          | -60 % [-298, +35]         | +1 % [-101, +51]                        | -32 % [-526, +72]                     | -47 % [-135, +7]                      |
| Rig car C                | 5 m section (training part)              | +9 % [+5, +12]                       | +7 % [-3, +16]                      | +5 % [-6, +16]                       | -4 % [-13, +5]             | -2 % [-9, +5]             | –                                       | –                                     | –                                     |
| Rig car C                | 15 m section                             | +21 % [+9, +31]                      | +23 % [-10, +46]                    | +23 % [-7, +45]                      | +3 % [-28, +26]            | -0 % [-20, +16]           | +14 % [-12, +34]                        | +13 % [-45, +48]                      | +23 % [-7, +45]                       |
| Rig car C                | Normal GPS                               | +24 % [+18, +29]                     | +25 % [+14, +36]                    | +25 % [+9, +38]                      | +1 % [-21, +19]            | -1 % [-35, +25]           | -13 % [-30, +2]                         | -4 % [-45, +26]                       | +24 % [+8, +37]                       |
| Rig car C                | 30 s from the first fix after the outage | +20 % [-16, +44]                     | +38 % [+17, +54]                    | +22 % [-10, +45]                     | +3 % [-75, +46]            | -26 % [-119, +28]         | -13 % [-64, +21]                        | +16 % [-49, +53]                      | +22 % [-10, +45]                      |
| Rig car C                | Outage                                   | +55 % [+34, +70]                     | +56 % [+30, +73]                    | +40 % [+21, +55]                     | -33 % [-95, +9]            | -37 % [-98, +6]           | -41 % [-106, +4]                        | -7 % [-81, +37]                       | +40 % [+21, +55]                      |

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

## Search cost per run (library, one-Q/R entry and online updates)

| Drive                    | Tuner   | Candidates scored   | Coasting runs   | Search minutes   |
|:-------------------------|:--------|:--------------------|:----------------|:-----------------|
| i2Nav-Robot playground00 | GWO     | 173.80 ± 15.34      | 8.00            | 23.51 ± 0.09     |
| i2Nav-Robot playground00 | BO      | 173.80 ± 15.34      | 8.00            | 23.48 ± 0.10     |
| i2Nav-Robot playground00 | LLM     | 173.80 ± 15.34      | 38.20 ± 2.28    | 54.63 ± 1.25     |
| i2Nav-Robot street00     | GWO     | 168.20 ± 15.34      | 8.00            | 27.47 ± 0.08     |
| i2Nav-Robot street00     | BO      | 168.20 ± 15.34      | 8.00            | 27.43 ± 0.07     |
| i2Nav-Robot street00     | LLM     | 168.20 ± 15.34      | 37.60 ± 2.97    | 58.88 ± 1.02     |
| Rig car A                | GWO     | 179.40 ± 12.52      | 8.00            | 7.87 ± 0.07      |
| Rig car A                | BO      | 179.40 ± 12.52      | 8.00            | 7.84 ± 0.07      |
| Rig car A                | LLM     | 179.40 ± 12.52      | 40.20 ± 1.92    | 39.12 ± 1.06     |
| Rig car B                | GWO     | 179.40 ± 12.52      | 6.80 ± 2.68     | 7.47 ± 0.07      |
| Rig car B                | BO      | 179.40 ± 12.52      | 3.20 ± 3.03     | 7.32 ± 0.21      |
| Rig car B                | LLM     | 179.40 ± 12.52      | 37.60 ± 2.88    | 38.03 ± 1.70     |
| Rig car C                | GWO     | 168.20 ± 15.34      | 8.00            | 7.81 ± 0.08      |
| Rig car C                | BO      | 168.20 ± 15.34      | 8.00            | 7.76 ± 0.09      |
| Rig car C                | LLM     | 168.20 ± 15.34      | 40.20 ± 2.77    | 38.53 ± 1.12     |

## Ablations (LLM builder), test part RMSE (m)

| Drive                    | Variant                                                            | 15 m section   | Normal GPS   | 30 s from the first fix after the outage   | Outage          | Draws              |
|:-------------------------|:-------------------------------------------------------------------|:---------------|:-------------|:-------------------------------------------|:----------------|:-------------------|
| i2Nav-Robot playground00 | Full LLM system                                                    | 18.44 ± 6.77   | 1.99 ± 0.36  | 1.49                                       | 6.21 ± 3.30     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without online update                                              | 18.23 ± 6.60   | 1.96 ± 0.33  | 1.49                                       | 6.05 ± 3.52     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | One Q/R for the whole drive (no library, no online update)         | 17.95 ± 6.95   | 2.02 ± 0.69  | 1.83 ± 0.75                                | 14.22 ± 18.36   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without plausibility filter (no online update)                     | 21.15 ± 13.81  | 1.80 ± 0.46  | 1.49 ± 0.02                                | 36.01 ± 44.44   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | True condition instead of detector (no online update; upper bound) | 15.32 ± 7.77   | 1.75 ± 0.28  | 1.49                                       | 6.30 ± 3.34     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Full LLM system                                                    | 10.72 ± 3.38   | 1.66 ± 0.38  | 0.89 ± 0.01                                | 2.05 ± 0.08     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without online update                                              | 10.79 ± 3.55   | 1.63 ± 0.33  | 0.89 ± 0.01                                | 2.04 ± 0.09     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | One Q/R for the whole drive (no library, no online update)         | 11.63 ± 3.37   | 1.33 ± 0.05  | 0.88 ± 0.01                                | 2.00 ± 0.32     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without plausibility filter (no online update)                     | 11.79 ± 4.09   | 1.49 ± 0.16  | 0.88 ± 0.01                                | 2.19 ± 0.23     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | True condition instead of detector (no online update; upper bound) | 8.47 ± 2.62    | 1.28 ± 0.05  | 0.89 ± 0.01                                | 2.00 ± 0.13     | 21, 22, 23, 24, 25 |
| Rig car A                | Full LLM system                                                    | 14.62 ± 2.07   | 9.44 ± 1.69  | 2.83 ± 0.11                                | 225.03 ± 93.68  | 21, 22, 23, 24, 25 |
| Rig car A                | Without online update                                              | 14.64 ± 2.04   | 9.50 ± 1.75  | 2.84 ± 0.10                                | 221.51 ± 96.27  | 21, 22, 23, 24, 25 |
| Rig car A                | One Q/R for the whole drive (no library, no online update)         | 16.11 ± 3.76   | 11.48 ± 5.33 | 3.49 ± 1.12                                | 153.12 ± 90.70  | 21, 22, 23, 24, 25 |
| Rig car A                | Without plausibility filter (no online update)                     | 14.25 ± 1.95   | 8.53 ± 2.64  | 2.84 ± 0.11                                | 236.24 ± 99.84  | 21, 22, 23, 24, 25 |
| Rig car A                | True condition instead of detector (no online update; upper bound) | 15.26 ± 2.91   | 9.24 ± 2.10  | 2.90 ± 0.09                                | 202.12 ± 99.37  | 21, 22, 23, 24, 25 |
| Rig car B                | Full LLM system                                                    | 13.15 ± 6.74   | 8.14 ± 0.63  | 4.95 ± 2.00                                | 309.86 ± 89.24  | 21, 22, 23, 24, 25 |
| Rig car B                | Without online update                                              | 13.18 ± 6.78   | 8.18 ± 0.58  | 4.95 ± 1.99                                | 312.30 ± 91.78  | 21, 22, 23, 24, 25 |
| Rig car B                | One Q/R for the whole drive (no library, no online update)         | 12.56 ± 7.88   | 7.64 ± 1.84  | 5.00 ± 2.42                                | 257.02 ± 100.66 | 21, 22, 23, 24, 25 |
| Rig car B                | Without plausibility filter (no online update)                     | 13.47 ± 8.02   | 7.45 ± 1.06  | 4.95 ± 1.98                                | 302.88 ± 82.21  | 21, 22, 23, 24, 25 |
| Rig car B                | True condition instead of detector (no online update; upper bound) | 11.62 ± 7.90   | 8.48 ± 0.72  | 4.97 ± 2.02                                | 324.99 ± 42.51  | 21, 22, 23, 24, 25 |
| Rig car C                | Full LLM system                                                    | 11.46 ± 2.85   | 7.22 ± 1.34  | 4.76 ± 1.16                                | 363.18 ± 69.96  | 21, 22, 23, 24, 25 |
| Rig car C                | Without online update                                              | 11.46 ± 2.85   | 7.23 ± 1.33  | 4.76 ± 1.16                                | 362.97 ± 70.25  | 21, 22, 23, 24, 25 |
| Rig car C                | One Q/R for the whole drive (no library, no online update)         | 14.36 ± 4.75   | 7.17 ± 1.56  | 4.92 ± 1.83                                | 344.34 ± 225.41 | 21, 22, 23, 24, 25 |
| Rig car C                | Without plausibility filter (no online update)                     | 13.29 ± 2.18   | 7.04 ± 1.33  | 4.79 ± 1.15                                | 467.89 ± 235.24 | 21, 22, 23, 24, 25 |
| Rig car C                | True condition instead of detector (no online update; upper bound) | 13.45 ± 1.75   | 7.71 ± 1.72  | 4.88 ± 1.24                                | 560.95 ± 457.44 | 21, 22, 23, 24, 25 |

## LLM cost

| Drive                    | LLM calls per run   | Prompt tokens per call   | Reply tokens per call   | Settings parsed   | Seconds per call   | LLM minutes per run   |
|:-------------------------|:--------------------|:-------------------------|:------------------------|:------------------|:-------------------|:----------------------|
| i2Nav-Robot playground00 | 20.80 ± 1.64        | 1167.85 ± 31.25          | 321.12 ± 9.96           | 100 %             | 39.12 ± 5.16       | 13.45 ± 0.82          |
| i2Nav-Robot street00     | 20.20 ± 1.64        | 1183.53 ± 33.84          | 326.82 ± 14.08          | 100 %             | 38.60 ± 3.05       | 12.93 ± 0.44          |
| Rig car A                | 21.40 ± 1.34        | 1274.47 ± 26.72          | 345.68 ± 8.35           | 100 %             | 48.64 ± 4.50       | 17.32 ± 1.61          |
| Rig car B                | 21.40 ± 1.34        | 1268.42 ± 24.13          | 343.92 ± 6.84           | 100 %             | 43.38 ± 4.85       | 15.48 ± 2.12          |
| Rig car C                | 20.20 ± 1.64        | 1298.17 ± 33.34          | 350.55 ± 8.42           | 100 %             | 45.49 ± 5.98       | 15.33 ± 2.48          |

## Condition detector (noise draw 21)

| Drive                    | Agreement, test part   | Agreement, initialization   |   Onset delay, 5 m (s) |   Onset delay, 15 m (s) |   Without trigger, 15 m (s) |
|:-------------------------|:-----------------------|:----------------------------|-----------------------:|------------------------:|----------------------------:|
| i2Nav-Robot playground00 | 91.7 %                 | 88.3 %                      |                    nan |                     nan |                         nan |
| i2Nav-Robot street00     | 92.0 %                 | 89.1 %                      |                    nan |                     nan |                         nan |
| Rig car A                | 75.9 %                 | 63.5 %                      |                    nan |                     nan |                         nan |
| Rig car B                | 78.6 %                 | 73.8 %                      |                    nan |                     nan |                         nan |
| Rig car C                | 71.2 %                 | 62.8 %                      |                    nan |                     nan |                         nan |
