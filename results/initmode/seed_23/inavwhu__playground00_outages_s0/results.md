# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.3  |            15.5  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               4.86 |
| Baseline THETA0                       |       2.93 |             7.81 |          6.5  |                1.53 |           1.41 |        11.9    |          0 |              nan |               1.93 |
| Detector R (no tuning)                |       2.08 |             5.78 |          2.76 |                1.46 |           1.38 |         0.696  |         58 |              nan |             nan    |
| Static (llm)                          |       2.82 |             8.31 |          5.19 |                1.44 |           1.39 |         1.29   |          0 |              nan |             nan    |
| Library (llm)                         |       2.13 |             6.59 |          1.69 |                1.48 |           1.33 |         0.159  |          3 |              nan |             nan    |
| Library, true condition (llm)         |       2.12 |             6.53 |          1.7  |                1.48 |           1.33 |         0.161  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      10.8  |            41.7  |          1.74 |                1.48 |           1.94 |        11.9    |          4 |              nan |             nan    |
| Library + online update (llm)         |       1.88 |             5.3  |          1.65 |                1.48 |           1.32 |         0.0761 |        nan |                2 |               1.84 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |            0.965 |                     1.93 |                              1.6  |                0.75  |       nan |
| Initialization mode (llm) |            0.93  |                     1.84 |                              1.69 |                0.729 |         8 |
