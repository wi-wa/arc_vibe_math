# STATEMENT

**Theorem 29.** Fix a rational $c>0$. Let $A_{{\rm crit},c}$ be the one-step [[GRADIENT_ARCHITECTURE|gradient architecture]] at width $N$ with weights a square matrix $M$ and vectors $p,r,u,w$, one data vector $d$, rate $\eta=cN$ and loss

$$
\ell=\operatorname{mean}\Big(\frac1{2c}\big(h\odot h+(p-d)\odot(p-d)\big)\Big),\qquad h=\bar Md .
$$

Inference draws a fresh vector $x$ and computes $y=\overline{M^+}p^+$ and $S=\operatorname{mean}(1+x\odot y)$ from the trained weights $M^+,p^+$. In real arithmetic training gives

$$
p^+=d,\qquad M^+=M-N^{-1/2}hd^\top,\qquad y=(1-m)h,\qquad m=\operatorname{mean}(d\odot d),
$$

and leaves $r,u,w$ unchanged. The loss reads no scalar and is written by a vector mean, so $\eta$ is the critical rate of [[CLASSES|Definition 19]].

Call a vector *small* if it is nonzero with probability bounded away from zero and, for every $\varepsilon>0$, with probability tending to one fewer than $\varepsilon N$ of its entries exceed $\varepsilon$ in absolute value. A small vector satisfies neither alternative of [[SCALAR-FREE_RANDOM_PROGRAMS_HAVE_NO_SMALL_VECTORS|Theorem 11]].

**(a)** $y$ is small in real and in $b$-bit arithmetic. It is nonzero with probability tending to one, $\#\{i:|y_i|>\varepsilon\}=O_P(\varepsilon^{-2})$ for each fixed $\varepsilon>0$, and $\max_i|y_i|=O_P(\sqrt{\ln N/N})$.

**(b)** For real Gaussian draws in exact arithmetic its scale has a common random factor: $y=N^{-1/2}Gh$, where given $d$ the entries of $h$ are independent $N(0,m)$, and $G=\sqrt N(1-m)$ converges in law to $N(0,2)$.

**(c)** $A_{{\rm crit},c}\in\mathcal A^\circ_{\rm gd}$ and $V_N=2N^{-2}+O(N^{-3})$.

**(d)** Put $t=\min(1,|y|)$ and $v=(t\odot t-|r|)_+$, and let $K$ be the number of positive entries of $v$. Then

$$
\Pr(K=1)\to a(1+2a)^{-3/2}\simeq0.186,\qquad a=2\sqrt{2/\pi}.
$$

On $\{K=1\}$, the downstream of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] computed from these $t,v$, with further weights that the loss does not read, satisfies the identities of Theorem 12(b).

**(e)** Let $J$ be the number of positive entries of $(y\odot y-|u\odot w|)_+$. Then $J/\ln N-\frac2\pi G^2\to0$ in probability, so $J/\ln N$ converges in law to $\frac4\pi\chi^2_1$. These coordinates carry $2^J=N^{\Gamma+o_P(1)}$ sign patterns with $\Gamma=\frac{2\ln2}\pi G^2$, a random exponent with unbounded support.

# PROOF

Work in real arithmetic with independent standard normal entries until the transfer in (c).

## Training

Reverse mode gives $\nabla_p\ell=(p-d)/(cN)$ and $\nabla_M\ell=c^{-1}N^{-3/2}hd^\top$, and zero gradient for weights that the loss does not read. Multiplying by $\eta=cN$ gives the stated update, and

$$
y=N^{-1/2}\big(M-N^{-1/2}hd^\top\big)d=h-h\,\frac{d^\top d}N=(1-m)h .
$$

Neither the loss nor inference reads a scalar.

## (a) and (b)

Given $d$, $h=\bar Md$ has independent $N(0,\|d\|^2/N)$ entries. The central limit theorem for $d_i^2$, of variance $2$, gives the law of $G$. Almost surely $m\ne1$ and $h\ne0$. By Chebyshev

$$
\#\{i:|y_i|>\varepsilon\}\le\varepsilon^{-2}(1-m)^2\|h\|^2=\varepsilon^{-2}G^2\operatorname{mean}(h\odot h)=O_P(\varepsilon^{-2}),
$$

and $\max_i|y_i|=N^{-1/2}|G|\max_i|h_i|=O_P(\sqrt{\ln N/N})$. The transfer below moves each entry by $N^{O(1)}2^{-b}$ with high probability. Since $\sqrt N y_1=G h_1$ converges in law to a product of independent nondegenerate normals, its limit has no atom at zero. Thus rounding preserves nonvanishing with high probability as well as both size bounds.

## (c)

Before clamping, $\operatorname{Var}_xS=\operatorname{mean}(y\odot y)/N$. Averaging over $h$ given $d$, then over $d$, gives $\mathbb E\operatorname{Var}_xS=\mathbb E[(1-m)^2m]/N$. Since $\mathbb E(1-m)^2=2/N$ and $\mathbb E(m-1)^3=8/N^2$, this equals $2N^{-2}+8N^{-3}$. Clamping changes this by less than any inverse power. Indeed $S-1$ is conditionally Gaussian, and for each fixed integer $j\ge1$,
$$
\mathbb E|S-1|^{2j}
=(2j-1)!!\,N^{-j}\mathbb E\big[(1-m)^{2j}\operatorname{mean}(h\odot h)^j\big]
=O_j(N^{-2j}).
$$
Here $\mathbb E|m-1|^{4j}=O_j(N^{-2j})$ by expanding the centred sum, and conditional Gaussian moments bound all fixed moments of $\operatorname{mean}(h\odot h)$. Apply this on $|S-1|\ge1$ and use the two-draw variance identity. The same moment bounds, the update formulas and Jensen's inequality for means bound the written entries and reverse intermediates.

Couple all entries as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]]. Gaussian tails up to a grid shift and a cell give uniformly bounded fixed moments. With probability tending to one all inputs are $O(\sqrt b)$, and the polynomial training and inference amplify errors by only $N^{O(1)}$, so no intermediate clamp is reached for large $N$. On the complement use Hölder with polynomial moments. Exact and discrete quantities then agree in each fixed $L^a$ up to every inverse power. With [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] for the output, this transfers the moment bounds and $V_N$. Dense templates cost at least quadratic size and print linearly.

At every width a model of positive mass makes $S$ depend on $x$. The values $0,\pm1/2,\pm1$ have positive mass under $\gamma_b$ for every $b$. At $N=1$ take $M=1$ and $d=p=1/2$. For $N\ge2$ take $M=e_1e_1^\top$ and $d=p=e_1/2$.
- All coordinates other than the first, and all matrix entries other than $(1,1)$, stay exactly zero.
- Since $p-d=0$, every gradient contribution to $p$ is a product with an exact zero, so $p^+=p$.
- The update of $M_{11}$ is built from products and from sums of terms of one sign. Rounding toward zero never increases a magnitude, so the update lies in $[0,1/(4N)]$. Hence $M^+_{11}\ge1-1/(4N)$, exactly, as a difference of $b$-bit numbers.
- At $N=1$, where $b=1$, the update rounds to zero. Then $y=1/2$, and $x=\pm2$ gives outputs $3/2$ and $0$.
- For $N\ge2$ write $\xi=2^{-b}$. Then
$$
y_1\ge\big(N^{-1/2}-\xi\big)\Big(\frac{1-1/(4N)}2-\xi\Big)-\xi>0 .
$$
- Take $x=x_\pm e_1$ with $x_+\ge3/2$ the largest and $x_-\le-3/2$ the smallest value of $\gamma_b$. The two sums of $1+x\odot y$ differ by at least $3y_1-2\xi$, and the two means by at least $(N^{-1}-\xi)(3y_1-2\xi)-\xi$. This is positive at $N=2,3$, where $b=4$, and for $N\ge4$, where $b\ge9$.
- Clamping is monotone, the first mean is positive and the second is at most one, so the outputs differ.

Hence $V_N>0$ at every width. With the asymptotics above, $V_N\ge(N+1)^{-K}$ for some $K$, and $A_{{\rm crit},c}$ is [[REGULAR|regular]] and scalar-free.

## (d)

With probability tending to one $\max_i|y_i|<1$, so $t\odot t=y\odot y$. The weight $r$ is untouched and independent of $(d,M)$. Given $(d,M)$ the events $\{|r_i|<y_i^2\}$ are independent with probabilities $\pi_i=\sqrt{2/\pi}\,y_i^2(1+O(y_i^4))$. So $K$ is a sum of independent indicators with mean $\lambda=\sum_i\pi_i$. Le Cam's inequality bounds its total variation distance to the Poisson law of mean $\lambda$ by $\sum_i\pi_i^2\le\lambda\max_i\pi_i=o_P(1)$. Moreover

$$
\lambda=\sqrt{2/\pi}\,G^2\operatorname{mean}(h\odot h)(1+o_P(1)),
$$

which converges in law to $a\chi^2_1$, since $\operatorname{mean}(h\odot h)\to1$ in probability. For $X\sim\chi^2_1$, $\mathbb EXe^{-sX}=(1+2s)^{-3/2}$. Since $s e^{-s}$ is bounded and continuous on $[0,\infty)$, $\Pr(K=1)\to\mathbb E[aXe^{-aX}]=a(1+2a)^{-3/2}$.

On $\{K=1\}$ with active index $j$, $v=v_je_j$. Every normalised product of $v\odot x_0$ with an untouched matrix is then $x_{0j}$ times the same product of $v$. Substituting into the downstream gives the formulas of Theorem 12(b).

## (e)

Integrating the product density in [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24, Windows]] gives

$$
P(s):=\Pr(|uw|<s)=\frac2\pi\,s\ln(1/s)\,(1+o(1))\qquad(s\to0).
$$

Given $(d,M)$, $J$ is a sum of independent indicators with probabilities $P(y_i^2)$, and $\max_iy_i^2\to0$ in probability. With $y_i^2=G^2h_i^2/N$,

$$
\sum_iy_i^2\ln(1/y_i^2)=G^2\operatorname{mean}(h\odot h)\ln N-G^2\Big(\ln(G^2)\operatorname{mean}(h\odot h)+\operatorname{mean}\big(h\odot h\odot\ln(h\odot h)\big)\Big),
$$

and the second term is $O_P(1)$. Hence $\mathbb E[J\mid d,M]=\frac2\pi G^2\ln N\,(1+o_P(1))+O_P(1)$. The conditional variance is at most the conditional mean, so Chebyshev gives $J/\ln N-\frac2\pi G^2\to0$ in probability. Part (b) gives the limit law, and $2^J=N^{J\ln2/\ln N}$.

Under the coupling, all thresholds and tested values in (d) and (e) move by at most $\delta=N^{O(1)}2^{-b}$ outside a negligible event. Conditional on $y$, the probability of a test within $2\delta$ of its threshold is $O(\delta)$ for $|r_i|$ and $O(\delta\log(1/\delta))$ for $|u_iw_i|$, by the decreasing density above. A union bound transfers both counts. The identities in (d) use exact downstream arithmetic. $\square$

# RELATION TO MOTIVATION

**The critical rate is the boundary.** Below the critical rate training makes no small vectors, for losses without a maximum ([[BELOW_THE_CRITICAL_RATE_TRAINING_MAKES_NO_SMALL_VECTORS|Theorem 30]]). This loss is a polynomial written by a mean, so for such losses one step at the critical rate already makes them. For row-product losses at $\eta\asymp N^{1/2}$ it is open whether one step can.

**What it adds to Theorem 12.** The tuned rate of [[ONE_GRADIENT_STEP_CAN_MAKE_A_SHARP_SELECTION|Theorem 12]] is not needed for a small scale or for single-coordinate selection: the plain rate $N$ gives both. Unlike Theorem 12, the scale carries the common random factor $G$. Log-density windows then select about $\frac2\pi G^2\ln N$ coordinates, a random exponent with unbounded support. That is the ingredient of the candidate counterexample in [[TRAINED_WIDE_NETWORKS_ARE_MECHANISTIC_FROM_SOME_ORDER_ON|Conjecture 3]] and [[IS_ONE_MATRIX_PRODUCT_ENOUGH|Question 4]], where scalar operands produce it. So restricting them to $\mathcal A^\circ_{\rm gd}$ does not remove it. Porting that construction would also need a scalar-free replacement for its scalar readout.

**Exact matching.** The small vector needs the rate to match the loss coefficient. At rate $c'N$ with $\kappa=c'/c\ne1$ the same computation gives

$$
y=(1-\kappa)\bar Mp+\kappa\big(1-(1-\kappa)\operatorname{mean}(d\odot p)-\kappa m\big)h,
$$

whose first term has order one. Whether generic rate constants avoid small vectors at the critical rate is open. So are small trained parameters after two or more steps at the critical rate with scalar-free losses, and rates above the critical rate.
