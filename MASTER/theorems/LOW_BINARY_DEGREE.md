# STATEMENT

**Theorem 38.** Consider any staged process with one output bit $f$, $q$ fresh coins and $s=t_I$. Suppose $f(w,\cdot)$ has degree at most a fixed $D$ over $\mathbb F_2$ for every model $w$. There is an advice-free estimator of cost and printing time $O_D(ms)$, unbiased at every $w$, with
$$
 \operatorname{Var}(\widehat\mu\mid w)
 \le C_D\,\operatorname{Var}(f\mid w)/m^{1+\gamma},
 \qquad \gamma=\Omega(1/(1+D)).
$$
In particular the error sum is bounded for arbitrary training. Only the degree of the output function matters. The estimator uses the original circuit without a polynomial description.

# PROOF

We use the same type of counting modulo a prime power as the deterministic finite-field algorithms of [Lokshtanov, Paturi, Tamaki and Williams, Beating Brute Force for Systems of Polynomial Equations over Finite Fields](https://people.csail.mit.edu/rrw/polyEqSoda2017Submit.pdf). We prove all the required counting bounds directly here.

Write $V(w)=\operatorname{Var}(f\mid w)$.

## Interpolation

Write $t=(a,b)$ with $d-h$ bits in $a$ and $h$ bits in $b$, $1\le h\le d/4$. Let $P$ be a bit of binary degree at most $D$. Then
$$
 W(a)=\sum_{b\in\mathbb F_2^h}P(a,b)
$$
is determined **exactly** by the values of $P(a,b)$ at all $b$ and all $a$ of Hamming weight at most $(h+1)D$.

Indeed, for a list of bits $m_1,\ldots,m_z$, their exclusive OR as an integer is
$$
 \bigoplus_{i=1}^z m_i
   = \sum_{\emptyset\ne J\subseteq[z]}
        (-2)^{|J|-1}\prod_{i\in J}m_i .
 \tag{1}
$$
Apply this to the binary monomials of $P$ and reduce modulo $2^{h+1}$. Terms with $|J|>h+1$ vanish, leaving degree at most $(h+1)D$ after making the polynomial multilinear. The same degree bound holds for the sum over $b$ as a polynomial of $a$. On a Boolean cube one recovers a multilinear coefficient with support $S$ from the values at subsets $I\subseteq S$ by inclusion-exclusion with signs $(-1)^{|S\setminus I|}$. This uses no division and hence works over this ring. The values of $W$ are in $[0,2^h]$, so their congruences determine the integers.

When $(h+1)D\le d/64$, the number of supplied values is at most $2^{h+d/6}$, by the binary entropy estimate $\sum_{i\le d/64}\binom di\le2^{d H_2(1/64)}$. From these values a circuit of size and printing time
$$
 O\left(2^{d-h}(1+d)^{O(1)}\right)
 \tag{2}
$$
gives all the $W(a)$. To see this, sum the known low-weight entries, pad by zeros on the other $a$ and use the subset Möbius transform, one difference per pair along each axis. Keep coefficients only up to the degree bound, then evaluate by the inverse transform, using sums. All ring operations have cost polynomial in $1+d$. Additional summation of the $W(a)$ in ordinary $d+1$-bit integers fits (2). One can generate the needed low-weight indices by a prefix traversal of the tree of choices, or just enumerate the $2^{d-h}$ indices in the budget (2).

## Sampling on an affine subspace

Put $l=\lfloor\log_2 m\rfloor$. Take $\rho=1/(1024(1+D))$ and for large $l$ choose
$$
 j=\lfloor\rho l\rfloor,\quad d=l+j,\quad
 h=4j,\quad B=2^d .
$$
Then $h\le d/4$ and $(h+1)D\le d/64$ for large $l$. Take
$$
 x(t)=y+At,\qquad t\in\mathbb F_2^d,
$$
where $y$ and $A$ are uniform and independent of each other, of shape $q$ and $q$ by $d$. The composition with $f$ still has degree at most $D$ since affine substitution cannot raise the binary degree. Evaluate the original circuit just at the low-weight points in the interpolation step, then compute the total and divide by $B$. At most
$$
 O\left(2^{h+d/6}s(1+d)^{O(1)}
          +2^{d-h}(1+d)^{O(1)}\right)
  =O(ms)
 \tag{3}
$$
gates, edges and printing steps suffice, even allowing fixed polynomial factors in $d$ on the size of $f$. In fact $d-h=l-3j$ and $j$ dominates any fixed multiple of $\log(2+d)$. For distinct $t,t^\prime$, $A(t+t^\prime)$ is uniform and independent of $y+At$ by the independent offset. Thus the $B$ trials are pairwise independent and uniform. Their exact average is unbiased with variance $V(w)/B=O_D(V(w)/m^{1+\rho})$. Ordinary sampling at bounded budgets and exact enumeration for $m\ge2^q$ may always be used. Powers comparable with $B$ need only $O(1+\log m)$ bits, a constant number of words if necessary.
