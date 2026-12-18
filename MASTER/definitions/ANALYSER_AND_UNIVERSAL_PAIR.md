# Analyser and universal pair

An **analyser** on a class $\mathcal A$ is a computable map from the text of each $A\in\mathcal A$ to a [[EXPLAINER|pair]] for $A$.

A **universal pair** consists of programs $E,B$ and a constant $\kappa$ satisfying [[EXPLAINER|Definition 8]] and [[ESTIMATOR|Definition 7]] for every staged process $C$ over $L$, replacing $A[N]$ by $C$ and omitting the argument $N$. Its error and advantage are $a_m(C)$ and $G_m(C)=V_C/(m a_m(C))$. It is advice-free if $E$ prints nothing.

# RELATION TO MOTIVATION

[[motivation|M4]] requires a universal pair to handle unseen circuits and arbitrary wired-in weights with a common constant. An architecture-specific pair can depend on the architecture and averages over random initialisation and data. Existence for each architecture need not give a computable analyser. See [[WITHOUT_ADVICE_AN_EXPLICIT_ARCHITECTURE_IS_AS_HARD_AS_ANY_CIRCUIT|Theorem 15]].
