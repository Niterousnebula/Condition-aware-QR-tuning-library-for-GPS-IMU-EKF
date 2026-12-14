# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |     120    |             9.62 |           246 |                6.14 |           7.73 |          0.812 |          0 |              nan |              nan   |
| Library (gwo)                         |     295    |            10.2  |           608 |                5.86 |           6.95 |          1.28  |          3 |              nan |              nan   |
| Library, true condition (gwo)         |     289    |            10.1  |           597 |                5.88 |           7.3  |          1.37  |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |     295    |             9.71 |           608 |                5.87 |           6.93 |          2.4   |          4 |              nan |              nan   |
| Static (bo)                           |     114    |             9.32 |           234 |                6.33 |           8.49 |          0.858 |          0 |              nan |              nan   |
| Library (bo)                          |     174    |            10.3  |           358 |                6.6  |           8.52 |          0.624 |          3 |              nan |              nan   |
| Library, true condition (bo)          |     194    |            11.5  |           400 |                6.74 |           8.94 |          0.655 |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |     227    |            10.4  |           468 |                6.79 |           8.47 |          3.77  |          4 |              nan |              nan   |
| Library + online update (gwo)         |     298    |             9.17 |           615 |                5.89 |           7    |          1.22  |        nan |                2 |               11.2 |
| Library + online update (bo)          |     181    |             9.38 |           374 |                6.43 |           8.27 |          0.541 |        nan |                2 |               11   |
| Raw GPS                               |       7.34 |            14.1  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |               11.3 |
| Baseline THETA0                       |     293    |             9.43 |           603 |                5.8  |           9.19 |          3.2   |          0 |              nan |               12.5 |
| Detector R (no tuning)                |     293    |             9.19 |           604 |                5.76 |           8.27 |          2.7   |         30 |              nan |              nan   |
| Static (llm)                          |     217    |             9.89 |           447 |                5.4  |           7.33 |          2.23  |          0 |              nan |              nan   |
| Library (llm)                         |     165    |            10.2  |           339 |                3.2  |           6.09 |          2.08  |          3 |              nan |              nan   |
| Library, true condition (llm)         |     159    |            11    |           327 |                3.26 |           6.22 |          2.34  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |     321    |            31.4  |           661 |                3.39 |           5.81 |         60.3   |          4 |              nan |              nan   |
| Library + online update (llm)         |     168    |             9.23 |           346 |                3.2  |           5.94 |          2     |        nan |                2 |               11.3 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.61 |                     12.5 |                              15.3 |                 7.54 |
