# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       70.3 |             7.33 |    214        |                5.11 |           8.06 |          3.88  |          0 |              nan |             nan    |
| Library (gwo)                         |       34.1 |             7.85 |    102        |                3.7  |           6.78 |          0.506 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       50.2 |             8.66 |    152        |                3.71 |           6.78 |          0.562 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       22.6 |             9.3  |     66.3      |                3.71 |           6.78 |          0.651 |          4 |              nan |             nan    |
| Static (bo)                           |       25.3 |            10.6  |     74.7      |                3.96 |           6.82 |         23.9   |          0 |              nan |             nan    |
| Library (bo)                          |       35.6 |             8.17 |    107        |                3.31 |           6.89 |          0.854 |          5 |              nan |             nan    |
| Library, true condition (bo)          |       32.7 |             9.05 |     97.9      |                3.39 |           6.93 |          0.974 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       56.6 |             9.39 |    172        |                3.32 |           6.51 |          1.78  |          4 |              nan |             nan    |
| Library + online update (gwo)         |       29.9 |             5.34 |     89.4      |                3.74 |           7.18 |          0.379 |        nan |                2 |               6.31 |
| Library + online update (bo)          |       18   |             5.37 |     51.3      |                3.46 |           7.51 |          0.814 |        nan |                2 |               6.2  |
| Raw GPS                               |       94   |            17    |    287        |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |       62.7 |             9.78 |    191        |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Sage-Husa (adaptive R)                |      496   |            22.1  |      1.47e+03 |              338    |          77.7  |          1.35  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       70.8 |             7.49 |    216        |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |      105   |             5.64 |    321        |                6.58 |           8.87 |          8.35  |          0 |              nan |             nan    |
| Library (llm)                         |      169   |             6.72 |    515        |                3.54 |           7.9  |          6.78  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      137   |             7.12 |    420        |                3.61 |           8.33 |          8.07  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      154   |            10.9  |    470        |                3.55 |           6.8  |         11.5   |          4 |              nan |             nan    |
| Library + online update (llm)         |      167   |             5.35 |    510        |                3.54 |           8    |          6.64  |        nan |                2 |               8.25 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
