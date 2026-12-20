# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       89   |             14.9 |         262   |                3.05 |           4.78 |          2.95  |          0 |              nan |             nan    |
| Library (gwo)                         |       60.3 |             15.7 |         176   |                3.03 |           6.01 |          1.37  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       69   |             15.7 |         202   |                3.05 |           5.85 |          1.32  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       64.5 |             15.9 |         189   |                3.03 |           5.97 |          1.78  |          5 |              nan |             nan    |
| Static (bo)                           |       86.5 |             14.9 |         254   |                2.97 |           4.82 |         21.8   |          0 |              nan |             nan    |
| Library (bo)                          |       28.5 |             16.4 |          78.8 |                3    |           9.3  |          4.28  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       21.7 |             15.9 |          57.3 |                2.92 |           9.2  |          4.14  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       22.5 |             16.5 |          59.5 |                2.94 |           9.26 |          4.78  |          5 |              nan |             nan    |
| Library + online update (gwo)         |       55.6 |             16.2 |         162   |                3.01 |           7.06 |          1.32  |        nan |                2 |               8.07 |
| Library + online update (bo)          |       87.3 |             16.8 |         255   |                2.92 |          11    |          4.72  |        nan |                2 |               8.12 |
| Raw GPS                               |      131   |             15.1 |         385   |                3.93 |           4.2  |        nan     |        nan |              nan |               8.4  |
| Baseline THETA0                       |      153   |             14.4 |         451   |                5    |           7    |          3.16  |          0 |              nan |              10.4  |
| Sage-Husa (adaptive R)                |      184   |             21.7 |         533   |               71.3  |          31.2  |          0.346 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      154   |             15.6 |         454   |                4.97 |           8.16 |          2.6   |         39 |              nan |             nan    |
| Static (llm)                          |      118   |             17.3 |         347   |                2.87 |           8.59 |         82.3   |          0 |              nan |             nan    |
| Library (llm)                         |       57.4 |             16.7 |         166   |                2.84 |          10.4  |         11.2   |          4 |              nan |             nan    |
| Library, true condition (llm)         |       72.3 |             16.7 |         211   |                2.83 |          10.1  |          8.8   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       57.1 |             16.7 |         165   |                2.85 |          10.4  |         11.4   |          5 |              nan |             nan    |
| Library + online update (llm)         |       58.7 |             17.1 |         170   |                2.83 |          11.1  |         11.5   |        nan |                2 |               8.71 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             10.2 |                     10.4 |                              7.65 |                 10.1 |
