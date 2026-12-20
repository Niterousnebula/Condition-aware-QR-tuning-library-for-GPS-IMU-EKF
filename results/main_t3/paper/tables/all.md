# Q/R library: paper tables
Root: results\main_t3; seeds 21, 22, 23, 24, 25; main builder llm.

## Does each full system beat raw GPS and the default EKF (THETA0)? Mean RMSE (m) over the noise draws, reduction against each (+ = lower error), draws on which it beats both (raw GPS holds its last fix through gaps and the outage)

| Drive                    | Section                     |   Raw GPS |   Default EKF | LLM system                                             | GWO system                                             | BO system                                              |
|:-------------------------|:----------------------------|----------:|--------------:|:-------------------------------------------------------|:-------------------------------------------------------|:-------------------------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part) |      5.13 |          2.77 | 1.56 (GPS +70 %, EKF +44 %); beats both on 5/5 draws   | 1.56 (GPS +70 %, EKF +44 %); beats both on 5/5 draws   | 1.45 (GPS +72 %, EKF +48 %); beats both on 5/5 draws   |
| i2Nav-Robot playground00 | 15 m section                |     16.41 |          8.44 | 3.27 (GPS +80 %, EKF +61 %); beats both on 5/5 draws   | 3.34 (GPS +80 %, EKF +60 %); beats both on 5/5 draws   | 3.45 (GPS +79 %, EKF +59 %); beats both on 5/5 draws   |
| i2Nav-Robot playground00 | Outage                      |     44.06 |          4.41 | 1.78 (GPS +96 %, EKF +60 %); beats both on 5/5 draws   | 2.10 (GPS +95 %, EKF +52 %); beats both on 5/5 draws   | 2.40 (GPS +95 %, EKF +46 %); beats both on 5/5 draws   |
| i2Nav-Robot street00     | 5 m section (training part) |      4.5  |          2.18 | 2.00 (GPS +56 %, EKF +8 %); beats both on 4/5 draws    | 1.99 (GPS +56 %, EKF +9 %); beats both on 4/5 draws    | 1.80 (GPS +60 %, EKF +17 %); beats both on 5/5 draws   |
| i2Nav-Robot street00     | 15 m section                |     13.97 |          6.61 | 2.14 (GPS +85 %, EKF +68 %); beats both on 5/5 draws   | 2.27 (GPS +84 %, EKF +66 %); beats both on 5/5 draws   | 2.65 (GPS +81 %, EKF +60 %); beats both on 5/5 draws   |
| i2Nav-Robot street00     | Outage                      |     44.06 |          2.25 | 1.43 (GPS +97 %, EKF +36 %); beats both on 5/5 draws   | 2.29 (GPS +95 %, EKF -2 %); beats both on 3/5 draws    | 3.11 (GPS +93 %, EKF -38 %); beats both on 1/5 draws   |
| Rig car A                | 5 m section (training part) |      7.83 |          9.34 | 7.43 (GPS +5 %, EKF +20 %); beats both on 3/5 draws    | 7.21 (GPS +8 %, EKF +23 %); beats both on 5/5 draws    | 7.04 (GPS +10 %, EKF +25 %); beats both on 5/5 draws   |
| Rig car A                | 15 m section                |     13.08 |         10.86 | 17.68 (GPS -35 %, EKF -63 %); beats both on 0/5 draws  | 14.14 (GPS -8 %, EKF -30 %); beats both on 0/5 draws   | 14.28 (GPS -9 %, EKF -31 %); beats both on 0/5 draws   |
| Rig car A                | Outage                      |    384.77 |        452.25 | 313.81 (GPS +18 %, EKF +31 %); beats both on 3/5 draws | 181.46 (GPS +53 %, EKF +60 %); beats both on 5/5 draws | 197.30 (GPS +49 %, EKF +56 %); beats both on 5/5 draws |
| Rig car B                | 5 m section (training part) |      5.54 |          6.14 | 11.01 (GPS -99 %, EKF -79 %); beats both on 0/5 draws  | 7.22 (GPS -30 %, EKF -18 %); beats both on 1/5 draws   | 6.56 (GPS -18 %, EKF -7 %); beats both on 1/5 draws    |
| Rig car B                | 15 m section                |     14.46 |          9.77 | 10.56 (GPS +27 %, EKF -8 %); beats both on 3/5 draws   | 9.16 (GPS +37 %, EKF +6 %); beats both on 4/5 draws    | 9.45 (GPS +35 %, EKF +3 %); beats both on 4/5 draws    |
| Rig car B                | Outage                      |    286.55 |        203.24 | 369.08 (GPS -29 %, EKF -82 %); beats both on 0/5 draws | 271.68 (GPS +5 %, EKF -34 %); beats both on 3/5 draws  | 117.29 (GPS +59 %, EKF +42 %); beats both on 5/5 draws |
| Rig car C                | 5 m section (training part) |     10.26 |         11.33 | 11.33 (GPS -10 %, EKF +0 %); beats both on 0/5 draws   | 10.36 (GPS -1 %, EKF +9 %); beats both on 2/5 draws    | 10.40 (GPS -1 %, EKF +8 %); beats both on 3/5 draws    |
| Rig car C                | 15 m section                |     12.5  |          9.54 | 10.42 (GPS +17 %, EKF -9 %); beats both on 3/5 draws   | 8.93 (GPS +29 %, EKF +6 %); beats both on 3/5 draws    | 8.40 (GPS +33 %, EKF +12 %); beats both on 4/5 draws   |
| Rig car C                | Outage                      |    284.57 |        599.13 | 453.20 (GPS -59 %, EKF +24 %); beats both on 0/5 draws | 348.49 (GPS -22 %, EKF +42 %); beats both on 2/5 draws | 252.01 (GPS +11 %, EKF +58 %); beats both on 3/5 draws |

## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 5.13 ± 1.89                   | 16.41 ± 4.07   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 2.77 ± 1.61                   | 8.44 ± 3.87    | 4.41 ± 1.95     |
| i2Nav-Robot playground00 | GWO system           | 1.56 ± 0.47                   | 3.34 ± 0.72    | 2.10 ± 0.63     |
| i2Nav-Robot playground00 | BO system            | 1.45 ± 0.51                   | 3.45 ± 1.04    | 2.40 ± 0.93     |
| i2Nav-Robot playground00 | LLM system           | 1.56 ± 0.18                   | 3.27 ± 0.76    | 1.78 ± 0.26     |
| i2Nav-Robot street00     | Raw GPS              | 4.50 ± 0.36                   | 13.97 ± 2.39   | 44.06           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 2.18 ± 0.20                   | 6.61 ± 1.52    | 2.25 ± 0.01     |
| i2Nav-Robot street00     | GWO system           | 1.99 ± 0.38                   | 2.27 ± 0.43    | 2.29 ± 1.56     |
| i2Nav-Robot street00     | BO system            | 1.80 ± 0.30                   | 2.65 ± 0.73    | 3.11 ± 1.45     |
| i2Nav-Robot street00     | LLM system           | 2.00 ± 0.35                   | 2.14 ± 0.54    | 1.43 ± 0.64     |
| Rig car A                | Raw GPS              | 7.83 ± 0.65                   | 13.08 ± 1.43   | 384.77          |
| Rig car A                | Default EKF (THETA0) | 9.34 ± 0.67                   | 10.86 ± 2.09   | 452.25 ± 21.05  |
| Rig car A                | GWO system           | 7.21 ± 0.82                   | 14.14 ± 2.10   | 181.46 ± 31.93  |
| Rig car A                | BO system            | 7.04 ± 0.95                   | 14.28 ± 3.15   | 197.30 ± 73.76  |
| Rig car A                | LLM system           | 7.43 ± 1.27                   | 17.68 ± 2.08   | 313.81 ± 111.95 |
| Rig car B                | Raw GPS              | 5.54 ± 0.72                   | 14.46 ± 3.13   | 286.55          |
| Rig car B                | Default EKF (THETA0) | 6.14 ± 0.59                   | 9.77 ± 1.57    | 203.24 ± 20.33  |
| Rig car B                | GWO system           | 7.22 ± 1.68                   | 9.16 ± 2.41    | 271.68 ± 214.13 |
| Rig car B                | BO system            | 6.56 ± 1.09                   | 9.45 ± 2.59    | 117.29 ± 51.09  |
| Rig car B                | LLM system           | 11.01 ± 4.44                  | 10.56 ± 4.06   | 369.08 ± 187.97 |
| Rig car C                | Raw GPS              | 10.26 ± 0.42                  | 12.50 ± 1.51   | 284.57          |
| Rig car C                | Default EKF (THETA0) | 11.33 ± 0.47                  | 9.54 ± 1.09    | 599.13 ± 5.68   |
| Rig car C                | GWO system           | 10.36 ± 0.66                  | 8.93 ± 1.04    | 348.49 ± 225.35 |
| Rig car C                | BO system            | 10.40 ± 0.81                  | 8.40 ± 1.37    | 252.01 ± 129.80 |
| Rig car C                | LLM system           | 11.33 ± 1.09                  | 10.42 ± 3.99   | 453.20 ± 163.55 |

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

## RMSE reduction (positive = lower error) per drive: geometric mean over the noise draws, 95 % t-interval over the draws

| Drive                    | Metric                                   | GWO system vs Default EKF (THETA0)   | BO system vs Default EKF (THETA0)   | LLM system vs Default EKF (THETA0)   | LLM system vs GWO system   | LLM system vs BO system   | GWO system vs GWO, one Q/R (no suite)   | BO system vs BO, one Q/R (no suite)   | LLM system vs Detector R, no tuning   |
|:-------------------------|:-----------------------------------------|:-------------------------------------|:------------------------------------|:-------------------------------------|:---------------------------|:--------------------------|:----------------------------------------|:--------------------------------------|:--------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part)              | +40 % [+19, +56]                     | +45 % [+21, +61]                    | +38 % [-11, +66]                     | -3 % [-44, +27]            | -12 % [-67, +25]          | –                                       | –                                     | –                                     |
| i2Nav-Robot playground00 | 15 m section                             | +58 % [+33, +74]                     | +58 % [+41, +70]                    | +59 % [+35, +75]                     | +2 % [-20, +20]            | +3 % [-37, +32]           | +35 % [+14, +51]                        | +20 % [-26, +49]                      | +40 % [-5, +66]                       |
| i2Nav-Robot playground00 | Normal GPS                               | +6 % [-7, +17]                       | +6 % [-6, +18]                      | +6 % [-6, +17]                       | +0 % [-0, +1]              | -1 % [-1, -0]             | +27 % [+1, +46]                         | +15 % [+10, +19]                      | +1 % [-2, +4]                         |
| i2Nav-Robot playground00 | 30 s from the first fix after the outage | -3 % [-5, -1]                        | -4 % [-5, -2]                       | -3 % [-4, -1]                        | +0 % [-0, +1]              | +1 % [+0, +1]             | +4 % [+1, +7]                           | -1 % [-12, +9]                        | -1 % [-2, +0]                         |
| i2Nav-Robot playground00 | Outage                                   | +51 % [-3, +76]                      | +45 % [-5, +71]                     | +57 % [+33, +73]                     | +13 % [-47, +48]           | +23 % [-30, +54]          | +40 % [-39, +74]                        | +29 % [-76, +72]                      | +11 % [-48, +46]                      |
| i2Nav-Robot street00     | 5 m section (training part)              | +10 % [-12, +27]                     | +18 % [+1, +32]                     | +9 % [-6, +22]                       | -1 % [-11, +9]             | -11 % [-26, +2]           | –                                       | –                                     | –                                     |
| i2Nav-Robot street00     | 15 m section                             | +65 % [+60, +70]                     | +60 % [+55, +65]                    | +68 % [+57, +76]                     | +7 % [-30, +33]            | +19 % [-12, +41]          | +29 % [-13, +56]                        | +19 % [-13, +42]                      | +37 % [+14, +54]                      |
| i2Nav-Robot street00     | Normal GPS                               | +4 % [-3, +10]                       | +5 % [-4, +14]                      | +4 % [-1, +8]                        | +0 % [-2, +2]              | -1 % [-7, +4]             | +11 % [+3, +18]                         | +12 % [+0, +22]                       | +4 % [-0, +8]                         |
| i2Nav-Robot street00     | 30 s from the first fix after the outage | -0 % [-2, +1]                        | -0 % [-1, +0]                       | -0 % [-1, +1]                        | +0 % [-2, +2]              | +0 % [-1, +2]             | +29 % [+9, +45]                         | +27 % [+2, +46]                       | -0 % [-1, +1]                         |
| i2Nav-Robot street00     | Outage                                   | +16 % [-104, +66]                    | -20 % [-179, +48]                   | +42 % [-8, +69]                      | +31 % [-178, +83]          | +52 % [-86, +87]          | +55 % [-123, +91]                       | +49 % [-17, +78]                      | +42 % [-8, +69]                       |
| Rig car A                | 5 m section (training part)              | +23 % [+17, +28]                     | +25 % [+16, +33]                    | +21 % [+7, +33]                      | -2 % [-19, +12]            | -5 % [-17, +5]            | –                                       | –                                     | –                                     |
| Rig car A                | 15 m section                             | -31 % [-55, -11]                     | -30 % [-63, -5]                     | -64 % [-117, -24]                    | -25 % [-49, -5]            | -26 % [-71, +8]           | -17 % [-41, +3]                         | -29 % [-61, -4]                       | -31 % [-61, -7]                       |
| Rig car A                | Normal GPS                               | +2 % [-23, +23]                      | -34 % [-76, -2]                     | -49 % [-68, -31]                     | -52 % [-93, -20]           | -11 % [-38, +11]          | -38 % [-92, +1]                         | -85 % [-158, -32]                     | -35 % [-54, -19]                      |
| Rig car A                | 30 s from the first fix after the outage | +39 % [+37, +41]                     | +40 % [+38, +42]                    | +43 % [+40, +45]                     | +6 % [+4, +9]              | +5 % [+3, +6]             | +1 % [-4, +5]                           | -0 % [-1, +1]                         | +42 % [+40, +45]                      |
| Rig car A                | Outage                                   | +60 % [+53, +67]                     | +59 % [+34, +75]                    | +34 % [-10, +61]                     | -65 % [-179, +2]           | -60 % [-301, +36]         | +22 % [-2, +41]                         | +0 % [-126, +56]                      | +36 % [-4, +61]                       |
| Rig car B                | 5 m section (training part)              | -16 % [-44, +8]                      | -6 % [-22, +8]                      | -69 % [-177, -3]                     | -46 % [-191, +27]          | -59 % [-198, +15]         | –                                       | –                                     | –                                     |
| Rig car B                | 15 m section                             | +8 % [-26, +33]                      | +5 % [-31, +32]                     | -4 % [-69, +37]                      | -13 % [-43, +11]           | -9 % [-41, +15]           | +7 % [-31, +35]                         | +19 % [-7, +39]                       | -17 % [-73, +21]                      |
| Rig car B                | Normal GPS                               | -15 % [-36, +3]                      | -6 % [-17, +4]                      | -16 % [-41, +5]                      | -0 % [-43, +29]            | -10 % [-39, +14]          | -2 % [-66, +37]                         | -11 % [-33, +7]                       | -14 % [-38, +5]                       |
| Rig car B                | 30 s from the first fix after the outage | -26 % [-81, +12]                     | +14 % [-21, +39]                    | -13 % [-87, +31]                     | +10 % [-103, +60]          | -32 % [-127, +23]         | -7 % [-146, +53]                        | +0 % [-49, +33]                       | -14 % [-89, +31]                      |
| Rig car B                | Outage                                   | -10 % [-140, +49]                    | +47 % [-0, +72]                     | -63 % [-188, +7]                     | -48 % [-153, +13]          | -211 % [-857, -1]         | -18 % [-315, +67]                       | +65 % [+4, +87]                       | -65 % [-197, +8]                      |
| Rig car C                | 5 m section (training part)              | +9 % [+5, +12]                       | +8 % [+4, +13]                      | +0 % [-10, +10]                      | -9 % [-23, +3]             | -9 % [-23, +4]            | –                                       | –                                     | –                                     |
| Rig car C                | 15 m section                             | +6 % [-16, +24]                      | +12 % [-22, +37]                    | -5 % [-82, +40]                      | -12 % [-63, +24]           | -19 % [-65, +14]          | -15 % [-28, -4]                         | +9 % [-34, +38]                       | -5 % [-71, +35]                       |
| Rig car C                | Normal GPS                               | +15 % [-44, +50]                     | +26 % [+12, +38]                    | +20 % [+2, +35]                      | +6 % [-68, +48]            | -8 % [-54, +24]           | -7 % [-88, +39]                         | +5 % [-29, +30]                       | +16 % [-1, +30]                       |
| Rig car C                | 30 s from the first fix after the outage | -4 % [-55, +30]                      | +18 % [-4, +35]                     | +11 % [-35, +42]                     | +15 % [-78, +59]           | -8 % [-86, +38]           | -5 % [-65, +33]                         | +10 % [-42, +43]                      | +12 % [-35, +42]                      |
| Rig car C                | Outage                                   | +51 % [-12, +79]                     | +63 % [+24, +82]                    | +28 % [-13, +54]                     | -47 % [-372, +54]          | -92 % [-436, +31]         | -192 % [-792, +4]                       | -29 % [-182, +41]                     | +28 % [-13, +54]                      |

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

## Search cost per run (library, one-Q/R entry and online updates)

| Drive                    | Tuner   | Candidates scored   | Coasting runs   | Search minutes   |
|:-------------------------|:--------|:--------------------|:----------------|:-----------------|
| i2Nav-Robot playground00 | GWO     | 253.00              | 16.00           | 25.13 ± 0.11     |
| i2Nav-Robot playground00 | BO      | 253.00              | 16.00           | 25.09 ± 0.10     |
| i2Nav-Robot playground00 | LLM     | 253.00              | 57.80 ± 5.26    | 69.58 ± 0.88     |
| i2Nav-Robot street00     | GWO     | 253.00              | 16.00           | 28.35 ± 0.09     |
| i2Nav-Robot street00     | BO      | 253.00              | 16.00           | 28.31 ± 0.09     |
| i2Nav-Robot street00     | LLM     | 253.00              | 58.40 ± 5.03    | 70.79 ± 1.06     |
| Rig car A                | GWO     | 253.00              | 16.00           | 8.71 ± 0.01      |
| Rig car A                | BO      | 253.00              | 16.00           | 8.68 ± 0.01      |
| Rig car A                | LLM     | 253.00              | 62.00 ± 3.16    | 52.39 ± 0.87     |
| Rig car B                | GWO     | 247.20 ± 12.97      | 14.40 ± 3.58    | 8.04 ± 0.05      |
| Rig car B                | BO      | 247.20 ± 12.97      | 13.40 ± 5.27    | 8.00 ± 0.05      |
| Rig car B                | LLM     | 247.20 ± 12.97      | 59.80 ± 5.26    | 50.77 ± 1.35     |
| Rig car C                | GWO     | 247.20 ± 12.97      | 16.00           | 8.55 ± 0.05      |
| Rig car C                | BO      | 247.20 ± 12.97      | 15.60 ± 0.55    | 8.52 ± 0.05      |
| Rig car C                | LLM     | 247.20 ± 12.97      | 59.00 ± 4.85    | 50.54 ± 1.53     |

## Ablations (LLM builder), test part RMSE (m)

| Drive                    | Variant                                                            | 15 m section   | Normal GPS   | 30 s from the first fix after the outage   | Outage          | Draws              |
|:-------------------------|:-------------------------------------------------------------------|:---------------|:-------------|:-------------------------------------------|:----------------|:-------------------|
| i2Nav-Robot playground00 | Full LLM system                                                    | 3.27 ± 0.76    | 1.35 ± 0.03  | 1.48                                       | 1.78 ± 0.26     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without online update                                              | 3.81 ± 0.84    | 1.36 ± 0.03  | 1.48                                       | 1.78 ± 0.30     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | One Q/R for the whole drive (no library, no online update)         | 6.27 ± 1.48    | 1.56 ± 0.29  | 1.44 ± 0.03                                | 2.59 ± 0.70     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without plausibility filter (no online update)                     | 27.37 ± 25.93  | 2.36 ± 1.25  | 1.49 ± 0.01                                | 3.18 ± 2.53     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | True condition instead of detector (no online update; upper bound) | 3.78 ± 0.87    | 1.34 ± 0.01  | 1.48                                       | 1.76 ± 0.28     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Full LLM system                                                    | 2.14 ± 0.54    | 1.23 ± 0.06  | 0.89 ± 0.01                                | 1.43 ± 0.64     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without online update                                              | 2.77 ± 0.37    | 1.25 ± 0.09  | 0.89 ± 0.01                                | 1.43 ± 0.65     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | One Q/R for the whole drive (no library, no online update)         | 4.40 ± 0.87    | 1.30 ± 0.13  | 0.94 ± 0.04                                | 1.96 ± 0.36     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without plausibility filter (no online update)                     | 29.31 ± 12.55  | 2.37 ± 1.33  | 1.02 ± 0.25                                | 53.67 ± 46.76   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | True condition instead of detector (no online update; upper bound) | 2.74 ± 0.50    | 1.23 ± 0.05  | 0.89 ± 0.01                                | 1.42 ± 0.66     | 21, 22, 23, 24, 25 |
| Rig car A                | Full LLM system                                                    | 17.68 ± 2.08   | 10.61 ± 1.00 | 2.85 ± 0.07                                | 313.81 ± 111.95 | 21, 22, 23, 24, 25 |
| Rig car A                | Without online update                                              | 16.76 ± 1.64   | 10.28 ± 0.94 | 2.85 ± 0.07                                | 320.01 ± 112.53 | 21, 22, 23, 24, 25 |
| Rig car A                | One Q/R for the whole drive (no library, no online update)         | 16.14 ± 5.98   | 11.17 ± 5.75 | 3.06 ± 0.23                                | 266.26 ± 107.58 | 21, 22, 23, 24, 25 |
| Rig car A                | Without plausibility filter (no online update)                     | 16.26 ± 2.24   | 9.62 ± 1.75  | 2.85 ± 0.06                                | 345.05 ± 145.48 | 21, 22, 23, 24, 25 |
| Rig car A                | True condition instead of detector (no online update; upper bound) | 16.83 ± 3.05   | 9.49 ± 0.85  | 2.84 ± 0.05                                | 287.77 ± 153.49 | 21, 22, 23, 24, 25 |
| Rig car B                | Full LLM system                                                    | 10.56 ± 4.06   | 8.33 ± 1.25  | 4.91 ± 2.08                                | 369.08 ± 187.97 | 21, 22, 23, 24, 25 |
| Rig car B                | Without online update                                              | 10.89 ± 3.68   | 8.34 ± 1.28  | 4.89 ± 1.99                                | 382.03 ± 201.58 | 21, 22, 23, 24, 25 |
| Rig car B                | One Q/R for the whole drive (no library, no online update)         | 9.75 ± 2.64    | 8.14 ± 1.37  | 5.23 ± 1.64                                | 337.50 ± 134.98 | 21, 22, 23, 24, 25 |
| Rig car B                | Without plausibility filter (no online update)                     | 11.77 ± 4.12   | 7.49 ± 1.50  | 4.81 ± 2.32                                | 271.80 ± 199.85 | 21, 22, 23, 24, 25 |
| Rig car B                | True condition instead of detector (no online update; upper bound) | 8.98 ± 1.86    | 8.70 ± 1.66  | 4.97 ± 2.20                                | 368.07 ± 172.85 | 21, 22, 23, 24, 25 |
| Rig car C                | Full LLM system                                                    | 10.42 ± 3.99   | 7.54 ± 1.19  | 5.37 ± 1.67                                | 453.20 ± 163.55 | 21, 22, 23, 24, 25 |
| Rig car C                | Without online update                                              | 10.02 ± 3.33   | 7.58 ± 1.10  | 5.36 ± 1.67                                | 451.12 ± 162.94 | 21, 22, 23, 24, 25 |
| Rig car C                | One Q/R for the whole drive (no library, no online update)         | 7.68 ± 0.80    | 7.83 ± 1.10  | 6.21 ± 1.26                                | 397.78 ± 286.89 | 21, 22, 23, 24, 25 |
| Rig car C                | Without plausibility filter (no online update)                     | 11.53 ± 7.84   | 7.14 ± 1.45  | 5.45 ± 1.56                                | 491.31 ± 114.47 | 21, 22, 23, 24, 25 |
| Rig car C                | True condition instead of detector (no online update; upper bound) | 9.92 ± 2.45    | 8.06 ± 1.46  | 5.40 ± 1.60                                | 477.22 ± 162.48 | 21, 22, 23, 24, 25 |

## LLM cost

| Drive                    | LLM calls per run   | Prompt tokens per call   | Reply tokens per call   | Settings parsed   | Seconds per call   | LLM minutes per run   |
|:-------------------------|:--------------------|:-------------------------|:------------------------|:------------------|:-------------------|:----------------------|
| i2Nav-Robot playground00 | 30.00               | 1214.09 ± 3.09           | 318.93 ± 4.20           | 100 %             | 35.23 ± 1.46       | 17.62 ± 0.73          |
| i2Nav-Robot street00     | 30.00               | 1217.64 ± 6.45           | 320.73 ± 4.86           | 100 %             | 34.22 ± 1.31       | 17.11 ± 0.65          |
| Rig car A                | 30.00               | 1338.55 ± 3.02           | 352.13 ± 4.29           | 96 %              | 41.34 ± 1.47       | 20.67 ± 0.73          |
| Rig car B                | 29.40 ± 1.34        | 1339.23 ± 24.35          | 357.93 ± 6.50           | 94 %              | 44.34 ± 2.42       | 21.73 ± 1.58          |
| Rig car C                | 29.40 ± 1.34        | 1343.38 ± 23.23          | 353.52 ± 4.76           | 97 %              | 46.03 ± 4.64       | 22.50 ± 1.75          |

## Condition detector (noise draw 21)

| Drive                    | Agreement, test part   | Agreement, initialization   |   Onset delay, 5 m (s) |   Onset delay, 15 m (s) |   Without trigger, 15 m (s) |
|:-------------------------|:-----------------------|:----------------------------|-----------------------:|------------------------:|----------------------------:|
| i2Nav-Robot playground00 | 97.3 %                 | 97.7 %                      |                      7 |                       4 |                          11 |
| i2Nav-Robot street00     | 96.3 %                 | 97.3 %                      |                      7 |                       9 |                          14 |
| Rig car A                | 85.2 %                 | 77.7 %                      |                     24 |                      20 |                          20 |
| Rig car B                | 85.4 %                 | 83.8 %                      |                     11 |                      13 |                          14 |
| Rig car C                | 79.1 %                 | 88.7 %                      |                      4 |                      13 |                          16 |
