# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       41.1 |             16.6 |         119   |                3.16 |           5.13 |          1.23  |          0 |              nan |             nan    |
| Library (gwo)                         |       53   |             17.2 |         153   |                2.99 |           9.28 |          1.74  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       50.6 |             17.4 |         147   |                2.97 |           7.77 |          1.18  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       52.3 |             17.2 |         152   |                2.99 |           7.52 |          2.03  |          2 |              nan |             nan    |
| Static (bo)                           |       90.4 |             17.2 |         265   |                2.95 |           7.48 |         34.5   |          0 |              nan |             nan    |
| Library (bo)                          |       73.4 |             17   |         215   |                3.1  |           7.43 |          1.24  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       67.2 |             17.2 |         196   |                3.05 |           6.64 |          0.736 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       26.2 |             16.2 |          73.7 |                2.92 |           5.03 |          3.74  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       53   |             17.2 |         153   |                2.97 |           9.28 |          1.74  |        nan |                1 |               6.67 |
| Library + online update (bo)          |       73.4 |             17   |         215   |                3.11 |           7.43 |          1.27  |        nan |                1 |               5.35 |
| Raw GPS                               |      131   |             15.4 |         385   |                3.93 |           4.53 |        nan     |        nan |              nan |               4.97 |
| Baseline THETA0                       |      157   |             16.3 |         460   |                4.96 |           8.2  |          2.97  |          0 |              nan |               7.67 |
| Sage-Husa (adaptive R)                |      184   |             23   |         533   |               70.2  |          31.3  |          0.343 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      157   |             16.3 |         460   |                4.96 |           8.2  |          2.97  |          0 |              nan |             nan    |
| Static (llm)                          |       67   |             16.7 |         196   |                3.09 |           5.2  |          3.67  |          0 |              nan |             nan    |
| Library (llm)                         |       46.9 |             15.4 |         133   |                2.54 |          13.6  |         61.1   |          2 |              nan |             nan    |
| Library, true condition (llm)         |       24.5 |             24.8 |          61.5 |                2.61 |          10.3  |         38     |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       45.9 |             15.4 |         130   |                2.56 |          13.4  |         65.1   |          2 |              nan |             nan    |
| Library + online update (llm)         |       46.9 |             15.4 |         133   |                2.54 |          13.6  |         60.9   |        nan |                1 |              10.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.49 |                     7.67 |                              7.27 |                 10.1 |
