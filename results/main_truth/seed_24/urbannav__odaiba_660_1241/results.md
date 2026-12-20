# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.73 |              nan |           nan |                 nan |           2.73 |          1.67  |          0 |              nan |                nan |
| Library (gwo)                         |       3.22 |              nan |           nan |                 nan |           3.22 |         24.1   |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3.24 |              nan |           nan |                 nan |           3.24 |         27     |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       3.21 |              nan |           nan |                 nan |           3.21 |         24.7   |          5 |              nan |                nan |
| Static (bo)                           |       2.8  |              nan |           nan |                 nan |           2.8  |          6.08  |          0 |              nan |                nan |
| Library (bo)                          |       6.68 |              nan |           nan |                 nan |           6.68 |          8.13  |          5 |              nan |                nan |
| Library, true condition (bo)          |       9.22 |              nan |           nan |                 nan |           9.22 |          9.06  |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       6.8  |              nan |           nan |                 nan |           6.8  |          8.41  |          5 |              nan |                nan |
| Library + online update (gwo)         |       3.22 |              nan |           nan |                 nan |           3.22 |         24.1   |        nan |                0 |                nan |
| Library + online update (bo)          |       6.68 |              nan |           nan |                 nan |           6.68 |          8.13  |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.79 |              nan |           nan |                 nan |           2.79 |          3.95  |          0 |              nan |                nan |
| Library (llm)                         |       7    |              nan |           nan |                 nan |           7    |         35.3   |          5 |              nan |                nan |
| Library, true condition (llm)         |      10.6  |              nan |           nan |                 nan |          10.6  |         39.1   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.39 |              nan |           nan |                 nan |           7.39 |         36.3   |          5 |              nan |                nan |
| Library + online update (llm)         |       7    |              nan |           nan |                 nan |           7    |         35.3   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
