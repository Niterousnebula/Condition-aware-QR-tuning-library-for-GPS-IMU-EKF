# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.9  |              nan |           nan |                 nan |           2.9  |          6.23  |          0 |              nan |                nan |
| Library (llm)                         |       4.46 |              nan |           nan |                 nan |           4.46 |         98.1   |          5 |              nan |                nan |
| Library, true condition (llm)         |       4.12 |              nan |           nan |                 nan |           4.12 |         97.4   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       4.33 |              nan |           nan |                 nan |           4.33 |         98     |          5 |              nan |                nan |
| Library + online update (llm)         |       4.46 |              nan |           nan |                 nan |           4.46 |         98.1   |        nan |                0 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.73 |                      nan |                               nan |                 7.73 |
