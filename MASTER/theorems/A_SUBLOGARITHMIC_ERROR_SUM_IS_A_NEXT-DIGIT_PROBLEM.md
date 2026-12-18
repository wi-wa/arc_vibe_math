# STATEMENT

**Theorem 20.** Let $A$ be admissible with one output bit and $p=\mu_N(W)$. For $j\ge0$ set $h_j=2^{-j}$ and $Q_j=4^j$. For $0\le r<Q_j$ let

$$
a^*=h_j\left(\left\lfloor\frac p{h_j}-\frac r{Q_j}+\frac12\right\rfloor+\frac r{Q_j}\right).
$$

A predictor given $N,j,r$, the inference part and advice length prints in $O(Q_jt_I)$ steps a circuit of cost $O(Q_jt_I)$ reading the inputs of [[ESTIMATOR|Definition 7]] and the binary integer $\lfloor p/h_j-r/Q_j+1/2\rfloor$. It guesses $\mathbf1[p\ge a^*]$. Let $e_{N,j}$ be the error probability averaged over offsets $r$.

A pair with a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]] exists if and only if there are an explainer, predictor and $C,\eta>0$ with

$$
J^{-1}\sum_{j=0}^{J-1}e_{N,j}\le CJ^{-\eta}
$$

for every $N$ and $J\ge1$.

# PROOF

## From estimates to comparisons

The index and offset determine $a^*$ exactly. For fixed $W$ the signed differences $p-a^*$ are equally spaced in $[-h_j/2,h_j/2)$ with upward ties. Assume the sum bound with $0<\delta\le1$. Compare the estimate at budget $Q_j+r$ with $a^*$. For $0<\tau\le1/2$ a mistake requires $|p-a^*|\le\tau h_j$ or numerical error at least $\tau h_j$. At most a fraction $2\tau+2/Q_j$ of offsets satisfy the first. Markov and $h_j^{-2}=Q_j$ yield

$$
e_{N,j}\le2\tau+2/Q_j+\tau^{-2}\sum_{m=Q_j}^{2Q_j-1}a_{N,m}.
$$

The intervals are disjoint. Sum for $j<J$, set $\tau=J^{-\delta/3}/2$ and divide by $J$. This gives $\eta=\delta/3$. The predictor uses no $\tau$ and costs $O(Q_jt_I)$.

## From comparisons to estimates

Assume $\sum_{j<J}e_{N,j}\le CJ^{1-\eta}$ with $0<\eta\le1$. Fix integer $d\ge2/\eta$. At budget $m$ take

$$
H=4^j\le m<4H,\quad
\ell=\left\lfloor\frac{\log_4(j+1)}d\right\rfloor,\quad
L=4^\ell,\quad k=j-\ell,\quad Q=4^k,\quad h=2^{-k}.
$$

Then $H=LQ$ and $L$ divides $Q$ since $2\ell\le j$. Put $t=m\bmod Q$, $r_i=(t+iQ/L)\bmod Q$, $v_i=r_i/Q$ for $0\le i<L$. Average $H$ independent inference bits to obtain $Z$. Set $a_i=h(\lfloor Z/h-v_i+1/2\rfloor+v_i)$. Supply this integer index at level $k$ with offset $r_i$. Use the answer $c_i$ except when $|Z-a_i|\ge h/4$, when we replace it by $\mathbf1[Z\ge a_i]$. Return

$$
Y=\operatorname{clip}_{[0,1]}\left(L^{-1}\sum_{i=0}^{L-1}\big(a_i+h(c_i-1/2)\big)\right).
$$

For $|Z-p|\le h/8$ replacements have the correct sign. All other calls have $|p-a_i|<3h/8$, so the supplied index is exact. Behaviour on invalid indices is immaterial.

## Averaging shifted midpoints

Put $X=Z-p$. On success every $a_i$ lies within $5h/8$ of $p$. The true comparison gives midpoint $h(\lfloor p/h-v_i\rfloor+v_i+1/2)$. The fractional parts are $w+i/L$ in some order with $0\le w<1/L$. Their midpoint average is within $h/(2L)$ of $p$.

Let $F_m$ be the fraction that would err on true inputs with the same advice and coins. On success $|Y-p|\le h/(2L)+hF_m$. Otherwise every summand is within $h$ of $Z$, so $|Y-p|\le9|X|$. Only four equal indices or two equal pairs contribute to the conditional fourth moment, giving $\mathbb E[X^4\mid W]\le(H+6\binom H2)/H^4\le4/H^2$. Use $F_m^2\le F_m$ and $\mathbb E[X^2\mathbf1_{\{|X|>h/8\}}]\le64\mathbb EX^4/h^2$ to get

$$
a_{N,m}\le C_1/(HL)+(2/Q)\mathbb EF_m.
$$

For $H\le m<4H$ each $r_i$ visits each offset $3L$ times. Therefore $\sum_m\mathbb EF_m=3H e_{N,k}$ on that block and the block error is at most $C_2(L^{-1}+Le_{N,k})$. Each $k$ occurs at most twice since $0\le\ell(j+1)-\ell(j)\le\ell(j+2)-\ell(j)\le1$. Also $(j+1)^{1/d}/4<L\le(j+1)^{1/d}$. Summing gives

$$
\sum_{m<4^J}a_{N,m}\le C_3(J^{1-1/d}+J^{1/d}J^{1-\eta})=O(J^{1-1/d}).
$$

Take $J=1+\lfloor\log_4 M\rfloor$. Calls cost $O(LQt_I)=O(Ht_I)$, as do sampling and the balanced adder tree. Other dyadic operations cost $O(L(j+1)^2)=O(H)$. All print within these bounds using powers of four and integer comparisons to determine $\ell$. Both directions preserve the explainer.

# RELATION TO MOTIVATION

At level $j$ the predictor knows the mean within $2^{-j-1}$ and can afford $4^j$ samples. [[IS_ADVICE_ENOUGH|Question 8]] can be expressed in terms of these comparisons.
