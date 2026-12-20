# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.99 |              nan |           nan |                 nan |           5.99 |          2.72  |          0 |              nan |                nan |
| Library (gwo)                         |       7.14 |              nan |           nan |                 nan |           7.14 |          2.86  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       8.38 |              nan |           nan |                 nan |           8.38 |          4.68  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       7.31 |              nan |           nan |                 nan |           7.31 |          3.45  |         11 |              nan |                nan |
| Static (bo)                           |       5.72 |              nan |           nan |                 nan |           5.72 |          1.9   |          0 |              nan |                nan |
| Library (bo)                          |       7.7  |              nan |           nan |                 nan |           7.7  |         44.8   |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.69 |              nan |           nan |                 nan |           7.69 |        119     |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       8.96 |              nan |           nan |                 nan |           8.96 |         81.2   |         11 |              nan |                nan |
| Library + online update (gwo)         |       7.35 |              nan |           nan |                 nan |           7.35 |          2.85  |        nan |                1 |                nan |
| Library + online update (bo)          |      13.6  |              nan |           nan |                 nan |          13.6  |         55.7   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.36 |              nan |           nan |                 nan |           5.36 |          2.04  |          0 |              nan |                nan |
| Library (llm)                         |       7.33 |              nan |           nan |                 nan |           7.33 |          2.38  |         21 |              nan |                nan |
| Library, true condition (llm)         |       8.23 |              nan |           nan |                 nan |           8.23 |          4.65  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.51 |              nan |           nan |                 nan |           7.51 |          2.93  |         11 |              nan |                nan |
| Library + online update (llm)         |       5.79 |              nan |           nan |                 nan |           5.79 |          1.94  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
