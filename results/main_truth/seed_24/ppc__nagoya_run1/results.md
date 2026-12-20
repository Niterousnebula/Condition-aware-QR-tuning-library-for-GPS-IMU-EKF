# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       6.01 |              nan |           nan |                 nan |           6.01 |          1.04  |          0 |              nan |                nan |
| Library (gwo)                         |       6.93 |              nan |           nan |                 nan |           6.93 |          2.5   |         21 |              nan |                nan |
| Library, true condition (gwo)         |       7.68 |              nan |           nan |                 nan |           7.68 |          5.18  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       6.9  |              nan |           nan |                 nan |           6.9  |          3.1   |         11 |              nan |                nan |
| Static (bo)                           |       6.48 |              nan |           nan |                 nan |           6.48 |         25.2   |          0 |              nan |                nan |
| Library (bo)                          |       7.32 |              nan |           nan |                 nan |           7.32 |         62.4   |         21 |              nan |                nan |
| Library, true condition (bo)          |       8.08 |              nan |           nan |                 nan |           8.08 |        175     |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |       9.84 |              nan |           nan |                 nan |           9.84 |        113     |         11 |              nan |                nan |
| Library + online update (gwo)         |       6.9  |              nan |           nan |                 nan |           6.9  |          2.5   |        nan |                1 |                nan |
| Library + online update (bo)          |      11.2  |              nan |           nan |                 nan |          11.2  |         69.4   |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.92 |              nan |           nan |                 nan |           5.92 |          7.57  |          0 |              nan |                nan |
| Library (llm)                         |       9.94 |              nan |           nan |                 nan |           9.94 |         38.4   |         21 |              nan |                nan |
| Library, true condition (llm)         |       8.25 |              nan |           nan |                 nan |           8.25 |         91     |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |      10.9  |              nan |           nan |                 nan |          10.9  |         65.9   |         11 |              nan |                nan |
| Library + online update (llm)         |       7.26 |              nan |           nan |                 nan |           7.26 |         27     |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
