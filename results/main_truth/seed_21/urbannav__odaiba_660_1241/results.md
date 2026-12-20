# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.72 |              nan |           nan |                 nan |           2.72 |          0.744 |          0 |              nan |                nan |
| Library (gwo)                         |       2.63 |              nan |           nan |                 nan |           2.63 |          6.58  |          5 |              nan |                nan |
| Library, true condition (gwo)         |       2.98 |              nan |           nan |                 nan |           2.98 |          6.9   |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       3.15 |              nan |           nan |                 nan |           3.15 |          8.39  |          5 |              nan |                nan |
| Static (bo)                           |       2.69 |              nan |           nan |                 nan |           2.69 |          7.42  |          0 |              nan |                nan |
| Library (bo)                          |       5.54 |              nan |           nan |                 nan |           5.54 |         25.1   |          5 |              nan |                nan |
| Library, true condition (bo)          |       7.74 |              nan |           nan |                 nan |           7.74 |         28.7   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       5.63 |              nan |           nan |                 nan |           5.63 |         26.2   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.63 |              nan |           nan |                 nan |           2.63 |          6.58  |        nan |                0 |                nan |
| Library + online update (bo)          |       5.54 |              nan |           nan |                 nan |           5.54 |         25.1   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.75 |              nan |           nan |                 nan |           2.75 |         21.3   |          0 |              nan |                nan |
| Library (llm)                         |       2.66 |              nan |           nan |                 nan |           2.66 |          5.25  |          5 |              nan |                nan |
| Library, true condition (llm)         |       3    |              nan |           nan |                 nan |           3    |          5.49  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       3.06 |              nan |           nan |                 nan |           3.06 |          6.82  |          5 |              nan |                nan |
| Library + online update (llm)         |       2.66 |              nan |           nan |                 nan |           2.66 |          5.25  |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
