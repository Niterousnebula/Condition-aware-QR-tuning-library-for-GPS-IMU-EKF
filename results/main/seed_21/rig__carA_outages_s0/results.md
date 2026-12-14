# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      45.1  |            11.7  |         132   |                3.16 |           4.86 |          3.03  |          0 |              nan |             nan    |
| Library (gwo)                         |      53.5  |            12.2  |         157   |                3.02 |           5.77 |          1.01  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      68.5  |            10.8  |         201   |                3.07 |           5.67 |          1.07  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      79.3  |             9.91 |         233   |                3.1  |           5.69 |          1.58  |          4 |              nan |             nan    |
| Static (bo)                           |      77.2  |            11.7  |         227   |                3.11 |           4.91 |         20.5   |          0 |              nan |             nan    |
| Library (bo)                          |      34.5  |            13.4  |          98.7 |                3    |           7.7  |          1.95  |          3 |              nan |             nan    |
| Library, true condition (bo)          |      50.5  |            11.3  |         147   |                3.04 |           7.58 |          1.95  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      45.2  |            11.6  |         131   |                3.06 |           7.65 |          7.11  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      49.3  |            12.9  |         144   |                3.02 |           6.48 |          0.799 |        nan |                2 |               6.92 |
| Library + online update (bo)          |      27.1  |            14.5  |          75.8 |                3.01 |           8.24 |          1.73  |        nan |                2 |               6.62 |
| Raw GPS                               |       7.19 |            14.5  |         nan   |                3.93 |           4.2  |        nan     |        nan |              nan |               7.76 |
| Baseline THETA0                       |     177    |            11.3  |         522   |                4.74 |           7.2  |          3.7   |          0 |              nan |               8.77 |
| Detector R (no tuning)                |     174    |            10.6  |         512   |                4.78 |           7.72 |          2.77  |         46 |              nan |             nan    |
| Static (llm)                          |      33.5  |            11.9  |          95.8 |                3.02 |           8.62 |         77.9   |          0 |              nan |             nan    |
| Library (llm)                         |      63.2  |            12.1  |         185   |                3.11 |           5.69 |          1.53  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      69.7  |            10.8  |         204   |                3.13 |           5.61 |          1.61  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      98.9  |            13.6  |         291   |                3.09 |           4.94 |         19     |          4 |              nan |             nan    |
| Library + online update (llm)         |      61.5  |            12.8  |         180   |                3.11 |           6.36 |          1.3   |        nan |                2 |               7.09 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.74 |                     8.77 |                              8.18 |                 10.1 |
