# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      144   |             8.34 |    297        |                5.59 |           6.68 |          28.7  |          0 |              nan |             nan    |
| Library (gwo)                         |      581   |             9.55 |      1.2e+03  |               15    |          22.7  |          46.7  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      275   |             8.11 |    560        |               69.3  |          54.9  |         108    |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      581   |             9.17 |      1.2e+03  |               14.9  |          22.5  |          47    |          3 |              nan |             nan    |
| Static (bo)                           |      145   |             6.75 |    299        |                6.53 |           7.51 |           0.49 |          0 |              nan |             nan    |
| Library (bo)                          |      399   |            10.3  |    823        |                4.11 |           7.41 |          13.9  |          3 |              nan |             nan    |
| Library, true condition (bo)          |      207   |            10.7  |    426        |                4.2  |           8.48 |          14.8  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      287   |            15.4  |    591        |                4.05 |           6.25 |          95.7  |          3 |              nan |             nan    |
| Library + online update (gwo)         |      588   |             9.77 |      1.21e+03 |               14    |          18.6  |          47    |        nan |                2 |               9.75 |
| Library + online update (bo)          |      399   |            10.1  |    823        |                4.12 |           6.73 |          13.6  |        nan |                2 |               9.8  |
| Raw GPS                               |        8.9 |            18.4  |    nan        |                2.67 |           5.23 |         nan    |        nan |              nan |              10.1  |
| Baseline THETA0                       |      289   |            11.9  |    596        |                6.17 |           9.48 |           3.76 |          0 |              nan |              10.5  |
| Detector R (no tuning)                |      290   |            10.1  |    599        |                6    |           8.12 |           2.68 |         26 |              nan |             nan    |
| Static (llm)                          |      146   |             7.35 |    301        |                6.74 |           7.93 |          15    |          0 |              nan |             nan    |
| Library (llm)                         |       31.6 |             9.31 |     64        |                4.06 |           6.87 |           6.1  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      145   |             7.66 |    299        |                4.03 |           7.45 |           6.86 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      109   |            10.4  |    224        |                4.14 |           6.3  |          25.8  |          3 |              nan |             nan    |
| Library + online update (llm)         |       26.4 |            10.4  |     53        |                4.05 |           6.61 |           5.78 |        nan |                2 |              10    |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
