# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      81.1  |             13.3 |         238   |                3.01 |           4.88 |          4.34  |          0 |              nan |             nan    |
| Library (gwo)                         |      21.4  |             11   |          59.8 |                2.91 |           6.7  |          1.38  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |      54.3  |             10.4 |         159   |                2.92 |           6.57 |          1.36  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      21    |             10.2 |          58.6 |                2.9  |           6.7  |          1.73  |          3 |              nan |             nan    |
| Static (bo)                           |      29.1  |             10.4 |          83.7 |                2.9  |           5.9  |         42.8   |          0 |              nan |             nan    |
| Library (bo)                          |      36.3  |             18.6 |         102   |                2.96 |           9.15 |          1.72  |          2 |              nan |             nan    |
| Library, true condition (bo)          |      63.5  |             17.5 |         185   |                2.93 |           7.57 |          1.64  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      64.1  |             14.5 |         187   |                3.01 |           8.96 |          2.15  |          3 |              nan |             nan    |
| Library + online update (gwo)         |      71.5  |             14.8 |         209   |                2.99 |           7.61 |          1.33  |        nan |                2 |               6.79 |
| Library + online update (bo)          |      28.7  |             16.8 |          80.1 |                2.95 |           7.88 |          1.63  |        nan |                2 |              12.4  |
| Raw GPS                               |       7.44 |             15.2 |         nan   |                3.93 |           4.2  |        nan     |        nan |              nan |               8.4  |
| Baseline THETA0                       |     127    |             11.2 |         372   |                5.13 |           7.15 |          3.19  |          0 |              nan |               8.96 |
| Detector R (no tuning)                |     148    |             15.1 |         434   |                4.98 |           7.59 |          2.53  |         45 |              nan |             nan    |
| Static (llm)                          |      54.4  |             15.4 |         157   |                2.93 |          10.7  |         14.2   |          0 |              nan |             nan    |
| Library (llm)                         |      69.2  |             10.6 |         202   |                7.75 |          10.5  |          1.18  |          2 |              nan |             nan    |
| Library, true condition (llm)         |      92.8  |             10.3 |         271   |               15.8  |          13.7  |          0.958 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      72.9  |             10.8 |         213   |               10.4  |          10.6  |          1.8   |          3 |              nan |             nan    |
| Library + online update (llm)         |      72.8  |             13.4 |         212   |                8.81 |          12.2  |          0.986 |        nan |                2 |               8.02 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.81 |                     8.96 |                              7.01 |                 10.1 |
