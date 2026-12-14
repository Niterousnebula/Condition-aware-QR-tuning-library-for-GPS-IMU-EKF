# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |     129    |             5.28 |           392 |                9.33 |          14.1  |          9.64  |          0 |              nan |             nan    |
| Library (gwo)                         |      60.1  |             7.39 |           183 |                3.69 |           6.84 |          0.499 |          5 |              nan |             nan    |
| Library, true condition (gwo)         |      68.9  |             7.9  |           210 |                3.7  |           6.74 |          0.545 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      53.1  |             8.97 |           161 |                3.69 |           6.85 |          0.684 |          4 |              nan |             nan    |
| Static (bo)                           |      35.7  |            10.9  |           107 |                3.67 |           6.74 |          4.39  |          0 |              nan |             nan    |
| Library (bo)                          |      43.1  |             7.48 |           130 |                3.06 |           6.95 |          0.944 |          5 |              nan |             nan    |
| Library, true condition (bo)          |      49.4  |             8.17 |           150 |                3.12 |           6.89 |          1.07  |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |     162    |            14    |           494 |                3.07 |           6.39 |          5.56  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      61.4  |             5.52 |           187 |                3.72 |           7.12 |          0.345 |        nan |                2 |               6.5  |
| Library + online update (bo)          |      50.9  |             5.33 |           154 |                3.12 |           7.83 |          0.841 |        nan |                2 |               6.4  |
| Raw GPS                               |       7.78 |            16.9  |           nan |                2.56 |           5.74 |        nan     |        nan |              nan |               5.68 |
| Baseline THETA0                       |      62.7  |             9.78 |           191 |                4.04 |           7.09 |          1.45  |          0 |              nan |               6.82 |
| Detector R (no tuning)                |      70.8  |             7.49 |           216 |                3.98 |           7.28 |          0.874 |         38 |              nan |             nan    |
| Static (llm)                          |      83.2  |             6.26 |           253 |                5.74 |           8.63 |          0.586 |          0 |              nan |             nan    |
| Library (llm)                         |     212    |             6.19 |           648 |                8.26 |           9.43 |          8.4   |          5 |              nan |             nan    |
| Library, true condition (llm)         |     180    |             6.48 |           549 |                7.99 |          10.4  |          6.81  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     200    |             6.47 |           611 |                8.36 |           9.57 |          8.68  |          4 |              nan |             nan    |
| Library + online update (llm)         |     209    |             5.45 |           639 |                8.32 |           9.56 |          7.93  |        nan |                2 |               8.7  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             7.15 |                     6.82 |                              6.04 |                 7.26 |
