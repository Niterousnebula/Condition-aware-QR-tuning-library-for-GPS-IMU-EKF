# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.5  |            16.2  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |         11.7   |          0 |              nan |               2.48 |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |          0.441 |         54 |              nan |             nan    |
| Static (llm)                          |       2.68 |             8.91 |          1.41 |                1.48 |           1.49 |          8.19  |          0 |              nan |             nan    |
| Library (llm)                         |       1.85 |             4.9  |          2.19 |                1.49 |           1.32 |          0.178 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.85 |             4.93 |          2.13 |                1.49 |           1.33 |          0.181 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.64 |            10.9  |          6.35 |                1.5  |           1.81 |         18.9   |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.9  |             5.19 |          2.12 |                1.49 |           1.34 |          0.115 |        nan |                2 |               3.86 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.48 |                              1.52 |                0.751 |
