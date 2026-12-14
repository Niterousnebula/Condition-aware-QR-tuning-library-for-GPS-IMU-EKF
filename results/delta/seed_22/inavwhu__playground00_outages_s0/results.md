# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |              4.69  |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |              2.24  |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |            nan     |
| Static (llm)                          |       2.91 |             8.96 |          2.31 |                1.47 |           1.84 |         13.9   |          0 |              nan |            nan     |
| Library (llm)                         |       2.5  |             5.87 |          5.71 |                1.48 |           1.45 |          0.232 |          4 |              nan |            nan     |
| Library, true condition (llm)         |       2.36 |             5.64 |          5.26 |                1.48 |           1.37 |          0.223 |          2 |              nan |            nan     |
| Library, no plausibility filter (llm) |      11.9  |            45.5  |          8.27 |                1.64 |           2.03 |         33.6   |          4 |              nan |            nan     |
| Library + online update (llm)         |       2.5  |             5.9  |          5.68 |                1.48 |           1.44 |          0.175 |        nan |                2 |              0.818 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
