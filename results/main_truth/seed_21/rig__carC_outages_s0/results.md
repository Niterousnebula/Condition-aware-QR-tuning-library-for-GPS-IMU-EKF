# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      135   |             9.14 |    278        |                6.62 |           9.28 |          1.73  |          0 |              nan |              nan   |
| Library (gwo)                         |      145   |            10.1  |    298        |                5.58 |           6.6  |          0.67  |          3 |              nan |              nan   |
| Library, true condition (gwo)         |      125   |            10.8  |    258        |                5.76 |           6.94 |          0.744 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      156   |            10.2  |    321        |                5.57 |           6.6  |          1.27  |          4 |              nan |              nan   |
| Static (bo)                           |      109   |            12    |    225        |                4.13 |           6.1  |        137     |          0 |              nan |              nan   |
| Library (bo)                          |      470   |             9.43 |    970        |                4.27 |           6.95 |         21.9   |          2 |              nan |              nan   |
| Library, true condition (bo)          |      148   |            10.7  |    305        |                3.65 |           7.87 |         11.6   |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      310   |            16.5  |    638        |                3.77 |           5.88 |        132     |          2 |              nan |              nan   |
| Library + online update (gwo)         |      150   |             9.22 |    310        |                5.54 |           6.52 |          0.587 |        nan |                2 |               10.9 |
| Library + online update (bo)          |      473   |             8.42 |    975        |                4.29 |           6.97 |         23.5   |        nan |                2 |               10.6 |
| Raw GPS                               |      138   |            13.7  |    285        |                2.67 |           5.35 |        nan     |        nan |              nan |               11.3 |
| Baseline THETA0                       |      293   |             9.43 |    603        |                5.8  |           9.19 |          3.2   |          0 |              nan |               12.5 |
| Sage-Husa (adaptive R)                |      236   |            15.9  |    480        |               42.4  |          53.1  |          1.03  |          0 |              nan |              nan   |
| Detector R (no tuning)                |      293   |             9.19 |    604        |                5.76 |           8.27 |          2.7   |         30 |              nan |              nan   |
| Static (llm)                          |      227   |             8.98 |    469        |                6.1  |           9.39 |          4.8   |          0 |              nan |              nan   |
| Library (llm)                         |       72.8 |            10    |    150        |                3.47 |           6.66 |          2.58  |          3 |              nan |              nan   |
| Library, true condition (llm)         |      115   |            10.2  |    236        |                3.44 |           6.57 |          2.61  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      512   |            16.9  |      1.06e+03 |                3.64 |           4.86 |         72.4   |          4 |              nan |              nan   |
| Library + online update (llm)         |       72.7 |             9.02 |    150        |                3.47 |           6.38 |          2.54  |        nan |                2 |               11.5 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
