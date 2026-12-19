# Gradient architecture

A [[LOOP_PROGRAM|loop architecture]] is a gradient architecture with $n$ steps if $I_A$ has no repeat, inference and the loss satisfy (b)–(f) of [[WIDE_ARCHITECTURE|Definition 16]], and $w$ is the only training output read by inference. Training is

$$
w\gets\operatorname{gauss}(\cdot),\qquad
\operatorname{repeat}\ n\ \{d\gets\operatorname{gauss}(\cdot),\
w\gets w-\eta\nabla_w\ell(w,d)\}.
$$

Here $w$ is a tuple of variables, nonempty when $n\ge1$, $d$ a tuple of variables and $\ell$ a scalar computed by a fixed sequence of instructions of types 1–3. Compute the reverse-mode derivative in $b$-bit arithmetic with

$$
\partial_x\max(x,y)=\mathbf1[x>y],\qquad
\partial_y\max(x,y)=\mathbf1[x\le y].
$$

Both $n\ge0$ and $\eta$ are fixed expressions in $N$. With $n=0$ training is $w\gets\operatorname{gauss}(\cdot)$ and the loss plays no role, so the gradient architectures with $n=0$ are exactly the wide architectures.

# RELATION TO MOTIVATION

[[motivation|M1, M3 and M4]] require random initialisation, fresh data and explicit backpropagation. The estimator sees the trained weights and the explainer sees the run.

**Training computes scalars.** Suppose no loss instruction reads a scalar. Then the loss is written by a vector mean, a row product or a constant. Put $\sigma=1$ for a mean and $\sigma=\frac12$ otherwise. In real arithmetic one step changes a vector parameter by $\eta N^{-\sigma}$ times a vector of the run. It changes a square matrix $M$ so that

$$
\overline{M^+}x=\bar Mx-\eta N^{-\sigma}\sum_ja_j\operatorname{mean}(b_j\odot x)
$$

for vectors $a_j,b_j$ of the run. These scalar factors are ones that a scalar-free inference program could not write itself.
- At the critical rate $N^\sigma$ of [[CLASSES|Definition 19]] they can have order one. A fixed coefficient can then cancel an order-one quantity and leave a small vector ([[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]).
- A rate tuned near the critical one permits sharp selection in one step ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]).
- When the scaled rate tends to zero and the loss has no maxima, the updates vanish in the limit ([[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]]).

**One rate.** A separate rate per parameter would add small vectors of deterministic scale. Rates $N$ and $N^{1/2}$ on $\operatorname{mean}(a\odot a/2-a\odot b)$ give $b^+-a^+=N^{-1/2}a$.
