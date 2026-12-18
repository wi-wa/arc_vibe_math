# STATEMENT

**Theorem 2.** Every [[STAGED_PROCESS|staged process]] with $q$ inference inputs and $r$ outputs satisfies

$$
|W|+q\le t_I,\qquad r\le t_I.
$$

# PROOF

Each model node has a child outside $T$. Each inference input has a child, necessarily outside $T$ by closure under parents. These edges have distinct tails and inference heads. Every output belongs to inference and has an incoming edge, giving the second bound.

# RELATION TO MOTIVATION

At budget one an estimator can already read every weight. Compare the [[QUERY_PROCESS|query model]].
