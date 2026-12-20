# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |        162 |             7.56 |           334 |                5.94 |           7.67 |          1.66  |          0 |              nan |              nan   |
| Library (gwo)                         |        162 |             7.31 |           333 |                6.1  |           7.53 |          0.837 |          3 |              nan |              nan   |
| Library, true condition (gwo)         |        162 |             7.27 |           334 |                6.14 |           7.98 |          0.921 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |        160 |             7.35 |           329 |                6.07 |           7.53 |          1.82  |          4 |              nan |              nan   |
| Static (bo)                           |        262 |            12.5  |           539 |                4.04 |           6.48 |         99.8   |          0 |              nan |              nan   |
| Library (bo)                          |        152 |             7.56 |           314 |                6.04 |           7.28 |          0.485 |          3 |              nan |              nan   |
| Library, true condition (bo)          |        160 |             7.65 |           330 |                6.06 |           7.95 |          0.584 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |        154 |             7.87 |           318 |                6.05 |           7.14 |          0.661 |          4 |              nan |              nan   |
| Library + online update (gwo)         |        167 |             6.96 |           344 |                6.13 |           7.58 |          0.806 |        nan |                2 |               10.3 |
| Library + online update (bo)          |        149 |             7.13 |           308 |                5.98 |           7.36 |          0.474 |        nan |                2 |               10.3 |
| Raw GPS                               |        138 |            14.2  |           285 |                2.67 |           5.6  |        nan     |        nan |              nan |               11.1 |
| Baseline THETA0                       |        286 |             9.09 |           590 |                5.7  |           9.48 |          3.27  |          0 |              nan |               11.7 |
| Sage-Husa (adaptive R)                |        240 |            16.8  |           489 |               38.5  |          50.8  |          1.11  |          0 |              nan |              nan   |
| Detector R (no tuning)                |        284 |             8.37 |           586 |                5.73 |           9.08 |          2.88  |         19 |              nan |              nan   |
| Static (llm)                          |        177 |             6.76 |           365 |                6.19 |           8.23 |         49.3   |          0 |              nan |              nan   |
| Library (llm)                         |        272 |             7.04 |           561 |                6.68 |           9.48 |          2.12  |          3 |              nan |              nan   |
| Library, true condition (llm)         |        301 |             7.86 |           621 |                6.62 |           9.93 |          2.2   |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |        261 |             5.84 |           537 |                6.65 |           9.94 |          2.59  |          4 |              nan |              nan   |
| Library + online update (llm)         |        262 |             6.66 |           541 |                6.66 |           9.42 |          2.18  |        nan |                2 |               10.4 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              9.2 |                     11.7 |                              13.8 |                 7.47 |
