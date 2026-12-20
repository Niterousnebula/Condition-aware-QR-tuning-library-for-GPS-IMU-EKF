# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       17.5 |             12.4 |            48 |                2.99 |           4.97 |         15.1   |          0 |              nan |             nan    |
| Library (gwo)                         |      106   |             15.4 |           310 |                2.86 |          10.3  |          1.58  |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       52.5 |             10.3 |           152 |                2.93 |          10.8  |          1.34  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      123   |             13.8 |           362 |                2.76 |          10.3  |          2.23  |          6 |              nan |             nan    |
| Static (bo)                           |       53.6 |             11   |           157 |                3.08 |           5.25 |          8.88  |          0 |              nan |             nan    |
| Library (bo)                          |       36.2 |             19.5 |           102 |                2.92 |           9.79 |          2.9   |          6 |              nan |             nan    |
| Library, true condition (bo)          |       99.7 |             10.2 |           293 |                2.85 |           9.93 |          1.98  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       45.5 |             16.6 |           131 |                2.94 |           9.79 |          3.22  |          6 |              nan |             nan    |
| Library + online update (gwo)         |      130   |             17   |           382 |                2.96 |           9.67 |          1.43  |        nan |                2 |               6.22 |
| Library + online update (bo)          |       38.4 |             21.6 |           108 |                2.97 |           9.38 |          2.73  |        nan |                2 |               6.54 |
| Raw GPS                               |      131   |             16.7 |           385 |                3.93 |           4.25 |        nan     |        nan |              nan |               8.06 |
| Baseline THETA0                       |      151   |             10.7 |           445 |                5.07 |           7.12 |          3.56  |          0 |              nan |               8.99 |
| Sage-Husa (adaptive R)                |      183   |             21.9 |           528 |               69.8  |          30.8  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      162   |             13.8 |           477 |                4.93 |           7.26 |          2.83  |         38 |              nan |             nan    |
| Static (llm)                          |      111   |             10.4 |           327 |                2.9  |           5.74 |         69.4   |          0 |              nan |             nan    |
| Library (llm)                         |      105   |             13.9 |           307 |                2.94 |           8.58 |         14.4   |          6 |              nan |             nan    |
| Library, true condition (llm)         |       91.8 |             12.3 |           269 |                2.82 |           8.44 |         12.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      105   |             14.4 |           309 |                2.94 |           8.33 |         18.8   |          6 |              nan |             nan    |
| Library + online update (llm)         |      104   |             14.4 |           305 |                2.94 |           8.54 |         14.3   |        nan |                2 |               6.05 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
