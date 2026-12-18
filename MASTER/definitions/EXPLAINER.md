# Explainer

An explainer for $A$ with constant $\kappa$ is a program $E$ given $N$ and the training part of $A[N]$. In at most $\kappa(1+t_T(A,N))$ steps it prints either nothing or a circuit $E[N]$ costing at most $\kappa t_T(A,N)$. Inputs are drawn from training nodes and private random inputs. Outputs are advice bits $\pi$ with $|\pi|\le\kappa t_I(A,N)$.

Printing nothing gives empty advice. Without an explainer the advice is empty and the [[ESTIMATOR|estimator]] is **advice-free**. A **pair** consists of an optional explainer and an estimator for $A$.

# RELATION TO MOTIVATION

[[motivation|M4 and M6]] concern selection during training. An explainer can see structure that may be infeasible to recover from the weights alone. It witnesses training at proportional cost and sends what the estimator can read at budget one. This is [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.pdf|ARC’s train-and-explain setting]].
