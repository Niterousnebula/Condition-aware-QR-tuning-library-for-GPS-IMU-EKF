# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.91 |              nan |           nan |                 nan |           5.91 |          1.21  |          0 |              nan |                nan |
| Library (llm)                         |       6.35 |              nan |           nan |                 nan |           6.35 |          3.33  |         21 |              nan |                nan |
| Library, true condition (llm)         |       5.91 |              nan |           nan |                 nan |           5.91 |          4.32  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       6.74 |              nan |           nan |                 nan |           6.74 |          4.6   |         11 |              nan |                nan |
| Library + online update (llm)         |       6.55 |              nan |           nan |                 nan |           6.55 |          6.77  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
