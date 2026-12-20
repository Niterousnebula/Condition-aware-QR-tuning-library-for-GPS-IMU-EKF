# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       89.5 |            10.7  |         184   |                3.42 |           5.8  |          0.944 |          0 |              nan |              nan   |
| Library (gwo)                         |      105   |            10.9  |         217   |                4.48 |           6.77 |          4.56  |          2 |              nan |              nan   |
| Library, true condition (gwo)         |       70.8 |            11.7  |         145   |                4.4  |           7.24 |          4.4   |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |       37   |            12.1  |          75.1 |                4.45 |           6.06 |          6.73  |          2 |              nan |              nan   |
| Static (bo)                           |      158   |            10.9  |         326   |                3.61 |           5.88 |         29.1   |          0 |              nan |              nan   |
| Library (bo)                          |      148   |            10.7  |         305   |                5.23 |           8.37 |         26.2   |          2 |              nan |              nan   |
| Library, true condition (bo)          |       37.7 |            11.6  |          75.9 |                5.31 |           9.57 |         28.3   |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      217   |            14.2  |         447   |                5.13 |           6.82 |         59.5   |          2 |              nan |              nan   |
| Library + online update (gwo)         |      108   |            10.9  |         222   |                4.48 |           6.76 |          4.52  |        nan |                2 |               11.5 |
| Library + online update (bo)          |      154   |            10.7  |         317   |                5.22 |           8.4  |         25.9   |        nan |                2 |               11.7 |
| Raw GPS                               |      138   |             9.04 |         285   |                2.67 |           5.39 |        nan     |        nan |              nan |               10.6 |
| Baseline THETA0                       |      290   |            12.4  |         597   |                5.99 |           9.31 |          2.84  |          0 |              nan |               12.5 |
| Sage-Husa (adaptive R)                |      224   |            22.9  |         456   |               40.2  |          49    |          1.29  |          0 |              nan |              nan   |
| Detector R (no tuning)                |      289   |            12.4  |         597   |                5.99 |           9.29 |          2.84  |          3 |              nan |              nan   |
| Static (llm)                          |      257   |            11.3  |         530   |                5.06 |           6.25 |         17.1   |          0 |              nan |              nan   |
| Library (llm)                         |      177   |            11    |         365   |                3.19 |           5.92 |          1.09  |          2 |              nan |              nan   |
| Library, true condition (llm)         |      181   |            11.8  |         372   |                3.2  |           5.92 |          0.998 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      204   |            11.2  |         420   |                3.23 |           5.67 |          1.55  |          2 |              nan |              nan   |
| Library + online update (llm)         |      177   |            11    |         366   |                3.19 |           5.91 |          1.09  |        nan |                2 |               11   |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.59 |                     12.5 |                              13.7 |                 7.52 |
