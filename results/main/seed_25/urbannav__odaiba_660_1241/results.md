# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.73 |              nan |           nan |                 nan |           2.73 |          2.77  |          0 |              nan |                nan |
| Library (gwo)                         |       3.6  |              nan |           nan |                 nan |           3.6  |         29.9   |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3.01 |              nan |           nan |                 nan |           3.01 |          7.36  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       3.18 |              nan |           nan |                 nan |           3.18 |         22.7   |          5 |              nan |                nan |
| Static (bo)                           |       2.82 |              nan |           nan |                 nan |           2.82 |        377     |          0 |              nan |                nan |
| Library (bo)                          |       3.21 |              nan |           nan |                 nan |           3.21 |         29.9   |          5 |              nan |                nan |
| Library, true condition (bo)          |       3.24 |              nan |           nan |                 nan |           3.24 |         12.7   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       3.84 |              nan |           nan |                 nan |           3.84 |         78.1   |          5 |              nan |                nan |
| Library + online update (gwo)         |       3.6  |              nan |           nan |                 nan |           3.6  |         29.9   |        nan |                0 |                nan |
| Library + online update (bo)          |       3.21 |              nan |           nan |                 nan |           3.21 |         29.9   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       3.18 |              nan |           nan |                 nan |           3.18 |          2.38  |          0 |              nan |                nan |
| Library (llm)                         |       3.04 |              nan |           nan |                 nan |           3.04 |         16.3   |          5 |              nan |                nan |
| Library, true condition (llm)         |       3.02 |              nan |           nan |                 nan |           3.02 |         14.6   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       3.18 |              nan |           nan |                 nan |           3.18 |         24.7   |          5 |              nan |                nan |
| Library + online update (llm)         |       3.04 |              nan |           nan |                 nan |           3.04 |         16.3   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
