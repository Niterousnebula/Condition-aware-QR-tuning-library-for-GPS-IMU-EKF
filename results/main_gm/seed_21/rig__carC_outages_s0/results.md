# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       91.1 |            11.8  |           187 |                5.67 |           6.83 |          2.75  |          0 |              nan |              nan   |
| Library (gwo)                         |      166   |            10.6  |           342 |                6.41 |           7.98 |          2.83  |          4 |              nan |              nan   |
| Library, true condition (gwo)         |      172   |             9.6  |           354 |                6.39 |           8.04 |          2.48  |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      175   |            11.6  |           360 |                6.48 |           7.97 |          3.15  |          4 |              nan |              nan   |
| Static (bo)                           |      114   |             9.16 |           235 |                6.35 |           7.48 |         16.9   |          0 |              nan |              nan   |
| Library (bo)                          |      177   |            12.9  |           365 |                3.01 |           6.25 |          0.52  |          4 |              nan |              nan   |
| Library, true condition (bo)          |      175   |            12.3  |           361 |                3.01 |           5.9  |          0.484 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      160   |            15.5  |           330 |                3.08 |           6.75 |          1.26  |          4 |              nan |              nan   |
| Library + online update (gwo)         |      166   |            10.6  |           342 |                6.4  |           7.86 |          2.8   |        nan |                1 |               11.3 |
| Library + online update (bo)          |      177   |            12.9  |           365 |                3    |           6.26 |          0.519 |        nan |                1 |               11.6 |
| Raw GPS                               |      138   |            14.5  |           285 |                2.67 |           5.52 |        nan     |        nan |              nan |               11.6 |
| Baseline THETA0                       |      291   |            12.7  |           601 |                5.97 |           9.3  |          2.67  |          0 |              nan |               12.8 |
| Sage-Husa (adaptive R)                |      259   |            11.1  |           527 |               45.1  |          56.7  |          1.1   |          0 |              nan |              nan   |
| Detector R (no tuning)                |      292   |            12.7  |           603 |                5.97 |           9.24 |          2.66  |         12 |              nan |              nan   |
| Static (llm)                          |      170   |            15    |           350 |                3.23 |           6.67 |          3.47  |          0 |              nan |              nan   |
| Library (llm)                         |      195   |            13.1  |           402 |                3.96 |           6.53 |          0.297 |          0 |              nan |              nan   |
| Library, true condition (llm)         |      195   |            13.3  |           403 |                3.95 |           6.46 |          0.291 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      193   |            14.1  |           398 |                3.98 |           6.45 |          0.321 |          0 |              nan |              nan   |
| Library + online update (llm)         |      195   |            13.1  |           402 |                3.96 |           6.53 |          0.297 |        nan |                1 |               11.4 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.73 |                     12.8 |                              12.7 |                 7.54 |
