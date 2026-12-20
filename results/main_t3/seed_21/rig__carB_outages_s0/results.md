# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       40.2 |             9.61 |    121        |                3.44 |           7.39 |           9.99 |          0 |              nan |             nan    |
| Library (gwo)                         |       34.3 |             7.73 |    103        |                4.21 |           8.2  |           1.13 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       38.3 |             7.88 |    115        |                4.2  |           8.16 |           1.24 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       24.4 |             8.67 |     71.6      |                4.23 |           7.39 |           2.32 |          4 |              nan |             nan    |
| Static (bo)                           |      172   |            11    |    524        |                3.16 |           7.68 |          64.4  |          0 |              nan |             nan    |
| Library (bo)                          |       32.7 |             8.04 |     97.5      |                3.05 |           7.91 |           1.18 |          5 |              nan |             nan    |
| Library, true condition (bo)          |       36.6 |             7.96 |    110        |                3.08 |           7.68 |           1.13 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      174   |            16.4  |    530        |                3.1  |           6.76 |           7.01 |          4 |              nan |             nan    |
| Library + online update (gwo)         |       34.7 |             7.45 |    104        |                4.22 |           8.16 |           1.07 |        nan |                2 |               6.26 |
| Library + online update (bo)          |       31   |             7.78 |     92.3      |                3.01 |           7.77 |           1.09 |        nan |                2 |               6.19 |
| Raw GPS                               |       94   |            12    |    287        |                2.56 |           7.65 |         nan    |        nan |              nan |               4.7  |
| Baseline THETA0                       |       57.2 |             8.95 |    174        |                4.01 |           7.71 |           1.41 |          0 |              nan |               5.71 |
| Sage-Husa (adaptive R)                |      482   |            17.2  |      1.45e+03 |              221    |          58.1  |           1.23 |          0 |              nan |             nan    |
| Detector R (no tuning)                |       56.9 |             8.57 |    173        |                3.99 |           7.78 |           1.02 |         36 |              nan |             nan    |
| Static (llm)                          |       38.8 |             8.36 |    117        |                4.56 |           7.93 |           4.31 |          0 |              nan |             nan    |
| Library (llm)                         |       58.2 |             7.49 |    176        |                4.22 |           8.51 |           1.72 |          5 |              nan |             nan    |
| Library, true condition (llm)         |       61.7 |             7.74 |    187        |                4.2  |           8.48 |           2.25 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       21.8 |             8.06 |     63.5      |                4.22 |           7.39 |           2.81 |          4 |              nan |             nan    |
| Library + online update (llm)         |       58.5 |             7.43 |    177        |                4.22 |           8.57 |           1.69 |        nan |                2 |               7.12 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.77 |                     5.71 |                              6.08 |                 7.12 |
