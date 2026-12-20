# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       74.1 |             9.42 |    226        |                4.48 |           7.25 |          1.55  |          0 |              nan |             nan    |
| Library (gwo)                         |       68.3 |            12.4  |    208        |                5.59 |           8.17 |          3     |          5 |              nan |             nan    |
| Library, true condition (gwo)         |       63.6 |             9.29 |    193        |                5.62 |           9.23 |          4.36  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       32.8 |            10.1  |     97.8      |                5.57 |           7.73 |          6.05  |          4 |              nan |             nan    |
| Static (bo)                           |      162   |            11.7  |    495        |                3.07 |           6.13 |         43.6   |          0 |              nan |             nan    |
| Library (bo)                          |       59.6 |            12.8  |    181        |                3.43 |           7.78 |          2.22  |          5 |              nan |             nan    |
| Library, true condition (bo)          |       65.1 |             8.95 |    198        |                3.43 |           8.24 |          2.82  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      458   |            19.1  |      1.4e+03  |                3.48 |           7.11 |         11.8   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       68.2 |            12.6  |    207        |                5.61 |           8.13 |          2.94  |        nan |                1 |               6.32 |
| Library + online update (bo)          |       59.7 |            13.1  |    181        |                3.43 |           7.77 |          2.19  |        nan |                1 |               6.25 |
| Raw GPS                               |       93.9 |            12.5  |    287        |                2.56 |           5.75 |        nan     |        nan |              nan |               5.14 |
| Baseline THETA0                       |       66.7 |             8.94 |    203        |                4.08 |           7.02 |          0.931 |          0 |              nan |               6.04 |
| Sage-Husa (adaptive R)                |      543   |            23.5  |      1.58e+03 |              459    |         103    |          1.47  |          0 |              nan |             nan    |
| Detector R (no tuning)                |       67.9 |             8.84 |    207        |                4.06 |           7.03 |          0.852 |         22 |              nan |             nan    |
| Static (llm)                          |      121   |             9.85 |    368        |                5.93 |           8.72 |          6.52  |          0 |              nan |             nan    |
| Library (llm)                         |       74.7 |            16.5  |    227        |                3.18 |           8.68 |         11.1   |          5 |              nan |             nan    |
| Library, true condition (llm)         |       87.7 |             8.8  |    267        |                3.19 |           9.53 |         13     |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       66.3 |            15.6  |    201        |                3.14 |           6.3  |         57     |          4 |              nan |             nan    |
| Library + online update (llm)         |       75.2 |            17.2  |    228        |                3.18 |           8.64 |         11.2   |        nan |                1 |              13.8  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.96 |                     6.04 |                              5.25 |                 7.27 |
