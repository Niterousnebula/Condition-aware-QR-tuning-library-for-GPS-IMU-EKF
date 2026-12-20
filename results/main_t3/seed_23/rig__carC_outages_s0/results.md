# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       26.7 |             7.68 |          53.7 |                5.54 |           7.12 |          25.7  |          0 |              nan |              nan   |
| Library (gwo)                         |      332   |             7.69 |         685   |               10.8  |          14.3  |          18.2  |          4 |              nan |              nan   |
| Library, true condition (gwo)         |      318   |             8.13 |         656   |               18.7  |          13.8  |          17.2  |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      362   |             9.27 |         747   |               11.2  |          13    |          17.3  |          4 |              nan |              nan   |
| Static (bo)                           |       53.6 |             7.41 |         110   |                6.3  |           8.1  |          22.2  |          0 |              nan |              nan   |
| Library (bo)                          |      152   |             8.09 |         314   |                4.08 |           7.74 |          14.2  |          4 |              nan |              nan   |
| Library, true condition (bo)          |      162   |             8.55 |         335   |                4.08 |           8.59 |          15.1  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      130   |             6.81 |         268   |                4.18 |           6.14 |          59.5  |          4 |              nan |              nan   |
| Library + online update (gwo)         |      333   |             7.75 |         685   |               10.6  |          16.7  |          20.3  |        nan |                1 |               11.3 |
| Library + online update (bo)          |      152   |             8.17 |         312   |                4.08 |           7.7  |          14    |        nan |                1 |               11.7 |
| Raw GPS                               |      138   |            13.7  |         285   |                2.67 |           5.42 |         nan    |        nan |              nan |               10.8 |
| Baseline THETA0                       |      291   |             9.32 |         599   |                6.12 |           9.34 |           3.03 |          0 |              nan |               12.1 |
| Sage-Husa (adaptive R)                |      234   |            16    |         473   |               44.5  |          59.7  |           1.07 |          0 |              nan |              nan   |
| Detector R (no tuning)                |      288   |             7.87 |         595   |                6.1  |           9.08 |           2.63 |         22 |              nan |              nan   |
| Static (llm)                          |       43.7 |             7.69 |          89   |                6.67 |           8.19 |          15    |          0 |              nan |              nan   |
| Library (llm)                         |      149   |             7.86 |         307   |                4.23 |           7.32 |           6.27 |          4 |              nan |              nan   |
| Library, true condition (llm)         |      159   |             8.02 |         328   |                4.44 |           7.65 |           6.6  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      163   |             6.24 |         337   |                4.32 |           6.08 |          12    |          4 |              nan |              nan   |
| Library + online update (llm)         |      148   |             7.9  |         306   |                4.25 |           7.28 |           6.25 |        nan |                1 |               12.7 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.43 |                     12.1 |                                15 |                 7.55 |
