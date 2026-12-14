# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.5  |            16.2  |        nan    |                1.49 |           1.32 |       nan      |        nan |              nan |               5.02 |
| Baseline THETA0                       |       2.59 |             8.6  |          1.42 |                1.47 |           1.44 |        11.7    |          0 |              nan |               2.48 |
| Detector R (no tuning)                |       2.28 |             6.76 |          1.84 |                1.47 |           1.53 |         0.441  |         54 |              nan |             nan    |
| Static (llm)                          |       2.65 |             8.78 |          1.45 |                1.47 |           1.48 |         1.77   |          0 |              nan |             nan    |
| Library (llm)                         |       2.19 |             6.34 |          1.61 |                1.48 |           1.52 |         0.218  |          2 |              nan |             nan    |
| Library, true condition (llm)         |       2.11 |             6.34 |          1.59 |                1.48 |           1.38 |         0.239  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |       3.41 |            12    |          1.92 |                1.48 |           1.53 |         6.7    |          2 |              nan |             nan    |
| Library + online update (llm)         |       1.87 |             5.04 |          1.59 |                1.48 |           1.39 |         0.0714 |        nan |                2 |               3.99 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             1.1  |                     2.48 |                              1.52 |                0.751 |       nan |
| Initialization mode (llm) |             1.53 |                     3.99 |                              3.06 |                0.73  |         8 |
