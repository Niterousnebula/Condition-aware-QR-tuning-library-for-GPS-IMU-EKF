# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.67 |              nan |           nan |                 nan |           2.67 |          1.11  |          0 |              nan |                nan |
| Library (gwo)                         |       4.13 |              nan |           nan |                 nan |           4.13 |         79.1   |          5 |              nan |                nan |
| Library, true condition (gwo)         |       4.46 |              nan |           nan |                 nan |           4.46 |         87.9   |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       4.17 |              nan |           nan |                 nan |           4.17 |         82.2   |          5 |              nan |                nan |
| Static (bo)                           |       2.72 |              nan |           nan |                 nan |           2.72 |         17.4   |          0 |              nan |                nan |
| Library (bo)                          |       5.03 |              nan |           nan |                 nan |           5.03 |         23.2   |          5 |              nan |                nan |
| Library, true condition (bo)          |       6.7  |              nan |           nan |                 nan |           6.7  |         26.6   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       5.1  |              nan |           nan |                 nan |           5.1  |         24.2   |          5 |              nan |                nan |
| Library + online update (gwo)         |       4.13 |              nan |           nan |                 nan |           4.13 |         79.1   |        nan |                0 |                nan |
| Library + online update (bo)          |       5.03 |              nan |           nan |                 nan |           5.03 |         23.2   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.59 |              nan |           nan |                 nan |           2.59 |          0.755 |          0 |              nan |                nan |
| Library (llm)                         |       2.76 |              nan |           nan |                 nan |           2.76 |          1.1   |          5 |              nan |                nan |
| Library, true condition (llm)         |       2.94 |              nan |           nan |                 nan |           2.94 |          1.07  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       2.86 |              nan |           nan |                 nan |           2.86 |          1.26  |          5 |              nan |                nan |
| Library + online update (llm)         |       2.76 |              nan |           nan |                 nan |           2.76 |          1.1   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
