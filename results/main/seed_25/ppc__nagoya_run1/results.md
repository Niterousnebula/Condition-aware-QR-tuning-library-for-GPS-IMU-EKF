# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       5.1  |              nan |           nan |                 nan |           5.1  |          1.12  |          0 |              nan |                nan |
| Library (gwo)                         |       7.1  |              nan |           nan |                 nan |           7.1  |          1.53  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.61 |              nan |           nan |                 nan |           7.61 |          2.15  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       6.97 |              nan |           nan |                 nan |           6.97 |          1.74  |         11 |              nan |                nan |
| Static (bo)                           |       5.24 |              nan |           nan |                 nan |           5.24 |          4.48  |          0 |              nan |                nan |
| Library (bo)                          |       7.47 |              nan |           nan |                 nan |           7.47 |         21.6   |         21 |              nan |                nan |
| Library, true condition (bo)          |       9.16 |              nan |           nan |                 nan |           9.16 |         60.7   |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       7.8  |              nan |           nan |                 nan |           7.8  |         40.1   |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.4  |              nan |           nan |                 nan |           6.4  |          1.78  |        nan |                1 |                nan |
| Library + online update (bo)          |       5.67 |              nan |           nan |                 nan |           5.67 |         21.6   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.4  |              nan |           nan |                 nan |           5.4  |          1.35  |          0 |              nan |                nan |
| Library (llm)                         |       6.96 |              nan |           nan |                 nan |           6.96 |          1.65  |         21 |              nan |                nan |
| Library, true condition (llm)         |       9.14 |              nan |           nan |                 nan |           9.14 |          3.73  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.55 |              nan |           nan |                 nan |           7.55 |          2.13  |         11 |              nan |                nan |
| Library + online update (llm)         |       5.96 |              nan |           nan |                 nan |           5.96 |          1.54  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
