# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      96.4  |             12   |           283 |                3.12 |           5.64 |           2.57 |          0 |              nan |             nan    |
| Library (gwo)                         |      59.6  |             11.4 |           175 |                3.05 |           6    |           1.54 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |     132    |             11.7 |           389 |                3.26 |           5.66 |           1.38 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |     162    |             13.1 |           478 |                3.38 |           5.58 |           2.98 |          4 |              nan |             nan    |
| Static (bo)                           |      29.9  |             12.4 |            86 |                3.03 |           5.42 |          11.2  |          0 |              nan |             nan    |
| Library (bo)                          |     123    |             12.3 |           363 |                4.77 |          10.5  |           5.54 |          4 |              nan |             nan    |
| Library, true condition (bo)          |      44.5  |             12   |           128 |                2.95 |          11.5  |           1.52 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |     101    |             12.2 |           297 |                3.79 |          10.5  |           7.23 |          4 |              nan |             nan    |
| Library + online update (gwo)         |      48.5  |             13.5 |           141 |                2.95 |           7.31 |           1.46 |        nan |                2 |               8.54 |
| Library + online update (bo)          |     112    |             14.3 |           329 |                4.54 |          12    |           4.99 |        nan |                2 |               8.71 |
| Raw GPS                               |       8.15 |             17.1 |           nan |                3.93 |           4.2  |         nan    |        nan |              nan |               8.97 |
| Baseline THETA0                       |     184    |             11.8 |           541 |                4.76 |           7.43 |           3.73 |          0 |              nan |              10.5  |
| Detector R (no tuning)                |     182    |             13.5 |           536 |                4.74 |           7.48 |           2.82 |         38 |              nan |             nan    |
| Static (llm)                          |     117    |             11.6 |           345 |                3.06 |           6.28 |          58.2  |          0 |              nan |             nan    |
| Library (llm)                         |     104    |             12.6 |           306 |                3.03 |          10.2  |          45.4  |          4 |              nan |             nan    |
| Library, true condition (llm)         |     137    |             13.6 |           402 |                2.8  |          10    |          31.5  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     107    |             11.8 |           314 |                3.05 |           9.05 |          61.6  |          4 |              nan |             nan    |
| Library + online update (llm)         |     106    |             14.3 |           310 |                3.03 |          10.1  |          43.8  |        nan |                2 |               8.08 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             10.2 |                     10.5 |                              9.08 |                 10.1 |
