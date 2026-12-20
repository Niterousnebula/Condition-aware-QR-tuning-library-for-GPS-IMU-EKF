# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       20.2 |             17.5 |     56.7      |                3.33 |           6.91 |          7.35  |          0 |              nan |             nan    |
| Library (gwo)                         |       56.9 |             15.6 |    172        |                4.58 |           8.36 |          1.02  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       49.5 |             14.9 |    149        |                4.56 |           8.2  |          0.848 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       51.5 |             15.6 |    155        |                4.57 |           7.99 |          1.27  |          0 |              nan |             nan    |
| Static (bo)                           |       19.4 |             16.8 |     53.6      |                3.73 |           7.27 |          3.21  |          0 |              nan |             nan    |
| Library (bo)                          |       88.6 |             17.8 |    269        |                3.13 |           8.66 |          2.59  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       71.5 |             14.8 |    217        |                3.11 |           8.26 |          1.83  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      132   |             18.1 |    403        |                3.15 |           6.74 |          6.57  |          0 |              nan |             nan    |
| Library + online update (gwo)         |       56.9 |             15.6 |    172        |                4.79 |           8.37 |          1.03  |        nan |                1 |               6.04 |
| Library + online update (bo)          |       88.6 |             17.8 |    269        |                3.19 |           8.61 |          2.54  |        nan |                1 |               5.37 |
| Raw GPS                               |       94   |             18.4 |    287        |                2.56 |           6.34 |        nan     |        nan |              nan |               4.47 |
| Baseline THETA0                       |       64.1 |             16.4 |    194        |                3.99 |           7.4  |          0.777 |          0 |              nan |               6.01 |
| Sage-Husa (adaptive R)                |      424   |             22.3 |      1.27e+03 |              229    |          56.8  |          1.26  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       64.1 |             16.4 |    194        |                3.99 |           7.4  |          0.777 |          0 |              nan |             nan    |
| Static (llm)                          |       55.8 |             13.9 |    168        |                5.62 |           9.09 |          2.04  |          0 |              nan |             nan    |
| Library (llm)                         |       68.3 |             15.4 |    207        |                4.69 |           9.17 |          3.9   |          3 |              nan |             nan    |
| Library, true condition (llm)         |       75.5 |             14.8 |    229        |                4.67 |           8.88 |          2.85  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       32   |             15.4 |     94.2      |                4.66 |           8.09 |          6.15  |          0 |              nan |             nan    |
| Library + online update (llm)         |       68.3 |             15.4 |    207        |                4.69 |           9.17 |          3.9   |        nan |                1 |               6.4  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.85 |                     6.01 |                              7.84 |                 7.12 |
