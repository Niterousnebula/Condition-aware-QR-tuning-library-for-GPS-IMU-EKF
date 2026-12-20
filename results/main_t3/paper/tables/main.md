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
