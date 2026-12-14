# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        8.9 |            18.4  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |              10.1  |
| Baseline THETA0                       |      289   |            11.9  |           596 |                6.17 |           9.48 |          3.76  |          0 |              nan |              10.5  |
| Detector R (no tuning)                |      290   |            10.1  |           599 |                6    |           8.12 |          2.68  |         26 |              nan |             nan    |
| Static (llm)                          |      146   |             7.76 |           300 |                6.96 |           8.47 |         12.3   |          0 |              nan |             nan    |
| Library (llm)                         |      214   |             8.27 |           442 |                4.36 |           5.86 |          1.04  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      222   |             7.43 |           457 |                4.53 |           6.05 |          1.17  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      214   |             9.61 |           442 |                4.48 |           5.64 |          2.37  |          3 |              nan |             nan    |
| Library + online update (llm)         |      216   |             8.54 |           446 |                4.37 |           5.45 |          0.807 |        nan |                2 |               9.73 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             8.71 |                    10.5  |                             14.6  |                 7.53 |       nan |
| Initialization mode (llm) |             9.31 |                     9.73 |                              7.87 |                 9.07 |         7 |
