# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       90.2 |             8.94 |           265 |                3    |           4.96 |         10.6   |          0 |              nan |             nan    |
| Library (gwo)                         |       77.4 |             9.73 |           227 |                3.1  |           5.32 |          1.18  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |       84.2 |             9.04 |           248 |                3.11 |           5.27 |          1.21  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       94.5 |             9.73 |           278 |                3.12 |           4.94 |          3.16  |          4 |              nan |             nan    |
| Static (bo)                           |       40.6 |             8.6  |           119 |                3.03 |           5.34 |         16.1   |          0 |              nan |             nan    |
| Library (bo)                          |       67   |             9.46 |           197 |                3.05 |           6.16 |          1.17  |          2 |              nan |             nan    |
| Library, true condition (bo)          |       65.5 |             8.82 |           192 |                3.04 |           6.11 |          1.17  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       65.8 |             8.14 |           193 |                3.04 |           6.16 |          6.77  |          2 |              nan |             nan    |
| Library + online update (gwo)         |       78.3 |            12.1  |           230 |                3.1  |           6.56 |          1.16  |        nan |                2 |               6.4  |
| Library + online update (bo)          |       67.7 |             9.87 |           199 |                3.06 |           6.43 |          1.25  |        nan |                2 |               6.36 |
| Raw GPS                               |      131   |            13.1  |           385 |                3.93 |           4.25 |        nan     |        nan |              nan |               7.15 |
| Baseline THETA0                       |      166   |             9.38 |           488 |                4.88 |           6.95 |          3.22  |          0 |              nan |               8.84 |
| Sage-Husa (adaptive R)                |      183   |            19.9  |           531 |               70.5  |          30.8  |          0.341 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      171   |            11.4  |           505 |                4.82 |           7.09 |          2.79  |         37 |              nan |             nan    |
| Static (llm)                          |       57.9 |             8.58 |           170 |                2.93 |           5.56 |         40.5   |          0 |              nan |             nan    |
| Library (llm)                         |       92   |            18.4  |           269 |                2.94 |           9.13 |         43.7   |          3 |              nan |             nan    |
| Library, true condition (llm)         |       54.5 |            19.9  |           158 |                2.91 |           9.1  |         40.8   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       96   |            16.1  |           282 |                2.93 |           7.76 |         55.3   |          4 |              nan |             nan    |
| Library + online update (llm)         |       85   |            18.9  |           249 |                2.94 |           9.15 |         43.4   |        nan |                2 |               5.92 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.77 |                     8.84 |                              5.58 |                 10.1 |
