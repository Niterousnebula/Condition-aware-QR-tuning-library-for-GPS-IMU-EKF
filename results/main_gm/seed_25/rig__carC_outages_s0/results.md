# rig/carC_outages_s0

## Test part

Horizontal RMSE in m.

| method                                |   rmse_all |   rmse_heavy_15m |   rmse_outage |   rmse_recovery_30s |   rmse_outside |   nis_over_dof |   switches |   online_entries |   rmse_moderate_5m |
|:--------------------------------------|-----------:|-----------------:|--------------:|--------------------:|---------------:|---------------:|-----------:|-----------------:|-------------------:|
| Static (gwo)                          |       94.1 |             21.5 |         193   |                3.44 |           6.09 |          1.79  |          0 |              nan |             nan    |
| Library (gwo)                         |      197   |             16.2 |         405   |                2.86 |           7.5  |          0.523 |          4 |              nan |             nan    |
| Library, true condition (gwo)         |      199   |             16.9 |         411   |                2.86 |           6.66 |          0.528 |          2 |              nan |             nan    |
| Library, no plausibility filter (gwo) |      224   |             21.3 |         462   |                3    |           6.25 |          1.67  |          4 |              nan |             nan    |
| Static (bo)                           |      102   |             21.6 |         210   |                3.51 |           6.09 |         18.2   |          0 |              nan |             nan    |
| Library (bo)                          |      169   |             17.4 |         347   |                2.85 |           6.95 |          0.316 |          4 |              nan |             nan    |
| Library, true condition (bo)          |      172   |             18.7 |         353   |                2.85 |           6.29 |          0.296 |          2 |              nan |             nan    |
| Library, no plausibility filter (bo)  |      187   |             22.8 |         386   |                3.12 |           6.91 |          1.86  |          4 |              nan |             nan    |
| Library + online update (gwo)         |      196   |             16.1 |         405   |                2.86 |           7.49 |          0.524 |        nan |                1 |               9.77 |
| Library + online update (bo)          |      169   |             17.3 |         347   |                2.85 |           6.95 |          0.318 |        nan |                1 |               9.59 |
| Raw GPS                               |      138   |             20.1 |         285   |                2.67 |           5.82 |        nan     |        nan |              nan |               9.34 |
| Baseline THETA0                       |      288   |             18.7 |         593   |                5.67 |           9.74 |          2.75  |          0 |              nan |              10.5  |
| Sage-Husa (adaptive R)                |      229   |             27.4 |         464   |               42.1  |          51.6  |          0.861 |          0 |              nan |             nan    |
| Detector R (no tuning)                |      288   |             18.8 |         593   |                5.67 |           9.74 |          2.74  |          8 |              nan |             nan    |
| Static (llm)                          |       29.9 |             21.4 |          58.3 |                6.38 |           6.52 |         37.3   |          0 |              nan |             nan    |
| Library (llm)                         |      202   |             13.9 |         416   |                6    |           9.4  |          2.06  |          4 |              nan |             nan    |
| Library, true condition (llm)         |      199   |             15.7 |         410   |                5.99 |           9.51 |          2.12  |          2 |              nan |             nan    |
| Library, no plausibility filter (llm) |      199   |             16.4 |         410   |                5.99 |           9.24 |          2.27  |          4 |              nan |             nan    |
| Library + online update (llm)         |      202   |             13.9 |         416   |                6    |           9.4  |          2.06  |        nan |                1 |              10.4  |

## Training part (initialization period)

| method   |   train_rmse_all |   train_rmse_moderate_5m |   train_rmse_moderate_5m_first10s |   train_rmse_outside |
|:---------|-----------------:|-------------------------:|----------------------------------:|---------------------:|
| THETA0   |              8.7 |                     10.5 |                              10.7 |                  7.5 |
