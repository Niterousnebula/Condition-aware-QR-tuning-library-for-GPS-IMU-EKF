# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.3  |            15.5  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |         11.9   |          0 |              nan |               1.93 |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |          0.696 |         58 |              nan |             nan    |
| Static (llm)                          |       2.19 |             6.38 |          1.74 |                1.54 |           1.5  |          2.31  |          0 |              nan |             nan    |
| Library (llm)                         |       2    |             5.2  |          3.22 |                1.49 |           1.33 |          0.37  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       1.97 |             5.01 |          3.23 |                1.49 |           1.32 |          0.374 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      41.9  |           125    |         82.1  |                1.51 |          18.9  |        190     |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.8  |             3.97 |          3.21 |                1.49 |           1.32 |          0.239 |        nan |                2 |               1.59 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |            0.965 |                     1.93 |                               1.6 |                 0.75 |
