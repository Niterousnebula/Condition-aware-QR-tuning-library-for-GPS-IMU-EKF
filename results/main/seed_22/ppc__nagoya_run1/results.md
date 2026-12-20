# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.97 |              nan |           nan |                 nan |           5.97 |         26.1   |          0 |              nan |                nan |
| Library (gwo)                         |       7.46 |              nan |           nan |                 nan |           7.46 |          2.09  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       8.02 |              nan |           nan |                 nan |           8.02 |          2.93  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       7.38 |              nan |           nan |                 nan |           7.38 |          2.38  |         11 |              nan |                nan |
| Static (bo)                           |       6    |              nan |           nan |                 nan |           6    |          0.849 |          0 |              nan |                nan |
| Library (bo)                          |       6.71 |              nan |           nan |                 nan |           6.71 |         16.4   |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.48 |              nan |           nan |                 nan |           7.48 |         32.2   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       7.04 |              nan |           nan |                 nan |           7.04 |         28     |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.72 |              nan |           nan |                 nan |           6.72 |          1.86  |        nan |                1 |                nan |
| Library + online update (bo)          |       6.25 |              nan |           nan |                 nan |           6.25 |         16.9   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.4  |              nan |           nan |                 nan |           5.4  |          1.85  |          0 |              nan |                nan |
| Library (llm)                         |       6.99 |              nan |           nan |                 nan |           6.99 |          4.31  |         21 |              nan |                nan |
| Library, true condition (llm)         |       6.81 |              nan |           nan |                 nan |           6.81 |          5.97  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.21 |              nan |           nan |                 nan |           7.21 |          5.51  |         11 |              nan |                nan |
| Library + online update (llm)         |       6.68 |              nan |           nan |                 nan |           6.68 |          7.14  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
