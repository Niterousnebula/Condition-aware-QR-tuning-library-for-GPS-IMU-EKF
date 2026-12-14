# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.5  |            16.2  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |        11.7    |          0 |              nan |               2.48 |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |         0.441  |         54 |              nan |             nan    |
| Static (llm)                          |       2.65 |             8.74 |          1.42 |                1.49 |           1.5  |         7.65   |          0 |              nan |             nan    |
| Library (llm)                         |       1.94 |             5.44 |          2.24 |                1.48 |           1.31 |         0.15   |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.97 |             5.6  |          2.21 |                1.48 |           1.32 |         0.153  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.86 |            12.1  |          6.15 |                1.49 |           1.82 |        13.6    |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.97 |             5.52 |          2.19 |                1.48 |           1.34 |         0.0839 |        nan |                2 |               4.08 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.48 |                              1.52 |                0.751 |
