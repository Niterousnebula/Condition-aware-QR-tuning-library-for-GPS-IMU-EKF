# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      134   |             11.2 |    408        |               10.2  |          14.8  |          8.93  |          0 |              nan |             nan    |
| Library (gwo)                         |       42   |             15.3 |    126        |                3.45 |           7.81 |          0.773 |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       43.1 |             14.3 |    130        |                3.44 |           7.51 |          0.594 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       27.9 |             15.3 |     82        |                3.45 |           6.88 |          1.01  |          0 |              nan |             nan    |
| Static (bo)                           |       39.2 |             14.6 |    117        |                4.92 |           8.13 |         29.4   |          0 |              nan |             nan    |
| Library (bo)                          |       51.5 |             14.9 |    155        |                4.31 |           8.34 |          0.885 |          3 |              nan |             nan    |
| Library, true condition (bo)          |       47.8 |             14.5 |    144        |                4.31 |           8.11 |          0.761 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       44.8 |             14.9 |    135        |                4.31 |           7.77 |          1.66  |          0 |              nan |             nan    |
| Library + online update (gwo)         |       42   |             15.3 |    126        |                3.46 |           7.81 |          0.77  |        nan |                1 |               8.27 |
| Library + online update (bo)          |       51.5 |             14.9 |    155        |                4.33 |           8.33 |          0.882 |        nan |                1 |               8.79 |
| Raw GPS                               |       93.9 |             15.1 |    287        |                2.56 |           6.19 |        nan     |        nan |              nan |               7.55 |
| Baseline THETA0                       |       68.3 |             14.8 |    208        |                3.99 |           7.27 |          0.74  |          0 |              nan |               8.96 |
| Sage-Husa (adaptive R)                |      527   |             35.3 |      1.57e+03 |              351    |          77.3  |          1.35  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       68.3 |             14.8 |    208        |                3.99 |           7.27 |          0.74  |          0 |              nan |             nan    |
| Static (llm)                          |      175   |             15.6 |    536        |                3.31 |           6.5  |          9.21  |          0 |              nan |             nan    |
| Library (llm)                         |      120   |             13.7 |    364        |                6.74 |          10.6  |          7.47  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      114   |             14.2 |    347        |                6.74 |           9.58 |          5.65  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      122   |             13.7 |    373        |                6.72 |           9.9  |          8.23  |          0 |              nan |             nan    |
| Library + online update (llm)         |      120   |             13.7 |    364        |                6.74 |          10.6  |          7.4   |        nan |                1 |              10.1  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.86 |                     8.96 |                              7.32 |                 7.43 |
