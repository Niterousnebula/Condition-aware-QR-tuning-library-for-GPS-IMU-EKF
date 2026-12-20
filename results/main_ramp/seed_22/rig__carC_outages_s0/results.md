# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       40.3 |             17.6 |     80.7      |                5.57 |           9.72 |          2.49  |          0 |              nan |             nan    |
| Library (gwo)                         |      152   |             20   |    312        |                3.27 |           8.6  |          0.607 |          0 |              nan |             nan    |
| Library, true condition (gwo)         |      153   |             18.8 |    316        |                3.26 |           8.29 |          0.477 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      165   |             20   |    339        |                3.25 |           6.93 |          0.883 |          0 |              nan |             nan    |
| Static (bo)                           |      108   |             20.1 |    222        |                3.34 |           6.75 |          1.49  |          0 |              nan |             nan    |
| Library (bo)                          |      150   |             20.2 |    308        |                3.24 |           7.26 |          0.64  |          0 |              nan |             nan    |
| Library, true condition (bo)          |      170   |             20.1 |    350        |                3.15 |           6.68 |          0.239 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      204   |             20.2 |    420        |                3.91 |           8.62 |          4.81  |          0 |              nan |             nan    |
| Library + online update (gwo)         |      152   |             20   |    312        |                3.3  |           8.6  |          0.61  |        nan |                1 |               8.92 |
| Library + online update (bo)          |      150   |             20.2 |    308        |                3.27 |           7.26 |          0.644 |        nan |                1 |               9.07 |
| Raw GPS                               |      138   |             19.2 |    285        |                2.67 |           6.26 |        nan     |        nan |              nan |               8.75 |
| Baseline THETA0                       |      288   |             18.6 |    594        |                5.68 |          10.5  |          2.91  |          0 |              nan |              10.4  |
| Sage-Husa (adaptive R)                |      211   |             25.2 |    429        |               34.8  |          44.1  |          1.13  |          0 |              nan |             nan    |
| Detector R (no tuning)                |      288   |             18.6 |    594        |                5.68 |          10.5  |          2.91  |          0 |              nan |             nan    |
| Static (llm)                          |      608   |             20.4 |      1.25e+03 |                6.77 |           7.04 |          4.52  |          0 |              nan |             nan    |
| Library (llm)                         |      149   |             20.1 |    307        |                3.03 |           9.31 |          1.36  |          0 |              nan |             nan    |
| Library, true condition (llm)         |      151   |             17.8 |    310        |                3.04 |           8.9  |          1.15  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      146   |             20.2 |    301        |                2.93 |           6.98 |          2.66  |          0 |              nan |             nan    |
| Library + online update (llm)         |      149   |             20.1 |    307        |                3.03 |           9.31 |          1.36  |        nan |                1 |               9.86 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.68 |                     10.4 |                              13.2 |                 7.54 |
