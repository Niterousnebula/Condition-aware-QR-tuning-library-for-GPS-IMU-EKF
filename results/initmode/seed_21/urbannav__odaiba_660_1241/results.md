# urbannav/odaiba_660_1241

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       3.19 |              nan |           nan |                 nan |           3.19 |        nan     |        nan |              nan |                nan |
| Baseline THETA0                       |       2.92 |              nan |           nan |                 nan |           2.92 |          0.582 |          0 |              nan |                nan |
| Sage-Husa (adaptive R)                |       2.65 |              nan |           nan |                 nan |           2.65 |          0.905 |          0 |              nan |                nan |
| Detector R (no tuning)                |       2.95 |              nan |           nan |                 nan |           2.95 |          0.58  |          9 |              nan |                nan |
| Static (llm)                          |       2.74 |              nan |           nan |                 nan |           2.74 |         14     |          0 |              nan |                nan |
| Library (llm)                         |       3.06 |              nan |           nan |                 nan |           3.06 |          5.35  |          5 |              nan |                nan |
| Library, true condition (llm)         |       3.05 |              nan |           nan |                 nan |           3.05 |          4.24  |          0 |              nan |                nan |
| Library, no plausibility filter (llm) |       3.5  |              nan |           nan |                 nan |           3.5  |          8.34  |          5 |              nan |                nan |
| Library + online update (llm)         |       3.06 |              nan |           nan |                 nan |           3.06 |          5.35  |        nan |                0 |                nan |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             7.73 |                      nan |                               nan |                 7.73 |       nan |
| Initialization mode (llm) |             8.28 |                      nan |                               nan |                 8.28 |         3 |
