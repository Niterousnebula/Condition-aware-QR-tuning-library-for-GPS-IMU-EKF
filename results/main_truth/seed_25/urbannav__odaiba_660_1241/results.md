# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.69 |              nan |           nan |                 nan |           2.69 |          1.55  |          0 |              nan |                nan |
| Library (gwo)                         |       2.64 |              nan |           nan |                 nan |           2.64 |          3.81  |          5 |              nan |                nan |
| Library, true condition (gwo)         |       2.95 |              nan |           nan |                 nan |           2.95 |          3.96  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       2.96 |              nan |           nan |                 nan |           2.96 |          4.56  |          5 |              nan |                nan |
| Static (bo)                           |       2.89 |              nan |           nan |                 nan |           2.89 |         29.6   |          0 |              nan |                nan |
| Library (bo)                          |       4.95 |              nan |           nan |                 nan |           4.95 |         21.9   |          5 |              nan |                nan |
| Library, true condition (bo)          |       6.46 |              nan |           nan |                 nan |           6.46 |         24.8   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       5    |              nan |           nan |                 nan |           5    |         24.8   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.64 |              nan |           nan |                 nan |           2.64 |          3.81  |        nan |                0 |                nan |
| Library + online update (bo)          |       4.95 |              nan |           nan |                 nan |           4.95 |         21.9   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.93 |              nan |           nan |                 nan |           2.93 |          1.57  |          0 |              nan |                nan |
| Library (llm)                         |       2.88 |              nan |           nan |                 nan |           2.88 |          0.938 |          5 |              nan |                nan |
| Library, true condition (llm)         |       3.11 |              nan |           nan |                 nan |           3.11 |          0.783 |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       3.06 |              nan |           nan |                 nan |           3.06 |          1.06  |          5 |              nan |                nan |
| Library + online update (llm)         |       2.88 |              nan |           nan |                 nan |           2.88 |          0.938 |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
