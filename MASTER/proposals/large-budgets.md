# From long batches to deterministic integration

[Master](../../MASTER.md) · **Proposed proof**

Very long batches allow many samples. At larger budgets deterministic integration and an unbiased correction replace them.

1. [Exact products against very long lists via Walsh shifts](#very-long-walsh-products)
2. [Exponential of a polynomial on a box in singly exponential bit cost](#box-exponential-integrals)
3. [Integration of a Gaussian response transcript and a finite correction](#smooth-transcript-integration)
4. [Precision choices without knowing a lower bound on noise](#effective-precisions)

Section and equation numbers are local to each argument.

<a id="very-long-walsh-products"></a>

## Exact products against very long lists via Walsh shifts

### Result

Let $n\ge2$, $t=\lceil\log_2(n+1)\rceil$, and $L\ge 2^{Ct^2}$ for an absolute constant $C$ sufficiently large. For every $\epsilon>0$ a uniform circuit multiplies an $n\times n$ by an $n\times L$ matrix, both on signed integers of $O(t)$ bits, **exactly** with
$$
                   O_\epsilon(nL t^{3+\epsilon})                    \tag{1}
$$
NAND edges and printing time. The same holds for $O(t)$-bit dyadics with $O(t)$ fractional places by clearing the two binary points. The word convention is that of [motivation](../motivation.md), so $O(\log(nL))$-bit names fit, and no operations on data words are free within the circuit.

Use pairs of **four-letter** alphabets, translate by XOR and apply the fast dyadic Walsh circuit of [The logarithmic exponent of finite Fourier transforms](../../resources/THE_LOGARITHMIC_EXPONENT_OF_FINITE_FOURIER_TRANSFORMS/THE_LOGARITHMIC_EXPONENT_OF_FINITE_FOURIER_TRANSFORMS.md), §5, in an odd ring. This saves nearly a full power of $t$. Arithmetic matrix multiplication exponents for fixed rectangular shapes are not affected, since $L$ is superpolynomial.

### Isolated sets of addresses

Take $r=\lceil\log_3 n\rceil$, $a=3^r$, $p=3/16$, and let $Q$ be the least power of two at least $32r$. Take $k=rQ$ pairs of coordinates $(A_j,B_j)$ indexed by $j\in[r]\times\mathbb F_Q$, each coordinate a pair of bits. The address space is the group $G=\mathbb F_2^{4k}$, of size $W=2^{4k}$. A set $S$ of $r$ positions is active on the input side of an address if on every position of $S$ the first letter is zero and the second nonzero. On the output side reverse these requirements. A uniform address is active on either given side for $S$ with probability $p^r$.

A packet for $S$ fixes the two letters at every position outside $S$. It contains $a$ active input addresses and $a$ active output addresses, indexed in order by the $r$ nonzero letters. For a chosen family of sets it is isolated when $S$ is the only active input set at its input addresses and the only active output set at its output addresses. One address on each side suffices to check this because each status is determined by zero versus nonzero letters.

Take the graphs on the $r$ prescribed distinct abscissas of polynomials over $\mathbb F_Q$ of degree less than $h$, where $h$ is minimal with $Q^h\ge p^{-r}$. At large $r$, $h\le r$. Distinct graphs agree at fewer than $h$ positions. For $j<h$ the probability of agreement at $j$ specified positions for two independent graphs is $Q^{-j}$ by the Vandermonde determinant, so for two uniformly chosen distinct graphs it is at most $2Q^{-j}$. Consequently
$$
 \mathbb E[p^{-|S\cap T|}]\le 1+2\sum_{j\ge1}\binom rj[(p^{-1}-1)/Q]^j<3
$$
over distinct graphs. Delete a graph of at least average incident weight until $H=\lfloor p^{-r}/32\rfloor$ graphs remain. The bound on the average cannot increase. This takes $2^{O(t)}$ time even with naive score recomputation on integers scaled by $3^r$, using a field found by elementary trial of irreducibles. The number $Q^h$ is at most $Qp^{-r}$.

A random packet for a random retained set has expected number of competing input sets at most $3(H-1)p^r$, since a second set must have the right pattern on its positions outside $S$. The same holds at its output. By a union bound at least $1-6/32$ of packets are isolated. Their number is $\Theta(W/a)$ since the total is $H16^{k-r}=Hp^r W/a$. On both sides distinct isolated packets are disjoint. The printer can enumerate each graph's active addresses, increment counters capped at two on each side, then enumerate a second time to select the packets. The total number of active addresses, counting multiplicity, is $O(W)$. Even handling addresses by scanning $O(k)$ letters per address fits (1). All these computations use public integers alone.

### The operator

Pad the left operand to an $a\times a$ matrix $M$ and the right operand to $a$ rows. Load one column into each selected isolated packet, using its $a$ input addresses. Unused addresses receive zero. Denote this array by $v$. For each retained set $S$ let $e_S(i,j)$ be the address zero outside $S$, with $r$ active pairs consisting of the nonzero letters for $i$ in the first component and those for $j$ in the second. Define the kernel
$$
                  D(e_S(i,j))=M_{ij}
$$
and zero elsewhere. All indicated locations are distinct. Take the group convolution $D*v$, but select only contributions from input $x$ to output $z$ for which
$$
   d(z)-d(x)\equiv2r\pmod{4r+1},\qquad
           d(x)=\#\{A_j\ne0\}-\#\{B_j\ne0\}.                         \tag{2}
$$
The indicated operation consists of $4r+1$ ordinary convolutions, each on one residue class of the input, at each output reading only its prescribed class. All selections are data-independent wiring.

A summand shifts by $e_S(i,j)$, so $|d(z)-d(x)|\le2r$. Equation (2) is equivalent to maximal gain. This requires that on every active position the first letter was zero and becomes nonzero and the second was nonzero and becomes zero. Hence the original address is active on the input side for $S$, with second letters exactly those of $j$. The resulting address is active on the output side for $S$, with first letters those of $i$. At an occupied input address $S$ must be its own packet's set by isolation. The shift leaves the rest of the packet unchanged. Reading isolated output addresses thus gives exactly the requested matrix products.

### The cost in NAND

All arithmetic can be done modulo $B=2^b-1$ for $b=O(t)$ chosen so $B$ is more than twice the magnitude bound on every final signed dot product. For example with absolute input bounds $2^f$, use $b=2f+t+3$. Intermediate integers may be arbitrarily large. This odd ring admits the coefficient homomorphism from $\mathbb Z[1/2]$, so the identities of the binary Fourier circuit apply. Addition and subtraction use a bounded number of $O(t)$-cost ripple operations and conditional corrections. A fixed dyadic factor uses a cyclic rotation, a bounded number of additions and sign handling. Multiplication of arbitrary ring operands costs $O(t^2)$ with schoolbook bit products and modular folding of the two halves, canonicalizing zero. Signed inputs and the unique signed output representative use linear bit cost.

Let $H_0=2^{-2k}D_2^{\otimes 4k}$ with $D_2$ the two-point sign Fourier matrix. Then
$$
                 D*v=2^{2k}H_0\big((H_0D)\odot(H_0v)\big).
$$
The output scaling is again a cyclic rotation modulo $B$. Proposition 5.2(2) of the Fourier paper gives a uniform implementation of $H_0$ by $O_\theta(W k^\theta)$ dyadic linear gates for each $\theta>1/2$ with a fixed finite set of coefficients. The identity over the dyadics is an exact circuit identity. No numerical stability estimate is needed after applying the ring homomorphism.

For clarity the uniformity and coefficient claims here use the simultaneous assertions of §§5.4–5.5. At one level with $d$ bits the normalized circuit takes child width the largest suitable even number $f\le(d-r_0)/A$, with $r_0,A$ fixed for the chosen $\theta$. It groups independent slices from the remaining bits into constant-size batches, pads the last, and uses a fixed finite template. Its recursion per array entry obeys $T(d)\le C_0+c_0 T(f)$ with $c_0<A^\theta$ by (5.3) and the inactive-bit allowance. Pointwise reindexings and the signs are printable with constant amortized work per entry by enumerating prefixes of the $f$ digit columns, tracking both addresses by fixed stride increments and sign exponents by fixed local updates. The number of extensions per prefix is constant, so no scan over all $d$ bits per entry is needed. Matrix coefficients at the normalized level descend to a fixed finite list of dyadics. This is why one can use the linear bit price per Fourier gate. Address computations on $O(k)$-bit names cost one word operation as in [motivation](../motivation.md). Emitting the gates, including internal fan-out and masked initial locations, costs $O_\theta(W k^\theta t)$ per transform. Explicit tables for a fixed template, however large, do not grow with $n$.

Use $\theta=1/2+\epsilon/2$. A batch costs
$$
  O_\epsilon\!\left(kW+(4r+1)W(k^\theta t+t^2)\right)
                      =O_\epsilon(Wt^{3+\epsilon}).
$$
This includes the diagonal products in the Fourier basis. The table of $D$ costs only $O(Wt)$ plus $2^{O(t)}$ steps by enumerating the indicated $e_S$. Loading columns, retrieving answers and handling the constant inputs fit the same bounds. The last pruning traversal can be charged to all emitted gates. Choosing the constant in the assumed lower bound on $L$ large enough, $\Theta(W/a)$ columns fit in a batch and $O(aL/W)$ batches suffice even with final padding. Fixed exceptional $n$ use ordinary multiplication. This proves (1). $\square$

The estimate is for a fixed $\epsilon$ and has no uniform constant as $\epsilon\downarrow0$. In the error-sum application saving the remaining $\epsilon$ would matter even though it disappears in an arithmetic exponent. This example exhibits why keeping only the number of nominal samples or only the scalar rank gives incomplete cost comparisons.

<a id="box-exponential-integrals"></a>

## Exponential of a polynomial on a box in singly exponential bit cost

### Estimate

Fix a degree bound $d_0$ and fixed polynomial bounds in $n\ge2$. A circuit receives coefficients of two complex rational polynomials $P,Q$ on $r=O(n)$ real variables of degrees at most $d_0$. Coefficients have polynomial bit length and at most polynomial absolute value. For the computation use a common positive denominator of polynomial bit length. A box $B$ is a product of intervals with integer endpoints bounded by a polynomial in $n$. Uniform NAND circuits return dyadic real and imaginary parts of
$$
                      \int_B P(x)e^{Q(x)}\,dx                       \tag{1}
$$
to absolute error $2^{-p}$ for any prescribed polynomial $p=p(n)$, in $2^{O(n)}$ time to print and execute. The $O(n)$ in the exponent is needed for the dimension and degree only. More precisely the price is $C_{d_0}^r$ times a polynomial in the input lengths, $n$, the absolute bounds and $p$, with fixed exponents depending on $d_0$. The same construction permits the coefficient list to be generated in circuit from other model inputs. A common denominator can always be supplied by multiplying all denominators, since there are polynomially many coefficients.

The proof combines the proposal of the budgets team to reduce moments by parts with **two** choices important for cost. We only need formal Taylor coefficients at one endpoint of an interpolation. The diagonal damping used for degree reduction cancels completely at the other endpoint. We keep all boundary faces throughout.

### Proof

Choose an even integer $d>d_0$ with $d\ge2$ and put
$$
     D(x)=\sum_{i=1}^r x_i^d,\qquad G=D+Q,\qquad
                     U(t,x)=\exp(-D(x)+tG(x)).
$$
Write $T$ for a polynomial bound on $1+|G|$ on $B$, obtained by summing coefficient bounds times monomial bounds. Thus $\operatorname{vol}(B)\max_B(1+|P|)\le 2^{\operatorname{poly}(n)}$. For each $x$ the Taylor tail after degree $L$ at $t=1$ in $U$ has absolute value at most
$$
                  e^T T^{L+1}/(L+1)!,
$$
since $D\ge0$. A polynomial $L$ makes the integrated error after multiplication by $P$ at most $2^{-p-3}$. For example take $L+1$ larger than $8T$, $4(p+5)$ and four times a positive bound on the base-two logarithm of the volume times the above maximum, and increase this choice by a constant factor if necessary. All degree and size bounds may be fixed by the printer using the input formats. If any interval is degenerate in (1) return zero. The zero-dimensional case is point evaluation.

A face $F$ assigns each coordinate either its lower endpoint, its upper endpoint or a free interval. For a multi-index $\alpha$ on the free coordinates let
$$
        h_{F,\alpha}(k)=[t^k]\int_F x^\alpha U(t,x)\,dx_{\rm free}.
$$
Use the full exponential including the terms with frozen coordinates. On a point face integration is evaluation. The integrals are entire in $t$ by compactness. For each $0\le k\le L$ keep **all** indices with $|\alpha|\le H=(d-1)r+d$. This costs at most
$$
                3^r\binom{H+r}{r}\le C_d^r
$$
states per level for $r\ge1$. Call the indices with all free exponents $<d$ basic. For $k\ge1$ the basic coefficients satisfy
$$
   k h_{F,\alpha}(k)
          =\sum_{\nu} (G|_F)_\nu h_{F,\alpha+\nu}(k-1),              \tag{2}
$$
with $(G|_F)_\nu$ the monomial coefficients in free variables. The total degree remains at most $H$.

At each level first compute the basic indices. For all other indices take any deterministic choice of free $i$ with $\alpha_i\ge d$. Write $\gamma=\alpha-(d-1)e_i$, let $[a,b]$ be the interval, and write $\gamma'$ for the index with component $i$ deleted. Write $F_a,F_b$ for the faces with $i$ frozen to the respective endpoints. Integrating $\partial_i(x^\gamma U)$ gives
$$
\begin{aligned}
 d\big(h_{F,\alpha}(k)-h_{F,\alpha}(k-1)\big)
   &=\gamma_i h_{F,\gamma-e_i}(k)
      +\sum_\nu ((\partial_i Q)|_F)_\nu h_{F,\gamma+\nu}(k-1)\\
   &\quad -b^{\gamma_i} h_{F_b,\gamma'}(k)
              +a^{\gamma_i}h_{F_a,\gamma'}(k).                     \tag{3}
\end{aligned}
$$
Terms at level $-1$ are zero. The same-level indices have strictly smaller total degree. The differentiated polynomial term has total degree at most $|\alpha|-1$. This proves that increasing total degree at each level is legal. There is no assertion of a bounded number of substitutions per monomial. Expanding the reduction tree without reusing subproblems could lose the bound. The singular factor $1-t$ of the differential system has caused only the level-$k-1$ term in (3).

At $k=0$ the basic entries are products of univariate integrals $\int_a^b u^j e^{-u^d}du$, $0\le j<d$, and frozen factors $e^{-a^d}$ or $e^{-b^d}$. Compute each of these to any polynomial number of bits by the ordinary Taylor polynomial of the exponential, integrated termwise for an interval. A polynomial number of terms suffices by the same tail estimate, and the products, factorials and rational sums have polynomial bit length. These constants can be printed as dyadics.

To justify precision, the dependency depth of (2)–(3) is at most $(L+1)(H+2)$ if each linear row counts as one step. The sum of absolute values of coefficients in each row is at most $2^{\operatorname{poly}(n)}$ by the endpoint powers, the degree bounds and the coefficient sizes. This holds also for the final sum of the full-face coefficients multiplied by $P_\nu$ over $0\le k\le L$. The logarithm of the error amplification is polynomial. The same is true for the initial products by the product rule for differences and polynomial bounds for each of their $O(n)$ factors. Thus a polynomial number of guard bits in the initial factors keeps total propagated absolute error below $2^{-p-3}$. The constants can be chosen by these explicit row and depth bounds, independently of the coefficient inputs.

After the initial approximations all arithmetic can be exact rational arithmetic. A common multiple for every row denominator is, for example, $d(L+1)!$ times the common denominator of the input coefficients. A power of it with exponent the maximal dependency depth, times the common dyadic denominator for the initial products, suffices to bound all reduced denominators including the output sum after one more row. One may align to the corresponding **level of the dependency order** at each step and carry forward unused factors. Numerators have polynomial bit length by the same absolute row bounds. Each rational operation can use uniformly printed polynomial-bit schoolbook Boolean arithmetic, with a final dyadic rounding using the remaining slack. The table is generated in exponential time by enumerating faces and compositions of total degree up to $H$. Even exhaustive state lookups by the printer square only the dimension factor. This proves the lemma. $\square$

### Use

[smooth transcript integration](large-budgets.md#smooth-transcript-integration) uses (1) after independent Gaussian response noise has made all the transforms integrable. Compact boxes there are essential. Applying a Fourier integral over both unrestricted responses and unrestricted dual variables and then exchanging all integrations would need a separate proof. The diagonal potential $D$ is absent from both the sampler and the desired integral.

<a id="smooth-transcript-integration"></a>

## Integration of a Gaussian response transcript and a finite correction

### Statement

Fix the inference program of a [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) with a polynomial bound on its input model words. Fix an integer $a\ge1$. Write $n=N$, $b=\lceil\log_2(n+1)\rceil^2$. Let $S$ be the actual clamped inference with all its grid operations. There are two uniformly printed circuits on the model bits alone or on these bits plus private fair coins, computing dyadics $I(W)$ and $Z(W,R)$ respectively, with
$$
 \begin{aligned}
  \left| I(W)+\mathbb E[Z\mid W]-\mu_N(W)\right| &\le 2^{-n^4},\\
                    \mathbb E[Z^2\mid W]        &\le n^{-a}.           \tag{1}
 \end{aligned}
$$
These hold uniformly on valid model realizations for all sufficiently large $n$. The price of $I$ is $2^{O_{A,a}(n)}$. The price of one $Z$ is $O_{A,a}(n^{P_A})$ for some fixed $P_A$ **independent of $a$**. Prices include printing and evaluation. Both outputs can use $O_A(n^6)$ places after the point and $O_{A,a}(\log n)$ integer bits. Here $A$ denotes the architecture including the Gaussian templates. The powers 4 and 6 are for convenience. A larger fixed exponent of required precision would still give a polynomial correction cost independent of $a$.

These signed dyadic outputs are internal ports of the estimator, combined before the final projection and [circuit](../definitions/CIRCUIT.md) output encoding. If there are no visible model bits, $I$ may use one private bit solely to generate NAND constants as in [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md). Its value is independent of that bit.

For the model completion use [linear model access](access.md#linear-model-access) or directly the word-access construction of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). In this lemma full polynomial time is available in the printer and no lower bound on the number of live words is necessary. Complete any unseen word bits by a valid minimum-magnitude pattern, completing fully unseen words by zero. By pruning the original grid output is unchanged for all fresh inputs. The completed model is in the required polynomial box by [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md). All subsequent references to model entries use this same completion.

### Smooth real experiment

Choose a fixed large $B\ge1$ later and write $\sigma=n^{-B}$. Perform the program in real arithmetic, using the exact rational $1/n$ in means and a rational $\rho$ with $|\rho-n^{-1/2}|\le\sigma$ in every matrix normalization. For example take the greatest multiple of $\sigma$ below $n^{-1/2}$ by integer square comparison. Use actual completed model values, exact fixed rational coefficients, and independent standard normals for all fresh draws. Make these changes.

* At **each** call to a fresh square matrix, including every transpose and every repeated use, add an independent vector of standard normals times $\sigma$ to its response. Use the same original fresh matrix for all calls to that matrix.
* At every scalar maximum of operands $u,v$, use $\max(u+\sigma r,v)$ for a new independent standard normal $r$. This includes each entry in a vector maximum. Use two more such gates for the output clamp, writing it as the lower maximum followed by a negated maximum for the upper bound $2-2^{-b}$.

Call the resulting scalar $T$. It is continuous in all Gaussian coordinates and
$$
                  |T|\le 2+\sigma|r_{\rm last}|.                    \tag{2}
$$
Indeed the first clamp is nonnegative, and only the second perturbation can bring it below zero. On a box of side $2n^C$ for the original Gaussians and perturbing Gaussians, all intermediate values and all Lipschitz constants in the entries and additive errors are bounded by $n^{C'}$ for fixed $C'$ independent of $B$. This follows successively from the finite list of instructions, maxima being 1-Lipschitz in the sup norm, with at most $n$ terms in each sum. In particular the perturbations and the normalization replacement on $[-n,n]$ cost at most $n^{C''}\sigma$ in output, with the same independence of $B$. There is no inverse Gram matrix or rank assumption in this estimate.

### Deterministic integral

Write $x$ for the fresh Gaussian entries other than those of square matrices, $g$ for all the fresh square entries as a flattened list, $y$ for all their **responses after noise**, and $w$ for the nonnegative slacks at the noisy maxima. Write $l,h,k$ for the lengths of $x,y,w$. Each is $O_A(n)$. At a maximum put $d_j=u-v$, choose $\beta_j\in\{-1,1\}$ as the sign of $d_j+\sigma r_j$ and $w_j=|d_j+\sigma r_j|$. In each branch the result is $v+\mathbf1_{\beta_j=1}w_j$ and its density factor in $dw_j$ is
$$
          (2\pi)^{-1/2}\sigma^{-1}
                        \exp(-(w_j-\beta_j d_j)^2/(2\sigma^2)).
$$
Ties have probability zero. In fixed branch $\beta$ and at fixed $x,y,w$, write $C(x,y,w)g$ for the list of noiseless square responses **at the argument vectors given by that transcript**. For each row this is a linear function of the appropriate entries of $g$, with the actual transpose wiring and factor $\rho$. All later uses of responses in the transcript read the variables $y$, never $g$. Consequently $d_j$, $C$ and the output $P$ are polynomials in $x,y,w$ of bounded degree, with rational coefficients of polynomial bit length and polynomial absolute value. The constants can depend on $A,B$. To see this, substitute in instruction order. Each product has two factors of bounded degree, the number of sum terms is polynomial and the number of instructions in a path is fixed. The resulting dense polynomial lists have polynomial length and are computable by arithmetic circuits of polynomial size, also for the $O(n^2)$ real matrix entries in a coefficient formula. Model inputs enter as dyadic coefficients. On invalid completions one can mask the model first to the specified polynomial box for a fixed worst-case size bound.

Condition on $g$ first. At each stage the new response has conditional density of a Gaussian centered at the corresponding row of $Cg$ and covariance $\sigma^2 I$. The noisy comparison factors above also hold given the past. Their **product** with all response densities and the density of $x$ is the transcript density at fixed $g$ by successive conditioning. This argument explains why the data dependence of $C$ creates no Jacobian factors. In particular, one may not treat the whole adaptive vector $y$ as a Gaussian independently of its own arguments.

Take an integer outer radius $R=n^{C_0}$ so large that whenever all actual normal draws (including $g$ and the perturbations) have absolute value at most $n^5$, all $x,y$ and $w$ belong to
$$
           B_0=[-R,R]^{l+h}\times[0,R]^k.
$$
Such a constant follows from the polynomial bound. By (2), Cauchy–Schwarz and the normal tail estimate the signed expectation outside this box is at most $2^{-n^7}$ in absolute value for large $n$. Only **after restricting this box**, use the identity for the conditional response density
$$
 (2\pi\sigma^2)^{-h/2}e^{-\|y-Cg\|^2/(2\sigma^2)}
  =(2\pi)^{-h}\int_{\mathbb R^h}
       e^{-\sigma^2\|\xi\|^2/2+i\langle \xi,y-Cg\rangle}\,d\xi.
$$
This is the product Fourier transform of Gaussian densities, obtained from the one-dimensional Gaussian characteristic function. The integrand is now absolutely integrable in $x,y,w,g,\xi$ including the polynomial $P$ and the original $g$ density. Indeed the absolute oscillatory factor is one, the other comparison factors are bounded on a compact set and the Fourier damping integrates. Taking expectation over $g$ gives $e^{-\|C^\top\xi\|^2/2}$. In particular the square **of the sum** of all calls at a given original matrix entry is computed in this expression. Separately integrating each adaptive use would generally give the wrong answer.

Thus the truncated expectation is the sum over $2^k$ branches of
$$
 \begin{aligned}
 &(2\pi)^{-(l+k)/2-h}\sigma^{-k}
   \int_{B_0\times\mathbb R^h} P(x,y,w)\,e^{Q(x,y,w,\xi)}
                              \,dx\,dy\,dw\,d\xi,\\
 Q&=-\|x\|^2/2-\sum_{j=1}^k (w_j-\beta_j d_j)^2/(2\sigma^2)
       -\sigma^2\|\xi\|^2/2-\|C^\top \xi\|^2/2+i\langle\xi,y\rangle .    \tag{3}
 \end{aligned}
$$
Restrict also $\xi$ to $[-n^{B+5},n^{B+5}]^h$. The sum of absolute errors is at most $2^{-n^7}$ for sufficiently large $n$. For this use $|e^Q|\le e^{-\sigma^2\|\xi\|^2/2}$, the Fourier Gaussian tail after scaling by $\sigma$, and
$$
  2^k (2\pi)^{-(l+k)/2-h}\sigma^{-k}
    \operatorname{vol}(B_0)\max_{B_0}|P|
                      (\sqrt{2\pi}/\sigma)^h\le 2^{O_{A,B}(n\log n)}.
$$
The maximum here may be taken over all branches. Empty lists use the ordinary empty-product conventions.

Apply [box exponential integrals](large-budgets.md#box-exponential-integrals) to (3) on the resulting integer boxes. The dimension is $l+2h+k=O_A(n)$ and the degree remains bounded by a constant. The polynomial lists can be computed exactly with polynomial-bit rationals, since all substitutions above use a fixed number of stages. The prefactor is computable to any polynomial number of bits in polynomial time by the elementary series and root methods of [local computation](../theorems/LOCAL_COMPUTATION.md). A bound $2^{O_{A,B}(n\log n)}$ applies to the prefactor, the box integral, and the number of branches. Taking $n^6$ bits of absolute accuracy for each quantity and keeping guard bits for summation gives a real dyadic $I$ with
$$
                         |I-\mathbb E T|\le 2^{-n^5}                 \tag{4}
$$
at large $n$. The imaginary part can be discarded. The $2^k$ branches multiply the exponential cost by only another singly exponential factor. The accuracy in (4) leaves room to round the result to $n^6$ fractional places.

### Finite correction

One fresh copy of the true inference $S$ is evaluated by its prescribed Gaussian draws and grid instructions on the same completed model. Draw even the formally unused fresh words when needed. For **each** true Gaussian value independently apply [exact rank recoding](access.md#exact-quantile-recoding) and use the resulting exactly uniform $4b$ bits as the prefix of a uniform $4c$-bit index, with $c=n^6$. The additional suffix bits are independent fair bits. For the perturbing normals draw wholly independent indices. Use [short quantile proxy](access.md#short-quantile-proxy), (1), at precision $c$ on each full index. The output is within $2\cdot 2^{-c}$ of the associated normal midpoint quantile. Evaluate the smooth program **without** branch enumeration, directly computing the noisy maxima with these approximate normals and exact rational arithmetic. Round its real rational output to $c$ places to get $T_c$. Output $Z=S-T_c$.

The following two comparisons have different purposes.

1. Extend every $4c$-bit index to a uniform on $[0,1]$ by independent real tails, for analysis only. Their exact quantiles are the independent normals in $T$. The extension uses *all* ranks with exactly uniform marginal law. With probability $1-O_A(n^2 2^{-c})$ all extended uniforms lie in $[2^{-c},1-2^{-c}]$. On this event the quantile changes by $O(2^{-3c})$ in moving to its $4c$-bit midpoint. Indeed on the slightly enlarged interval the density at the quantile is bounded below by a constant times $2^{-c}$ by the elementary Gaussian tail estimate. The normal values have magnitude $O(\sqrt c)$ here. The polynomial Lipschitz estimate gives an output difference $n^{O_A(1)}2^{-c}$. On the complement use Cauchy–Schwarz with (2) and the uniform bound $|T_c|\le 3+O(\sqrt c)$ from the midpoint range and the noisy last clamp. Hence
$$
                    |\mathbb E[T_c\mid W]-\mathbb E T|\le 2^{-n^5}   \tag{5}
$$
for large widths. The dependence of the first bits on $S$ has no effect on this comparison.
2. For the **paired** cost in second moment, each original fresh draw is within $O(2^{-b})$ of the corresponding true normal outside an event of probability $O(2^{-b})$. Use the recoding bound, its uniform approximation to the $4b$-rank midpoint, and the preceding central-interval argument now at $b$ bits of precision in the error. Require in addition that the perturbing normals be at most $n$ in magnitude and that the precision-$c$ comparison succeeds. The complement still has probability smaller than any fixed inverse power of $n$ by a union bound. On success the real perturbation bound and the ordinary grid bound of [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md) give
$$
             |S-T_c|\le n^{C_1}(2^{-b}+\sigma)
$$
for a fixed $C_1$ independent of $B$. The original clamp change and final grid round are included here. On failure the uniform polynomial bound for $T_c$ suffices. Taking $B>C_1+a+2$ gives the second inequality of (1).

By (4) and (5) the first inequality of (1) follows as well. In this argument $I$ integrates a real experiment. It need not integrate the exact finite proxy $T_c$.

All correction work has polynomial cost with exponent independent of $B$. Indeed the draw templates and recoding cost $\operatorname{poly}_A(b)$ per word, there are $O_A(n^2)$ words, and the uniform quantile circuit at $c=n^6$ costs a fixed polynomial in $n$, including its setup. The normalization and perturbation constants require $O_B(\log n)$ bits. The arithmetic evaluation after substitution of dyadic approximate normals can use common denominators per instruction, multiplying them at products and clearing a pair at comparisons. A matrix sum uses the same denominator for all its entries. The number of different denominator changes down a path is fixed, so bit lengths are $O_{A,B}(n^6)$, with magnitudes polynomial in $n$. Exact operations and rounding by schoolbook arithmetic give the asserted exponent independence, including the edge costs of repeated uses. All schedules and constants can be generated by the same time bound. This completes the proof. $\square$

<a id="effective-precisions"></a>

## Precision choices without knowing a lower bound on noise

The aim is a computable [analyser](../definitions/ANALYSER_AND_UNIVERSAL_PAIR.md) when given the written programs and templates. Put
$$
  n=N,\quad \lambda=\lceil\log_2(n+1)\rceil,\quad b=\lambda^2,\quad
  h=\lceil\log_2(\lambda+2)\rceil,\quad c=\lambda h.
$$
Use sufficiently large widths so $c<b$. Write $\nu_n$ for an error bounded by $C_{A,D} n^{-D}$ for every fixed $D>0$. All statements here are for the grammar and pruned schoolbook templates of [linear model access](access.md#linear-model-access) with polynomially bounded true model entries. The **exponents** in those bounds do not have to be given. On valid inputs in a polynomial box, mantissas and integer magnitudes requiring $O_A(\lambda)$ places eventually fit in $c$ places. One may always clip to the working box and install bounded fallback rules. These do not disturb the comparisons on good inputs.

### Nearly linear word arithmetic

For each rational $\alpha>0$ there are effective, exact NAND multiplication circuits for $t$-bit integers with cost and uniform printing time $O_\alpha(t^{1+\alpha})$. Here is a construction and its uniformity. Take a fixed arity $a$ with $2a-1<a^{1+\alpha/2}$, split each operand into base-$2^{\lceil t/a\rceil}$ digits and regard them as polynomial coefficients. Evaluate the two polynomials at $0,\ldots,2a-2$ by fixed linear combinations, multiply the evaluations recursively, and interpolate by the fixed inverse Vandermonde matrix. Each resulting coefficient is integral. Division by its cleared fixed denominator costs linear time by binary long division with a fixed-size remainder. Signs and carry propagation at recombination take linear time. The recurrence is
$$
               T(t)\le(2a-1)T(\lceil t/a\rceil+C_a)+O_a(t).
$$
A fixed threshold makes induction at exponent $1+\alpha$ valid, and below it use ordinary multiplication. Everything is effective by finite integer arithmetic. In particular the algorithm with a variable rational parameter can prepare the tables once, using the same recursion at each fixed parameter. A clock can abort unsuccessful choices. This proof uses a single multiplication cost bound, with no transfer from arbitrary tape algorithms.

The precision-$c$ Gaussian construction of [small budgets](access.md#small-budgets), (2), now costs $O_\alpha(\lambda^{1+\alpha})$ for any $\alpha>0$. Its pair of independent uniform midpoints is coupled **analytically** to the original sample and is suitable for biased estimates below $2^{h^2}$. Indeed the proof used a logarithmic number of stages of binary splitting and Newton iteration on lengths $O(c\log(c+2))$. For example the balanced product tree at lengths doubling from $\ell$ to $t$ costs $O_\alpha(t^{1+\alpha/2})$ using exponent $1+\alpha/2$ in the multiplication, by summing a geometric series. The extra logarithms and the factor $h$ fit by taking smaller exponents. The actual Taylor lengths and working bit counts need only fixed effective constants independent of any architecture.

### Finite proxy with exact law

For dense columns apply [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) and [short quantile proxy](access.md#short-quantile-proxy) with the displayed $c$ instead of $C\lambda$. The radius, bin, rank recoding and rotation tolerances at the fine level stay exactly as in those proofs. At the coarse level the quantile approximation and the rotation arithmetic have errors $O(2^{-c})$ per call outside events of probability $O(2^{-c})$ in addition to fine-level failures of probability $n^{O_A(1)}2^{-\Omega(b)}$. The exponents amplifying errors there are fixed independently of $c$ for $\lambda\le c<b$. Coarse evaluations use magnitudes below $2^c$ eventually on all legal model inputs. In fact all inserted quantiles are $O(\sqrt b)$ and all stored matrices, vectors and products are bounded by fixed powers of $n$ by the orthogonality argument. It follows that
$$
 \mathbb E[(S-F)^2\mid W]\le n^{O_A(1)}(2^{-\Omega(c)}+2^{-\Omega(b)})=\nu_n.
                                                                    \tag{1}
$$
Both marginal laws of the joint simulation are still exact. A correction costs $\widetilde O_A(n^2)$ including printing, and a single independent $F$ costs $O_A(n c^{11/4})$ for local work plus ordinary dense model products on $O_A(c)$-bit dyadics. A direct dense implementation thus costs $O_{A,\alpha}(n^2\lambda^{1+\alpha})$ for any $\alpha>0$. Take the fast multiplier above, rounding the result of each whole dot product with the fixed bit convention of the proxy. The one-time model input preparation is additional.

In [very long walsh products](large-budgets.md#very-long-walsh-products) the same coefficient growth replaces the bit costs of the linear and pointwise gates by $O(c)$ and $O(c^2)$ respectively. The dimensions are unchanged, so for each fixed $\alpha>0$ we can evaluate $L\ge 2^{C_0\lambda^2}$ proxy columns in
$$
                           O_{A,\alpha}(nL\lambda^{3+\alpha})         \tag{2}
$$
steps and edges after model preparation. Indeed use Walsh exponent $1/2+\alpha/4$ and absorb $h^2$ in $O_\alpha(\lambda^{\alpha/2})$. Both the ordinary products and the Walsh products produce the same exact integers before each prescribed rounding, so maximizing the number of columns among successful algorithms is a decision about price alone.

In the program with only local operations and scalar reductions, including diagonal square action, replace each fresh draw by the same numerical quantile at $c$ on a $4c$-bit index. The joint correction uses the rank recoding on all true draws and leading $4c$ bits independently at each retained location. The proof of (1) applies without rotations. If diagonal action is obtained from [schoolbook product cut](access.md#schoolbook-product-cut), the additional substitution error is $n^{O_A(1)}2^{-\Omega(b)}$. For this local proxy, the exact mean convolution of [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures) costs $2^{O_A(c)}$ in edges and printing time. Indeed words have $O_A(c)$ bits, a fixed-dimensional state list has length $2^{O_A(c)}$ and all count and numerator lengths are $O_A(nc)$, also within this bound. No fixed polynomial-in-$n$ exponent for the convolution is needed. The correction simulation costs $\widetilde O_A(n^2)$ even if it expands every original word and fresh coin once.

### Smooth proxy with an extremely small conditional mean defect

Take the fixed exponent choices for precision $n^6$ of [smooth transcript integration](large-budgets.md#smooth-transcript-integration), with $\sigma=2^{-b}$ and normalization error at most $\sigma$. Let both the outer radius and the Fourier radius be $2^{\lambda^3}$. All transcript magnitudes at original Gaussian inputs bounded by $n^5$ are inside this radius eventually, even using only the magnitude bound $2^b$ on the model. Indeed they are at most $2^{O_A(b)}$ by the fixed arithmetic depth. Also $\sigma 2^{\lambda^3}\ge n^5$ eventually. The tail estimates in (3) of that proof remain valid with $2^{O_A(n\lambda^3)}$ taking the place of $2^{O_{A,B}(n\log n)}$. The number of branches and the prefactor obey the new bound as well. On the box the coefficients and all absolute polynomial bounds are at most $2^{O_A(\lambda^3)}$. Thus the general bit cost estimate of [box exponential integrals](large-budgets.md#box-exponential-integrals) is
$$
         C_d^{O_A(n)} \operatorname{poly}_A(n,2^{O_A(\lambda^3)})=2^{O_A(n)}.
$$
In particular a Taylor order of $2^{o(n)}$ and $2^{o(n)}$ initial guard bits per coefficient are affordable. One uses explicit row, degree and arithmetic bounds from the displayed formulas for the actual input formats. For arbitrary coefficients on this grid those bounds can use the full grid magnitude $2^b$. Larger lengths can be represented by multiword arrays, with their linear or polynomial bit price already counted.

The paired comparison to the original still uses polynomial true model magnitudes. All scalar errors due to normalization and new noises are at most $n^{O_A(1)}2^{-b}$ on the same good event as in the lemma. The clipped value and the last perturbing normal still satisfy its moment bound, and the quantile comparisons are unchanged. Thus the same proof gives circuits $I,Z$ with
$$
 \begin{aligned}
   |I(W)+\mathbb E[Z\mid W]-\mu_N(W)|&\le 2^{-n^4},\\
      \mathbb E[Z^2\mid W]&\le n^{O_A(1)}2^{-\Omega(b)}.              \tag{3}
 \end{aligned}
$$
The price of one $Z$ remains $n^{O_A(1)}$, since $1/\sigma$ now has only $b+1$ bits and it is the **forward** noisy calculation that is sampled. Equation (3) even absorbs a factor $2^c$ in the price of a correction. Therefore neither the noise lower bound nor the unknown exponent of the cost of $Z$ is needed in choosing the estimator.

### Errors at earlier budgets

For the local vector construction of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md), keep its $b$ and $4b$ mesh. Before the spending calculation, its error in conditional mean is $n^{O_A(1)}2^{-\Omega(b)}$. Each local Box–Muller conversion has this error on average by its stated uniform polynomial approximation and radial tail test. The word and output rounding bounds are explicit multiples of $2^{-b}$. The scalar-only integral of [local computation](../theorems/LOCAL_COMPUTATION.md) has the same error when used at precision $O_A(b)$ as in [sampling in batches after finitely many gradient steps](../theorems/SAMPLING_IN_BATCHES_AFTER_FINITELY_MANY_GRADIENT_STEPS.md). Thus at every
$$
                  m\le 2^{\lfloor\lambda^{3/2}\rfloor}
$$
their additive error can be summed, even without any cancellation, at total cost $\nu_n$ in MSE. This uses the quantitative mesh bounds. An unspecified quantity $\nu_n$ alone could fail after multiplication by this many budgets.
