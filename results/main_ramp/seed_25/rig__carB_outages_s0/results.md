# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       53.6 |             14.2 |    162        |                4.7  |           8.12 |          3.59  |          0 |              nan |             nan    |
| Library (gwo)                         |       63.9 |             14.8 |    194        |                3.72 |           8.27 |          0.906 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       61.7 |             13.5 |    187        |                3.75 |           8.02 |          0.676 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       73.1 |             14.8 |    222        |                3.73 |           7.22 |          1.06  |          0 |              nan |             nan    |
| Static (bo)                           |       69.6 |             14.9 |    212        |                2.69 |           6.44 |          2.65  |          0 |              nan |             nan    |
| Library (bo)                          |      120   |             14.8 |    365        |                3.49 |          11.8  |         19     |          3 |              nan |             nan    |
| Library, true condition (bo)          |       27.5 |             13.2 |     78.6      |                3.59 |          10.4  |         12.5   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       99   |             14.8 |    302        |                3.64 |           7.07 |         52.8   |          0 |              nan |             nan    |
| Library + online update (gwo)         |       63.9 |             14.8 |    194        |                3.73 |           8.27 |          0.905 |        nan |                1 |               8.91 |
| Library + online update (bo)          |      120   |             14.8 |    365        |                3.5  |          11.7  |         18.9   |        nan |                1 |              10.4  |
| Raw GPS                               |       93.9 |             14   |    287        |                2.56 |           6.22 |        nan     |        nan |              nan |               7.63 |
| Baseline THETA0                       |       67.8 |             14.3 |    206        |                4.01 |           7.72 |          0.88  |          0 |              nan |               9.52 |
| Sage-Husa (adaptive R)                |      551   |             18.6 |      1.63e+03 |              399    |          88.1  |          1.36  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       67.8 |             14.3 |    206        |                4.01 |           7.72 |          0.88  |          0 |              nan |             nan    |
| Static (llm)                          |       78   |             14.7 |    237        |                2.86 |           6.52 |         38.7   |          0 |              nan |             nan    |
| Library (llm)                         |       94.4 |             11.2 |    287        |                7.97 |          10.8  |          5.85  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      105   |             13.2 |    320        |                7.87 |          10.4  |          4.62  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       97.9 |             11.2 |    298        |                7.97 |          10.7  |          6.04  |          0 |              nan |             nan    |
| Library + online update (llm)         |       94.4 |             11.2 |    287        |                7.97 |          10.8  |          5.73  |        nan |                1 |              12.6  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.03 |                     9.52 |                               7.3 |                 7.43 |
