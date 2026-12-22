# Checking regularity at the feature-learning scale

This calculation accompanies the [class definition](../definitions/FEATURE_LEARNING.md). It concerns the law of the trained network. The auxiliary Gaussian queries below use hidden training variables and are unavailable to a transfer decoder.

Fix $d,n,c,p$. Treat each test at fixed branch, and also the ordinary architecture with independent training and reference inputs. Write $u$ for the deterministic limit of the raw fresh score, computed below. The required scalar and vector entries have bounded second moments. For each such law the noise satisfies
$$
 V=\begin{cases}
 \Theta(N^{-1}) & 0\le u\le2,\\
 O_D(N^{-D})\text{ for every fixed }D & u<0\text{ or }u>2 .
 \end{cases}
$$
For hidden overlap, $V_4$ is the arithmetic mean of the two branch noises. The variance of the two limiting means is not part of $V_4$. Thus the ordinary law and each original test need a limit in $[0,2]$, and at least one fourth-test branch must have such a limit. This check is implicit in fixed-dimensional Gaussian expectations and does not assume stability for a growing number of steps.

## An explicit example

Take one layer and one step. Set $t=\lim T^\top X/N$, so $0\le t\le 2p/\pi$ on fresh inputs. Let $Z,Z'$ be standard normals with correlation $t$, and $a$ an independent standard normal. Conditional on the inputs, the initial row projections are independent pairs across rows with covariance given by the input Gram matrix. The initial score tends to zero. Substitution of the simultaneous updates gives
$$
 u_c(t)=\mathbb E[(a+cZ_+)(Z'+ct\,a\mathbf1_{Z>0})_+]
       =ct\,\Pr(Z>0,Z'+ct\,a>0)+c\,\mathbb E[Z_+(Z'+ct\,a)_+] .
$$
The second identity uses Gaussian integration by parts in $a$. Write $s=\sqrt{1+c^2t^2}$ and $\theta=\arccos(t/s)$. The pair $(Z,Z'+ct\,a)$ consists of planar standard Gaussian projections onto directions at angle $\theta$, the second scaled by $s$. The common positive wedge has angle $\pi-\theta$. Integrating the product of cosines over that wedge and using mean squared radius two gives $s(\sin\theta+(\pi-\theta)\cos\theta)/(2\pi)$ for the positive-part product. Hence
$$
 u_c(t)=\frac{c}{2\pi}\left(\sqrt{1+(c^2-1)t^2}+2t(\pi-\theta)\right).
$$
It increases strictly on $[0,2/\pi]$. The radical's derivative is at least $-t/\sqrt{1-t^2}>-1$, while $\theta$ is decreasing and $2(\pi-\theta)\ge\pi$. Thus the one-step, one-layer regularity condition is exactly $u_c(2p/\pi)\le2$. Even the reference score $u_c(0)=c/(2\pi)$ saturates for $c>4\pi$.

At $c=1$ the radical is one, so all limits are strictly inside the clamp. For $p=1/4$ the reference, partly copied and matched limits are about $0.15915$, $0.20096$ and $0.24673$. The predicted matched minus reference gap is $0.08757$. The limiting means for the two hidden-overlap branches are distinct.

## A finite recursion for arbitrary fixed depth and step count

Work first in real arithmetic. Include two conditionally independent fresh replicas with the same disclosure. At fixed branch all the primitive input tuples are iid across sites, including their masks, signs, magnitudes and the initial readout. Use the forward and backward vectors of the class definition, computing $b_l$ even at a zero residual. Each updated $B_l$ is its initial $B$ plus a known sum of rank-one terms. Apply these terms by normalized inner products. Query the initial matrix for the remaining product.

For one layer, let $U,V$ collect its previous forward and transpose query vectors, respectively. Their replies are $L=BU$ and $R=B^\top V$. Write $[U,x]=U^\top x/N$ and $P_V$ for orthogonal projection onto the columns of $V$. For a new forward query set
$$
 \alpha=[U,U]^{-1}[U,x],\quad x_\perp=x-U\alpha,\quad
 \beta=[V,V]^{-1}[R,x_\perp],\quad \rho^2=[x_\perp,x_\perp].
$$
With an independent standard Gaussian vector $g$ the conditional reply has law
$$
               Bx=L\alpha+V\beta+\rho(I-P_V)g.
$$
Empty lists contribute zero. Use projections on the actual spans if dependent. Indeed conditioning fixes $BP_U$ and $P_VB(I-P_U)$, leaving an independent Gaussian matrix scaled by $1/\sqrt N$ between the two complements. Conditioning successively gives this law also for adaptive queries, because the next query is fixed given prior answers and the primitive inputs. For a transpose query interchange $(U,L)$ and $(V,R)$.

For the **population recursion** keep a single site. Replace every normalized inner product by the expectation of the corresponding site products, and $(I-P_V)g$ by a new independent scalar standard normal. Keep all rank-one increments and gates. The limit $u$ is the expectation of the final site product $a h_d(X)$ in this recursion.

All required population Grams are invertible. It suffices at each query to check that its site variable is outside the linear span of preceding queries in the same direction.

* Each new input, including a replica, has fresh magnitude randomness even conditional on the environments. In later layers the new forward input has passed through a ReLU with a fresh Gaussian of strictly positive variance. Given prior fields it is nonconstant. Induction gives positive forward innovation variance at every layer.
* The new top backward vector is the current readout times a fresh gate. The readout is nonzero with positive probability since all preceding top gates can be off, leaving the initial readout. Each new gate has both outcomes with positive conditional probability. Downward induction now gives a new transpose innovation of positive variance in the layer above each lower backward vector. Multiplying by the already computed gate preserves new variation on its positive-probability active event.

These assertions condition on the history before the indicated innovation. Population scalar coefficients are deterministic. In particular the argument for a backward query uses no lower bound on the loss residual.

## Accuracy of the population limits

Here are details for the gates and for the scale at a clamp endpoint. Couple the finite recursion to iid site seeds containing all primitive site variables and one independent normal per query. Express $P_Vg$ as $V[V,V]^{-1}[V,g]$. There are only finitely many scalar coefficients, including empirical inner products, inverse Gram entries, residuals, projection coefficients and positive square roots. With the coefficients fixed near their population values and a fixed gate pattern, each site field is a polynomial in the seed and coefficients, bounded and Lipschitz in the coefficients with a polynomial envelope $P$ in the seed norm.

Suppose previous coefficients are within $h$ of their limits. A site's first changed gate requires $|z|\le hP$ for a population preactivation $z$. For every fixed polynomial weight in the seed norm the expected weighted indicator of this event is $O(h)$. Indeed $z$ is a translate of a fresh normal scaled by a fixed $\rho>0$ conditional on the other seeds. On the shell of Gaussian seed norms $[j,j+1)$ the interval in this normal has length at most $h$ times a polynomial in $j+1$. The other coordinates occupy at most polynomial volume and the joint density is $O(\exp(-j^2/2))$. Sum the shells and the finite sign choices.

Consequently each new empirical product average differs from its population-coefficient version by at most $h$ times an empirical polynomial envelope plus the weighted fraction of sites in the finitely many margin events. This bound is simultaneous over coefficient choices in the ball. Taking $h=K/\sqrt N$ with $K$ fixed, Markov's inequality on these fractions and the variance bound for iid averages give an $O_{\mathbb P}(N^{-1/2})$ error. For induction first choose $K$ to make the preceding failure probability small, then bound the next error in probability. Inverses and positive square roots are smooth near the population values. This proves tightness of $\sqrt N(S_w(X)-u)$ and the same estimate for all the required empirical moments, including products with indicators of past inactive gates.

For bounds with failure probability $O_D(N^{-D})$ use $h=K N^{-1/4}$ instead. Centered iid averages have $2j$-th moments $O_j(N^{-j})$ by expanding and omitting singleton indices. This applies uniformly to the weighted indicators by their polynomial envelopes. Take $j>2D$ and enlarge $K$ a fixed number of times. On success every site variable is bounded by a fixed polynomial in its own seed norm, and the maximum is polylogarithmic after a Gaussian tail bound. On failure the original forward and reverse computations have at most polynomial growth in $N$ in every fixed moment by direct expansion with bounded gates. Hence individual site moments are bounded, including those of products, gradients and reverse intermediates. Apply $cN$ to the finished gradient. No scaled loss scalar is needed. This gives the moment check under both training laws.

## Conditional noise

For the upper bound, realize each fixed sign as a signed absolute normal. For fixed trained weights the clamped fresh output is Lipschitz in those Gaussians with constant at most
$$
                    \frac{\|a\|}{N}\prod_l\|B_l\|_{\rm op}.
$$
The initial normalized matrix norms have bounded moments by Gaussian net bounds. Each increment has norm bounded by the product in the class definition. The normalized vector norms have bounded fixed moments by the site bounds and Jensen. Gaussian Poincaré therefore gives $V=O(1/N)$. For a limit strictly outside the clamp, the high-probability estimate puts both scores on the same constant side except with probability $O_D(N^{-D})$.

For the lower bound reveal the initial matrices, training inputs and the readout entries as they first activate in training. Inactive entries affect neither the score nor the backward gates' contributions and have zero update. Thus on the set $J$ of top sites never active, the readout entries remain independent standard normals conditional on this history. Reveal the fresh pair $X,X'$ as well. Their hidden features are determined. Their two raw scores are conditionally Gaussian with covariance
$$
 \frac1{N^2}\sum_{i\in J} v_i v_i^\top,\qquad
 v_i=(h_{d,i}(X),h_{d,i}(X'))^\top .
$$
Multiplying this covariance by $N$ gives a positive definite limit. The population event of all training gates off has positive probability. On it each of the two new top preactivations in turn has a fresh nondegenerate innovation, so the two positive parts have no linear dependence on that event. The preceding empirical estimates apply to this Gram.

The omitted Gaussian terms are therefore $O_{\mathbb P}(N^{-1/2})$. With probability bounded below over the revealed information, both conditional score centers lie within $K/\sqrt N$ of $u$ and the scaled covariance has eigenvalues in a fixed compact subinterval of $(0,\infty)$. For $u\in[0,2]$ choose two separated intervals of length $1/\sqrt N$ inside the clamp within $4/\sqrt N$ of $u$, pointing inward at an endpoint. The conditional Gaussian pair hits their product with probability bounded below by compactness. Half the expected squared difference of the two clamped outputs is $V$, proving the lower bound.

## Printed arithmetic

Couple midpoint quantiles to the real draws with the same leading sign bits. The [grid argument of Theorem 51](../theorems/FIXED_DEPTH_TRANSFER.md) gives errors below every inverse power outside a negligible event for polynomially many primitive draws. To transfer training we also need gate stability. Immediately before each forward query the empirical $\rho$ is bounded below and the previous transpose query Gram is well conditioned except with arbitrarily small polynomial failure probability. The diagonal of $P_V$ is then at most a polylogarithm divided by $N$ by the site maximum bound. These checks use only the preceding history. Each new preactivation thus has a conditional Gaussian density bounded by a constant on this event. A union bound over sites and steps excludes margins below $N^{-D-2}$ at cost $O_D(N^{-D})$. With gates fixed, the finite number of layers and updates amplifies rounding by at most a polynomial on polynomial boxes. Induction preserves the gates. The grid values themselves have deterministic polynomial bounds since the midpoint draws are $O(\sqrt b)$ and the number of steps is fixed. This transfers the moment and two-replica estimates to the grid, including the final endpoint $2-2^{-b}$.

At every finite width, empty masks, all-one weights and all-zero training examples have positive probability. Training then leaves the weights unchanged and all-zero and all-one fresh examples give different clamped outputs. The grid contains both values even at $b=1$. The dense templates print linearly in their size as in Theorem 51. For the live edge lower bound take its single active chain through a chosen weight digit, with other chain entries one. The new readout replaces $N^{-1/2}$ by $N^{-1}$, so toggling a unit digit still gives a gap $N^{-d/2-1}$ in reals, above grid error for large $N$. This gives $\Omega(N^2)$ inference edges and $\widetilde O(N^2)$ work per pass. The finite-width positivity check completes admissibility.
