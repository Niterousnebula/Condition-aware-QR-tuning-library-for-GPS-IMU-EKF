# ppc/nagoya_run1

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       6.36 |              nan |           nan |                 nan |           6.36 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       5.96 |              nan |           nan |                 nan |           5.96 |          0.989 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       7.03 |              nan |           nan |                 nan |           7.03 |          0.938 |          0 |              nan |                nan |
| Detector R (no tuning)                |       6.09 |              nan |           nan |                 nan |           6.09 |          0.987 |         16 |              nan |                nan |
| Static (llm)                          |       6.05 |              nan |           nan |                 nan |           6.05 |          1.22  |          0 |              nan |                nan |
| Library (llm)                         |      10.1  |              nan |           nan |                 nan |          10.1  |         11.5   |         29 |              nan |                nan |
| Library, true condition (llm)         |       7.88 |              nan |           nan |                 nan |           7.88 |          9.1   |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       9.38 |              nan |           nan |                 nan |           9.38 |         13.4   |         19 |              nan |                nan |
| Library + online update (llm)         |      10.1  |              nan |           nan |                 nan |          10.1  |         11.5   |        nan |                0 |                nan |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             22.7 |                      nan |                               nan |                 22.7 |       nan |
| Initialization mode (llm) |            107   |                      nan |                               nan |                107   |        10 |
