# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      23.3  |             12.4 |          66   |                2.99 |           4.97 |          16.3  |          0 |              nan |             nan    |
| Library (gwo)                         |     114    |             14   |         335   |                3.04 |           8.84 |           2.12 |          6 |              nan |             nan    |
| Library, true condition (gwo)         |      26.1  |             10.5 |          73.1 |                2.99 |           8.77 |           1.88 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |     150    |             13.7 |         441   |                3.21 |           8.93 |           3.23 |          6 |              nan |             nan    |
| Static (bo)                           |      64.4  |             10.5 |         189   |                2.96 |           5.48 |          15    |          0 |              nan |             nan    |
| Library (bo)                          |     136    |             31.4 |         398   |                2.96 |          10.2  |         117    |          6 |              nan |             nan    |
| Library, true condition (bo)          |      77.3  |             25.9 |         224   |                2.94 |           9.99 |          86    |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |     118    |             31.3 |         347   |                2.93 |           7.53 |         194    |          6 |              nan |             nan    |
| Library + online update (gwo)         |     106    |             14.8 |         310   |                3.08 |           8.71 |           1.95 |        nan |                2 |               5.62 |
| Library + online update (bo)          |      98.9  |             32.4 |         288   |                2.9  |          11.2  |         116    |        nan |                2 |              11.4  |
| Raw GPS                               |       8.05 |             16.8 |         nan   |                3.93 |           4.2  |         nan    |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |         445   |                5.07 |           7.12 |           3.56 |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |         477   |                4.93 |           7.26 |           2.83 |         38 |              nan |             nan    |
| Static (llm)                          |      94.8  |             11.1 |         279   |                2.92 |           5.23 |         139    |          0 |              nan |             nan    |
| Library (llm)                         |     118    |             13.2 |         347   |                3    |           8.58 |          16.5  |          6 |              nan |             nan    |
| Library, true condition (llm)         |      99.2  |             12.4 |         291   |                2.86 |           8.49 |          15.2  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     119    |             13.6 |         349   |                2.98 |           6.79 |          33.7  |          6 |              nan |             nan    |
| Library + online update (llm)         |     119    |             13   |         349   |                2.99 |           8.54 |          16.4  |        nan |                2 |               5.27 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.79 |                     8.99 |                              7.87 |                 10.1 |
