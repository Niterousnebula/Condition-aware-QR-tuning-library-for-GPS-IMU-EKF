# Q/R library: paper tables
Root: results\main; seeds 21, 22, 23, 24, 25; main builder llm.

## Does each full system beat raw GPS and the default EKF (THETA0)? Mean RMSE (m) over the noise draws, reduction against each (+ = lower error), draws on which it beats both (raw GPS holds its last fix through gaps and the outage)

| Drive                    | Section                     |   Raw GPS |   Default EKF | LLM system                                             | GWO system                                             | BO system                                              |
|:-------------------------|:----------------------------|----------:|--------------:|:-------------------------------------------------------|:-------------------------------------------------------|:-------------------------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part) |      4.84 |          2.16 | 1.90 (GPS +61 %, EKF +12 %); beats both on 4/5 draws   | 1.97 (GPS +59 %, EKF +9 %); beats both on 4/5 draws    | 1.78 (GPS +63 %, EKF +18 %); beats both on 4/5 draws   |
| i2Nav-Robot playground00 | 15 m section                |     15.71 |          7.71 | 5.20 (GPS +67 %, EKF +33 %); beats both on 5/5 draws   | 4.90 (GPS +69 %, EKF +36 %); beats both on 5/5 draws   | 5.19 (GPS +67 %, EKF +33 %); beats both on 5/5 draws   |
| i2Nav-Robot playground00 | Outage                      |     44.06 |          3.47 | 2.38 (GPS +95 %, EKF +31 %); beats both on 3/5 draws   | 2.72 (GPS +94 %, EKF +22 %); beats both on 2/5 draws   | 2.27 (GPS +95 %, EKF +35 %); beats both on 2/5 draws   |
| i2Nav-Robot street00     | 5 m section (training part) |      5.3  |          2.76 | 2.36 (GPS +56 %, EKF +14 %); beats both on 4/5 draws   | 2.24 (GPS +58 %, EKF +19 %); beats both on 5/5 draws   | 2.24 (GPS +58 %, EKF +19 %); beats both on 4/5 draws   |
| i2Nav-Robot street00     | 15 m section                |     14.36 |          6.93 | 3.07 (GPS +79 %, EKF +56 %); beats both on 5/5 draws   | 3.43 (GPS +76 %, EKF +50 %); beats both on 5/5 draws   | 3.52 (GPS +76 %, EKF +49 %); beats both on 5/5 draws   |
| i2Nav-Robot street00     | Outage                      |     44.06 |          2.25 | 1.62 (GPS +96 %, EKF +28 %); beats both on 5/5 draws   | 1.89 (GPS +96 %, EKF +16 %); beats both on 4/5 draws   | 3.40 (GPS +92 %, EKF -51 %); beats both on 1/5 draws   |
| Rig car A                | 5 m section (training part) |      8.36 |          9.36 | 7.25 (GPS +13 %, EKF +23 %); beats both on 5/5 draws   | 7.04 (GPS +16 %, EKF +25 %); beats both on 5/5 draws   | 9.38 (GPS -12 %, EKF -0 %); beats both on 3/5 draws    |
| Rig car A                | 15 m section                |     14.64 |         10.61 | 13.04 (GPS +11 %, EKF -23 %); beats both on 0/5 draws  | 13.10 (GPS +10 %, EKF -24 %); beats both on 0/5 draws  | 17.42 (GPS -19 %, EKF -64 %); beats both on 0/5 draws  |
| Rig car A                | Outage                      |    384.77 |        456.56 | 236.48 (GPS +39 %, EKF +48 %); beats both on 5/5 draws | 201.91 (GPS +48 %, EKF +56 %); beats both on 5/5 draws | 231.52 (GPS +40 %, EKF +49 %); beats both on 5/5 draws |
| Rig car B                | 5 m section (training part) |      5.67 |          6.36 | 8.89 (GPS -57 %, EKF -40 %); beats both on 0/5 draws   | 7.28 (GPS -28 %, EKF -14 %); beats both on 0/5 draws   | 7.71 (GPS -36 %, EKF -21 %); beats both on 0/5 draws   |
| Rig car B                | 15 m section                |     15.93 |         10.57 | 9.53 (GPS +40 %, EKF +10 %); beats both on 3/5 draws   | 9.64 (GPS +39 %, EKF +9 %); beats both on 3/5 draws    | 8.63 (GPS +46 %, EKF +18 %); beats both on 5/5 draws   |
| Rig car B                | Outage                      |    286.55 |        198.36 | 352.55 (GPS -23 %, EKF -78 %); beats both on 1/5 draws | 235.17 (GPS +18 %, EKF -19 %); beats both on 3/5 draws | 137.76 (GPS +52 %, EKF +31 %); beats both on 4/5 draws |
| Rig car C                | 5 m section (training part) |     10.79 |         11.51 | 10.70 (GPS +1 %, EKF +7 %); beats both on 4/5 draws    | 10.37 (GPS +4 %, EKF +10 %); beats both on 5/5 draws   | 10.39 (GPS +4 %, EKF +10 %); beats both on 4/5 draws   |
| Rig car C                | 15 m section                |     14.58 |         10.29 | 9.27 (GPS +36 %, EKF +10 %); beats both on 5/5 draws   | 9.09 (GPS +38 %, EKF +12 %); beats both on 4/5 draws   | 9.34 (GPS +36 %, EKF +9 %); beats both on 4/5 draws    |
| Rig car C                | Outage                      |    284.57 |        596.46 | 348.26 (GPS -22 %, EKF +42 %); beats both on 2/5 draws | 552.79 (GPS -94 %, EKF +7 %); beats both on 2/5 draws  | 410.37 (GPS -44 %, EKF +31 %); beats both on 2/5 draws |

## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 4.84 ± 0.12                   | 15.71 ± 0.71   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 2.16 ± 0.21                   | 7.71 ± 1.04    | 3.47 ± 2.13     |
| i2Nav-Robot playground00 | GWO system           | 1.97 ± 0.78                   | 4.90 ± 1.69    | 2.72 ± 0.95     |
| i2Nav-Robot playground00 | BO system            | 1.78 ± 0.71                   | 5.19 ± 1.63    | 2.27 ± 0.93     |
| i2Nav-Robot playground00 | LLM system           | 1.90 ± 0.88                   | 5.20 ± 1.52    | 2.38 ± 0.58     |
| i2Nav-Robot street00     | Raw GPS              | 5.30 ± 0.19                   | 14.36 ± 1.26   | 44.06           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 2.76 ± 0.41                   | 6.93 ± 1.30    | 2.25 ± 0.02     |
| i2Nav-Robot street00     | GWO system           | 2.24 ± 0.68                   | 3.43 ± 1.88    | 1.89 ± 1.70     |
| i2Nav-Robot street00     | BO system            | 2.24 ± 0.73                   | 3.52 ± 1.64    | 3.40 ± 1.80     |
| i2Nav-Robot street00     | LLM system           | 2.36 ± 0.67                   | 3.07 ± 1.45    | 1.62 ± 0.25     |
| Rig car A                | Raw GPS              | 8.36 ± 0.47                   | 14.64 ± 2.67   | 384.77          |
| Rig car A                | Default EKF (THETA0) | 9.36 ± 0.69                   | 10.61 ± 1.53   | 456.56 ± 73.37  |
| Rig car A                | GWO system           | 7.04 ± 1.05                   | 13.10 ± 2.16   | 201.91 ± 68.68  |
| Rig car A                | BO system            | 9.38 ± 2.45                   | 17.42 ± 8.85   | 231.52 ± 144.36 |
| Rig car A                | LLM system           | 7.25 ± 1.17                   | 13.04 ± 0.99   | 236.48 ± 90.81  |
| Rig car B                | Raw GPS              | 5.67 ± 0.65                   | 15.93 ± 2.12   | 286.55          |
| Rig car B                | Default EKF (THETA0) | 6.36 ± 0.28                   | 10.57 ± 1.42   | 198.36 ± 14.70  |
| Rig car B                | GWO system           | 7.28 ± 0.95                   | 9.64 ± 2.98    | 235.17 ± 144.13 |
| Rig car B                | BO system            | 7.71 ± 1.92                   | 8.63 ± 2.27    | 137.76 ± 78.32  |
| Rig car B                | LLM system           | 8.89 ± 2.55                   | 9.53 ± 2.64    | 352.55 ± 181.28 |
| Rig car C                | Raw GPS              | 10.79 ± 0.52                  | 14.58 ± 1.70   | 284.57          |
| Rig car C                | Default EKF (THETA0) | 11.51 ± 0.73                  | 10.29 ± 1.20   | 596.46 ± 4.93   |
| Rig car C                | GWO system           | 10.37 ± 0.51                  | 9.09 ± 1.24    | 552.79 ± 412.46 |
| Rig car C                | BO system            | 10.39 ± 0.46                  | 9.34 ± 1.02    | 410.37 ± 244.91 |
| Rig car C                | LLM system           | 10.70 ± 0.45                  | 9.27 ± 1.45    | 348.26 ± 206.46 |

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

## RMSE reduction (positive = lower error) per drive: geometric mean over the noise draws, 95 % t-interval over the draws

| Drive                    | Metric                                   | GWO system vs Default EKF (THETA0)   | BO system vs Default EKF (THETA0)   | LLM system vs Default EKF (THETA0)   | LLM system vs GWO system   | LLM system vs BO system   | GWO system vs GWO, one Q/R (no suite)   | BO system vs BO, one Q/R (no suite)   | LLM system vs Detector R, no tuning   |
|:-------------------------|:-----------------------------------------|:-------------------------------------|:------------------------------------|:-------------------------------------|:---------------------------|:--------------------------|:----------------------------------------|:--------------------------------------|:--------------------------------------|
| i2Nav-Robot playground00 | 5 m section (training part)              | +13 % [-25, +40]                     | +22 % [-17, +48]                    | +18 % [-27, +47]                     | +6 % [-14, +22]            | -5 % [-22, +9]            | –                                       | –                                     | –                                     |
| i2Nav-Robot playground00 | 15 m section                             | +39 % [+11, +59]                     | +36 % [+5, +57]                     | +35 % [+9, +54]                      | -7 % [-43, +20]            | -1 % [-18, +13]           | +25 % [-2, +44]                         | +14 % [-11, +34]                      | +49 % [-14, +77]                      |
| i2Nav-Robot playground00 | Normal GPS                               | +7 % [+1, +14]                       | +6 % [-2, +13]                      | +7 % [+0, +14]                       | -0 % [-1, +1]              | +2 % [-2, +5]             | +19 % [+9, +28]                         | +27 % [+1, +47]                       | +4 % [-2, +11]                        |
| i2Nav-Robot playground00 | 30 s from the first fix after the outage | +0 % [-2, +3]                        | -0 % [-2, +2]                       | +0 % [-2, +3]                        | -0 % [-0, +0]              | +0 % [-0, +1]             | +3 % [-6, +11]                          | -1 % [-11, +7]                        | -1 % [-2, +0]                         |
| i2Nav-Robot playground00 | Outage                                   | +12 % [-135, +67]                    | +28 % [-96, +74]                    | +22 % [-98, +69]                     | +11 % [-59, +50]           | -9 % [-123, +47]          | -31 % [-149, +31]                       | +26 % [-96, +72]                      | -13 % [-68, +25]                      |
| i2Nav-Robot street00     | 5 m section (training part)              | +21 % [-1, +39]                      | +21 % [+2, +37]                     | +16 % [+1, +29]                      | -7 % [-29, +12]            | -6 % [-16, +3]            | –                                       | –                                     | –                                     |
| i2Nav-Robot street00     | 15 m section                             | +57 % [+11, +79]                     | +54 % [+14, +75]                    | +59 % [+35, +75]                     | +6 % [-34, +34]            | +12 % [-19, +34]          | +47 % [-10, +75]                        | +43 % [-8, +69]                       | +58 % [+11, +80]                      |
| i2Nav-Robot street00     | Normal GPS                               | +2 % [-2, +7]                        | +1 % [-6, +6]                       | +4 % [-1, +8]                        | +1 % [-0, +3]              | +3 % [-2, +8]             | +17 % [+9, +24]                         | +16 % [+7, +24]                       | +4 % [+0, +8]                         |
| i2Nav-Robot street00     | 30 s from the first fix after the outage | -1 % [-2, +1]                        | -1 % [-2, +0]                       | +0 % [+0, +1]                        | +1 % [-1, +3]              | +1 % [-0, +3]             | +44 % [+14, +63]                        | +44 % [+17, +62]                      | +0 % [+0, +1]                         |
| i2Nav-Robot street00     | Outage                                   | +33 % [-59, +72]                     | -27 % [-221, +50]                   | +29 % [+13, +41]                     | -7 % [-176, +58]           | +44 % [-43, +78]          | +56 % [-63, +88]                        | +39 % [-100, +81]                     | +29 % [+14, +41]                      |
| Rig car A                | 5 m section (training part)              | +25 % [+15, +34]                     | +2 % [-39, +31]                     | +23 % [+7, +37]                      | -3 % [-15, +9]             | +22 % [-22, +50]          | –                                       | –                                     | –                                     |
| Rig car A                | 15 m section                             | -23 % [-37, -11]                     | -52 % [-148, +7]                    | -24 % [-40, -10]                     | -1 % [-18, +15]            | +18 % [-40, +52]          | -13 % [-17, -9]                         | -41 % [-165, +25]                     | -6 % [-27, +12]                       |
| Rig car A                | Normal GPS                               | -9 % [-33, +11]                      | -34 % [-67, -7]                     | -26 % [-70, +6]                      | -16 % [-55, +14]           | +6 % [-36, +35]           | -55 % [-91, -26]                        | -63 % [-132, -15]                     | -21 % [-65, +11]                      |
| Rig car A                | 30 s from the first fix after the outage | +40 % [+36, +43]                     | +35 % [+15, +50]                    | +25 % [-34, +58]                     | -25 % [-127, +31]          | -16 % [-132, +42]         | +1 % [-3, +6]                           | -9 % [-36, +13]                       | +23 % [-37, +57]                      |
| Rig car A                | Outage                                   | +57 % [+26, +75]                     | +59 % [-11, +85]                    | +51 % [+22, +69]                     | -15 % [-100, +34]          | -20 % [-234, +57]         | -22 % [-241, +56]                       | -34 % [-325, +58]                     | +54 % [+26, +71]                      |
| Rig car B                | 5 m section (training part)              | -14 % [-36, +5]                      | -18 % [-64, +15]                    | -36 % [-89, +3]                      | -19 % [-51, +6]            | -15 % [-56, +16]          | –                                       | –                                     | –                                     |
| Rig car B                | 15 m section                             | +12 % [-30, +41]                     | +20 % [-4, +39]                     | +12 % [-28, +40]                     | +0 % [-10, +10]            | -10 % [-36, +11]          | +12 % [-15, +33]                        | +37 % [+7, +58]                       | +7 % [-22, +28]                       |
| Rig car B                | Normal GPS                               | -14 % [-27, -3]                      | -17 % [-37, +1]                     | -25 % [-35, -16]                     | -9 % [-27, +6]             | -7 % [-35, +15]           | +15 % [-47, +51]                        | -21 % [-44, -2]                       | -23 % [-32, -14]                      |
| Rig car B                | 30 s from the first fix after the outage | -22 % [-78, +16]                     | -7 % [-69, +33]                     | -36 % [-126, +18]                    | -11 % [-106, +40]          | -28 % [-161, +38]         | +17 % [-127, +70]                       | -15 % [-78, +26]                      | -38 % [-132, +17]                     |
| Rig car B                | Outage                                   | -5 % [-93, +43]                      | +39 % [-19, +69]                    | -59 % [-228, +22]                    | -52 % [-286, +40]          | -161 % [-533, -8]         | +30 % [-67, +70]                        | +47 % [-103, +86]                     | -53 % [-193, +20]                     |
| Rig car C                | 5 m section (training part)              | +10 % [+7, +13]                      | +10 % [+6, +13]                     | +7 % [+3, +11]                       | -3 % [-6, -1]              | -3 % [-6, -0]             | –                                       | –                                     | –                                     |
| Rig car C                | 15 m section                             | +12 % [-5, +26]                      | +9 % [-2, +19]                      | +10 % [-3, +22]                      | -2 % [-14, +9]             | +1 % [-7, +9]             | +0 % [-42, +30]                         | -8 % [-68, +31]                       | +9 % [-8, +23]                        |
| Rig car C                | Normal GPS                               | +13 % [-54, +51]                     | +27 % [+15, +37]                    | +25 % [+6, +40]                      | +13 % [-70, +56]           | -3 % [-41, +25]           | -16 % [-116, +38]                       | +6 % [-6, +17]                        | +19 % [-1, +34]                       |
| Rig car C                | 30 s from the first fix after the outage | -7 % [-85, +38]                      | +18 % [-4, +35]                     | +17 % [-25, +44]                     | +22 % [-83, +67]           | -1 % [-71, +40]           | -17 % [-106, +34]                       | +14 % [-14, +35]                      | +17 % [-24, +44]                      |
| Rig car C                | Outage                                   | +27 % [-93, +72]                     | +39 % [-18, +69]                    | +55 % [-48, +86]                     | +38 % [-401, +92]          | +26 % [-367, +88]         | -100 % [-266, -10]                      | -56 % [-164, +8]                      | +55 % [-48, +86]                      |
| PPC nagoya_run1          | Normal GPS                               | -9 % [-17, -2]                       | +3 % [-4, +10]                      | -16 % [-33, -1]                      | -6 % [-20, +7]             | -19 % [-39, -3]           | -25 % [-41, -11]                        | -3 % [-8, +1]                         | -13 % [-30, +2]                       |
| UrbanNav odaiba          | Normal GPS                               | -2 % [-17, +12]                      | -16 % [-25, -8]                     | -6 % [-33, +16]                      | -4 % [-35, +20]            | +9 % [-20, +31]           | -9 % [-25, +5]                          | -21 % [-29, -13]                      | -4 % [-31, +17]                       |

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

## The benchmark over the four GPS error models: RMSE reduction against the default EKF (positive = lower error), 95 % t-interval across drives, descriptive

| Noise        | Section                     | LLM system vs default EKF   | GWO system vs default EKF   | BO system vs default EKF   | Best system beats both   |
|:-------------|:----------------------------|:----------------------------|:----------------------------|:---------------------------|:-------------------------|
| White        | 5 m section (training part) | +8 % [-22, +30]             | +12 % [-8, +28]             | +8 % [-13, +26]            | 4/5                      |
| White        | 15 m section                | +24 % [-28, +55]            | +24 % [-25, +54]            | +20 % [-38, +54]           | 4/5                      |
| White        | Outage                      | +28 % [-34, +61]            | +28 % [-9, +53]             | +33 % [-12, +59]           | 4/5                      |
| Student-t    | 5 m section (training part) | +6 % [-50, +41]             | +15 % [-15, +37]            | +20 % [-9, +41]            | 3/5                      |
| Student-t    | 15 m section                | +25 % [-76, +68]            | +30 % [-42, +66]            | +29 % [-36, +63]           | 4/5                      |
| Student-t    | Outage                      | +28 % [-33, +61]            | +38 % [-5, +64]             | +44 % [+1, +69]            | 5/5                      |
| Gauss-Markov | 5 m section (training part) | +3 % [-11, +15]             | +6 % [-5, +15]              | +4 % [-8, +14]             | 0/5                      |
| Gauss-Markov | 15 m section                | +2 % [-16, +18]             | +1 % [-16, +16]             | +1 % [-19, +18]            | 3/5                      |
| Gauss-Markov | Outage                      | +20 % [-39, +54]            | +16 % [-108, +66]           | +13 % [-115, +65]          | 5/5                      |
| Ramp         | 5 m section (training part) | -0 % [-15, +13]             | +5 % [-11, +19]             | +7 % [-7, +19]             | 2/5                      |
| Ramp         | 15 m section                | -0 % [-10, +9]              | -1 % [-8, +6]               | -3 % [-8, +1]              | 2/5                      |
| Ramp         | Outage                      | -25 % [-221, +52]           | +15 % [-221, +78]           | -20 % [-270, +61]          | 3/5                      |
| All four     | 5 m section (training part) | +4 % [-21, +24]             | +10 % [-5, +22]             | +10 % [-3, +21]            | 9/20                     |
| All four     | 15 m section                | +14 % [-23, +39]            | +15 % [-17, +38]            | +13 % [-19, +36]           | 13/20                    |
| All four     | Outage                      | +15 % [-45, +51]            | +25 % [-43, +61]            | +21 % [-52, +59]           | 17/20                    |

## Search cost per run (library, one-Q/R entry and online updates)

| Drive                    | Tuner   | Candidates scored   | Coasting runs   | Search minutes   |
|:-------------------------|:--------|:--------------------|:----------------|:-----------------|
| i2Nav-Robot playground00 | GWO     | 253.00              | 14.00 ± 3.46    | 23.83 ± 0.19     |
| i2Nav-Robot playground00 | BO      | 253.00              | 16.00           | 23.91            |
| i2Nav-Robot playground00 | LLM     | 253.00              | 62.60 ± 4.22    | 66.13 ± 0.83     |
| i2Nav-Robot street00     | GWO     | 253.00              | 16.00           | 25.01            |
| i2Nav-Robot street00     | BO      | 253.00              | 16.00           | 25.01            |
| i2Nav-Robot street00     | LLM     | 253.00              | 61.60 ± 2.30    | 73.83 ± 0.68     |
| PPC nagoya_run1          | GWO     | 224.00              | 16.00           | 7.97             |
| PPC nagoya_run1          | BO      | 224.00              | 16.00           | 7.93             |
| PPC nagoya_run1          | LLM     | 224.00              | 58.60 ± 5.86    | 37.56 ± 0.54     |
| Rig car A                | GWO     | 247.20 ± 12.97      | 16.00           | 8.56 ± 0.04      |
| Rig car A                | BO      | 247.20 ± 12.97      | 16.00           | 8.55 ± 0.03      |
| Rig car A                | LLM     | 247.20 ± 12.97      | 61.40 ± 3.13    | 54.52 ± 1.49     |
| Rig car B                | GWO     | 253.00              | 13.40 ± 5.81    | 6.97 ± 0.01      |
| Rig car B                | BO      | 253.00              | 13.20 ± 3.90    | 6.97 ± 0.01      |
| Rig car B                | LLM     | 253.00              | 60.40 ± 3.36    | 50.20 ± 0.86     |
| Rig car C                | GWO     | 241.40 ± 15.88      | 16.00           | 7.72 ± 0.05      |
| Rig car C                | BO      | 241.40 ± 15.88      | 15.60 ± 0.55    | 7.72 ± 0.04      |
| Rig car C                | LLM     | 241.40 ± 15.88      | 58.20 ± 1.79    | 49.55 ± 1.07     |
| UrbanNav odaiba          | GWO     | 196.00              | 8.00            | 4.32             |
| UrbanNav odaiba          | BO      | 196.00              | 7.60 ± 0.89     | 4.22             |
| UrbanNav odaiba          | LLM     | 196.00              | 51.40 ± 6.19    | 27.92 ± 0.26     |

## Ablations (LLM builder), test part RMSE (m)

| Drive                    | Variant                                                            | 15 m section   | Normal GPS   | 30 s from the first fix after the outage   | Outage          | Draws              |
|:-------------------------|:-------------------------------------------------------------------|:---------------|:-------------|:-------------------------------------------|:----------------|:-------------------|
| i2Nav-Robot playground00 | Full LLM system                                                    | 5.20 ± 1.52    | 1.37 ± 0.04  | 1.49                                       | 2.38 ± 0.58     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without online update                                              | 5.69 ± 1.65    | 1.39 ± 0.06  | 1.49                                       | 2.35 ± 0.54     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | One Q/R for the whole drive (no library, no online update)         | 7.34 ± 1.21    | 1.54 ± 0.08  | 1.48 ± 0.05                                | 2.01 ± 0.68     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Without plausibility filter (no online update)                     | 31.16 ± 21.73  | 2.22 ± 0.98  | 1.49 ± 0.02                                | 17.41 ± 29.80   | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | True condition instead of detector (no online update; upper bound) | 5.71 ± 1.67    | 1.37 ± 0.05  | 1.49                                       | 2.34 ± 0.56     | 21, 22, 23, 24, 25 |
| i2Nav-Robot playground00 | Full LLM system, same draws                                        | 5.76 ± 0.40    | 1.37 ± 0.06  | 1.48                                       | 2.30 ± 0.80     | 21, 22, 23         |
| i2Nav-Robot playground00 | Initialization mode instead of offline build                       | 5.37 ± 0.36    | 1.38 ± 0.06  | 1.48                                       | 1.70 ± 0.15     | 21, 22, 23         |
| i2Nav-Robot playground00 | Displacement score instead of innovation score                     | 5.16 ± 0.95    | 1.37 ± 0.06  | 1.48 ± 0.01                                | 3.35 ± 2.02     | 21, 22, 23         |
| i2Nav-Robot playground00 | Without the slow loop (long-coast re-rank)                         | 4.72 ± 1.21    | 1.37 ± 0.05  | 1.49                                       | 1.76 ± 0.36     | 21, 22, 23         |
| i2Nav-Robot playground00 | One-step score (no simulated dropouts)                             | 5.16 ± 1.03    | 1.36 ± 0.06  | 1.49                                       | 2.62 ± 1.23     | 21, 22, 23         |
| i2Nav-Robot playground00 | Q over THETA0 +- 1 decade (not +- 3)                               | 5.04 ± 0.92    | 1.36 ± 0.06  | 1.48 ± 0.01                                | 1.94 ± 0.44     | 21, 22, 23         |
| i2Nav-Robot street00     | Full LLM system                                                    | 3.07 ± 1.45    | 1.23 ± 0.03  | 0.89                                       | 1.62 ± 0.25     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without online update                                              | 4.07 ± 1.77    | 1.24 ± 0.03  | 0.89                                       | 1.62 ± 0.25     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | One Q/R for the whole drive (no library, no online update)         | 6.88 ± 1.27    | 1.33 ± 0.03  | 0.98 ± 0.09                                | 1.76 ± 0.74     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Without plausibility filter (no online update)                     | 65.46 ± 40.84  | 5.77 ± 5.47  | 0.94 ± 0.12                                | 27.14 ± 47.67   | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | True condition instead of detector (no online update; upper bound) | 4.04 ± 1.67    | 1.22 ± 0.02  | 0.89                                       | 1.62 ± 0.25     | 21, 22, 23, 24, 25 |
| i2Nav-Robot street00     | Full LLM system, same draws                                        | 3.08 ± 1.25    | 1.22 ± 0.03  | 0.89                                       | 1.67 ± 0.29     | 21, 22, 23         |
| i2Nav-Robot street00     | Initialization mode instead of offline build                       | 3.51 ± 1.40    | 1.23 ± 0.01  | 0.89                                       | 2.14 ± 0.28     | 21, 22, 23         |
| i2Nav-Robot street00     | Displacement score instead of innovation score                     | 2.76 ± 1.20    | 1.23 ± 0.02  | 0.90 ± 0.02                                | 1.76 ± 0.20     | 21, 22, 23         |
| i2Nav-Robot street00     | Without the slow loop (long-coast re-rank)                         | 2.91 ± 1.10    | 1.22 ± 0.03  | 0.89                                       | 1.86 ± 0.32     | 21, 22, 23         |
| i2Nav-Robot street00     | One-step score (no simulated dropouts)                             | 3.41 ± 0.86    | 1.25 ± 0.04  | 0.88                                       | 2.31 ± 0.91     | 21, 22, 23         |
| i2Nav-Robot street00     | Q over THETA0 +- 1 decade (not +- 3)                               | 3.00 ± 1.02    | 1.22 ± 0.03  | 0.89                                       | 1.95 ± 0.17     | 21, 22, 23         |
| PPC nagoya_run1          | Full LLM system                                                    | –              | 6.94 ± 0.78  | –                                          | –               | 21, 22, 23, 24, 25 |
| PPC nagoya_run1          | Without online update                                              | –              | 7.32 ± 0.50  | –                                          | –               | 21, 22, 23, 24, 25 |
| PPC nagoya_run1          | One Q/R for the whole drive (no library, no online update)         | –              | 5.75 ± 0.32  | –                                          | –               | 21, 22, 23, 24, 25 |
| PPC nagoya_run1          | Without plausibility filter (no online update)                     | –              | 7.63 ± 0.46  | –                                          | –               | 21, 22, 23, 24, 25 |
| PPC nagoya_run1          | True condition instead of detector (no online update; upper bound) | –              | 7.79 ± 0.91  | –                                          | –               | 21, 22, 23, 24, 25 |
| PPC nagoya_run1          | Full LLM system, same draws                                        | –              | 7.38 ± 0.62  | –                                          | –               | 21, 22, 23         |
| PPC nagoya_run1          | Initialization mode instead of offline build                       | –              | 10.26 ± 2.89 | –                                          | –               | 21, 22, 23         |
| PPC nagoya_run1          | Displacement score instead of innovation score                     | –              | 10.54 ± 2.06 | –                                          | –               | 21, 22, 23         |
| PPC nagoya_run1          | Without the slow loop (long-coast re-rank)                         | –              | 6.82 ± 0.35  | –                                          | –               | 21, 22, 23         |
| PPC nagoya_run1          | One-step score (no simulated dropouts)                             | –              | 6.87 ± 0.37  | –                                          | –               | 21, 22, 23         |
| PPC nagoya_run1          | Q over THETA0 +- 1 decade (not +- 3)                               | –              | 7.27 ± 0.63  | –                                          | –               | 21, 22, 23         |
| Rig car A                | Full LLM system                                                    | 13.04 ± 0.99   | 9.32 ± 2.15  | 4.18 ± 2.59                                | 236.48 ± 90.81  | 21, 22, 23, 24, 25 |
| Rig car A                | Without online update                                              | 11.93 ± 1.07   | 8.80 ± 1.92  | 3.96 ± 2.12                                | 233.17 ± 91.11  | 21, 22, 23, 24, 25 |
| Rig car A                | One Q/R for the whole drive (no library, no online update)         | 13.61 ± 2.97   | 11.71 ± 9.19 | 13.74 ± 24.07                              | 233.75 ± 103.32 | 21, 22, 23, 24, 25 |
| Rig car A                | Without plausibility filter (no online update)                     | 11.72 ± 2.02   | 7.89 ± 2.16  | 4.50 ± 3.29                                | 271.18 ± 67.36  | 21, 22, 23, 24, 25 |
| Rig car A                | True condition instead of detector (no online update; upper bound) | 11.20 ± 1.85   | 9.28 ± 2.94  | 5.51 ± 5.74                                | 268.55 ± 88.89  | 21, 22, 23, 24, 25 |
| Rig car A                | Full LLM system, same draws                                        | 12.48 ± 0.75   | 8.07 ± 1.53  | 3.01 ± 0.09                                | 220.16 ± 114.42 | 21, 22, 23         |
| Rig car A                | Initialization mode instead of offline build                       | 12.91 ± 3.14   | 7.38 ± 2.38  | 2.98 ± 0.10                                | 313.48 ± 94.22  | 21, 22, 23         |
| Rig car A                | Displacement score instead of innovation score                     | 15.28 ± 5.23   | 8.21 ± 1.60  | 3.01 ± 0.10                                | 214.05 ± 101.16 | 21, 22, 23         |
| Rig car A                | Without the slow loop (long-coast re-rank)                         | 14.08 ± 3.35   | 8.36 ± 1.79  | 3.01 ± 0.12                                | 228.56 ± 99.73  | 21, 22, 23         |
| Rig car A                | One-step score (no simulated dropouts)                             | 12.03 ± 1.51   | 7.39 ± 1.65  | 3.06 ± 0.03                                | 300.82 ± 85.74  | 21, 22, 23         |
| Rig car A                | Q over THETA0 +- 1 decade (not +- 3)                               | 13.72 ± 0.91   | 8.71 ± 1.26  | 2.99 ± 0.02                                | 241.24 ± 115.35 | 21, 22, 23         |
| Rig car B                | Full LLM system                                                    | 9.53 ± 2.64    | 8.79 ± 0.66  | 5.86 ± 2.21                                | 352.55 ± 181.28 | 21, 22, 23, 24, 25 |
| Rig car B                | Without online update                                              | 9.43 ± 1.88    | 8.70 ± 0.64  | 5.89 ± 2.21                                | 359.39 ± 183.70 | 21, 22, 23, 24, 25 |
| Rig car B                | One Q/R for the whole drive (no library, no online update)         | 12.64 ± 8.86   | 7.69 ± 0.88  | 5.23 ± 1.00                                | 209.10 ± 46.57  | 21, 22, 23, 24, 25 |
| Rig car B                | Without plausibility filter (no online update)                     | 9.83 ± 1.96    | 8.19 ± 1.40  | 5.90 ± 2.24                                | 353.85 ± 165.32 | 21, 22, 23, 24, 25 |
| Rig car B                | True condition instead of detector (no online update; upper bound) | 8.95 ± 2.32    | 9.33 ± 0.92  | 5.86 ± 2.16                                | 320.83 ± 162.61 | 21, 22, 23, 24, 25 |
| Rig car B                | Full LLM system, same draws                                        | 9.01 ± 3.55    | 9.16 ± 0.52  | 5.98 ± 2.64                                | 356.85 ± 255.37 | 21, 22, 23         |
| Rig car B                | Initialization mode instead of offline build                       | 9.94 ± 6.11    | 8.21 ± 0.95  | 3.69 ± 0.56                                | 205.55 ± 88.25  | 21, 22, 23         |
| Rig car B                | Displacement score instead of innovation score                     | 12.20 ± 6.07   | 8.84 ± 0.42  | 3.22 ± 0.15                                | 277.20 ± 38.48  | 21, 22, 23         |
| Rig car B                | Without the slow loop (long-coast re-rank)                         | 8.95 ± 3.77    | 7.68 ± 1.03  | 3.14 ± 0.27                                | 103.69 ± 55.64  | 21, 22, 23         |
| Rig car B                | One-step score (no simulated dropouts)                             | 8.63 ± 3.83    | 6.36 ± 0.13  | 3.14 ± 0.64                                | 283.42 ± 155.98 | 21, 22, 23         |
| Rig car B                | Q over THETA0 +- 1 decade (not +- 3)                               | 9.75 ± 5.90    | 8.59 ± 0.02  | 6.90 ± 0.44                                | 361.35 ± 80.42  | 21, 22, 23         |
| Rig car C                | Full LLM system                                                    | 9.27 ± 1.45    | 7.17 ± 1.42  | 5.16 ± 1.57                                | 348.26 ± 206.46 | 21, 22, 23, 24, 25 |
| Rig car C                | Without online update                                              | 9.40 ± 1.26    | 7.28 ± 1.41  | 5.16 ± 1.57                                | 354.54 ± 206.45 | 21, 22, 23, 24, 25 |
| Rig car C                | One Q/R for the whole drive (no library, no online update)         | 11.23 ± 2.58   | 7.04 ± 0.65  | 5.13 ± 1.15                                | 326.55 ± 77.94  | 21, 22, 23, 24, 25 |
| Rig car C                | Without plausibility filter (no online update)                     | 13.13 ± 10.34  | 7.13 ± 1.64  | 5.20 ± 1.48                                | 449.76 ± 196.92 | 21, 22, 23, 24, 25 |
| Rig car C                | True condition instead of detector (no online update; upper bound) | 9.72 ± 1.81    | 7.84 ± 1.59  | 5.12 ± 1.51                                | 394.38 ± 146.04 | 21, 22, 23, 24, 25 |
| Rig car C                | Full LLM system, same draws                                        | 9.95 ± 0.63    | 6.62 ± 0.70  | 4.53 ± 1.62                                | 336.85 ± 279.57 | 21, 22, 23         |
| Rig car C                | Initialization mode instead of offline build                       | 9.12 ± 1.25    | 6.19 ± 0.71  | 5.05 ± 0.64                                | 513.97 ± 101.46 | 21, 22, 23         |
| Rig car C                | Displacement score instead of innovation score                     | 7.85 ± 1.57    | 6.37 ± 0.40  | 4.36 ± 1.12                                | 130.19 ± 36.26  | 21, 22, 23         |
| Rig car C                | Without the slow loop (long-coast re-rank)                         | 11.40 ± 3.02   | 7.32 ± 1.10  | 5.50 ± 1.83                                | 556.90 ± 203.35 | 21, 22, 23         |
| Rig car C                | One-step score (no simulated dropouts)                             | 9.35 ± 0.95    | 6.16 ± 0.31  | 3.57 ± 0.47                                | 184.41 ± 148.42 | 21, 22, 23         |
| Rig car C                | Q over THETA0 +- 1 decade (not +- 3)                               | 13.07 ± 1.92   | 8.25 ± 0.40  | 5.78 ± 1.46                                | 317.05 ± 123.92 | 21, 22, 23         |
| UrbanNav odaiba          | Full LLM system                                                    | –              | 3.13 ± 0.64  | –                                          | –               | 21, 22, 23, 24, 25 |
| UrbanNav odaiba          | Without online update                                              | –              | 3.13 ± 0.64  | –                                          | –               | 21, 22, 23, 24, 25 |
| UrbanNav odaiba          | One Q/R for the whole drive (no library, no online update)         | –              | 2.82 ± 0.21  | –                                          | –               | 21, 22, 23, 24, 25 |
| UrbanNav odaiba          | Without plausibility filter (no online update)                     | –              | 3.69 ± 0.88  | –                                          | –               | 21, 22, 23, 24, 25 |
| UrbanNav odaiba          | True condition instead of detector (no online update; upper bound) | –              | 3.27 ± 0.57  | –                                          | –               | 21, 22, 23, 24, 25 |
| UrbanNav odaiba          | Full LLM system, same draws                                        | –              | 3.27 ± 0.86  | –                                          | –               | 21, 22, 23         |
| UrbanNav odaiba          | Initialization mode instead of offline build                       | –              | 3.74 ± 0.90  | –                                          | –               | 21, 22, 23         |
| UrbanNav odaiba          | Displacement score instead of innovation score                     | –              | 3.48 ± 1.00  | –                                          | –               | 21, 22, 23         |
| UrbanNav odaiba          | Without the slow loop (long-coast re-rank)                         | –              | 3.29 ± 0.98  | –                                          | –               | 21, 22, 23         |
| UrbanNav odaiba          | One-step score (no simulated dropouts)                             | –              | 3.38 ± 0.93  | –                                          | –               | 21, 22, 23         |
| UrbanNav odaiba          | Q over THETA0 +- 1 decade (not +- 3)                               | –              | 3.39 ± 1.28  | –                                          | –               | 21, 22, 23         |

## Initialization-mode ablation: drive start to split, RMSE (m)

| Drive                    | Method                    | Whole period   | 5 m section   | First 10 s of it   | Normal GPS    |
|:-------------------------|:--------------------------|:---------------|:--------------|:-------------------|:--------------|
| i2Nav-Robot playground00 | THETA0                    | 1.03 ± 0.07    | 2.22 ± 0.28   | 1.48 ± 0.15        | 0.75          |
| i2Nav-Robot playground00 | Initialization mode (llm) | 1.10 ± 0.37    | 2.44 ± 1.36   | 1.86 ± 1.13        | 0.73          |
| i2Nav-Robot street00     | THETA0                    | 1.21 ± 0.14    | 2.74 ± 0.48   | 2.56 ± 1.08        | 0.82 ± 0.03   |
| i2Nav-Robot street00     | Initialization mode (llm) | 1.17 ± 0.18    | 2.57 ± 0.77   | 1.47 ± 0.33        | 0.81 ± 0.03   |
| PPC nagoya_run1          | THETA0                    | 22.68          | –             | –                  | 22.68         |
| PPC nagoya_run1          | Initialization mode (llm) | 106.94 ± 8.30  | –             | –                  | 106.94 ± 8.30 |
| Rig car A                | THETA0                    | 9.83 ± 0.11    | 9.12 ± 0.44   | 8.05 ± 0.16        | 10.06         |
| Rig car A                | Initialization mode (llm) | 9.48 ± 0.94    | 7.24 ± 0.85   | 6.97 ± 2.30        | 10.16 ± 1.02  |
| Rig car B                | THETA0                    | 7.03 ± 0.11    | 6.51 ± 0.27   | 7.13 ± 1.01        | 7.20 ± 0.06   |
| Rig car B                | Initialization mode (llm) | 7.25 ± 0.20    | 7.35 ± 0.76   | 6.64 ± 0.37        | 7.20 ± 0.04   |
| Rig car C                | THETA0                    | 9.12 ± 0.45    | 11.44 ± 1.01  | 14.26 ± 1.21       | 7.54 ± 0.01   |
| Rig car C                | Initialization mode (llm) | 9.68 ± 0.51    | 11.61 ± 1.63  | 7.23 ± 0.56        | 8.36 ± 1.09   |
| UrbanNav odaiba          | THETA0                    | 7.73           | –             | –                  | 7.73          |
| UrbanNav odaiba          | Initialization mode (llm) | 14.29 ± 7.64   | –             | –                  | 14.29 ± 7.64  |

## GPS-only tuning against ground-truth tuning (--truth), the full systems, mean RMSE (m) over the noise draws and the truth/GPS-only ratio

| Drive                    | Section                     | LLM GPS-only    | LLM truth       |   LLM truth/GPS | GWO GPS-only    | GWO truth       |   GWO truth/GPS | BO GPS-only     | BO truth        |   BO truth/GPS |
|:-------------------------|:----------------------------|:----------------|:----------------|----------------:|:----------------|:----------------|----------------:|:----------------|:----------------|---------------:|
| i2Nav-Robot playground00 | 5 m section (training part) | 1.90 ± 0.88     | 1.78 ± 0.67     |            0.94 | 1.97 ± 0.78     | 2.21 ± 0.96     |            1.12 | 1.78 ± 0.71     | 1.77 ± 0.51     |           0.99 |
| i2Nav-Robot playground00 | 15 m section                | 5.20 ± 1.52     | 5.17 ± 2.23     |            0.99 | 4.90 ± 1.69     | 6.34 ± 2.10     |            1.29 | 5.19 ± 1.63     | 5.85 ± 2.87     |           1.13 |
| i2Nav-Robot playground00 | Outage                      | 2.38 ± 0.58     | 7.01 ± 6.14     |            2.95 | 2.72 ± 0.95     | 5.12 ± 2.10     |            1.88 | 2.27 ± 0.93     | 4.78 ± 1.35     |           2.11 |
| i2Nav-Robot street00     | 5 m section (training part) | 2.36 ± 0.67     | 2.30 ± 0.67     |            0.97 | 2.24 ± 0.68     | 2.28 ± 0.67     |            1.02 | 2.24 ± 0.73     | 2.23 ± 0.61     |           0.99 |
| i2Nav-Robot street00     | 15 m section                | 3.07 ± 1.45     | 4.23 ± 0.93     |            1.38 | 3.43 ± 1.88     | 3.94 ± 1.07     |            1.15 | 3.52 ± 1.64     | 4.35 ± 0.85     |           1.24 |
| i2Nav-Robot street00     | Outage                      | 1.62 ± 0.25     | 2.03 ± 0.17     |            1.26 | 1.89 ± 1.70     | 1.58 ± 0.65     |            0.83 | 3.40 ± 1.80     | 2.32 ± 0.85     |           0.68 |
| Rig car A                | 5 m section (training part) | 7.25 ± 1.17     | 8.87 ± 4.04     |            1.22 | 7.04 ± 1.05     | 7.88 ± 2.19     |            1.12 | 9.38 ± 2.45     | 8.44 ± 4.13     |           0.9  |
| Rig car A                | 15 m section                | 13.04 ± 0.99    | 16.00 ± 6.69    |            1.23 | 13.10 ± 2.16    | 13.55 ± 2.63    |            1.03 | 17.42 ± 8.85    | 16.14 ± 5.01    |           0.93 |
| Rig car A                | Outage                      | 236.48 ± 90.81  | 216.72 ± 96.91  |            0.92 | 201.91 ± 68.68  | 240.66 ± 97.42  |            1.19 | 231.52 ± 144.36 | 281.21 ± 123.28 |           1.21 |
| Rig car B                | 5 m section (training part) | 8.89 ± 2.55     | 7.55 ± 0.91     |            0.85 | 7.28 ± 0.95     | 6.70 ± 0.57     |            0.92 | 7.71 ± 1.92     | 7.01 ± 1.97     |           0.91 |
| Rig car B                | 15 m section                | 9.53 ± 2.64     | 9.37 ± 2.92     |            0.98 | 9.64 ± 2.98     | 9.45 ± 3.71     |            0.98 | 8.63 ± 2.27     | 8.50 ± 2.05     |           0.98 |
| Rig car B                | Outage                      | 352.55 ± 181.28 | 279.51 ± 149.51 |            0.79 | 235.17 ± 144.13 | 162.83 ± 89.66  |            0.69 | 137.76 ± 78.32  | 116.06 ± 67.22  |           0.84 |
| Rig car C                | 5 m section (training part) | 10.70 ± 0.45    | 10.59 ± 1.01    |            0.99 | 10.37 ± 0.51    | 10.28 ± 0.53    |            0.99 | 10.39 ± 0.46    | 10.16 ± 0.42    |           0.98 |
| Rig car C                | 15 m section                | 9.27 ± 1.45     | 9.88 ± 2.57     |            1.07 | 9.09 ± 1.24     | 8.33 ± 1.04     |            0.92 | 9.34 ± 1.02     | 8.51 ± 1.27     |           0.91 |
| Rig car C                | Outage                      | 348.26 ± 206.46 | 339.49 ± 233.04 |            0.97 | 552.79 ± 412.46 | 332.38 ± 140.65 |            0.6  | 410.37 ± 244.91 | 448.47 ± 307.63 |           1.09 |

## LLM cost

| Drive                    | LLM calls per run   | Prompt tokens per call   | Reply tokens per call   | Settings parsed   | Seconds per call   | LLM minutes per run   |
|:-------------------------|:--------------------|:-------------------------|:------------------------|:------------------|:-------------------|:----------------------|
| i2Nav-Robot playground00 | 30.00               | 1218.39 ± 2.65           | 322.11 ± 1.05           | 100 %             | 35.07 ± 0.83       | 17.54 ± 0.42          |
| i2Nav-Robot street00     | 30.00               | 1217.67 ± 1.26           | 321.31 ± 3.32           | 100 %             | 36.59 ± 2.58       | 18.30 ± 1.29          |
| PPC nagoya_run1          | 27.00               | 1373.42 ± 2.54           | 364.59 ± 2.20           | 99 %              | 28.64 ± 1.42       | 12.89 ± 0.64          |
| Rig car A                | 29.40 ± 1.34        | 1348.65 ± 21.00          | 354.64 ± 5.66           | 94 %              | 43.98 ± 3.36       | 21.50 ± 0.85          |
| Rig car B                | 30.00               | 1327.81 ± 17.30          | 352.33 ± 2.87           | 100 %             | 42.90 ± 6.11       | 21.45 ± 3.06          |
| Rig car C                | 28.80 ± 1.64        | 1358.43 ± 26.93          | 355.64 ± 9.94           | 92 %              | 42.22 ± 1.40       | 20.26 ± 1.23          |
| UrbanNav odaiba          | 24.00               | 1425.46 ± 3.74           | 381.23 ± 4.38           | 100 %             | 29.60 ± 1.59       | 11.84 ± 0.64          |

## Condition detector (noise draw 21)

| Drive                    | Agreement, test part   | Agreement, initialization   |   Onset delay, 5 m (s) |   Onset delay, 15 m (s) |   Without trigger, 15 m (s) |
|:-------------------------|:-----------------------|:----------------------------|-----------------------:|------------------------:|----------------------------:|
| i2Nav-Robot playground00 | 97.1 %                 | 97.5 %                      |                      5 |                       4 |                           8 |
| i2Nav-Robot street00     | 97.8 %                 | 96.5 %                      |                      9 |                       7 |                          15 |
| Rig car A                | 89.3 %                 | 81.8 %                      |                     12 |                       8 |                           9 |
| Rig car B                | 86.6 %                 | 83.8 %                      |                     13 |                       9 |                          10 |
| Rig car C                | 80.8 %                 | 85.8 %                      |                      6 |                       9 |                          10 |
