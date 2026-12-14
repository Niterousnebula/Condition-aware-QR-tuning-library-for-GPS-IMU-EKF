# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.5  |            16.2  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |         11.7   |          0 |              nan |               2.48 |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |          0.441 |         54 |              nan |             nan    |
| Static (llm)                          |       2.52 |             8.27 |          1.37 |                1.51 |           1.44 |          3.48  |          0 |              nan |             nan    |
| Library (llm)                         |       2.09 |             5.63 |          3.42 |                1.49 |           1.32 |          0.354 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       2.09 |             5.61 |          3.42 |                1.49 |           1.32 |          0.363 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       4.56 |            14.4  |          1.59 |                1.5  |           2.92 |        175     |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.13 |             5.77 |          3.45 |                1.49 |           1.33 |          0.244 |        nan |                2 |               2.99 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              1.1 |                     2.48 |                              1.52 |                0.751 |
