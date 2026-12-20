# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       5.53 |              nan |           nan |                 nan |           5.53 |          1.02  |          0 |              nan |                nan |
| Library (llm)                         |       7.47 |              nan |           nan |                 nan |           7.47 |          2.08  |         29 |              nan |                nan |
| Library, true condition (llm)         |       7.12 |              nan |           nan |                 nan |           7.12 |          3.03  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       7.65 |              nan |           nan |                 nan |           7.65 |          2.24  |         19 |              nan |                nan |
| Library + online update (llm)         |       7.47 |              nan |           nan |                 nan |           7.47 |          2.08  |        nan |                0 |                nan |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             22.7 |                      nan |                               nan |                 22.7 |       nan |
| Initialization mode (llm) |             98.5 |                      nan |                               nan |                 98.5 |        10 |
