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
