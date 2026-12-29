## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 3.88 ± 0.55                   | 17.12 ± 6.50   | 44.06           |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 4.00 ± 0.34                   | 17.39 ± 5.54   | 7.85 ± 5.32     |
| i2Nav-Robot playground00 | GWO system           | 4.02 ± 0.36                   | 18.33 ± 7.84   | 30.75 ± 39.98   |
| i2Nav-Robot playground00 | BO system            | 3.96 ± 0.34                   | 18.22 ± 6.96   | 13.53 ± 20.72   |
| i2Nav-Robot playground00 | LLM system           | 4.07 ± 0.36                   | 18.44 ± 6.77   | 6.21 ± 3.30     |
| i2Nav-Robot street00     | Raw GPS              | 5.92 ± 2.33                   | 11.21 ± 3.26   | 44.07           |
| i2Nav-Robot street00     | Default EKF (THETA0) | 6.12 ± 2.48                   | 11.03 ± 4.14   | 2.23 ± 0.05     |
| i2Nav-Robot street00     | GWO system           | 6.15 ± 2.69                   | 10.60 ± 2.88   | 18.33 ± 36.53   |
| i2Nav-Robot street00     | BO system            | 6.12 ± 2.82                   | 10.71 ± 2.71   | 19.83 ± 36.07   |
| i2Nav-Robot street00     | LLM system           | 6.17 ± 2.64                   | 10.72 ± 3.38   | 2.05 ± 0.08     |
| Rig car A                | Raw GPS              | 12.47 ± 1.15                  | 20.62 ± 4.75   | 386.23          |
| Rig car A                | Default EKF (THETA0) | 9.11 ± 1.48                   | 13.05 ± 2.21   | 460.17 ± 81.05  |
| Rig car A                | GWO system           | 7.62 ± 2.01                   | 14.85 ± 2.72   | 170.19 ± 24.65  |
| Rig car A                | BO system            | 7.78 ± 1.75                   | 15.11 ± 3.06   | 244.28 ± 119.58 |
| Rig car A                | LLM system           | 7.71 ± 2.24                   | 14.62 ± 2.07   | 225.03 ± 93.68  |
| Rig car B                | Raw GPS              | 17.55 ± 1.77                  | 23.23 ± 4.77   | 287.18          |
| Rig car B                | Default EKF (THETA0) | 6.36 ± 1.87                   | 13.58 ± 7.60   | 202.04 ± 21.78  |
| Rig car B                | GWO system           | 6.28 ± 1.82                   | 13.49 ± 6.76   | 187.22 ± 113.28 |
| Rig car B                | BO system            | 6.89 ± 1.82                   | 13.29 ± 5.77   | 202.49 ± 90.65  |
| Rig car B                | LLM system           | 7.23 ± 3.19                   | 13.15 ± 6.74   | 309.86 ± 89.24  |
| Rig car C                | Raw GPS              | 12.65 ± 0.90                  | 29.67 ± 3.60   | 285.06          |
| Rig car C                | Default EKF (THETA0) | 12.00 ± 0.89                  | 14.61 ± 2.71   | 598.63 ± 3.75   |
| Rig car C                | GWO system           | 10.96 ± 0.68                  | 11.65 ± 2.58   | 278.62 ± 90.65  |
| Rig car C                | BO system            | 11.19 ± 1.13                  | 11.60 ± 3.91   | 275.08 ± 94.91  |
| Rig car C                | LLM system           | 11.36 ± 0.92                  | 11.46 ± 2.85   | 363.18 ± 69.96  |
