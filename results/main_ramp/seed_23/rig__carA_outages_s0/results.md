# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       52.1 |             17.1 |         152   |                3.23 |           5.06 |          0.457 |          0 |              nan |             nan    |
| Library (gwo)                         |       34.8 |             20   |          96.9 |                3.03 |          10.2  |          4.15  |          2 |              nan |             nan    |
| Library, true condition (gwo)         |      183   |             18.9 |         539   |                2.99 |           9.07 |          2.63  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       59.1 |             20   |         171   |                3.03 |          10.2  |          5.3   |          2 |              nan |             nan    |
| Static (bo)                           |       90.7 |             18.3 |         266   |                2.86 |           7.26 |         27.6   |          0 |              nan |             nan    |
| Library (bo)                          |       80.5 |             20.8 |         234   |                2.93 |          12    |         60.2   |          2 |              nan |             nan    |
| Library, true condition (bo)          |      133   |             19.9 |         391   |                2.91 |          10.8  |         25.6   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       66   |             19.8 |         192   |                2.86 |          10.3  |         87.5   |          2 |              nan |             nan    |
| Library + online update (gwo)         |       34.8 |             20   |          96.9 |                3.02 |          10.2  |          4.15  |        nan |                1 |               5.81 |
| Library + online update (bo)          |       80.5 |             20.8 |         234   |                2.96 |          11.9  |         58.4   |        nan |                1 |               6.36 |
| Raw GPS                               |      131   |             15.9 |         385   |                3.93 |           4.55 |        nan     |        nan |              nan |               6.54 |
| Baseline THETA0                       |      162   |             17.6 |         477   |                4.96 |           7.95 |          2.91  |          0 |              nan |               7.92 |
| Sage-Husa (adaptive R)                |      185   |             26.3 |         535   |               72.9  |          31.2  |          0.348 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      162   |             17.6 |         477   |                4.96 |           7.95 |          2.91  |          0 |              nan |             nan    |
| Static (llm)                          |      111   |             18   |         325   |                3.1  |           6.45 |         16.4   |          0 |              nan |             nan    |
| Library (llm)                         |      110   |             19.4 |         323   |                3.03 |           9.54 |         13.6   |          2 |              nan |             nan    |
| Library, true condition (llm)         |       53.5 |             19.7 |         155   |                2.83 |           8.59 |          7.36  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      110   |             19.2 |         322   |                3.03 |           8.77 |         15.6   |          2 |              nan |             nan    |
| Library + online update (llm)         |      110   |             19.4 |         323   |                3.03 |           9.54 |         13.5   |        nan |                1 |               5.57 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.56 |                     7.92 |                              7.22 |                 10.1 |
