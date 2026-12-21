# STATEMENT

**Theorem 56.** Keep exactly the masks, Gaussian random draws, hidden matrices, sharp clips and two-term readout of $A_{{\rm win},d}$ from [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]]. Change only the initial formula to
$$
       h^0=g\odot\max(-q,\min(q,x))+ q(q^2-g).                   \tag{1}
$$
Every full active coordinate retains its original value. Each inactive coordinate now has the model-dependent value $q^3$. Partially active coordinates use (1) without a saturation assumption. Thus when all windows are full and active coordinates saturated, every initial entry has magnitude $q^3$ and the same original binary signs remain the only fresh information.

For $d=3$ this architecture is advice-free mechanistic at **every order including zero**. For every fixed $d\ge2$ this holds for every integer $k\ge0$ satisfying
$$
             \frac{2^{-d}(k+1)}{(1-2^{-d})(1-2^{1-d})}
                               >3-2\sqrt2 .                       \tag{2}
$$
With $n=N$, the architecture is regular, has noise $V_n\asymp n^{-(4p+5)}$ with $p=d+3$, and satisfies the same forward-pass lower bound as Theorem 24(b).

Only the modified window is covered. The key cost at order zero is to restrict both dimensions of each matrix, including the output dimension of the last one. On $n$ independent samples the last product at depth three has dimensions $n^{7/8},n^{3/4},n$ up to logarithms. The rectangular exponent is
$$
                      \frac{5329}{2688}<2 .
$$
All fresh inputs can therefore be sampled without a Hermite correction.

# PROOF

## 1. The varying coordinates

Write $K=k+1$, $n=N$, $u=1+\ln n$ and $\nu=O_L(n^{-L})$ for every fixed $L$. It suffices to treat
$$
               n^{-k-10}\le q\le u^2/n,\qquad J\le u^5
$$
where $J$ is the number of active windows, including partial ones. The upper cutoffs fail only with probability $\nu$ by Theorem 24. The contribution below the lower cutoff to the squared risk of returning zero is $O(n^{-(4p+4)(k+10)})$ by the output bound there. No saturation test is imposed.

Use $n^K$ independent inference inputs, all independent also of the model. Write $s^\ell=h^\ell/q^{3+\ell}$ as usual. Take a baseline $s_*^0=\mathbf1$ and compute
$$
        Y_*^\ell=\bar M_\ell s_*^{\ell-1},\qquad
             s_*^\ell=\operatorname{clip}_{[0,1]}(Y_*^\ell/q)
                       \quad(1\le\ell\le d).
$$
This takes $\widetilde O(n^2)$ for fixed depth. Every baseline vector has norm at least $c\sqrt n$ off probability $\nu$, by bounded Gaussian row probabilities of a clipped one, followed by concentration. Indeed the initial norm is $\sqrt n$ and for incoming norm at least $\sqrt n/4$ each margin exceeds $q$ with probability above $1/3$ for all large $n$.

Put
$$
                a_\ell=1-2^{-\ell},\qquad
                m_\ell=\lceil n^{a_\ell}u^{10}\rceil,\qquad
                B_\ell=n^{-2^{-\ell}}u^7 .
$$
Take $I_0$ to be the set of active windows. For each layer $\ell\ge1$ let
$$
                      I_\ell=\{j:|Y_{*,j}^\ell|\le 3B_\ell\}.
$$
Off probability $\nu$, simultaneously for every sample,
$$
                     |I_\ell|\le m_\ell,\qquad
            \operatorname{supp}(s^\ell-s_*^\ell)\subseteq I_\ell.
                                                                    \tag{3}
$$
This holds initially even in partial windows by (1), with differences of magnitude at most two. For the induction, the next displacement
$\bar M_\ell(s^{\ell-1}-s_*^{\ell-1})$ has conditional coordinate standard deviation at most $2\sqrt{m_{\ell-1}/n}$ given prior layers and all samples satisfying the previous bounds. Uniformly over sites and samples its magnitude is at most $B_\ell$ by Gaussian tails with the extra logarithms. Outside $I_\ell$ the new clip is the same endpoint in all cases, since $q<B_\ell$. The size bound for $I_\ell$ follows by row independence and the upper bound $C B_\ell$ on the conditional probability, using the norm event for the baseline. These arguments for the displacement and the count apply separately, without conditioning one on the other. They still apply if the constant three defining a set is replaced by any number in $[2,4]$.

## 2. Costs of the sampled passes

All the corrections in (3) can be computed in order by the single product per layer
$$
                \bar M_\ell[I_\ell,I_{\ell-1}]\,
              (s^{\ell-1}-s_*^{\ell-1})[I_{\ell-1},:]
$$
where the right side lists the $n^K$ samples. Add the corresponding baseline margins, clip and continue. The first product has only polylogarithmically many inner coordinates and fits within $\widetilde O(n^{1+K})$ by direct summation. Readout and all sample preparation also fit this cost.

For $\ell\ge2$ put $z=2^{-\ell}$, $a=1-z$, $b=1-2z$. The matrix product exponents are $(a,b,K)$ after padding, ignoring logarithms. Use Theorem 1 of [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent paper]]. The trivial branch applies for $b\le aK/(a+K)$ and then its value $a+K$ is strictly below the budget exponent $1+K$. Equivalently, this is the case $x=zK/(ab)\ge1$. For $0<x<1$ subtracting the budget exponent from the other branch gives
$$
  \frac{(ab+aK+bK)^2}{4abK}-(1+K)
    =\frac{z^2 K}{4ab}-\frac{3z}{2}+\frac{ab}{4K}
    =\frac z4(x+1/x-6).
$$
This is negative precisely when $x>3-2\sqrt2$. It suffices to check at $\ell=d$ since $x$ decreases with $\ell$. For $d=3$ and $k=0$ we have $x=4/21>3-2\sqrt2$, giving the stated all-orders claim.

The strict slack absorbs the logarithmic padding and the arbitrary exponent loss of a fixed rational bilinear base formula. More explicitly, increase $a,b$ by small fixed rationals preserving the strict inequality by continuity. Take base size a sufficiently large common denominator power as in the rectangular product construction of Theorem 25, extended directly to the three rational exponents. The recursion costs the rank times the subproblem cost plus linear work in the three matrix sizes with a fixed base-dependent factor. All three size exponents are strictly below $1+K$. Clearing the fixed denominators along the logarithmically many levels and using exact dyadic arithmetic gives polylogarithmic bit and printing overhead.

The model-dependent selection of submatrices uses only the known baseline vectors. Use sorting and prefix replication for the masks and queried entries, with $\widetilde O(n^2+n^{1+K})$ total cost outside the products. Allocate the capacities $m_\ell$, capped by $n$, and return zero on overflow. To handle the printed arithmetic, couple the printed model and fresh draws to their Gaussians as in Theorem 24. The cutoff and selector tests transfer by the same density and concavity bounds. All normalized values and products on the retained interval have polynomial error amplification at fixed $k,d$, so dyadic guard precision of polylogarithmic length suffices. The tests at $3B_\ell$ with rounded data give sets between the true $2B_\ell$ and $4B_\ell$ choices except on negligible failures. The proof of (3) uses the larger capacities and the smaller inclusions, requiring no transfer of a hidden sign on a rounding boundary. On listed sites the ordinary clips are evaluated and are Lipschitz. Thus the final sample average differs by negligible error from the exact average on retained good events. Clip the output of the estimator to $[0,2]$.

The real sample average has risk $V_n/n^K$ before rounding and branch errors. With the lower noise bound below, the additional errors are negligible or smaller than this scale. The total cost is $\widetilde O(n^{k+2})$. The usual budget convention in Theorem 24, including [[SAMPLING_THEN_ENUMERATION]] below threshold, gives the asserted advice-free orders.

## 3. Noise and separation

On the event $E_r$ of Theorem 24 the full active coordinates are unchanged, while every inactive normalized coordinate equals one. Thus $\sqrt{n-J}\le\|s^0\|\le\sqrt n$ uniformly for all fresh input settings. Two inputs opposite on one saturated active coordinate have normalized initial directions at distance at least $2/\sqrt n$. At the first layer the probability of a $(1,0)$ clip mismatch at each site is at least $1/(\pi\sqrt n)-Cq\ge c/\sqrt n$, and the same for $(0,1)$, by the Gaussian angle formula. With failure at most $\exp(-c'\sqrt n)$ each orientation occurs on at least $c'\sqrt n$ sites and both norms are at least $\sqrt n/4$. Then the two outgoing normalized directions are separated by at least $c n^{-1/4}$. Iterating the same argument at the remaining layers gives at least $c_d\sqrt n$ mismatches of both orientations at the end off probability $\nu$.

For $\psi_x=(1,(\mathbf1+s^d(x))/\sqrt n)$ and $e_x=\psi_x/\|\psi_x\|$ this gives $1-\langle e_x,e_{x'}\rangle\ge c_d/\sqrt n$ as in Theorem 24. The two-spike bound there is now $O(q^6 n^{1/4})=o(q^5)$ on the separated pairs. The chance of no opposite saturated coordinate is unchanged. The noise upper bound uses only the bounds on the output and the norm of $\psi_x$, so the two-copy argument gives $V_n\asymp n^{-(4p+5)}$. In the flattening argument of Theorem 24(b), powers of a separated inner product at exponents at least $n^2/128-2$ are still negligible. Both blocks of that proof and its transfer apply unchanged, proving the forward-pass lower bound there.

Each normalized input entry has magnitude at most one, including on partial windows. The later unnormalized activations obey the original caps. Permutation symmetry and the bounded moments of the normalized operator norms control individual preactivation second moments. The remaining range, template and coupling arguments of Theorem 24 apply. For positivity at finite widths one may use the original all-active positive-probability assignments where (1) is unchanged.

In the original problem the inactive coordinates are zero. On a band with $J$ active coordinates the initial normalized vector then has norm at most $\sqrt J$. At $J=O(\log n)$ the first margin need no longer have a bounded density, so the first list estimate in (3) does not follow.
