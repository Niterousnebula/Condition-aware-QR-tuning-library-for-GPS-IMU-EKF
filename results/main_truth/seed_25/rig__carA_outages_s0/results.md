# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       96.3 |             11.8 |           283 |                3.14 |           5.78 |          3.09  |          0 |              nan |             nan    |
| Library (gwo)                         |       79.1 |             11.5 |           232 |                3.15 |           6.49 |          1.89  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       80.6 |             11.3 |           237 |                3.15 |           5.58 |          1.34  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       87.5 |             13.9 |           257 |                3.17 |           5.69 |          3.24  |          4 |              nan |             nan    |
| Static (bo)                           |       62.2 |             11.6 |           182 |                3.02 |           6.33 |         88     |          0 |              nan |             nan    |
| Library (bo)                          |      140   |             22   |           410 |                2.91 |          16.6  |          1.6   |          4 |              nan |             nan    |
| Library, true condition (bo)          |      160   |             21.4 |           471 |                2.76 |          11.6  |          0.947 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      131   |             21.6 |           383 |                2.92 |          16.5  |          1.76  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       79.2 |             15   |           232 |                3.14 |           7.09 |          1.66  |        nan |                2 |              11.7  |
| Library + online update (bo)          |      139   |             21.3 |           408 |                3.07 |          14.2  |          1.51  |        nan |                2 |              15.5  |
| Raw GPS                               |      131   |             16.9 |           385 |                3.93 |           4.3  |        nan     |        nan |              nan |               8.97 |
| Baseline THETA0                       |      184   |             11.8 |           541 |                4.76 |           7.43 |          3.73  |          0 |              nan |              10.5  |
| Sage-Husa (adaptive R)                |      184   |             23.3 |           533 |               71.7  |          30.8  |          0.342 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      182   |             13.5 |           536 |                4.74 |           7.48 |          2.82  |         38 |              nan |             nan    |
| Static (llm)                          |      118   |             17   |           345 |                4.31 |          13.8  |         33.8   |          0 |              nan |             nan    |
| Library (llm)                         |      115   |             27.6 |           335 |                3    |          13.3  |         33.2   |          4 |              nan |             nan    |
| Library, true condition (llm)         |      138   |             22.5 |           405 |                2.81 |           9.65 |         21.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      108   |             20.2 |           315 |                3.01 |          12.1  |         41.7   |          4 |              nan |             nan    |
| Library + online update (llm)         |      115   |             27.9 |           337 |                3    |          13.4  |         33     |        nan |                2 |              15.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             10.2 |                     10.5 |                              9.08 |                 10.1 |
