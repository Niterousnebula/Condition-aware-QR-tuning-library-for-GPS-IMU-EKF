# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      105   |             8.61 |    319        |                9.42 |          12.6  |         10.8   |          0 |              nan |             nan    |
| Library (gwo)                         |       71.5 |            11.9  |    218        |                3.79 |           6.71 |          0.54  |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       74.8 |            12.4  |    228        |                3.84 |           6.72 |          0.602 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       79.1 |            13    |    241        |                3.84 |           6.74 |          0.669 |          3 |              nan |             nan    |
| Static (bo)                           |       36.4 |            11.6  |    109        |                4.43 |           7.37 |          7.51  |          0 |              nan |             nan    |
| Library (bo)                          |       54.4 |            12.9  |    165        |                3.04 |           6.58 |          0.616 |          5 |              nan |             nan    |
| Library, true condition (bo)          |       57.8 |            13.5  |    176        |                3.1  |           6.53 |          0.7   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       53.1 |            14.8  |    161        |                3.01 |           6.19 |          1.25  |          3 |              nan |             nan    |
| Library + online update (gwo)         |       66.6 |             9.79 |    203        |                3.85 |           6.81 |          0.436 |        nan |                2 |               5.54 |
| Library + online update (bo)          |       41.4 |            10.2  |    125        |                2.9  |           6.7  |          0.483 |        nan |                2 |               5.25 |
| Raw GPS                               |       94   |            19.8  |    287        |                2.56 |           5.84 |        nan     |        nan |              nan |               5.99 |
| Baseline THETA0                       |       75.9 |            12.4  |    231        |                4.16 |           7.02 |          2.66  |          0 |              nan |               5.93 |
| Sage-Husa (adaptive R)                |      441   |            15.9  |      1.32e+03 |              223    |          58    |          1.24  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       67.1 |             9.06 |    204        |                4.09 |           7.19 |          0.916 |         36 |              nan |             nan    |
| Static (llm)                          |      157   |            12.6  |    481        |                4.32 |           7.2  |         30.3   |          0 |              nan |             nan    |
| Library (llm)                         |      179   |            10.9  |    546        |                7.81 |           9.84 |          8.96  |          5 |              nan |             nan    |
| Library, true condition (llm)         |      150   |            11.4  |    458        |                8.31 |          10.6  |          8.19  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      192   |            11.2  |    587        |                8.23 |           9.82 |         11.1   |          3 |              nan |             nan    |
| Library + online update (llm)         |      183   |             8.44 |    559        |                8    |           9.8  |          8.02  |        nan |                2 |              17.2  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.88 |                     5.93 |                              6.92 |                  7.2 |
