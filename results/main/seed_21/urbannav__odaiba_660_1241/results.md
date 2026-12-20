# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       2.75 |              nan |           nan |                 nan |           2.75 |          0.508 |          0 |              nan |                nan |
| Library (gwo)                         |       2.95 |              nan |           nan |                 nan |           2.95 |         11.7   |          5 |              nan |                nan |
| Library, true condition (gwo)         |       3.04 |              nan |           nan |                 nan |           3.04 |          8.75  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       3.25 |              nan |           nan |                 nan |           3.25 |         14.3   |          5 |              nan |                nan |
| Static (bo)                           |       2.87 |              nan |           nan |                 nan |           2.87 |        113     |          0 |              nan |                nan |
| Library (bo)                          |       3.74 |              nan |           nan |                 nan |           3.74 |         36.6   |          5 |              nan |                nan |
| Library, true condition (bo)          |       3.26 |              nan |           nan |                 nan |           3.26 |          9.56  |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       3.89 |              nan |           nan |                 nan |           3.89 |         90.5   |          5 |              nan |                nan |
| Library + online update (gwo)         |       2.95 |              nan |           nan |                 nan |           2.95 |         11.7   |        nan |                0 |                nan |
| Library + online update (bo)          |       3.74 |              nan |           nan |                 nan |           3.74 |         36.6   |        nan |                0 |                nan |
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.75 |              nan |           nan |                 nan |           2.75 |         15.7   |          0 |              nan |                nan |
| Library (llm)                         |       2.69 |              nan |           nan |                 nan |           2.69 |          7.67  |          5 |              nan |                nan |
| Library, true condition (llm)         |       3.07 |              nan |           nan |                 nan |           3.07 |          7.39  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       3.22 |              nan |           nan |                 nan |           3.22 |         11.4   |          5 |              nan |                nan |
| Library + online update (llm)         |       2.69 |              nan |           nan |                 nan |           2.69 |          7.67  |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
