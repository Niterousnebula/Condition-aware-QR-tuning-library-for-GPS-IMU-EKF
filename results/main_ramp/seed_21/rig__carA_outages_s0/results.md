# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       62.9 |             13.5 |           184 |                2.87 |           4.95 |          1.13  |          0 |              nan |             nan    |
| Library (gwo)                         |       71.1 |             13.4 |           209 |                3.06 |           5.65 |          0.565 |          2 |              nan |             nan    |
| Library, true condition (gwo)         |       72.5 |             12.9 |           213 |                3.07 |           5.11 |          0.457 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       67   |             13.4 |           197 |                3.05 |           5.05 |          0.613 |          0 |              nan |             nan    |
| Static (bo)                           |       93.4 |             13.4 |           274 |                3.13 |           5.05 |          4.18  |          0 |              nan |             nan    |
| Library (bo)                          |      196   |             16.2 |           576 |                3.09 |          14.9  |        156     |          2 |              nan |             nan    |
| Library, true condition (bo)          |       66   |             25.9 |           191 |                2.98 |          10.2  |         69.8   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      131   |             12.8 |           385 |                3.07 |           6.21 |        288     |          0 |              nan |             nan    |
| Library + online update (gwo)         |       71.1 |             13.4 |           209 |                3.06 |           5.65 |          0.563 |        nan |                1 |               7.71 |
| Library + online update (bo)          |      196   |             16.2 |           576 |                3.06 |          14.9  |        155     |        nan |                1 |               6.7  |
| Raw GPS                               |      131   |             14.1 |           385 |                3.93 |           4.46 |        nan     |        nan |              nan |               8.46 |
| Baseline THETA0                       |      165   |             12.5 |           487 |                4.81 |           7.09 |          2.78  |          0 |              nan |               9.49 |
| Sage-Husa (adaptive R)                |      181   |             25.3 |           525 |               65.7  |          30.8  |          0.334 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      165   |             12.5 |           487 |                4.81 |           7.09 |          2.78  |          0 |              nan |             nan    |
| Static (llm)                          |       65.5 |             12.8 |           192 |                2.89 |           6.79 |         89.7   |          0 |              nan |             nan    |
| Library (llm)                         |       61.4 |             12.9 |           180 |                2.98 |           7.1  |          8.17  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       58.4 |             14   |           171 |                2.96 |           6.96 |          4.74  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       68   |             12.9 |           199 |                3.05 |           6.42 |         11.1   |          0 |              nan |             nan    |
| Library + online update (llm)         |       61.4 |             12.9 |           180 |                2.98 |           7.1  |          8.18  |        nan |                1 |               6.82 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.49 |                              7.33 |                 10.1 |
