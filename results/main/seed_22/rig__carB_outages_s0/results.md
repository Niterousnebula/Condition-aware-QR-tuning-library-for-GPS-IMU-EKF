# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      75.5  |             9.86 |           228 |                9.44 |          13    |          7.43  |          0 |              nan |             nan    |
| Library (gwo)                         |      68.5  |             7.94 |           208 |                5.67 |           8.41 |          2.56  |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      72.1  |             8.01 |           219 |                5.59 |           8.93 |          3.84  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      40.9  |            10.1  |           123 |                5.58 |           7.74 |          4.85  |          2 |              nan |             nan    |
| Static (bo)                           |     148    |            11.7  |           452 |                3.16 |           6.3  |        267     |          0 |              nan |             nan    |
| Library (bo)                          |      43.6  |             8.65 |           131 |                3.49 |           8.56 |          1.9   |          3 |              nan |             nan    |
| Library, true condition (bo)          |      57.6  |             8.86 |           175 |                3.44 |           8.13 |          2.6   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |     305    |             8.9  |           932 |                3.42 |           7.83 |          9.91  |          2 |              nan |             nan    |
| Library + online update (gwo)         |      68.4  |             7.94 |           208 |                5.69 |           8.32 |          2.52  |        nan |                2 |               8.84 |
| Library + online update (bo)          |      42.1  |             8.65 |           127 |                3.48 |           8.29 |          1.9   |        nan |                2 |              10.2  |
| Raw GPS                               |       7.31 |            15.1  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               6.28 |
| Baseline THETA0                       |      70.6  |            10.1  |           215 |                3.97 |           6.91 |          0.986 |          0 |              nan |               6.39 |
| Detector R (no tuning)                |      67.4  |             9.43 |           205 |                3.94 |           7.02 |          0.732 |         37 |              nan |             nan    |
| Static (llm)                          |      68.2  |             7.99 |           207 |                5.8  |           8.05 |         10.8   |          0 |              nan |             nan    |
| Library (llm)                         |      48.5  |             9.68 |           146 |                3.12 |           8.51 |         10.6   |          5 |              nan |             nan    |
| Library, true condition (llm)         |      31.5  |             8.02 |            93 |                3.13 |           9.17 |         11.9   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      52.8  |            11.2  |           160 |                3.1  |           6.44 |         53     |          4 |              nan |             nan    |
| Library + online update (llm)         |      47    |             9.03 |           142 |                3.12 |           8.56 |         10.4   |        nan |                2 |              12.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             6.95 |                     6.39 |                              7.29 |                 7.14 |
