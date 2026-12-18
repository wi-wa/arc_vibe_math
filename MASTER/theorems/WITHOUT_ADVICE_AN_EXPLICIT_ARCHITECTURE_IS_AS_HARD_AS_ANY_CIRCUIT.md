# STATEMENT

**Theorem 15.** The following statements are equivalent, both as written and with “bounded” replacing “sublogarithmic”.

**(a)** Every admissible architecture admits an advice-free estimator with a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]].

**(b)** Some advice-free [[ANALYSER_AND_UNIVERSAL_PAIR|universal pair]] has a sublogarithmic error sum.

# PROOF

**(b) implies (a).** Ignore $N$ and apply the universal estimator.

**Padded processes.** Suppose (b) fails. Call a process padded if $V_C>0$ and training contains an identity chain from an input to a gate $z$ read only by inference. Extending the chain leaves the presented inference part and joint model-output law unchanged.

Failure persists on padded processes. Given $C$, add a training input and identity $z$. Replace $o_1$ by $(o_1\land z)\lor(o_1\land\neg z)$ and append a copy of a fresh inference bit $\xi$. Then

$$
f_{C^\circ}=f_C+2^{-r}\xi,\quad
\mu_{C^\circ}=\mu_C+2^{-r-1},\quad
V_{C^\circ}=V_C+2^{-2r-2}>0.
$$

Inference grows by $O(1)$ edges. A padded estimator with a private fair bit supplying $z$, followed by subtraction of $2^{-r-1}$ and clipping below at zero, works for $C$ at constant overhead without increased error.

**Diagonal architecture.** Enumerate tuples $c_i=(B,\kappa,K,\delta)$ of programs and positive rational constants. At fixed $N$, failure on $(C,M)$ means invalid output or violation of the $\kappa m t_I(C)$ time or cost bound for some $m\le M$, or

$$
\sum_{m\le M}a_m(C)>K(1+\ln M)^{1-\delta}.
$$

Verify failure by running $B$, enumerating inputs and increasing numerical precision for the strict comparison. With $N$ fixed the program is a candidate in (b), so a padded witness exists.

On input $N$, take $i-1$ equal to the exponent of two dividing $N$. Search over padded $(C,M)$ and precisions until a failure of $c_i$ is verified. Evaluate $C$ on all inputs during the search. If this takes $\tau$ steps, print $C$ with its chain extended to $\tau+N$ gates.

The resulting $A_*$ has positive noise, cost at least $N$ and printing time $O(\tau+N+\operatorname{cost}(C))$ with $\operatorname{cost}(C)\le\tau$. It is admissible. Any candidate for (a) on $A_*$ occurs as some $c_i$ after relaxing constants to rationals. At a corresponding $N$ its inference input and the joint law are unchanged from the witness, so it fails. This contradicts (a). For bounded sums omit $\delta$ and test the strict inequality against $K$.

# RELATION TO MOTIVATION

The search can be paid for by training, outside the advice-free estimator’s budget. See [[ADVICE_DEFEATS_THE_DIAGONAL_ARCHITECTURE|Theorem 16]].
