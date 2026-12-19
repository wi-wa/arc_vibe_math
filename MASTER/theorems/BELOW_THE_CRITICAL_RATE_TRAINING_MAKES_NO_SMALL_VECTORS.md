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

Take real arithmetic and real Gaussian draws. Then the $n$ steps, inference on the trained model and inference on the initial model with the same fresh inputs form one tensor program in the sense of [[resources/TENSOR_PROGRAMS_IV_FEATURE_LEARNING_IN_INFINITE-WIDTH_NEURAL_NETWORKS/TENSOR_PROGRAMS_IV_FEATURE_LEARNING_IN_INFINITE-WIDTH_NEURAL_NETWORKS.md|Tensor Programs IV]], Definition 7.1 and Setup 7.2:
- its initial matrices are the square weight matrices and all later square draws, with entries of variance $1/N$ after normalisation;
- its initial vectors are the vector parameters, the rows and all later vector draws;
- its one initial scalar is $c_N$, with limit $0$;
- its nonlinearities are polynomials and maxima, with scalar parameters entering polynomially;
- its moments are the means $\operatorname{mean}(b_j\odot x)$.

Scalar draws are read by no instruction that writes a vector, so they can be dropped. All these functions are pseudo-Lipschitz, which is Assumption F.4 there. For the inference vector $v$ on the trained model and its counterpart $v^0$ on the initial model, the master theorem (Theorem 7.4 there) gives

$$
\operatorname{mean}\big((v-v^0)\odot(v-v^0)\big)\to\mathbb E\big(Z^v-Z^{v^0}\big)^2\quad\text{almost surely}.
$$

The variables $Z$ and the scalar limits are defined recursively from the program and the limits of its initial scalars alone (Definition 7.3 there). Run the same program with $c_N=0$ at every width. Then training has no effect, $v=v^0$ at every width, and the limit is zero. The actual $c_N$ has the same limit, so $\operatorname{mean}((v-v^0)\odot(v-v^0))\to0$ almost surely. Likewise a trained vector parameter $w_n$ and its draw $w_0$ satisfy $\operatorname{mean}((w_n-w_0)\odot(w_n-w_0))\to0$.

## Rounding

Couple all draws to $\gamma_b$ as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Then with probability tending to one every draw moves by $O(2^{-b})$ and has magnitude $O(\sqrt b)$.
- Without maxima, training is a fixed-depth composition of sums, products, normalised matrix products, means and outer products. Inference adds maxima.
- On this event all entries are polynomially bounded, as in the proof of [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]. Each instruction multiplies existing errors by at most a polynomial in $N$ and adds at most $2^{-b}$.
- So every entry of the $b$-bit training run, and of exact inference on its output, differs from its real counterpart by $N^{O(1)}2^{-b}$.

With $b=\lceil\log_2(N+1)\rceil^2$ this is negligible. Hence $N^{-1/2}\|v-v^0\|\to0$ in probability for the vectors in the statement, where $v^0$ is exact inference on the discrete initial draws, and likewise for $w_n-w_0$.

## The dichotomy

The proof of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]] uses only that inference reads no scalar, so it applies to $v^0$. It represents $v^0_i=\psi(g_i^1,\ldots,g_i^a)$ through finitely many span identities. Those identities hold for arbitrary numerical inputs and matrices.
- If $\psi$ vanishes identically, the same identities hold with the trained model in place of the initial one. So $v=0$ for all values of the model and inputs.
- Otherwise there is $c_0>0$ such that with probability tending to one at least $c_0N$ entries satisfy $|v^0_i|\ge c_0$. By Chebyshev, $\#\{i:|v_i-v^0_i|\ge c_0/2\}\le4c_0^{-2}\|v-v^0\|^2=o_P(N)$. So at least $c_0N/2$ entries satisfy $|v_i|\ge c_0/2$.

A Gaussian draw $w_0$ has at least $N/2$ entries of absolute value at least $1/2$ with probability tending to one. Since $\|w_n-w_0\|^2=o_P(N)$, a trained vector parameter satisfies the first alternative with $c=1/4$. $\square$

# RELATION TO MOTIVATION

**Training computes scalars.** After training, a matrix acts on an inference vector through the terms $c_Na_j\operatorname{mean}(b_j\odot x)$ above. Below the critical rate they vanish in the limit. So the coordinate law of every inference vector is the untrained one, and Theorem 11's dichotomy survives. At the critical rate they have order one, and a fixed coefficient can cancel an order-one quantity ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]). For losses written by a vector mean, the critical rate is therefore the exact threshold for small vectors. For row-product losses at the critical rate $N^{1/2}$ the question is open.

**Losses with a maximum.** Through a maximum, reverse mode multiplies by indicators $\mathbf 1[x>y]$, which are not pseudo-Lipschitz. The master theorem for programs without scalars ([[resources/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS/TENSOR_PROGRAMS_III_NEURAL_MATRIX_LAWS.md|Tensor Programs III]], Theorem 2.10) allows such functions, which covers one backward pass at initialisation. The trained model brings scalars. The version with scalars and such functions (Theorem E.11 there) assumes rank stability, and lazy training violates it: a parameter and its trained value enter one matrix as distinct vectors with a common limit. [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]](b) handles losses with a maximum when $\eta N^{-\sigma}=O(b^{-C})$, and [[LAZILY_TRAINED_NETWORKS_WITH_A_MAXIMUM_IN_THE_LOSS_ARE_MECHANISTIC_AT_EVERY_ORDER|Conjecture 10]] asks for the slower lazy rates.

[[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]] gives every order on $\mathcal A^\circ_{\rm lazy}$ for losses without a maximum.
