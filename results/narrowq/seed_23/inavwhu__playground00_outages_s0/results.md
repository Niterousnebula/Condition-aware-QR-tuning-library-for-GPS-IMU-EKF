# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.3  |            15.5  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |         11.9   |          0 |              nan |               1.93 |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |          0.696 |         58 |              nan |             nan    |
| Static (llm)                          |       2.44 |             7.82 |          1.74 |                1.5  |           1.43 |          5.86  |          0 |              nan |             nan    |
| Library (llm)                         |       1.81 |             4.93 |          1.37 |                1.48 |           1.35 |          0.265 |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.8  |             4.88 |          1.36 |                1.48 |           1.33 |          0.269 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       8.27 |            31.8  |          3.36 |                1.47 |           1.62 |          9.4   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.64 |             3.97 |          1.43 |                1.48 |           1.32 |          0.137 |        nan |                2 |               1.68 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.965 |                     1.93 |                               1.6 |                 0.75 |
