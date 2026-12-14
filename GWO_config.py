"""Configuration for the Grey Wolf Optimizer builder (GWO.py). The budget (BUILD_ROUNDS rounds of BUILD_K
settings) is qrlib.config's, the same for every builder."""

A0 = 2.0          # a falls linearly from A0 over the rounds (paper 1's schedule)
LEADERS = 3       # alpha, beta, delta: the best three settings scored so far
