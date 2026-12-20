# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.73 |              nan |           nan |                 nan |           2.73 |          0.719 |          0 |              nan |                nan |
| Library (gwo)                         |       2.9  |              nan |           nan |                 nan |           2.9  |          0.449 |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3    |              nan |           nan |                 nan |           3    |          0.47  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       2.98 |              nan |           nan |                 nan |           2.98 |          0.521 |          5 |              nan |                nan |
| Static (bo)                           |       2.79 |              nan |           nan |                 nan |           2.79 |         59.3   |          0 |              nan |                nan |
| Library (bo)                          |       3.27 |              nan |           nan |                 nan |           3.27 |         35.2   |          5 |              nan |                nan |
| Library, true condition (bo)          |       3.15 |              nan |           nan |                 nan |           3.15 |         14.2   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       4.11 |              nan |           nan |                 nan |           4.11 |         90.8   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.9  |              nan |           nan |                 nan |           2.9  |          0.449 |        nan |                0 |                nan |
| Library + online update (bo)          |       3.27 |              nan |           nan |                 nan |           3.27 |         35.2   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.8  |              nan |           nan |                 nan |           2.8  |          2.49  |          0 |              nan |                nan |
| Library (llm)                         |       4.25 |              nan |           nan |                 nan |           4.25 |         68.6   |          5 |              nan |                nan |
| Library, true condition (llm)         |       4.25 |              nan |           nan |                 nan |           4.25 |         77     |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       4.36 |              nan |           nan |                 nan |           4.36 |         71.5   |          5 |              nan |                nan |
| Library + online update (llm)         |       4.25 |              nan |           nan |                 nan |           4.25 |         68.6   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
