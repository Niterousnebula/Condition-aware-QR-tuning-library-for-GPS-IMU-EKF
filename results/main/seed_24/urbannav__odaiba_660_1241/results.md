# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.71 |              nan |           nan |                 nan |           2.71 |          1.43  |          0 |              nan |                nan |
| Library (gwo)                         |       2.73 |              nan |           nan |                 nan |           2.73 |          4.63  |          5 |              nan |                nan |
| Library, true condition (gwo)         |       2.95 |              nan |           nan |                 nan |           2.95 |          4.45  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       2.98 |              nan |           nan |                 nan |           2.98 |          5.28  |          5 |              nan |                nan |
| Static (bo)                           |       2.77 |              nan |           nan |                 nan |           2.77 |         27.5   |          0 |              nan |                nan |
| Library (bo)                          |       3.45 |              nan |           nan |                 nan |           3.45 |         31.7   |          5 |              nan |                nan |
| Library, true condition (bo)          |       3.18 |              nan |           nan |                 nan |           3.18 |         12.2   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       3.98 |              nan |           nan |                 nan |           3.98 |         77.7   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.73 |              nan |           nan |                 nan |           2.73 |          4.63  |        nan |                0 |                nan |
| Library + online update (bo)          |       3.45 |              nan |           nan |                 nan |           3.45 |         31.7   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.7  |              nan |           nan |                 nan |           2.7  |          2.16  |          0 |              nan |                nan |
| Library (llm)                         |       2.8  |              nan |           nan |                 nan |           2.8  |          5.36  |          5 |              nan |                nan |
| Library, true condition (llm)         |       2.77 |              nan |           nan |                 nan |           2.77 |          5.65  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       2.82 |              nan |           nan |                 nan |           2.82 |          5.47  |          5 |              nan |                nan |
| Library + online update (llm)         |       2.8  |              nan |           nan |                 nan |           2.8  |          5.36  |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
