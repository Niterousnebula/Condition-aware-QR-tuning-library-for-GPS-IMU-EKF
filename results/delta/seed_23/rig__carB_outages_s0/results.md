# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |      65.7  |            13.3  |           200 |                3.33 |           6.37 |          6.16  |          0 |              nan |             nan    |
| Library (llm)                         |      84.2  |             6.38 |           256 |                3.22 |           8.66 |         11.2   |          5 |              nan |             nan    |
| Library, true condition (llm)         |      78.5  |             6.08 |           239 |                3.22 |           9.03 |         11.8   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     122    |             9.3  |           373 |                3.16 |           6.65 |         33.2   |          4 |              nan |             nan    |
| Library + online update (llm)         |      84.3  |             5.46 |           257 |                3.22 |           8.56 |         10.8   |        nan |                2 |              13.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
