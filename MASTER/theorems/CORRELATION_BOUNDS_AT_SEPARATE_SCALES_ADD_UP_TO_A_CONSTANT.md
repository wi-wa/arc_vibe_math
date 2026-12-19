# STATEMENT

**Theorem 18.** For each inference setting $x$ of a staged process $C$ write $f_x(W)=f_C(W,x)-1$. Then $|f_x|\le1$ and $\mu_C-1=\mathbb E_x f_x$. Fix $B>0$. Let $P_j$ be linear maps from functions of the model into Euclidean spaces satisfying $\sum_j\|P_jg\|^2\le B\mathbb E g(W)^2$ for every $g$. Suppose

$$
P_j(\mu_C-1)=a_jY_j,\quad \|Y_j\|=1,\qquad
\langle P_j f_x,Y_j\rangle^2\le\|P_jf_x\|^2/D_j
$$

for every $j,x$, with $D_j\ge1$. Then

$$
\sum_j D_j a_j^2\le B,\qquad
\sum_{m\ge1}\frac1B\sum_j a_j^2(1-m/D_j)_+\le\frac12.
$$

# PROOF

By linearity, $a_j=\mathbb E_x\langle P_jf_x,Y_j\rangle$. The hypothesis and Jensen’s inequality give

$$
|a_j|\le D_j^{-1/2}\mathbb E_x\|P_jf_x\|
\le D_j^{-1/2}(\mathbb E_x\|P_jf_x\|^2)^{1/2}.
$$

Sum over $j$ and exchange with the finite average to get $\sum_j D_j a_j^2\le\mathbb E_x\sum_j\|P_j f_x\|^2\le B\mathbb E_x\mathbb E f_x(W)^2\le B$. For $D\ge1$, monotonicity gives $\sum_{m\ge1}(1-m/D)_+\le\int_0^\infty(1-t/D)_+\,dt=D/2$. Interchange the nonnegative sums and apply the first inequality.

# RELATION TO MOTIVATION

For [[THE_ERROR_SUM_IS_UNBOUNDED_IN_THE_COMPUTATIONAL_SETTING|Conjecture 6]] or [[NO_UNIVERSAL_ESTIMATOR_IMPROVES_ON_THE_LOGARITHM_OF_SAMPLING|Conjecture 7]], dividing weights into separate scales and bounding each component by single-sample correlation gives only a bounded total lower bound. A proof might instead charge for selecting or combining samples, or couple the scales.
