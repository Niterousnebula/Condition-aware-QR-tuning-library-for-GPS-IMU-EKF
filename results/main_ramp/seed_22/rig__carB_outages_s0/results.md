# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      107   |             11.8 |    326        |                8.11 |          11.7  |          8.74  |          0 |              nan |             nan    |
| Library (gwo)                         |       59.1 |             14.7 |    179        |                4.16 |           8.27 |          1.9   |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       56.2 |             13.7 |    170        |                4.13 |           7.94 |          1.26  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       31.5 |             14.7 |     93.2      |                4.17 |           7.53 |          2.36  |          0 |              nan |             nan    |
| Static (bo)                           |      703   |             15.7 |      2.15e+03 |                7.99 |          11.8  |        594     |          0 |              nan |             nan    |
| Library (bo)                          |       44.9 |             15.6 |    134        |                3.39 |           8.79 |          3.44  |          3 |              nan |             nan    |
| Library, true condition (bo)          |       62   |             13.7 |    188        |                3.34 |           8.43 |          2.35  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      176   |             15.7 |    536        |                3.38 |           6.86 |          8.15  |          0 |              nan |             nan    |
| Library + online update (gwo)         |       59.1 |             14.7 |    179        |                4.2  |           8.27 |          1.91  |        nan |                1 |               6.41 |
| Library + online update (bo)          |       44.9 |             15.6 |    134        |                3.39 |           8.79 |          3.43  |        nan |                1 |               6.48 |
| Raw GPS                               |       94   |             16.1 |    287        |                2.56 |           6.29 |        nan     |        nan |              nan |               5.86 |
| Baseline THETA0                       |       53.3 |             14.9 |    161        |                4.13 |           7.49 |          0.836 |          0 |              nan |               6.85 |
| Sage-Husa (adaptive R)                |      506   |             13.1 |      1.51e+03 |              329    |          74    |          1.3   |          0 |              nan |             nan    |
| Detector R (no tuning)                |       53.3 |             14.9 |    161        |                4.13 |           7.49 |          0.836 |          0 |              nan |             nan    |
| Static (llm)                          |      168   |             15   |    512        |                3.95 |           7.21 |         28.6   |          0 |              nan |             nan    |
| Library (llm)                         |      143   |             14.8 |    437        |                4.36 |           9.17 |         10.2   |          3 |              nan |             nan    |
| Library, true condition (llm)         |      122   |             14.7 |    373        |                4.22 |           8.39 |          6.62  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      150   |             14.8 |    458        |                4.4  |           7.37 |         12.9   |          0 |              nan |             nan    |
| Library + online update (llm)         |      143   |             14.8 |    437        |                4.36 |           9.17 |         10.2   |        nan |                1 |               7.91 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.12 |                     6.85 |                               6.7 |                 7.22 |
