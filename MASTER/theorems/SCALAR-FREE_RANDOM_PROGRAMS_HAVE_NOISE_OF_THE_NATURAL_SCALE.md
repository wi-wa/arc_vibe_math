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

Use the proof of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] and its notation. Its normalisation shows that the output of $A\in\mathcal A^\circ_{\rm wide}$ is a vector mean or a row product, with $\rho_N$ as here. Apart from that paragraph and the regularity paragraph of its noise section, it uses only that $A$ is wide and scalar-free with such an output. So the expansion, the transfer, the dichotomy, the variance identity and the lower bound there hold for every architecture in (b).

**(b)** *Upper bound.* By the variance identity, and since $\psi_N$ is $1$-Lipschitz, $\mathbb E[\operatorname{Var}(F\mid C,G)\mid C]\le\lambda^2+\widetilde O(\varepsilon)$ on good $C$. Always $\operatorname{Var}(F\mid C,G)\le4N$, and good sets have probability at least $1-N^{-2}$. So $V_N^{\mathbb R}\le\rho_N^2(\lambda^2+1)$ for large $N$, and by the transfer $V_N\le\rho_N^2(\lambda^2+2)$, as $\rho_N^2\ge1/N$.

*Cases.* If $S$ is not a function of the model at every width, the dichotomy gives $\lambda>0$. For a mean, $S=\bar o+\varepsilon T$ with $T$ tight, so $S$ converges in probability to $\bar o=s_N$. For a row $s_N=0$. So if case 2 fails too, $s_N\in[0,2]$, and the lower bound gives $V_N\ge\rho_N^2/K_9$ for large $N$, which is case 3. In case 1 the real noise vanishes. In case 2 concentration makes the clamped real output constant outside a negligible event. In both cases the transfer makes $V_N$ negligible.

**(a)** Regularity gives $V_N\ge(N+1)^{-K_A}$, which excludes cases 1 and 2, so (b) gives the bounds for large $N$. For the other $N$, $0<V_N\le1$ by admissibility and since outputs lie in $[0,2)$. Enlarge $K$.

# RELATION TO MOTIVATION

[[MECHANISTIC_TO_ORDER_K|Definition 14]] measures accuracy against $V_N$, and its fifth limitation is that this benchmark can sit far from the natural scale of the output. On $\mathcal A^\circ_{\rm wide}$ it cannot. Order $k$ asks for squared error $\rho_N^2N^{-k-1}$ up to logarithms, a power of $N$ fixed by the kind of readout, and [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] attains it. Part (b) is the scalar counterpart of the vector dichotomy of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]]: the fluctuation of the output is either negligible for a structural reason or of full size. So on scalar-free wide programs the noise condition of [[REGULAR|regularity]] excludes only outputs that the model determines and means that concentrate outside the clamp interval.

Outside the class the noise can be far below the natural scale. One tuned gradient step gives $V_N=\Theta(N^{-41/2})$ ([[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]]), and the scalar-operand architectures of [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] have $V_N\asymp N^{-(4d+17)}$.

In the proof the scale comes from a leading noise coefficient $\lambda$: given the public data, $T$ is to leading order $\mu_C+\lambda Z$. The linear constraints in the proof of Theorem 22 make $\lambda$ differ from its value for independent sites. Take a model matrix $M$, fresh $x$, $h=\bar Mx$, $z=\bar M^\top h$ and $S=\operatorname{mean}(x\odot z)$. The correction (3) there gives $z=x+y$; without it the predicted mean would be $0$ instead of $1$. Independent sites would give $\lambda^2=\operatorname{Var}(x^2+xy)=3$. But the constraint ties the score of $xy$ to $\|h\|^2-\|x\|^2$, so $T=\varepsilon(\|h\|^2-N)$. The quadratic score of $h$ is its own innovation plus the shift $\varepsilon(\|x\|^2-N)/\sqrt2$, so $\lambda^2=2+2=4$. Directly, $S=\|\bar Mx\|^2/N$ has unclamped noise exactly $4/N+2/N^2$. For $z=\bar M^\top(h\odot|h|)$ and $S=\operatorname{mean}(z_+)$ the same calculation gives $\lambda^2=6.477$, against $1.890$ for independent sites. Monte Carlo estimates of $N\operatorname{Var}(S\mid W)$ were $6.43$ to $6.58$ for $32\le N\le256$.
