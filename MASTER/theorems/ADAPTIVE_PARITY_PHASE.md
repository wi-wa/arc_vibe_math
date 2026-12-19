# STATEMENT

**Lemma 66.** Use $D=N^2$, $M=Dq$, $\sqrt N\le q\le N$, and independent uniform signs $B_{ij},X_{jh},Z_{ih}$. Choose any fixed set $F\subseteq[N]^2$ and define
$$
 U_F=\frac1{\sqrt M}\sum_{ij\in F,\ h\le q} B_{ij}X_{jh}Z_{ih}.
$$
Use the inputs $B_F=(B_{ij}:ij\in F)$, $X,Z$ and an arbitrary additional independent uniform bit vector $w$. Write $Y=(X,Z,w)$.

Fix $0<\gamma<1/100$. Suppose
$$
 f=\exp\left(i\sum_{s\in S} c_s\chi_s\right),\qquad |S|\le N^{2+\gamma/16},
$$
with real coefficients and fixed parity characters on all these inputs. Suppose $|g|\le1$ and, for every value $y$ of $Y$, $g(\cdot,y)$ is a function of at most $C_0 N^{2-\gamma}$ parities of $B_F$. Here $C_0>0$ is fixed. Both the list and the function on its answers may depend arbitrarily on $y$.

For every fixed even positive integer $p$, for sufficiently large $N$ one has
$$
 \left\|\mathbb E_{B_F}[g f U_F\mid Y]\right\|_{L^p(Y)}
 \le 2 N^{-\gamma/64}. \tag{1}
$$
In particular a polynomial list of such conditional expectations, uniformly over all choices for its members, has expected maximum modulus $O(N^{-\gamma/128})$. Indeed for a list of size at most $N^C$ take an even $p\ge128C/\gamma$ and bound the maximum by the $\ell^p$ norm.

The formulation allows conditioning on fixed parity observations of the full $B$ matrix. For their binary span choose pivot coordinates $[N]^2\setminus F$ of size equal to the rank. The independent values of a basis of the observations can be taken as $w$. The other bits $B_F$ remain independent uniform, and the omitted bits are linear functions of $w$ and the free bits in binary coordinates. Any original parity is still a parity on the new inputs. Removing the omitted terms of the triangle sum costs $\sqrt{1-|F|/D}$ in $L^2$ by orthogonality.

# PROOF

## Replication and differences

Use $p$ independent copies $B_F^{(\ell)}$ sharing $Y$. Let $U_\ell$ denote their respective $U_F$ and put $H=\prod_{\ell\le p} H_\ell$, where $H_\ell=g f$ on its copy for $\ell\le p/2$ and its complex conjugate on the others. Then
$$
 \left\|\mathbb E_{B_F}[g f U_F\mid Y]\right\|_{L^p(Y)}^p
 = \mathbb E H\prod_{\ell=1}^p U_\ell . \tag{2}
$$
Use
$$
 d=\lceil (\gamma/4)\log_2 N\rceil,\quad L=2^d,\quad
 \eta=N^{-\gamma/8},\quad R=N^{\gamma/64}.
$$
We prove
$$
 \left|e^{-\frac{|F|}{2D}\sum_\ell z_\ell^2}
 \mathbb E H\exp\left(\sum_\ell z_\ell U_\ell\right)\right|\le 1+o(1)
 \quad (|z_\ell|\le R). \tag{3}
$$
The coefficient of $z_1\cdots z_p$ in the entire function inside the modulus equals (2) because the normalizing factor has no term of degree one in any variable. Cauchy's estimate on these circles bounds (2) by $(1+o(1))R^{-p}$, proving (1).

Let $z_\ell=y_\ell+i x_\ell$ with $y_\ell,x_\ell$ real. Apply (D) of [[PARITY_SUM_ANTICONCENTRATION|Lemma 65]] with $d$ uniform independent binary shifts on the entire replicated input, including $Y$. Write $\Phi$ for the random linear map of frequency labels to their $d$ shift bits, and $0,1$ for the all-zero and all-one words. For
$$
 s_{ijh\ell}=e_{B^{(\ell)}_{ij}}+e_{X_{jh}}+e_{Z_{ih}}
$$
put
$$
 K_{ij\ell}^a=\sum_{h:\Phi(s_{ijh\ell})=a}X_{jh}Z_{ih},\qquad
 n_{ij\ell}^a=\#\{h:\Phi(s_{ijh\ell})=a\},\qquad a=0,1.
$$
The ordinary sum of a character on the cube survives at hash zero, and its alternating sum at hash one. Thus
$$
 \left|\mathbb E H e^{\sum z_\ell U_\ell}\right|^L\le
 \mathbb E_{\Phi,Y}\left|\mathbb E_{B_F^{(1)},\ldots,B_F^{(p)}}
 G\exp\left(\sum_{ij\in F,\ell}u_{ij\ell}B_{ij}^{(\ell)}\right)\right|,
 \qquad u_{ij\ell}=\frac L{\sqrt M}(y_\ell K_{ij\ell}^0+i x_\ell K_{ij\ell}^1). \tag{4}
$$
Here $G$ is the product of the shifted $H$ values with the alternating conjugations. Given $\Phi,Y$, $G$ has modulus at most one and is a function of the following parities of the replicated free bits.

1. From the phases only the projections of the at most $p|S|$ original phase labels with hash one are needed.
2. In each copy at each vertex, the list for $g$ is chosen by the shifted value of $Y$, already fixed. Hence these factors need at most $C_0pL N^{2-\gamma}$ further parities altogether.

Call $\Phi$ good if the first set has rank at most $\eta D$ and
$$
 (1-\eta)q/L\le n_{ij\ell}^a\le(1+\eta)q/L
$$
for all the counts. The probability of failure is $\exp(-\Omega(N^{0.4}))$. Indeed the counts are individually $\operatorname{Bin}(q,1/L)$ by conditioning on the free-bit hash. Use the Chernoff bound and a union bound over at most $2pD$ counts. If the first rank bound fails there are $b=\lceil\eta D\rceil$ linearly independent original labels all having hash one. Their hashes are independent and uniform. The failure probability for this bound is at most
$$
 \binom{p|S|}{b} L^{-b}\le
 (e p |S|/(bL))^b\le (e p N^{-\gamma/16})^b.
$$
For good $\Phi$ the total rank needed for $G$ is thus at most $2\eta D$ for large $N$.

## The adaptive pivot set

For each $\Phi,Y$ pick pivot coordinates $P$ of the above parity span on the free bits. Write $j'$ for the triple $ij\ell$. Cauchy–Schwarz and Parseval on the span give for the square of the inner absolute value in (4) the upper bound
$$
 \prod_{j'\notin P}|\cosh u_{j'}|^2
 \prod_{j'\in P}\cosh(2\operatorname{Re} u_{j'}).
$$
Indeed the Fourier coefficients of $\exp(uB)$ for a single sign are $\cosh u,\sinh u$. Outside $P$ use $|\cosh u|\ge|\sinh u|$ and on $P$ sum over distinct binary patterns using $|\cosh u|^2+|\sinh u|^2=\cosh(2\operatorname{Re}u)$. The bound $|u_{j'}|\le 2LR q/\sqrt M=O(N^{-0.49})$ ensures the inequality outside $P$. By Taylor expansion the inner absolute value in (4) is bounded by $e^{T_0+T_1}$, where
$$
 \begin{aligned}
 T_0&=\frac{L^2}{2M}\sum_{ij\in F,\ell}
 \Big[y_\ell^2(1+C N^{-0.98})(K_{ij\ell}^0)^2
  +x_\ell^2(-1+C N^{-0.98})(K_{ij\ell}^1)^2\Big],\\
 T_1&=\frac{L^2 R^2}{2M}\sum_{j'\in P,\ a=0,1}(K_{j'}^a)^2 .
 \end{aligned} \tag{5}
$$
The pivot set may depend on every $X,Z$ value, so its contribution needs a uniform bound. For good $\Phi$, put $A=C_1(q/L)\ln N$ with a sufficiently large absolute $C_1$. Then
$$
 T_1\le C L R^2\eta\ln N+T_2,\qquad
 T_2=\frac{L^2 R^2}{2M}\sum_{j',a}
   (K_{j'}^a)^2 1_{(K_{j'}^a)^2>A}. \tag{6}
$$
This uses only $|P|\le2\eta D$ and the pointwise inequality $u\le A+u1_{u>A}$ for $u\ge0$.

## Exponential moments

Condition on $\Phi,X$. Each $K_{j'}^a$ is a sum of $n_{j'}^a$ independent signs with fixed sign multipliers. Thus $\mathbb E_Z(K_{j'}^a)^2=n_{j'}^a$ and $\|(K_{j'}^a)^2\|_{L^r(Z)}\le C r q$ for $r\ge1$ by the subgaussian sign tail. For good directions the same tail with $n_{j'}^a\le 2q/L$ gives
$$
 \mathbb E_Z (K_{j'}^a)^2 1_{(K_{j'}^a)^2>A}\le (q/L) N^{-10}
$$
by integrating the tail and choosing $C_1$ sufficiently large. Therefore
$$
 \mathbb E_Z(T_0+T_2)\le
 \frac{L |F|}{2D}\sum_\ell (y_\ell^2-x_\ell^2)
 +O_p(LR^2\eta)
$$
for good directions.

The rows in $i$ of $T_0+T_2$ are independent given $\Phi,X$ because they use disjoint rows of $Z$, including across copies with shared $Z$. For any one centered row $T_i$, the triangle inequality gives
$$
 \|T_i\|_{L^r(Z)}\le C_p r L^2 R^2/N .
$$
Expanding its exponential and using $r!\ge(r/e)^r$ bounds its exponential moment by $\exp(O_p(L^4 R^4/N^2))$ since $L^2 R^2/N=o(1)$. Multiplying over the rows and using (6) gives
$$
 \mathbb E_Z e^{T_0+T_1}\le
 \exp\left(\frac{L|F|}{2D}\sum_\ell\operatorname{Re} z_\ell^2+
 O_p(LR^2\eta\ln N+L^4 R^4/N)\right)
$$
uniformly in $w$ and good $\Phi,X$. For bad directions use in (5) the crude upper bound on $T_0+T_1$ given by $C L^2 R^2 M^{-1}\sum_{j',a}(K_{j'}^a)^2$. The same moment argument gives an exponential moment at most $\exp(O_p(L^2 R^2))$. Its contribution after multiplying by the bad-direction probability is $\exp(-\Omega(N^{0.4}))$, negligible even at the most negative exponent $-O_p(LR^2)$ for the good-direction bound. Apply (4) and take the $L$-th root. Since $R^2\eta\ln N+L^3 R^4/N=o(1)$, (3) follows.
