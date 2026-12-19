# STATEMENT

**Lemma 11.** This is a probabilistic tool for [[IS_ONE_MATRIX_PRODUCT_ENOUGH]]. Matrix inputs can have sharp dependence on all earlier answers. Queries may use either orientation of a matrix. We need a spread hypothesis on the directions in **two independent simulations**, where even the matrices being queried are independent. The proof treats the extra information that a transpose query can reveal.

# PROOF

## The model

Use a fixed list $G$ of independent $n$ by $n$ matrices with iid standard normal entries. Allow public data $\Theta$ independent of $G$. A run uses a private seed, independent of $G$ given $\Theta$, and makes a fixed number $h$ of queries, with fixed matrix names and orientations. All other private randomness can be included in the seed. Conditional on $\Theta$, seeds in different runs are independent.

At time $i$ choose a unit vector $u_i$ orthogonal to all earlier inputs to that matrix in that orientation. It depends measurably on the public data, the seed and earlier responses. For a forward query to $M$, let $V$ be the span of the previous inputs to $M^\top$ and use
$$
                y_i=Q_V M u_i+\Pi_V g_i,\qquad Q_V=I-\Pi_V,        \tag{1}
$$
where $\Pi_V$ is orthogonal projection and $g_i$ a new private standard normal vector. For a transpose query interchange the two orientations. The component of $M u_i$ in $V$ is already known from the earlier queries. The private normal in (1) is called the padding. Only the response in (1), not $g_i$ separately, is added to the transcript.

Given the public data and seed, the responses in a single run are independent standard normal vectors. Indeed at each step the new observations are unit orthogonal linear functionals on the matrices and padding, orthogonal to all the earlier ones. The conditional Gaussian law in the orthogonal complement follows inductively by conditioning on the previous observations, as in [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER]]. In particular one can simulate this law by taking fresh independent $y_i$ without matrices. Call this the independent simulation.

Suppose there is $\gamma>0$ such that, for every fixed positive integer $p$ and every $i$,
$$
        \mathbb E|\langle u_i,\widehat u_i\rangle|^{2p}
                          \le O_p(n^{-\gamma p}) .                  \tag{2}
$$
The two simulations in (2) share only $\Theta$. The expectation includes $\Theta$.

For any function $F$ of the transcript, including the seed and public data, let
$$
                 m_F(\Theta,G)=\mathbb E[F\mid \Theta,G].
$$
The functions can take values in any finite-dimensional real Hilbert space. Norms in $L^2$ use its Euclidean norm. Let $T_\rho$ denote Gaussian smoothing of the matrices only, replacing $G$ by $\rho G+(1-\rho^2)^{1/2}\widetilde G$ and averaging over independent $\widetilde G$. Let $\mathcal P_{\le d}$ denote Hermite projection onto degrees at most $d$ of the matrices only, keeping the public data fixed.

## Theorem

For every fixed $C\ge1$ there is $b_C<\infty$ such that for all fixed $A\ge1$, all $\rho\in[0,1-n^{-C}]$ and every $\|F\|\le1$ pointwise,
$$
 \big\|(I-\mathcal P_{\le\lceil b_C A\rceil})T_\rho m_F\big\|_2
                      \le O_{A,C}(n^{-A}).                         \tag{3}
$$
The constants can depend on the query count and (2), and are independent of the function, output dimension and $\rho$. The same holds on every prefix. In the proof $\nu$ denotes $O_B(n^{-B})$ for all fixed $B$.

The smoothing in this statement is useful when the underlying inference on the original, unnormalised queries has a polynomial Lipschitz bound. One can then choose $C$ sufficiently large for the desired error.

## Preliminary facts

We give some details on dimension-independent estimates used below.

* A degree-$j$ Gaussian chaos is isometric, with the usual factorial normalisation, to the symmetric $j$th tensor power of the underlying Euclidean space. This follows by taking coefficients of $\exp(\langle z,x\rangle-\|z\|^2/2)$ in the Gaussian covariance identity, as in [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES]]. Gaussian smoothing multiplies this chaos by $\rho^j$. Conditional expectation onto the coordinates of a subspace $B$ acts by $\Pi_B^{\otimes j}$. In particular the operator norm of the product of two such conditional expectations on degrees $\ge j$ is at most $\|\Pi_B\Pi_{B'}\|^j$. These statements also hold tensoring with a Hilbert space of values.
* For a polynomial $P$ of fixed Gaussian degree at most $d$, $\mathbb E\|P\|^4\le c_d(\mathbb E\|P\|^2)^2$. In the scalar case expand in Wick tensors and use the Gaussian pairing formula, obtained by multiplying the exponential generating functions. There are boundedly many patterns for four factors and no pairs internal to one Wick tensor. Each complete contraction is bounded by the product of the Euclidean tensor norms. Indeed contract all edges between any two tensors and use the matrix product Frobenius norm inequality, repeating after each merger. Sum over the boundedly many degrees. For vector values apply Cauchy–Schwarz to pairs of squared coordinates and sum. Thus removing degrees $\le d$ from a bounded function also leaves a fourth moment bounded by a constant depending only on $d$ and the original bound. This holds conditionally when the projection uses just the last independent response.
* If $H_\alpha$ is a normalized multivariate Hermite polynomial of degree $j$, then for $0\le\rho\le1-n^{-C}$, $\rho'=(1+\rho)/2$,
$$
                   \|T_\rho(H_\alpha f)\|_2
                   \le c_j n^{Cj} \|T_{\rho'} f\|_2.              \tag{4}
$$
For a degree-$l$ input chaos the Hermite recurrence for multiplying by one coordinate has coefficients $\sqrt{l_i+1},\sqrt{l_i}$ on the two shifted basis elements. Successive multiplications give norm at most $c_j(l+j+1)^{j/2}$ and output degrees between $\max(0,l-j)$ and $l+j$. Only $2j+1$ such bands can overlap at a degree. The ratio $\rho^{\max(0,l-j)}/(\rho')^l$ is at most $2^j\exp(-n^{-C}(l-j)_+/2)$, also at $\rho=0$ with $0^0=1$. This proves (4) by summing squared norms. The band calculation applies directly by testing against finite Hermite polynomials for the bounded $f$ used here.

## Induction and transfer of overlap estimates

Prove (3) for successive prefix lengths, simultaneously for every $C$. It is exact at length zero. Assume it through length $h-1$ and fix $C$. In two runs with matrices of cross-correlation $\lambda I$, $0\le\lambda\le1-n^{-C}$, sharing only the public data besides this coupling, there is $\zeta>0$ such that
$$
   \mathbb E|\langle u_i,u'_j\rangle|^{2p}
                   \le O_{p,C}(n^{-\zeta p}),\qquad i,j\le h.       \tag{5}
$$
All such statements allow different indices on the two sides.

To see this, take $F=u_i^{\otimes 2p}$ on the prefix ending before $i$. The equal-index quantity in (5) is $\|T_{\sqrt{\lambda}}m_F\|_2^2$. The same argument with Cauchy–Schwarz handles unequal indices. For any one normalized Hermite polynomial $H_\alpha$ of the matrices, the expected square of the norm of its coefficient in $m_F$ is at most
$$
       (\mathbb E|\langle u_i,\widehat u_i\rangle|^{4p})^{1/2}
                    \le O_p(n^{-\gamma p}),
$$
by using two independent simulations with their underlying independent matrices and Cauchy–Schwarz on $H_\alpha(G)H_\alpha(\widehat G)$. There are at most $O_d(n^{2d})$ polynomials through degree $d$. Apply (3) with $C+1$ since $\sqrt{\lambda}\le1-n^{-C-1}$ for large $n$. Choose $A=c p$ with a fixed sufficiently small $c>0$, so $2\lceil b_{C+1}c p\rceil\le\gamma p/2$ for all sufficiently large fixed $p$. This proves (5) with a positive exponent for those $p$. Smaller powers follow by the moment inequality. This step uses the linear dependence of the cutoff on $A$.

## A last response and a second run

First prove that if $\|F\|\le1$ and $F^{>d}$ is its part of degrees greater than $d$ in the last response in the independent simulation, then
$$
                  \|T_\rho m_{F^{>d}}\|_2\le O_{A,C}(n^{-A})
             \quad\text{for } d=\lceil c_C A\rceil                \tag{6}
$$
for a sufficiently large constant $c_C$. The squared norm is the expected inner product of two copies with matrix correlation $\lambda=\rho^2$. Write $\mathcal H$ for the first history including the first seed and all its responses except the last one, and $y$ for the first last response. Conditional on $\mathcal H$, $y$ is standard normal. Take the last query to be forward to one particular matrix, with input $u$, and call the first forward span through this query $U$ and the first transpose span $V$. The other orientation follows by globally transposing that matrix.

Set $\theta=n^{-\zeta/4}$. Stop the second run before answering a query if its input has absolute inner product above $\theta$ with any first input of the same matrix and orientation, including $u$ when applicable. The probability of a stop is $\nu$ by (5) and arbitrarily high powers. Stopped runs give zero in the inner product, changing it by $\nu$ by the fourth moment bound. The stopping test uses $\mathcal H$ but does not require $y$.

We describe a simulation of the stopped second run conditional on $\mathcal H,y$. It will use a noisy vector and at most $h$ scalar observations of $y$. Put
$$
             \varepsilon=n^{-\zeta/16},\qquad
                   \sigma=n^{-(C+2)} .
$$
With independent standard normals define
$$
 z=\varepsilon y+\sqrt{1-\varepsilon^2}\,\eta,\qquad
 z'=\varepsilon z+\sqrt{1-\varepsilon^2}\,\eta'.
$$
The simulator sees $z'$, and does not see $z$. When a transpose query to the particular matrix is made, project its input by $Q_V$, orthogonalize it against the similarly projected earlier second transpose inputs and normalize to obtain $b_i$. The new observation is
$$
                         b_i^\top y+\sigma \xi_i,                   \tag{7}
$$
with independent standard normal $\xi_i$. The $b_i$ are orthonormal. Indeed prior to projection the second transpose directions are orthonormal, and their Gram matrix after projection differs from the identity by $O_h(\theta^2)$ in norm by the stopping rule. No observations of type (7) are needed for other queries.

### Verification of the simulation

For a Gaussian observation with covariance $R>0$ independent of the unknown parameter $y$ and mean $L y$ after subtracting a known vector, its information matrix is $J=L^\top R^{-1}L$. It is equivalent for simulation to the score, a Gaussian of mean $J y$ and covariance $J$. To verify this, form the score by $L^\top R^{-1}$ applied to the observation. The conditional Gaussian law of the observation given the score no longer involves $y$, using an inverse on the range when $J$ is singular. Independent observations add information by summing scores. A score of information $J_1+J_2$ for positive semidefinite $J_1,J_2$ can be split into two independent scores of these informations by sampling the two Gaussians conditional on their sum. This conditional law is independent of $y$ by the same calculation.

For each fixed prefix of second query directions the desired Gaussian observations conditional on $\mathcal H,y$ have a cumulative information matrix $J$. Appending one response, its conditional law given the preceding ones adds the information of the Gaussian residual after regressing on the preceding observations. This is the block Gaussian elimination formula for $L^\top R^{-1} L$. For adaptive queries the same conditional law applies at the realized prefix. Thus it suffices that the supplied observations have total information dominating the required information at **every** prefix. Maintain an unused score independent of past answers conditional on $\mathcal H,y$ and the past directions, with information the difference so far. Add new supplies, split off the desired increment and sample the next conditional answer. This induction is valid since new directions use only past answers, the seed and public data. Conditional on the past, the unused score has the specified Gaussian law with its current information. The simulator can use further independent random coins.

Here is the domination calculation. Write $A,D$ for the second forward and transpose spans for the particular matrix up to the prefix. In matrix space the subspace observed in the first run, including the final query, is
$$
        \mathcal S=\{B: Q_V B Q_U=0\}.
$$
Indeed the newly observed directions in (1) are perpendicular to the previous observations and add exactly the new part of the full query's subspace. The projections of the padding are separate private information. The corresponding second subspace is $\mathcal S'=\{B:Q_D B Q_A=0\}$. In orthonormal coordinates on $\mathcal S'$ the mean dependence on $y$ comes from $\lambda (Q_V y)u^\top$. The covariance is the restriction of $I-\lambda^2\Pi_{\mathcal S}$. This follows by conditioning the first matrix on its observed projections and adding the independent part of the second matrix. Other matrices and padding have no dependence on $y$ at fixed directions and no covariance with this block. Hence
$$
 w^\top Jw=\lambda^2\sup_{0\ne B\in\mathcal S'}
       \frac{|\langle (Q_V w)u^\top,B\rangle|^2}
               {\|B\|_F^2-\lambda^2\|\Pi_{\mathcal S} B\|_F^2}.      \tag{8}
$$
An empty supremum here is zero. All denominators are at least $(1-\lambda^2)\|B\|_F^2$, giving $J\preceq n^C I$.

Put $\mathcal B=Q_V D$. For $w\perp\mathcal B$, $w_0=Q_V w$ is perpendicular to $D$ as well as $V$. Then $B^\top w_0\in A$, and $\|\Pi_U\Pi_A\|\le h\theta$. The numerator is bounded by $h^2\theta^2\|B^\top w_0\|^2$. For $w_0\ne0$ the denominator is at least
$$
       \|Q_V B Q_U\|_F^2
       \ge \|Q_U B^\top w_0\|^2/\|w_0\|^2
       \ge (1-h^2\theta^2)\|B^\top w_0\|^2/\|w_0\|^2.
$$
Thus $J$ on $\mathcal B^\perp$ is bounded by $O_h(\theta^2)$ in quadratic form. Splitting $w$ between the two spaces and using the squared triangle inequality shows
$$
          J\preceq O_h(\theta^2)I+2n^C\Pi_{\mathcal B}
            \preceq \frac{\varepsilon^4}{1-\varepsilon^4}I
                            +\sigma^{-2}\Pi_{\mathcal B}.
$$
The last bound is exactly the information of $z'$ and (7). This proves the simulation.

### How the observed scalar directions vary

Use the full simulation just constructed. Put $\mathcal B=0$ on a stopped run for purposes of the next bound. We use an auxiliary law, defined below, with the same marginal given $\mathcal H,z'$ after integrating out $z$. For two independent choices of $\mathcal B,\widehat{\mathcal B}$ given $\mathcal H,z$ under this auxiliary law, there is $\zeta_1>0$ independent of $p$ such that
$$
             \mathbb E\|\Pi_{\mathcal B}\Pi_{\widehat{\mathcal B}}\|^{2p}
                         \le O_{p,C}(n^{-\zeta_1 p}).               \tag{9}
$$
First condition only on $\mathcal H$. Then the marginal second run has its true law, with the stopping rule. For any second input $v$ to a transpose of the particular matrix, the moment for two conditionally independent copies before stopping is
$$
           \mathbb E\|\mathbb E[v^{\otimes 2p}\mid\mathcal H]\|^2
            \le \mathbb E\|\mathbb E[v^{\otimes 2p}\mid\Theta,G]\|^2 ,
$$
where $G$ is the first matrix list. This is Jensen, since in the original coupling $\mathcal H$ and the second run are independent given $\Theta,G$. The right side is bounded by (5) for correlation $\lambda^2$. Removing pairs with a stop only decreases the even moment, and different input positions are covered by Cauchy–Schwarz.

Now add $z$ to the conditioning. In the simulation, if the observations (7) are integrated out given $\mathcal H,z'$, their law still depends on $z$ through the conditional law of $y$. To account for this dependence, use the following auxiliary law. Supply (7) sequentially with means $\varepsilon^2 b_i^\top z'$ and variance $1-\varepsilon^4+\sigma^2$, independently given the history. This is exactly the marginal law given $\mathcal H,z'$ with $z$ integrated out. Indeed conditional on $z'$ the residual in $y$ is isotropic and the previously observed directions are orthogonal to $b_i$. The choice of $b_i$ is a function of earlier observations and independent coins. Under this auxiliary law the second run depends on $z$ only through $z'$.

For a second input $v$ let $f(\mathcal H,z')$ be its conditional $2p$-tensor moment in this auxiliary law, with a zero vector on a stop. Conditional on $\mathcal H,z$ this moment becomes $T_\varepsilon f$ in the variable $z'$. Each Hermite coefficient in $z'$ has expected squared norm $O_{p,C}(n^{-\zeta p})$ by Cauchy–Schwarz with two independent draws given $\mathcal H$, using the just-proved moment with $2p$ and the unit second moment of the Hermite polynomial. There are $O_l(n^l)$ coefficients through fixed degree $l$. The remaining squared norm is at most $\varepsilon^{2(l+1)}$ since $\|f\|\le1$. Take $l=\lfloor\zeta p/2\rfloor$. This proves the conditional-copy power bound with a smaller positive exponent under the auxiliary law. On success the Gram estimate after projection and the stopping test give
$$
        \|\Pi_{\mathcal B}\Pi_{\widehat{\mathcal B}}\|
            \le C_h\left(\max_{i,j}|v_i^\top\widehat v_j|+\theta^2\right)
$$
for unprojected direction lists $v_i,\widehat v_j$. This proves (9) under the auxiliary law.

### Estimating the high degrees

Use the auxiliary law to sample the second transcript, and independently given $\mathcal H,z$ put $y=\varepsilon z+\sqrt{1-\varepsilon^2}\,w$ with $w$ standard normal. This gives the correct marginal of $(\mathcal H,y,z,z')$. For the true joint law, reweight by the product $L$ of likelihood ratios for the scalar observations (7). Each numerator is the normal density with mean $b_i^\top y$ and variance $\sigma^2$, and each denominator is the density specified in the auxiliary law. Conditional on all auxiliary variables except $w$, this product is a function of $\Pi_{\mathcal B}w$ on a successful run. This change of measure follows by multiplying the conditional densities in chronological order. In both laws the algorithms for sampling the remaining data from $z'$ and these scalar observations are identical.

Keep only scalar observations within $\sqrt{(16A+8)\log n}$ standard deviations of their **auxiliary** means. This costs $O_h(n^{-8A-4})$ in probability under the true law because the scalar observations and history, with $z$ integrated out, have exactly the auxiliary law conditional on $\mathcal H,z'$. The resulting error in the inner product is $O_{A,C,d}(n^{-4A-2})$ by the two fourth moment bounds. On the retained event,
$$
                         L\le n^{c_1 A}
$$
for a constant $c_1$ depending on $h,C$ but independent of $A,d$. The event uses no $w$ in the auxiliary description.

Write $g(w)=F^{>d}(\mathcal H,\varepsilon z+\sqrt{1-\varepsilon^2}\,w)$. In expectation over $\mathcal H,z$ its squared $L^2(w)$ norm is at most one. The part of $w$-degree below $j=\lceil d/2\rceil$ has expected squared norm at most $(2\varepsilon)^d$ for large $n$. Indeed a normalized degree-$l$ Hermite tensor in $y$ splits between $z,w$ with squared shares $\binom li\varepsilon^{2(l-i)}(1-\varepsilon^2)^i$ for $w$-degree $i$. This follows by splitting the generating function. For $l>d$, summing over $i<j$ costs at most $(2\varepsilon)^l$ and different total degrees stay orthogonal.

On the $w$-degrees at least $j$, let $P_{\mathcal B}$ be projection onto functions of $\Pi_{\mathcal B}w$ in those degrees. Under the auxiliary law, conditionally on $\mathcal H,z$,
$$
       \|\mathbb E[P_{\mathcal B}\mid\mathcal H,z]\|^2
              \le \mathbb E[\|\Pi_{\mathcal B}\Pi_{\widehat{\mathcal B}}\|^j
                                \mid\mathcal H,z].
$$
Indeed square the operator using independent copies and apply the tensor-power bound. Moreover $\|g\|_2^2$ as a function of $\mathcal H,z$ has bounded second moment by Jensen and the fourth moment estimate. Applying Cauchy–Schwarz to the quadratic form of the averaged projection, then (9), gives
$$
            \mathbb E\|P_{\mathcal B}g\|_2^2
                         \le O_{C,d}(n^{-\zeta_1\lfloor j/2\rfloor/2})
$$
for $d\ge4$. Here the norm inside the expectation integrates $w$.

In the inner product on the retained successful event, first integrate in $w$. We may replace $g$ by its projection onto functions of $\Pi_{\mathcal B}w$, since the only other dependence on $w$ is through $L$. The second transcript function has expected squared norm at most one with the success indicator under the auxiliary law by equality of marginals. Thus the absolute inner product is bounded by
$$
       n^{c_1 A}\left((2\varepsilon)^{d/2}
                 +O_{C,d}(n^{-\zeta_1\lfloor j/2\rfloor/4})\right).
$$
Taking $c_C$ sufficiently large in (6) gives $O_{A,C}(n^{-2A})$, including the discarded events. This proves (6).

## Returning to the earlier responses

It remains to derive (3) at length $h$. Replace $F$ by its Hermite projection through degree $d$ in $y$. Write each degree $l\le d$ as an expected polynomial over the padding at that last query. Conditional on the history, averaging that padding turns $H_\alpha(y)$ into the Wick tensor of the corresponding linear functionals of $G$ alone. Indeed the generating exponential restricted to independent padding has expectation one. Therefore the conditional mean of the projected function is a sum
$$
                     \sum_{|\beta|\le d} H_\beta(G)m_{f_\beta}(\Theta,G),
$$
where $f_\beta$ are functions on the preceding prefix bounded in norm by one. The bound follows from Bessel's inequality for the last response, then applying a tensor power of the contraction from its coordinates to matrix coordinates. Equivalently, freeze the history, evaluate the projected polynomial on a fresh matrix with that history fixed, and integrate the padding. Its $L^2$ norm is at most one, and the coefficients in the fresh matrix are exactly $f_\beta$.

By the induction hypothesis with $C+1$, approximate $T_{\rho'}m_{f_\beta}$ through degree $d_0=\lceil b_{C+1} A'\rceil$ with error $O_{A',C}(n^{-A'})$, where $\rho'=(1+\rho)/2$. Use (4) on the part of $m_{f_\beta}$ above degree $d_0$. Its contribution after multiplication and smoothing at $\rho$ has norm at most $O_{d,A',C}(n^{Cd-A'})$. The rest is polynomial of degree at most $d+d_0$. There are $O_d(n^{2d})$ terms. Take $A'=A+(C+2)d+1$ and combine this bound with (6). The total approximation degree is bounded by a fixed multiple of $A$. Orthogonal projection has at most this error, proving (3) and closing the induction.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[LAZILY_TRAINED_SCALAR-FREE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 32]].
