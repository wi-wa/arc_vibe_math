# STATEMENT

**Theorem 31.** Fix $d\ge1$ and $r\ge1$. For the network $A_{\mathrm{relu},d}$ of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]], there are $c=c(d,r)>0$ and $N_0=N_0(d,r)$ such that for $N\ge N_0$, $1\le R\le N^r$ and every [[FORWARD-PASS_FORM|forward-pass form]],

$$
\mathbb E\left(c_0+\sum_{t=1}^R c_t f(W,y_t)-\mu_N(W)\right)^2
\ \ge\ \frac{c}{R}\ \ge\ \frac{c V_N}{R}.
$$

The second inequality uses that the output lies in $[0,2]$. The coefficients can have either sign and arbitrary magnitude.

# PROOF

We test the prediction against a product of distinct readout entries, leaving the corresponding rows of the last hidden matrix as variables. We approximate the result by $O(R)$ products of functions of the separate rows. In each product all but at most one factor are supported on a common set disjoint from its reflection. The reason is that a row and its negative cannot both activate a fixed input.

This support condition turns a scalar measurement of the prediction into traces of operators of rank $O(R)$. The same scalar measurement of the target stays away from zero, while the corresponding operators of the target have Hilbert–Schmidt norm $o(R^{-1/2})$. The trace inequality then bounds a positive constant by $O(\sqrt R)$ times the root mean squared error. The use of rank and trace is related to [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]].

The main technical point is the product approximation for the **sum** of the printed passes. Even a tiny error on each pass could be amplified by the coefficients. We retain the exact printed summands and estimate combinations of them using the norm of the prediction. Sections 1–5 give the test and the lower bound assuming the approximation property. Sections 6–7 and Appendix A prove that property for the normalized row $\bar a h_d$ with the normalization in each summand. Appendix B proves it also when the normalized matrix product adds the rounded products first and then multiplies the total by the normalization and rounds. Both evaluations of instruction 2 of [[WIDE_ARCHITECTURE|the wide architecture definition]] use the same test.

## 1. Working with the printed law

Condition on the entire choice of settings and coefficients, independent of training. The constants below are uniform in that choice. The hidden vectors are $h_0=x$, $h_j=(\bar A_j h_{j-1})_+$, and the scalar $\bar a h_d$ is clipped to $[0,2-2^{-b}]$. Here $\bar M=N^{-1/2}M$. Write $Y$ for the prediction, $\mu_b=\mu_N(W)$, and

$$
L=\ln N,\qquad b=\lceil\log_2(N+1)\rceil^2,\qquad B=2^b,\qquad D_b=2-1/B.
$$

Use $\nu$ for any quantity bounded in absolute value by $O_s(N^{-s})$ for every fixed $s>0$. The constants may depend on fixed parameters such as $d,r$ and the orders of moments. By [[motivation|the shared conventions]], $\gamma_b$ rounds $\Phi^{-1}((U+1/2)/B^4)$ to the nearest grid point for $U$ uniform on $\{0,\ldots,B^4-1\}$. In particular even a prescribed setting gives entries of magnitude at most $3\sqrt b$ by the Gaussian tail bound. In the [[LOOP_PROGRAM|printed program]] unused bits removed by pruning can be completed arbitrarily. For every completion the output is the same function of the remaining bits. Averaging the fresh input therefore also gives the same conditional mean as in [[STAGED_PROCESS|the definition of a staged process]].

Let $G$ denote a standard normal restricted to $[-2L,2L]$ and normalized to probability, and $Q$ nearest-grid rounding with spacing $1/B$, with an odd tie convention. For any $O_d(N^2)$ entries, the original product law of the $\gamma_b$ draws **dominates** $1-\nu$ times the product law of $Q(G)$. Indeed each grid cell meeting the interval has full Gaussian mass at least $B^{-1}\phi(2L+1)$ for the standard normal density $\phi$. Counting the quantile midpoints in the cell changes this mass by at most $2B^{-4}$ including possible ties. The relative loss is at most $2B^{-3}/\phi(2L+1)=\nu$ since $3/\ln 2>2$. Restricting and normalizing the underlying Gaussian costs another factor $1-\nu$. Multiply the one-entry bounds.

In particular, for every nonnegative function $Z$ of the training draws, $\mathbb E_{\gamma_b} Z\ge(1-\nu)\mathbb E_{Q(G)} Z$ with product laws on both sides. Apply this to the squared loss. Henceforth use independent copies of $G$ for the real training entries and evaluate the printed circuit on their roundings by $Q$. Denote the real matrices through layer $d-1$ together by $A$, the last hidden rows by $w_i$ and the unscaled readout entries by $g_i$. The printed target $\mu_b$ still averages the **original** inference law.

On these boxes $\mu_b$ differs by at most $\nu$ from the conditional mean $\mu$ of the real network with these real training entries, an unrestricted standard Gaussian input $X$ and output clipped to $[0,2]$. In fact we have the same domination for the fresh input, and the output is bounded. For inputs in the box the propagation of errors of size $O(1/B)$ in entries, coefficients, sums and products costs at most a polynomial in $N$, by the fixed number of layers and polynomial magnitude bounds as in [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]]. Intermediate range clamps are inactive for large $N$. Omitting the input tails costs $\nu$. This comparison will only be used on the target.

## 2. The test using selected rows

Take $m=\lfloor 2r\rfloor+2$ and $q=2m+1$, so $m-1>2r$. Write $\kappa(t)=\min(2,t_+)$ and $\eta_q(s)=\mathbb E[\kappa(sZ)\mathrm{He}_q(Z)]$ for $Z$ standard normal and the probabilists' Hermite polynomial. For $s>0$, $q$ odd at least three,

$$
\eta_q(s)=-s\phi(2/s)\mathrm{He}_{q-2}(2/s)
$$

by subtracting shifted positive parts. Indeed $\mathbb E[(Z-u)_+\mathrm{He}_q(Z)]=\phi(u)\mathrm{He}_{q-2}(u)$ by integrating $\mathrm{He}_q\phi=(-1)^q\phi^{(q)}$ twice by parts. The term at $u=0$ vanishes. In particular $\eta_q(2^{-d/2})\ne0$. Indeed $\mathrm{He}_{2m-1}(x)/x$ is an integer polynomial in $x^2$ with odd constant term $(-1)^{m-1}(2m-1)!!$, by the Hermite recurrence. At $x=2^{1+d/2}$, $x^2$ is an even integer.

Condition on $A$ and $w_{q+1},\ldots,w_N$. We will work on an event $\mathcal G$ in these variables of probability $1-o(1)$. For the first $q$ rows use a common symmetric measurable set $\mathcal W$ of row probability $1-\nu$, with its normalized conditional law. It may depend on the conditioning variables. The event and the set will be specified in Sections 3 and 6, with further restrictions in Appendix B for the second evaluation order. In the real Hilbert space $\mathcal H=L^2(\mathcal W)$ form the tensor

$$
T(F)(w_1,\ldots,w_q)=N^{q/2}\mathbb E_g\left[F\prod_{i=1}^q g_i\right]
\quad\text{in }\mathcal H^{\otimes q}.
$$

The expectation is over all readout entries, without varying any hidden row. Write $\mathbb E_{\mathcal G}$ for integration over the conditioning variables with the indicator of $\mathcal G$.

For $F=Y-\mu_b$,

$$
\mathbb E_{\mathcal G}\|T(F)\|^2\le C_q\mathbb E F^2. \tag{1}
$$

Indeed, the products $\prod_{i\in I}g_i$ over all $q$-element subsets are orthogonal with squared norm at most one. Apply Bessel's inequality for every fixed set of hidden rows. On integrating over all $N$ rows before restricting to $\mathcal W$ all the squared coefficients have equal expectations, by simultaneous permutation symmetry of $(w_i,g_i)$. Thus selecting the first $q$ and multiplying by $N^q$ costs $N^q/\binom{N}{q}=O_q(1)$ in squared norm. Restriction to $\mathcal W^q$ costs at most a factor two.

Assume $\mathbb E(Y-\mu_b)^2\le1$, so $\mathbb E Y^2\le9$. The approximation property needed below is the following, for any fixed $P>r+1$.

**Pass property.** On $\mathcal G$ there is $T_*$ with

$$
\mathbb E_{\mathcal G}\|T(Y)-T_*\|^2=O(N^{-2P}), \tag{2}
$$

where $T_*$ is a sum of at most $C_{q,P,d,r} R$ pure tensors, that is, products $\prod_{i=1}^q a_i(w_i)$ with $a_i\in\mathcal H$. In each product all but at most one factor are supported on a common set $S\subseteq\mathcal W$ with $S\cap(-S)=\varnothing$. The set may vary from term to term.

## 3. Reflection of a hidden row

For a fresh real Gaussian input $X$ propagated in real arithmetic through $A$, let $s=s(X)=\|h_{d-1}(X)\|/\sqrt N$ and let $z=z(X)$ be the unit direction of that vector, chosen arbitrarily at zero. Use an independent input $X'$ with the same matrices for primed quantities. For $t\in[-1,1]$ write

$$
K(t)=\mathbb E[Z_+ Z'_+],\qquad p_0=0,\qquad p_{j+1}=2K(p_j),
$$

where $Z,Z'$ are standard normal with correlation $t$. The formula

$$
2K(t)=\frac{\sqrt{1-t^2}+(\pi-\arccos t)t}{\pi}
$$

follows by integrating in polar coordinates in the plane of the two directions. In particular $2K$ is $1$-Lipschitz, $p=p_{d-1}<1$, and $\beta_0=K(-p)>0$.

Write $O_{L^a}$ for bounds in every fixed finite moment order $a\ge1$ over the variables in question. We have

$$
s=2^{-(d-1)/2}+O_{L^a}(N^{-1/2}),\qquad z\cdot z'=p+O_{L^a}(N^{-1/2}). \tag{3}
$$

For the proof one can use unrestricted Gaussian matrices and then restrict, at cost $1+\nu$ in expectations of nonnegative quantities. An average of $N$ independent variables with uniformly bounded moments of every fixed order differs from its mean by $O_{L^a}(N^{-1/2})$. For even integer moments expand and use that each contributing index occurs at least twice, then use Hölder. Apply this to normalized lengths and inner products of the inputs, then condition successively on the preceding directions. At each layer the new squared length ratio is an average of $Z_+^2$ with mean $1/2$, and the unnormalized cross product divided by the product of preceding lengths is an average of $Z_+ Z'_+$ with mean $K(t)$ at the preceding correlation $t$. Small denominators have probability $\nu$ by using arbitrarily high moments, and the normalized inner products are bounded by one. Iterating gives (3).

In $\mathcal H$ put

$$
f_X(w)=(w\cdot z(X))_+,\qquad \bar f=\mathbb E_X f_X,\qquad
(Ua)(w)=a(-w),\qquad \beta=\langle\bar f,U\bar f\rangle .
$$

The conditional expectation over $X$ keeps all matrices fixed. The symmetry of $\mathcal W$ makes $U$ a self-adjoint isometry. The row law differs from a standard Gaussian by restriction to a set of probability $1-\nu$, so inner products of $f_X,f_{X'}$, with or without reflection, are $K(\pm z\cdot z')+O(\nu)$ uniformly. This follows by Cauchy–Schwarz and Gaussian moments, which also bound all fixed powers of $f_X$ in $\mathcal H$. By (3) and Jensen's inequality $\beta=\beta_0+O_{L^a}(N^{-1/2})$. We include $\beta\ge\beta_0/2$ in $\mathcal G$. Now set

$$
v=U\bar f/\sqrt\beta,\qquad L_v a=v\langle v,a\rangle,\qquad D=L_v-U .
$$

These have bounded norms and $D\bar f=0$. On $\mathcal G$, in moments with its indicator,

$$
\langle v,f_X\rangle=\sqrt{\beta_0}+O_{L^a}(N^{-1/2}),\qquad
\langle Df_X,Df_{X'}\rangle=O_{L^a}(N^{-1/2}). \tag{4}
$$

For the first relation average the reflected inner product in $X'$ and use (3). For the second, $Df_X=-U(f_X-\bar f)+v\langle v,f_X-\bar f\rangle$ and the last scalar is $O_{L^a}(N^{-1/2})$. In $\langle f_X-\bar f,f_{X'}-\bar f\rangle$ the four terms have the same leading value $K(p)$ before signs by (3) and conditional Jensen. These arguments use independence of $X,X'$ given the matrices.

### The trace identity

Test all slots against $v$, writing $\ell(T)=\langle v^{\otimes q},T\rangle$. Pair slots $2j-1,2j$ for $1\le j\le m$. For $J\subseteq[m]$ leave the pairs in $J$ open and contract every other slot against $v$. Apply $D$ to the first slot of each open pair, and arrange the first and second slots as row and column indices. This gives a Hilbert–Schmidt operator $\mathcal M_J(T)$ on $\mathcal H^{\otimes|J|}$ with

$$
\|\mathcal M_J(T)\|_{\mathrm{HS}}\le C_q\|T\|.
$$

Explicitly on $\bigotimes_i a_i$ the result is the outer product of $\bigotimes_{j\in J}Da_{2j-1}$ and $\bigotimes_{j\in J}a_{2j}$ multiplied by $\prod_i\langle v,a_i\rangle$ over the contracted slots. This has rank at most one. On finite sums of pure tensors its trace tests $\langle Da,b\rangle$ for the open pairs and $\langle L_v a,b\rangle$ on the closed pairs, with $v$ on the last slot.

For any two factors supported on the same $S$ in (2), $\langle Ua,b\rangle=0$ since the integrand vanishes everywhere off a null set. Expanding $L_v=D+U$ on all pairs of a pure tensor in (2), every term using $U$ at least twice therefore vanishes. Replacing the sole $U$ in each remaining such term by $L_v-D$ gives exactly

$$
\ell(T_*)=(1-m)\operatorname{tr}\mathcal M_{[m]}(T_*)+
\sum_{j=1}^m\operatorname{tr}\mathcal M_{[m]\setminus\{j\}}(T_*). \tag{5}
$$

Each trace has absolute value at most $\sqrt{C_{q,P,d,r}R}$ times the Hilbert–Schmidt norm by Cauchy–Schwarz for the singular values. Only the finite rank operators on $T_*$ are traced.

## 4. The target in the same test

Put $T_0=T(\mu_b)$. We show

$$
\begin{aligned}
&\ell(T_0)=2^{q/2}\eta_q(2^{-d/2})\beta_0^{q/2}+o_{L^2}(1),\\
&\mathbb E_{\mathcal G}\|\mathcal M_J(T_0)\|_{\mathrm{HS}}^2=O_q(N^{-|J|/2})\qquad(|J|\ge m-1).
\end{aligned} \tag{6}
$$

The first line also uses the indicator of $\mathcal G$ in the error norm. We can use the real conditional mean and unrestricted standard normal readout for these estimates. The uniform target error is $\nu$ on the boxes, and the omitted Gaussian tails cost $\nu$ by boundedness, even with the factor $N^{q/2}$.

Write $r_i=f_X(w_i)$, $x=N^{-1}\sum_{i>q}r_i^2$ and $u=N^{-1}\sum_{i\le q}r_i^2$. The real readout before clipping is $s N^{-1/2}\sum_i r_i g_i$. For a unit vector $a$ and unrestricted Gaussian $g$, the conditional mean of $\prod_{i\le q}g_i$ given $a\cdot g=Z$ is $\mathrm{He}_q(Z)\prod_{i\le q}a_i$. Indeed compare the coefficients of $t_1\cdots t_q$ in

$$
\mathbb E\left[\exp(t\cdot g-\|t\|^2/2)\mid a\cdot g=Z\right]
=\exp\big(Z(a\cdot t)-(a\cdot t)^2/2\big).
$$

Consequently, up to negligible error, the target tensor is

$$
\mathbb E_X\left[\psi(s,x+u)\prod_{i\le q}r_i\right],\qquad
\psi(s,t)=t^{-q/2}\eta_q(s\sqrt t), \tag{7}
$$

with the whole integrand zero at $x+u=0$.

By (3) and independent row averaging, $s$ belongs to $[2^{-(d-1)/2}/2,2\cdot 2^{-(d-1)/2}]$ and $x\in[1/4,1]$ except with probability $\nu$ over the conditioning variables and $X$. Insert this event in (7). This costs $\nu$ in joint $L^2$ since the integrand before restriction is bounded by $C_q N^{q/2}$. The event depends on no selected row. All fixed $t$-derivatives of $\psi$ are bounded for these $s$ and $t\ge1/4$ by its formula. Taylor expand about $x$ through order $q$. The remainder has $L^2$ norm $O_q(N^{-q-1})$ by the bounded moments of $r_i$ and $u=O_{L^a}(1/N)$.

At order zero the scalar multiplier tends in $L^2$ to $2^{q/2}\eta_q(2^{-d/2})$. Equation (4) now gives the first line of (6), since higher orders cost $O_q(N^{-1})$. Each term of order $j$ is $N^{-j}$ times an average over $X$ of a bounded scalar depending only on $X$ and the conditioning variables, times a pure tensor of factors $f_X^{1+2k_i}$ where $\sum_i k_i=j$. For the squared norm after $\mathcal M_J$, introduce $X'$ independent of $X$ with the matrices fixed. At least $\max(0,|J|-j)$ of the slots acted on by $D$ have $k_i=0$, so each gives the second inner product in (4). All other inner products and scalar factors are bounded. By Hölder the contribution to the squared norm of this term is

$$
O_q\left(N^{-2j-\max(0,|J|-j)/2}\right).
$$

Summing the bounded number of terms by the triangle inequality proves (6).

## 5. The lower bound from the pass property

Let $\Delta^2=\mathbb E(Y-\mu_b)^2$ under the restricted Gaussian law. By (1) and (2), $\|T_*-T_0\|$ has $L^2$ norm on $\mathcal G$ at most $C_q\Delta+O(N^{-P})$. For every $J$ used in (5), $\sqrt R\|\mathcal M_J(T_0)\|_{\mathrm{HS}}$ tends to zero in this norm by (6) and $m-1>2r$. For each trace in (5) we have

$$
|\operatorname{tr}\mathcal M_J(T_*)|
\le C_{q,P,d,r}\sqrt R\left(\|T_*-T_0\|+\|\mathcal M_J(T_0)\|_{\mathrm{HS}}\right).
$$

Apply this in (5), then use $|\ell(T_0)-\ell(T_*)|\le\|v\|^q\|T_0-T_*\|$. Taking $L^2$ norms on $\mathcal G$ gives

$$
2^{q/2}|\eta_q(2^{-d/2})|\beta_0^{q/2}
\le C_{q,P,d,r}\sqrt R\,\Delta+o(1).
$$

The left side is positive. Thus $\Delta^2\ge c_{d,r}/R$ for sufficiently large $N$, also when $\Delta>1$. The domination of Section 1 and averaging over the independent choices of the form prove the statement once the pass property (2) is established. No moment bound on the random coefficients is needed.

## 6. Setting up the approximation of the passes

Each prescribed input gives a printed penultimate vector $y^t/B$ with $y^t$ integer. For $d=1$ this is the decoded input itself. For the selected rows $\mathbf w=(w_1,\ldots,w_q)$ put

$$
J(\mathbf w)=1+\|Y(\mathbf w,g)\|_{L^2(g)}
$$

with the restricted readout law. Since $\mathbb E Y^2\le9$, we have $\mathbb E_{\mathcal G}\|J\|_{L^2(\mathcal W^q)}^2=O(1)$ by restriction. We will obtain pointwise errors $O(N^{-P}J(\mathbf w))$ after multiplication by $N^{q/2}$, for any fixed $P$.

### Geometry of the row directions

With probability $1-\nu$ over $A$, uniformly for all prescribed settings,

$$
\|y^t\|_\infty\le B L^c,\qquad
s_t=\frac{\|y^t\|}{B\sqrt N}\le C_d L.
$$

Indeed apply the real squared length estimates of Section 3 layer by layer to each fixed nonzero input of norm $O(\sqrt N L)$, and conditional Gaussian tails to each coordinate. The printed errors are $\nu$ in real units on the boxes by [[ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES|Theorem 4]] and the same polynomial amplification bound for rounding $A$. A union bound suffices even for $N^r$ settings. Ignore zero vectors, which give zero passes. Set

$$
z_t=y^t/\|y^t\|,\quad r_{it}=(w_i\cdot z_t)_+,\quad
a_t=N^{-1}\sum_i r_{it},\qquad a_t^0=N^{-1}\sum_{i>q}r_{it}.
$$

At a single row require $|w\cdot z_t|\le L$ and $|w\cdot(z_t-z_{t'})|\le L\|z_t-z_{t'}\|$ for every pair. This is a symmetric set $\mathcal W$ of probability $1-\nu$, which can be further restricted by any common symmetric condition of probability $1-\nu$.

Include these one-row bounds for all $i>q$ in $\mathcal G$, together with the bounds on $y^t$, the condition on $\beta$ and the empirical estimates below. Use $e=N^{-1/2}\mathbf{1}$. Define $p_t=(r_{it})_{i=1}^N/(\sqrt N a_t)$ and $p_t^0$ by zeroing the selected rows and using $a_t^0$. With probability $1-\nu$ over the remaining rows, simultaneously and uniformly for all selected rows in $\mathcal W$,

$$
\begin{gathered}
a_t^0=1/\sqrt{2\pi}+o(1),\qquad N^{-1}\sum_{i>q}r_{it}^2=1/2+o(1),\\
p_t\cdot e=1,\quad \|p_t\|\le4,\quad \|p_t\|_\infty\le L^2/\sqrt N,\\
\|p_t-p_{t'}\|\asymp\|p_t^0-p_{t'}^0\|\asymp\delta,\qquad
\|p_t-p_{t'}\|_\infty\le(L^2/\sqrt N)\|p_t-p_{t'}\|,\\
\delta=\|z_t-z_{t'}\|.
\end{gathered} \tag{G1}
$$

For $\delta>0$, the difference $(r_{it}-r_{it'})/\delta$ under the unrestricted Gaussian row law has mean zero and uniformly bounded moments by $|r_{it}-r_{it'}|\le|w_i\cdot(z_t-z_{t'})|$. Its odd part in $w_i$ is $w_i\cdot(z_t-z_{t'})/(2\delta)$, so its second moment is at least $1/4$. Empirical averaging and the bounds on individual rows give the same second-moment lower bound up to $o(1)$ and mean bounded by $N^{-1/4}$ in absolute value. Apply this first to the remaining rows, and include the selected rows by their uniform bounds. Thus $|a_t-a_{t'}|\le N^{-1/4}\delta$, so replacing one denominator by the other costs $O(N^{-1/4}\delta)$ in Euclidean norm. The maximum entry bound follows from the row bounds. The single-direction estimates follow by the same moment argument applied to $Z_+$ and $Z_+^2$, and a union bound over $O(N^{2r})$ pairs suffices throughout. The case $\delta=0$ is immediate. The estimates hold after restriction from unrestricted standard normals since the restriction costs $1+\nu$ in probability ratios.

## 7. An additive scalar before clipping

Put $D_b=2-1/B$ and $\kappa_b(s)=\min(D_b,s_+)$. We first handle any sum of the form

$$
Y_c=\sum_{t\in\mathcal I}c_t\kappa_b(S_t(g)),\qquad
S_t(g)=\sum_i S_{it}(w_i,g_i)
$$

for an index set determined without the selected rows. Assume each summand is odd in $g_i$, bounded on the box, and

$$
\left|S_t(g)-s_t N^{-1/2}\sum_i r_{it}g_i\right|\le\nu \quad(\|g\|_\infty\le 2L).
\tag{G2}
$$

We require only the bound

$$
\|P_oY_c\|_{L^2(g)}\le N^{C_0}J(\mathbf w),\qquad
P_oF(g)=\tfrac{1}{2}(F(g)-F(-g)).
\tag{G3}
$$

For the normalized row $\bar a h_d$ of [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]], where each summand contains the normalization, use all passes. The terms in $S_t$ are the exact printed products. Sign reversal commutes with truncation toward zero, addition on the grid is exact, and (G2) follows from the polynomial rounding bound starting at the printed penultimate vector. Then $Y_c=Y-c_0$ and (G3) is immediate.

The odd part of each summand before weighting is exactly

$$
\tfrac{1}{2}\big(S_t-(S_t-D_b)_++(-S_t-D_b)_+\big).
$$

For $s_t<N^{-2/3}$ neither upper threshold is reached on the box, by (G1) and (G2). Otherwise off slabs of width $\nu$ we may use the two gates

$$
\mathbf{1}_{\{\epsilon(p_t\cdot g-d_{t,\epsilon})>0\}},\qquad
d_{t,\epsilon}=\epsilon D_b/(s_t a_t),\quad \epsilon=\pm1
$$

in the positive parts. Indeed $s_t a_t\gtrsim N^{-2/3}$ and the threshold error in (G2) is $\nu$. We change only the indicator, retaining the exact additive amplitude, for example $S_t-D_b$ on the positive side. Here $L^{-2}\le |d_{t,\epsilon}|\le C N^{2/3}$.

We apply the stability lemma in Appendix A with groups and representatives determined without using the selected rows. Use $p_t^0,d_{t,\epsilon}^0=\epsilon D_b/(s_t a_t^0)$ for the auxiliary parameters. In fact $d_{t,\epsilon}=k_t d_{t,\epsilon}^0$ with $k_t=a_t^0/a_t=1+O_q(L/N)$ and $|k_t-k_{t'}|\le C_q L\delta/N$ by the row bounds and the mean bounds in (G1). The error in the difference of intercepts after factoring out $k_t$ is $O_q(N^{-1/3}L\delta)$. Thus all pair distances in the parameters are comparable by (G1), including for arbitrarily close vectors. Also $\|p_t\|/\|p_t^0\|=1+O_q(L^2/N)$ from the empirical squares, so $|d_{t,\epsilon}|/\|p_t\|$ differs from its auxiliary value by $o(1)$ uniformly. These are the comparison conditions of that lemma.

Extend $P_oY_c$ by zero off the readout box and use the unrestricted standard Gaussian in the lemma with $a=\lceil r\rceil+2,C=4$. The full norm satisfies (G3). The tensor test against $\prod_{i\le q}g_i$ under the restricted readout law equals the full Gaussian test of this extension divided by the Gaussian probability of the box, since $q$ is odd. This denominator is $1-\nu$ and the full fourth norm of the test is $3^{q/4}$. Use the lemma with exponent greater than $P+C_0+q/2+2$. We may now use the approximating full Gaussian test, keeping that denominator, at cost $O(N^{-P}J(\mathbf w))$ after scaling. Its ungated additive term has zero test.

The lemma uses the actual sum of the amplitudes of each group, with a fixed linear extension from the smaller box. Each remaining term is a representative gate times an additive amplitude of norm at most $N^{K}J(\mathbf w)$ for fixed $K$. Because each group is fixed independently of the selected rows and the extension in the lemma is linear and preserves oddness, the amplitude has the form

$$
A_{\mathrm{rem}}(g_{q+1},\ldots,g_N)+\sum_{i\le q} A_i(w_i,g_i),
$$

where $A_{\mathrm{rem}}$ is additive and independent of $\mathbf w$, and $A_i$ is odd in $g_i$. These summands are orthogonal in $g$, hence each has the same norm bound.

Write the representative gate as

$$
\mathbf{1}_{\{\epsilon N^{-1/2}\sum_i r_{it}g_i>D_b/s_t\}},
\qquad u=\epsilon N^{-1/2}\sum_{i\le q}r_{it}g_i .
$$

Integrating the gate over the remaining readout entries gives a smooth function of $u$ with every fixed derivative bounded by a constant. This holds because the remaining Gaussian variance is bounded below by (G1). With the weight $A_{\mathrm{rem}}$ all fixed derivatives are bounded by $C_j\sqrt N\|A_{\mathrm{rem}}\|_2$. To see this, decompose that amplitude into a constant and centred univariate terms. For each term leave its coordinate out of the Gaussian integration until last. The remaining variance is still bounded below since $\max_{i>q}r_{it}\le L$. Use the Gaussian tail derivatives and Cauchy–Schwarz, then sum the norms of the orthogonal terms.

Taylor expand these smooth functions at zero to degree $k$. The error in a single unscaled test is at most

$$
C_{k,q}N^{K+1}J(\mathbf w)(L/\sqrt N)^{k+1}
$$

by Gaussian moments of the selected variables and Cauchy–Schwarz for any factor $A_i$. Choose $k$ fixed large enough to absorb $N^{q/2}$ and $2N^r$ and give total error $O(N^{-P}J(\mathbf w))$. In each monomial the powers of $u$ expand into products over the selected slots, with one possible extra factor $A_i(w_i,g_i)$. After testing against $\prod_{i\le q}g_i$ and integrating, each slot other than that one must contain a positive power of $r_{it}$ or the term vanishes by centring. Every surviving term is a pure tensor supported in those slots on

$$
S=\{w\in\mathcal W:w\cdot z_t>0\}.
$$

This set is disjoint from $-S$. There are at most $C_{k,q}R$ terms. At each fixed $N$ their factors are square integrable, by the bounded boxes, the finite coefficients and the extension rule in Appendix A. Squaring and integrating the pointwise error gives (2) for the normalized row applied in the summands. In particular, with Appendix A this finishes the proof for that order of evaluation.

# APPENDIX A. Stability for additive amplitudes on half-spaces

For this appendix the notation is local. The lemma merges close planes. Near a group of planes we recover the sum of its additive amplitudes using translations of the observation. A single merge at very small distance would give a poor bound on the norm of the resulting gated sum. We control that norm by comparing successive scales.

Write $L=\ln N$, $e=N^{-1/2}\mathbf{1}$, and let $g$ have standard Gaussian measure $\gamma$ in $\mathbb R^N$. Call a function additive if it is a constant plus a sum of univariate functions. Throughout the argument the amplitudes are measurable and bounded on the box $[-2L,2L]^N$, with no common bound required.

## A.1. Stability lemma

Fix $a\ge2$ and $C\ge1$. Consider at most $N^a$ planes with parameters $p_j,d_j$ and

$$
p_j\cdot e=1,\quad \|p_j\|\le C,\quad |d_j|\ge L^{-2},\quad
\|p_j\|_\infty\le L^2/\sqrt N,\quad
\|p_j-p_k\|_\infty\le (L^2/\sqrt N)\|p_j-p_k\|.
$$

Write $u_j=p_j/\|p_j\|$, $b_j=d_j/\|p_j\|$, and $I_j=\mathbf{1}_{\{\mathrm{sgn}(d_j)(p_j\cdot g-d_j)>0\}}$. Thus each gate points away from zero. Suppose $\|H\|_2\le1$ and

$$
H(g)=A_0(g)+\sum_j I_j(g)A_j(g)
$$

on the box off the slabs $|p_j\cdot g-d_j|\le\epsilon$, with $A_j$ additive including $A_0$, and $\epsilon$ smaller than every fixed inverse power of $N$.

Given $P>0$, there is $H^*$ of this same form using a subset of the gates, with each additive amplitude of norm at most $N^K$ for a constant $K=K(P,a,C)$, such that

$$
|\mathbb E[(H-H^*)F]|\le N^{-P}\|F\|_4.
$$

Each new gated amplitude is the sum of the original amplitudes in a group, extended by the linear operation below. The ungated amplitude is the extension of $A_0$. The grouping and choice of gates can be made using auxiliary distances comparable to the Euclidean distances in $(p_j,d_j)$ by fixed positive factors, and auxiliary $|b_j|$ differing from the true ones by $o(1)$ uniformly. Exponents can then also depend on the comparison constants. By scaling, if $\|H\|_2\le M_0$ for $M_0>0$, multiply the bounds on the amplitudes and the error by $M_0$.

### Extension of the amplitudes

For the approximating function extend every univariate summand from $[-L,L]$ by its best affine fit there for one-dimensional standard Gaussian measure. We still use the original summands on $[-2L,2L]$ to make comparisons with $H$. This operation is linear. Every sum $B$ of the extended additive functions decomposes as

$$
B(g)=m+v\cdot g+\sum_i h_i(g_i),
$$

where $h_i$ vanishes outside $[-L,L]$ and has zero constant and linear coefficients for a standard normal. The terms in this display are orthogonal.

## A.2. Groups of planes

Use constants $J=10a+100$, $D_0=10J$, and arbitrary fixed $D>D_0$, $T>0$. At a scale $N^{-D}/2\le\tau\le N^{-D_0}$ take connected components for auxiliary distance at most $\tau$, using ordinary Euclidean distance by default. In the true $(p,d)$ parameters each component $U$ has diameter at most $C_*N^a\tau$, and distance at least $c_*\tau$ to its complement. Here $c_*,C_*$ are fixed positive comparison constants. The intercepts in each component have one sign by the bound away from zero. Fix the representatives by index. Consider any component $U$ whose representative $(p,d)$ has $|b|\le T\sqrt L+1$, where $u=p/\|p\|$ and $b=d/\|p\|$. No upper bound on the other components' thresholds is needed. Using the extensions, put $B=\sum_{j\in U}A_j$, $\lambda=u\cdot v$, $v_\perp=v-\lambda u$. Define

$$
M^2=(m+b\lambda)^2+\tau^2\lambda^2+\|v_\perp\|^2+\sum_i\|h_i\|_2^2.
$$

We prove

$$
M^2\le N^{C_1}\tau^{-1}e^{b^2/2}. \tag{A1}
$$

Here and below the exponents $C_i$ depend only on $a,C,c_*,C_*$. How large $N$ must be may also depend on $D,T$.

## A.3. Observing the sum near a plane

In the slab $|u\cdot g-b|\le\tau$ put $s_j=d_j-p_j\cdot g$ and $w=\tau N^{-J}$. Keep points with $\|g\|_\infty\le L$ and

$$
|s_j-s_k|\ge N^{5-J}\max(\tau,\|p_j-p_k\|),\qquad j\in U,\ k\notin U.
$$

The discarded probability is at most $N^{-20}$ conditional on any $u\cdot g=z$ in the slab, also after fixing any one $g_i=y$ with $|y|\le L$. Indeed $v'=p_j-p_k$ is orthogonal to $e$, so its projection on $u^\perp$ has length at least $\|v'\|/C$. Removing the extra coordinate direction in $u^\perp$ loses at most

$$
\frac{|v'_i|+|u_i|\|v'\|}{\sqrt{1-u_i^2}}=O(L^2/\sqrt N)\|v'\|.
$$

The scalar $v'\cdot g$ has conditional mean $O(L)\|v'\|$. For $\|v'\|\ge\tau/L^2$ the normal density bound therefore gives probability $O(N^{5-J}L^2)$ per pair. Otherwise $|d_j-d_k|\ge c_*\tau/2$, so a violation has Gaussian tail $\exp(-\Omega(L^4))$ or is impossible. The remaining coordinates have bounded variance and means $o(1)$. Take a union bound.

For each kept $g$ the crossings of the planes along $g+t e$ are at $t=s_j$. Those of $U$ lie within $N^{a+1}\tau$ of zero. Cover them by intervals of radius $4w$, round endpoints outwards to the $w$-grid and combine overlapping intervals. Each endpoint of the resulting union is at least $4w$ from all crossings and within $5w$ of some crossing of $U$. The intervals contain no exterior crossing. At each such endpoint freeze the pattern of active sides and define

$$
F_t(x)=A_0(x)+\sum_{j:I_j(g+te)=1}A_j(x)
$$

using the original unextended amplitudes. The sum of $F_{\mathrm{right}}(g)-F_{\mathrm{left}}(g)$ over intervals equals $\mathrm{sgn}(d)B(g)$, since each crossing of $U$ is counted once with the same orientation and $\|g\|_\infty\le L$.

To evaluate $F_t(g)$, first observe $F_t(g+te)=H(g+te)$. The active sides at $g+te$ stay fixed under any perturbation $z'$ perpendicular to $u$ of length at most $N^{a+4}\tau$ followed by changing a single coordinate by at most $w/(2C)$. Indeed the change due to $z'$ for a plane of $U$ is at most $C_*N^a\tau\|z'\|=o(w)$. For an exterior plane $k$, compare to the crossing $j$ within $5w$ of $t$ and use

$$
|p_k\cdot z'|\le(\|p_k-p_j\|+C_*N^a\tau)\|z'\|.
$$

This is $o(N^{5-J}\max(\tau,\|p_k-p_j\|))$ because $\tau\le N^{-10J}$. The subsequent coordinate change costs at most $w/2$. All these points stay inside the larger box and outside every exceptional slab, since $\epsilon=o(w)$.

For coordinate $i$ choose $i'\ne i$ with $|u_{i'}|\ge1/(2\sqrt N)$, possible by the entry bound on $u$. Let $E_i$ denote a coordinate vector. Divide $-t/\sqrt N$ into $n=\lceil N^{a+J+5}\rceil$ equal steps $\Delta$. For $0\le l<n$ use the two points

$$
g+te+l\Delta(E_i-(u_i/u_{i'})E_{i'}),\qquad
g+te+l\Delta(E_i-(u_i/u_{i'})E_{i'})+\Delta E_i.
$$

The first displacement from $g+te$ lies in $u^\perp$ and has length at most $|t|(1+2L^2)/\sqrt N$. Also $|\Delta|\le w/(2C)$. Thus the difference of $H$ at the two points is the increment of the $i$th summand of $F_t$ alone. Summing these increments over $l$ and $i$ recovers $F_t(g)-F_t(g+te)$. All the translations used, including all possible grid endpoints, come from a fixed set of at most $N^{C_2}$ vectors, each of length at most $N^{a+5}\tau$. Indeed there are $O(N^{a+1}\tau/w)$ grid endpoints to consider. For a translation by $v'$ the Gaussian density ratio on the kept box is at most $\exp(L\sqrt N\|v'\|+\|v'\|^2/2)\le2$. Pointwise we have used at most polynomially many signed evaluations of $H$ at such translations. Apply Cauchy–Schwarz and integrate, bounding each translated square by $2\|H\|_2^2$. Thus

$$
\int_{\mathrm{kept}} |B|^2\,d\gamma\le N^{C_3}. \tag{A2}
$$

## A.4. Additive functions on a slab

Conditional on $u\cdot g=z$, each marginal is $\mathcal N(zu_i,1-u_i^2)$. On $[-L,L]$ its density divided by the standard density is $1+zu_i y+O(L^{10}/N)$ for $|z|\le L$. Thus the sum of the absolute conditional means of $h_i$ is at most $O(L^{10}/\sqrt N)(\sum_i\|h_i\|_2^2)^{1/2}$. Their conditional linear Hermite coefficients have Euclidean norm at most $O(L^{10}/\sqrt N)(\sum_i\|h_i\|_2^2)^{1/2}$. The Gram matrix of the standardised coordinates has operator norm at most two since it is the diagonally rescaled projection onto $u^\perp$. Its off-diagonals are $O(L^4/N)$. For each Hermite degree at least two the corresponding Gram matrix takes that entrywise power by the Gaussian Hermite formula ([[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|Corollary A.3 of the ARC paper]]). It has diagonal one and off-diagonal row sums in absolute value $O(L^8/N)$. It follows that the sum of degrees at least two has conditional squared norm $(1+o(1))\sum_i\|h_i\|_2^2$. Indeed the marginal density estimate preserves the individual second moments to relative $o(1)$, the degrees zero and one cost $o(\sum_i\|h_i\|_2^2)$, and the row sums bound all cross terms in the higher degrees. The affine part has conditional mean $m+\lambda z$ and variance $\|v_\perp\|^2$. The conditional second moment of $B$ is consequently comparable to

$$
(m+\lambda z)^2+\|v_\perp\|^2+\sum_i\|h_i\|_2^2. \tag{A3}
$$

In the slab, discarding the bad points changes this by at most $o(1)$ times the same quantity. Use Cauchy–Schwarz for the affine part and the conditional one-coordinate bound times $N\sum_i h_i^2$ for the rest. Integrate in $z$ on the slab with density comparable to $e^{-b^2/2}$. Since

$$
\frac{1}{2\tau}\int_{b-\tau}^{b+\tau}(m+\lambda z)^2\,dz
=(m+\lambda b)^2+\tau^2\lambda^2/3,
$$

the kept integral is at least $c\tau e^{-b^2/2}M^2$. This proves (A1) from (A2).

## A.5. Replacing groups by representatives

For each group, (A1) bounds $\|B\|_2$ by a polynomial with exponent allowed to depend on $D,T$. By (A3) and (A1) the gated sum $I_{\mathrm{rep}}B$ has norm at most $N^{C_4}\tau^{-3/2}$, since the gate uses the outer tail $|z|\ge |b|$. For $|z|>L$ the contribution is smaller than every inverse power. For the affine part use Gaussian fourth moments and for $h_i$ condition on $g_i$ in its support. The same negligible bound holds on $\|g\|_\infty>L$ by independence and the support of $h_i$.

If $I'$ is the gate of a representative at scale $2\tau$ in the parent group, on $\|g\|_\infty\le L$ the difference $I_{\mathrm{rep}}-I'$ is supported on $|z-b|\le N^{a+3}\tau$. Formula (A3) there is at most $N^{2a+8}M^2$. The band has probability at most $C N^{a+3}\tau e^{-b^2/2}$, so both $\tau^{-1}$ and $e^{b^2/2}$ in (A1) cancel. Therefore

$$
\|(I_{\mathrm{rep}}-I')B\|_2\le N^{C_5},
$$

independently of the fine scale exponent $D$ and cutoff $T$.

Begin at scale $N^{-D_0}$ and retain groups having a member with auxiliary $|b_j|\le T\sqrt L$. All members then have true $|b_j|\le T\sqrt L+1$ by the diameter bound and $1\le\|p_j\|\le C$. Every omitted member has true $|b_j|> T\sqrt L-1$. Replace each retained group by its representative gate times the sum of its amplitudes. Refine these groups by halving the scale down to $[N^{-D}/2,N^{-D}]$. The preceding difference bound and the triangle inequality show the fine gated sum has norm at most $N^{C_6}$ independently of $D,T$. Indeed the coarse norm has that property and there are at most $N^a$ groups per level and $O_D(\ln N)$ levels. The components at any finer level are nested inside those at the previous level because the auxiliary distances are fixed.

On the box $\|g\|_\infty\le L$ we have exact agreement between $H$ and this sum plus the extended $A_0$ except on the original slabs, the omitted tails, and the bands of width $N^{a+3-D}$ around fine representatives. The probability of this exceptional set including the box complement can be made $\le N^{-Q}$ for arbitrary fixed $Q$ by first choosing $D,T$ sufficiently large. The same holds conditional on any one coordinate inside $[-L,L]$, since every $u_j$ has entries at most $L^2/\sqrt N$. For the extended $A_0$ its affine part contributes at most $O(N^{-Q/2})\|A_0\|_2^2$ to the second moment on that set by Gaussian fourth moments. Its nonlinear part contributes at most $N^{1-Q}\sum_i\|h_i\|_2^2$ by the conditional estimate. Thus the exceptional set carries $o(1)\|A_0\|_2^2$ for $Q>2$. On the complement $A_0$ equals $H$ minus the fine gated sum, so $\|A_0\|_2\le N^{C_6+1}$. The resulting $H^*$ has norm at most $N^{C_6+2}$, and its difference from $H$ is supported on the exceptional set. Hölder's inequality gives the lemma with $Q>4(P+C_6+3)$.

# APPENDIX B. Normalizing after summation

We now verify the pass property (2) when a normalized matrix product first adds the rounded products and then scales and rounds. Unbounded coefficients make the location of the last rounding significant. Write $y/B$ for a prescribed penultimate vector as in Section 6.

Conditionally on the final hidden activations, the output in grid units is a staircase on a sum of independent integer variables. We will bound the total scaled coefficient of each distinct array of final activations. At a jump, a finite difference detects the parity of the change caused by replacing that array. Fourier estimates suppress arrays differing at many coordinates. For arrays differing at few coordinates we separate the resulting products of parity functions. Finally we apply this coefficient bound only to bounded rounding remainders and to small outputs. Section 7 treats the remaining additive scalars.

Use $B,L,G,Q$ from Section 1. Write $[v]_0$ for truncation to an integer toward zero and define

$$
X_h(G)=[hQ(G)]_0\qquad (h\in\mathbb Z).
$$

Let $|\alpha-N^{-1/2}|\le1/B$, $M=\lceil1/\alpha\rceil$. For a list of at most $N^r$ integer vectors $y$ of length $N$ with $\max_j|y_j|\le B L^c$, and a row $w$ of independent copies of $G$, put

$$
H_y(w)=\max\left(0,\left\lfloor\alpha\sum_j X_{y_j}(w_j)\right\rfloor\right),\qquad p_y=\Pr(H_y(w)>0).
$$

For $N$ rows let $H_i=H_y(w_i)$, called the labels of the array $H$. The activation of the last ReLU is $H_i/B$. For any array $H$ define

$$
Z_H=\sum_{i=1}^N X_{H_i}(g_i),\qquad
\sigma(H)^2=\sum_{i=1}^N\operatorname{Var} X_{H_i}(G),\qquad
F(n)=\min(2B-1,\max(0,\lfloor\alpha n\rfloor)).
$$

The pass output is $F(Z_H)/B$. Indeed products are truncated individually to grid units, grid sums are exact, and the positive part makes $\lfloor\cdot\rfloor$ correct also for negative totals. Here $\alpha$ may be $1/\sqrt N$ or its grid approximation. For this appendix let $A_*=40$ and call $y$ and its label array frequent when $p_y\ge L^{-A_*}$, infrequent otherwise.

## B.1. Typical integer activations

Fix any constant integer $q$. With probability $1-\nu$ over the last $N-q$ independent rows, the following assertions hold for all choices of the first $q$ rows in a common symmetric set $\mathcal W$ of row probability $1-\nu$. That set depends only on the prescribed list and $N$. Constants in powers of $L$ may depend on $c,r,q$.

**1. Sizes.** We have $\max_i H_i\le B L^{c'}$. If $y$ is infrequent then $\#\{H_i>0\}\le2N/L^{A_*}$ and $\max_i H_i\le C L$. If $y$ is frequent then $\#\{H_i>0\}\ge N/(2L^{A_*})$,

$$
\sigma(H)\ge c_1\sqrt{N/L^{A_*}},\qquad
\max_i H_i\le L^{A_*+3}\sigma(H)/\sqrt N .
$$

If $\|y\|>N^6$ then it is frequent and $\sigma(H)>N^5$. If $\|y\|\le N^6$ then $\sigma(H)\le N^7$.

**2. Separation.** The positive support of each frequent array has at least $N^{1/3}$ indices outside that of each infrequent one. For distinct frequent vectors with at least one norm at most $N^6$, the arrays differ on at least $N^{1/3}$ indices.

**3. Close arrays and nonresonance.** Any two arrays differing at fewer than $N^{1/3}$ indices have entrywise differences bounded by $L^{c'}$. At any one site and for any two labels $h,h'$ there,

$$
|mh+nh'-lB|> B^{1/2}
$$

for nonzero integers $l$ and integers $m,n$ of magnitude at most $e^{L\ln L}$.

### Sizes and arithmetic properties

For $m\ne0$, $X_m$ is symmetric, has variance comparable to $m^2$ and is subgaussian with scale $C|m|$. For the lower bound use $|G|\ge 2$, and for the upper bounds use $|X_m|\le |m|(|G|+1/B)$ and symmetry. The same upper bounds hold for sums with Euclidean scale by independence. Write $s=\|y\|$. The event giving a positive label has unscaled sum at least $M$. Thus frequency implies $s\gtrsim\sqrt{N/\ln L}$. For $s\ge C_0\sqrt N$ with $C_0$ large, the second and fourth moments and symmetry give $H_y\ge c_2 s/\sqrt N$ with probability bounded below. For every row in a set of probability $1-\nu$ we have $H_y\le C L s/\sqrt N$ for every $y$ by the subgaussian bound. Binomial concentration on the last $N-q$ rows gives the indicated count bounds, leaving slack for $q$ rows. For $s\ge C_0\sqrt N$ a fixed fraction of the labels are at least $c_2s/\sqrt N$, so $\sigma\gtrsim s$. For smaller $s$ and a frequent vector the count alone gives $\sigma\gtrsim\sqrt{N/L^{A_*}}$, while every label is at most $C L$. In both cases this gives the claimed upper bound for $\max_i H_i/\sigma$, and the upper estimate $\sigma\lesssim Ls$ gives the polynomial upper bound when $s\le N^6$. For an infrequent vector the bound on $H_y$ uses $s<C_0\sqrt N$.

On a common symmetric set of row probability $1-\nu$,

$$
|H_y(w)-(\alpha w\cdot y)_+|\le L^{c+3}.
$$

Indeed the errors inside the sum are independent, centred and bounded by $1+L^c$. Apply the bounded-summand exponential bound and include the unit truncation error. If $\alpha\|y-y'\|>L^{c+5}$, two corresponding Gaussian positive parts differ by more than $2L^{c+3}$ with probability bounded below. The difference at $w$ minus that at $-w$ equals $\alpha w\cdot(y-y')$, and truncating the Gaussian law costs $\nu$. Thus many rows differ. Otherwise the maximum label difference is at most $L^{c+7}$ by Gaussian tails on the common set. For nonresonance, split according to the four possible sign patterns of the two linear forms. For each pattern the combination $mh+nh'$ agrees up to $o(B^{1/2})$ on the common set with a fixed linear form, since $e^{L\ln L}L^{c+3}=o(B^{1/2})$. Drop the sign restrictions before estimating the probability for that linear form under the full Gaussian law. A centred normal of arbitrary variance has probability $O(B^{-1/2})$ of lying within $2B^{1/2}$ of $lB$, $l\ne0$, by maximizing its density there. Include the degenerate case directly. Only $e^{O(L\ln L)}$ choices of integers can occur by the label bounds. A union bound proves assertion 3. In these arguments require the one-row bounds at both $w$ and $-w$ to obtain $\mathcal W$.

### A lower bound for integer masses

Fix any $c_3,C_3>0$. Let $(m_j)$ be a vector of at most $N$ integers of norm $s$ between $c_3\sqrt{N/\ln L}$ and $N^{10}$. For independent $G_j$ of law $G$ write $S=\sum_j X_{m_j}(G_j)$. Uniformly for integers $|k|\le C_3(s+\sqrt N)$,

$$
\Pr(S=k)\ge L^{-C_4}/s. \tag{B1}
$$

We can replace $Q(G)$ by an ordinary standard normal here at total variation cost $\nu$ for the integer outputs. Moving an argument by $1/B$ crosses a boundary of $[m_j\,\cdot\,]_0$ on $[-2L,2L]$ only with probability $O((1+L|m_j|)/B)$. The tails also cost $\nu$. For a positive integer $m$, $[mZ]_0$ for standard normal $Z$ has a symmetric unimodal mass function, and so does its negative. Convolution preserves this because such mass functions are mixtures of uniform laws on centred integer intervals, and the convolution of two such uniform laws is symmetric unimodal.

Shift the Gaussian vector by $t(m_j)_j/s$ with $t=C_5\sqrt{\ln L}$. For $m\ge1$ the shifted mean of $[m(Z+v)]_0$ has derivative $\sum_{l\in\mathbb Z\setminus\{0\}}\phi(l/m-v)$ between $c_4m$ and $C_4' m$ uniformly in $v$. For the lower bound use the grid points at distance at most two, and for the upper bound sum Gaussian tails in unit intervals. Under any shift its variance is at most $C m^2$ since the truncation error is bounded by one. By oddness the same calculation handles negative coefficients with their negative shifts. Thus the shifted sum has mean between $c_4 t s$ and $C_4't s$ and variance $O(s^2)$. For large $C_5$ it lies with probability at least $1/2$ between $C_3(s+\sqrt N)$ and $C_6ts$. The shift likelihood ratio has squared norm $e^{t^2}$, so Cauchy–Schwarz gives unshifted mass at least $e^{-t^2}/4$ there. By unimodality each allowed integer $k$ has mass at least this quantity divided by $1+C_6 t s$, giving (B1). In particular $s\ge\sqrt N$ implies $p_y$ is bounded below by a positive constant. In this last assertion use the same shift with $t$ a large constant for $s\le N^{10}$, and the moment bound above for larger $s$.

### Separation of arrays

Suppose two distinct integer vectors $y,y'$ have norms between $c_3\sqrt{N/\ln L}$ and $N^{10}$. We show the one-row label disagreement probability is at least $L^{-C_7}/\sqrt N$. If both norms are at most $\sqrt N$, the same lower bound holds for their positive indicators. Work with continuous normals as in (B1). In this paragraph use $s=\|y\|$ and allow interchange of the two vectors.

First suppose a differing coordinate $j$ has $m=|y_j|\ge |y'_j|=m'$ and $\|y_{-j}\|\ge\delta s$, where $\delta>0$ is a sufficiently small absolute constant. Let $t=\mathrm{sgn}(y_j)w_j$. At $t=k/m$ for $k=m,\ldots,2m-1$ the first label jumps up if its remaining sum is

$$
\lceil l/\alpha\rceil-k,\qquad 1\le l\le\max(1,\lfloor s/\sqrt N\rfloor).
$$

These values are distinct and of size $O(s+\sqrt N)$. Apply (B1) to the remaining vector with lower constant $\delta c_3$ and an enlarged upper window constant. The jump probability is at least $L^{-C_8}/\sqrt N$ by summing the masses at these levels. For the positive indicator use just $l=1$ when $s\le\sqrt N$. If $0<m'<m$ and the signs agree, a fixed fraction of these $k$ have fractional part of $km'/m$ in $[1/4,3/4]$. Indeed those parts are uniform on a cyclic grid of size at least two. On the intervals of radius $1/(8m)$ around the corresponding points the other label stays constant. When $m'=0$ it is constant everywhere, and with opposite signs it is nonincreasing. Whenever the first label jumps, the two differ on at least one half of the interval up to endpoints. The intervals are disjoint, and each half has normal mass comparable to $1/m$ independently of the remaining sum. This proves the bound in this case.

Otherwise each differing coordinate is dominant in a vector with maximal magnitude there, where dominant means the complementary norm is less than $\delta$ times the norm. There are at most two such coordinates. If there are two, they are dominant in different vectors. Take these coordinates of the Gaussian row, with their respective dominant signs, in $[t,2t]$ and $[-2t,-t]$ for $t=C_9\sqrt{\ln L}$. For small $\delta$ each dominant contribution exceeds the cross contribution in magnitude by at least half $t$ times its vector norm, for large $N$. The other terms have standard deviations at most $C\delta$ times their vector norms. With conditional probability bounded below the first sum is above $M$ and the second below $M$, costing overall at most a power of $L$ in probability.

With one differing coordinate take $m\ge m'$ as before. The sum $S$ over the other coordinates is common and satisfies $|S|\le m/8$ with probability bounded below by the variance bound and small $\delta$. If $m\ge4M$ there are $\gtrsim m/\sqrt N$ positive levels $l$ with $(\lceil l/\alpha\rceil-S)/m\in[1,2]$. For $m<4M$ use level one, with this ratio in $[1/8,C_{10}\sqrt{\ln L}]$. On an interval of length $1/(16m)$ immediately to the right of each ratio the larger slope crosses its level and the other has not reached it. This follows from $m-m'\ge1$ for equal signs, and directly for opposite signs. These disjoint intervals give the bound, also for the positive indicator when both norms are at most $\sqrt N$.

This proves separation for the indicated norms. For a frequent vector with $s\le N^6$ against one of norm above $N^{10}$, the size bounds give many differing rows directly. For a frequent and an infrequent vector, if the latter has at most half the positive probability of the former then the one-sided difference is already at least $L^{-A_*}/2$. Otherwise both probabilities are in $[L^{-A_*}/2,2L^{-A_*}]$, so both norms lie between $c_3\sqrt{N/\ln L}$ and $\sqrt N$. At least half the indicator disagreement is in the required direction since the frequent probability is larger. Finally use binomial concentration on the last $N-q$ rows and a union bound over all pairs. This proves assertion 2.

## B.2. Fourier and lattice estimates

All constants are uniform over the typical arrays. Write $e(t)=\exp(2\pi i t)$ and use frequencies in $[-1/2,1/2]$. For any $0\le k<2B$, the event $Q(G)=k/B$ has probability at least $c/B$.

### Single-coordinate estimates

For a positive label $h$, a different label $h'\ge0$ at the same coordinate, $|t|\ge1/3$ and arbitrary $s$ we have an absolute $c>0$ with

$$
|\mathbb E e(tX_h+sX_{h'})|\le1-c. \tag{C1}
$$

For all $t$ and $h>0$ we have

$$
1-|\mathbb E e(tX_h)|\ge c t^2. \tag{C2}
$$

Indeed $h$ is nonzero modulo $B$ and $h'$ is neither $h$ nor $-h$ modulo $B$ by the nonresonance in Section B.1. For $h'=0$ only the first fact is needed. Since $B$ is a power of two choose $0<m<B$ with $mh/B$ a half-integer. For uniform integers $0\le k<B$, the increment from $k/B$ to $(k+m)/B$ in $X_h$ is a constant plus $A(k)=\mathbf{1}_{\{\{kh/B\}\ge1/2\}}$, where braces mean fractional part. The increment for $h'$ is a constant plus an analogous indicator $A'(k)$ of a final interval of fractional parts, possibly empty.

If $|\mathbb E e(tX_h+sX_{h'})|=1-\delta$, the phase has squared distance $2\delta$ in expectation from a constant of modulus one. By the mass bound, on the uniform $k$ grid its values at both arguments have squared distance $O(\delta)$ from that constant. Taking the quotient shows that $e(tA(k))$ is within $O(\sqrt\delta)$ in root mean square of a constant of modulus one times $e(-sA'(k))$.

At discrete frequency $h$ on this grid the normalized Fourier coefficient of $A$ has magnitude $1/(D\sin(\pi/D))\ge 1/\pi$ with $D=B/\gcd(h,B)$, by summing a geometric series on the cyclic group of order $D$. For $A'$ the coefficient vanishes unless $h\equiv l h'\pmod B$. If it does not vanish and $D'=B/\gcd(h',B)$, the least absolute residue of $l$ modulo $D'$ has magnitude at least two, so the coefficient has magnitude at most $1/(D'|\sin(\pi l/D')|)\le1/4$. Since $e(tA)=1+(e(t)-1)A$, the two phases have coefficient magnitudes respectively at least $\sqrt3/\pi$ and at most $1/2$ when $|t|\ge1/3$. Their difference is at least $\sqrt3/\pi-1/2>0$, proving (C1). Taking $s=0$ gives (C2) by the same argument since $|e(t)-1|\ge4|t|$.

### Separating parity functions at a site

Fix a label $h$ and any set of labels $l$ from the same coordinate with $|l-h|\le L^{c'}$, where $c'$ is from Section B.1. Set

$$
v_l(G)=(-1)^{X_l(G)-X_h(G)}.
$$

Here $v_h=1$. There is a function $b_*(G)$ with $\mathbb E b_*=0$, $\|b_*\|_2\le C$ and

$$
\langle 1+b_*,v_l\rangle=0,\quad
|\langle1,v_l\rangle|\le \rho<1\qquad(l\ne h). \tag{C3}
$$

The constants are uniform. It suffices to find a bounded-norm dual to the reference square wave among the waves $f_l=(-1)^{X_l}$, since multiplication by $f_h$ is an isometry. More explicitly, if $\langle b,f_l\rangle=\mathbf{1}_{l=h}$, set $1+b_*=bf_h$. Then $1\le\|b\|_2\sqrt{1-\langle1,v_l\rangle^2}$ for $l\ne h$, by projecting $1$ off the line of $v_l$.

Work first on the uniform grid $k/B$, $0\le k<2B$. Any dual there transfers at constant norm cost by the density bound, using its values times the ratio of uniform to actual mass on that grid and zero elsewhere. If $h\le N^2$, all labels are at most $2N^2$. For $l>0$ the limiting functions on $[0,2]$ are $\mathrm{sgn}(\sin(\pi l x))$, with $f_0=1$. In the uniform probability inner product, the sine at frequency $n$ has inner product $2/(\pi j)$ with this wave for $n=lj$ and $j$ odd positive, and zero otherwise. Thus the dual to $h>0$ is

$$
\frac{\pi}{2}\sum_{\substack{d\mid h\\d\text{ odd}}}\frac{\mu(d)}{d}\sin(\pi(h/d)x)
$$

with the integer Möbius function $\mu$. The inner product with $f_l$ is zero unless $h/l$ is an odd integer, in which case it is $(l/h)\sum_{d\mid(h/l)}\mu(d)=\mathbf{1}_{l=h}$. The squared norm is uniformly bounded by summability of $d^{-2}$. For zero use the constant. Sampling these duals on the grid changes norms and inner products by $\nu$, by piecewise integration on polynomially many intervals with polynomial derivative and size bounds. Inverting the resulting matrix, which differs from the identity by $\nu$ in maximum row sum, gives exact bounded-norm duals.

If $h>N^2$, use the grid harmonic at each positive label $l$ as a test. The wave $f_l$ is $1$ on the first half and $-1$ on the second half of the cyclic fractional-part grid of $kl/(2B)$. The period of that grid is even by nonresonance. At its own frequency the wave has Fourier coefficient of magnitude at least $2/\pi$. At another label $l'$ the coefficient is zero unless $l'\equiv m l\pmod{2B}$, and then is bounded by $1/|m|$ for the least absolute residue $m$, by the same geometric sum. No such congruence holds for $|m|\le L^{2c'+10}$. A nonzero multiple of $2B$ is excluded by nonresonance and the equality $l'=m l$ is impossible for distinct labels so close to $h$. The matrix after diagonal normalization is within $o(1)$ of the identity in maximum row sum. Invert as before and take real parts. This proves (C3).

### Lattice densities

For a frequent array $H$ write $Z_H=\sum_i X_{H_i}(g_i)$ with independent $G$-distributed coordinates $g_i$, and write $\sigma=\sigma(H)$. Remove any set $S$ of at most $L^{C_*}$ coordinates, keeping the normalization $\sigma$, where $C_*$ is any fixed constant. For $\varphi_i(t)=\mathbb E e(t X_{H_i})$ we have

$$
\prod_{i\notin S}|\varphi_i(t)|
\le \exp\{-c_1\min(\sigma^2 t^2,N/L^{C_1})\}. \tag{C4}
$$

Indeed for $|t|\le L^{-c'-4}$ each positive label $h$ satisfies

$$
|\mathbb E e(tX_h)|\le\exp(-c_2\min(t^2 h^2,1)).
$$

For small $|t|h$ write $1-|\mathbb E e(tX_h)|^2=\mathbb E[1-\cos(2\pi t(X_h-X_h'))]$ with an independent copy and use the second and fourth moment bounds. Otherwise comparison to $e^{-2\pi^2t^2 h^2}$ costs $O(|t|(1+h/B))+\nu=o(1)$, by the deterministic rounding bound and the Gaussian tails. Now $\sum_{i\notin S}H_i^2\asymp \sigma^2$, $\max_i H_i\le L^{A_*+3}\sigma/\sqrt N$ by Section B.1, so

$$
\sum_{i\notin S}\min(t^2H_i^2,1)
\ \ge\ \frac{t^2\sum_{i\notin S}H_i^2}{1+t^2\max_i H_i^2}
\ \gtrsim\ \min(t^2\sigma^2,N/L^{2A_*+6}).
$$

This gives (C4) at these frequencies. For other $t$ use (C2) and the number of positive entries.

Write

$$
f_S(x)=\int_{-\sigma/2}^{\sigma/2} e(-ux)\prod_{i\notin S}\varphi_i(u/\sigma)\,du.
$$

The mass at any integer $n$ of the sum with $S$ removed is $f_S(n/\sigma)/\sigma$ by Fourier inversion on the integers. For every fixed derivative order $j$,

$$
\sup_x |f_S^{(j)}(x)-\phi^{(j)}(x)|=O(N^{-1/4}). \tag{C5}
$$

Here $\phi$ is the standard normal density. For $|u|\le L$ use Taylor's formula in the product logarithm. Removing $S$ changes the normalized variance by at most $L^{O(1)}/N$, and the sum of normalized third absolute moments is at most $L^{O(1)}/\sqrt N$. Thus the logarithm is $-2\pi^2u^2+O(L^{O(1)}N^{-1/2})$. The rest of the integral, even with the $|u|^j$ factor, costs

$$
O_j\left(\int_L^\infty u^j e^{-c_1u^2}\,du+\sigma^{j+1}e^{-c_1 N/L^{C_1}}\right)=\nu
$$

by (C4) and $\sigma\le B\sqrt N L^{c'+1}$. This proves (C5).

Put $p_H^*=\exp(-M^2/(2\sigma^2))$. We need the relative estimates

$$
\Pr(Z_H=M+m)=\frac{p_H^*}{\sqrt{2\pi}\sigma}(1+O(N^{-1/4})),\quad |m|\le L^{O(1)},\qquad
\Pr(Z_H\ge M)\le 2p_H^*. \tag{C6}
$$

For $\lambda=M/\sigma^2$ the maximum of $|\lambda X_{H_i}|$ is $O(L^{O(1)}/\sqrt N)$ because $M/\sigma\le L^{O(1)}$. The log moment generating function $K(\lambda)$ of $Z_H$ obeys

$$
K(\lambda)=\lambda^2\sigma^2/2+O(L^{O(1)}/\sqrt N),\quad
K'(\lambda)=M+O(\sigma L^{O(1)}/\sqrt N),\quad
K''(\lambda)=\sigma^2(1+O(L^{O(1)}/\sqrt N)).
$$

These follow by Taylor's formula for the individual logarithms since the third derivatives on $[0,\lambda]$ are $O(H_i^3)$ by bounded tilt and the third absolute moment. Markov's inequality gives the tail bound since $e^{K(\lambda)-\lambda M}=p_H^*(1+o(1))$. Under the exponential tilt by $\lambda$, (C4) holds with possibly smaller $c_1$ since each $1-|\varphi_i|^2$ is the two-copy expectation of a nonnegative $1-\cos$ and each individual likelihood ratio is bounded below. The proof of (C5) for the centred tilted sum now gives mass $(1+O(N^{-1/4}))/(\sqrt{2\pi}\sigma)$ at $M+m$. Multiply by $e^{K(\lambda)-\lambda(M+m)}=p_H^*(1+O(N^{-1/4}))$ to obtain (C6).

### Averaging jumps

When $\sigma>N^5$, for every fixed $P>0$ choose real weights $a_v$ on the jumps

$$
v=\lceil j/\alpha\rceil,\qquad 1\le j\le 2B-1,
$$

with $\max|a_v|\le\sqrt N L^{O(1)}$, $\sum |a_v|\le\sigma L^{O(1)}$, such that for all $S$ as above and integers $|n|\le\sigma L^{O(1)}/\sqrt N$,

$$
\sum_v a_v \Pr\left(\sum_{i\notin S} X_{H_i}(g_i)=v-n\right)=1+O(N^{-P}). \tag{C7}
$$

All powers of $L$ in the allowed sets and shifts may be fixed arbitrarily before this construction.

Take $K>8P+20$. First impose

$$
\sigma^{-1}\sum_v a_v f_\varnothing^{(j)}(v/\sigma)=\mathbf{1}_{j=0}\qquad(0\le j\le K).
$$

Let $\epsilon=L^{-c'-5}$. The jump grid in standardized units covers $[\epsilon/4,\epsilon/2]$ with spacings comparable to $\sqrt N/\sigma$. Choose $K+1$ equally spaced interior points with spacing comparable to $\epsilon$, and around each use the jumps in an interval of length $\epsilon^{K^2+10}$. The matrix of the derivatives of $\phi$ at the points has determinant of magnitude at least $c_K\epsilon^{K(K+1)/2}$ by the Hermite formula and the Vandermonde determinant. Replacing the columns by the averages of the corresponding derivatives of $f_\varnothing$ over these intervals changes each entry by $O_K(N^{-1/4}+\epsilon^{K^2+10})$ by (C5). Thus the inverse costs at most a fixed power of $L$. Using constant weights on each group gives the claimed bounds since each group has $\gtrsim_K\epsilon^{K^2+10}\sigma/\sqrt N$ members.

For the low frequencies in the Fourier integral for (C7) the multiplier relative to the full unshifted density at $v/\sigma$ is

$$
e(un/\sigma)\prod_{i\in S}\varphi_i(u/\sigma)^{-1}.
$$

On the complex disk $|u|\le N^{1/4}$ this is analytic and bounded by two for large $N$, since all omitted normalized variables and the shift are bounded by $L^{O(1)}/\sqrt N$. On $|u|\le L$ its degree-$K$ Taylor polynomial has remainder $O((L/N^{1/4})^{K+1})$ by the Cauchy estimate. For larger $|u|$ use (C4) separately for the density with omissions and the full density times the polynomial. The constant Taylor coefficient is one. After extending the Taylor polynomial integration to the full interval, each nonconstant power $u^j$ gives $(-2\pi i)^{-j} f_\varnothing^{(j)}(v/\sigma)$ and so cancels in the weighted sum. The weight sum bound proves (C7).

## B.3. Recovering the scaled coefficients

Fix typical integer label arrays as in Section B.1. All norms and expectations in this section are over the independent readout entries with law $G$. Recall $p_H^*=\exp(-M^2/(2\sigma(H)^2))$. Write the prediction as

$$
Y=c_0+\sum_{H\text{ frequent}} d_H F(Z_H)+Y_{\mathrm{rare}}.
$$

Combine terms giving the same full array. Each distinct frequent array occurs once, with $d_H=B^{-1}\sum_{t:H^t=H}c_t$. The remaining sum uses the infrequent arrays. Take the maximum over an empty set of frequent arrays to be zero in the bounds below.

**Lemma.** For constants depending only on the fixed parameters,

$$
\max_{H\text{ frequent}} |d_H|\sqrt{p_H^*}\le N^{C_0}\|Y\|_2. \tag{D1}
$$

Moreover $|c_0|\le B N^{C_1}\|Y\|_2$. The rare sum has norm at most $N^{C_1}\|Y\|_2$ and is supported on an event of probability at most $\exp(-L^{30})$. For a frequent array with $\sigma\le N^7$, the norm of $d_H F(Z_H)$ is at most $N^{C_1}\|Y\|_2$ and its probability of being nonzero is at most $2p_H^*$.

### A test at the jumps

Set $D=\lceil L^{100}\rceil$ and $T=\lceil L^{200+2c'}\rceil$, where $c'$ in Section B.1 can be enlarged to exceed one. Call an array near $H$ if it differs from $H$ at no more than $D$ coordinates. Then for every near array $H'$,

$$
D_{H'}=Z_{H'}-Z_H,\qquad |D_{H'}|\le D(2L^{c'+1}+2)<T/2.
$$

This uses the entrywise difference bound of Section B.1 and the support of $g_i$. Write $\chi_{H'}=(-1)^{D_{H'}}$.

Let $\eta$ be the convolution of the indicator of the integers $[-2T,2T]$ with the probability mass function of $\operatorname{Bin}(T,1/2)$. Define

$$
w(n)=(-1)^n\eta(n),\qquad W(n)=w(n)-w(n+1).
$$

The function $\eta$ equals one for $|n|\le T$, and $W$ has support in $[-2T-1,3T]$. Its Fourier transform on $[-1/2,1/2]$ has magnitude at most $C T|\sin(\pi t)|^T$, since multiplication by $(-1)^n$ translates the binomial factor $|\cos(\pi t)|^T$ by $1/2$. Telescoping gives

$$
\sum_{m\ge -D_{H'}} W(m)=\chi_{H'}. \tag{D2}
$$

For a frequent reference array $H$ put $\sigma=\sigma(H)$. If $\sigma\le N^5$ use $\Psi=W(Z_H-M)$. In this case no other distinct frequent array is near $H$, by assertions 1 and 2 of Section B.1. For $\sigma>N^5$ take

$$
\Psi=\sum_v a_v W(Z_H-v)
$$

with the jump weights of (C7). Their desired accuracy exponent will be fixed below. Jump supports do not overlap since $1/\alpha\sim\sqrt N$.

We allow multiplying $\Psi$ by a real function $U$ of at most $C_2\ln N$ coordinates with $\|U\|_2\le N^{C_3}$ in the large case. The constants $C_2,C_3$ can be fixed arbitrarily. In the small case always take $U=1$. Below an error bounded by $\exp(-L^{80})$ is denoted by $\omega$.

### Removing unrelated arrays

For any frequent $H'$ outside the neighbourhood,

$$
|\mathbb E[U\Psi F(Z_{H'})]|\le\omega. \tag{D3}
$$

To see this, use Fourier inversion for $W$ and for $F$ cut to the possible integer range, whose length is at most $B N^{O(1)}$. All factors except characteristic products and the decay of the filter cost at most $\exp(O(L^2))$, by the weight bounds, $F\le2B$, and $\|U\|_1\le N^{C_3}$. The portion $|t|\le1/3$ of the reference frequency contributes at most $\exp(O(L^2))(\sqrt3/2)^T$. For $|t|\ge1/3$ omit the coordinates on which $U$ depends and use independence. At each site with $H_i>0$ and $H'_i\ne H_i$ the joint characteristic function has a constant gap by (C1). For a second frequency $|s|\ge1/12$ the same holds on sites where only $H'_i$ is positive, by (C2). If $|s|<1/12$, all remaining sites with $H_i=H'_i>0$ have the gap since $|t+s|$ modulo one stays away from zero. Thus if $|s|\ge1/12$ use all differing coordinates, and if $|s|<1/12$ use all the positive coordinates of $H$. In either case at least $D/2$ gaps remain after the omissions, giving a bound $\exp(O(L^2)-cD)$ and proving (D3).

The same estimate applies to the expectation of $U\Psi$ alone and with any single jump term multiplied by a constant of magnitude at most $2B$, by the single-frequency bound. Also, for any infrequent array $H'$,

$$
\big\|\mathbb E[U\Psi\mid (g_i:H'_i>0)]\big\|_2\le\omega.
$$

There are at least $N^{1/3}$ positive indices of $H$ outside the displayed set. Integrate over those not used by $U$, and use conditional contraction for the remaining multiplier. Here one may take $\exp(-L^{90})$ in place of $\omega$, as in (D3).

To eliminate all infrequent coefficients exactly, let $P$ project orthogonally onto the span of constants and the functions of each of the infrequent supports. The separate conditional expectation projections $P_j$ commute, since they amount to integrating out coordinates of a product law. Hence $P=\mathrm{Id}-\prod_j(\mathrm{Id}-P_j)\le\sum_j P_j$, where the constant projection is included. In particular $\|P U\Psi\|_2^2\le\sum_j\|P_j U\Psi\|_2^2$. Replacing $U\Psi$ by $(\mathrm{Id}-P)U\Psi$ costs at most $\omega$ in any pairing with $F(Z_{H'})$ for a frequent array, by $F\le2B$ and the stronger error just obtained. The constant and the entire rare sum are now annihilated.

### Small arrays

By (C6) and (D2),

$$
\|\Psi\|_2^2\le C T\, p_H^*/\sigma,\qquad
\mathbb E\Psi F(Z_H)=\frac{p_H^*}{\sqrt{2\pi}\sigma}(1+o(1)).
$$

Indeed the first jump has height one and the relative mass error $O(N^{-1/4})$ summed over $O(T)$ integers is $o(1)$. Pair $Y$ with $(\mathrm{Id}-P)\Psi$. The diagonal term has size comparable to $|d_H|p_H^*/\sigma$, the total off-diagonal error is at most $O(\omega)\sum_{H'}|d_{H'}|$, and the pairing is bounded by $C\|Y\|_2\sqrt{Tp_H^*/\sigma}$. Thus

$$
|d_H|\sqrt{p_H^*}\le N^{C_4}\|Y\|_2+o(1)\mathcal D,\qquad
\mathcal D=\max_{H'\text{ frequent}}|d_{H'}|\sqrt{p_{H'}^*}. \tag{D4}
$$

The errors multiplying coefficients are absorbed since $p_{H'}^*\ge \exp(-L^{42})$ by Section B.1.

### Large arrays

Here $\sigma>N^5$. Every near frequent array has $\sigma(H')\gtrsim\sigma$ since the deleted coordinates have a negligible fraction of the variance and the other coordinates are identical. Thus $\sqrt{p_{H'}^*}\ge1/2$. For any fixed desired $P_0>0$ we can arrange

$$
\mathbb E[U\Psi F(Z_{H'})]=\mathbb E[U\chi_{H'}]+O(N^{-P_0})
\quad\text{for every near }H'. \tag{D5}
$$

In fact on the support of a jump term, at $Z_H=v+m$ and $v=\lceil j/\alpha\rceil$, the second staircase value is exactly $j-1+\mathbf{1}_{m\ge-D_{H'}}$. The constant portion contributes at most $\omega$ in total by the single-frequency estimate. Condition on the coordinates used by $U$ or differing between the arrays. The sum of their contributions to $Z_H$ has magnitude $\le \sigma L^{O(1)}/\sqrt N$ by the maximum label bound. Write $S$ for this set of coordinates. The difference $D_{H'}$ is now fixed. For each $m$ in the filter support, the weighted sum of conditional probabilities of $Z_H=v+m$ is $1+O(N^{-P_1})$ by (C7) with $n=\sum_{i\in S}X_{H_i}(g_i)-m$. Take $P_1>P_0+C_3+2$ and use (D2). The same conditioning, the bound $C/\sigma$ for the remaining lattice masses by (C5), and disjointness of jump supports give

$$
\|U\Psi\|_2^2\le C\|U\|_2^2(T/\sigma)\sum_v|a_v|^2\le N^{C_5}.
$$

### Isolating a reference array among its neighbours

At coordinate $i$, take the function $b_i$ of (C3) for the reference label $H_i$ and all the labels of near arrays at that site. For a near array let $E_{H'}$ be its set of differing coordinates and write

$$
\rho_{H'}=\mathbb E\chi_{H'},\qquad
|\rho_{H'}|\le\rho^{|E_{H'}|},\quad\rho<1 .
$$

In particular $\chi_H=1$. Fix $0<\delta<1/2$ with $\rho(1+\delta)<1$ and let $z$ range over $I=[1-\delta,1-\delta/2]$. For $d_0=\lceil C_6\ln N\rceil$ take the family $\mathcal S$ of all subsets of $E_{H'}$ for near arrays with $|E_{H'}|\le d_0$, counting each subset once. This includes the empty set. Use the multiplier

$$
U_z=\sum_{S\in\mathcal S}(1-z)^{|S|}\prod_{i\in S} b_i(g_i).
$$

This is a sum of at most $N^r2^{d_0}$ allowed multipliers, individually of norm at most $C^{d_0}$. The bounds with this sum follow by taking $C_2,C_3$ sufficiently large and $P_0$ in (D5) sufficiently large after fixing $C_6$. By independence and (C3),

$$
\mathbb E U_z\chi_{H'}=
\rho_{H'}\sum_{\substack{S\in\mathcal S\\ S\subseteq E_{H'}}}(z-1)^{|S|}.
$$

For $|E_{H'}|\le d_0$ this equals $\rho_{H'}z^{|E_{H'}|}$. Otherwise its magnitude is at most $(\rho(1+\delta))^{|E_{H'}|}$.

Consequently, for the polynomial

$$
f(z)=\sum_{H'\text{ near}}d_{H'}\rho_{H'} z^{|E_{H'}|},
$$

we have $\sup_{|z|\le1}|f(z)|\le 2N^r\mathcal D$ and, for any prescribed constant $K_0>0$,

$$
\sup_{z\in I}|f(z)|\le N^{C_7}\|Y\|_2+N^{-K_0}\mathcal D. \tag{D6}
$$

Indeed choose $C_6$ large enough to control the omitted powers, then $P_0$ large enough for the sum of (D5) over the multipliers and arrays. Use $(\mathrm{Id}-P)(U_z\Psi)$ as the test, applying (D3) to non-neighbours. Exponents in its norm may depend on $K_0$.

We record the elementary continuation bound used at zero. For any integer $m\ge2$, choose equally spaced $z_1,\ldots,z_m$ in $I$ including the endpoints. Set $b_m(z)=\prod_{j=1}^m\frac{z-z_j}{1-z_j z}$. The residue theorem applied to $f(z)/(z b_m(z))$ on the unit circle gives

$$
|f(0)|\le (\max I)^m\sup_{|z|=1}|f(z)|+C_I^m\sup_{z\in I}|f(z)|.
$$

Indeed $|b_m|=1$ on the circle, $|b_m(0)|\le(\max I)^m$, and $|b_m'(z_j)|\ge\prod_{l\ne j}|z_l-z_j|=(|I|/(m-1))^{m-1}(j-1)!(m-j)!$. Summing the reciprocal bounds costs at most $C_I^m$ by the factorial bound. Take $m=\lceil C_8\ln N\rceil$ large enough in terms of $I,r$ for the first term to be $o(\mathcal D)$, then fix $K_0>C_8\ln C_I+2$ in (D6). Since $f(0)=d_H$,

$$
|d_H|\le N^{C_9}\|Y\|_2+o(1)\mathcal D.
$$

Together with (D4), taking the maximum proves (D1), including when all the coefficients vanish.

### Removing rare outputs

For infrequent arrays at most $2N/L^{40}$ entries are positive and $\max H_i\le C L$. The subgaussian tail of the sum at $M$ and a union bound give probability $\le\exp(-L^{30})$ for any positive output there. For frequent arrays with $\sigma\le N^7$, $\max H_i\le C N^7$, hence $F(Z_H)$ is polynomially bounded on the readout box and (C6) bounds the positive-output probability by $2p_H^*$. Their scaled norms follow from (D1). When $\sigma>N^7$, $p_H^*\ge1/2$ and $F\le2B$, hence the norm of their sum is at most $BN^{C_{10}}\|Y\|_2$.

On the complement of the rare event this bounds the constant by $B N^{C_{11}}\|Y\|_2$ together with the small-array estimate. On the rare event itself, this constant and the large arrays contribute negligible norm by their pointwise bounds and $B=\exp(O(L^2))$. The small arrays still have polynomial norm. Subtracting these and the constant from $Y$ on the event proves the asserted bound for the rare sum. If no arrays are frequent the same argument uses just the constant and $Y$.

## B.4. Completing the approximation of the passes

Here the last hidden activation at a row is $H_{y^t}(w_i)/B$ with the integer label of Section B.1. The printed readout is $F(Z_{H^t})/B$ with the integer function $F$ defined at the start of Appendix B. This is the convention in which each product is rounded, then the sum is multiplied by $\alpha$ and truncated, $|\alpha-N^{-1/2}|\le1/B$. Both circuit sums are exact in grid units because of the polynomial bounds on the box.

Restrict the conditioning variables and $\mathcal W$ further as in Section B.1. The conclusions of Sections B.1–B.3 hold for every $\mathbf w$ in $\mathcal W^q$. Define

$$
\mathcal I=\{t:\|y^t\|>N^6\},\quad
S_t=\alpha Z_{H^t}/B,\quad
Y_c=\sum_{t\in\mathcal I}c_t\kappa_b(S_t).
$$

These arrays are frequent with $\sigma>N^5$, using $\sigma(H)^2=\operatorname{Var}(Z_H)$. Their residual in grid units obeys

$$
|F(n)-\min(2B-1,(\alpha n)_+)|\le1.
$$

Hence the total residual in $Y$ from $\mathcal I$ has norm at most $N^{C_2}J(\mathbf w)$ by the aggregate bound (D1) and $p_H^*\ge1/2$. The remaining frequent arrays have $\sigma\le N^7$ and the sum of their norms after combining identical arrays and weighting is bounded by $N^{C_3}J(\mathbf w)$ by that same lemma. Two different preceding vectors with at least one of norm at most $N^6$ cannot give identical frequent arrays here. The infrequent sum obeys this norm bound as well. Thus (G3) holds by subtraction and odd projection, which kills $c_0$. We have (G2) by polynomial rounding amplification, with $S_{it}=\alpha X_{H^t_i}(g_i)/B$ in the notation of Section B.1. The additive argument in Section 7 now handles $Y_c$.

### The remaining integer functions

The constant gives zero tensor. The infrequent sum contributes an error $O(N^{-P}J(\mathbf w))$ to the scaled test by its support probability $\le\exp(-L^{30})$, its norm bound, and the bound $(2L)^q$ on the readout product. Among the frequent arrays with $\|y^t\|\le N^6$ omit those with

$$
\exp(-M^2/(2\sigma_0^2))<N^{-P'},\qquad
\sigma_0^2=\sum_{i>q}\operatorname{Var} X_{H^t_i}(G),\qquad M=\lceil 1/\alpha\rceil.
$$

This decision uses only the remaining rows. By the maximum label bound of Section B.1, $\sigma_0/\sigma=1+O(L^{O(1)}/N)$, and $M/\sigma\le L^{O(1)}$. Thus this exponential agrees with $p_H^*$ to a factor $1+o(1)$ uniformly. For omitted terms use the support bound $2p_H^*$ and the norm bound of Section B.3 as for the infrequent sum. A sufficiently large fixed $P'$ again gives error $O(N^{-P}J(\mathbf w))$ after summation and scaling.

What remains to approximate is a sum with coefficients $c_t/B$ of terms $f(Z_{H^t})$. Use $f=F$ for the retained moderate arrays and the bounded residual above for $t\in\mathcal I$. For each distinct full array the sum of its coefficients has absolute value at most $N^{C_4}J(\mathbf w)$ by (D1). On the attainable range and on $|n|\le\sigma_0 L^2$ the function $f(n)$ is bounded by $N^{10}$ for all terms. This follows from $\sigma\le N^7$ for the moderate arrays and the residual bound for the others.

For a term put $Z_0=\sum_{i>q} X_{H^t_i}(g_i)$ and $\Delta_g=\sum_{i\le q} X_{H^t_i}(g_i)$. The bound $|\Delta_g|/\sigma_0\le L^{O(1)}/\sqrt N$ is uniform on the readout box. The proof of (C4) and (C5) applied to $Z_0$ gives a smooth function $p$ such that

$$
\Pr(Z_0=n)=\sigma_0^{-1}p(n/\sigma_0),\qquad
\sup_x|p^{(j)}(x)|\le C_j
$$

for every fixed $j$. Use its Fourier integral with only the remaining labels and the scale $\sigma_0$. This choice depends only on those labels. The sum $Z_0$ is subgaussian with scale $C\sigma_0$. Thus, uniformly in the selected variables,

$$
\mathbb E_{g_{>q}} f(Z_0+\Delta_g)
=\frac1{\sigma_0}\sum_{|n|\le\sigma_0 L^2} f(n)\,p\big(n/\sigma_0-\Delta_g/\sigma_0\big)+O(\nu).
$$

The sum has $O(\sigma_0 L^2)$ terms. Taylor expansion in $\Delta_g/\sigma_0$ to order $k'$ costs at most

$$
C_{k'}N^{10}L^2 (L^{O(1)}/\sqrt N)^{k'+1}+O(\nu).
$$

Choose $k'$ so the error is $O(N^{-P}J(\mathbf w))$ after taking the test, weighting by the aggregate coefficients, summing and scaling. This use of aggregate coefficients is valid pointwise. Whenever two full arrays coincide, both the exact expression and the polynomial approximation are identical. We can therefore write the approximating sum with the original coefficients $c_t/B$, however large.

The Taylor coefficients depend only on the remaining labels. Expanding each power and integrating the test produces products of the functions

$$
w_i\longmapsto\mathbb E_{g_i}\left[g_i X_{H_{y^t}(w_i)}(g_i)^{k_i}\right].
$$

For a nonzero term every $k_i$ must be positive since $\mathbb E g_i=0$. These factors are supported on $S=\{w:H_{y^t}(w)>0\}$, and $S\cap(-S)=\varnothing$ by oddness of the sum before the last ReLU. There are at most $C_{q,k'}R$ pure tensors. All factors used here and in the additive argument are square integrable for each $N$, as is also immediate from the bounded row box, the finite coefficients and the extension by affine fits. Integrating the pointwise errors gives the pass property (2) for this arithmetic too. Section 5 therefore proves the same claimed bound when the normalization follows summation. $\square$

# RELATION TO MOTIVATION

The [[motivation|order criterion]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] achieves this on $A_{{\rm relu},d}$ at orders zero and one, and [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] at every order.

Independent passes have error $V_N/R$, so they are optimal up to constants among forward-pass forms in any fixed polynomial range. In particular, for fixed $k\ge0$, reaching error at most $K(1+\ln N)^K V_N/N^{k+1}$ requires at least $c_{d,k+1}N^{k+1}/(K(1+\ln N)^K)$ passes, taking $r=k+1$ and decreasing the constant if necessary. So on ReLU networks estimators separate from forward-pass forms at every order. [[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]] gives the same separation for one dense layer behind a scalar selector when the sum of absolute coefficients is polynomially bounded.

The proof uses independence of the settings and coefficients from training. Adaptive inputs and nonlinear combinations of passes fall outside forward-pass forms.
