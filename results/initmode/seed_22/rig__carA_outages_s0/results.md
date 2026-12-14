# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.05 |             16.8 |           nan |                3.93 |           4.2  |        nan     |        nan |              nan |               8.06 |
| Baseline THETA0                       |     151    |             10.7 |           445 |                5.07 |           7.12 |          3.56  |          0 |              nan |               8.99 |
| Detector R (no tuning)                |     162    |             13.8 |           477 |                4.93 |           7.26 |          2.83  |         38 |              nan |             nan    |
| Static (llm)                          |     104    |             10.4 |           305 |                2.92 |           5.73 |         54.4   |          0 |              nan |             nan    |
| Library (llm)                         |      81.8  |             15   |           240 |                3.17 |           5.78 |          1.08  |          6 |              nan |             nan    |
| Library, true condition (llm)         |      67.9  |             10   |           199 |                3.02 |           5.19 |          1.14  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      35.4  |             22.3 |           100 |                2.97 |           5.05 |          7.05  |          6 |              nan |             nan    |
| Library + online update (llm)         |      90.7  |             16.3 |           266 |                3.09 |           5.65 |          0.882 |        nan |                2 |               6.28 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             9.79 |                     8.99 |                              7.87 |                10.1  |       nan |
| Initialization mode (llm) |             8.49 |                     6.28 |                              5.9  |                 9.15 |         6 |
