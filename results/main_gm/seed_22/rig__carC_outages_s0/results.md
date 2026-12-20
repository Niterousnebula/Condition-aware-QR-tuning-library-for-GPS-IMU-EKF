# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       84.8 |             9.02 |    174        |                5.96 |           7.68 |          3.86  |          0 |              nan |             nan    |
| Library (gwo)                         |       92.8 |             9.54 |    191        |                5.31 |           7.14 |          1.74  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |      130   |            10.2  |    268        |                5.45 |           7.41 |          1.52  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       68.1 |            10.8  |    140        |                5.27 |           7.06 |          2.01  |          2 |              nan |             nan    |
| Static (bo)                           |       87.4 |            14.5  |    180        |                3.18 |           6.13 |          0.727 |          0 |              nan |             nan    |
| Library (bo)                          |       83.1 |             6.7  |    171        |                3.85 |           7.39 |         18.7   |          2 |              nan |             nan    |
| Library, true condition (bo)          |      138   |            11.7  |    284        |                3.83 |           9.05 |         16.3   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      111   |            13.6  |    229        |                3.87 |           7.14 |         44.4   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       92.8 |             9.54 |    191        |                5.31 |           7.14 |          1.72  |        nan |                1 |              11.2  |
| Library + online update (bo)          |       83.1 |             6.7  |    171        |                3.84 |           7.37 |         18.8   |        nan |                1 |              12.6  |
| Raw GPS                               |      138   |            14.3  |    285        |                2.67 |           5.62 |        nan     |        nan |              nan |               9.89 |
| Baseline THETA0                       |      291   |            13.2  |    599        |                6.35 |           9.55 |          2.75  |          0 |              nan |              11.8  |
| Sage-Husa (adaptive R)                |      242   |            20.5  |    491        |               48.1  |          60.4  |          1.29  |          0 |              nan |             nan    |
| Detector R (no tuning)                |      291   |            13.2  |    599        |                6.35 |           9.55 |          2.75  |          0 |              nan |             nan    |
| Static (llm)                          |      289   |            15.2  |    595        |                2.92 |           6.46 |          6.41  |          0 |              nan |             nan    |
| Library (llm)                         |      189   |             6.74 |    390        |                5.14 |           7.46 |         24.3   |          2 |              nan |             nan    |
| Library, true condition (llm)         |      665   |            14.6  |      1.37e+03 |                5.74 |           9.58 |         51.3   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      421   |            11.2  |    868        |                5.2  |           7.02 |         49.7   |          2 |              nan |             nan    |
| Library + online update (llm)         |      189   |             6.74 |    390        |                5.14 |           7.46 |         24.3   |        nan |                1 |              12.9  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.27 |                     11.8 |                              13.9 |                 7.53 |
