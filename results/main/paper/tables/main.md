## Benchmark: the GWO, BO and LLM systems at the three GPS sections, horizontal RMSE (m), mean ± std over noise draws (the 5 m section is in the training part: in-sample)

| Drive                    | Method               | 5 m section (training part)   | 15 m section   | Outage          |
|:-------------------------|:---------------------|:------------------------------|:---------------|:----------------|
| i2Nav-Robot playground00 | Raw GPS              | 4.84 ± 0.12                   | 15.72 ± 0.65   | –               |
| i2Nav-Robot playground00 | Default EKF (THETA0) | 2.16 ± 0.21                   | 7.71 ± 1.04    | 3.47 ± 2.13     |
| i2Nav-Robot playground00 | GWO system           | 1.97 ± 0.78                   | 4.90 ± 1.69    | 2.72 ± 0.95     |
| i2Nav-Robot playground00 | BO system            | 1.78 ± 0.71                   | 5.19 ± 1.63    | 2.27 ± 0.93     |
| i2Nav-Robot playground00 | LLM system           | 1.90 ± 0.88                   | 5.20 ± 1.52    | 2.38 ± 0.58     |
| i2Nav-Robot street00     | Raw GPS              | 5.30 ± 0.19                   | 14.46 ± 1.26   | –               |
| i2Nav-Robot street00     | Default EKF (THETA0) | 2.76 ± 0.41                   | 6.93 ± 1.30    | 2.25 ± 0.02     |
| i2Nav-Robot street00     | GWO system           | 2.24 ± 0.68                   | 3.43 ± 1.88    | 1.89 ± 1.70     |
| i2Nav-Robot street00     | BO system            | 2.24 ± 0.73                   | 3.52 ± 1.64    | 3.40 ± 1.80     |
| i2Nav-Robot street00     | LLM system           | 2.36 ± 0.67                   | 3.07 ± 1.45    | 1.62 ± 0.25     |
| Rig car A                | Raw GPS              | 8.36 ± 0.47                   | 14.82 ± 2.69   | –               |
| Rig car A                | Default EKF (THETA0) | 9.36 ± 0.69                   | 10.61 ± 1.53   | 456.56 ± 73.37  |
| Rig car A                | GWO system           | 7.04 ± 1.05                   | 13.10 ± 2.16   | 201.91 ± 68.68  |
| Rig car A                | BO system            | 9.38 ± 2.45                   | 17.42 ± 8.85   | 231.52 ± 144.36 |
| Rig car A                | LLM system           | 7.25 ± 1.17                   | 13.04 ± 0.99   | 236.48 ± 90.81  |
| Rig car B                | Raw GPS              | 5.67 ± 0.65                   | 16.21 ± 2.05   | –               |
| Rig car B                | Default EKF (THETA0) | 6.36 ± 0.28                   | 10.57 ± 1.42   | 198.36 ± 14.70  |
| Rig car B                | GWO system           | 7.28 ± 0.95                   | 9.64 ± 2.98    | 235.17 ± 144.13 |
| Rig car B                | BO system            | 7.71 ± 1.92                   | 8.63 ± 2.27    | 137.76 ± 78.32  |
| Rig car B                | LLM system           | 8.89 ± 2.55                   | 9.53 ± 2.64    | 352.55 ± 181.28 |
| Rig car C                | Raw GPS              | 10.79 ± 0.52                  | 15.15 ± 1.89   | –               |
| Rig car C                | Default EKF (THETA0) | 11.51 ± 0.73                  | 10.29 ± 1.20   | 596.46 ± 4.93   |
| Rig car C                | GWO system           | 10.37 ± 0.51                  | 9.09 ± 1.24    | 552.79 ± 412.46 |
| Rig car C                | BO system            | 10.39 ± 0.46                  | 9.34 ± 1.02    | 410.37 ± 244.91 |
| Rig car C                | LLM system           | 10.70 ± 0.45                  | 9.27 ± 1.45    | 348.26 ± 206.46 |
