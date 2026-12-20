# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.71 |              nan |           nan |                 nan |           2.71 |          2.7   |          0 |              nan |                nan |
| Library (gwo)                         |       2.73 |              nan |           nan |                 nan |           2.73 |         11     |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3.09 |              nan |           nan |                 nan |           3.09 |          9.7   |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       3.37 |              nan |           nan |                 nan |           3.37 |         18     |          5 |              nan |                nan |
| Static (bo)                           |       2.81 |              nan |           nan |                 nan |           2.81 |         31.6   |          0 |              nan |                nan |
| Library (bo)                          |       3.29 |              nan |           nan |                 nan |           3.29 |         40.5   |          5 |              nan |                nan |
| Library, true condition (bo)          |       3.14 |              nan |           nan |                 nan |           3.14 |         19.9   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       3.54 |              nan |           nan |                 nan |           3.54 |         89.9   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.73 |              nan |           nan |                 nan |           2.73 |         11     |        nan |                0 |                nan |
| Library + online update (bo)          |       3.29 |              nan |           nan |                 nan |           3.29 |         40.5   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.66 |              nan |           nan |                 nan |           2.66 |          3.65  |          0 |              nan |                nan |
| Library (llm)                         |       2.87 |              nan |           nan |                 nan |           2.87 |         17.5   |          5 |              nan |                nan |
| Library, true condition (llm)         |       3.24 |              nan |           nan |                 nan |           3.24 |          8.75  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       4.88 |              nan |           nan |                 nan |           4.88 |         57.4   |          5 |              nan |                nan |
| Library + online update (llm)         |       2.87 |              nan |           nan |                 nan |           2.87 |         17.5   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
