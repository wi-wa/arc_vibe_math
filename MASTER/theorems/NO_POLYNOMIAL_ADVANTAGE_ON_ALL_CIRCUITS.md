# STATEMENT

**Theorem 14.** Suppose a universal pair satisfies $G_m(C)\ge c m^\gamma$ with $c,\gamma>0$ for every staged process with $V_C>0$ and $1\le m\le t_I(C)$. For every $\varepsilon<\gamma/(1+\gamma)$ there is then a randomised algorithm deciding satisfiability of circuits over $L$ with $k$ inputs, one output and at most $2^k$ gates in time $O(2^{(2-\varepsilon)k})$ with error probability at most $1/4$.

# PROOF

Let $S=2^k$ and $D$ be such a circuit. With empty training draw a bit $j$ and $k$-bit word $u$, and output

$$
(\neg j\land[u=0])\lor(j\land D(u)).
$$

Pad by identities to $S\le t_I\le c_1S$. If $s$ inputs satisfy $D$, the mean is $p=(1+s)/(2S)$ with $0<V=p(1-p)\le p$. There is no advice. Choose $1/(1+\gamma)<\lambda\le1-\varepsilon$ with $\lambda\le1$ and set $m=\lceil S^\lambda\rceil$. Evaluate the printed circuit with fresh bits and accept if $Y\ge3/(4S)$. Time is $O(S^{1+\lambda})$ and

$$
\mathbb E(Y-p)^2\le V/(cm^{1+\gamma})\le p/(cS^{\lambda(1+\gamma)}).
$$

For $s=0$, $p=1/(2S)$, giving false acceptance probability at most $8S^{1-\lambda(1+\gamma)}/c$. For $s\ge1$, $p\ge1/S$, giving false rejection probability at most $16S^{1-\lambda(1+\gamma)}/c$. Both vanish. Handle finitely many small sizes by exhaustive search.

# RELATION TO MOTIVATION

The conclusion would improve the $2^{2k}$ exhaustive search time. This conditional obstruction motivates the restricted [[CLASSES|classes]] in [[motivation|M5 and M6]].
