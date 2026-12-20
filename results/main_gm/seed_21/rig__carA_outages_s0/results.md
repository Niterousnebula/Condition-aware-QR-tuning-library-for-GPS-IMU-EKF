# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       58.3 |            13.6  |         171   |                2.93 |           4.82 |          1.14  |          0 |              nan |             nan    |
| Library (gwo)                         |       70.1 |            12.7  |         206   |                3.05 |           4.88 |          0.527 |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       63.3 |            12.1  |         186   |                3.02 |           4.97 |          0.475 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       65.4 |            13.4  |         192   |                3.03 |           4.84 |          0.612 |          2 |              nan |             nan    |
| Static (bo)                           |       85.4 |            13.6  |         251   |                3    |           4.83 |          6.64  |          0 |              nan |             nan    |
| Library (bo)                          |       52.6 |            18.4  |         152   |                3.13 |           9.76 |         55.9   |          2 |              nan |             nan    |
| Library, true condition (bo)          |       64.5 |            21.1  |         187   |                2.98 |           9.82 |         54.5   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       45.2 |             9.41 |         132   |                2.97 |           5.33 |        213     |          2 |              nan |             nan    |
| Library + online update (gwo)         |       69.7 |            12.6  |         204   |                3.05 |           4.89 |          0.538 |        nan |                2 |               7.49 |
| Library + online update (bo)          |       67   |            18.4  |         195   |                3.17 |           9.89 |         55.7   |        nan |                2 |               7.1  |
| Raw GPS                               |      131   |            14.7  |         385   |                3.93 |           4.28 |        nan     |        nan |              nan |               7.95 |
| Baseline THETA0                       |      182   |            13.3  |         537   |                4.69 |           7.03 |          2.91  |          0 |              nan |               9.22 |
| Sage-Husa (adaptive R)                |      182   |            22.2  |         526   |               68.6  |          30.5  |          0.336 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      182   |            13.3  |         537   |                4.69 |           7.02 |          2.9   |          4 |              nan |             nan    |
| Static (llm)                          |       21.5 |            12.4  |          59.7 |                3.01 |           6.71 |         42     |          0 |              nan |             nan    |
| Library (llm)                         |       45.4 |            14.8  |         132   |                2.95 |           6.78 |          6.63  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       87.5 |            12.8  |         257   |                3.05 |           6.79 |          6.22  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       62.9 |            14.5  |         184   |                2.97 |           4.61 |         16.6   |          2 |              nan |             nan    |
| Library + online update (llm)         |       51.4 |            14.8  |         150   |                2.96 |           6.78 |          6.61  |        nan |                2 |               7.14 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.84 |                     9.22 |                              8.74 |                   10 |
