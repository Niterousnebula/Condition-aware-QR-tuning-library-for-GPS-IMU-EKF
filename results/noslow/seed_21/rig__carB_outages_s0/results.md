# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.39 |            19.2  |         nan   |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |            11.3  |         185   |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |            15    |         193   |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |      78.6  |            27.7  |         238   |                5.08 |           6.87 |         52.9   |          0 |              nan |             nan    |
| Library (llm)                         |      51.5  |             9.94 |         156   |                3.22 |           7    |          0.895 |          4 |              nan |             nan    |
| Library, true condition (llm)         |      64.7  |            10.2  |         197   |                3.28 |           6.9  |          1     |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      20    |            14.4  |          57.2 |                3.22 |           6.49 |          2.45  |          4 |              nan |             nan    |
| Library + online update (llm)         |      45.4  |            12.6  |         137   |                3.22 |           7.15 |          0.708 |        nan |                2 |               6.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
