# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       87.9 |             15.7 |           258 |                3.09 |           4.87 |          2.71  |          0 |              nan |             nan    |
| Library (gwo)                         |       44.1 |             15.9 |           128 |                3.07 |           6.21 |          0.845 |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       41.4 |             15.6 |           120 |                3.15 |           5.73 |          0.672 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       90.1 |             15.8 |           265 |                3.15 |           4.86 |          1.27  |          2 |              nan |             nan    |
| Static (bo)                           |       48.3 |             15.7 |           141 |                3.18 |           5.03 |          8.19  |          0 |              nan |             nan    |
| Library (bo)                          |      121   |             16.1 |           356 |                2.91 |          11.9  |         68.9   |          2 |              nan |             nan    |
| Library, true condition (bo)          |       78.7 |             21.4 |           229 |                3.12 |          10.1  |         41.2   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       60.8 |             15.7 |           178 |                3.16 |           5.88 |        156     |          2 |              nan |             nan    |
| Library + online update (gwo)         |       44.1 |             15.9 |           128 |                3.07 |           6.21 |          0.849 |        nan |                1 |               5.48 |
| Library + online update (bo)          |      121   |             16.1 |           356 |                2.89 |          11.9  |         68.5   |        nan |                1 |               6.54 |
| Raw GPS                               |      131   |             15.1 |           385 |                3.93 |           4.45 |        nan     |        nan |              nan |               5.38 |
| Baseline THETA0                       |      147   |             17.2 |           432 |                5.07 |           7.48 |          2.63  |          0 |              nan |               7.49 |
| Sage-Husa (adaptive R)                |      182   |             20.8 |           527 |               67.4  |          31.2  |          0.335 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      147   |             17.2 |           432 |                5.07 |           7.48 |          2.63  |          0 |              nan |             nan    |
| Static (llm)                          |       74.5 |             15.7 |           218 |                3.05 |           5.66 |         20.8   |          0 |              nan |             nan    |
| Library (llm)                         |       84.1 |             15.9 |           246 |                3.08 |           8.61 |          8.83  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       61.9 |             16.6 |           181 |                2.97 |           7.52 |          6.12  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      107   |             15.7 |           316 |                3.22 |           5.1  |         29     |          2 |              nan |             nan    |
| Library + online update (llm)         |       84.1 |             15.9 |           246 |                3.08 |           8.61 |          8.83  |        nan |                1 |               5.41 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.46 |                     7.49 |                              6.75 |                 10.1 |
