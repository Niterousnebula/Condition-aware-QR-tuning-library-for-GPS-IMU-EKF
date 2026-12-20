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
