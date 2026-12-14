# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       75.2 |            10.7  |           229 |                3.47 |           6.36 |          3.13  |          0 |              nan |             nan    |
| Library (gwo)                         |      163   |             9.64 |           499 |                7.16 |           8.5  |          4.31  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       98.5 |             7.56 |           300 |                7.33 |           9.07 |          5.29  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      183   |             9.19 |           560 |                7.07 |           8.48 |          7.45  |          4 |              nan |             nan    |
| Static (bo)                           |       43.6 |             9.74 |           132 |                3.83 |           6.84 |        105     |          0 |              nan |             nan    |
| Library (bo)                          |       89.6 |             8.03 |           273 |                6.59 |           8.63 |          2.21  |          5 |              nan |             nan    |
| Library, true condition (bo)          |       83.7 |             7.96 |           255 |                6.56 |           9.45 |          3.03  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       78.2 |             7.69 |           238 |                6.6  |           8.56 |          2.89  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      158   |            10.9  |           484 |                6.95 |           8.64 |          3.97  |        nan |                2 |               7.22 |
| Library + online update (bo)          |       85.6 |             7.72 |           261 |                6.57 |           8.76 |          2.05  |        nan |                2 |               7.06 |
| Raw GPS                               |        7   |            13.8  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.02 |
| Baseline THETA0                       |       70.2 |             9.02 |           214 |                4    |           6.89 |          1.14  |          0 |              nan |               6.13 |
| Detector R (no tuning)                |       71   |             8.36 |           216 |                3.96 |           7.06 |          0.738 |         37 |              nan |             nan    |
| Static (llm)                          |       45.5 |             7.7  |           137 |                6.02 |           8.27 |          6.08  |          0 |              nan |             nan    |
| Library (llm)                         |      124   |             9.82 |           379 |                7.31 |           8.45 |          6.53  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      111   |             7.43 |           338 |                7.44 |           9.26 |          5.54  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      125   |             9.74 |           382 |                7.32 |           8.6  |          7.03  |          4 |              nan |             nan    |
| Library + online update (llm)         |      120   |            10.8  |           367 |                7.34 |           8.56 |          5.77  |        nan |                2 |               9.39 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.01 |                     6.13 |                              5.57 |                  7.3 |
