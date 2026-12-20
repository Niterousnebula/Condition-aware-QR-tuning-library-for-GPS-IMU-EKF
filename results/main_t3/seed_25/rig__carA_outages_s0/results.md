# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       65   |             12   |           190 |                3.02 |           6.08 |          2.9   |          0 |              nan |             nan    |
| Library (gwo)                         |       67.4 |             12   |           198 |                3.07 |           5.61 |          1.07  |          6 |              nan |             nan    |
| Library, true condition (gwo)         |       68.6 |             11.5 |           201 |                3.1  |           5.48 |          1.01  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       90   |             11.5 |           265 |                3.1  |           5.24 |          1.52  |          4 |              nan |             nan    |
| Static (bo)                           |       92.4 |             11.1 |           272 |                2.99 |           4.91 |          3.99  |          0 |              nan |             nan    |
| Library (bo)                          |       41.8 |             12.9 |           120 |                3.01 |          10.4  |          1.46  |          6 |              nan |             nan    |
| Library, true condition (bo)          |       56.9 |             11.1 |           165 |                2.9  |          10.7  |          1.07  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       43.9 |             12.6 |           126 |                3.03 |          10.4  |          1.96  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       67.7 |             12   |           199 |                3.08 |           5.78 |          1.05  |        nan |                2 |               8.11 |
| Library + online update (bo)          |       38.8 |             12.8 |           111 |                2.99 |          10.5  |          1.38  |        nan |                2 |               7.61 |
| Raw GPS                               |      131   |             11.1 |           385 |                3.93 |           4.24 |        nan     |        nan |              nan |               8.63 |
| Baseline THETA0                       |      150   |             10.2 |           441 |                5.06 |           7.33 |          2.88  |          0 |              nan |               9.59 |
| Sage-Husa (adaptive R)                |      185   |             27.4 |           536 |               71.8  |          31.1  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      158   |             12.2 |           466 |                4.97 |           8.01 |          2.65  |         38 |              nan |             nan    |
| Static (llm)                          |       67.4 |             25.1 |           191 |                2.92 |          20.5  |         44.4   |          0 |              nan |             nan    |
| Library (llm)                         |      145   |             14.4 |           426 |                2.78 |          10    |         40.5   |          6 |              nan |             nan    |
| Library, true condition (llm)         |      183   |             12.1 |           539 |                2.84 |          10.1  |         33.8   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      186   |             13.1 |           549 |                2.79 |           8.03 |         67.6   |          4 |              nan |             nan    |
| Library + online update (llm)         |      145   |             14.4 |           426 |                2.79 |          10.1  |         39.8   |        nan |                2 |               7.67 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.59 |                              6.29 |                 10.1 |
