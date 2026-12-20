# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.79 |              nan |           nan |                 nan |           2.79 |          4.3   |          0 |              nan |                nan |
| Library (llm)                         |       4.76 |              nan |           nan |                 nan |           4.76 |         11.4   |          5 |              nan |                nan |
| Library, true condition (llm)         |       5.03 |              nan |           nan |                 nan |           5.03 |          5.72  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       4.49 |              nan |           nan |                 nan |           4.49 |         20.8   |          5 |              nan |                nan |
| Library + online update (llm)         |       4.76 |              nan |           nan |                 nan |           4.76 |         11.4   |        nan |                0 |                nan |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             7.73 |                      nan |                               nan |                 7.73 |       nan |
| Initialization mode (llm) |            11.7  |                      nan |                               nan |                11.7  |         3 |
