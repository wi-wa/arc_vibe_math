# STATEMENT

**Theorem 30.** Let $A\in\mathcal A^\circ_{\rm lazy}$ have a loss that uses no maximum. Let $v$ be either a vector computed in inference, in exact arithmetic on the trained model variables and the discrete fresh inputs, or a trained vector parameter. Then one of two alternatives holds:
- there is $c>0$ such that with probability tending to one at least $cN$ entries of $v$ have absolute value at least $c$;
- or $\Pr(v=0)\to1$.

In the second case $v$ is computed in inference and vanishes for all values of the model variables and inputs.

# PROOF

Let $\sigma$ be as in [[CLASSES|Definition 19]] and write $c_N=\eta N^{-\sigma}$. Laziness gives $c_N\to0$. For $n=0$ put $c_N=0$.

## Training as a tensor program

Rescale every adjoint by $N^\sigma$ and write $\tilde\delta_x$ for the rescaled adjoint of $x$.
- The loss reads no scalar, so its value never enters a gradient.
- Its last instruction gives the rescaled adjoint $\mathbf 1$ for a vector mean, and the row itself for a row product. A constant loss gives zero gradients.
- Without maxima, reverse mode multiplies only by vectors of the run and by normalised matrices and their transposes.

One step changes a vector parameter or row by $-c_N\tilde\delta$. It changes a square matrix so that

$$
\bar M_tx=\bar M_{t-1}x-c_N\sum_ja_j\operatorname{mean}(b_j\odot x),\qquad
\bar M_t^\top x=\bar M_{t-1}^\top x-c_N\sum_jb_j\operatorname{mean}(a_j\odot x).
$$

The sums run over the calls of $M$ in the step, with $(a_j,b_j)=(\tilde\delta_{y_j},u_j)$ for a call $y_j=\bar Mu_j$ and $(a_j,b_j)=(u_j,\tilde\delta_{y_j})$ for a call $y_j=\bar M^\top u_j$.

In real arithmetic with Gaussian draws, these formulas give a program of the form in [[EMPIRICAL_STABILITY|Lemma 10]]. Treat rows as vectors and supply all data and fresh draws initially. Each matrix correction uses site products and an empirical mean. The loss has no maxima, so the reverse operations are polynomial. Inference may also use maxima. These site functions have polynomial growth and polynomial Lipschitz bounds on boxes. Scalar draws can be dropped because no vector computation reads them.

Compare the implemented scaled rate $c_N=o(1)$ with zero, using the same draws. By Lemma 10(3), the empirical $L^2$ differences of all corresponding vectors converge to zero in probability. At zero rate the model stays at initialisation.

## Rounding

Couple the draws to $\gamma_b$ as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. With probability tending to one every draw moves by $O(2^{-b})$ and has magnitude $O(\sqrt b)$. The fixed program on these boxes amplifies errors by at most $N^{O(1)}$, including the rescaled gradient formulas and outer products. Each rounded operation adds at most $2^{-b}$ as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]. Thus the per-entry error $N^{O(1)}2^{-b}$ is negligible. For exact inference on the discrete trained and initial models, respectively, $N^{-1/2}\|v-v^0\|\to0$ in probability. Likewise $N^{-1/2}\|w_n-w_0\|\to0$ for a trained vector and its initial draw.

## The dichotomy

The proof of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] uses only that inference reads no scalar, so it applies to $v^0$. It represents $v^0_i=\psi(g_i^1,\ldots,g_i^a)$ through finitely many span identities. Those identities hold for arbitrary numerical inputs and matrices.
- If $\psi$ vanishes identically, the same identities hold with the trained model in place of the initial one. So $v=0$ for all values of the model and inputs.
- Otherwise there is $c_0>0$ such that with probability tending to one at least $c_0N$ entries satisfy $|v^0_i|\ge c_0$. By Chebyshev, $\#\{i:|v_i-v^0_i|\ge c_0/2\}\le4c_0^{-2}\|v-v^0\|^2=o_P(N)$. So at least $c_0N/2$ entries satisfy $|v_i|\ge c_0/2$.

A Gaussian draw $w_0$ has at least $N/2$ entries of absolute value at least $1/2$ with probability tending to one. Since $\|w_n-w_0\|^2=o_P(N)$, a trained vector parameter satisfies the first alternative with $c=1/4$. $\square$

# RELATION TO MOTIVATION

With $c_N\to0$ the matrix corrections $c_Na_j\operatorname{mean}(b_j\odot x)$ vanish in empirical $L^2$. At the critical rate they can cancel a quantity of order one. [[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]] gives such a cancellation for a mean loss. The question remains open at the critical rate $N^{1/2}$ for row-product losses.

[[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]] gives every order under the hypotheses here. Part (b) extends the dichotomy and order bounds to losses with maxima for a single lazy step or a sufficiently fast decaying scaled rate. [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] concerns the remaining rates with multiple steps.
