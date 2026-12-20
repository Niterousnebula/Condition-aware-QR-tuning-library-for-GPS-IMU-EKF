# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |      104   |            17.3  |           214 |                3.32 |           5.82 |          8.57  |          0 |              nan |              nan   |
| Library (gwo)                         |      113   |            11.1  |           233 |                5.71 |           6.96 |          1.54  |          2 |              nan |              nan   |
| Library, true condition (gwo)         |      117   |            11.4  |           240 |                5.72 |           7.39 |          1.35  |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      110   |            12.9  |           227 |                5.69 |           6.93 |          1.67  |          2 |              nan |              nan   |
| Static (bo)                           |      145   |            10.6  |           298 |                6.51 |           8.82 |         16     |          0 |              nan |              nan   |
| Library (bo)                          |       88.6 |            10.3  |           182 |                4.03 |           6.65 |          2.79  |          2 |              nan |              nan   |
| Library, true condition (bo)          |       90.6 |            11.3  |           186 |                4.02 |           6.87 |          2.6   |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |       77.9 |            16.4  |           160 |                4.02 |           6.28 |          4.57  |          2 |              nan |              nan   |
| Library + online update (gwo)         |      113   |            11.1  |           233 |                5.7  |           6.96 |          1.55  |        nan |                2 |               11.1 |
| Library + online update (bo)          |       84.9 |            10.3  |           175 |                4.02 |           6.56 |          2.8   |        nan |                2 |               10.6 |
| Raw GPS                               |      138   |            17.5  |           285 |                2.67 |           5.28 |        nan     |        nan |              nan |               10.6 |
| Baseline THETA0                       |      293   |            16.1  |           603 |                5.74 |           9.52 |          2.8   |          0 |              nan |               12.4 |
| Sage-Husa (adaptive R)                |      224   |            23.3  |           454 |               44.2  |          54.6  |          0.865 |          0 |              nan |              nan   |
| Detector R (no tuning)                |      293   |            16.1  |           605 |                5.75 |           9.25 |          2.79  |          3 |              nan |              nan   |
| Static (llm)                          |       91.8 |             8.91 |           189 |                7.01 |           9.96 |         16.7   |          0 |              nan |              nan   |
| Library (llm)                         |      117   |            12.5  |           242 |                5.54 |           6.84 |          0.956 |          2 |              nan |              nan   |
| Library, true condition (llm)         |      121   |            11.7  |           249 |                5.54 |           7.11 |          0.837 |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      118   |            13.6  |           243 |                5.54 |           6.82 |          1     |          2 |              nan |              nan   |
| Library + online update (llm)         |      118   |            12.5  |           242 |                5.54 |           6.8  |          0.952 |        nan |                2 |               11.1 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |             9.52 |                     12.4 |                              17.7 |                 7.52 |
