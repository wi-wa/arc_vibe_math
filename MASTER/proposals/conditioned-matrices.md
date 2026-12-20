# Transferring the polynomial to a conditioned matrix

[Master](../../MASTER.md) · **Proposed proof**

The analytic step compares the polynomial computed with independent Gaussian matrices to its value at the actual trained model.

1. [Conditional Gaussian closure of backward eliminations](#backward-gaussian-closure)
2. [Covariance and sensitivity along the full observable interpolation](#unconditioned-spike-covariance)
3. [Polynomial interpolation despite concentrated Gaussian observations](#spiky-interpolation)

Section and equation numbers are local to each argument.

<a id="backward-gaussian-closure"></a>

## Conditional Gaussian closure of backward eliminations

This note proves adjoint covariance and forcing identities for an inference program with possibly spiky hidden observations. The argument works with arbitrary fixed deterministic site columns. It uses conditional Gaussian exposure of **backward** probes, independent of the private reference arguments. The result is for analysis, with no computation of these probes required. Additional applications include a quantitative trace estimate with no convergence assumption on the empirical law.

### 1. Setting and statement

Use the private fields of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), (1), empirical norm on columns, private integration $P_i$ and $D=[n']\setminus B$, where $B$ contains the extra sites and has size at most $n^{1-\tau}$ for fixed $0<\tau<1$. The normalization is $n$ and $n'=n+O(1)$. Write $(a,b)_D=n^{-1}\sum_{i\in D}P_i(a_i b_i)$ and $\|g\|_D^2=(g,g)_D$ for fields. The finite schedule of private calls is denoted by $j$, with $I$ the model calls. For each oriented model name let $\Pi^j$ be the fixed orthogonal projection on the deterministic frame on the **opposite** side of the current query, $Q^j=I-\Pi^j$, and $\Pi_{\rm in}^j,Q^j_{\rm in}$ the analogous input-side projections. All frame ranks are bounded by a fixed constant. Use the conditional law
$$
       W_{\bar o_j}=K_{\bar o_j}
                +\epsilon Q^j_{\rm in}G_{\bar o_j}Q^j,\qquad
                     \epsilon=n^{-1/2}.                            \tag{1}
$$
These are transpose operators relative to the query orientations. There is one independent standard Gaussian table per name, transposed for the opposite orientation. Operators $K_o$ of fixed rank and operator norm $\widetilde O(1)$, all frame data and the private site reference functions are held fixed. Assume the site second norms of $h_j,R_j,o$ and all further fixed fields mentioned below are bounded by powers of the logarithm uniformly in the site. Higher moments of the finitely many relevant products can be covered by the same assumption. All constants are independent of the realization of the hidden tables $G$. The private reference law has exact orthonormality of the inputs in each orientation under $(\, ,\,)_{[n']}$ and $m_{ij}=(h_i,y_j)_{[n']}$ for opposite pairs. Write $f_{ij}=P(h_i y_j)$ as a deterministic column, zero when $i\le j$.

Allow fixed finite-rank maps on the site fields at each step of the form
$$
       \mathcal D_jg=\sum_{a=1}^{A_j}(g,y_j F_{ja})_D\,J_{ja}
                      +(g,z_j)_D\,L_j,\qquad
                 z_j=(y_j^2-1)/\sqrt2 .                            \tag{2}
$$
Here $F_{ja}$ uses only prior arguments and satisfies $P_i F_{ja}=0$ at model calls. The fields $J_{ja},L_j$ use no arguments later than $j$ and are orthogonal to $y_j$ conditionally on each site at model calls, meaning $P_i(J_{ja}y_j)=P_i(L_j y_j)=0$. All displayed fields have the same uniform polylogarithmic second norms. In particular (2) covers the private terms in (5) of [observable adjoints](adjoints.md#observable-adjoints), taking the inner products against the current field over $D$ and restricting the corresponding output fields to $D$. More explicitly with its notation these terms are the sitewise centered version of
$$
 (g,y_j H_o)_D(R_o h_j-H_o R_j)
       +(g,y_j R_s')_D H_s h_j +(g,z_j)_D h_j^2/\sqrt2 .
$$
The model centering of $H_o,R_s'$ gives exactly the orthogonality required. The coefficients inside $R_s'$ can be fixed at their full reference values.

Choose a deterministic centered field $g_{\rm in}$ on $D$ of site second norms $\widetilde O(1)$ and columns $b_j=P_B b_j$ for $j\in I$. Let $\alpha\in\mathbb R$. Define two eliminations starting at $g=\alpha g_{\rm in}$, processing all calls in decreasing order. At a fresh call use only $g\leftarrow g+\mathcal D_j g$. At a model call form $p_j=b_j+P_D P(g y_j)$ **before** either update and use one of
$$
 \begin{array}{ll}
 \text{conditional} &
 g\leftarrow g+\mathcal D_jg+
             h_j K_{\bar o_j}p_j-R_j\Pi^j p_j,\\[2pt]
 \text{full} &
 g\leftarrow g+\mathcal D_jg+
             h_j W_{\bar o_j}p_j-R_j p_j .
 \end{array}                                                       \tag{3}
$$
Only the $D$ coordinates of $g$ are used. Write the two $p_j$ lists as $p_j^K,p_j^W$, and outputs $g^K,g^W$. Define
$$
 \begin{split}
    \mathcal V_K&=\|g^K\|_D^2+
               \sum_{j\in I}\|P_B Q^j p_j^K\|_2^2,\qquad
     \mathcal V_W=\|g^W\|_D^2,\\
     d_j^K&=P_B\left(K_{\bar o_j}p_j^K
             -\sum_{i>j,\ o_i=\bar o_j}m_{ij}\Pi^i p_i^K\right),\\
     d_j^W&=P_B\left(W_{\bar o_j}p_j^W
                    -\sum_{i>j,\ o_i=\bar o_j}m_{ij}p_i^W\right).
 \end{split}                                                       \tag{4}
$$
The $d_j$ describe coefficients of external $B$-supported input arrays when deterministic score tests insert the actual $B$ contribution. The quadratic forms are the corresponding variances using independent site Gaussian scores on $D$ and independent response normals on $B$.

**Lemma.** In (1) outside probability $\nu$, uniformly over $|\alpha|^2+\sum\|b_j\|_2^2\le1$,
$$
             |\mathcal V_K-\mathcal V_W|
                   +\sum_{j\in I}\|d_j^K-d_j^W\|_2
                      \le\widetilde O(n^{-\tau/8}).                 \tag{5}
$$
The fixed empirical fields, frames and factors can depend on any conditioning variables independent of $G$. One may require the estimate for all $B$ of the indicated sizes simultaneously, even with a different prescribed set of deterministic fields for each $B$. No lower bound on the site support of a frame vector is assumed. Fixed polylogarithmic bounds may be replaced by $n^a$ for sufficiently small $a>0$ at a loss of $n^{C a}$ in (5), where $C$ depends only on the finite schedule.

### 2. Gaussian exposure in reverse order

Fix one supported tuple and $B$ for now. On the spectral norm event of (1), $\epsilon G_o$ and $W_o$ have polylogarithmically bounded operator norms. All $p_j$ and all intermediate $g$ have polylogarithmic empirical norms by Cauchy-Schwarz and the stated site bounds. Define
$$
                   x_j=Q^j p_j^W .
$$
Reveal the raw products $\epsilon G_{\bar o_j} x_j$ in descending order. They determine all required projected products in (1), so each $x_j$ is known at the time of its exposure. Orthogonalize $x_j$ against retained earlier inputs for that oriented name, retaining only a nonzero residual. Write
$$
    x_j=\sum_{r\ge j,\ o_r=o_j}\gamma_{jr}H_r,\qquad
    \widehat a_j=\sum_{r\ge j,\ o_r=o_j}\gamma_{jr}a_r .
$$
Here $H_r$ are retained empirically orthonormal residuals and $a_r$ are independent standard normal columns in the Gaussian exposure, with unused columns on skips and omitted coefficients set to zero. The independent standard columns at skipped positions may always be generated as well. In particular $\sum_r\gamma_{jr}^2=\|x_j\|_2^2$ without any inverse bound. For a retained $r$,
$$
 \epsilon G_{\bar o_r}H_r
       =a_r+\sum_{l>r,\ o_l=\bar o_r}\kappa_{rl}H_l,\qquad
 \kappa_{rl}=[\epsilon G_{\bar o_l} H_l,H_r]-[a_r,H_l] .           \tag{6}
$$
Sums over basis indices use only retained calls. This is the conditional projection formula with the chronological order reversed. Each new $a_r$ is independent of all preceding directions, hence its brackets with previously retained $H_l$ are centered conditional normals of variance $1/n$.

Write $\epsilon G_{\bar o_j}x_j=\widehat a_j+
\sum_{l>j,\ o_l=\bar o_j}\zeta_{jl} H_l$. For any such $l$ one has
$$
 \begin{split}
 \zeta_{jl}
    &=[\epsilon G_{\bar o_l}H_l,x_j]-[\widehat a_j,H_l]\\
    &=[a_l,x_j]
        -\sum_{r>l,\ o_r=o_j}\gamma_{jr}[a_l,H_r]
        -\sum_{j\le r<l,\ o_r=o_j}\gamma_{jr}[a_r,H_l].             \tag{7}
 \end{split}
$$
Indeed in (6) for $\epsilon G_{\bar o_l}H_l$, the coefficient on each $H_r,\ r>l$ is $[a_r,H_l]-[a_l,H_r]$, since all prior opposite directions in the raw answer on $H_r$ are perpendicular to $H_l$. The first term cancels its counterpart from $[\widehat a_j,H_l]$. This proves (7) even for skipped $j$, by the $x_j$ expansion. Every bracket in the last two sums involves an innovation independent of the direction, so those sums are small. Projecting the result by $Q^j_{\rm in}$ preserves these $H_l$ and changes $\widehat a_j$ negligibly in the norm below, since the fixed frame has bounded rank.

Put $\Delta=n^{-\tau/8}$ and write $O_\Delta$ for a quantity of size $\widetilde O(\Delta)$, using empirical second norm for columns and site norm for fields. Except on probability at most $C\exp(-n^{1-\tau/4}/b^C)$, the preceding independent-projection brackets are $O_\Delta$. We may impose simultaneously
$$
 \begin{split}
   [a_i,v]&=O_\Delta,\qquad
   [a_i,a_l u]=\mathbf1_{i=l}[1,u]+O_\Delta,\\
   \|P_B a_i\|_2&=O_\Delta,                                       \tag{8}
 \end{split}
$$
for a fixed finite list of deterministic columns $v$ of empirical norm $\widetilde O(1)$ and $u$ of maximum $\widetilde O(1)$. Gaussian linear tails prove the first estimate. The second follows by the quadratic-form bound in §5 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), and the third by a chi-square estimate since $|B|/n\le n^{-\tau}$. The lists used below comprise the fixed-rank operator and projection directions, $p_j^K$ and the deterministic fields $g^K$ paired with the fixed site functions, and their products with the finitely many bounded site coefficients. Columns in the first list need only empirical second bounds. In particular the $O_\Delta$ errors for products against Gaussian innovations hold even when those directions have individual entries of order $\sqrt n$. Linear combinations with the bounded, possibly adaptive coefficients $\gamma$ are allowed throughout by deterministic substitution after (8).

### 3. Cancellation of the transpose corrections

We prove by descending induction that at each model call
$$
 \begin{split}
   p_j^W-p_j^K
       &=c_j+O_\Delta,\qquad
                   c_j=\sum_{i>j,\ i\in I}P_D f_{ij}\widehat a_i,\\
   W_{\bar o_j}p_j^W
       &=K_{\bar o_j}p_j^K + \widehat a_j+
              \sum_{i>j,\ o_i=\bar o_j} m_{ij} x_i+O_\Delta .       \tag{9}
 \end{split}
$$
In addition, at **all** calls $\mathcal D_j$ applied to the two incoming fields gives a difference $O_\Delta$. By (8) the first line of (9) implies
$$
  \Pi^j(p_j^W-p_j^K)=O_\Delta,\quad
  K_{\bar o_j}(p_j^W-p_j^K)=O_\Delta,\quad
  x_j=Q^j p_j^K+c_j+O_\Delta .                                    \tag{10}
$$
These use bounded-rank deterministic subspaces, regardless of their pivot conditioning.

Before any current call $j$, substitution of (9)–(10) for all later model calls and the inductive estimates at the later fresh calls give the incoming field difference on $D$ as
$$
 \sum_{i>j,\ i\in I}\left(
     \widehat a_i h_i-x_i y_i
       - x_i\sum_{l\le j,\ o_l=\bar o_i}m_{il} h_l\right)+O_\Delta. \tag{11}
$$
Indeed the difference in each $-R_i$ term is $-x_i R_i$ up to (10). Each term $-x_i m_{il}h_l$ for $i>l>j$ cancels the opposite correction in (9) at call $l$. For the private correction (2) applied to (11), the terms with $y_i$ vanish by independence from all fields through $j$, and those with $h_l$ for $l\le j$ vanish since they use no current innovation. The remaining pairings with $\widehat a_i h_i$ have order $O_\Delta$ by the first bound of (8) applied to the integrated deterministic site coefficients. This proves the private correction estimate, including at a fresh call. At a model call, multiplying (11) by $y_j$ and integrating privately gives precisely the first line of (9), by the same chronological zeros and by $P(h_i y_j)=f_{ij}$.

Finally in (7) use (10), (8) and the first line just proved. For a previous opposite $l$,
$$
         [a_l,x_j]=
            \sum_{i>j,\ o_i=\bar o_j}m_{ij}\gamma_{il}+O_\Delta .
$$
In detail $[a_l,Q^j p_j^K]=O_\Delta$ and
$[a_l,P_D f_{ij}a_r]=\mathbf1_{l=r}[1,P_D f_{ij}]+O_\Delta$.
For $r=l$ this pairing only occurs when $o_i=o_l$, and then $[1,P_D f_{ij}]=m_{ij}+O_\Delta$ by the size of $B$ and the uniform site bounds. Inserting this in (7) and summing over $H_l$ reconstructs the indicated $x_i$ terms in (9). The other terms of $W_{\bar o_j}p_j^W$ follow from (1),(10), with the fixed projection on $\widehat a_j$ negligible by (8). This closes the induction.

### 4. Norms and forcing

Taking the $B$ restrictions in (9), the difference $d_j^W-d_j^K$ equals
$$
       P_B\left(\widehat a_j+
          \sum_{i>j,\ o_i=\bar o_j} m_{ij}
                     (x_i-p_i^W+\Pi^i p_i^K)\right)+O_\Delta
         =O_\Delta                                                \tag{12}
$$
by (8),(10). To compare the norms put $A=\sum_{i\in I}\widehat a_i h_i$ on $D$. At the end (11) and (10) give
$$
 g^W=\left(g^K-\sum_{j\in I} (Q^j p_j^K)y_j\right)
                      +\left(A-\sum_{j\in I}c_j y_j\right)+O_\Delta .
                                                                    \tag{13}
$$
Within each parenthesis the subtracted terms are the mutually orthogonal components along fields of the form $v_i y_{j,i}$ on $D$. For the second this is the definition of $c_j$ and chronology. For the first, the coefficient of $y_j$ in the conditional field immediately before the step is $P_D p_j^K$, the subtraction of $R_j\Pi^j p_j^K$ removes $P_D\Pi^j p_j^K$, and the other corrections are orthogonal to $y_j$ by hypothesis and (2). Earlier calls do not use $y_j$. The two parentheses are orthogonal up to $O_\Delta$ by (8), since all inner products of a deterministic bounded-norm field with $A$ reduce to linear brackets of Gaussian columns. Also
$$
       \|A\|_D^2=\sum_{j\in I}\|x_j\|_2^2+O_\Delta,\qquad
       \|x_j\|_2^2=\|Q^j p_j^K\|_2^2+\|c_j\|_2^2+O_\Delta .
$$
For the first equality use the second bound of (8) with $u=P_D P(h_i h_j)$. The shared innovation indices require the same orientation, and the full Gram of those inputs is identity. The omitted sites cost $\widetilde O(n^{-\tau})$. The diagonal sums of squared coefficients $\gamma$ give the norms of $x_j$. The second equality follows from (10),(8). Substituting in (13) proves
$$
       \|g^W\|_D^2=\|g^K\|_D^2+
            \sum_{j\in I}\big(\|Q^j p_j^K\|_2^2-\|P_D Q^j p_j^K\|_2^2\big)
             +O_\Delta=\mathcal V_K+O_\Delta .
$$
This proves (5) for the fixed tuple.

For uniformity, use a $1/8$-net in the unit ball of $(\alpha,b)$ with $\exp(O(1+|B|))$ points. The expressions in (5) are a quadratic form and norms of linear maps. The net controls their suprema within a constant factor. The conditional Gaussian simulations used above to prove the probability bounds need not agree between the points, since (5) concerns the original random matrices and each failure bound is for their actual common marginal. The total number of required choices including $B$ is at most $\exp(O(n^{1-\tau}\log n))$, absorbed by the error probabilities in (8). This proves the lemma. For polynomial bounds $n^a$, all losses enter via finitely many multiplications and finite sums or norm estimates. In (8) normalize each deterministic test by its prescribed bound before using the same Gaussian tail. This loses at most a fixed factor $n^{Ca}$ in the final estimates. $\square$

### 5. A trace consequence with arbitrary fixed private coefficients

Suppose the matrix in the full calculation, conditional on the fixed fields, has law (1). Add independent site columns $u_j$, centered jointly Gaussian with covariance $\Gamma_{ik}$ within an orientation and zero across orientations, correlated only at the same site and independent of (1). Assume $\|\Gamma\|\le1$. For this paragraph use as input to (3) $g_{\rm in}=\sum_{i\in I} u_i h_i$ restricted to $D$, with $\alpha=1$ and $b=0$. Then with negligible failure,
$$
 \begin{split}
         \|g^W\|_D^2&=\operatorname{tr}\Gamma+O_\Delta,\\
        [v,p_j^W]&=\sum_{i>j,\ i\in I}
                     \operatorname{Cov}(v,u_i)[1,P_D f_{ij}]+O_\Delta.
 \end{split}                                                       \tag{14}
$$
In the second line $v$ is any additional jointly Gaussian test column of bounded variance, independent across sites and of the matrix, with the covariance on the right taken at one site. All fixed reference fields are independent of these added Gaussian seed columns under the conditional law.

Indeed condition on $u,v$ and apply the proof above, allowing the first estimate of (8) against $v$ times each deterministic multiplier $P_D f_{ij}$. In the conditional calculation all pairings of $g_{\rm in}$ in (2) are $O_\Delta$, and $P_D P(g_{\rm in}y_j)=\sum_{i>j}P_D f_{ij}u_i$ has projections of order $O_\Delta$ on each fixed finite-rank frame or right factor of $K$. This uses the ordinary Gaussian estimates on $u$ against deterministic columns. Induction in (3) shows that $g^K=g_{\rm in}+O_\Delta$ even at each intermediate position, and $p_j^K=\sum_{i>j}P_D f_{ij}u_i+O_\Delta$. In particular $P_B Q^j p_j^K=O_\Delta$ and the norm of $g_{\rm in}$ squared is $\operatorname{tr}\Gamma+O_\Delta$ by (8) on the $u$ columns. The first line of (14) follows from (5). The second follows from (9) since all brackets of $v$ with the new Gaussian contributions are $O_\Delta$ by the added linear tests and the joint moments of $v,u$ give the displayed main terms.

The estimates (14) also hold if the left sides are replaced by their expectations over the auxiliary $u,v$ **given the actual realized full matrices**. On the event of bounded operator norm, these are quadratic forms with fixed-length products of operators and deterministic diagonals, and a finite number of bounded-rank operators of polylogarithmic norm from (2). The norm of the quadratic form in the normalized expression is $\widetilde O(1/n)$, so concentration about that conditional expectation holds to $O_\Delta$ with negligible failure by the same Gaussian quadratic-form bound. Intersect with (14). Only finitely many covariance basis choices are required for this consequence, by linearity of the conditional expectations in the auxiliary covariances. This proves the quantitative trace estimates without any passage through limiting empirical distributions.

<a id="unconditioned-spike-covariance"></a>

## Covariance and sensitivity along the full observable interpolation

This applies [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure) with the Gaussian comparison of [sparse gaussian observability](transfer.md#sparse-gaussian-observability) and, crucially, the **quantitative trace** version in §5 of the closure lemma. It proves that a formal matrix interpolation with **no observable frame** has the same leading Gaussian law on the sparse sites and the corrected readout up to a fixed inverse power. The accuracy here is needed at a fixed small critical rate, not solely when the rate is an inverse power of width.

### 1. External observations and corrected summand

For now suppose the exact real trained inference model is supplied. Use its unpadded public means and products as in (4)–(5) of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md), with the usual fresh private construction. Use $W$ for the full trained normalized matrices. Record every public answer on an input $\mu$ as an external observed array $W\mu$. At a **formal** matrix $W'$ compute the inference with these same supplied arrays, using $W'h_j$ for the private answers. Thus on a raw input $f_j$ use the observed $W\mu_j$ plus the known linear combination of private answers from its private orthogonalization. The private input is always formed by subtracting the same observed mean and the earlier private components before dividing by the positive pivot. All original skipped identities are pointwise under this replacement, since the same public values are used even as the private responses vary. The calculation agrees with true inference when $W'=W$. Agreement away from that point is unnecessary. The site reference remains exactly centered for private model inputs even when no public observations are imposed as Gaussian constraints on $W'$.

Use the private corrections $\mathcal D_j$ in (2) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure), with its explicit formula from observable adjoints. In this paragraph take all sites for the inner products. Starting at the original centered output summand $g=o^\circ$, run the full update in (3) of that lemma with $b_j=0$ on all sites. In particular at a model call $j$ compute $p_j=P(g y_j)$ and observe $t_j=W_{\bar o_j} p_j$ **without** any orthonormalization. The update adds $\mathcal D_jg+h_j t_j-R_j p_j$. At a fresh call add only $\mathcal D_jg$. Denote the final field by $g_{\rm base}$ and its squared site norm by $\lambda^2$. Use the corrected summand
$$
                       o'=o+\sum_{j\in I}(h_j t_j-R_j p_j).        \tag{1}
$$
Here $p_j,t_j$ too are fixed external observations at all formal $W'$. Each summand added has zero conditional private mean at the reference site. In the true calculation at $W'=W$, the total sum of each correction vanishes by transposition. Thus the real clipped target is unchanged.

In a full or conditional update (3) of the closure lemma applied to the corrected centered summand with no deletion and $b=0$, the coefficient $P(g y_j)$ **vanishes exactly** before each model step, independently of its matrix. Indeed terms from earlier calls contain no $y_j$, and the correction $-p_j R_j$ cancels the entire coefficient of the current innovation. The correction $h_j t_j-R_j p_j$ does not change $\mathcal D_j g$, since terms independent of $y_j$ pair to zero against its determining tests and $-p_j y_j$ also pairs to zero by $P F_{ja}=0$ and $P y_j z_j=0$. The earlier corrections likewise pair to zero. Induction in decreasing order proves the assertion and gives the exact output $g_{\rm base}$. The full unmodified public calculation and this backward recursion are continuous tame appended calculations of §3 of [slow lazy estimation](lazy-training.md#slow-lazy-estimation). In particular the private pivots and $\lambda^2$ have fixed positive margins with negligible failure for all sufficiently small $|c|$, by §2 of [the slow half-budget theorem](rate-split.md#half-budget-for-slow-rates). Alternatively at initialization, a zero $g_{\rm base}$ would be a deterministic identity by full support and triangular reassembly using the formal observations, since the invertible variance comparison there bounds the Schur complement by this squared norm. The finite margins then follow by continuous comparison on a fixed interval. All local coefficients and needed site second norms have polylogarithmic maxima. Under the fast bound of [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md) one needs only the empirical second comparison with polylogarithmic losses, with no extra history pivots.

### 2. The quantitative assertion

Condition on **all** actual public data, including the extra observed means and probes above, and all real training history as in the conditioning proof of [all rate half budget](prediction.md#all-rate-half-budget). In this analytical construction no padding is necessary. If a public input is linearly dependent, the redundant answer is already determined. No inverse bound is needed for Gaussian conditioning alone. The conditional law is
$$
                W=K+\epsilon Q_L G Q_R                              \tag{2}
$$
for each name with the full frames and a fixed-rank operator $K$ of bounded norm on good histories. Indeed take the orthogonal frames of the actual input spans. The known initial blocks have bounded norm by the normalized initial matrix bound, and the trained rank corrections have bounded norm. No assumption is made on individual frame coordinates.

Let $Z$ be an independent standard matrix list and $t^2+s^2=1$. Write
$$
 \begin{split}
       W_t&=tW+\epsilon s Z
           =K_t+\epsilon Q_L(tG+sZ)Q_R,\\
       K_t&=tK+\epsilon s(Z-Q_L Z Q_R).                             \tag{3}
 \end{split}
$$
The extra deterministic part has bounded rank and bounded operator norm with negligible failure, and conditional on those projections of $Z$ used in $K_t$, the residual in (3) may be realized by full independent standard tables. The same frames occur for every $t,s$. We use the conditional elimination (3)–(4) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure) for $K_t$ on $D=[n]\setminus B$ with $\mathcal D_j$ using the $D$ pairings in that lemma and the deterministic reference fields of §1, $g_{\rm in}=(o')^\circ$. The private projection coefficients within the tests such as $R_s'$ are the original full ones.

**Theorem.** Fix $\tau>0$ sufficiently small and then choose $a>0$ sufficiently small depending on $\tau$ and the program. Under the indicated training estimates throughout a fixed sufficiently small interval of effective rates, there is $\delta>0$ such that outside probability $\nu$, uniformly in
$$
 |B|\le n^{1-\tau},\qquad
 \alpha^2+\sum_{j\in I}\|b_j\|_2^2\le1,\quad P_B b_j=b_j,\qquad
                                t^2+s^2=1 ,
$$
one has
$$
    \left|\mathcal V_{K_t}-
       \left(\lambda^2\alpha^2+\sum_{j\in I}\|b_j\|_2^2\right)\right|
                         +\sum_{j\in I}\|d_j^{K_t}\|_2
                                   \le O(n^{-\delta}).             \tag{4}
$$
All quantities in (4) are functions of the hidden conditioning data and the indicated projections of $Z$. In particular no event on the fully residual Gaussian in (3) has to be imposed for subsequent analytic use. Here $a$ is only used to split the proof at $|c|=n^{-a}$. If the upper endpoint requires reducing for a fixed training step count, the reduction uses only the original margins and is independent of the eventual interpolation accuracy.

### 3. Reducing to a sparse Gaussian calculation

First fix $t,s$. By (5) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure) it suffices to prove the assertion in (4) for the full elimination on $W_t$. This reduction is uniform in the actual public arrays, since they are fixed under the hidden conditioning and obey the required bounds. We prove the full assertion using an earlier conditioning only. For the part with $\alpha$ and $b=0$, the exact observation in §1 gives the undeleted coefficient zero at each step and the undeleted output $\alpha g_{\rm base}$. Deleting $B$ changes each private-pairing coefficient by $\widetilde O(\sqrt{|B|/n})$ or less on those undeleted fields. The full operator norms of $W_t$ are bounded. Cauchy-Schwarz and the conditional site bounds propagate these errors by at most polylogarithmic factors in (2)–(3) of the closure lemma. Thus with $\omega=|B|/n$, this part gives
$$
        g^{W_t}(\alpha,0)=\alpha P_D g_{\rm base}+
                                  \widetilde O(\sqrt\omega),\qquad
        d_j^{W_t}(\alpha,0)=\widetilde O(\sqrt\omega) .             \tag{5}
$$
The first bound is in site norm on $D$. The second uses that $p_j^{W_t}$ on this part is small in empirical norm by the very same induction and has zero $B$-component.

The following split gives a Gaussian block independent of the comparison fields restricted to $D$.

* For $|c|\le n^{-a}$, use the untrained model $W^\dagger=\epsilon G_0$ as comparison, conditioning only on its initial site words in the exact Gaussian calculation. The public calculation and the probes of §1 can be compared to the same calculation at $W^\dagger$ and the initial local words to error $\widetilde O(n^{-a})$ in the required empirical second norms, including all private-integrated coefficient arrays. The matrices differ in operator norm by $\widetilde O(n^{-a})$. This is the fast comparison of §4 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), with all empirical private coefficients recomputed at initialization. All maxima remain polylogarithmic.
* For $n^{-a}< |c|\le c_*$ use $W^\dagger=W$ and condition on training only. By §1 of [the slow half-budget theorem](rate-split.md#half-budget-for-slow-rates) the reduced training orientations have Gram lower bound $|c|^C$ and normalized bases and replies bounded in maximum by $\widetilde O(n^{Ca})$. Only the training part of that assertion is used. The finite comparison induction there starts with an inverse-power accuracy exponent, loses a fixed factor at each mask by the uniform sublevel bound, and at most $C'a$ in the exponent at each inverse or normalization. The exponents remain larger than these losses for small fixed $a$. All *unnormalized* fields, including the true public calculations of §1 appended as continuous calls, still have polylogarithmic maxima. In particular conditioning on the reduced real training history gives
$$
       W^\dagger=K_0+\epsilon Q_{0L} G_0 Q_{0R}                    \tag{6}
$$
with frames and deterministic factors of maxima $\widetilde O(n^{Ca})$ in empirical normalization, bounded empirical second norms and conditioning data independent of $G_0$. No conditioning on the subsequent public means or probes is imposed here.

For the first case take (6) with empty frames and $K_0=0$. The $G_0$ in (6) is a standard Gaussian completion in each case, different from the completion $G$ of (2). They are used in two probability estimates on the same actual model, so no independence between these completions is asserted. Define $W_t^\dagger=t W^\dagger+\epsilon s Z$. The comparison public data determine the analogues of $h_j$ and all other site coefficients of the private reference at $W^\dagger$, not at the interpolation $W_t^\dagger$. This distinction keeps those coefficients fixed as $t,s$ vary.

Use the restricted comparison of §5 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), replacing $W^\dagger$ by
$$
       W^{(D)}=K_0+\epsilon Q_{0L} P_D G_0 P_D Q_{0R}
$$
and retaining only $D$ in all its matrix actions and local calculations. Cap public fields at sufficiently large polylogarithmic bounds with slack for the good comparison calculation. Put $W_t^{(D)}=tW^{(D)}+\epsilon s P_D Z P_D$. Conditional on the restricted Gaussian blocks and earlier conditioning data, these fields are fixed. The compression errors of the operators between $D$ sites are at most $\widetilde O(n^{Ca}\sqrt\omega)$ by the proof of (11) there. The restricted site coefficients, including the full constants of the tests in (2) of the closure lemma recomputed with positive caps, differ from the comparison ones by at most $\widetilde O(n^{C'a}\sqrt\omega)$ in empirical second norm. Indeed deleted sites cost the full polylogarithmic maxima times $\sqrt\omega$, (11) there uses the $n^{Ca}$ frame upper bound only for the compression, and all further local Lipschitz and spectral factors are polylogarithmic. Capping the public data preserves the comparison to the good full values. The same estimates apply to the reference formula for $g_{\rm base}$.

For $b_j=P_B b_j$ define
$$
     u_i=\epsilon P_D(tG_0+s Z)_{\bar o_i} b_i,\qquad
                 \Gamma_{il}=\mathbf1_{o_i=o_l}[b_i,b_l].
$$
In testing the $j$th response on $B$ against a unit empirical column $e=P_Be$, define also
$$
                       v=\epsilon P_D(tG_0+sZ)_{o_j}e .
$$
The columns on $D$ are independent between sites and jointly centered Gaussian with covariance $\Gamma$ for $u$ and
$$
             \operatorname{Cov}(v,u_i)
                   =\mathbf1_{o_i=\bar o_j}[e,b_i]
$$
at each site. They are independent of the restricted calculation by disjoint Gaussian blocks. Equal names in opposite orientations use different blocks. The actual products $P_D W_{t,\bar o_i} b_i$ and $P_D W_{t,o_j}e$ differ from these columns in empirical second norm by
$$
              \widetilde O(n^{Ca}\sqrt\omega+
                             \mathbf1_{\rm fast} n^{-a}).          \tag{7}
$$
This is the projection estimate (13) of [sparse gaussian observability](transfer.md#sparse-gaussian-observability) with the modified frame bound. For instance pair the projected Gaussian output with each frame vector and use that the maximum of $\epsilon G_0$ acting in the opposite orientation on each such fixed normalized vector is polylogarithmic. Also $\|P_B W_{t,o_j}P_B\|_{\rm op}$ is bounded by (7) with an additional $\widetilde O(n^{-\tau/4})$. For the pure iid block this follows by Gaussian tails for bilinear forms on a constant mesh of the sphere of each supported space, union over all $B$ costing $\exp(O(n^{1-\tau}\log n))$. All low-rank and comparison terms are bounded by the same projection argument.

### 4. The compressed calculation and its trace

Use the full update in (3) of the closure lemma on $D$ with $W_t^{(D)}$, restricted coefficients, initial field $\sum_i u_i h_i^{(D)}$ and no subsequent $b$. Denote the final field by $g_{\rm sp}$ and the successive deterministic input arrays in that update by $p_j^{\rm sp}$. Placing all the driving terms in the initial field is equivalent to adding each $u_i h_i^{(D)}$ at its own step. Indeed $h_i^{(D)}$ contains no innovations at or after $i$, so makes no contribution to any of the preceding reverse-order projections or corrections, nor to the coefficient calculated at $i$ before the update. The same observation applies to the compressed calculation with the true products and actual data. It identifies the latter exactly with the sparse part of (3) of the closure lemma, since the $-R_j b_j$ terms are zero on $D$. In particular the actual $p_j^{W_t}$ in that sparse part restricts to its computed input on $D$ and equals $b_j$ on $B$.

Every intermediate array of the restricted calculation is linear in the jointly Gaussian columns $u_i$ with operator norm $\widetilde O(1)$ conditional on the restricted blocks on their spectral events. As in (14)–(16) of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), we have the following estimates uniformly over $B$, the unit ball of supported $b$, and the test $e$, outside probability $\nu$.
* Both $\|g_{\rm sp}\|_D^2$ and $[v,p_j^{\rm sp}]$ differ from the corresponding conditional expectations over the independent rectangular blocks by at most $\widetilde O(n^{-\tau/8})$. Also $(g_{\rm sp},g_{\rm base}^{(D)})_D=\widetilde O(n^{-\tau/8})$ since this is linear with mean zero. Here $g_{\rm base}^{(D)}$ is the restricted comparison output for the unmodified observables, computed with $W^{(D)}$.
* Every intermediate scalar column $q$ linear in the $u_i$ satisfies
$$
               \|w q\|_2^2\le b^{C}
                  \big(\|w\|_2^2+n^{-\tau/2}\|w\|_\infty^2\big)    \tag{8}
$$
for arbitrary deterministic or random discrepancy arrays $w$. This is the same chi-square estimate applied on each possible subset of coordinates and integrated over superlevel sets. The scalar columns needed here include the driving columns, their products by fixed diagonal and matrix maps, projections in the private expectations and the vectors of coefficients multiplying each fixed local field. A private functional such as $(g,y_j F_{ja})_D$ uses a sum of scalar pairings of these columns with deterministic integrated site functions. It has polylogarithmic norm as a linear functional, so causes no extra loss.

The Gaussian quadratic-form exponents here are $\exp(-n^{1-\tau/4}/b^{C})$ and the nets for both supported coefficient lists cost $\exp(O(1+|B|))$. This gives the same unconditional union bound as in the cited proof. These conclusions also apply if the site coefficients on $D$ are slightly perturbed by recomputing capped averages.

To transfer these estimates to the actual calculation, substitute the true products with (7), use the compression estimates after (6), and use (8) on changes in private-integrated site coefficients. For a multiplier that is a local field take its pointwise private second norm of the difference as $w$. A discrepancy in a private inner product can also be bounded directly by Cauchy-Schwarz in the site norm. Propagate all existing errors by the polylogarithmic operator bounds in the actual calculation. This gives a total error of size
$$
     E_n=\widetilde O\left(n^{C'a}\sqrt\omega+n^{-\tau/8}
                                    +\mathbf1_{\rm fast} n^{-a}\right)
                                                                    \tag{9}
$$
in the final site norm and all indicated empirical pairings, for some fixed $C'$. In particular the sparse part of the expression $d_j^{W_t}$ when tested against $e$ equals
$$
           [v,p_j^{\rm sp}]
              -\sum_{i>j,\ o_i=\bar o_j}m_{ij}[e,b_i]+O(E_n).        \tag{10}
$$
Indeed the $B$ to $B$ block costs the additional small norm just proved and the other product is the one tested by $v$.

It remains to compute the conditional expectations in the first bullet. These are normalized traces of fixed products of the compressed operators, deterministic diagonal multipliers and fixed-rank maps from the private terms. To see this explicitly express the fields as a sum of local multipliers with coefficient columns linear in the $u_i$. Private integration against $y_j$ gives a diagonal multiplier. A term $(g,y_j F_{ja})_D J_{ja}$ is a fixed sum of empirical inner products against deterministic columns, multiplied by fixed output columns and local fields. In the final squared norm use the diagonal of integrated local cross-products. Thus the trace identity used in §6 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability) applies, including the analogous identity with the extra column $v$. Extend the auxiliary $u,v$ by independent copies with the same site covariance off $D$ when using full traces.

Replace the compressed operators and fields in these normalized traces by the **full comparison** ones $W_t^\dagger$ and their full deterministic coefficient arrays computed at $W^\dagger$, with no deletion or projection $P_D$. Telescoping with normalized Frobenius Cauchy-Schwarz costs $\widetilde O(n^{C'a}\sqrt\omega)$ by the compression and coefficient estimates. For a matrix operator restoring deleted rows and columns costs normalized Frobenius norm $O(\sqrt\omega)$ by bounded operator norm and rank at most $2|B|$. Each deterministic diagonal difference costs its empirical second norm. Terms with a bounded-rank factor can also be discarded at cost $\widetilde O(1/n)$ by the trace rank bound. This step is deterministic and simultaneous for every $B$.

The resulting full traces approach their claimed values with a fixed power of $n$, even when $c$ does not tend to zero. To see this, condition now on all **comparison** public data including their actual products, and in the slow range also the training history. At the fast comparison there is no training. Conditional on these data, $W^\dagger$ has the Gaussian form (2) with bounded-rank deterministic part and frames of bounded rank, without any maximum requirement. Include the extra projected $Z$ part as in (3) to obtain this law also for $W_t^\dagger$, with the same fixed private site coefficients. Therefore the trace version of (14) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure), with no deletion, identifies the first trace as $\operatorname{tr}\Gamma+O(E_n)$ and the second as
$$
       \sum_{i>j,\ o_i=\bar o_j}
                        m_{ij}^\dagger[e,b_i]+O(E_n).
$$
Only finitely many fixed covariance choices are needed to obtain these estimates uniformly, since the traces are linear in the auxiliary covariances. The coefficients $m_{ij}^\dagger$ differ from $m_{ij}$ by at most $\widetilde O(n^{-a})$ in the fast case and are equal in the slow case. The use of the two different conditionings poses no independence requirement between their good events. Each trace after replacement is a function of the actual full comparison matrices and fields, and each conditional probability bound is integrated in the original joint space.

Substituting in (10) proves the required forcing norm bound by taking the supremum over $e$. The sparse output norm squared is $\operatorname{tr}\Gamma+O(E_n)$, and the cross term with the $\alpha$ part is $O(E_n)$ by the first bullet, (5) and the comparison of $g_{\rm base}^{(D)}$ to $g_{\rm base}$. This proves the desired full elimination result for fixed $t,s$, on taking $a$ so small that $C'a<\tau/4$. The reduction by (5) of the closure lemma proves (4).

Finally at fixed conditioning data and projected $Z$ the expressions in (4) before taking absolute values or norms are polynomials of a fixed bounded degree in $t,s$, since (3) of the closure lemma uses only a fixed number of linear operations in $K_t$. On the circle they are trigonometric polynomials of fixed degree. Interpolate on $2d+1$ fixed distinct angles for an upper degree bound $d$. The inverse Vandermonde on these points is bounded independently of $n$. The property for finitely many angles, each with negligible failure, then implies the simultaneous estimates, also for the vector-valued expressions by linearity and the triangle inequality. This proves the theorem. $\square$

### 5. Directions of the small errors

The role of (4) is stronger than control of individual entries. At each query the difference $Y_j^B-y_j^B$ at the leading affine transformation belongs to the span on $B$ of the restricted public frames and factors. That space has fixed dimension even when $|B|\to\infty$. Likewise every $d_j^{K_t}$ lies in the span of the restrictions of the deterministic input factors of $K_t$ and the relevant frame. All these spans can be taken together for all $t,s$ at a fixed projected $Z$, still with bounded dimension. Thus an inverse-power operator norm error multiplying the external $h_j^B$ only needs control of a fixed list of normalized projections of that vector. No factor $\sqrt{|B|}$ is forced by Cauchy-Schwarz on the entire array. In the nominal independent reference $y_B$ law these projections have polylogarithmic Gaussian-box concentration by sitewise centering and the bounded weights in squared sum. The exact disintegration and tilt required to apply this observation are a separate step in the interpolation proof.

<a id="spiky-interpolation"></a>

## Polynomial interpolation despite concentrated Gaussian observations

This gives the analytic transfer used in [advice free critical interval](trained-estimator.md#advice-free-critical-interval). The degree of an observable Hermite projection can be held fixed even when a hidden frame is supported at a single site. Both the unconditioned iid Hermite projection and its evaluation at the real trained model enter the conclusion. Evaluating a chosen polynomial economically is a separate graph problem.

Two tools are central. [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) gives a uniform inverse-power estimate on an affine Gaussian calculation. [tilted site expansion](local-integrals.md#tilted-site-expansion) with [Range of the tilted expansion](local-integrals.md#tilted-range) permits an Edgeworth expansion on the remaining sites with a likelihood as large as the exponential of a power of $\log n$. We restore an exact Gaussian change of measure by an auxiliary Gaussian block for the small missing scores, and remove the block by a finite inverse heat expansion. Large projections of nonlinear site functions are kept at their actual private arguments throughout. This is useful at clipping thresholds and at interior maxima.

### Statement

Use $n=N,\ \epsilon=n^{-1/2},\ L=1+\log n$, $\nu=O_A(n^{-A})$ for every fixed $A$. Write $\widetilde O$ for a bound up to fixed powers of $L$, $[a,b]=a^\top b/n$ for columns, $\|a\|_{\rm emp}^2=[a,a]$ and $P_i$ for independent private Gaussian integration at site $i$. The setup is that of [conditioned half budget](local-integrals.md#conditioned-half-budget) (1)–(6) with exact empirical reference orthonormality of the private inputs, sitewise zero private means at model calls, and empirical prediction coefficients $m_{jl}$ as there. In particular, for the private input $h_j$ of a model call or fresh call the full private answer is $R_j=r_j+y_j$ with $r_j=\sum_{l<j,\ o_l=\bar o_j}m_{jl}h_l$. Only calls of that matrix in the indicated opposite orientation enter the sum. At the reference law $y_j$ is an independent standard normal column. In the true program $y_j$ is the answer minus $r_j$. The fresh matrix names have no frames or deterministic factors. The public data in the **local** formulas for all $h_j$, the summand $o'$ and its location $s_0$ are fixed. All local functions have growth and Lipschitz bounds on balls of radius $R$ of the form $L^C(1+R)^C$ with fixed constants. Let
$$
      X(g)=\epsilon\sum_i (g_i-P_i g_i),\qquad
      T=X(o'),\qquad
      \psi(t)=\rho^{-1}(\operatorname{cl}(s_0+\rho t)
                                -\operatorname{cl}(s_0)),\qquad
      \epsilon\le\rho\le1.
$$
For any full **unscaled** matrix list $r$ define
$$
                 f(r)=\mathbb E_{\rm fresh}\psi(T)
$$
by private queries at the operators $\epsilon r$, using the same local data and the same rules for all $r$. We assume polynomial bounds on the raw program and its Lipschitz constants on polynomial boxes. In our application $o'$ is (1) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) and all the public responses are supplied to this formal program as fixed constants. Its value agrees with the desired target after restoring location and scale at $r=W/\epsilon$. The correction of $o$ by transpose terms sums exactly to zero there.

Condition on a hidden history including the actual local data. Given that history let
$$
             W=K+\epsilon Q_L G Q_R,\qquad
             K_{t,s}=tK+\epsilon s (Z-Q_L Z Q_R),\qquad t^2+s^2=1. \tag{1}
$$
Here $G,Z$ are independent lists of standard Gaussian tables, independent of the history, $Q_L,Q_R$ project off fixed-rank frames with empirical Gram identity, and $K$ has fixed rank and bounded operator norm on the good histories. Use transposes with exchanged projections and independent tables for distinct matrix names. The projected filler $Z-Q_L Z Q_R$ is independent of $Q_L Z Q_R$. Include the following hypotheses.

* The observable scale $\lambda$ has inverse and magnitude at most polylogarithmic. It is the standard deviation in (12) of [conditioned half budget](local-integrals.md#conditioned-half-budget) with no deterministic factors or frames. The coefficient of every model innovation in the adjoint recursion vanishes at its elimination, as for the corrected readout of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) §1. Thus the same full-site leading variance holds with all completions. In particular the iid coefficient calculation applies, with the polylogarithmic windows and [tilted site expansion](local-integrals.md#tilted-site-expansion) if necessary.
* The uniform covariance and forcing bounds (4) of [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) hold with a fixed polynomial gain $n^{-\delta}$ for some $\delta>0$, for the above $o'$ and $\lambda$, with some $0<\tau<1/4$ for the deleted sets, outside probability $\nu$ on the history and projected filler. This concerns only the affine calculation, without any Edgeworth or law approximation. Other failures of the stated bounds have probability $\nu$ as well. Bounds with a polylogarithmic loss in this hypothesis suffice on decreasing $\delta$.

Write $\mathcal P_e$ for the degree-$e$ orthogonal Hermite projector on **full iid standard** matrix entries, using $f$ with its public constants held fixed. Then for each $A>0$ there is a fixed $d$ such that
$$
      \left\| f(W/\epsilon)-
          \sum_{e=0}^d (\mathcal P_e f)(W/\epsilon)\right\|_2
                                   \le O(n^{-A}).                  \tag{2}
$$
The norm includes the good hidden histories and their conditional tables. In addition, with
$$
     m_0=\mathbb E\psi(\lambda Z_0),\qquad
     v_0=\operatorname{Var}\psi(\lambda Z_0),\qquad Z_0\sim N(0,1),
$$
one has for some $\delta'>0$, to any fixed absolute precision $n^{-A}$,
$$
     \mathbb E\operatorname{Var}_{\rm fresh}(\psi(T)\mid W,\text{history})
           =(1+O(n^{-\delta'}))\,\mathbb E v_0 + O(n^{-A}).        \tag{3}
$$
Here (3) is for the actual program, and bounded fallbacks on discarded histories are harmless. The argument also permits inserting the fixed scale $\rho^2$ inside both expectations. The law of the observed tables in (2) may be singular. No public input pivot, determinant, or density ratio for $W$ is used in the projection.

### 1. Reduction to a single conditioned run

Fix the history and the projected filler. Put
$$
           W'=K_{t,s}+\epsilon Q_L G' Q_R .
$$
In this section the tables $G'$ have full standard independent law, and the frames and local data stay fixed as $(t,s)$ varies. Decompose $K_{t,s}$ into a fixed number of terms $\kappa B_\beta A_\beta^\top/n$ with $\kappa=t$ or $s$, empirical norms of the columns bounded, using the two summands of (1) separately. Use any measurable factorization at fixed filler. The ranks and norms have these bounds outside probability $\nu$ by the Gaussian operator norm bound. All constants in the following estimates are uniform on this good event. Add zero terms to pad the ranks if needed.

Write $\mathcal A$ for the fixed list of columns in the factors and frames in both orientations. Take $B\subset[n]$ to contain all sites where any column of $\mathcal A$ exceeds $n^{1/8}$ in magnitude. We take exactly this set. Then $|B|\le O(n^{3/4})\le n^{1-\tau}$. Write $D=B^c,\ \omega=|B|/n$. Throughout this proof $B$ without a subscript denotes the deleted set. Include finite lists of deterministic test columns given by arbitrary fixed linear combinations with polylogarithmic coefficients using $\mathcal A$ when needed, always using the initial list to define the score coordinates. The small-site bound on $D$ is independent of $(t,s)$.

We will prove the following statements at $W'$.
1. For any fixed ordered tuple $\gamma$ of entries of $G'$ and any $A_1$,
$$
            \mathbb E\big[\psi(T):G'_\gamma:\big]                   \tag{4}
$$
has an approximation through error $O(n^{-A_1})$ by a polynomial of fixed degree in $t,s$ with coefficients depending on the history, projected filler and tuple. The bound is uniform in ordered tuples of the given length and in the circle parameter. The same holds for the empty tuple. The colon pair denotes the Wick product in the iid Gaussian law.
2. For $F=\psi(T)-m_0$,
$$
   |\mathbb E F|\le O(n^{-\delta'})\sqrt{v_0}+O(n^{-A_1}),\qquad
   \mathbb E F^2=(1+O(n^{-\delta'}))v_0+O(n^{-A_1}) .               \tag{5}
$$
The exponent $\delta'>0$ is fixed independently of $A_1$.

The concentration and conditional coefficient reduction are exactly (5)–(14) of [all rate half budget](prediction.md#all-rate-half-budget) in dimension $n$ with the current public constants. To spell out the hypotheses, each site score uses at most one factor from $\mathcal A$. The sum of the squared sizes $p_i^2$ for
$$
                        p_i=\epsilon(1+\sum_{A\in\mathcal A}|A_i|)
$$
is bounded. Coupling actual Gaussian innovations to reference ones costs $\widetilde O(p_i)$ at site $i$ in the output $y_j$ and scaled unit query $\sqrt n\, e_j$. Indeed independent score sums are polylogarithmic by Gaussian truncation and the bounded squared sizes. The propagated changes to them are bounded by a polylogarithm times $\sum_i p_i^2$. Formula (4) of [conditioned half budget](local-integrals.md#conditioned-half-budget) therefore has its inverses near identity and coefficients of order $\widetilde O(\epsilon)$ in the mean on the earlier columns. The orthogonal projection of a new Gaussian uses coefficients of the same order. This proves the induction since the $p_i$ are bounded. It works under actual and reference laws, with failure $\nu$. All private calls remain well defined through their original, unnormalized inputs and fixed positive reference pivots. Singular empirical events can be stopped in the estimation of tails.

Use the single-transcript derivative formula (13)–(14) of [conditioned half budget](local-integrals.md#conditioned-half-budget), the bracket expressions there and the perturbation of size $\delta_0=n^{-D_0}$ in the constrained coordinates of (9) there. The expansion is needed on a smooth score cutoff supported on a box $\|x\|_\infty\le 2R$ and equal to one on $\|x\|_\infty\le R$ for $R=L^{C_R}$ sufficiently large, with uniformly bounded fixed derivatives. Use this cutoff on the original transcript before perturbation. It is measurable there. Off the cutoff use the original Gaussian moment bound for (4), without evaluating any unstable inverse. On the event just proved all perturbations propagate by a polynomial times $\delta_0$ by the inverse slack, and bounded fallback and polynomial moments elsewhere suffice as in §5 of [all rate half budget](prediction.md#all-rate-half-budget). Thus the original integral is a finite sum, up to any required absolute accuracy, of
$$
 \mathbb E_{\rm ref}\left[
   U\,\chi(x)\,W(x)\,
          \phi_{\delta_0^2 I}(Cx)\,\Psi(Tx)\right].               \tag{6}
$$
Here and below $T$ also denotes the linear form of the readout on the scores, $Cx=((u_j-w_j)(x))_j$ are the transpose constraints of (4) there, and $\Psi$ is one of the tests in (4)–(5). All dimensions are fixed. The marks $U$ are products of local functions at indicated sites including repeated indices, with polynomial envelopes in $n$ and the individual arguments. They can be taken independent of $t,s$ by expanding the fixed number of factors in the conditional means and projections. The smooth factor $W$ is the product of the likelihoods with constraint numerators removed, times the common bracket functions of these terms. All factors besides the likelihood have at most fixed polynomial size on the box, also for fixed derivatives with one common polynomial exponent. Deterministic large coordinates at marked labels can all be taken outside as scalar factors. In the unmarked cases (5) the only smooth factors besides the cutoff are the likelihoods themselves.

Specifically use the following raw list of centered sums for $x$.
* The ordinary list $O$ uses no factor from $\mathcal A$. Include all required products of private columns and full private responses, the readout, and each variance score $X(z_j)$, $z_j=(y_j^2-1)/\sqrt2$. Keep exact transposition in forming $C$.
* For each required $A\in\mathcal A$ and model call $j$ use $X(Ah_j),X(Ay_j)$. In particular form $X(AR_j)$ by the definition of $R_j$. Products of two deterministic columns enter solely through their deterministic brackets.

This is sufficient by direct expansion of (4),(9),(14) of [conditioned half budget](local-integrals.md#conditioned-half-budget). In particular $(t,s)$ occurs only as scalar coefficients on the factorizations of $K_{t,s}$. All rectangular integrations below use the same raw list. There is no requirement that it be linearly independent.

Denote the product leading weight (11) there by
$$
  W_0(x)=\prod_j\phi_I(u_j)^{-1}
       \exp\{\theta_j^\top\tau_j-\tfrac12\theta_j^\top\Gamma_j\theta_j
                   +v_{1j}X(z_j)/\sqrt2-v_{1j}^2/4\}.               \tag{7}
$$
Use the precise linear forms (10) there. At model calls the private columns in $\tau_j$ use $R_s'=R_s-H_o(H_o,R_s)$, and deterministic factors use $(I-\Pi^j)B_\beta$ where $\Pi^j$ projects on the opposite frame. Cross terms disappear by site centering. At fresh calls use the ordinary projection only. Put $\kappa$ in the corresponding coefficients in $\theta_j$. This convention gives forms $u_j,\tau_j,X(z_j)$ independent of $t,s$. The smooth ratio $W/W_0$ has a power expansion on the box in $\epsilon$ through any fixed $H$ with polynomial coefficients in $(x,t,s)$ and uniform derivative remainders $n^{B_W}\widetilde O(\epsilon^{H+1})$ for one fixed $B_W$ independent of $H$ and the derivative orders. This follows from the same expansion through two extra orders in (9) there. The apparently large term $n(-\log v+1-v^{-1})$ starts at order zero identically on the box, the empirical Gram inverses are expanded about identity, and the leading projected mean has exactly the prescribed $\tau,\theta$ pairing. In particular no inverse of a new Gram occurs. For (5), $B_W=0$ and the constant term is one. All these assertions hold on ambient score boxes, implementing (7) with the very same linear forms used in the empirical expressions for products with $y_j$. Expand before imposing any further linear identities between scores.

### 2. A Gaussian completion on the deleted sites

Split $x=x_D+x_B$ by sites. Let $Y_D$ be centered Gaussian with the covariance of $x_D$. The ordinary part $O_B$ has covariance norm $\widetilde O(\omega)$. Let $H_B$ be an **independent** centered Gaussian with just this covariance, extended by zero off ordinary scores. Use two additional arrays.

* For each model query let $Y_j^B$ be an independent standard Gaussian on $B$, independent of $Y_D,H_B$. Its appearance in the raw $X(Ay_j)$ coordinate is $\epsilon A_B^\top Y_j^B$. Denote this entire linear map by $JY$. Only the space $E$ of all restrictions $A_B$ in each query is needed. Use any fixed orthonormal Euclidean basis on their span, fixed independently of $t,s$. Then $Y$ can denote the vector of coordinates on $E$, standard Gaussian of bounded dimension, and $\|J\|=\widetilde O(1)$.
* Prescribe external real arrays $a_j$ on $B$ and insert $p_{Aj}=\epsilon A_B^\top a_j$ into the $X(Ah_j)$ coordinates, obtaining a vector $p$ supported there. We first integrate with $p$ a fixed parameter. Only at the end do we use $a_j=h_j|_B$ at the true reference arguments, with the same $Y$ as appears in the $X(Ay_j)$ contributions there.

Consider the auxiliary Gaussian vector
$$
            X_* = Y_D+H_B+JY+p .                                   \tag{8}
$$
The blocks $(u_j,\tau_j,X(z_j))$ have exactly their original block diagonal covariance $\operatorname{diag}(I,\Gamma_j,1)$, mean zero and independence of all earlier score coordinates. Indeed the deterministic portions of $u_j,\tau_j$ have coefficient columns multiplying $y_j$ alone. Their same-call cross covariances with the private portions vanish at **every site** by $P_i H_o=P_i R_s'=0$ at model calls. All ordinary block covariances are restored exactly by $H_B$. Cross covariances with the preceding scores vanish by innovation centering, separately on $D$ and $B$. The external parameters enter only earlier multipliers or constraints. Thus the integral against $\delta_0(CX_*) W_0(X_*)$ has mass one, where in this use $\delta_0(\cdot)$ denotes evaluation at the zero constraint, interpreted by Gaussian disintegration. To avoid confusion we write this distribution as $\mathfrak d(CX_*)$ below. The scalar $\delta_0$ in (6) remains the positive perturbation width.

Let $(X',Y')$ be the Gaussian pair obtained after the leading tilt and the constraint evaluations, including the $Y$ coordinates themselves in the joint law. For every test for which the integrals exist this is the exact affine substitution (12) of [conditioned half budget](local-integrals.md#conditioned-half-budget), applied to the enlarged list with the covariances of (8). The proof by solving triangular constraints and translating independent free Gaussian blocks is unchanged by the parameter $p$. Use the original centered covariances for the substitutions. All coefficients and the means and covariances are polynomials of fixed degree in $t,s,p$, the covariance independent of $p$ and the means linear in $p$. The norms of all the maps are polylogarithmic since all the covariances and multipliers are. Only restricted $Y$ coordinates are needed, including in conditioning the other scores.

We claim that for some fixed $\eta>0$
$$
 \begin{split}
    \operatorname{Cov}(Y',TX') &= I_E\oplus\lambda^2 + O(n^{-\eta}),\\
    \| \mathbb E(Y',TX')\| &\le O(n^{-\eta})
         \left(\sum_j\|\operatorname{proj}_{E_j^h} a_j\|_{\rm Euc}^2\right)^{1/2}.
 \end{split}                                                        \tag{9}
$$
Here the first covariance means that of the concatenated vector, and $E_j^h$ is the Euclidean span of all columns used to test $a_j$ on $B$, which may be enlarged to all $A_B$ in that copy. This is a bounded-dimensional projection even for growing $|B|$.

For a proof use a scalar output test $\alpha TX'+\epsilon\sum_j b_j^\top (Y_j^B)'$, with $b_j$ supported on $B$ and $\alpha^2+\sum_j\|b_j\|_{\rm emp}^2\le1$. One can retain the unused coordinates of $Y_j^B$ throughout this calculation. We compare its backward adjoint with the conditional elimination (3)–(4) of [backward gaussian closure](conditioned-matrices.md#backward-gaussian-closure). Details follow to verify the effects of deleting sites.

Initially the $D$-field is $\alpha(o')^\circ|_D$ and the coefficients of $H_B$ are supported on the ordinary readout. Through the fixed backward calculation all raw linear coefficients have polylogarithmic norm, including those of $H_B$. Consequently covariance contributions of these ordinary auxiliary coordinates to each linear update are $\widetilde O(\omega)$. Omitting these contributions changes the final field in $D$-norm, the $Y$-coefficients in Euclidean norm, and the coefficients of $p$ by at most $\widetilde O(\omega)$ by finite induction. For variance, omitting the independent $H_B$ summand at the end also costs just $\widetilde O(\omega)$. For means it costs at most $\widetilde O(\omega)\|p\|$.

In the resulting recursion, the ordinary terms on $D$ are exactly $\mathcal D_j g$ of (2) in the closure lemma, with pairings on $D$ and the full reference constants inside $R_s'$. For the deterministic terms at a model call put
$$
                   p_j=b_j+\mathbf1_D P(g y_j).
$$
The notation $p_j$ for a full column is distinct from the external score vector $p$ in (8). The coefficient against an innovation times any deterministic column is its bracket with this $p_j$. Terms inserted at later calls into $Y^B$ involve only the innovation of that later call. In fact the deterministic part of $R_i$ on $B$ is $Y_i^B+\sum_{l<i,\ o_l=\bar o_i}m_{il}a_l$, since the $h_l$ projections there are prescribed parameters. They have no earlier Gaussian component on $B$. Thus the coefficient on $Y_j^B$ is still its initial $b_j$ before step $j$.

The second line of (5) of [observable adjoints](adjoints.md#observable-adjoints) now gives the increment $h_j K_{t,s,\bar o_j}p_j-R_j\Pi^j p_j$ on $D$. Here $K_{t,s,\bar o_j}$ denotes the orientation transpose of the current deterministic matrix and $\Pi^j$ the projection onto the opposite frame. On $B$ it gives, with $\epsilon$ understood in the ordinary Euclidean sums,
$$
    a_j^\top (K_{t,s,\bar o_j}p_j)_B
       -\left(Y_j^B+\sum_{l<j,\ o_l=\bar o_j}m_{jl}a_l\right)^\top
                             (\Pi^j p_j)_B .
$$
Indeed the deterministic-frame constraint contributes the projected part of $K_{t,s,\bar o_j}p_j$ and the orthogonal tilt contributes precisely its complementary part. Remaining terms of a fresh call have no deterministic columns. Hence the ending variance is $\mathcal V_{K_{t,s}}$ and the mean is $\epsilon\sum_j a_j^\top d_j^{K_{t,s}}$ in the closure lemma's notation, up to the preceding errors. Each $d_j^{K_{t,s}}$ lies in $E_j^h$. Since $\epsilon\|d_j^{K_{t,s}}\|_{\rm Euc}=\|d_j^{K_{t,s}}\|_{\rm emp}$ and $\|p\|\le\widetilde O(1)(\sum_j\|\operatorname{proj}_{E_j^h}a_j\|_{\rm Euc}^2)^{1/2}$, the covariance and forcing hypothesis proves (9), decreasing $\eta$ if necessary.

**The needed marginal inverse.** Write $\Sigma_D=\operatorname{Cov}(Y_D)$ and $M=(C,T)$. Then
$$
                 M\Sigma_D M^\top \ \succeq\ L^{-C_1} I             \tag{10}
$$
for a fixed $C_1$ (also if some or all constraints are absent). First, in (8), $CX_*$ has covariance bounded below by restriction to the orthonormal $u$ blocks. On them the constraints have a unit lower triangular matrix with polylogarithmic inverse. The Schur complement of the constraint block in $(CX_*,TX_*,Y)$ is bounded below by (9) and the triangular variance comparison following (12) of [conditioned half budget](local-integrals.md#conditioned-half-budget). Indeed, on the free standard coordinates after solving the constraints, the actual Gaussian conditional covariance is $(I+D_1^\top D_1)^{-1}$ with $\|D_1\|$ polylogarithmic. The leading tilt instead leaves the free standard covariance acted on by a triangular transformation with identity diagonal and polylogarithmic norm and inverse. Scalar combinations of $T,Y$ restrict to the same affine forms on this constrained space. This proves the comparison, independent of any shift. The full marginal covariance is therefore bounded below by an inverse polylogarithm by block elimination. Take its Schur complement now with respect to $Y$. This gives the lower bound on $M(\Sigma_D+\operatorname{Cov} H_B)M^\top$ since $JY$ is then fixed. Removing the latter auxiliary covariance costs $\widetilde O(\omega)$. This proves (10) directly from (9).

### 3. Expansion at fixed deleted arguments

In (6) condition first on every independent reference argument at sites in $B$. Thus the contribution $x_B$ is fixed. Write it as
$$
                    x_B=r_B+Jz+p,                                   \tag{11}
$$
where $r_B$ is the actual ordinary $O_B$ score contribution, $z$ comprises the Euclidean coordinates of the actual model $y_j|_B$ on $E$, and $a_j=h_j|_B$ uses the actual earlier arguments there. In this section these are all just external numbers. Under independent reference sampling on $B$, $z$ is standard normal, irrespective of its dependence on $p,r_B$.

Use a large outer typical set on $B$. Require all private primitive coordinates, $z$ and all $\operatorname{proj}_{E_j^h}a_j$ to have at most polylogarithmic magnitude, and $\|r_B\|\le L^{C_2} n^{-\tau/2}$. We can give the complement probability at most $\exp(-L^{C_3})$ for any fixed $C_3$ by choosing the logarithmic powers sufficiently large. To see this truncate the independent normals on a still larger than necessary fixed Gaussian box with the desired tails, then use bounded-variable concentration on each centered sum. For $r_B$ the sum of squared scalar weights is $|B|/n$, and for an orthonormal projection of $a_j$ it is at most one. The latter sums are centered by model centering at each site. The truncation bias is smaller than every inverse power, and the finite-dimensional projection bases are fixed. This argument includes an empty deleted set. Since $\chi W$ is bounded by $n^{O(1)}\exp(L^{O(1)})$ with logarithmic power fixed by the initial cutoff, (6) off the outer set costs $\nu$ by Cauchy–Schwarz and fixed polynomial mark moments. Here the outer exponents may depend on $C_R$.

The key likelihood estimate is
$$
 \left|\partial^\beta(\chi W)(x_D+x_B+u)\right|
 \le n^{B_W}\widetilde O_\beta(1)e^{\|z\|^2/2}
       \exp\{\ell^\top x_D-\ell^\top\Sigma_D\ell/2\},
                   \qquad \|u\|\le n^{-\tau/4},                    \tag{12}
$$
where $\ell$ is the affine tilt field of §4 of [tilted site expansion](local-integrals.md#tilted-site-expansion) evaluated at $x=x_D+x_B+u$. We verify this with full ambient derivatives. With $\Sigma$ the original reference covariance, (7) is a fixed constant times $\exp(\ell^\top x-\ell^\top\Sigma\ell/2)$. The difference of exponents from the one displayed on the right in (12) is
$$
      \ell^\top(x_B+u)-\tfrac12\ell^\top(\Sigma-\Sigma_D)\ell .
$$
As a test on raw score coordinates, $\ell$ is supported on $u_j,\tau_j,X(z_j)$, with coefficients allowed to use all earlier score projections. Thus it has **zero** coefficient on the deterministic $h$ coordinates. In the covariance of the tested directions the $JY$ coordinates are orthogonal to the ordinary block contributions from $B$ by the same calculation as in (8). Therefore the difference is bounded above by
$$
        (J^\top\ell)^\top z-\tfrac12\|J^\top\ell\|^2
                   +\widetilde O(n^{-\tau/4})
                   \ \le\ \tfrac12\|z\|^2+o(1).
$$
We used the bound on $r_B$ and that $\ell$ is polylogarithmic on the cutoff box. The prescribed $p$ can appear in these coefficients without altering the estimate. The derivatives of the exponential in (7) multiply it by polynomials with polylogarithmic bounds there. This proves (12). Importantly,
$$
      \mathbb E_B\left[
            \mathbf1_{\rm outer}\exp(\|z\|^2/2)\right]=\widetilde O(1)
                                                                    \tag{13}
$$
by cancellation against the standard Gaussian density of the bounded number of coordinates in $z$. No independence of the other quantities in (11) from $z$ is needed.

Apply [tilted site expansion](local-integrals.md#tilted-site-expansion) in the range of [Range of the tilted expansion](local-integrals.md#tilted-range) to the sum on $D$, after dividing out $e^{\|z\|^2/2}$. For that lemma use zero score functions off $D$, the original scaling $n^{-1/2}$ and only the marks on $D$. Its site bounds hold with $\zeta=1/8$ and a fixed polynomial allowance for marks, its marginal bound is (10), its smooth weight bound is (12), and the rough factors have polynomial size and Lipschitz constants after truncation outside a larger box with a buffer. The shift $x_B$ simply translates their arguments and the support. Let $C_i^{\rm Ed}$ be the resulting polynomial in a dual score vector at order $\epsilon^i$ from (1) of [partial smoothing](local-integrals.md#partial-smoothing). It involves only the $D$ sites and marks. Without marks $C_0^{\rm Ed}=1$ and
$$
           \epsilon^i\|C_i^{\rm Ed}\|_{\rm coeff}
                      \le \widetilde O_i(n^{-3i/8}) .
$$
With marks allow one fixed extra polynomial factor independent of $i$. This is (4) of the sharp range result. For each $i$ all the constants are independent of $t,s$ after taking out the finitely many explicit polynomial coefficients.

Put
$$
     \mathcal T(x)=\chi(x) W(x)\,\mathfrak d(Cx)\,\Psi(Tx),\qquad
     I(b)=\mathbb E_D^*\,\mathcal T(Y_D+Jz+p+b).                    \tag{14}
$$
Here $\mathbb E_D^*$ means Gaussian integration. Derivatives of $I$ are defined by the smooth marginal integral (4) of [partial smoothing](local-integrals.md#partial-smoothing), translating the marginal $(C,T)$ to leave both the evaluation and the rough test unchanged. The replacement of the narrow densities in (6) by the evaluation in (14) costs $\delta_0\,n^{B_W}\widetilde O(1)e^{\|z\|^2/2}$ per fixed derivative by (9) of [tilted site expansion](local-integrals.md#tilted-site-expansion). For every fixed derivative order one also has
$$
     |\partial^\beta I(b)|\le
              e^{\|z\|^2/2} n^{B_W}\widetilde O_\beta(1),
                \qquad \|b\|\le \tfrac12 n^{-\tau/4},              \tag{15}
$$
by that same argument at the shifted weight, since $\Psi$ is polylogarithmic on the support. The constants are uniform on the outer set. At arbitrary $b$ a cruder bound $n^{O(1)}\exp(L^{O(1)})$ follows from the compact total-score support, (10), and the bounded derivatives of the marginal normal density after translation, uniformly over its center. The rough test stays in a polylogarithmic box in this bound too.

Consequently (6) equals to the desired precision the expectation over the outer set in $B$ of
$$
     U_B\sum_{i=0}^{J_0} \epsilon^i C_i^{\rm Ed}(\partial_b) I(r_B).
                                                                    \tag{16}
$$
The notation means differentiation of $I(b)$ followed by substitution $b=r_B$. The polynomial bounds on $U_B$, (13), (15) and the order bound on $C_i^{\rm Ed}$ allow the choice of $D_0$ first for perturbation and removal of the narrow densities. Choose the tilted-expansion accuracy and then $J_0$ for any additional absolute precision needed. In particular the number of terms required by the expansion cannot force a new density width.

**Removing the direct shift and inserting the auxiliary block.** Set
$$
         \mathcal H=\tfrac12\sum_{l,r}\operatorname{Cov}(H_B)_{lr}
                                      \partial_{b_l}\partial_{b_r},
           \qquad I_+(b)=\mathbb E_{H_B} I(b+H_B).
$$
For every fixed $q$ replace $I(r_B)$ and its derivatives in (16) by
$$
         \sum_{j,l=0}^{q}
            \frac{(r_B^\top\partial_b)^j}{j!}
            \frac{(-\mathcal H)^l}{l!}\, I_+(b)\big|_{b=0}.         \tag{17}
$$
The error per fixed derivative is at most
$e^{\|z\|^2/2} n^{B_W}\widetilde O_q(n^{-(q+1)\tau/2})$
on the outer set. Indeed, first Taylor expand in $r_B$ and use (15). Next, at zero Taylor expansion of the Gaussian translation to order $2q+1$ in $H_B$ gives $\sum_{l=0}^q\mathcal H^l/l!$ by Gaussian pairings, with remainder $\widetilde O(n^{-(q+1)\tau})$ times the same derivative bound. On $\|H_B\|>\tfrac12 n^{-\tau/4}$ the tail $\exp(-n^{\tau/2}/L^{O(1)})$ absorbs the cruder exponential bound after (15), including all fixed moments. Compose with the finite negative exponential to cancel the positive powers through $q$. Higher products have total coefficient $O(n^{-(q+1)\tau})$ up to logarithms. This proves the error claim also for the derivatives already present in (16). All fixed choices of $q$ are permitted. We now only need Gaussian derivatives for (8) at fixed $Y=z$. There is never a derivative of a nonlinear site function on $B$.

### 4. Disintegration at the actual projected responses

We evaluate the derivatives in (17) as functions of $t,s$. All variables in (11) are still treated as prescribed arguments. The $Y$ marginal in (8) is standard. Dividing its joint density integral evaluated at $Y=z$ by $\phi_I(z)$ gives $I_+(b)$, with $b$ added to the $X_*$ coordinates alone. The joint rough marginal $(CX_*,TX_*,Y)$ is nonsingular by (10) and its proof, so this identity holds for every $z,p$ by the continuous Gaussian density formula. In particular it does not just hold for almost every pair under some independent choice of $p$.

Let $u$ collect all $u_j$ and set
$$
    J_u=\operatorname{Cov}((X_*,Y),u)=
                 \binom{J_x}{J_y},\quad L_u=CJ_x,\quad
    c=L_u^{-1}Cb,\quad Db=b-J_x c .
$$
Here $D$ in $Db$ denotes a linear map on scores only. The matrix $L_u$ is unit lower triangular in blocks by chronology. Its inverse is polynomial in the strict lower part, of polylogarithmic norm. In particular all the displayed maps have polynomial dependence on $t,s$. Translate the independent standard $u$ coordinates by $-c$ before integration. This replaces $(X_*,Y)$ by $(X_*-J_x c,Y-J_y c)$. The Gaussian density picks up
$\exp(c^\top u-\|c\|^2/2)$. The constraint becomes $CX_*=0$, the required value of $Y$ becomes $z+J_y c$ and the test is $\Psi(TX_*+TDb)$. Use (7) to integrate the constraints exactly, with the same $p$. Let $(m,S)$ be the mean and covariance of $(Y',TX')$ in (9), and $\phi_{m,S}$ its density. It follows that
$$
 \begin{split}
 I_+(b)=
 \int_{\mathbb R} &\Psi(r)
          \frac{\phi_{m,S}(z+J_y c,r-TDb)}{\phi_I(z)}\\
     {}\cdot&\mathbb E\left[
       \chi(X'+Db)\,\frac{W(X'+Db)}{W_0(X')}\,
         \exp\{c^\top u(X')-\|c\|^2/2\}
         \ \middle|\ Y'=z+J_y c,\ TX'=r-TDb
                        \right]\,dr .                              \tag{18}
 \end{split}
$$

One verification of (18) is to perform the translation first with the smooth compact factor and marginal variables, imposing the zero constraints and the $Y$ evaluation by continuous density. For the leading substitution, disintegrate first only at zero constraints by the triangular proof of (12) cited above, retaining any continuous test of $(Y,TX_*)$. Then evaluate the joint $(Y,TX_*)$ density using (9). The same identity at every prescribed value follows by the continuity of the two Gaussian marginal integrals. The extra $\Psi$ is only integrated against $r$. In particular one can put the actual $p=p(y_B,\text{other private arguments})$ into (18) **afterwards**, point by point. This step uses no change of nonlinear variables in the $B$ arguments, nor any asserted independence between $p$ and $z$.

Regress $X'$ on $(Y',TX')$ in the expectation on the second line. This gives an affine mean using $S^{-1}$ and an independent Gaussian residual of covariance given by the same regression. The residual may be singular. It is held fixed when differentiating in $b$. Write
$$
   \frac{W(X'+Db)}{W_0(X')}=
    \frac{W(X'+Db)}{W_0(X'+Db)}
    \frac{W_0(X'+Db)}{W_0(X')}.
$$
The second ratio is the exponential of a polynomial vanishing at $b=0$, including when $X'$ in this formula also moves linearly with $b$ under regression. Its derivatives at zero are polynomials with polylogarithmic coefficients. The first ratio has the expansion after (7). Differentiation at zero in (18) acts only on smooth factors and the density. On the support, compactness, the positive marginal bound and polynomial growth of the Gaussian density derivatives give a dominating function in a neighborhood of zero at fixed $n,z,p$. This justifies every required fixed derivative. In particular the kink of $\Psi$ is untouched.

We give details of the error control, since a pointwise polynomial bound on the original likelihood would fail on these windows.
1. For all $z,p$ on the outer set and all polylogarithmic $|r|$ with fixed powers, (9) gives
$$
  \frac{\phi_{m,S}(z,r)}
       {\phi_I(z)\,\phi_{0,\lambda^2}(r)}
       =1+\widetilde O(n^{-\eta}).
                                                                    \tag{19}
$$
The determinant change and the log density difference have this bound by a finite matrix inverse estimate. Each fixed $b$-derivative of the numerator in (18) at zero divides by the unshifted numerator to give a polynomial in $z,r,m$ with coefficients using the entries of $S^{-1}$ and the displayed linear maps. It has polylogarithmic size on these boxes. Thus the ratio remainders after (7) integrated over the support retain their estimates $n^{B_W}\widetilde O(\epsilon^{H+1})$ even after the fixed derivatives. Indeed there $r=T(X'+Db)$ at $b=0$ and the cutoff or its derivatives force a polylogarithmic bound. The same bound on the error holds against the outer $B$ law. All marks and derivatives in (16)–(17) cost at most the previously allowed fixed powers.

2. In each term after the expansion we can remove $\chi$ and its differentiated contributions at cost $\nu$ after allowing fixed powers. Here is the order of the choices. Start with an inner typical set on $B$ of the same form as the outer set but with exponents chosen simply for probability $1-\nu$, independently of $C_R$. Require also $|r|$ bounded by a fixed power large for the $N(0,\lambda^2)$ tail to be $\nu$. Take $C_R$ sufficiently large for the earlier concentration estimates **and** so that the conditional mean and standard deviations of $X'$ under regression on this inner set have a Gaussian tail $\nu$ beyond $R/2$. This only uses (9) and the polylogarithmic norms of the affine maps in (8) after the leading substitution, all independent of the cutoff. The support of any cutoff derivative is then in that tail. Finally take the outer exponents as in §3. On the outer set with $z$ fixed, the $Y'$ marginal density divided by $\phi_I(z)$ is bounded by two by (9). The conditional law of $TX'$ given $Y'=z$ is normal with mean $\widetilde O(n^{-\eta})$ and variance $\lambda^2+O(n^{-\eta})$ up to logarithmic losses. Thus the same inner $r$ cutoff has negligible tail there. Every remaining conditional polynomial moment has at most polynomial growth in $z,p,r$ with polylogarithmic coefficients and the specified outside powers, also after dropping the cutoff. The outer set minus the inner one costs $\nu$ under these bounds, since all its fixed logarithmic envelopes are harmless. This proves the removal assertion without estimating the original likelihood on an unbounded region.
3. Gaussian residual moments now use only pairings of its regression covariance. In the resulting expressions, invert $S$ by its finite Neumann series about $I_E\oplus\lambda^2$ and expand (19) at $m=0,\ S=I_E\oplus\lambda^2$. Equivalently differentiate the multivariate normal density in its fixed-size parameters. All derivatives divided by the density are polynomials in the arguments, the means and the inverse covariance. On the entire segment of the expansion (19) still holds. Thus on the retained boxes each order $l$ uses products of $l$ small entries costing $\widetilde O_l(n^{-l\eta})$, and the next order bounds the remainder. Only powers of $\lambda^2$ and constants occur in the fixed denominators. The resulting terms can be integrated over the entire $B$ reference law and all $r$ against $\phi_{0,\lambda^2}(r)$, since the polynomial expressions have polynomially bounded fixed moments on that law. The removed tails then cost $\nu$. The estimates also cover empty $B$, zero-dimensional constrained blocks or $E$, and a rank-deficient residual in the regression.

All retained coefficients are polynomials of fixed degree in $t,s$. The moments in the remaining $B$ integration may depend on the projected filler through $B$, the fixed bases or factors, but none of its projection choices vary with $t,s$. In particular no polynomial formula in the filler is required. We may take all absolute errors smaller than $n^{-A_1}$ after summing the fixed number of terms by successively increasing the orders in (16), (17), (7) and (19). The common exponent $B_W$ and the fixed allowance on marked terms are independent of these orders. This proves (4).

For (5) the unmarked leading term, with no derivative and no correction to the ratios, is exactly $\int\Psi(r)\phi_{0,\lambda^2}(r)\,dr$. Every other retained term has a gain at least $n^{-\eta_1}$ up to logarithmic powers, where $\eta_1=\min(3/8,\tau/2,1/2,\eta)>0$. Indeed positive orders in (16) use the sharp coefficient bound there, those in (17) use $\|r_B\|$ or $\operatorname{Cov} H_B$, and (7),(19) have the indicated gains. In (19) the mean is small because it is tested against the fixed projections of the actual centered $a_j$ as in (9). The normal integral of a polynomial times $\psi(r)-m_0$ gains a factor $\sqrt{v_0}$ by Cauchy–Schwarz. For its square restrict first to the inner normal box to gain $v_0$, allowing a negligible absolute tail by $|\psi(r)|\le|r|$. On the retained boxes all other quantities after the indicated gains are polylogarithmic. Thus (5) follows, for instance with $\delta'=\eta_1/2$ after increasing the intermediate absolute precisions. $\square$

### 5. From the conditional calculation to observable projection

For $0\le t\le1$ put $s=\sqrt{1-t^2}$ and
$$
            a(t)=\mathbb E_Z f(tW/\epsilon+sZ).
$$
The same function is obtained with $-s$. We will approximate it to any fixed error $O(n^{-A_2})$ in $L^2$ by a polynomial $q_{A_2}(t)$ of fixed degree, with the error uniform in $t$. This polynomial is needed for the proof only. Throughout use the good history event, measurable in the conditioning data. If an asserted failure $\nu$ is joint in the history and the projected filler, use that joint error directly and use zero approximant there. We need no deterministic selection of a favorable filler.

In the fully residual block of (1), the table on the circle is $Q_L(tG+sZ)Q_R$. Given the projected filler it is the projection of an iid standard $G'$ independent of that filler. The concentration in §1 gives
$$
        \mathbb E\big\|(I-\mathcal P_{\le d_1}^{G'})
                       f(W'/\epsilon)\big\|_{2,G'}^2
                      \le O(n^{-2A_2-2})                            \tag{20}
$$
for some fixed $d_1$. Indeed (9)–(10) of [all rate half budget](prediction.md#all-rate-half-budget) apply to each good conditional model with the fixed private reassembly here. The overlap exponent is $1/2$ by sitewise centering and the $\ell^2$ bound on $p_i$ in §1. To simulate a private input on $G'$, project the new Gaussian response off the full span of earlier opposite private inputs **and the opposite public frame**, which removes all padding. The fixed fields and normalized input formulas compute the raw test on its true private replies for all $W'$. Smoothing uses its polynomial Lipschitz bound, and $|\psi|\le2\sqrt n$ costs only a further fixed degree allowance. The hypotheses of [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) hold on the good conditioning laws, uniformly in $t,s$. One may also couple $G'$ by using $tG+sZ'$ for a full independent iid table $Z'$ on the newly sampled residual, entirely independent of the projected filler.

Use (4) for every tuple of length at most $d_1$, with $A_1>A_2+2d_1+3$. There are $O(n^{2d_1})$ such tuples, each with bounded Wick second moment. Hence the Hermite projection used in (20) can be replaced by a polynomial of fixed degree in $(t,s,G')$ up to the required error. Use zero on discarded conditioning pairs, costing $\nu$ in the integrated bound by the bounded test. This polynomial has coefficients of polynomial magnitude in $n$, or one may select bounded coefficients of the same function on the circle by interpolating on fixed equally spaced angles. Average with $G'=tG+sZ'$ as above. Conditional Jensen gives the asserted error in $L^2$ of the history and $G$ for each $t,s$ on the circle. The averaging yields a polynomial in $t,s$ since the selection of good pairs, $B$, all projections and bases are fixed over the circle. Average its values at $(t,s)$ and $(t,-s)$ and replace every $s^{2j}$ by $(1-t^2)^j$. This gives $q_{A_2}$ with the required accuracy. This symmetrization works even for a discontinuous choice of the deleted set as a function of the filler.

For completeness, at each fixed table list $r$ the Taylor coefficients at zero of $\mathbb E_Z f(tr+\sqrt{1-t^2}Z)$ are $(\mathcal P_j f)(r)$. This follows by testing the density derivatives against the Hermite generating function, since the density derivatives at zero divided by the standard density are polynomials. Through any fixed $D+1$ the $L^1$ norms of density derivatives on $[0,1/2]$ are bounded by a polynomial in $n,\|r\|_{\rm F}$ by substitution of the standard Gaussian. The test is bounded and $r=W/\epsilon$ has polynomial moments, hence the Taylor remainder after degree $D$ is at most $n^{B_1}t^{D+1}$ in the required $L^2$ for a fixed $B_1=B_1(D)$.

Take $D=\deg q_{A+1}$, then a higher accuracy $A_3>A+2+D(B_1+A+4)$ with its own degree. By interpolation at finitely many fixed points of $[0,1]$, every coefficient of $q_{A_3}-q_{A+1}$ is $O(n^{-A-1})$ in $L^2$, and every coefficient of $q_{A_3}$ is $O(\sqrt n)$. Compare the Taylor polynomial of $a$ through $D$ with the first $D+1$ coefficients of $q_{A_3}$ at $ih,\ 0\le i\le D$, $h=n^{-B_1-A-4}$. Rescaling and interpolating on this fixed grid costs at most a constant times $h^{-D}$ in each coefficient. Thus their coefficients differ by
$$
             O(h^{-D}n^{-A_3}+n^{B_1}h+\sqrt n\,h)=O(n^{-A-1}).
$$
For $D=0$ use the value at zero directly. Evaluating the comparison at $t=1$ and using $a(1)=f(W/\epsilon)$ proves (2). All the projections in (2) are those of the original observable $f$ at fixed public constants.

### 6. The noise scale

Take $(t,s)=(1,0)$. Write $\sigma^2$ for the variance of $\psi(T)$ conditioned on the history alone, integrating $G$ as well as fresh draws. By (5),
$$
        \mathbb E\sigma^2=(1+O(n^{-\delta'}))\mathbb E v_0
                                            + O(n^{-A}).           \tag{21}
$$
At $(1,0)$ the left side is independent of the filler. One can integrate over the good pairs first, with bounded-output cost $\nu$ on the bad pairs. There is an elementary gain in the variance of the mean. For each fixed positive Hermite degree in $G$, (11)–(16) of [all rate half budget](prediction.md#all-rate-half-budget) give conditional squared norm at most $\widetilde O(n^{-1})\sigma^2+\nu$. The proof uses no computed quadrature. In detail, center the test by its conditional mean over both $G$ and the fresh draws and insert a common cutoff. At a fixed exact partition of the $2e$ ends into $v$ distinct labels, replace any subset by their zero-order independent mark means. The remaining set $Z$ includes every leaf and at least one latest output since those means vanish. The distinct-label array of expectations on this set has squared Frobenius norm at most $\widetilde O(1)\sigma^2+\nu$ by the Bessel bound there. This argument uses only the $\widetilde O(p_i)$ error of each marked site and bounded squared sum of the $p_i$. The possible factor $\sqrt n$ on the original test costs only a polynomial on exceptional events.

Summing the omitted labels and squaring the extracted $\epsilon^e$ costs a factor $n^{v-|Z|-e}$ up to logarithms. Here $e-v+|Z|\ge1$, since each tree component has at least two leaves, every other component has at least as many edges as vertices, and $|Z|\ge1$. Fixed-degree symmetrization and the finite pattern count cost constant factors. Thus the bound follows. Use (20) with arbitrary accuracy for the remaining degrees. Orthogonal decomposition and (21) now give (3) by the law of total variance. No lower bound on $v_0$ at an individual history is necessary. $\square$

### Consequence for the trained model

Under the public construction in [unconditioned spike covariance](conditioned-matrices.md#unconditioned-spike-covariance) the above hypotheses hold throughout its fixed small critical interval. The construction of [observable site recoding](observable-inputs.md#observable-site-recoding) permits a fixed periodic replacement of harmless bits within its stated operand convention. Thus (2) and (3) reduce advice-free estimation in this range to the actual-table contraction problem for full iid Wick tensors. In this contraction the work estimate must account for evaluating the projection away from the iid law. The analytic proof alone does not license dropping the same terms as in that law.
