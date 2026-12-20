# STATEMENT

**Theorem 5.** One program is an advice-free estimator with $\kappa=c_L$ for every staged process $C$ with $q$ inference inputs. Its error obeys $a_m\le2V_C/m$ for $m<2^q$ and $a_m=0$ for $m\ge2^q$. Hence

$$
\sum_{m=1}^M a_m\le2V_C(1+\ln M),\qquad
\sum_{m\ge1}a_m\le2V_C(1+q\ln2).
$$

# PROOF

Below $2^q$ take the largest power of two $n\le m$. Print $n$ inference copies sharing $W$ with independent private inputs and a tree of adders. Its $r+\log_2 n$ output bits give the average by shifting the binary point. Height $h$ has $n/2^h$ adders of width $r+h$, totalling $O(nr)$ cost. By [[SIZES|Theorem 2]], $r\le t_I$. The error is $V_C/n\le2V_C/m$.

Above and including $2^q$, use every input setting once. Generate constants using $\operatorname{NAND}(x,\operatorname{NAND}(x,x))=1$ and its negation from one private bit. The average is exactly $\mu_C(W)$. Summing the harmonic bound, stopping at enumeration for the second inequality, proves both claims.

# RELATION TO MOTIVATION

This implements sampling in [[motivation|M7]]. Since $V_C\le1$, the partial sums are at most $2(1+\ln M)$. [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|Definition 13]] asks for improvement.

**Exact replication.** Condition on $H=(W,\pi)$ and write $K_m(t)=\log\mathbb E[\exp(tY_m)\mid H]$. Replicating an estimator $p$ times gives conditional variance $v_m/p$ and leaves its conditional bias unchanged. Equality in law with the child at $pm$ is equivalent to $D_{p,m}(t)=K_{pm}(pt)-pK_m(t)=0$ near zero, by uniqueness on finite support. For every family, substitution gives
$$
 D_{pq,m}(t)=D_{q,pm}(pt)+qD_{p,m}(t)=D_{p,qm}(qt)+pD_{q,m}(t).
$$
Thus this identity by itself places no accuracy constraint. The [replication test](REPLICATION_ACROSS_BUDGETS.md) additionally uses an implementable coupling and a terminal condition.
