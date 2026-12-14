# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.39 |             19.2 |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |             11.3 |           185 |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |             15   |           193 |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |     112    |             29   |           340 |                2.7  |           6.76 |         62.4   |          0 |              nan |             nan    |
| Library (llm)                         |     112    |             16.3 |           341 |                3.23 |           9.14 |          7.17  |          4 |              nan |             nan    |
| Library, true condition (llm)         |     104    |             11.7 |           318 |                3.01 |           8.38 |          7.33  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     170    |             30.6 |           519 |                3.3  |           6.96 |         28.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |     106    |             17.2 |           322 |                3.37 |           9.32 |          5.58  |        nan |                2 |              13.1  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.99 |                     6.32 |                              8.04 |                 7.21 |
