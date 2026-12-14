# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |     150    |            13.5  |           460 |                3.27 |           6.38 |        308     |          0 |              nan |             nan    |
| Library (llm)                         |     133    |             5.88 |           406 |                6.66 |           8.54 |          8.99  |          5 |              nan |             nan    |
| Library, true condition (llm)         |     109    |             6.13 |           331 |                6.82 |           9.16 |          9.93  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     135    |             6.1  |           412 |                6.67 |           8.22 |         10.5   |          4 |              nan |             nan    |
| Library + online update (llm)         |     131    |             5.15 |           401 |                6.69 |           8.58 |          9.11  |        nan |                2 |              11.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
