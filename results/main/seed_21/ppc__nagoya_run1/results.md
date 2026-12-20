# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.15 |              nan |           nan |                 nan |           5.15 |          1.93  |          0 |              nan |                nan |
| Library (gwo)                         |       6.92 |              nan |           nan |                 nan |           6.92 |          1.47  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.91 |              nan |           nan |                 nan |           7.91 |          2.45  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       6.82 |              nan |           nan |                 nan |           6.82 |          1.73  |         11 |              nan |                nan |
| Static (bo)                           |       5.43 |              nan |           nan |                 nan |           5.43 |         22.4   |          0 |              nan |                nan |
| Library (bo)                          |       6.75 |              nan |           nan |                 nan |           6.75 |         17     |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.8  |              nan |           nan |                 nan |           7.8  |         37.2   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       6.83 |              nan |           nan |                 nan |           6.83 |         28.2   |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.29 |              nan |           nan |                 nan |           6.29 |          1.41  |        nan |                1 |                nan |
| Library + online update (bo)          |       5.51 |              nan |           nan |                 nan |           5.51 |         18.7   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.89 |              nan |           nan |                 nan |           5.89 |          1.09  |          0 |              nan |                nan |
| Library (llm)                         |       7.57 |              nan |           nan |                 nan |           7.57 |          1.87  |         21 |              nan |                nan |
| Library, true condition (llm)         |       8.17 |              nan |           nan |                 nan |           8.17 |          3.58  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.66 |              nan |           nan |                 nan |           7.66 |          2.27  |         11 |              nan |                nan |
| Library + online update (llm)         |       7.6  |              nan |           nan |                 nan |           7.6  |          2.76  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
