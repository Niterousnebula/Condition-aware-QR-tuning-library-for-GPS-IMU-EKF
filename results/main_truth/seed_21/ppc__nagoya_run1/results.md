# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       6.12 |              nan |           nan |                 nan |           6.12 |          1.49  |          0 |              nan |                nan |
| Library (gwo)                         |       7.02 |              nan |           nan |                 nan |           7.02 |          1.36  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       8.07 |              nan |           nan |                 nan |           8.07 |          2.64  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       7.14 |              nan |           nan |                 nan |           7.14 |          1.67  |         11 |              nan |                nan |
| Static (bo)                           |       6.32 |              nan |           nan |                 nan |           6.32 |          7.84  |          0 |              nan |                nan |
| Library (bo)                          |       7.33 |              nan |           nan |                 nan |           7.33 |         64.3   |         21 |              nan |                nan |
| Library, true condition (bo)          |       7.85 |              nan |           nan |                 nan |           7.85 |        173     |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       9.45 |              nan |           nan |                 nan |           9.45 |        105     |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.1  |              nan |           nan |                 nan |           6.1  |          1.18  |        nan |                1 |                nan |
| Library + online update (bo)          |      11.6  |              nan |           nan |                 nan |          11.6  |         85.4   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.99 |              nan |           nan |                 nan |           5.99 |          2.5   |          0 |              nan |                nan |
| Library (llm)                         |       7.82 |              nan |           nan |                 nan |           7.82 |          5.27  |         21 |              nan |                nan |
| Library, true condition (llm)         |       7.69 |              nan |           nan |                 nan |           7.69 |         11.1   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       8.08 |              nan |           nan |                 nan |           8.08 |          7.06  |         11 |              nan |                nan |
| Library + online update (llm)         |       6.51 |              nan |           nan |                 nan |           6.51 |          4.2   |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
