# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |               2.24 |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |             nan    |
| Static (llm)                          |       2.56 |             8.08 |          2.19 |                1.55 |           1.51 |          3.04  |          0 |              nan |             nan    |
| Library (llm)                         |       2.07 |             6.17 |          1.19 |                1.49 |           1.4  |          0.395 |          4 |              nan |             nan    |
| Library, true condition (llm)         |       2.04 |             6.15 |          1.21 |                1.49 |           1.36 |          0.399 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      26.2  |            67.2  |         74.8  |                1.51 |           3.87 |         51.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |       2    |             5.75 |          1.2  |                1.49 |           1.42 |          0.275 |        nan |                2 |               1.22 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             1.04 |                     2.24 |                              1.32 |                0.745 |
