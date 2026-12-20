# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       30.8 |            14.4  |     91.6      |                3.12 |           6.14 |          4.26  |          0 |              nan |             nan    |
| Library (gwo)                         |      215   |            10    |    658        |                8.24 |           9.25 |          6.85  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |      161   |             9.34 |    492        |                8.41 |          10.2  |          5.11  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      211   |             9.88 |    643        |                8.26 |           9.38 |          6.87  |          4 |              nan |             nan    |
| Static (bo)                           |       94.5 |            12.2  |    288        |                3.4  |           6.34 |         98.1   |          0 |              nan |             nan    |
| Library (bo)                          |       42   |            10.3  |    127        |                3.05 |           7.18 |          1.15  |          5 |              nan |             nan    |
| Library, true condition (bo)          |       54   |            10    |    164        |                3.1  |           7.2  |          1.22  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      113   |            11.4  |    345        |                3.07 |           6.3  |          3.62  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      212   |             9.67 |    647        |                8.06 |           9.68 |          5.95  |        nan |                2 |               8.52 |
| Library + online update (bo)          |       16.6 |             9.81 |     46        |                3.06 |           7.36 |          1.14  |        nan |                2 |               6.9  |
| Raw GPS                               |       93.9 |            13.8  |    287        |                2.56 |           5.73 |        nan     |        nan |              nan |               5.37 |
| Baseline THETA0                       |       67.1 |            10.1  |    204        |                4.07 |           7    |          1.13  |          0 |              nan |               5.85 |
| Sage-Husa (adaptive R)                |      496   |            20.1  |      1.48e+03 |              299    |          69    |          1.28  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       70.8 |             9.96 |    215        |                4.01 |           7.03 |          0.835 |         31 |              nan |             nan    |
| Static (llm)                          |      127   |            11.9  |    388        |                3.6  |           6.68 |         31.5   |          0 |              nan |             nan    |
| Library (llm)                         |      209   |            11.8  |    639        |                3.25 |           6.3  |          0.352 |          5 |              nan |             nan    |
| Library, true condition (llm)         |      204   |            10.2  |    622        |                3.15 |           6.11 |          0.288 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       58.8 |            16.4  |    178        |                2.51 |           6.06 |          1.55  |          4 |              nan |             nan    |
| Library + online update (llm)         |      190   |            11.6  |    580        |                3.16 |           6.35 |          0.312 |        nan |                2 |               6.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.89 |                     5.85 |                               6.1 |                 7.23 |
