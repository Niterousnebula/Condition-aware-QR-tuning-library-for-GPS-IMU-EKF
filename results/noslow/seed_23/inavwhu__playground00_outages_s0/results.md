# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.3  |            15.5  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |         11.9   |          0 |              nan |               1.93 |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |          0.696 |         58 |              nan |             nan    |
| Static (llm)                          |       2.45 |             7.92 |          1.76 |                1.52 |           1.42 |          2.95  |          0 |              nan |             nan    |
| Library (llm)                         |       1.66 |             3.91 |          1.58 |                1.49 |           1.35 |          0.278 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.65 |             3.94 |          1.56 |                1.49 |           1.34 |          0.282 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       7.06 |            27.1  |          1.91 |                1.5  |           1.53 |         12.8   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.57 |             3.33 |          1.74 |                1.48 |           1.33 |          0.15  |        nan |                2 |               1.47 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.965 |                     1.93 |                               1.6 |                 0.75 |
