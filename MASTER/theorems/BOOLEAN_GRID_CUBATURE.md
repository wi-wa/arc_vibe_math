# STATEMENT

**Theorem 54.** Let a regular fixed-step architecture have a live square product. Suppose that given the visible model $W$ we can couple its fresh output $S$ to a bounded function $F_W$ of $d=N^{O(1)}$ independent fair signs, with
$$
 \mathbb E(S-F_W)^2\le \widetilde O(V_N/N).
$$
Require a uniform paired evaluation in $\widetilde O(N^2)$ work including printing, up to negligible mean squared error. Before the last live square product, including its computation, allow the following three stages.

1. Form affine functions of the signs by fixed wide operations with held model coefficients.
2. Apply fixed-size local expressions in a bounded number of the preceding entries, using sums, products and maxima.
3. Continue by polynomial wide operations, including further products with model matrices.

Afterward allow the usual wide operations without live square products. Use the polynomial range, precision, stability and printing conventions of [[ONE_NONLINEAR_STAGE|Theorem 40]], including its finite branching rule for scalar maxima. Then every sufficiently high order holds without advice. In particular the two products may reuse a matrix on opposite sides of a clip. The example below has a further vector clip before the first product.

# PROOF

We construct a signed average over a grid. Every sign at a grid point is genuine. Its additive representation lets us compute dense products over the whole grid cheaply. The average cancels the projections of Walsh degrees three through a logarithmic cutoff. Estimate the first two degrees separately. Formula numbers are local to each part.

## A. A rule on four arguments

### 1. Rule

Write $x\in[0,1]$ rational. Choose $m$ a positive even integer so that $m x$ is an even integer. Set
$$
               b=x/2,\qquad b'=1/2-b,\qquad
                            w_x=(2x-1)/4.
$$
Use four independent arguments
$$
           s,\qquad (X_i,R_i),\quad i=1,2,3 ,
$$
where $s,R_1,R_2,R_3$ are independent fair signs and the $X_i$ are independent uniforms on $\mathbb Z/(2m)$, independent also of those signs. Let $P_i$ integrate out argument $i$, with argument zero denoting $s$. Write $\delta_g$ for the point mass at a whole function $g$, and $\delta_{\pm g}=(\delta_g+\delta_{-g})/2$.

There is a signed list of functions $f$ of total mass $w_x$ and total absolute weight $O(m)$ with the following properties.

* At every node $f$ is a centred sign. It is a sum of a bounded number of terms each involving at most three of the four arguments.
* The signed laws of its projected functions are
$$
 \begin{aligned}
                P_0 f&\ \sim\ w_x\delta_0,\\
                P_i f&\ \sim\ \delta_{\pm b s}-\delta_{\pm b's}
                                     +w_x\delta_0,\qquad i=1,2,3.    \tag{1}
 \end{aligned}
$$
Here the symbol $\sim$ means equality of signed lists after combining identical functions. The functions $b s,b's$ depend on the original sign $s$ alone.
* The list, including all function tables and rational weights, has polynomial size, bit length and printing cost in $m$. The same argument spaces can be used over all $x$ with this common denominator.

There is no normalization by the possibly zero $w_x$ in the construction.

### 2. Projection bookkeeping

First construct signed lists of ternary functions $h(X_1,X_2,X_3)$ with values in $\{-1,0,1\}$, each a sum of functions of pairs of arguments. Let
$$
                              Z(h)=1-h^2 .
$$
Apply the following symmetrization to every listed function. Uniformly permute the three arguments, translate each argument independently by a uniform element of $\mathbb Z/(2m)$, and multiply the function by an independent uniform sign. All of this means a finite equal-weight expansion of the node list. Let $\mathcal P(h)$ denote the law of $P_i h$ after symmetrization, for any one of the three positions, identifying the two retained arguments in their displayed order. Thus it is the average of the three projection laws after the indicated symmetries. Write $\mathcal Z(h)$ for the corresponding law of the entire zero mask. Both $\mathcal P$ and $\mathcal Z$ act linearly on **node lists**. Subtracting two nodes with identical zero masks gives zero under $\mathcal Z$.

Let $O_i$ be the indicator that the sum of the two $X$'s other than $X_i$ is odd, and $E_i=1-O_i$. Hence $\sum_i O_i$ is zero or two. Write $T_c=\delta_{\pm c}$ for the symmetric law on constant functions. Write $R_c^*$ for the symmetrized law of $c+E_i-1/2$ on a retained pair, and $J$ for the symmetrized law of $E_i$, also that of $O_i$. Letters for functions below also denote the corresponding single node with symmetrization understood.

For $c\in[0,1/2]$ with $2mc$ an even integer, take $a$ on $\mathbb Z/(2m)$ supported on the odd residues, equal to $1$ or $-1$ on each of them, with overall average $c$. This is possible by the parity requirements. Let $a_1=a(X_2+X_3)$, and denote its symmetrized pair law by $A$. Define
$$
       B_a=a_1,\qquad
       F_a=a_1+E_2+E_3-1 .
$$
Use $B_O,F_O$ for the choice $a_1=O_1$. On $O_1=1$ exactly one of $E_2,E_3$ equals one. On $O_1=0$ these two indicators are equal. Thus $F_a$ is a sign everywhere, while $B_a$ has zero mask $E_1$. Direct integration gives
$$
 \begin{aligned}
       \mathcal P(B_a)&=(A+2T_c)/3, &
       \mathcal P(F_a)&=(A+2R_c^*)/3,\\
       \mathcal P(B_O)&=(J+2T_{1/2})/3, &
       \mathcal P(F_O)&=J .
 \end{aligned}
$$
Each pair function appearing here has constant average in either variable. The signed list
$$
                L_c=\tfrac32(F_a-B_a+B_O)-\tfrac12 F_O
$$
therefore satisfies
$$
           \mathcal P(L_c)=R_c^*-T_c+T_{1/2},\qquad
           \mathcal Z(L_c)=\delta_0 .                                 \tag{2}
$$

We also need a constant half-amplitude rule. Take $G=E_2+E_3-1$, with zero mask $O_1$, the same as $E_1$. Here $\mathcal P(G)=(T_0+2R_0^*)/3$ and $\mathcal P(E_1)=(J+2T_{1/2})/3$. Consequently
$$
 H=\tfrac12\big(\tfrac32(E_1-G)+L_0-\tfrac12 F_O\big)
$$
has
$$
               \mathcal P(H)=T_{1/2}-\tfrac34 T_0,\qquad
               \mathcal Z(H)=\tfrac14\delta_0.                       \tag{3}
$$

### 3. Complementary subsets of the odd residues

For a triple of subsets of the odd residues, let $B_i$ indicate that the corresponding pair sum lies in subset $i$. Put
$$
             C=1-\sum_i B_i,\qquad
             C'=1-\sum_i(O_i-B_i).
$$
Both are ternary. On $\sum O_i=0$ they are both one, and on $\sum O_i=2$ they are negatives of each other. Thus their zero masks agree exactly. If the subset sizes $u_i$ sum to $L=2m(1-b)$ then the means of $C,C'$ are $b,b'$.

Use the following symmetric signed rule on triples of these sizes, with $m\le L\le2m$. Its one-coordinate marginal has masses $1-p,p$ at $0,m$, where
$$
                             p=L/(3m)=2(1-b)/3 .
$$
Away from $L=2m$ let $j=L-m<m$ and $\epsilon_a=\delta_{a+1}-\delta_a$ for $0\le a<m$. A histogram difference $\epsilon_a-\epsilon_j$ comes from the difference of the valid triples $(a+1,j,m-1-a)$ and $(a,j+1,m-1-a)$. Start with any valid triple. For each entry $u$ add
$$
       \frac{u}{m}\sum_{a=0}^{m-1}(\epsilon_a-\epsilon_j)
                        -\sum_{a=0}^{u-1}(\epsilon_a-\epsilon_j)
$$
using those differences. This replaces $\delta_u$ in the histogram by $(1-u/m)\delta_0+(u/m)\delta_m$. Symmetrizing the positions gives the desired marginal with total variation $O(m)$. At $L=2m$ use the permutations of $(m,m,0)$. Assign one fixed subset to each possible size in $C$ and use the complement within the odd residues in $C'$.

Use $D_b$ for the signed list of $C-C'$ obtained by **subtracting nodes** with the above weights. The projection at $i$ of $C$ is $b+u_i/(2m)-B_i$, using the constant one-variable averages of all the other pair terms. The corresponding projection of $C'$ is $b'+(m-u_i)/(2m)-(O_i-B_i)$. Thus
$$
 \mathcal Z(D_b)=0,\qquad
 \mathcal P(D_b)=(1-p)T_b+p R_b^*
                           -p T_{b'}-(1-p) R_{b'}^* .
$$
Combining with (2)–(3), the list
$$
               Q_x=D_b-pL_b+(1-p)L_{b'}+(2p-1)H
$$
satisfies
$$
      \mathcal Z(Q_x)=w_x\delta_0,\qquad
      \mathcal P(Q_x)=T_b-T_{b'}+w_x T_0,                             \tag{4}
$$
since $-3(2p-1)/4=w_x$. Its total mass is $w_x$.

### 4. Returning signs

Convert each symmetrized ternary node to
$$
                    f=s h+R_1R_2R_3 Z(h).                            \tag{5}
$$
At every argument this is a sign, and its mean is zero by independence of the sign variables. The first term is a sum of terms involving $s$ and at most two other arguments. The second term omits $s$. The projection $P_0 f$ is $R_1R_2R_3 Z(h)$, so its signed law follows from (4). The projection $P_i f$ for $i>0$ is $s P_i h$ since the missing sign $R_i$ is centred. This proves (1). All symmetries involve at most a constant times $(2m)^3$ choices per original node and preserve the absolute weight bound. The sets, functions, lists and weights are given by the displayed formulas and fixed finite loops of polynomial size as claimed.

## B. The sixteen-axis grid

### 1. Result

Use $r=16$ axes indexed by $(i,j)\in\{0,1,2,3\}^2$, and a common side length $A$. At every row $i$ of this array of axes take a random table indexed by its four coordinates, and do the same at every column $j$. The eight tables are independent, with independent entries. Each entry includes the data for all $d$ fresh sign coordinates, independently across them. The alphabet per sign coordinate in a single table will have size polynomial in $D$, with dyadic sampling probabilities. A cell uses the corresponding entries of all eight tables.

For every integer $D\ge2$ there is a signed list of $\operatorname{poly}(D)$ nodes with rational weights of sum one and total variation $\operatorname{poly}(D)$. The list and the scalar evaluation rules are printable in $\operatorname{poly}(D)$ work, with polynomial bit lengths. Each node maps the table data at the cell to a vector of $d$ independent fair signs. Each one of those signs has an exact expression as a sum of a bounded number of bounded integer functions of the table entries, each using only tables that avoid at least one axis. Here a row or column table avoids an axis when its four indices do not include that axis. The list uses the same scalar rule at all sign coordinates within a node.

At a fixed cell let $G_F$ be the weighted sum of the evaluations of a function $F$ of the $d$ signs. Suppose $F$ is orthogonal to the constant, linear and quadratic Walsh characters. Then, for each axis, projecting onto all table entries avoiding that axis gives
$$
                    \|E[G_F\mid\text{retained entries}]\|_2
                                  \le C D^C 4^{-D}\|F\|_2 .            \tag{1}
$$
Consequently the average $B(F)$ of $G_F$ over all cells satisfies
$$
                         E|B(F)|^2\le\widetilde O(A^{-16}\|F\|_2^2)   \tag{2}
$$
when $D$ is a sufficiently large constant times $1+\log A$. The logarithmic losses here are in $A$ only. These constants are independent of $d$.

### 2. Recovering even coefficients

For a polynomial $P$ on $[0,1]$ put
$$
 \mathcal D P(x,y)=P(xy)-P((1-x)y)-P(x(1-y))+P((1-x)(1-y)).
$$
For every $D\ge2$ we shall construct dyadic nodes $x,y\in[0,1]$ and rational coefficients $c_{xy}$ of polynomial count and polynomial total variation in $D$, with
$$
                    \sum_{x,y} c_{xy}\,\mathcal D P(x,y)
                                      =16[t^2] P(t)                   \tag{3}
$$
whenever $\deg P\le D$ and $P(0)=P'(0)=0$. We may assume the common dyadic denominator is bounded by a fixed polynomial in $D$.

Here is the linear functional on $H=\mathcal D P$ to realize. Directly
$$
       H(1,1)=P(1),\qquad
       \partial_1^2 H(y,1)=P''(y)-P''(1-y) .
$$
Also
$$
 \begin{aligned}
  \partial_1^2 H(0,y)
    &=y^2(P''(0)-P''(y))-(1-y)^2(P''(0)-P''(1-y))\\
    &=(2y-1)(P''(0)-P''(y))-(1-y)^2(P''(y)-P''(1-y)).
 \end{aligned}
$$
Thus for
$$
 R(y)=\partial_1^2 H(0,y)+(1-y)^2\partial_1^2 H(y,1),\qquad
 Q(y)=\frac{R(y)-R(1/2)}{2y-1},
$$
where the quotient is a polynomial, $Q(y)=P''(0)-P''(y)$. It follows by integrating twice that
$$
            16[t^2]P(t)=16\left(H(1,1)+\int_0^1(1-y)Q(y)\,dy\right).   \tag{4}
$$
The right side is a linear functional on all bivariate $H$ of individual degrees at most $D$. Its operator norm on the square with sup norm is at most a fixed polynomial in $D$. Indeed Markov's inequality twice bounds both displayed second derivatives by $O(D^4)\|H\|_\infty$. The degree of $R$ is at most $D+2$, and $\|Q\|_\infty\le\|R'\|_\infty/2$, so one further Markov bound suffices.

Use $D+1$ Chebyshev roots rescaled to $[0,1]$ and rounded to a common dyadic mesh of spacing at most $1/(100(D+1)^5)$. The interpolation norm is polynomial in $D$. As in [[ONE_NONLINEAR_STAGE]], the exact nodes have interpolation norm at most $(D+1)^2$ by the Lagrange formula and Markov's inequality. The node perturbation changes samples of any degree-$D$ polynomial by at most $2D^2$ times the mesh size times its norm, so the perturbed evaluation still bounds the polynomial norm by $2(D+1)^2$ times its sample maximum. The nodes can be obtained by sufficient rational approximations to the cosines before rounding, allowing the displayed mesh as their total error. Take their tensor product in both arguments. Apply the right side of (4) to each tensor Lagrange basis element to obtain $c_{xy}$. The interpolation norm and the functional norm just bounded give the polynomial total variation. All polynomial arithmetic, including the division by $2y-1$ after subtracting the value at $1/2$, the integrals of monomials and the exact Lagrange denominators, has polynomial bit length and printing work in $D$. This proves (3).

In particular on monomials of degree $e\ge2$ the expression in (3) uses
$$
                 \mathcal D(t^e)(x,y)
                              =(x^e-(1-x)^e)(y^e-(1-y)^e).            \tag{5}
$$

### 3. Two copies of the four-axis rule

Take the same power of two $m$ in part A for all the dyadic nodes, with $m$ at least twice their common denominator and bounded by a fixed polynomial in $D$. The four row tables carry the arguments of that rule at parameter $x$, and the four column tables those of an independent copy at $y$. Thus the index-zero row table carries a sign $s$, each nonzero row table carries an independent $(X_i,R_i)$ as in that note, and the analogous column entries use independent letters, with $s'$ for their first sign. Generate all the uniforms on the cyclic groups by exact bit strings. Repeat independently for every fresh sign coordinate.

At each $(x,y)$ take all pairs of nodes of the two signed lists. The output sign at one sign coordinate is the **product** of the two node functions. The weight is the product of the two original weights times $c_{xy}$. For $e=2$, (5) equals $(2x-1)(2y-1)$, so by (3) the total mass is
$$
                 \sum c_{xy}\,\frac{(2x-1)(2y-1)}{16}=1 .
$$
The count, printing and total variation bounds follow from the two constructions. Every output is a fair sign, independently across its different coordinates at a fixed node. In the expansion of the product, each row term avoids one row of axes and each column term avoids one column of axes. Their product therefore avoids the **axis at the intersection**. This gives exactly the stipulated additive form with a bounded number of integer terms.

### 4. Conditional moments and the grid

Fix one axis $(i,j)$. The projection at a single node integrates out row entry $i$ and column entry $j$, independently of one another. For a Walsh character on a nonempty set $S$ of sign coordinates of size $e$, the projected value factors over those coordinates and the two independent rules. All coordinates use the same scalar function within a node. Hence when summing the projected character over a rule at fixed parameter the entire projected-function laws in (1) of part A apply to the product of $e$ evaluations.

If $i=0$ or $j=0$ the signed sum is zero. Otherwise an odd $e$ likewise gives zero by sign symmetry. At even $e$ the projected character after summing over the entire construction is the product $\prod_{a\in S}s_a s_a'$ times
$$
           4^{-e}\sum_{x,y} c_{xy}
                          (x^e-(1-x)^e)(y^e-(1-y)^e).                 \tag{6}
$$
This vanishes for $2<e\le D$. For $e>D$ its absolute value is at most $C D^C 4^{-e}$ by the total variation bound. The products $\prod_{a\in S}s_a s'_a$ are orthonormal for different sets $S$. This proves (1) by expansion in the Walsh basis.

Distinct cells differ in at least one axis. Every table entry common to both avoids that axis. Conditional on all their common entries the two weighted evaluations are independent with the projected norms bounded by (1) by contraction. Their covariance is therefore bounded by the square of its right side. On the diagonal use the square of the total variation times $\|F\|_2^2$. Averaging over pairs of cells proves (2). The signs in this construction are genuine discrete signs at every node, so no approximation to a Gaussian sign test is needed in (1) or (2).

## C. Cost and accuracy

Write $A=2^{\lceil (k+1)\log_2 N/16\rceil}$ and $L=A^{16}$. Take $D$ a sufficiently large multiple of $1+\log_2 A$. The signed average $B$ from part B uses all cells and nodes. Conditional on $W$, let $P$ be the projection of $F_W$ onto the nonconstant Walsh terms of degrees one and two. Its $h=d+\binom d2$ coefficients are estimated by ordinary averages of $F_W$ times the respective character on $M=A^{12}N^{C_1}$ independent sign inputs outside the grid. For a sufficiently large fixed integer $C_1$, regularity and boundedness give
$$
 \mathbb E\|\widehat P-P\|_2^2=O(h/M)\le V_N A^{-12}.
$$
The ideal answer $B(F_W)-B(\widehat P)$ is unbiased for the conditional mean of $F_W$. By part B the residual above degree two contributes $\widetilde O(V_N/L)$ to the squared error, since $\mathbb E\operatorname{Var}(F_W\mid W)=O(V_N)$. For the centered polynomial $P-\widehat P$, cells with disjoint entries are independent given $W,\widehat P$. A fraction at most $8A^{-4}$ of pairs share a row or column entry. The squared total variation of the node weights is polylogarithmic. Thus this term also contributes $\widetilde O(V_N/L)$.

Each sign is a sum of boundedly many factors each omitting at least one of the sixteen grid indices. Assign every summand to one omitted axis. An affine entry is consequently a sum of sixteen tables, each computed on $A^{15}$ points at $N^{O(1)}$ cost per point. Round each table entry to a sufficiently large fixed multiple of $\lceil\log_2 N\rceil$ fractional bits. Every local expression now has a polynomial number of possible tuples of arguments to its input sums. Expand it as a sum over tuples of its value times the product of the corresponding equality indicators on the individual table entries. Each indicator omits an axis. Sums and products in the polynomial continuation preserve a representation
$$
 Y_j(u)=\sum_{t=1}^{N^{O(1)}}\prod_{i=1}^{16}X_{j,i,t}(u_{-i})
$$
by concatenation and distribution, multiplying factors assigned to the same axis. Here $u_{-i}$ drops the $i$th index. The same representation is exact for $\widehat P$ on the signs. All list exponents are independent of $k$. Use dyadic approximations at sufficient guard precision for coefficient averages and the final rational weights. The signs, products of indicators and their indices can be computed exactly.

The asymmetric products in Theorem 40, equation (5) of its many-axis construction, compute the required $O(N)$ output arrays at cost $\widetilde O(NL)$ for sufficiently large $k$. This also pays for the preliminary $A^{15}N^{O(1)}$ work and the independent coefficient estimates. For scalar branches, materialize all fixed choices and select by the actual coarse operands as in that theorem. Polynomial stability and the noise floor allow expected squared error at most $V_N/N$ per coarse value, with a rounding exponent independent of $k$. As in the grid correction of Theorem 40, sample $N^k$ independent uniform cells from the stored grid. Add the average of the signed differences of fine and coarse values there. Conditional on the grid this restores the ideal answer in expectation up to negligible numerical errors, with added mean squared error $\widetilde O(V_N/N^{k+1})$ by Cauchy–Schwarz. Use sorted requests to read the cells. A separate ordinary average of $N^k$ paired differences $S-F_W$ has the same variance bound and restores the desired target.

Each fine pass costs $\widetilde O(N^2)$. All list generation, bit arithmetic, routing and uniform printing therefore fit $\widetilde O(N^{k+2})$. Since $t_I=\Omega(N^2)$ by [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS|Theorem 8]], this is the order budget. Use the clipping, output rounding and small-budget conventions of Theorem 40.

## D. Two clips with a repeated matrix

Fix integers $a\ge2$ and $p\ge1$, and set $n=N$. Initialize a square matrix $M$, row $w$, scalar $w_0$ and vector $z$, with independent Gaussian entries. Inference uses one fresh Gaussian vector $x$. With bars denoting division by $\sqrt n$, $C(t)=\min(1,t_+)$ and $C_s(t)=\min(s,t_+)$ for $s\ge0$, put
$$
 \begin{aligned}
  q&=C((\operatorname{mean} z)^2),&
  S&=\max(-q^a,\min(q^a,x)),\\
  U&=C_{q^{a+1}}(\bar M S),&
  H&=\bar M U,\\
  B&=q S+\tfrac18 C_{q^{a+1}}(H),&
  F&=\big(q^{2a+2+2p}-(q^{a+1}w_0+\bar w B)^2\big)_+ .
 \end{aligned}                                                        \tag{2}
$$
Use the stipulated printed arithmetic and output clamp. This wide architecture is regular with
$$
                            V_N\asymp n^{-4a-4-5p}                     \tag{3}
$$
and satisfies the reference conjecture without advice. The live square products involve vector maxima before the first and again between the two, outside the three-stage syntax of Theorem 40 in the displayed computation. The second preactivation uses the full fresh vector, outside the bounded local dependence in [[PAIRWISE_GRID]].

First work in the real calculation and replace $S$ by $S^\circ=q^a\operatorname{sign}x$, obtaining $F^\circ$. For $q>0$ write $\psi=(1,B/(\sqrt n q^{a+1}))$. With $G=(w_0,w)$ independent of all earlier calculations the score is
$$
                F=q^{2a+2}(q^{2p}-\langle G,\psi\rangle^2)_+ .
$$
Use the same formula for $F^\circ$ and its corresponding $\psi^\circ$. Both are zero for $q=0$. The norms of the directions lie between one and two. Hence the Gaussian density estimate gives an upper bound $Cq^{4a+4+5p}$ for both conditional second moments given all data before $G$. Averaging uses $n(\operatorname{mean}z)^2\sim\chi^2_1$. The two calculations agree unless some $|x_i|<q^a$, of conditional probability at most $C n q^a$ at given $q$. Therefore
$$
        E|F-F^\circ|^2\le C n\, E q^{5a+4+5p}
                           =O(n^{-4a-4-5p} n^{1-a}).                 \tag{4}
$$

For the lower bound take $1\le n(\operatorname{mean}z)^2\le2$. In two independent runs at the same model the normalized distance between the two sign vectors is at least one with probability tending to one, by the binomial law. Each second part of $\psi^\circ$ differs from the corresponding sign vector divided by $\sqrt n$ by Euclidean distance at most $1/8$. Thus the two-run Gram determinant is at least $(3/4)^2$ by the first coordinate one by the two-by-two minors involving that coordinate. The probability over $G$ of a hit within $q^p/2$ for the first score and no hit within $q^p$ for the other is at least $c q^p$ for large $n$, from the one- and two-dimensional bounded-density estimates. The two-run formula for variance gives the lower bound of order (3) for $F^\circ$. Equation (4) transfers it to $F$ by the triangle inequality for the centred conditional residuals in $L^2$.

All intermediate entries have bounded second moments. For the two square outputs use simultaneous permutation symmetry, the bounded moments of the normalized Gaussian operator norm and the clipped inputs. The independent row gives a Gaussian score with bounded conditional fourth moment. All other entries are bounded or use fixed Gaussian moments. Polynomial growth and difference estimates on the usual boxes transfer these assertions, (3) and the conditional mean comparison to the printed calculation as in Theorem 24. For positivity at each width set $z$ all twos, $M=0$, $w_0=0$, $w$ all twos and use $x=0$ or all twos. These words have positive probability as in Theorem 24. The printed mean of $z$ is at least one, so $q=1$. The second output is zero and the first one, since the normalized row on all ones has magnitude at least one. This follows by the coefficient rounding bound $n\,2^{-\lceil\log_2(n+1)\rceil^2}\le3/16$ at $n\ge2$ and exact normalizations at width one. The fixed live templates give the required printing bounds, proving regularity.

For $F^\circ$ the preactivation $\bar M S^\circ$ is affine in independent fair signs. The local clip producing $U$ and the square product giving $H$ meet stages 2 and 3 of the statement. Thus the sign rule applies to the same matrix before and after that clip. Use $n^k$ ordinary paired evaluations in (4), coupling the signs by the real Gaussian signs. The signs can be taken exactly from the corresponding uniform quantile halves before rounding, with negligible mean squared error in the fine comparison to (2) from the usual Gaussian and polynomial-box coupling. Conditioning on the model and adding this correction to the estimate of part C proves the order bound. Use the usual model completion and small-width and small-budget conventions.
