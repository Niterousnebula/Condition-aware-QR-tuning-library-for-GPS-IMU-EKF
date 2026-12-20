# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       94   |             13.8 |         193   |                3.3  |           6.89 |         1.16   |          0 |              nan |             nan    |
| Library (gwo)                         |      149   |             13.3 |         306   |                3.54 |           7.54 |         0.989  |          0 |              nan |             nan    |
| Library, true condition (gwo)         |      150   |             13.2 |         309   |                3.53 |           6.46 |         0.805  |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      143   |             13.3 |         295   |                3.55 |           6.4  |         1.09   |          0 |              nan |             nan    |
| Static (bo)                           |      128   |             13.5 |         263   |                6.33 |           7.68 |        14.4    |          0 |              nan |             nan    |
| Library (bo)                          |      156   |             14   |         322   |                2.96 |           6.84 |         0.128  |          0 |              nan |             nan    |
| Library, true condition (bo)          |      159   |             13.5 |         329   |                2.96 |           6.04 |         0.0958 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |       43.9 |             14   |          89.3 |                3.38 |           7.46 |         0.443  |          0 |              nan |             nan    |
| Library + online update (gwo)         |      149   |             13.3 |         306   |                3.59 |           7.55 |         0.988  |        nan |                1 |              10.3  |
| Library + online update (bo)          |      156   |             14   |         322   |                2.95 |           6.84 |         0.128  |        nan |                1 |              10.3  |
| Raw GPS                               |      138   |             13.2 |         285   |                2.67 |           5.82 |       nan      |        nan |              nan |               9.95 |
| Baseline THETA0                       |      295   |             14.3 |         607   |                6.19 |           9.38 |         2.64   |          0 |              nan |              11.9  |
| Sage-Husa (adaptive R)                |      247   |             24   |         501   |               50.7  |          55.6  |         1.67   |          0 |              nan |             nan    |
| Detector R (no tuning)                |      295   |             14.3 |         607   |                6.19 |           9.38 |         2.64   |          0 |              nan |             nan    |
| Static (llm)                          |      115   |             13.3 |         237   |                2.98 |           6.92 |        15.7    |          0 |              nan |             nan    |
| Library (llm)                         |      264   |             13.3 |         545   |                6.1  |           7.98 |         6.4    |          0 |              nan |             nan    |
| Library, true condition (llm)         |      260   |             16.3 |         535   |                6.09 |           8.97 |         5.21   |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      264   |             13.3 |         544   |                6.1  |           7.86 |         6.99   |          0 |              nan |             nan    |
| Library + online update (llm)         |      264   |             13.3 |         545   |                6.1  |           7.98 |         6.39   |        nan |                1 |              11.6  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.32 |                     11.9 |                              13.5 |                 7.55 |
