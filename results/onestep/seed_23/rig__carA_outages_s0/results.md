# rig/carA_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |        5.8 |            10.4  |         nan   |                3.93 |           4.2  |        nan     |        nan |              nan |               8.62 |
| Baseline THETA0                       |      137   |             7.95 |         403   |                5.13 |           7.2  |          3.07  |          0 |              nan |               9.61 |
| Detector R (no tuning)                |      158   |             9.37 |         464   |                4.96 |           7.48 |          2.77  |         39 |              nan |             nan    |
| Static (llm)                          |       28   |             8.34 |          81.1 |                2.91 |           5.1  |          0.493 |          0 |              nan |             nan    |
| Library (llm)                         |      125   |            10.1  |         368   |                3.09 |           6.85 |          5.2   |          8 |              nan |             nan    |
| Library, true condition (llm)         |      105   |             8.67 |         309   |                3.11 |           6.43 |          5.09  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      116   |             9.26 |         342   |                3.1  |           6.66 |          6.26  |          6 |              nan |             nan    |
| Library + online update (llm)         |      127   |            10.9  |         374   |                3.09 |           7.38 |          5.12  |        nan |                1 |               7.93 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.95 |                     9.61 |                              8.09 |                 10.1 |
