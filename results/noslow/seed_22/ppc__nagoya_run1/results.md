# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.49 |              nan |           nan |                 nan |           5.49 |          3.06  |          0 |              nan |                nan |
| Library (llm)                         |       6.73 |              nan |           nan |                 nan |           6.73 |          3.17  |         21 |              nan |                nan |
| Library, true condition (llm)         |       6.98 |              nan |           nan |                 nan |           6.98 |          5.5   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.05 |              nan |           nan |                 nan |           7.05 |          4     |         11 |              nan |                nan |
| Library + online update (llm)         |       7.19 |              nan |           nan |                 nan |           7.19 |          5.62  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
