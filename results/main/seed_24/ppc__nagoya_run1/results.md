# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.07 |              nan |           nan |                 nan |           5.07 |          1.3   |          0 |              nan |                nan |
| Library (gwo)                         |       6.42 |              nan |           nan |                 nan |           6.42 |          1.8   |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.38 |              nan |           nan |                 nan |           7.38 |          3.81  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       6.45 |              nan |           nan |                 nan |           6.45 |          2.26  |         11 |              nan |                nan |
| Static (bo)                           |       5.6  |              nan |           nan |                 nan |           5.6  |         71.6   |          0 |              nan |                nan |
| Library (bo)                          |       6.93 |              nan |           nan |                 nan |           6.93 |         17.7   |         21 |              nan |                nan |
| Library, true condition (bo)          |       8.31 |              nan |           nan |                 nan |           8.31 |         37.9   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       7.09 |              nan |           nan |                 nan |           7.09 |         30.5   |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.16 |              nan |           nan |                 nan |           6.16 |          1.75  |        nan |                1 |                nan |
| Library + online update (bo)          |       5.48 |              nan |           nan |                 nan |           5.48 |         14     |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       6.02 |              nan |           nan |                 nan |           6.02 |          1.56  |          0 |              nan |                nan |
| Library (llm)                         |       6.99 |              nan |           nan |                 nan |           6.99 |          4.59  |         21 |              nan |                nan |
| Library, true condition (llm)         |       7.2  |              nan |           nan |                 nan |           7.2  |          8.87  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.34 |              nan |           nan |                 nan |           7.34 |          6.4   |         11 |              nan |                nan |
| Library + online update (llm)         |       6.58 |              nan |           nan |                 nan |           6.58 |          8.08  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
