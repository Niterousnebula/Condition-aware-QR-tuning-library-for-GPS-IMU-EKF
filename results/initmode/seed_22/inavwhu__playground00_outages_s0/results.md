# inavwhu/playground00_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       4.26 |            15.3  |        nan    |                1.49 |           1.32 |        nan     |        nan |              nan |               4.69 |
| Baseline THETA0                       |       2.88 |             8.74 |          4.79 |                1.5  |           1.44 |         11.8   |          0 |              nan |               2.24 |
| Detector R (no tuning)                |       3.58 |            12.9  |          1.97 |                1.49 |           1.43 |          0.45  |         57 |              nan |             nan    |
| Static (llm)                          |       2.58 |             8.39 |          1.63 |                1.45 |           1.49 |          0.512 |          0 |              nan |             nan    |
| Library (llm)                         |       2.08 |             6.02 |          1.88 |                1.48 |           1.42 |          0.156 |          2 |              nan |             nan    |
| Library, true condition (llm)         |       1.86 |             5.02 |          1.88 |                1.48 |           1.34 |          0.144 |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      23.8  |            88.6  |          2.82 |                1.49 |           8.51 |          7.26  |          2 |              nan |             nan    |
| Library + online update (llm)         |       2.04 |             5.75 |          1.88 |                1.48 |           1.44 |          0.123 |        nan |                2 |               1.48 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |            1.04  |                     2.24 |                             1.32  |                0.745 |       nan |
| Initialization mode (llm) |            0.857 |                     1.48 |                             0.824 |                0.736 |         8 |
