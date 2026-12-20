# STATEMENT

**Theorem 23.** Let $A\in\mathcal A^\circ_{\rm wide}$. Its output $S$ is a vector mean or a row product $\bar au$. Put $\rho_N=N^{-1/2}$ for a mean and $\rho_N=1$ for a row.

**(a)** For some $K$ and all $N$,

$$
K^{-1}\rho_N^2\le V_N\le K\rho_N^2.
$$

**(b)** More generally, let $A$ be a scalar-free wide architecture whose output is a vector mean or a row product, regular or not, and compute $S$ in real arithmetic. Then one of the following holds.
1. $S$ is a function of the model at every width.
2. $S$ is a mean that converges in probability to a constant outside $[0,2]$.
3. The bounds of (a) hold for all large $N$.

In the first two cases $V_N=O(N^{-q})$ for every fixed $q$.

# PROOF

Use the notation of [[GAUSSIAN_TRANSCRIPTS|Lemma 3]]. [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER#Wick expansion|Wick expansion, §§1–2]] identifies the readout in (a). For either readout in (b), the coupling and the expansion there apply before invoking regularity. In particular, on good public data $C$,

$$
\mathbb E[\operatorname{Var}(F\mid C,G)\mid C]
=\operatorname{Var}_Z\psi_N(\mu_C+\lambda Z)+\widetilde O(N^{-1/2}).
$$

The right side is at most $\lambda^2+o(1)$ by the Lipschitz bound. On the exceptional set of probability $O(N^{-2})$, use $|F|\le2\sqrt N$. Multiplying by $\rho_N^2$ and transferring to the discrete output gives the upper bound.

If $\lambda=0$, the exact affine constraints of Lemma 3, (7), determine $T$ from $C$ at every width, as shown in Theorem 22, §2. This gives case 1. If a mean has $\bar o\notin[0,2]$, concentration gives case 2. In either case the clamped output has negligible noise after transfer. Otherwise $\lambda>0$ and $s_N\in[0,2]$. The lower bound in Theorem 22, §2, then gives case 3 for all large $N$.

For (a), regularity excludes cases 1 and 2. Enlarge $K$ for the finitely many remaining widths using $0<V_N\le1$.

# RELATION TO MOTIVATION

[[MECHANISTIC_TO_ORDER_K|Definition 14]] measures accuracy against $V_N$, and its fifth limitation is that this benchmark can sit far from the natural scale of the output. On $\mathcal A^\circ_{\rm wide}$ it cannot. Order $k$ asks for squared error $\rho_N^2N^{-k-1}$ up to logarithms, a power of $N$ fixed by the kind of readout, and [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] attains it. Part (b) is the scalar counterpart of the vector dichotomy of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]]: the fluctuation of the output is either negligible for a structural reason or of full size. So on scalar-free wide programs the noise condition of [[REGULAR|regularity]] excludes only outputs that the model determines and means that concentrate outside the clamp interval.

Outside the class the noise can be far below the natural scale. One tuned gradient step gives $V_N=\Theta(N^{-41/2})$ ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]), and the scalar-operand architectures of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] have $V_N\asymp N^{-(4d+17)}$.

In the proof the scale comes from a leading noise coefficient $\lambda$: given the public data, $T$ is to leading order $\mu_C+\lambda Z$. The linear constraints in Lemma 3 make $\lambda$ differ from its value for independent sites. Take a model matrix $M$, fresh $x$, $h=\bar Mx$, $z=\bar M^\top h$ and $S=\operatorname{mean}(x\odot z)$. The correction in Lemma 3, (1), gives $z=x+y$ and hence a predicted mean of $1$. Independent sites would give $\lambda^2=\operatorname{Var}(x^2+xy)=3$. But the constraint ties the score of $xy$ to $\|h\|^2-\|x\|^2$, so $T=\varepsilon(\|h\|^2-N)$. The quadratic score of $h$ is its own innovation plus the shift $\varepsilon(\|x\|^2-N)/\sqrt2$, so $\lambda^2=2+2=4$. Directly, $S=\|\bar Mx\|^2/N$ has unclamped noise exactly $4/N+2/N^2$. For $z=\bar M^\top(h\odot|h|)$ and $S=\operatorname{mean}(z_+)$ the same calculation gives $\lambda^2\approx6.477$, against $1.890$ for independent sites. Monte Carlo estimates of $N\operatorname{Var}(S\mid W)$ were $6.43$ to $6.58$ for $32\le N\le256$.
