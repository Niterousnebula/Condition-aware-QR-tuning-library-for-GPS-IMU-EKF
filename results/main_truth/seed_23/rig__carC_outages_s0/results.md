# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      147   |             7.69 |         303   |                6.02 |           6.96 |         19.8   |          0 |              nan |             nan    |
| Library (gwo)                         |      229   |             8.05 |         471   |               14.1  |          10.7  |         10.5   |          3 |              nan |             nan    |
| Library, true condition (gwo)         |      257   |             8.03 |         530   |               19.4  |           9.5  |          8.98  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      232   |             7.81 |         477   |               14.1  |          10.7  |         10.5   |          3 |              nan |             nan    |
| Static (bo)                           |      143   |             6.81 |         295   |                6.81 |           7.97 |          1.01  |          0 |              nan |             nan    |
| Library (bo)                          |      134   |             8.63 |         276   |                5.9  |           6.96 |          0.476 |          3 |              nan |             nan    |
| Library, true condition (bo)          |      140   |            10    |         288   |                5.93 |           6.71 |          0.544 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      130   |             8.97 |         268   |                5.89 |           6.96 |          0.703 |          3 |              nan |             nan    |
| Library + online update (gwo)         |      263   |             8.28 |         543   |               13.4  |           9.99 |         10     |        nan |                2 |               9.53 |
| Library + online update (bo)          |      134   |             7.5  |         275   |                5.83 |           6.52 |          0.258 |        nan |                2 |               9.47 |
| Raw GPS                               |      138   |            17.5  |         285   |                2.67 |           5.79 |        nan     |        nan |              nan |              10.1  |
| Baseline THETA0                       |      289   |            11.9  |         596   |                6.17 |           9.48 |          3.76  |          0 |              nan |              10.5  |
| Sage-Husa (adaptive R)                |      218   |            17.6  |         441   |               44.1  |          60.3  |          1.09  |          0 |              nan |             nan    |
| Detector R (no tuning)                |      290   |            10.1  |         599   |                6    |           8.12 |          2.68  |         26 |              nan |             nan    |
| Static (llm)                          |      140   |             7.39 |         287   |                6.86 |           8.03 |          9.64  |          0 |              nan |             nan    |
| Library (llm)                         |       47.7 |             9.04 |          97.6 |                4.11 |           6.91 |          8.01  |          3 |              nan |             nan    |
| Library, true condition (llm)         |      126   |             7.53 |         261   |                4.04 |           7.78 |          9.11  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      180   |            10    |         372   |                4.07 |           6.09 |         40.2   |          3 |              nan |             nan    |
| Library + online update (llm)         |       44.4 |            10.1  |          90.8 |                4.1  |           6.66 |          7.71  |        nan |                2 |               9.23 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             8.71 |                     10.5 |                              14.6 |                 7.53 |
