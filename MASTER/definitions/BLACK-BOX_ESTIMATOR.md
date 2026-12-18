# Black-box estimator

An [[ESTIMATOR|estimator]] is black-box if $B[N,m]$ consists of copies of the inference part of $A[N]$, each using the same model nodes $W$ and fresh private randomness, followed by gates that read only the copies’ outputs and further private random inputs.

# RELATION TO MOTIVATION

This captures independent sampling in [[motivation|M7]]. [[BLACK-BOX_ESTIMATORS_DO_NOT_BEAT_SAMPLING|Theorem 7]] gives a limitation of using inference only by running it.
