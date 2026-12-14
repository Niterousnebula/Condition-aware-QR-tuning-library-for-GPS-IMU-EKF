# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       94.7 |            11.7  |           195 |                4.15 |           6.27 |          1.53  |          0 |              nan |              nan   |
| Library (gwo)                         |      129   |             7.69 |           266 |                4.84 |           6.61 |          0.754 |          3 |              nan |              nan   |
| Library, true condition (gwo)         |      134   |             7.83 |           277 |                4.88 |           6.81 |          0.869 |          2 |              nan |              nan   |
| Library, no plausibility filter (gwo) |      121   |             8.95 |           250 |                4.82 |           6.48 |          1.46  |          4 |              nan |              nan   |
| Static (bo)                           |      143   |             8.5  |           294 |                5.35 |           7.13 |          2.34  |          0 |              nan |              nan   |
| Library (bo)                          |      127   |             8.15 |           262 |                4.9  |           6.63 |          1.37  |          3 |              nan |              nan   |
| Library, true condition (bo)          |      129   |             8.7  |           265 |                4.92 |           7.01 |          1.57  |          2 |              nan |              nan   |
| Library, no plausibility filter (bo)  |      124   |             9.49 |           255 |                4.89 |           6.46 |          3.17  |          4 |              nan |              nan   |
| Library + online update (gwo)         |      127   |             7.2  |           262 |                4.8  |           6.73 |          0.69  |        nan |                2 |               10.2 |
| Library + online update (bo)          |      127   |             7.6  |           261 |                4.87 |           6.68 |          1.29  |        nan |                2 |               10.2 |
| Raw GPS                               |        7.6 |            14.8  |           nan |                2.67 |           5.23 |        nan     |        nan |              nan |               11.1 |
| Baseline THETA0                       |      286   |             9.09 |           590 |                5.7  |           9.48 |          3.27  |          0 |              nan |               11.7 |
| Detector R (no tuning)                |      284   |             8.37 |           586 |                5.73 |           9.08 |          2.88  |         19 |              nan |              nan   |
| Static (llm)                          |      113   |            13.6  |           233 |                5.34 |           6.27 |         53.5   |          0 |              nan |              nan   |
| Library (llm)                         |      230   |             7.24 |           474 |                7.02 |           9.62 |          2.14  |          3 |              nan |              nan   |
| Library, true condition (llm)         |      285   |             8.14 |           587 |                6.87 |          10.3  |          2.39  |          2 |              nan |              nan   |
| Library, no plausibility filter (llm) |      225   |             6.57 |           464 |                6.99 |           9.89 |          2.3   |          4 |              nan |              nan   |
| Library + online update (llm)         |      217   |             6.81 |           447 |                6.99 |           9.55 |          2.19  |        nan |                2 |               10.8 |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              9.2 |                     11.7 |                              13.8 |                 7.47 |
