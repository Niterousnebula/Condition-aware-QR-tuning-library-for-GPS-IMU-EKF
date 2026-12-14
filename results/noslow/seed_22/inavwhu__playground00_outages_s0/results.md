# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |               2.24 |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |             nan    |
| Static (llm)                          |       2.55 |             7.69 |          2.3  |                1.68 |           1.64 |          2.85  |          0 |              nan |             nan    |
| Library (llm)                         |       2.08 |             6.16 |          1.43 |                1.49 |           1.41 |          0.387 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       2.05 |             6.13 |          1.4  |                1.49 |           1.36 |          0.391 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      25.3  |            65.7  |         70.3  |                1.51 |           5.7  |         44.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.99 |             5.62 |          1.41 |                1.49 |           1.43 |          0.266 |        nan |                2 |               1.12 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
