# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.71 |              nan |           nan |                 nan |           2.71 |          0.921 |          0 |              nan |                nan |
| Library (gwo)                         |       2.91 |              nan |           nan |                 nan |           2.91 |          0.427 |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3.04 |              nan |           nan |                 nan |           3.04 |          0.37  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       2.97 |              nan |           nan |                 nan |           2.97 |          0.456 |          5 |              nan |                nan |
| Static (bo)                           |       2.77 |              nan |           nan |                 nan |           2.77 |         24.2   |          0 |              nan |                nan |
| Library (bo)                          |       4.58 |              nan |           nan |                 nan |           4.58 |         56.2   |          5 |              nan |                nan |
| Library, true condition (bo)          |       5.69 |              nan |           nan |                 nan |           5.69 |         63.2   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       4.63 |              nan |           nan |                 nan |           4.63 |         57.7   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.91 |              nan |           nan |                 nan |           2.91 |          0.427 |        nan |                0 |                nan |
| Library + online update (bo)          |       4.58 |              nan |           nan |                 nan |           4.58 |         56.2   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.76 |              nan |           nan |                 nan |           2.76 |          2.48  |          0 |              nan |                nan |
| Library (llm)                         |       5.08 |              nan |           nan |                 nan |           5.08 |         71.7   |          5 |              nan |                nan |
| Library, true condition (llm)         |       5.76 |              nan |           nan |                 nan |           5.76 |         81.4   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       5.29 |              nan |           nan |                 nan |           5.29 |         75     |          5 |              nan |                nan |
| Library + online update (llm)         |       5.08 |              nan |           nan |                 nan |           5.08 |         71.7   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
