# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |     102    |             4.91 |           311 |                8.91 |          12.3  |         10.5   |          0 |              nan |             nan    |
| Library (llm)                         |      44.7  |             5.92 |           135 |                2.85 |           6.91 |          0.973 |          5 |              nan |             nan    |
| Library, true condition (llm)         |      50.3  |             6.54 |           153 |                2.9  |           6.74 |          1.07  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      70.2  |            14.6  |           214 |                2.81 |           6.41 |          3.72  |          4 |              nan |             nan    |
| Library + online update (llm)         |      44.4  |             5.07 |           134 |                2.84 |           7.02 |          0.812 |        nan |                2 |               7.02 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
