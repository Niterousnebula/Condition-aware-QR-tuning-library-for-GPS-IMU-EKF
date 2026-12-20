# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       46.7 |             12.4 |         136   |                2.95 |           4.74 |          0.453 |          0 |              nan |             nan    |
| Library (gwo)                         |       64.6 |             16.6 |         188   |                2.84 |          10.1  |         43.4   |          4 |              nan |             nan    |
| Library, true condition (gwo)         |       68.8 |             19.9 |         200   |                2.86 |           8.76 |         28.2   |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |       65.6 |             13.9 |         191   |                2.84 |           8.61 |         52.8   |          4 |              nan |             nan    |
| Static (bo)                           |       58.6 |             12.9 |         172   |                2.96 |           4.98 |         11.1   |          0 |              nan |             nan    |
| Library (bo)                          |       41.5 |             16.9 |         118   |                2.85 |          11.2  |         48.3   |          4 |              nan |             nan    |
| Library, true condition (bo)          |       59.1 |             20.5 |         171   |                2.8  |           9.43 |         30.3   |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       38.5 |             15.3 |         109   |                2.84 |          10.8  |         55.6   |          4 |              nan |             nan    |
| Library + online update (gwo)         |       64.6 |             16.6 |         188   |                2.83 |          10.1  |         43.8   |        nan |                1 |               8.4  |
| Library + online update (bo)          |       41.5 |             16.9 |         118   |                2.85 |          11.2  |         47.7   |        nan |                1 |               9.92 |
| Raw GPS                               |      131   |             11.1 |         385   |                3.93 |           4.22 |        nan     |        nan |              nan |               7.35 |
| Baseline THETA0                       |      146   |             13.7 |         429   |                5.07 |           7.28 |          2.55  |          0 |              nan |               9.22 |
| Sage-Husa (adaptive R)                |      187   |             20.4 |         540   |               73.7  |          30.8  |          0.343 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      146   |             13.7 |         429   |                5.07 |           7.28 |          2.55  |          0 |              nan |             nan    |
| Static (llm)                          |       27.6 |             19.3 |          66.9 |                3.11 |          17.3  |         41.6   |          0 |              nan |             nan    |
| Library (llm)                         |       36   |             15.7 |         102   |                2.93 |           9.54 |         33.5   |          4 |              nan |             nan    |
| Library, true condition (llm)         |       38.2 |             18.7 |         109   |                2.88 |           8.24 |         22.9   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       29.9 |             13.9 |          84.5 |                2.88 |           7.98 |         40.6   |          4 |              nan |             nan    |
| Library + online update (llm)         |       36   |             15.7 |         102   |                2.93 |           9.55 |         33.2   |        nan |                1 |               8.18 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.86 |                     9.22 |                              7.84 |                 10.1 |
