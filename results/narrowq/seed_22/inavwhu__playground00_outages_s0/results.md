# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |               2.24 |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |             nan    |
| Static (llm)                          |       2.54 |             8.23 |          1.39 |                1.45 |           1.49 |          0.367 |          0 |              nan |             nan    |
| Library (llm)                         |       2.12 |             6.13 |          2.23 |                1.49 |           1.41 |          0.358 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       2.09 |             6.13 |          2.17 |                1.49 |           1.37 |          0.361 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      24.4  |            63.6  |         67.6  |                1.51 |           5.03 |         32.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |       2.03 |             5.62 |          2.2  |                1.49 |           1.43 |          0.237 |        nan |                2 |               1.17 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
