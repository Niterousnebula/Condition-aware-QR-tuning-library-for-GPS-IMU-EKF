"""Configuration for the Bayesian Optimization builder (BO.py): paper 1's BO_config.py except the batch, K per
round like every builder (round 1 a Latin hypercube, then expected-improvement batches under a Matern-5/2 ARD GP on
log score). The budget is qrlib.config's (BUILD_ROUNDS, BUILD_K)."""

GP_RESTARTS = 3
LENGTH_SCALE_BOUNDS = (0.01, 20.0)      # in the unit cube the free parameters are mapped into
SIGNAL_VAR_BOUNDS = (1e-2, 1e2)         # on standardised log score
NOISE_VAR_BOUNDS = (1e-6, 1.0)
FAILED_PENALTY_LOG = 1.0                # a failed run: worst working log score + this
EI_XI = 0.01
POOL_GLOBAL, POOL_LOCAL = 2048, 3072  # Sobol points over the box; perturbations around the best points
LOCAL_TOP_K = 10
LOCAL_SIGMAS = (0.01, 0.03, 0.1)        # fractions of each parameter's range
