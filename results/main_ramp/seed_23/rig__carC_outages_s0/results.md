# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       60   |             13.6 |         123   |                4.74 |           7.12 |          5.53  |          0 |              nan |              nan   |
| Library (gwo)                         |      106   |             14.6 |         218   |                5.79 |           9.09 |          2.79  |          0 |              nan |              nan   |
| Library, true condition (gwo)         |      137   |             14.9 |         281   |                5.94 |           8.6  |          1.8   |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      106   |             14.6 |         218   |                5.79 |           8.22 |          2.96  |          0 |              nan |              nan   |
| Static (bo)                           |       38.6 |             14.4 |          77.9 |                5.64 |           7.91 |          0.792 |          0 |              nan |              nan   |
| Library (bo)                          |      117   |             13.1 |         242   |                3    |           6.95 |          0.237 |          0 |              nan |              nan   |
| Library, true condition (bo)          |      119   |             13.4 |         245   |                3    |           6.51 |          0.16  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      116   |             13   |         238   |                3.01 |           7.16 |          0.975 |          0 |              nan |              nan   |
| Library + online update (gwo)         |      106   |             14.6 |         218   |                5.76 |           9.08 |          2.75  |        nan |                1 |               12.3 |
| Library + online update (bo)          |      117   |             13.1 |         242   |                2.97 |           6.95 |          0.236 |        nan |                1 |               12.5 |
| Raw GPS                               |      138   |             12.1 |         285   |                2.67 |           5.75 |        nan     |        nan |              nan |               12.3 |
| Baseline THETA0                       |      291   |             14.8 |         601   |                6.61 |           9.66 |          2.79  |          0 |              nan |               13.3 |
| Sage-Husa (adaptive R)                |      241   |             22.8 |         488   |               53.2  |          58.8  |          1.68  |          0 |              nan |              nan   |
| Detector R (no tuning)                |      291   |             14.8 |         601   |                6.61 |           9.66 |          2.79  |          0 |              nan |              nan   |
| Static (llm)                          |      208   |             12.9 |         428   |                2.9  |           6.63 |         34.4   |          0 |              nan |              nan   |
| Library (llm)                         |      171   |             14   |         352   |                5.11 |           8.81 |          2.34  |          0 |              nan |              nan   |
| Library, true condition (llm)         |      170   |             15.3 |         350   |                5.07 |           8.48 |          1.93  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      170   |             14   |         350   |                5.12 |           7.83 |          2.37  |          0 |              nan |              nan   |
| Library + online update (llm)         |      171   |             14   |         352   |                5.11 |           8.81 |          2.34  |        nan |                1 |               13.2 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.99 |                     13.3 |                              14.2 |                 7.54 |
