# rig/carB_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Raw GPS                               |       8.39 |             19.2 |     nan       |                2.56 |           5.74 |        nan     |        nan |              nan |               4.58 |
| Baseline THETA0                       |      61    |             11.3 |     185       |                4.18 |           7.21 |          1.54  |          0 |              nan |               6.32 |
| Detector R (no tuning)                |      63.6  |             15   |     193       |                4    |           7.32 |          0.868 |         40 |              nan |             nan    |
| Static (llm)                          |      98.4  |             28.1 |     299       |                4.18 |           6.62 |         54.9   |          0 |              nan |             nan    |
| Library (llm)                         |      40.4  |             10.3 |     121       |                4.23 |           8.51 |          5.42  |          4 |              nan |             nan    |
| Library, true condition (llm)         |      50.2  |             10.4 |     151       |                4.63 |           9.24 |          7.27  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |     393    |             20.5 |       1.2e+03 |                4.26 |           7.56 |         38.5   |          4 |              nan |             nan    |
| Library + online update (llm)         |      36    |             16.8 |     106       |                4.32 |           8.97 |          5.24  |        nan |                2 |               7.69 |

## Training part (initialization period)

| method                    |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |   tunings |
|:--------------------------|-----------------:|-------------------------:|----------------------------------:|---------------------:|----------:|
| THETA0                    |             6.99 |                     6.32 |                              8.04 |                 7.21 |       nan |
| Initialization mode (llm) |             7.3  |                     7.69 |                              6.88 |                 7.16 |         4 |
