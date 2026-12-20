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
