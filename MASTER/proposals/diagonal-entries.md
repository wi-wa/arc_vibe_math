# Missing diagonal entries

[Master](../../MASTER.md) · **Proposed proof**

A diagonal may have no effect on the output and its bits may be pruned. The three parts treat the conditional law, interpolation and the cost of evaluating the polynomial.

1. [Removing diagonals from conditioned Gaussian actions](#diagonal-private-gaussians)
2. [A pairwise interpolation principle for observable projections](#pairwise-private-interpolation)
3. [Wick work with formally absent diagonals and exact leaf elimination](#diagonal-wick-work)

Section and equation numbers are local to each argument.

<a id="diagonal-private-gaussians"></a>

## Removing diagonals from conditioned Gaussian actions

This note handles a square table whose entire main diagonal is absent. In the intended application those diagonal values are **formally irrelevant** for the clipped output. We set the missing diagonal to zero, perform every additional public product on this modified table, and use the *same* observable extension and iid projection as if this were the complete model. The covariance changes have rank of order $n$ on the space of entries. Nevertheless one extra scalar likelihood suffices for the effect of these changes on private simulations. See [observable site recoding](observable-inputs.md#observable-site-recoding), §4, for how the case arises without unrolling any operands.

All bounds use $\epsilon=n^{-1/2}$, polylogarithmic losses denoted by $\widetilde O$, and failure $\nu=O_A(n^{-A})$ for every $A$. Norms on matrices are operator norm unless specified as Frobenius or nuclear. On vectors use **ordinary Euclidean** norms here, with empirical brackets $[u,v]=u^\top v/n$. Write $\mathcal H$ for the matrix space with its ordinary Frobenius inner product, $\mathsf D$ for projection on its diagonal subspace, and $\mathsf Q H=Q_L H Q_R$ for orthogonal projections $Q_L,Q_R$ on the complements of fixed-dimensional frames. A transposed use of a table transposes these formulas as well.

### 1. Conditional form of the model with deleted diagonals

Fix the training history and additional public calls, including the unnormalized means and backward products in [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance). For each name with absent diagonal include the **initial** real Gaussian diagonal in the hidden conditioning prior to the additional public calls. This makes all actual trained diagonal entries known in that history, since training corrections are known. An observation on a table with diagonal zero is now equivalent to the corresponding full observation. Let $W^0$ denote the normalized table with the prescribed diagonal erased, or the original normalized table when no diagonal is missing.

**Local proposition 1.** On good histories, conditionally and independently for the remaining Gaussian blocks of each name,
$$
 W^0=K+D+\epsilon(\mathsf Q-\mathsf P)G,\qquad
 \mathsf P=\Pi_{\operatorname{ran}(\mathsf Q\mathsf D)},\qquad
 D=\mathsf Q\operatorname{diag}(d).
 \tag{1}
$$
Here $K$ has bounded rank and bounded operator norm, $\max_{ij}|K_{ij}|=\widetilde O(\epsilon)$,
$\|d\|_\infty=\widetilde O(\epsilon)$ and $\sum_i |d_i|=O(1)$. In particular $\|D\|_F=\widetilde O(n^{-1/4})$. All quantities but $G$ are fixed in the conditioning, $G$ is standard Gaussian on $\mathcal H$. The projection $\mathsf Q$ uses both actual input spans including training and public observations, with no regularity required of individual pivots. In (1) set $D=\mathsf P=0$ for names with all entries present.

**Proof.** Condition by successive Gaussian linear observations, with each new direction fixed given the earlier observations. A training update is a sum of a bounded number of rank-one operators with bounded norms on the history. The initial matrix constraints are its right and left actions on the corresponding spans, as well as the diagonal. The null space of these constraints is exactly
$$
      \operatorname{ran}\mathsf Q\cap\ker\mathsf D
              =\operatorname{ran}(\mathsf Q-\mathsf P).
$$
The normal projection formula yields the Gaussian term in (1), without needing any lower singular-value bounds. This also proves independence across distinct names since all the fixed constraints apply to separate names. The conditional mean $H$ of $W^0$ therefore belongs to the sum of the space of diagonal matrices and a matrix of bounded rank. Indeed the space orthogonal to the null space consists of diagonal terms plus matrices of the form $(I-Q_L)A+B(I-Q_R)$, each of rank at most the corresponding frame dimension, and the training correction has bounded rank. Erasing the diagonal leaves this property unchanged.

With failure $\nu$ we have $\|W^0\|=O(1)$ and $\max_{ij}|W^0_{ij}|=\widetilde O(\epsilon)$ by the original Gaussian and unnormalized training estimates. These bounds hold for the conditional mean as well on a hidden event of failure $\nu$. In fact the conditional residual has these same bounds uniformly. The entry bound is Gaussian since every normalized entry has variance at most $1/n$. For the operator norm, use two $1/4$-nets of the unit spheres with $\exp(O(n))$ points and Gaussian tails of variance at most $1/n$ on each bilinear form, then enlarge by the fixed net factor. The claim follows from subtraction. For tables with no missing diagonal these are all required bounds.

Write $H=R+\operatorname{diag}(d)$ with $\operatorname{rank}R\le r$ for a fixed $r$. We have $H_{ii}=0$. There are at most $r$ indices with $|d_i|>(r+1)\max|H_{ij}|$, since on $r+1$ such indices the principal submatrix of $R$ would be strictly diagonally dominant and hence invertible. Transfer these at most $r$ entries into $R$. Now its rank is at most $2r$ and its operator norm is $O(1)$ by the maximum bound on the remaining $d$. Since $d=-\operatorname{diag}R$, $\sum |d_i|\le\|R\|_*=O(1)$ by duality with a sign diagonal. Replacing $\operatorname{diag}(d)$ by $\mathsf Q\operatorname{diag}(d)$ adds only bounded rank of operator norm $\widetilde O(\epsilon)$ to $R$. This proves (1). Measurable choices here can be made by projecting onto the original finite-dimensional linear constraint span using the ordinary pseudoinverse on each rank stratum, then performing the indicated entry transfers. $\square$

### 2. Projected diagonal geometry

Uniformly in all the frames above,
$$
 \begin{split}
   0\le\mathsf P-\mathsf Q\mathsf D\mathsf Q\le\mathsf P,\qquad&
          \operatorname{Tr}(\mathsf P-\mathsf Q\mathsf D\mathsf Q)=O(1),\\
         &\|\mathsf P-\mathsf D\|_{\rm HS}^2=O(1).
 \end{split}                                                        \tag{2}
$$
Capital $\operatorname{Tr}$ and the Hilbert-Schmidt norm here are on $\mathcal H$. For the first assertion $\mathsf Q\mathsf D\mathsf Q$ is a positive contraction supported on $\operatorname{ran}\mathsf P$ and
$$
       \operatorname{Tr}(\mathsf Q\mathsf D\mathsf Q)=
             \sum_i(Q_L)_{ii}(Q_R)_{ii}\ge n-O(1).
$$
Also $\operatorname{rank}\mathsf P\le n$. For a diagonal unit $E_{ii}$ one has $\mathsf P E_{ii}=\mathsf Q E_{ii}$ since the latter is in its range and the difference is orthogonal. This gives $\operatorname{Tr}(\mathsf P\mathsf D)=\operatorname{Tr}(\mathsf Q\mathsf D\mathsf Q)$ and proves (2). In particular if $G'$ is a standard Gaussian independent of the frames then
$$
        \|\mathsf P G'\|=\widetilde O(1),\qquad
        \|\mathsf P G'\|_F=\widetilde O(\sqrt n)
                           \quad\text{outside probability }\nu .   \tag{3}
$$
Indeed $\mathsf D G'$ satisfies both estimates and $(\mathsf P-\mathsf D)G'$ has polylogarithmic Frobenius norm by (2), using the singular basis and a Gaussian maximum bound.

We will also need a uniform response bound on **all** unit-Frobenius matrices $C\in\operatorname{ran}\mathsf P$. Let $h^0$ be a private reference input, centered at each site with independent site variables, with the local polylogarithmic polynomial growth of §1 of [all rate half budget](prediction.md#all-rate-half-budget), and $\|h-h^0\|_{\rm E}=\widetilde O(1)$. Then with failure $\nu$ under this coupling,
$$
      \sup_{C\in\operatorname{ran}\mathsf P,\ \|C\|_F=1}
                       \|Ch\|_{\rm E}=\widetilde O(1),              \tag{4}
$$
also for transpose uses. Here the frames are fixed independently of the reference variables. For $C$ first restrict to the subspace spanned by $\mathsf Q E_{ii}$ with
$$
           1-(Q_L)_{ii}+1-(Q_R)_{ii}\le1/2 .
$$
For a diagonal $A$ supported there,
$\|(I-\mathsf Q)A\|_F^2\le\|(I-Q_L)A\|_F^2+\|A(I-Q_R)\|_F^2\le\|A\|_F^2/2$.
Thus a unit $C$ in this subspace is $\mathsf Q A$ with $\|A\|_F\le\sqrt2$ and $\|Ch^0\|_{\rm E}\le\sqrt2\|Q_R h^0\|_\infty$. The latter is polylogarithmic by independent Gaussian truncation and bounded-variable concentration on each fixed coefficient vector of norm at most one. The remaining subspace in $\operatorname{ran}\mathsf P$ has bounded dimension by the frame ranks. For every fixed deterministic matrix $C$ of unit Frobenius norm, $\|Ch^0\|_{\rm E}$ is polylogarithmic outside probability $\nu$, by applying the same concentration to each right singular vector and summing with squared singular weights. Apply this to a fixed orthonormal basis of the remaining subspace. The error from $h-h^0$ is bounded by its Euclidean norm uniformly in $C$. This proves (4).

### 3. Likelihood for private simulations

Consider a fixed private schedule with the assumptions in §1 of [all rate half budget](prediction.md#all-rate-half-budget), unpadded, using $K,D,\mathsf P$ in (1) with their deterministic bounds, and the same fresh inputs in three laws.

* Law $0$ uses $K+\epsilon\mathsf Q G$ for each model name.
* Law $1$ uses $K+D+\epsilon\mathsf Q G$.
* Law $2$ uses the right side of (1).

The assumptions needed here are the private identities, sitewise model centering, independent reference coefficient bounds and the uniformly bounded second norms of the deterministic factors in empirical normalization. Every bounded-rank operator of bounded norm has such a factorization by singular vectors, without any maximum assumption. Public reassembly away from the actual model is unnecessary. No condition on the readout covariance is needed in this section.

**Local proposition 2.** For any $J$ there is a fixed-degree scalar polynomial $\mathcal R_J$ in the private fields and deterministic data, with at most $n^{O_J(1)}$ monomials and polynomially bounded coefficients, such that for any measurable transcript test $F$ with $|F|\le1$,
$$
 \left|\mathbb E_2 F-\mathbb E_0(\mathcal R_J F)\right|
                                      = O_J(n^{-J}) .              \tag{5}
$$
The polynomial allows values of $h_j,y_j,R_j$ and fixed local functions of the private arguments as its variables. It does not differentiate them. It also allows $\mathsf P$ and deterministic projections as supplied constants. The construction is uniform when any fixed number of names use separate projections (1), some being zero, and the functions or matrices vary in a family satisfying the bounds uniformly. The nonlinear dependence on family parameters in (5) is only through the variables just specified.

**Proof of the first change.** Use (5)–(6) of [all rate half budget](prediction.md#all-rate-half-budget) with current query mean $d_j$, variance factor $v_j$, projected input $h'_j$, deterministic plus earlier opposite frame $V_j$. Under law $1$ the conditional mean changes from $d_j$ to $d_j+\beta_j$ at the same history, where
$$
                        \beta_j=Q_{V_j} D h'_j .
$$
Indeed the transpose constraints are unchanged. Terms with the earlier opposite responses cancel as usual, and $D$ vanishes on the input frame and its transpose on the opposite frame. In $Ya+Kh$ the earlier random-part responses lose $D$ applied to their respective inputs, yielding precisely $D h'_j$ after adding the current change. Hence on regular histories the likelihood in this step has logarithm
$$
           L_D=\sum_j v_j^{-1}
              \left((y_j-d_j)^\top\beta_j-\|\beta_j\|_{\rm E}^2/2\right).
                                                                    \tag{6}
$$
The sum runs over the affected model calls, transposing as needed. The Gaussian comparison here concerns only the free output space with variance $v_j I$.

Under either law $0$ or $1$ the estimates (9) of [all rate half budget](prediction.md#all-rate-half-budget) hold in their Euclidean form. Coupled to independent reference variables $h_j^0,y_j^0$ we obtain
$$
 \begin{split}
    \|h'_j-h_j^0\|_{\rm E}+\|y_j-y_j^0\|_{\rm E}
               +\|d_j\|_{\rm E}&=\widetilde O(1),\\
    \|h'_j\|_\infty+\|y_j\|_\infty&=\widetilde O(1),\quad
                      v_j=1+\widetilde O(\epsilon).
 \end{split}                                                       \tag{7}
$$
Indeed the original induction uses square-summable pointwise errors and polylogarithmic maxima. For law $1$ the only extra term is $\beta_j$. The input $h'_j$ is perpendicular to the fixed input frame. Once the earlier induction bounds hold, it has polylogarithmic maximum, so
$$
              \|\beta_j\|_{\rm E}\le
                \|d\|_{\rm E}\|h'_j\|_\infty=\widetilde O(n^{-1/4}).
$$
Euclidean errors propagate through the site formulas by polylogarithmic Lipschitz bounds and through the score sums by Cauchy-Schwarz using (8) of that result. The projected-out independent innovation has Euclidean norm polylogarithmic by bounded rank. This proves (7) for the two laws. In (6), given the past, the scalar from the innovation has variance $v_j\|\beta_j\|_{\rm E}^2$, with an extra deterministic squared-norm term in law $1$. Consequently $|L_D|=\widetilde O(n^{-1/4})$ with failure $\nu$ under both laws.

**Proof of the second change.** Work in one name for notation, conditional on the law-$1$ transcript. For each of its private exposures set $e_j=\epsilon h'_j/\sqrt{v_j}$. Let $\Omega_j$ denote orthogonal projection onto the matrix space
$$
                      \{u e_j^\top:u\perp V_j\}.
$$
Transpose this space for a transpose use. Write
$$
 \Delta_j=(y_j-d_j-\beta_j)e_j^\top/\sqrt{v_j},\quad
 \Omega=\sum_j\Omega_j,\quad
 \Delta=\sum_j\Delta_j,\quad A=\mathsf P\Omega\mathsf P,\quad
 \xi=\mathsf P\Delta ,
                                                                    \tag{8}
$$
using the same transpose convention. Each $\Omega_j$ lies within $\operatorname{ran}\mathsf Q$ and projects onto a new orthogonal space, so $\Omega$ is itself a projection. By Gaussian conditioning, under law $1$ the posterior of the standard $G$ has mean $\Delta$ and covariance $I-\Omega$. Its $\mathsf P$ component thus has mean $\xi$ and covariance $I_{\mathsf P}-A$ in $\operatorname{ran}\mathsf P$. Law $2$ conditions the prior on that component being zero. The logarithm of its likelihood relative to law $1$, summed over the names, is
$$
           L_P=\sum_{\rm names}
       \left(-\tfrac12\log\det(I_{\mathsf P}-A)
             -\tfrac12\langle \xi,(I_{\mathsf P}-A)^{-1}\xi\rangle_F\right).
                                                                    \tag{9}
$$
This formula is used only while the inverses are positive with slack. It holds for conditioning at the exact value zero. To justify this directly, at a fixed regular prefix compute the joint Gaussian law of the next new free output coordinates and $\mathsf P G$. When $I_{\mathsf P}-A$ stays positive through that exposure, the new conditional densities obey the ordinary Gaussian quotient formula at **every** value of the prescribed component. Multiplying these one-step ratios telescopes the successive posterior densities at zero, with unaffected names unchanged at each step. The same conditional formula gives the process simulated directly with $(\mathsf Q-\mathsf P)G$, since the constrained residual is the orthogonal Gaussian residual on the intersection of all prescribed null spaces at each prefix.

Under law $1$ the following estimates hold at every prefix, with failure $\nu$:
$$
          \|A\|=\widetilde O(\epsilon^2),\qquad
          \operatorname{Tr} A=J_0+\widetilde O(\epsilon^2),\qquad
          \|\xi\|_F^2=J_0+\widetilde O(\epsilon) ,                  \tag{10}
$$
where $J_0$ counts the affected calls to this one name in the prefix. The operator bound follows from (4) since $\|\Omega_j C\|_F\le\|Ce_j\|_{\rm E}$ in the current orientation, uniformly in unit $C$ in the range of $\mathsf P$. For the trace, (2) and $\Omega\le\mathsf Q$ give
$$
      0\le\operatorname{Tr}A-\operatorname{Tr}(\mathsf D\Omega)
             \le \|A\|\operatorname{Tr}(\mathsf P-\mathsf Q\mathsf D\mathsf Q).
$$
Further, $\operatorname{Tr}(\mathsf D\Omega_j)=\sum_i e_{j,i}^2(Q_{V_j})_{ii}=1+\widetilde O(\epsilon^2)$ by (7) and bounded frame dimension.

For $\|\xi\|_F^2$ the error from replacing $\mathsf P$ by $\mathsf D$ in the squared norm equals $\langle\Delta,(\mathsf P-\mathsf Q\mathsf D\mathsf Q)\Delta\rangle_F$, since $\Delta\in\operatorname{ran}\mathsf Q$. Take the deterministic unit eigenvectors $C$ for the nonzero spectrum of this difference. For any such $C$, at each exposure on the preceding good inputs the conditional variance of $\langle C,\Delta_j\rangle_F$ is at most $\|\Omega_j C\|_F^2=\widetilde O(\epsilon^2)$. A union bound gives $\max_C|\langle C,\Delta\rangle_F|=\widetilde O(\epsilon)$. Thus the error is $\widetilde O(\epsilon^2)$ by (2).

Using (7) in the diagonal of (8), the Euclidean error in replacing that of $\Delta$ by $\epsilon\sum_j y_j^0 h_j^0$ (pointwise products) is $\widetilde O(\epsilon)$. All replacement errors in an individual unscaled factor have Euclidean norm $\widetilde O(1)$ or are relative errors $\widetilde O(\epsilon)$, with maxima polylogarithmic. The squared norm of the replacement is $J_0+\widetilde O(\epsilon)$ by independent-site concentration. Indeed the cross terms have zero expectation by the later innovation, and each diagonal expectation summed over the sites and divided by $n$ is one. Truncation at logarithmic Gaussian radii proves the asserted probability. This finishes (10). The logarithm in (9) is now $\widetilde O(\epsilon)$ under law $1$ by the trace series and the bounds in (10).

There is no singular mass to control outside these estimates at the requested accuracy. Stop before the first exposure whose prescribed input or past causes a variance, bracket, or projection guard to fail, using fixed slack around the estimates (7) for the Grams and variance, and requiring $\|A\|\le1/2$ and $\operatorname{Tr} A\le 2J_{\max}+2$ through the **proposed** step. Here $J_{\max}$ bounds the total number of calls. These latter checks use only the past and the proposed input, since $\Omega_j$ is decided before the response. A stopped prefix including its decision therefore has likelihood at most a fixed constant under law $2$ relative to law $1$, by (9) for the completed exposures and the bound on the log determinant. The probability of stopping under law $1$ is $\nu$ by the preceding estimates. The same holds under law $2$. On the completed guarded transcripts the constant likelihood bound also transfers all transcript-measurable failures of (10), (6) and the other estimates from law $1$ to law $2$. Under law $0$ the analogous transfer from law $1$ uses (6) on the high probability event $|L_D|\le1$ in both laws. All guards and logarithmic estimates used for this comparison are measurable in the displayed transcript. Auxiliary reference couplings were used only in their proofs.

Finally on good histories expand $\log\det(I-A)$ and $(I-A)^{-1}$ by ordinary convergent power series. After $l$ powers the log-determinant tail is bounded by $C\operatorname{Tr} A\,\|A\|^l$, and the inverse tail against $\xi$ by $C\|\xi\|_F^2\|A\|^{l+1}$. Expand the exponential of (6) plus (9) to sufficiently high fixed order using the bounds just proved. Its approximation error is $O(n^{-J-1})$ by choosing the orders large enough, with all fixed logarithmic losses absorbed. The resulting polynomial in rational bracket expressions has only fixed powers and polynomially many summed terms. Expand their Gram and variance inverses around identity and one, respectively, since the actual discrepancies are $\widetilde O(\epsilon)$ on the same guards. These expansions to high fixed order cost $O(n^{-J-1})$ on those histories, as all other factors have polynomial growth. One may use $e_j$ in (8) or expand directly in $v_j^{-1}$ as the square roots occur in pairs. This produces exactly the polynomial in the assertion. Every fixed moment of its value under law $0$ grows at most polynomially in $n$ even outside the guards, by the fixed schedule of polynomial growth and the Gaussian input moments. Cauchy-Schwarz permits restoration of those failures in the polynomial expectation. For the exact expectation use boundedness of $F$ and the law-$2$ guards above. This proves (5). $\square$

The results apply also with several independent copies of the operator, some with zero diagonal and others without missing entries, and with public factors supplied by independent Gaussian projections satisfying the same size assumptions on their good events. In particular replacing a law-$2$ private expectation by this polynomially marked law-$0$ expectation introduces no higher-dimensional smooth likelihood integral. The polynomial may be long, but its use here is only to prove a cutoff or interpolation theorem. The observable algorithm need never construct it.

<a id="pairwise-private-interpolation"></a>

## A pairwise interpolation principle for observable projections

This gives an alternative to a high-degree cutoff on the **residual model**. It also treats the case in which the entire diagonal of a matrix is absent. The full iid Hermite projection used by the estimator is unchanged. We prove polynomiality by a two-run inner-product kernel, allowing the actual conditional Gaussian law to be singular along a matrix subspace of dimension proportional to $n$.

Use all the assumptions and notation of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance), including the corrected readout, with site substitutions as in [observable site recoding](observable-inputs.md#observable-site-recoding). Allow any subset of model names to have their main diagonals erased, under the hypothesis that these diagonals are formally irrelevant for the clipped output. Perform the external public and adjoint observations using the table $W^0$ with these diagonals zero. Its singular conditional form is Proposition 1 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians). Let
$$
 f(r)=\mathbb E_{\rm fresh}\psi(T)
$$
be the same formal continuation as in [spiky interpolation](conditioned-matrices.md#spiky-interpolation), at normalized table $\epsilon r$, with its public data always held fixed. Write $\mathcal P_e$ for the Hermite projections under full iid standard entries. All test outputs here are bounded by a fixed polynomial in $n$, since $\epsilon\le\rho\le1$.

### 1. The elementary Hilbert space step

Put $R=W^0/\epsilon$ and
$$
          a(t)=\mathbb E_Z f(tR+s Z),\qquad s=\sqrt{1-t^2},
             \qquad 0\le t\le1,
$$
where $Z$ is a list of full independent standard tables. Use the real Hilbert space of square integrable functions of all the conditioning data and actual model, restricted to a fixed good event on the conditioning data. Assume that for each $A$ the pairwise kernel
$$
                 \mathcal K(t,u)=\langle a(t),a(u)\rangle           \tag{1}
$$
is uniformly within $O_A(n^{-A})$ of a polynomial in $(t,u)$ of degree bounded independently of $n$. Then for every $J$ some fixed $d$ gives
$$
      \left\|f(R)-\sum_{j=0}^d (\mathcal P_j f)(R)\right\|_2
                                              \le O_J(n^{-J}).      \tag{2}
$$

Indeed for target precision $n^{-J}$ use (1) at $2J+2$. Take a fixed grid of $d+1$ distinct nodes in $[0,1]$, $d$ at least the polynomial degree in each variable, and form the Hilbert-valued Lagrange interpolant $q_J$ of $a$. For each $t$, evaluation minus this interpolation is a bounded signed atomic measure of total variation $O_d(1)$ annihilating polynomials of degree through $d$. The squared norm of its action on $a$ is the integral of (1) against the double copy of this measure, hence is $O(n^{-2J-2})$. This proves $\|a-q_J\|_\infty=O(n^{-J-1})$ with the inner norm Hilbert-valued.

For every fixed $d$ the expansion of $a$ at zero through this degree has coefficients $(\mathcal P_j f)(R)$ and remainder $O(n^B t^{d+1})$ on $[0,1/2]$ for some fixed $B$. This follows by differentiating the Gaussian density of $tR+sZ$ with $R$ held fixed and using its ordinary Hermite generating function, as in (13) of [observable adjoints](adjoints.md#observable-adjoints). The density derivatives have integrals in absolute value bounded by fixed polynomials in $n,\|R\|_F$, whose fixed moments are polynomial by the Gaussian model and training estimates. Take a second polynomial $q_{J'}$ of much higher fixed accuracy. The coefficients of $q_{J'}-q_J$ are $O(n^{-J-1})$ in norm by fixed-node interpolation, and those of $q_{J'}$ are $O(\sqrt n)$ by the output bound. For $0\le i\le d$ compare the Taylor polynomial of $a$ and the first $d+1$ terms of $q_{J'}$ at $t=i h$, $h=n^{-B-J-3}$ with $B\ge1$. Their corresponding coefficient discrepancies are $O_d(n^B h+h^{-d}n^{-J'}+\sqrt n h)$ by interpolation in $t/h$. Choose $J'$ large after fixing these constants. Evaluating the first Taylor polynomial at one proves (2). This argument uses no density of $R$ under the iid law.

### 2. Two simulations by three independent names

Compute (1) by two simulations with independent fresh variables, conditional on the same actual model, at parameters $(t_1,s_1),(t_2,s_2)$ on the unit circles (allow either sign). For each model name expose three separate Gaussian operator names
$$
           A_0=W^0,\quad A_1=\epsilon Z_1,\quad A_2=\epsilon Z_2.
                                                                    \tag{3}
$$
Only $A_0$ has hidden conditioning. $Z_1,Z_2$ are independent full standard tables independent of the history. At a private model input $h_j$ in run $a$, query **all three** names with that same input, using the indicated orientations. Only the linear combination with coefficient vector $q_a=t_a e_0+s_a e_a$ is supplied to the subsequent original computation. This reproduces the desired kernel exactly. Treat calls to distinct components as successive in a fixed order, using the same already known input. The fresh operator names are distinct by run. The two run schedules may simply be concatenated.

At the independent site reference law let $y_{jk}$ be the innovation for channel $k=0,1,2$ at the indicated model query, and put $\bar y_j=\sum_k q_{a,k}y_{jk}$. The private input $h_j$ is precisely the original function in its own run's preceding $\bar y$ and fresh arguments. Each channel satisfies the exact same-side orthonormality assumptions, since each run separately does and the different runs' model inputs are centered at every site. For an earlier opposite query $i$ with the same underlying name in the same run,
$$
       \langle h_j,y_{ik}\rangle_0=q_{a,k}m_{ji},
$$
and with an earlier query in another run the left side is zero. Here $m_{ji}$ are the original one-run empirical reference coefficients. These identities follow by orthogonal rotation of the independent normals and sitewise independence across runs. Hence the respective response in the reference notation is
$$
                  R_{jk}=q_{a,k}r_j+y_{jk},\qquad
                 \sum_k q_{a,k} R_{jk}=r_j+\bar y_j .
                                                                    \tag{4}
$$
At actual private arguments the second equality defines $\bar y_j$ after subtracting $r_j$. This verifies exact reassembly. Use the corrected summand (1) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) separately for each run, with the answer in that correction given by the second expression in (4).

All assertions here are on **model** queries. At fresh queries retain the usual one-run formulas and their own prediction coefficients. The independent fresh matrix histories in the two runs do not induce any constraints between runs. Equation (3) now allows use of Proposition 2 in [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians) for any missing diagonal in $A_0$. The kernel changes by $O(n^{-J})$ for an arbitrarily large fixed $J$ upon using
$$
             A_0=K+\epsilon\mathsf Q G                              \tag{5}
$$
instead, and multiplying the two tests by the polynomial $\mathcal R$ of that proposition. We incorporate the $O(n)$ test bound in this choice of accuracy. Thus it suffices to integrate polynomially many terms each having a fixed number of additional site marks. Their polynomial coefficients may be placed outside, and the requested precision increased by a fixed amount. No factor in (5) depends on the circle parameters. There is no requirement to treat the rank-$O(n)$ projection in (1) of that proposition as a sequence of rank-one vector input observations.

### 3. Adjoint and covariance for the enlarged schedule

Under (5) the exact leading readout covariance of the two full corrected summands is $\lambda^2 I_2$, where $\lambda$ is the observable single-run standard deviation computed at $W^0$. Each model innovation coefficient vanishes at the corresponding elimination. To check this, use the full adjoint (5) of [observable adjoints](adjoints.md#observable-adjoints) with the exact empirical Gram and no offsets. Start with one of the two summands. When eliminating a call of the other run, the current field has no dependence on that call's new innovation, so all tested coefficients vanish. At a call $j$ of the same run the terms involving an earlier other-run model column in $H_o$ have zero coefficient by sitewise centering. This is also true for the other-run $R_s'$ since its ordinary projection uses only its own run's $H_o$ by orthogonality. Fresh calls are run-specific.

At the start of the reverse elimination of the three channels of $j$ the current field $g$ depends only on the primary innovations $\bar y$ and the designated run's fresh variables. The projection coefficient $P(g y_{jk})=q_{a,k}P(g\bar y_j)$ is zero by the corrected summand identity. The three ordinary coefficients for this channel in (5) of that adjoint lemma, restricted to same-run earlier columns, become
$$
 \begin{split}
   (g,y_{jk}H_o)&=q_{a,k}(g,\bar y_j H_o),\\
   (g,y_{jk}R_{s,k}')&=q_{a,k}^2(g,\bar y_j R_s'),\\
   (g,(y_{jk}^2-1)/\sqrt2)&=q_{a,k}^2(g,(\bar y_j^2-1)/\sqrt2).
 \end{split}                                                       \tag{6}
$$
Indeed the Gaussian auxiliary coordinates perpendicular to each primary innovation are independent for separate queries, and do not enter their inputs. The projected responses $R_{s,k}'$ have regression $q_{a,k} R_s'$ on the primary variables by (4). The formula for the second Hermite polynomial follows by Gaussian conditioning. The corrections supplied in this channel use only arguments before query $j$ and the single innovation $y_{jk}$. They have zero contribution to the tests and new projection coefficients at every other channel of this query, by independence and the zero means of the new tested innovations. Thus (6) holds at the actual sequential eliminations. Summing the three updates yields exactly the original corrected update since $\sum_k q_{a,k}R_{ik}=r_i+\bar y_i$ and $\sum_k q_{a,k}^2=1$. The updated field again uses only the primary variables. This proves the assertion by backward induction and independence of the resulting two centered fields.

For deleted-site responses use the notation (3)–(4) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure), now on the enlarged schedule. For the initial field in (3) take the indicated linear combination of the two corrected summands with coefficients $\alpha_1,\alpha_2$. Then with failure $\nu$ on the hidden data, uniformly in both circles and all supported arrays with $\alpha_1^2+\alpha_2^2+\sum_j\|b_j\|_{\rm emp}^2\le1$, for every $|B|\le n^{1-\tau}$,
$$
  \left|\mathcal V_K-\lambda^2(\alpha_1^2+\alpha_2^2)
                        -\sum_j\|b_j\|_{\rm emp}^2\right|
          +\sum_j\|d_j^K\|_{\rm emp}\le O(n^{-\delta}).             \tag{7}
$$
The index $j$ in this display includes all the channels, and $K$ denotes the deterministic list of (5) with zeros at the two extra names.

We give the reduction to the proof of (4) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) in detail.

1. With no diagonal deletion the proof there applies to the full schedule with these three independent Gaussian names per original name. The extra two have no training or public conditioning and use their own independent rectangular blocks in (7)–(10) there. The only covariance identities of input columns used in the trace argument are same-orientation orthonormality, sitewise model centering and the values $m_{ij}$ in the reference, all just verified. The undeleted baseline for the $\alpha$ terms is supplied by (6), with zero projection coefficients and variance $\lambda^2(\alpha_1^2+\alpha_2^2)$. The finite list of coefficient columns and site norms for that proof still satisfies the stated envelopes and comparison bounds, by (4) and the fixed-dimensional rotations. The closure and normalized trace arguments there allow any fixed schedule with this private structure.
2. Deleting the diagonal costs $\widetilde O(\epsilon)$ in operator norm on the original model, by the real entry bound, including the actual training rank corrections. Every unnormalized public product, empirical private coefficient, further adjoint probe and integrated site field changes by at most $\widetilde O(\epsilon)$ in empirical second norm. To see this, the full-data inputs have bounded empirical second norm up to logarithms and all local fields have polylogarithmic maxima. Propagate perturbations using the operator bounds and local polynomial Lipschitz estimates, with the same slack on positive pivots. The empirical second error $\widetilde O(\epsilon)$ implies a polylogarithmic maximum error, sufficient at the next stage. For site fields use the local private second norm at each site and arbitrary fixed higher moment variants, obtained by integrating the polynomial envelope in the independent private arguments. The same reasoning covers any fixed list of further continuous public products. Thus every required positive margin persists. This comparison is **after** any site digit substitutions, which are unchanged by erasing the square diagonal.
3. In the full elimination use an actual sample of (5) coupled to $W^0$ in (1) of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians) by adjoining the independent Gaussian $\mathsf P G$ in that projection. Their difference in operator norm is $\widetilde O(\epsilon)$ by (3) there and the norm of $D$. The full calculation has the same estimated baseline by (6) at $W^0$ independent of the operator in (5). In the sparse part of that calculation repeat the compression and test of §§3–4 of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance), using the same **unmodified** training-only comparison and unmodified diagonal in the cavity. No conditioning on the diagonal is used in the cavity. Relative to those estimates, the operator discrepancies cost only $\widetilde O(\epsilon)$ on each unit input in (7) there and in propagating errors. Changes to integrated site multipliers are bounded by step 2 above, so (8) there controls the change of the computed fields. Those estimates are simultaneous for arbitrary discrepancy arrays. They do not require the discrepancies to be independent of the cavity. Consequently the proof of (9)–(10) there is unchanged up to adding $\widetilde O(\epsilon)$ to (9). The full comparison traces still use the unmodified public calculations and both extra independent Gaussian names. The final comparison to the actual $m_{ij}$ costs this same additional accuracy. This proves (7) for the full elimination using the coupled (5).
4. Apply (5) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure) conditional now on the full history, including any missing diagonal data, for law (5). This yields (7) for the conditional calculation. No joint conditional law of the cavity and the completion in (5) has been assumed. The actual full elimination and its coupled completion have the stated high-probability estimates on the common probability space, which suffices. Uniformity on both circles follows by interpolation in the two angular variables at a fixed finite grid. Indeed after the innovation rotation the site fields, integrated tests and all finite operations in the conditional elimination are polynomial in the circle variables, with degree bounded independently of $n$. Equation (6) also permits arbitrary linear combinations of the initial fields by linearity. This proves (7).

### 4. Applying the marked Gaussian calculation

The needed analytic input is the marked integral calculation through (18) of [spiky interpolation](conditioned-matrices.md#spiky-interpolation). We explain explicitly why its use here allows parameter-dependent innovations and a two-dimensional rough readout. In that notation the $B$ and $D$ subscripts denote deleted and retained sites, respectively. The input assumptions for the calculation are private centering and exact reference Grams, polynomial growth and Lipschitz bounds with polylogarithmic site constants, the bound (7) above and the fixed-rank factorization in (5). All were verified above. Bounds on the polynomial number of marks and their fixed moment orders only increase the requested absolute accuracy.

For each model call use independent standard site variables $\bar y_j,\zeta_{j1},\zeta_{j2}$ in the site reference. Define the original independent $y_{j0},y_{j1},y_{j2}$ by inverse orthogonal rotation. In the plane $0,a$ use first row $(t_a,s_a)$ and second row $(-s_a,t_a)$, and use the remaining coordinate unchanged. Thus the input fields and readouts use parameter-independent reference variables, and by (4) all remaining response expressions are polynomial in the circle parameters with coefficients in parameter-independent local fields. This includes the extra marks of $\mathcal R$ from §2 and their integrated moments. For the raw score list use the union of the coefficients of each of its ordinary site products and each of its deterministic-column products in these parameters, centered at each site. Its dimension stays fixed and all raw site bounds in the cited proof hold. All required linear forms $u_j,\tau_j,z_j,C,T$ in that proof are now allowed polynomial dependence on the parameters. Their block covariances and orthogonality are precisely the original ones at each parameter by the orthogonal rotation. In particular an inverse unit Gram in a leading block remains unit and no inverse of a nuisance score covariance is needed. Empirical Gram expansions remain about identity by §2. Polynomiality of the ratios and fixed Taylor coefficients preceding (7) of that proof is unaffected.

In the auxiliary Gaussian construction (8) there, take all three channels for every removed-site response and the same Euclidean subspace $E$ of deterministic column restrictions on $B$ in each channel, using the union of all those columns. Unused projected outputs may be included as additional independent coordinates. The space has fixed dimension. In the rotated variables the Gaussian $Y$ and the actual argument $z$ for these projections are independent of the parameters, and the embedding into deterministic $y$ score coordinates is linear with polynomial coefficients. The prescribed $h_j$ arrays on $B$ are parameter-independent in these variables. The auxiliary Gaussian covariance on the ordinary coordinates is that of the enlarged ordinary raw list on $B$. The ordinary terms from (4) are linear combinations of this enlarged list. Thus the covariance restoration, including the orthogonality of leading deterministic and ordinary blocks, holds for every parameter pair by exactly the same sitewise zero pairings as for one simulation. The shift test bound (12) there is unchanged. The exponent square $\|z\|^2$ and its integration estimate (13) use this fixed number of real Gaussian coordinates. The outer truncation boxes can use the enlarged list, uniformly for the two circles.

Replace the scalar $T$ in that calculation by the two readout forms and the test by $\Psi(r_1,r_2)=\psi(r_1)\psi(r_2)$. The joint mean bound and covariance approximation (9) there use only scalar linear combinations of $Y,T$ and are given here by (7), with comparison variance $\lambda^2 I_2$. The proof of the inverse bound (10) there is the same Schur complement argument on this fixed-dimensional list. In the marked Gaussian expansion (14)–(17) there, all marginal differentiations are on this enlarged fixed-dimensional nonsingular marginal, keeping the test unchanged. The product test has polynomial size and Lipschitz bound, and the same property after truncation on any polylogarithmic box. Its derivatives are never requested. All marks and all coefficients of the resulting derivative operators are polynomial in the parameters after the above choice of raw list. The cutoff, intermediate inverse bounds and error estimates need only be uniform, since the cutoffs are removed before extracting polynomial coefficients.

For specificity, the resulting disintegration (18) there integrates over $(r_1,r_2)$, and its only leading marginal covariance inverse is for $(Y',T_1X',T_2X')$ with comparison matrix $\operatorname{diag}(I,\lambda^2 I_2)$. The standard triangular constraint inverse before this step is polynomial and uniformly bounded up to logarithms. Conditional means and covariances of all other factors are affine or polynomial by Gaussian regression using just this marginal inverse. Each fixed derivative at zero of the smooth likelihood ratio and the Gaussian density introduces polynomial factors in these quantities and the integrated arguments. Truncating the latter to large logarithmic boxes and removing the score cutoff has negligible cost: at $b=0$ the marginal density divided by $\phi_I(z)$ is bounded by a constant times a centered two-dimensional normal density with variance $2\lambda^2 I_2$ on the outer box for $z$, by (7) and completion of squares. For the cutoff removal integrate over the independent reference $B$ variables and take $z$, the projected $a_j$, and all remaining needed arguments in boxes of logarithmic powers smaller than the cutoff power by sufficiently large fixed margins. Their tails beat every inverse polynomial using the same density bound on the larger outer set and the concentration of the independent reference projections. On these smaller boxes the Gaussian conditional means are inside the inner cutoff by the same margin and all conditional covariances are polylogarithmic, so the cutoff tails, including its fixed derivatives, cost $\nu$. The cutoff power is chosen sufficiently large for those estimates before choosing the larger outer set controlling the initial likelihood. The relative Taylor errors in the smooth factor ratio through any prescribed fixed order integrate against the same bounds. This uses only the uniform derivative remainder of that ratio on the cutoff and polynomial growth of fixed Gaussian moments.

Now expand the inverse and the marginal density about mean zero and covariance $\operatorname{diag}(I,\lambda^2 I_2)$. The discrepancy has norm $O(n^{-\eta})$ for a fixed $\eta>0$ up to polylogarithmic losses by (7) and the $B$ ordinary covariance restoration. The mean discrepancy has this bound on the outer parameter box by the same forcing estimate. Each additional power in the Taylor expansion gains this fixed inverse power up to logarithms, since the comparison inverse is at most polylogarithmic. Equivalently expand the density ratio on the logarithmic boxes via the log determinant and the exponential. Outside boxes use the Gaussian tails just described, including the finite polynomial moments of the Taylor terms. Thus the resulting integral to any fixed absolute precision is polynomial in the circle parameters. The retained Gaussian density and two rough tests are independent of those parameters, and Gaussian moments of the regressed variables preserve polynomiality. Integration over $B$ uses parameter-independent variables, with the actual $h_j$ there unchanged. No derivative of a site maximum on $B$ occurs. All polynomial degrees are bounded independently of $n$.

This proves the asserted approximation for the product test with the extra marks under (5). The constants can be taken uniform over good hidden histories. Taking expectation over those histories preserves polynomiality. If desired one can first interpolate the approximation on a fixed trigonometric grid to bound its coefficients by fixed multiples of the maximum of the kernel and the error, since integration on a circle only needs the trigonometric restriction of the polynomial. The original kernel is invariant under either sign change of $s_1,s_2$ by the symmetries of $Z_1,Z_2$. Average over both signs, then replace $s_i^2$ by $1-t_i^2$. This yields exactly the polynomial approximation in (1). By §1 the cutoff (2) follows.

### 5. Relative noise at the true scale

With $Z$ an independent standard scalar set $v_0=\operatorname{Var}\psi(\lambda Z)$. Then for some fixed $\delta'>0$ and every $A$,
$$
  \mathbb E\operatorname{Var}_{\rm fresh}(\psi(T)\mid W^0,\text{history})
                  =(1+O(n^{-\delta'}))\mathbb E v_0+O(n^{-A}).
                                                                    \tag{8}
$$
Take both parameters at $t_i=1,s_i=0$, and use the **nonnegative**
$$
                 F=\tfrac12(\psi(T_1)-\psi(T_2))^2 .
$$
Under (3) its expectation is the left side of (8). In the proof of Proposition 2 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians) the exact likelihood is $1+\widetilde O(n^{-1/4})$ on events with failure $\nu$ under both laws. Hence passage to (5) without extra polynomial marks changes the expectation by only this relative amount and a negligible absolute amount. The latter follows from $F\le 8n$. For law (5) use the unmarked two-run calculation of §4 above at these fixed parameters. Its leading integral is precisely $v_0$ under two independent normals of common variance $\lambda^2$. Every other term has at least a fixed inverse-power gain by the estimate following (19) in the spiky interpolation result: a positive marked expansion order, deleted-site shift or covariance order, regular likelihood ratio order, or mean and covariance perturbation order. None of these gains depends on the requested final accuracy. On the inner pair of normal boxes all polynomial multipliers have polylogarithmic size after extracting that gain. Nonnegativity bounds the remaining integral by $v_0$ times those losses, with negligible absolute tail. This proves (8) after reducing $\delta'$ to absorb logarithms.

Equations (2) and (8) are the two conclusions needed from observable interpolation. They depend only on the two-run marked calculation, the conditional likelihood comparison and finite Hilbert interpolation. In particular a Gaussian overlap bound for the rank-$O(n)$ deletion on the residual matrix space is unnecessary. In the application to actual clipped means, a diagonal-independent clipped target is unchanged by the deletion on every fresh assignment. Thus the usual restoration of $\rho^2$ and the coupling to the original grid apply also to (8).

<a id="diagonal-wick-work"></a>

## Wick work with formally absent diagonals and exact leaf elimination

We extend [hidden-shift Wick contractions](contractions.md#hidden-shift-wick-contractions) to the conditional law in [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians). We also remove the extra power of width for graphs with leaves when the observed data supply further public products. These are the two issues needed to use the interpolation in [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation) on model words without cutting a matrix multiplication.

### 1. Conditional law with a missing diagonal

In the notation of (1)–(5) of the hidden-shift theorem, allow some names to have $X=W^0/\epsilon$ with
$$
     W^0=K+D+\epsilon(\mathsf Q-\mathsf P)G,\qquad
     \mathsf Q H=Q_L H Q_R,\quad
     \mathsf P=\Pi_{\operatorname{ran}(\mathsf Q\mathsf D)},
     \qquad D=\mathsf Q\operatorname{diag}(d),
                                                                    \tag{1}
$$
and all bounds in Proposition 1 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians). The data determining this conditional law are hidden, the table $X$ itself visible. The Wick convention remains iid standard entries **including** that diagonal. For each name write $\Pi=I-\mathsf Q+\mathsf P$ on the matrix space. It is an orthogonal projection. Equation (2) of that note implies
$$
          \|\Pi-(I-\mathsf Q)-\mathsf D\|_{\rm HS}^2=O(1),\qquad
               \|D\|_{\rm op}=\widetilde O(\epsilon),
                        \quad\|D\|_*=O(1).                        \tag{2}
$$

**Proposition.** The theorem (5) of hidden-shift Wick contractions, including its work, accuracy and uniform implementation, holds with (1) at any subset of names, under the same assumptions on the ordinary weights, additional ports and spare exponent $h$.

**Proof.** The color split and unused table argument in §2 there hold for an arbitrary orthogonal projection on matrix space. They use only the orthogonal decompositions of the Gaussian covariances. In particular, after the same conditioning, the remaining table residuals are independent $\sqrt p\,(I-\Pi)G_j$, the mean is $m=(K+D)/\epsilon$, and the imaginary-shift representation and matching holomorphic moments are unchanged.

Each normalized complex shift
$$
         T_j=\epsilon(m+\Pi Y_j+\mathrm i\sqrt p\,\Pi H_j)
$$
now decomposes as $T_j^0+E_j$, where $T_j^0=K+\epsilon(I-\mathsf Q)(Y_j+\mathrm i\sqrt p\,H_j)$ has fixed rank and operator norm $\widetilde O(1)$, and
$$
           \|E_j\|_{\rm op}=\widetilde O(\epsilon),
                         \qquad \|E_j\|_F=\widetilde O(1)
                                                                    \tag{3}
$$
outside probability $\nu$. This follows from (2) and (3) of the diagonal lemma, or by writing $\mathsf P H=\mathsf D H+(\mathsf P-\mathsf D)H$ and using the bounded Hilbert-Schmidt norm on the last term. The same estimates hold for all fixed moments with the indicated losses. The maxima of $T_j$ are $\widetilde O(\epsilon)$ by the original entry bounds and Gaussian concentration. The normalized unused matrix $B_b$ of the hidden-shift proof has polylogarithmic operator norm by its Gaussian covariance and a fixed net argument. These bounds give the same Poincaré estimate in (7) there, since the Frobenius operator norm of the linear Gaussian part is still $O(\epsilon)$.

For a fixed nonempty path word $P$ with ordinary diagonal factors on internal vertices, the product $P(T^0)$ has bounded rank and differs in operator norm from $P(T)$ by $\widetilde O(\epsilon)$ by (3). Therefore the observed $P(B_b)$ is within maximum error $\widetilde O(\epsilon)$ of $P(T^0)$, by the same moment and concentration argument in §3 there. Apply the visible compression (8) of that proof with $P(T^0)$ as witness and produce the separated $C_P$. The residual deterministic kernel
$$
                       L_P=P(T)-C_P
$$
has polylogarithmic Frobenius norm and maximum $\widetilde O(\epsilon)$. When $P$ has length at least two it also has polylogarithmic nuclear norm, by writing the product with two Frobenius-bounded factors and using the separated bound for $C_P$. For length one take $C_P=0$. On a loop of length one its diagonal has ordinary $\ell^2$ norm $\widetilde O(1)$ by the Frobenius bound. We explain why this weaker statement suffices.

First treat scalar cycles, which have no ports and only degree-two vertices. Length at least two uses the preceding nuclear bound, including the final ordinary diagonal. For length one, a zero-residual cycle term is $\operatorname{tr}(\operatorname{diag}(w)T_j)$ where $w$ is a product of original ordinary weights. This term is polylogarithmic outside failure $\nu$. Indeed the deterministic part is bounded by the nuclear norm of $K+D$ and the maximum of $w$. For the random part take the estimate prior to the color conditioning. Each linear Gaussian summand has standard deviation at most
$$
                  C\epsilon\|\operatorname{diag}(w)\|_F
                                         =\widetilde O(1)
$$
since $\Pi$ is a Frobenius contraction. The weights on every unported cycle are fixed under the original conditioning and independent of the colors. This remains true after every recursion, since each new port is explicitly retained and vertices carrying any port are never interior to an unported word. The finite list of products permits simultaneous bounds. The event just described depends only on the projected color data, imaginary auxiliary data and original weights, hence remains independent of the unprojected residuals used in the norm.

For all positive-residual patterns, inequality (12) in the hidden-shift theorem is still valid. First omit the projection on each ordered residual slot. The unprojected coefficient map then has the displayed Frobenius estimate there by ordinary matrix multiplication of the intervening $T$ and unary factors. Reapplying the new projection $I-\Pi$ on the **output** tensor coordinates is a contraction, including after any transpositions. No two-sided factorization of this projection is needed. The scalar cycle estimate uses the same trace test of norm $\sqrt n$ in this argument.

For a nonscalar term in §5 there, every zero-residual loop except a length-one loop supplies the usual two ports by the nuclear bound. Give a zero-residual length-one loop just **one** port by the diagonal $\ell^2$ bound. To verify the matching inequality in (13), replace every positive-residual loop initially by two ports as before. After these replacements every vertex has nonloop degree plus ports at least three, or has effective degree two with a port. Indeed a vertex affected by the new one-port choice has a port. If its nonloop degree is positive this suffices, and otherwise it already had another loop or port, since a lone unported loop is a scalar cycle. Other vertices obey the original path condition. Therefore §3 of [the fractional matching estimate](graph-bounds.md#fractional-cover-and-work) applies with these initial counts. Turning nonloop edges into positive-residual paths and restoring positive-residual loops uses the same capacity argument as in (13). Positive-residual loops start at vertices of capacity zero and can increase it to at most one, paid by their individual factor $\epsilon$. We obtain the same bound (11), with precisely the original graph potential $M(H_*)$.

For the initial unsplit graph, including $k=0$, this also supplies the estimate of §4 of the hidden-shift proof. Expand every path by $C_P+(P-C_P)$ for the norm argument alone. There are polylogarithmically many terms and the preceding bound is at most polylogarithmic for each. Thus no bounded-rank expansion of $E_j$ is required. In the case $k=0$ the algorithm may return zero without computing any of the paths. Polynomial fourth moments and the exceptional-event argument there remain valid by the Gaussian bounds and finite polynomial guards.

The modified path estimates concern the norm proof only. Wick ordering still uses the same formal covariance, so the forbidden-pair identity, deficit counting, recursion, arithmetic and printing in §§6–8 there are unchanged. In particular the observed zero diagonal need not be filled by the estimator. This proves the proposition. $\square$

### 2. A spare power from a leaf

For a multigraph with no isolates write $\ell$ for the number of leaves and $q$ for the number of nonempty components with no leaves. Assume all vertex weights have polylogarithmic maximum and the coefficient in (4) of the hidden-shift theorem is $\epsilon^{e+h}$ with
$$
                           h\ge\ell+q.                             \tag{4}
$$
The following preprocessing uses actual normalized products on these weights and their successors. Assume these are available and the finitely many resulting **unnormalized** weight vectors have polylogarithmic maxima. Every nonempty resulting graph after preprocessing will have no leaves and $h'\ge1$.

Choose a leaf $x$ and write $y$ for its neighbor. Apply the identity for extracting one Wick slot,
$$
  :X_1 X_2\cdots X_e:
      =X_1:X_2\cdots X_e:
        -\sum_{j=2}^e C_{1j}:X_2\cdots\widehat X_j\cdots X_e: ,
                                                                    \tag{5}
$$
where $C_{1j}$ is the formal iid entry covariance and slot 1 is the edge $xy$. This follows by differentiating the Wick generating function. All other slots are retained in a single Wick product. Always remove isolated vertices by computing their unary sums divided by $n$ and subtracting two from the remaining exponent $h'$ per such sum. Each extracted scalar is then of polylogarithmic magnitude.

In the first term, summing $x$ together with its $\epsilon$ amounts to multiplying the current weight at $y$ by $W^0 w_x$ or $(W^0)^\top w_x$ as dictated by the orientation, with no change to $h$. A single isolated edge becomes a scalar of the above type paid by its two former leaves. Otherwise, if $y$ had degree two, the removed leaf is replaced by $y$. At higher degree we have lost a leaf and the component can contribute at most one new leafless component. Thus (4) persists.

In a pairing term let the corresponding endpoint pairings be $x=x'$ and $y=y'$ with an edge $x'y'$, allowing any repeated vertices compatible with $x$ a leaf and the edges distinct. Each matching enforces just these equalities by the formal covariance. Identify these endpoint classes, erase the two edges and multiply the weights in each new class. Before removing any isolates, $h$ increases by two. For the count, assign a vertex of degree $d$ the deficit $(2-d)_+$. The initial sum of deficits is $\ell$. A new isolate has deficit two, exactly its cost on removal. The touched components of the original graph yield at most two new components after identification and removal, including isolates. Indeed upon restoring one identified edge they are connected. This holds even when the matched edge came from a different component.

Here are all possible incidences.

* Suppose $X=\{x,x'\}$ and $Y=\{y,y'\}$ are distinct classes, each containing two vertices. A class of degrees $d_1,d_2$ becomes degree $d_1+d_2-2$, whose deficit is at most $(2-d_1)_++(2-d_2)_+$. Thus the two extra powers can pay for up to two new leafless components.
* Suppose $X,Y$ are distinct and $y=y'$. The deficit at $X$ still cannot increase. At $Y$ its increase is zero for original degree at least four, one at degree three, and two at degree two. At degree three the new component containing $Y$ has a leaf, leaving at most one new leafless component. At degree two $Y$ is isolated, so only $X$ can carry a surviving component. If that component is leafless, the new degree of $X$ is at least two. It lost at least one deficit unit from the former leaf $x$, paying for that component. If $X$ is isolated or carries a leaf there is no extra cost.
* If the endpoint equalities give a single merged class, the restored edge is a loop so the touched quotient is already connected without it. An isolate consumes two units and has no surviving component. A leaf consumes one unit and prevents a leafless component. At higher degree at most one leafless component is possible with no deficit. In every case the increase is covered by the extra two powers.

These possibilities are exhaustive because the second edge cannot meet $x$. Every untouched component retains its own count. This proves (4) in each term of (5), after removing the isolates.

Each term uses strictly fewer edges. Continue recursively until no leaves remain. Any nonempty terminal graph now satisfies $h'\ge q'\ge1$. This is exactly the hypothesis of §1 with no ports required beforehand. An empty terminal expression is evaluated exactly with bounded normalized scalars. The number of calls and products depends only on the original edge and vertex counts. All queries needed to compute the unary weights in this preprocessing can be appended before applying the conditional norm proof. They are independent of the algorithm's color draws. Dependence of these weights on the observed model itself is permitted provided the resulting conditional law is (1) or the complete-table law, and the stated maximum bounds hold.

### 3. Application to the observable coefficients

The graph rule (15)–(16) of [observable adjoints](adjoints.md#observable-adjoints) applies to the corrected observable calculation with no input frames. All the required positive private pivots are fixed on the good conditioning data. Thus (4) holds. In that rule the scalar multiplier outside a graph can be arranged to have magnitude $\widetilde O(\sqrt{v_0})$ where $v_0$ is as in (8) of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation). Use the expansion of the centered test $\psi-m_0$ with $m_0=\mathbb E\psi(\lambda Z)$, adding back this constant exactly on degree zero. All linear operations on the test leave a single integral of it against a polynomial times the density of $N(0,\lambda^2)$ at the final stage, with the polynomial coefficients separated if desired. Cauchy-Schwarz gives the bound. The usual higher absolute precision can be used to absorb all errors before these exact coefficients are formed. There is no division by $\sqrt{v_0}$.

Each unary weight derives from a product or cumulant of the underlying site fields, their local private Gaussian moments and the private empirical coefficients. This follows from the ordered endpoint expansion and the site partition identity of [partial smoothing](local-integrals.md#partial-smoothing). The changed readout contributes only further local factors of the same type. All remaining global factors from Gaussian translations, density integrals and the readout test may be left in the scalar multiplier. In particular the clamp location, which can have polynomial size in a row readout, need not appear in a unary factor. The unary weights and their finite products are continuous tame site calculations after the original recodings. Private pivot inverses have fixed positive margins, and all other global scalar inputs used in the unary calculations have polylogarithmic bounds. The leaf products in §2 are therefore a fixed finite list of appended queries of [Continuous queries after comparisons](../theorems/ADAPTIVE_QUERIES_WITH_COMPARISONS.md#continuous-queries-after-comparisons) and its extension in [observable site recoding](observable-inputs.md#observable-site-recoding), with the slow-side bounds of §3 there. They have polylogarithmic maxima on the original model. Erasing missing diagonal entries costs $\widetilde O(\epsilon)$ in operator norm and thus changes these calculations by at most $\widetilde O(\epsilon)$ in empirical second norm by the induction in §3 of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation). This retains polylogarithmic maxima. No additional positive margin needs to be imposed on an appended query, so the endpoint of the critical interval can be chosen independently of graph degree and approximation order.

Condition for graph evaluation on all these exact real products, after the original conditioning and before generating any colors. This is another fixed number of Gaussian observations on known vectors, since a zeroed-diagonal product can use the corresponding hidden full product when the initial diagonal and updates are in the conditioning. Proposition 1 of [diagonal private gaussians](diagonal-entries.md#diagonal-private-gaussians) therefore applies again with the larger frames. All dimensions remain bounded. The cutoff (2) of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation) was proved on the earlier data. We use the stronger conditioning only to bound the **evaluation error of a fixed-degree polynomial**, so no additional interpolation hypothesis on these larger frames is necessary.

The graph theorem can be made deterministic by the coupling in [deterministic hidden-shift contraction](contractions.md#deterministic-hidden-shift). Its off-diagonal block probe has conditional covariance bounded below even after fixing all projected diagonals, by (2) there. Indeed the matrix sum probe uses disjoint block row and column sets, so the rectangular part tested is unchanged by subtracting any diagonal before projection. Projection on either frame changes that rectangular block by a bounded-rank matrix. The orthogonal complement of that change retains at least $q-2r$ copies' worth of squared Frobenius mass for $q$ disjoint repeats and frame dimensions at most $r$, by the bound on the operator norm of the combined blocks. Thus the same extraction applies to (1) after the extra conditioning. All ideal weights for §1 are fixed under that conditioning. Coupling to a nearby independent-bit table uses the polynomial stability of the fixed-degree target polynomial and the threshold rounding in §8 of the hidden-shift proof, which need no independence of the supplied table errors. The extraction uses only the visible off-diagonal digits. In the absence of any needed dense model table, no color calculation is needed.

For a fixed order the preprocessing has $\widetilde O(n^2)$ work, size and printing. It uses a fixed number of ordinary matrix-vector products, local products and scalar reductions, all with polynomial amplification. Every remaining terminal graph has the same accuracy and upper cost from §1. In particular it can use the improved schedules in [pathwidth after concentrated observations](graph-bounds.md#pathwidth-after-concentrated-observations) because the potential and the retained operations are unchanged. Conditioned on the larger history, the graph errors multiplied by their external coefficients have squared norm at most $\widetilde O(v_0 n^{-k-1})$ plus arbitrary absolute transfer error. Taking expectations and restoring the scale $\rho^2$, use (8) of [pairwise private interpolation](diagonal-entries.md#pairwise-private-interpolation) and the clipped real-to-grid coupling. Every formal diagonal replacement and each harmless site replacement leaves the clipped real function unchanged pointwise. By [regular](../definitions/REGULAR.md) the absolute transfer error can be taken below the target. Thus in this dense case the resulting mean squared error is $\widetilde O(V_n n^{-k-1})$, with deterministic printing and size $\widetilde O(n^{2+\lceil k/2\rceil})$.

An essential model square supplies $t_I=\Omega(n^2 b)$ by §4 of [observable site recoding](observable-inputs.md#observable-site-recoding) and the formal word convention. The threshold, small budget, finite widths and clipping therefore use the usual [estimator](../definitions/ESTIMATOR.md) accounting of §8 of [all rate half budget](prediction.md#all-rate-half-budget), with no training advice here. At the large budgets the same algorithms work even when no whole matrix-product operand is cut in the visibility argument. The only word-access assumption in this dense branch is original formal inference at arbitrary **model word** assignments with the prescribed uniform arithmetic approximation and path pruning.
