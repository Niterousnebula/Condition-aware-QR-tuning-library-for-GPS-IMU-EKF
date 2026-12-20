# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |        140 |             9.56 |           289 |                5.89 |           7.52 |          0.773 |          0 |              nan |              nan   |
| Library (gwo)                         |        154 |             8.76 |           317 |                6.38 |           7.84 |          0.826 |          4 |              nan |              nan   |
| Library, true condition (gwo)         |        148 |             9.43 |           305 |                6.33 |           8.25 |          0.764 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |        154 |             8.21 |           318 |                6.38 |           7.83 |          0.934 |          4 |              nan |              nan   |
| Static (bo)                           |        164 |            11.3  |           338 |                6.5  |           9.65 |         89.6   |          0 |              nan |              nan   |
| Library (bo)                          |        225 |             9.39 |           463 |                6.35 |           7.28 |          1.19  |          4 |              nan |              nan   |
| Library, true condition (bo)          |        190 |             9.53 |           392 |                6.33 |           7.97 |          1.12  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |        214 |             8.57 |           440 |                6.36 |           7.27 |          1.66  |          4 |              nan |              nan   |
| Library + online update (gwo)         |        154 |             9.47 |           318 |                6.27 |           8.06 |          0.716 |        nan |                1 |               10.1 |
| Library + online update (bo)          |        224 |            10.2  |           462 |                6.32 |           7.53 |          1.04  |        nan |                1 |               10.1 |
| Raw GPS                               |        138 |            14.3  |           285 |                2.67 |           5.53 |        nan     |        nan |              nan |               11   |
| Baseline THETA0                       |        290 |             9.84 |           598 |                5.9  |           9.4  |          3.24  |          0 |              nan |               11.5 |
| Sage-Husa (adaptive R)                |        214 |            16.7  |           434 |               39.2  |          51.1  |          0.954 |          0 |              nan |              nan   |
| Detector R (no tuning)                |        287 |            12.6  |           591 |                6.11 |           9.46 |          2.57  |         25 |              nan |              nan   |
| Static (llm)                          |        209 |            10.3  |           432 |                4.81 |           6.37 |        139     |          0 |              nan |              nan   |
| Library (llm)                         |        146 |             9.12 |           300 |                5.89 |           7.11 |          0.878 |          4 |              nan |              nan   |
| Library, true condition (llm)         |        134 |             9.6  |           276 |                5.82 |           7.45 |          0.856 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |        145 |             8.44 |           299 |                5.89 |           7.1  |          1     |          4 |              nan |              nan   |
| Library + online update (llm)         |        145 |             9.84 |           299 |                5.89 |           7.34 |          0.758 |        nan |                1 |               10.1 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.16 |                     11.5 |                              12.4 |                 7.54 |
