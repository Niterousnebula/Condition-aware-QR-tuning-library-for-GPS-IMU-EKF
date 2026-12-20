# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       6.41 |              nan |           nan |                 nan |           6.41 |          1.73  |          0 |              nan |                nan |
| Library (llm)                         |       9.67 |              nan |           nan |                 nan |           9.67 |          2.52  |         21 |              nan |                nan |
| Library, true condition (llm)         |       6.97 |              nan |           nan |                 nan |           6.97 |          3.15  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |      10.9  |              nan |           nan |                 nan |          10.9  |          3.78  |         11 |              nan |                nan |
| Library + online update (llm)         |      11.2  |              nan |           nan |                 nan |          11.2  |          4.85  |        nan |                1 |                nan |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             22.7 |                      nan |                               nan |                 22.7 |
