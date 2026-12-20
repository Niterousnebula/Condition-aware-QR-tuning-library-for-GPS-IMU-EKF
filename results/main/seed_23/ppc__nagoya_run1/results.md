# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       4.79 |              nan |           nan |                 nan |           4.79 |          2.21  |          0 |              nan |                nan |
| Library (gwo)                         |       6.91 |              nan |           nan |                 nan |           6.91 |          2.84  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.71 |              nan |           nan |                 nan |           7.71 |          4.85  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       6.88 |              nan |           nan |                 nan |           6.88 |          3.39  |         11 |              nan |                nan |
| Static (bo)                           |       5.76 |              nan |           nan |                 nan |           5.76 |         12.5   |          0 |              nan |                nan |
| Library (bo)                          |       6.85 |              nan |           nan |                 nan |           6.85 |          1.42  |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.8  |              nan |           nan |                 nan |           7.8  |          2.9   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       6.82 |              nan |           nan |                 nan |           6.82 |          1.78  |         11 |              nan |                nan |
| Library + online update (gwo)         |       7.03 |              nan |           nan |                 nan |           7.03 |          3.37  |        nan |                1 |                nan |
| Library + online update (bo)          |       6.01 |              nan |           nan |                 nan |           6.01 |          1.78  |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       6.02 |              nan |           nan |                 nan |           6.02 |          1.75  |          0 |              nan |                nan |
| Library (llm)                         |       8.09 |              nan |           nan |                 nan |           8.09 |          4.14  |         21 |              nan |                nan |
| Library, true condition (llm)         |       7.65 |              nan |           nan |                 nan |           7.65 |          8.48  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       8.38 |              nan |           nan |                 nan |           8.38 |          5.34  |         11 |              nan |                nan |
| Library + online update (llm)         |       7.86 |              nan |           nan |                 nan |           7.86 |          5.67  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
