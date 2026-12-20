# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       6.98 |              nan |           nan |                 nan |           6.98 |          0.754 |          0 |              nan |                nan |
| Library (gwo)                         |       7.02 |              nan |           nan |                 nan |           7.02 |          1.17  |         21 |              nan |                nan |
| Library, true condition (gwo)         |       8    |              nan |           nan |                 nan |           8    |          1.95  |          0 |              nan |                nan |
| Library, no plausibility filter (gwo) |       7.11 |              nan |           nan |                 nan |           7.11 |          1.37  |         11 |              nan |                nan |
| Static (bo)                           |       7.82 |              nan |           nan |                 nan |           7.82 |         83     |          0 |              nan |                nan |
| Library (bo)                          |      10.9  |              nan |           nan |                 nan |          10.9  |         54.1   |         21 |              nan |                nan |
| Library, true condition (bo)          |       8.11 |              nan |           nan |                 nan |           8.11 |        142     |          0 |              nan |                nan |
| Library, no plausibility filter (bo)  |      11.3  |              nan |           nan |                 nan |          11.3  |         90.1   |         11 |              nan |                nan |
| Library + online update (gwo)         |       7.01 |              nan |           nan |                 nan |           7.01 |          1.19  |        nan |                1 |                nan |
| Library + online update (bo)          |      18.9  |              nan |           nan |                 nan |          18.9  |         75     |        nan |                1 |                nan |
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.81 |              nan |           nan |                 nan |           5.81 |          2.94  |          0 |              nan |                nan |
| Library (llm)                         |       5.95 |              nan |           nan |                 nan |           5.95 |          1.41  |         21 |              nan |                nan |
| Library, true condition (llm)         |       7.47 |              nan |           nan |                 nan |           7.47 |          2.93  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       6.47 |              nan |           nan |                 nan |           6.47 |          1.77  |         11 |              nan |                nan |
| Library + online update (llm)         |       6.13 |              nan |           nan |                 nan |           6.13 |          1.48  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
