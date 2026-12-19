# STATEMENT

**Lemma 6.** The following algorithm is useful for sums on groups of Walsh coefficients. It attains the full **strict** region of the output-size branch of [[resources/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT/THE_EXPONENTS_FOR_RECTANGULAR_MATRIX_MULTIPLICATION_ARE_ALSO_TIGHT.md|the rectangular exponent theorem]] with fixed powers of logarithms, including the printing cost.


Fix positive rational $a,c$ and rational $0\le d<ac/(a+c)$. An $\lceil N^a\rceil$ by $\lceil N^d\rceil$ matrix times a $\lceil N^d\rceil$ by $\lceil N^c\rceil$ matrix can be computed exactly in size and printing time $\widetilde O(N^{a+c})$ for dyadic entries of polylogarithmic bit length. Padding is allowed throughout. Here $\widetilde O$ hides a fixed power of $1+\log N$. Equivalently, for each of $\lceil N^c\rceil$ outputs that are vectors of length $\lceil N^a\rceil$, one can form the prescribed linear combination of a common list of $\lceil N^d\rceil$ vectors, at this cost.

We adapt the digit separator, tree construction and fixed-depth recursion in Ryan Williams, [A Quasi-Linear Time Algorithm For Rectangular Matrix Multiplication](https://people.csail.mit.edu/rrw/ai-findings/rect-mm.pdf), Sections 4–6. That paper proves the equal-outer-dimension theorem over finite fields. For unequal dimensions we keep three separate growth rates, increment the two input lengths in different proportions and use the resulting conversion without symmetrising. We give details over the rationals so the precision and uniformity bounds are explicit.

# PROOF

## Tensor operations

Use physical legs $X,Y,Z$ for the two inputs and the output. An identity of trilinear forms using linear substitutions on all three legs gives an algorithm by using the transpose of the substitution on $Z$ as the output map. Write $\langle A,W,C\rangle$ for the multiplication with $A$ rows, $W$ inner indices and $C$ columns. In trilinear notation its variables are $x_{ij},y_{jt},z_{it}$ and its terms are $x_{ij}y_{jt}z_{it}$. A tensor product of such multiplications multiplies the respective dimensions. Write $D_q$ for $q$ independent scalar products of two scalars each. A factor $B_s(q)$ carries one index of length $q$ on the two legs other than $s$. In particular
$$
 B_Y(A)\otimes B_Z(W)\otimes B_X(C)=\langle A,W,C\rangle.
$$
Tensoring any form with $B_s(q)$ gives $q$ copies sharing leg $s$ with the other two legs separate. A shared sum of different forms has this same meaning, allowing the two nonshared dimensions to vary among the terms.

A local construction can use a formal variable with Laurent polynomials in the linear maps, provided the contracted trilinear form is a polynomial with the desired constant term. All such constructions below are over the rationals. For degree $D$ evaluate at $1,\ldots,D+1$ and combine by interpolation at zero. A constant number of successive constructions uses separate variables. Indeed, fixing all later maps at any nonzero evaluation points leaves the first variable polynomial in the contracted form, with the same degree bound. Extract its constant term first, and argue inductively. The number of evaluations is polynomial in the largest degree for a fixed number of constructions. Polynomial multiplication of lengths $u,v$, denoted $P(u,v)$, is obtainable from $D_{u+v-1}$ by evaluation at integers and interpolation.

### Separating shared copies

Suppose $h$ terms have a common leg $s$ and are separate on the other two legs. Let $M$ be a growing integer, $u\ge2$ fixed, $B=M^u$ and $\kappa=\lceil\log_B h\rceil$. Use $T=M^{u+1}$ if $s$ is an input, and $T=M^{u-1}$ if $s=Z$. Set
$$
 V=T^\kappa,\qquad R=(B+T-1)^\kappa .
$$
Use $\kappa=0$ at $h=1$. Tensor the shared sum with $D_R$ and convert that factor to $\kappa$ polynomial multiplications $P(B,T)$, with the length-$B$ input on leg $s$. Number the shared terms by different digit strings $b\in\{0,\ldots,B-1\}^\kappa$. On each digit a convolution term uses $i,j,k$ with $i+j=k$. Scale the three legs by powers of the formal variable with exponents
$$
 i^2,\qquad 2jb+b^2,\qquad -2kb ,
$$
where $b$ denotes the current digit. The first exponent is independent of the term. Their sum is $(i-b)^2$. The constant term over all digits forces the common-leg digit string to be that of the term. This produces $h$ **independent** copies of the original terms with a factor $B_s(V)$ in each, after relabelling $k=j+b$ on the last leg. The degree is at most $\kappa(B-1)^2$. For $h\le C^M$, the degrees, digit lengths and digit matrix sides are polynomial in $M$. Moreover
$$
 \log V=(1\pm 1/u)\log h+O_u(\log M),
$$
with plus for shared inputs and minus for shared output. The bounds
$$
 1\le R/V\le e\quad(s=X,Y),\qquad
 1\le R/h\le e B\quad(s=Z)
 \tag{1}
$$
hold for large $M$ because $\kappa\le M$ and $(1+1/M)^M\le e$. Logs in the proof are natural.

### A small positive width for terminal products

We first give a uniform algorithm for the square outer shape $\langle n,\lfloor n^{1/16}\rfloor,n\rangle$. For two indices $i=1,2$ the identity
$$
 \sum_{i=1}^2 x_i(y_0+y_i)(z_i+z_0)-(x_1+x_2)y_0z_0
 =\sum_{i=1}^2 x_i(y_0z_i+y_i z_0+y_i z_i)
$$
uses three products. Take its $M$th power for $M$ a multiple of three, restricting the $Y$ words to exactly $M/3$ nonzero letters and the $Z$ words to exactly $M/3$ zero letters. All positions with $z_0$ already require a nonzero $y_i$, eliminating every $y_i z_i$ term. There are $h=\binom{M}{M/3}$ sectors sharing $X$, each of shape $\langle F,W,1\rangle$ with $F=2^{2M/3},W=2^{M/3}$. Separate with $u=2$ to obtain $h$ multiplications $\langle F,W,V\rangle$ from $3^M R$ scalar products per interpolation point. The ratio $3^M/(hF)$ is at most $M+1$ by the mode of the binomial law with success probability $1/3$. Thus (1) pays for all products within a polynomial in $M$ times their output area. Place the results beside one another, repeating the left input, to get $\langle F,W,hV\rangle$. All linear substitutions and permutations are fast as detailed below.

Take $M$ a multiple of three within three of $(\log_2 n)/4$, rounded down. Then $F\le n$, $hV\le M^{O(1)}2^{(5/2)M}\le n$ for large $n$, and $W\ge n^{1/16}$. Tile both outer axes of the requested product by these dimensions, padding the last tiles. This uses at most four times the requested output area. This proves the terminal bound. All finite exceptions can use schoolbook products.

## A tree and its three rates

A tree will have root $P(u_0,v_0)$ with long leg $Z$, of size $r_0=u_0+v_0-1\ge2$ on that leg. Each leaf is $\langle a_l,b_l,c_l\rangle$. At each internal node $v$, suppose $k_v$ copies of its form sharing one leg $s(v)$ give a shared sum of the children on this same leg by a fixed local construction. On every leg the total target dimension is at most the source dimension. Let $z_v$ be the physical $Z$ dimension. At a shared input require $\sum_i z_i=k_v z_v$ over children and use probabilities $p_{vi}=z_i/(k_v z_v)$. At a shared output require $z_i=z_v$ for every child and choose a positive rational distribution $p_v$. Write $\pi_v$ for the product of edge probabilities from the root, and $\mathcal H(p)=-\sum_i p_i\log p_i$.

For $s=Y,Z,X$ define the rate
$$
 g_s=\sum_l\pi_l\log d_{ls}
      +\sum_{v:s(v)=s}\pi_v(\mathcal H(p_v)-\log k_v),
 \qquad (d_{lY},d_{lZ},d_{lX})=(a_l,b_l,c_l). \tag{2}
$$
These are the row, inner and column rates respectively. In particular $g_Y+g_X=\log r_0$. Indeed for shared inputs the entropy term is $\log z_v-\sum_i p_{vi}\log z_i$ and for a shared output this difference is zero. Sum down the tree and use $a_l c_l=z_l$.

### Compiling the tree

Fix $u\ge2$ and take $M$ a large multiple of a common denominator for the $\pi_v$. At node $v$ put $m_v=M\pi_v$ and $h_v=m_v!/\prod_i m_i!$ over its children. Form $V_v,R_v$ by the separator with $h=h_v$. Define
$$
 E_s=\prod_{v:s(v)=s} k_v^{m_v},\quad
 F_s=\left(\prod_l d_{ls}^{m_l}\right)\prod_{v:s(v)=s}V_v,\quad
 H=\prod_v h_v,\quad Q=r_0^M\prod_v R_v .
$$
Then $Q$ independent products of shape $\langle E_Y,E_Z,E_X\rangle$ per interpolation point give $H$ independent products $\langle F_Y,F_Z,F_X\rangle$.

To see this, use the $r_0^M$ diagonal factor to create $M$ copies in tensor product of the root form. At each node in parent-before-child order, take the designated factor $B_{s(v)}(k_v^{m_v})$ and apply the local construction in the $m_v$ positions of the node. In the two nonshared legs retain only child words with counts $m_i$. This leaves the $h_v$ sectors sharing the other leg. Apply the separator with $D_{R_v}$. Permute positions in each separated sector to place the children in canonical order, including any required reversal of shared coordinates. The result exposes the child powers with the correct multiplicities independently in each sector. At the next node the same operation acts on a tensor factor inside each independent copy, so the designated indices suffice. At the end the leaves and factors $B_{s(v)}(V_v)$ give exactly the displayed dimensions. The tree size is fixed, the local contracted degrees scale by at most $M$ and the separator degrees are polynomial in $M$. Thus the interpolation point count $P$ is polynomial in $M$.

The following two estimates describe the cost and growth.
$$
 1\le \frac{Q E_Y E_X}{H F_Y F_X}\le M^{O(1)}, \tag{3}
$$
$$
 \log(F_s/E_s)=M\left(g_s+\frac{\epsilon_s}{u}
        \sum_{v:s(v)=s}\pi_v\mathcal H(p_v)\right)+O(\log M),
 \quad \epsilon_X=\epsilon_Y=1,\quad\epsilon_Z=-1 . \tag{4}
$$
Use $\log h_v=m_v\mathcal H(p_v)+O(\log M)$, by the factorial bounds, to obtain (4). For (3), at a shared input the ratio $(k_v z_v)^{m_v}/(h_v\prod_i z_i^{m_i})$ is the reciprocal of the probability of the specified multinomial counts at their own frequencies. It is at least one and at most a polynomial by the same bounds. At a shared output $z_v^{m_v}=\prod_i z_i^{m_i}$. Multiply these equalities and inequalities through the tree, cancelling all internal output sizes. The remaining factors in (3) are precisely $R_v/V_v$ for shared inputs and $R_v/h_v$ for shared outputs. Apply (1).

### From a conversion to a single product

Assume the three slopes $\gamma_s$ in parentheses in (4) are positive and $\gamma_Z<\min(\gamma_X,\gamma_Y)$. Put
$$
 \lambda_s=\lfloor F_s/E_s\rfloor,\qquad
 \rho=\lceil QP/H\rceil .
$$
For all large $M$ the inner $\lambda_Z$ is at most either outer $\lambda$. By (3),
$$
 \lambda_Y\lambda_X\le \rho\le M^{O(1)}\lambda_Y\lambda_X.
$$
Take $S_0=\max(2^M,E_X,E_Y,E_Z^{16})$. Enlarge the two outer sides of the source by integer factors to $S_1=E_Y\lceil S_0/E_Y\rceil$ and $S_2=E_X\lceil S_0/E_X\rceil$. This is tensoring both source and target with a suitable outer-product form. Restrict the target to the indicated multiples $\lambda_s$ and pad the number of source products. Thus with
$$
 K=\langle S_1,E_Z,S_2\rangle,\qquad U=\langle\lambda_Y,\lambda_Z,\lambda_X\rangle
$$
the conversion uses $H\rho$ copies of $K$ to compute $H$ copies of $K\otimes U$.

For any fixed integer $j\ge1$ compute $H$ copies of $K\otimes U^{\otimes j}$ by applying this conversion to blocks of data, followed by recursively computing $\rho$ batches of $H$ copies of $K\otimes U^{\otimes(j-1)}$. At depth $j$ the products $K$ cost $\widetilde O(S_1S_2)$ each by the terminal algorithm, padding to a square with side at most $2S_0$. Every leg of $U$ has size at most $\lambda_Y\lambda_X$ and every leg of $K$ has size at most $S_1S_2$. At depth $i<j$ the maps therefore use at most
$$
 \rho^i H\rho S_1 S_2(\lambda_Y\lambda_X)^{j-1-i}\operatorname{poly}(M)
$$
operations, as justified below. Thus the full work is at most $H S_1 S_2(\lambda_Y\lambda_X)^j\operatorname{poly}(M)$ since $j$ is fixed. Use the $H$ products as different row strips with the same right input. This gives one product with rows, inner index and columns
$$
 H S_1\lambda_Y^j,\qquad E_Z\lambda_Z^j,\qquad S_2\lambda_X^j . \tag{5}
$$
The cost is proportional to the output area up to powers of $M$.

## Achieving unequal rates

We detail the local construction for the required trees. Write $s_X,s_Y,s_Z$ for three positive integer lengths. For each $\ell\in\{X,Y,Z\}$ let $T_\ell$ be the polynomial multiplication form with long leg $\ell$ and short legs of lengths $s_i,s_j$ at the other two labels. The output dimensions are $z_Z=s_X+s_Y-1$ and $z_X=z_Y=s_Z$.

Increment $s_i$ by one. The tree rooted at $T_i$ is unchanged. For $\ell\ne i$ write $j$ for the third label, and $k=s_X+s_Y+s_Z-1$ before incrementing. We use $k$ copies of the new $T_\ell$ sharing $j$ to obtain $k+1$ children of the old shape $T_\ell$ and one of the old shape $T_i$, sharing $j$.

Indeed, put $A=s_j,B'=s_i,v=s_\ell$, $s=A+B'-1$, $k=s+v$. The common polynomial $U$ has length $A$. For independent polynomials $P_1,\ldots,P_{k+1}$ of length $B'$ and $Q'$ of length $A+v-1$, pad $Q'$ to length $k$. In copy $t$ multiply $U$ by
$$
 P_t-zP_{t+1}+\delta z^{B'} Q'_{t-1}
$$
with $Q'_{t-1}$ the indicated coefficient. If $W_t$ denotes that product, then
$$
 \sum_{t=1}^k z^{t-1}W_t=UP_1-z^k UP_{k+1}+\delta z^{B'}UQ'.
$$
The coefficients of degrees $s$ through $s+v-1$, divided by $\delta$, give precisely the middle coefficients of $UQ'$ from degree $A-1$ through $A+v-2$. Reversing $U$ identifies this middle product with the switched long leg $i$, by the equation $h+l=A-1+t$ becoming $l=(A-1-h)+t$. At degree zero in $\delta$, the bottom $s$ coefficients of the shifted sum give $UP_1$. From $UP_t-W_t$ take degrees $1$ through $s$ to recover $UP_{t+1}$ at degree zero. These linear maps have contracted degree one with no negative terms. The two nonshared dimensions agree exactly since $(k+1)B'+A+v-1=k(B'+1)$ and $(k+1)s+v=k(s+1)$. This proves the construction, including after any permutation of the physical legs.

At a shared input $j$ use the required probabilities. The weight of the switched child is $\theta=z_i/(k(z_\ell+1))$, with $z_i,z_\ell$ the old dimensions. The other $k+1$ children have equal weights summing to $1-\theta$. At a shared output choose all weights $1/(k+2)$, so $\theta=1/(k+2)$. In both cases the change in the rate vector at orientation $\ell$ is given by mixing the old vectors at $\ell,i$ with weights $1-\theta,\theta$, then adding $\mathcal H(p)-\log k$ in the component for $j$.

Choose positive integers $A_0,C_0$ with $A_0/(A_0+C_0)=a/(a+c)=p$, and put $D_0=A_0+C_0$. Begin at lengths $(1,1,2)$, where the forms are leaf multiplications $\langle2,1,1\rangle,\langle1,1,2\rangle,\langle1,1,1\rangle$ in orientations $X,Y,Z$. In a cycle increment $X$ exactly $A_0$ times, $Y$ exactly $C_0$ times and $Z$ exactly $D_0$ times, in this fixed order. After $m$ cycles the lengths are $(1+m A_0,1+m C_0,2+m D_0)$. In the next cycle, at each increment $k=2mD_0+O(1)$ and all $z_\ell=mD_0+O(1)$. Consequently
$$
 \theta=\frac1{2mD_0}+O(m^{-2}),\qquad
 \mathcal H(p_v)-\log k=\frac1{mD_0}+O(m^{-2}). \tag{6}
$$
For the entropy formula use the uniform case directly. In the other case, relative to the uniform vector on $k+2$ children the switched probability differs by $O(m^{-2})$, the remaining ones by $O(m^{-3})$ each. The entropy loss from the uniform law is at most $(k+2)$ times the sum of their squared differences, by $\log t\le t-1$.

Fix one rate component $s$ and let $g(m)$ be its three values at the three orientations as a column. Its maximum absolute value is $O(1+\log m)$ by convex mixing and (6). Define
$$
 \pi=(p/2,(1-p)/2,1/2)^\top,\qquad
 R_\ell=\begin{cases}2\pi_i&\ell\ne s,\quad \{i,\ell,s\}=\{X,Y,Z\},\\
 0&\ell=s.
 \end{cases}
$$
Summing the boundedly many increments in a cycle gives
$$
 g(m+1)=g(m)+m^{-1}(\mathbf1\pi^\top-I)g(m)
           +m^{-1}R+O((1+\log m)/m^2).
$$
In fact the number of increments of $i$ is $2D_0\pi_i$. The mixing part contributes $\pi_i(g_i-g_\ell)/m$ to each other orientation, and the reward contributes $2\pi_i/m$ at the remaining orientation when $s$ is the shared leg. Earlier changes within the same cycle affect the error only at the stated order. Applying $\pi^\top$ and summing gives $(\pi^\top R)\log m+O(1)$. Subtracting this weighted mean leaves a bounded vector since the recurrence contracts the difference by $1-1/m$ and adds $O(1/m)$. Thus at the root of orientation $Z$ the rates (2) satisfy
$$
 (g_Y,g_Z,g_X)=\big(p,p(1-p),1-p\big)\log m+O(1), \tag{7}
$$
using $\pi^\top R=4\pi_i\pi_\ell$ for the two indices distinct from $s$.

## Choosing sizes and implementing the algorithm

Take a fixed sufficiently large $m$ in (7), then a fixed sufficiently large $u$ in (4). The strict inequality on $d$ gives
$$
 0<\gamma_Z<\min(\gamma_Y,\gamma_X),\qquad
 \frac{d}{\gamma_Z}<\min\left(\frac{a}{\gamma_Y},\frac{c}{\gamma_X}\right).
$$
Indeed the limiting inner-to-row and inner-to-column ratios in (7) are $1-p$ and $p$. The three log sizes (5) have slopes in $M$ of the form $j\gamma_s+O(1)$ with the additive constants independent of $j$, up to $O_j(\log M)$ errors in the logs. Choose $j$ sufficiently large so the strict interval persists for these actual slopes. Fix a positive rational $\tau$ such that taking $M$ a multiple of the common denominator rounded down from $\tau\lfloor\log_2 N\rfloor$ makes the row and column dimensions in (5) strictly smaller than $N^a,N^c$ and the inner dimension strictly larger than $N^d$ for all sufficiently large $N$. This is possible by the strict slope interval and conversion between the log bases. Tile the desired outer rectangle with such products, padding the boundary and the inner axis. As with the terminal algorithm the total area is at most four times the requested area. Finite exceptions use schoolbook products.

For the operation bounds, at a fixed evaluation point the linear maps on the tensor factors apply one axis at a time. The local tree maps have constant sides, the separator and evaluation axes have sides polynomial in $M$, and there are polynomially many of them. A local construction never increases a leg dimension from source to target. Restriction to words of the required counts only deletes coordinates. For the separator the common-leg dimension $B^\kappa$ accommodates all $h$ sectors and both nonshared legs have room for $V$ within $R$. Thus no leg array exceeds the corresponding source size, using the maps in reverse transpose order as needed on the inputs. In the base construction the same argument applies, starting with diagonal size $3^M R$. The permutations route a word to its sector and within-sector indices or vice versa. Ranking and unranking a fixed-count word uses prefix multinomial counts for every possible next letter, computed on $O(M)$ bits for the fixed alphabet. Hence the control work per array entry is polynomial in $M$. The extra small outer-product indices and all recursive block indices just repeat the same maps. These facts give the map costs used above, including the interpolation grids.

Finally all rational transformations have a common denominator of polynomial bit length per layer. For each local axis this follows from the displayed maps, integer evaluation points of polynomial magnitude in $M$, exponents polynomial in $M$, and the polynomial-size interpolation matrices. They can be formed by fraction arithmetic from the integer Vandermonde formulas. There are only polynomially many distinct entries needed per elementary axis table, including the choices of the current digit. Take products of denominators over the tables, common across fibres, and then over the polynomially many stages. Addition lengths and logarithms of coefficient magnitudes stay polynomial in $M$ under these products and sums. The original dyadic entries likewise have a common denominator. Scalar products occur only at the ends of the input transforms, followed by linear output transforms, so the common denominators and intermediate magnitudes have polylogarithmic bit length throughout. The final dyadic outputs can be recovered by integer division. The uniform printer can emit each arithmetic routine, compute all addresses and route the wires with polylogarithmic overhead as in [[SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS]]. This completes the theorem.

# RELATION TO MOTIVATION

This lemma is part of the proof of [[TWO_DENSE_WINDOW_LAYERS_ARE_MECHANISTIC_FROM_ORDER_TWO|Theorem 33]].
