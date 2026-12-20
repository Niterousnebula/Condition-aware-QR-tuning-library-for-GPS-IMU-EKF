# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       44.2 |             16.7 |           128 |                3.23 |           4.88 |          1.61  |          0 |              nan |             nan    |
| Library (gwo)                         |       51.1 |             15.4 |           149 |                2.95 |           6.77 |          1.21  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       51.3 |             16.5 |           149 |                2.96 |           6.7  |          1.03  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       53.2 |             15.8 |           155 |                2.95 |           6.47 |          1.33  |          2 |              nan |             nan    |
| Static (bo)                           |      113   |             16.5 |           331 |                2.96 |           5.87 |         14.8   |          0 |              nan |             nan    |
| Library (bo)                          |       63.6 |             15.3 |           186 |                3.05 |           6.05 |          1.41  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       64.9 |             16.4 |           190 |                3.05 |           5.91 |          1.26  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       43.1 |             18.3 |           125 |                2.97 |           5.14 |          3.31  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       51   |             15.8 |           148 |                2.94 |           6.77 |          1.22  |        nan |                2 |               6.23 |
| Library + online update (bo)          |       63.4 |             15.7 |           185 |                3.04 |           6.05 |          1.39  |        nan |                2 |               6.83 |
| Raw GPS                               |      131   |             15.9 |           385 |                3.93 |           4.33 |        nan     |        nan |              nan |               6.86 |
| Baseline THETA0                       |      114   |             16.2 |           336 |                5.18 |           7.59 |          2.52  |          0 |              nan |               8.48 |
| Sage-Husa (adaptive R)                |      183   |             23.5 |           529 |               68.9  |          30.6  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      116   |             16.5 |           341 |                5.17 |           7.6  |          2.51  |         19 |              nan |             nan    |
| Static (llm)                          |       66.2 |             20   |           192 |                2.84 |          12.1  |          4.24  |          0 |              nan |             nan    |
| Library (llm)                         |       99   |             17.4 |           290 |                2.87 |          10.8  |          1.49  |          2 |              nan |             nan    |
| Library, true condition (llm)         |      109   |             17.3 |           319 |                2.9  |          11.4  |          1.19  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      104   |             17.2 |           306 |                2.88 |          10.6  |          1.71  |          2 |              nan |             nan    |
| Library + online update (llm)         |       90   |             17.4 |           263 |                2.85 |          10.8  |          1.49  |        nan |                2 |               7.68 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.68 |                     8.48 |                              5.66 |                 10.1 |
