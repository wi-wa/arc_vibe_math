# Gradient architecture

A [[LOOP_PROGRAM|loop architecture]] is a gradient architecture with $n$ steps if $I_A$ has no repeat, inference and the loss satisfy (b)–(f) of [[WIDE_ARCHITECTURE|Definition 16]], and $w$ is the only training output read by inference. Training is

$$
w\gets\operatorname{gauss}(\cdot),\qquad
\operatorname{repeat}\ n\ \{d\gets\operatorname{gauss}(\cdot),\
w\gets w-\eta\nabla_w\ell(w,d)\}.
$$

Here $w$ is a nonempty tuple of variables, $d$ a tuple of variables and $\ell$ a scalar computed by a fixed sequence of instructions of types 1–3. Compute the reverse-mode derivative in $b$-bit arithmetic with

$$
\partial_x\max(x,y)=\mathbf1[x>y],\qquad
\partial_y\max(x,y)=\mathbf1[x\le y].
$$

Both $n\ge1$ and $\eta$ are fixed expressions in $N$.

# RELATION TO MOTIVATION

[[motivation|M1, M3 and M4]] require random initialisation, fresh data and explicit backpropagation. The estimator sees the trained weights and the explainer sees the run. A width-dependent learning rate already permits sharp selection in one step ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]).
