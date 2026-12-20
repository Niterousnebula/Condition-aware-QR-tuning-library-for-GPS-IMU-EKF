# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.71 |              nan |           nan |                 nan |           5.71 |          2.77  |          0 |              nan |                nan |
| Library (gwo)                         |       7.16 |              nan |           nan |                 nan |           7.16 |          1.15  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.84 |              nan |           nan |                 nan |           7.84 |          1.51  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       7.13 |              nan |           nan |                 nan |           7.13 |          1.24  |         11 |              nan |                nan |
| Static (bo)                           |       6.93 |              nan |           nan |                 nan |           6.93 |         12     |          0 |              nan |                nan |
| Library (bo)                          |       8.43 |              nan |           nan |                 nan |           8.43 |         55.6   |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.52 |              nan |           nan |                 nan |           7.52 |        152     |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       9.91 |              nan |           nan |                 nan |           9.91 |         93.1   |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.9  |              nan |           nan |                 nan |           6.9  |          1.1   |        nan |                1 |                nan |
| Library + online update (bo)          |      14.8  |              nan |           nan |                 nan |          14.8  |         72.3   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.7  |              nan |           nan |                 nan |           5.7  |          3.53  |          0 |              nan |                nan |
| Library (llm)                         |       7.5  |              nan |           nan |                 nan |           7.5  |          7.59  |         21 |              nan |                nan |
| Library, true condition (llm)         |       7.2  |              nan |           nan |                 nan |           7.2  |         15.1   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       8.02 |              nan |           nan |                 nan |           8.02 |         11.5   |         11 |              nan |                nan |
| Library + online update (llm)         |       5.78 |              nan |           nan |                 nan |           5.78 |          5.61  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
