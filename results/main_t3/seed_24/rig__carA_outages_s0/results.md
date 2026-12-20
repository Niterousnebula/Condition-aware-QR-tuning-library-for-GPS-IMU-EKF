# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       86   |            13.3  |           253 |                3.16 |           4.66 |          4.77  |          0 |              nan |             nan    |
| Library (gwo)                         |       50.7 |            10.6  |           148 |                3.01 |           5.9  |          1.15  |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       65.2 |            10.3  |           191 |                3.06 |           5.78 |          1.28  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       67.2 |            10.1  |           197 |                3.06 |           5.85 |          1.61  |          4 |              nan |             nan    |
| Static (bo)                           |       67.1 |             9.52 |           197 |                3.01 |           5.6  |         55.3   |          0 |              nan |             nan    |
| Library (bo)                          |       42.7 |            11.2  |           123 |                3    |           8.92 |          2.28  |          4 |              nan |             nan    |
| Library, true condition (bo)          |       56.8 |            10.5  |           166 |                3.04 |           8.72 |          2.25  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      103   |            11    |           303 |                3.38 |           8.89 |         56.7   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       54.3 |            14.2  |           158 |                3.03 |           6.31 |          1.02  |        nan |                2 |               6.59 |
| Library + online update (bo)          |       47.9 |            14.2  |           138 |                3.03 |           9.29 |          2.32  |        nan |                2 |               5.79 |
| Raw GPS                               |      131   |            13.2  |           385 |                3.93 |           4.2  |        nan     |        nan |              nan |               7.63 |
| Baseline THETA0                       |      148   |             9.28 |           434 |                5.05 |           7    |          3.32  |          0 |              nan |               8.84 |
| Sage-Husa (adaptive R)                |      185   |            21.7  |           536 |               72.7  |          30.8  |          0.345 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      154   |            14.4  |           454 |                4.99 |           7.28 |          2.81  |         35 |              nan |             nan    |
| Static (llm)                          |       72.4 |            15.6  |           210 |                3.22 |          12.4  |         13.2   |          0 |              nan |             nan    |
| Library (llm)                         |      148   |            18.3  |           434 |                2.91 |          11.7  |         14.4   |          4 |              nan |             nan    |
| Library, true condition (llm)         |      111   |            19    |           325 |                2.78 |           8.17 |         13.2   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      143   |            19.4  |           419 |                2.9  |          12    |         19.7   |          4 |              nan |             nan    |
| Library + online update (llm)         |      145   |            18.2  |           425 |                2.9  |          11.7  |         14.5   |        nan |                2 |               6.32 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.76 |                     8.84 |                              6.27 |                 10.1 |
