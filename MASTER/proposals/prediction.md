# Estimation with the training data

[Master](../../MASTER.md) · **Proposed proof**

Replay exposes extra directions. The first argument gives a conditional estimator and the last two supply quadrature.

1. [Half-budget Wick estimation throughout a critical interval](#all-rate-half-budget)
2. [Deterministic quadrature for marked sums with some diffuse directions](#fourier-marked-quadrature)
3. [Stable low-rank extension of distinct-index tensors](#distinct-tensor-extension)

Section and equation numbers are local to each argument.

<a id="all-rate-half-budget"></a>

## Half-budget Wick estimation throughout a critical interval

**Theorem.** Fix the scalar-free training and inference templates of [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) and a fixed number of steps. There is $c_*>0$ depending on these templates and the step count such that every regular architecture with implemented effective rate $|c|=|\eta|N^{-\sigma}\le c_*$ eventually admits, for each integer $k\ge0$, an estimator and explainer with
$$
          a_{N,m}\le K(1+\ln N)^K V_N N^{-k-1}
      \quad\text{for }m\ge K(1+\ln N)^K N^{\lceil k/2\rceil}.       \tag{1}
$$
The definitions are [classes](../definitions/CLASSES.md), [estimator](../definitions/ESTIMATOR.md), [explainer](../definitions/EXPLAINER.md), [regular](../definitions/REGULAR.md) and [mechanistic to order k](../definitions/MECHANISTIC_TO_ORDER_K.md). In particular (1) holds for **every** scalar-free lazy architecture, including all rates of decay, arbitrary fixed reuse of square matrices in both orientations, and maxima in training and inference. The dense branch uses the training-draw advice of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md). We do not assert removal of that advice here.

The earlier rates in [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md) and the extended rates in [the critical interval theorem](lazy-training.md#interval-of-critical-rates) gave the general $N^k$ budget through a randomized coefficient estimate. The new steps are the covariance lower bound on a diffuse set of sites in [sparse gaussian observability](transfer.md#sparse-gaussian-observability), deterministic low-rank quadrature in [fourier marked quadrature](prediction.md#fourier-marked-quadrature), the Frobenius norm of centered exact marked tensors below and the repeated-label extension of [distinct tensor extension](prediction.md#distinct-tensor-extension). These work even with public orthonormal directions supported at a single site. This proof does not use cumulant expansions of the full score distribution.

### 1. Public coupling and private fields

Write $n=N$, $b=\lceil\log_2(n+1)\rceil^2$, $\epsilon=n^{-1/2}$, $\widetilde O$ for fixed powers of $b$ and $\nu$ for quantities $O_A(n^{-A})$ for every fixed $A$. We use the training, public preparation, discrete coupling and advice verification of [slow lazy estimation](lazy-training.md#slow-lazy-estimation), with its cited fast branch [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md) and its extension to the critical interval. The independent checks of the finite transfer and margins are in [Weighted transfer](transfer.md#weighted-transfer), [lazy transversality](training-fields.md#lazy-transversality) and §7 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability). We recall precisely the outputs of this preparation that we need. We first treat positive step count, a live square product, $t_I\ge n^2 b/16$ and readout a mean or row product. The other cases and advice accounting are in §8.

On the ideal real coupling take the exact padded training transcript and all public inference calls, as in (4)–(8) of [lazy training with polynomial loss](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md). The slow and critical range uses the reduced real replay of the slow lazy theorem and the fast range uses the original comparison estimates. Denote the public data by $\Theta$. Conditional on $\Theta$, each model operator has the representation
$$
      W=K+\epsilon Q_{V_0}G Q_{U_0},\qquad
      K=\sum_{\lambda=1}^{a} B_\lambda A_\lambda^\top/n .          \tag{2}
$$
Here $Q_D=I-\Pi_D$ projects off the columns of $D$, $U_0,V_0$ are empirical orthonormal frames, $G$ is a full standard Gaussian matrix independent of $\Theta$, independent across names, and the transposed formula uses $G^\top$, exchanges the frames and transposes $K$. The dimensions are $n'=n+O(1)$ using public padding and normalization by $n$. All list sizes are fixed. A fresh matrix has no frames, $K=0$, dimension $n$, and its own standard Gaussian matrix. Write $[u,v]=u^\top v/n$, also for column lists. On good public data the factors $A_\lambda,B_\lambda$ have bounded empirical second norms, allowing individual entries of order $\sqrt n$. Indeed the normalized observations on the two orthonormal frames and the bounded factorizations of the rank updates give precisely these bounds. All public quantities for the **local inference** formulas, aside from these factors and frames, have polylogarithmic maxima and the private pivot lower caps are inactive with fixed positive slack. Conditions used in the estimation are on $\Theta$ alone, with failure probability $\nu$.

Use the private basis queries in §1 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability), with the same conventions for $h_j,R_j=r_j+y_j$, site expectations $P_i$ and extra sites. At the independent reference law the initial fresh site variables and all $y_j$ are independent standard normals, independent between sites. The local fields are fixed expressions in arithmetic and maxima, with growth and Lipschitz bounds on balls given by powers of $b$ times fixed polynomials in the private variables. Write $\langle u,v\rangle_0=n^{-1}\sum_iP_i u_i v_i$. The input Gram in each private oriented name is identity in this inner product. For model calls the private inputs and answers are centered at every site. The raw input reassemblies and all skipped identities hold also at the actual private responses with $y_j$ defined to be their value minus $r_j$. In particular $h_j$ as a function of the earlier private arguments is the actual input at that stage. At model calls it is extended by zero to the extra coordinates. Define the actual clipped output on this coupling by
$$
  F=\operatorname{cl}(s_\Theta+\rho T),\quad
  T=\epsilon\sum_{i=1}^n(o_i-P_i o_i),\quad
  s_\Theta=\rho\epsilon\sum_{i=1}^n P_i o_i,\qquad
  \rho=\begin{cases}\epsilon&\text{mean},\\1&\text{row},\end{cases}
                                                                    \tag{3}
$$
where $o$ includes the row entry in the row case and $\operatorname{cl}$ clips to $[0,2]$. We use the clipped output itself in all the variance estimates.

For $f(\Theta,G)=\mathbb E[F\mid\Theta,G]$ the coupling provides
$$
      \|\mu_N(W_{\rm grid})-f(\Theta,G)\|_2=\nu,\qquad
      \mathbb E\operatorname{Var}(F\mid\Theta,G)=V_N+O(\nu).         \tag{4}
$$
This includes completion of the supplied training draws and additional Gaussian fillers. Indeed on the joint space of these inputs, the fresh inference seed remains independent. The original mean conditioned there is the grid mean. Apply conditional Jensen to the output coupling for the means and the independent two-seed identity for the variances. The negligible failures admit bounded fallbacks. The public preparation has $\widetilde O(n^2)$ printing and size, providing the needed public arrays and the realized standard tables with precision $2^{-b+o(b)}$ on this coupling. The full grid and real training comparison uses the microscopic decision guards in the cited training results. In particular the numerical replay does not require a lower bound on a nonzero unpadded joint pivot at fast rates.

### 2. Conditional law and score list

Here we detail the conditioning formulas so the large public coordinates can be tracked. Use a current private query with its matrix oriented forward. Let $U,V$ append to $U_0,V_0$ the earlier private inputs on the same and opposite sides. Let $Y,Z$ be the earlier corresponding responses of the **random part** $W-K$, with zeros on the frames. Thus an earlier private column in $Y$ is $r_l+y_l-Kh_l$, and its counterpart in $Z$ uses the transpose. Use
$$
 \begin{split}
 \Lambda&=[V,V],\qquad a=[U,U]^{-1}[U,h],\qquad
 h'=h-Ua,\qquad v=[h',h'],\\
 w&=\epsilon^{-1}([Z,h]+[V,Kh]-[V,r]),\qquad u=\epsilon V^\top y,\\
 B&=Q_V(Ya+Kh),\qquad d=\epsilon V\Lambda^{-1}w+B .
 \end{split}                                                       \tag{5}
$$
The letter $B$ without an index denotes the orthogonal mean in (5). Conditional Gaussian exposure gives
$$
          y=d+\sqrt v\,Q_V\xi,\qquad u=w,                           \tag{6}
$$
with $\xi$ an independent standard normal vector. Indeed the random part has prescribed columns on $U$ and transpose columns on $V$, with remaining independent Gaussian projection $\epsilon Q_V G' Q_U$. Use $[Z,U]=[V,Y]$ and $r\in\operatorname{span}V$. These statements hold on the full-rank part of the true history. The corresponding exact simulation on singular histories uses actual spans or a dummy orthogonalized direction when the new coefficient is zero. This is (4)–(5) of [conditioned half-budget estimation](local-integrals.md#conditioned-half-budget), with extra sites for model calls.

For a site field $a$ write $X(a)=\epsilon\sum_i(a_i-P_i a_i)$. The fixed scalar scores $\mathcal X$ used in (5) include the input and answer products for the brackets, the local fields for the readout and the products needed for $B^\top y,\|B\|^2$. Explicitly, expand $K h_l$ into the $B_\lambda$ columns and the scalar brackets $[A_\lambda,h_l]$ (or transpose), expand $Q_V$ by its Gram formula, and use
$$
          [u_1,u_2]=\langle u_1,u_2\rangle_0+\epsilon X(u_1u_2)
$$
for two columns. Add $X(Ry)$ for each earlier column $R$ of $V$, the earlier full answers in $Y$'s orientation and the $B_\lambda$. Add $\zeta=X((y^2-1)/\sqrt2)$ at each step. Deterministic products of two public columns are just brackets of supplied arrays. Thus each random score summand uses **at most one** large public factor or frame coordinate. Dependencies between scores may be left in the list. All deterministic brackets entering the formulas are bounded by powers of $b$ by the empirical second-norm bounds. Use the independent reference law in all the $P_i$ here, including when evaluating these scores at the true arguments.

The components of $w$ are linear combinations of scores. At an opposite private column the numerator is $[R_l,h]-[h_l,r]$ by cancellation of $K$, with zero reference value by private orthogonality and the coefficients $m_{jl}=\langle h_j,y_l\rangle_0$. At a public column $V_0$ the numerator is $[K^\top V_0,h]-[V_0,r]$, with zero reference value by sitewise centering. Also $u=X(Vy)$. Consequently
$$
             M\mathcal X=\big((u_j-w_j)_j,T\big)                    \tag{7}
$$
is a fixed-size linear image of norm at most polylogarithmic. Its rows are exactly the centered sums of the transpose differences and readout of (2) in [sparse gaussian observability](transfer.md#sparse-gaussian-observability), using the public opposite frames for $p_j$ since $W^\top V_0=K^\top V_0$.

Let $D$ omit the extra sites and every site where a frame or factor of (2) exceeds $n^{1/8}$ in absolute value. At most $O(n^{3/4})$ sites are omitted. For the single-site vectors $x_i$ whose sum is $\mathcal X$ the bounds (1) of [fourier marked quadrature](prediction.md#fourier-marked-quadrature) hold with
$$
       u_i^{\rm size}=\epsilon
                \left(1+\sum_{A\in\mathcal A}|A_i|\right),         \tag{8}
$$
where $\mathcal A$ contains all frame and factor columns in (2), in both orientations. The sum of squares of these sizes is bounded, and on $D$ their maximum is at most $n^{-1/4}$ for large widths. By [sparse gaussian observability](transfer.md#sparse-gaussian-observability) with $\tau=1/8$, the lower variance bound (2) of the Fourier proposition holds on $D$. This is a condition on the public record as required.

For clarity the concentration estimates in (5)–(6) hold on polylogarithmic windows even at arbitrary large individual frame entries. In the independent reference law truncate the site arguments at $b$. Their Gaussian tails cost $\nu$ with all fixed polynomial moments. Apply the bounded-variable exponential inequality to the centered sums of the clipped fields, using (8), to bound $\mathcal X$ by powers of $b$ outside probability $\nu$. For true responses couple (6) with the reference $y_j=\xi_j$. Then outside probability $\nu$, at each call
$$
 \begin{split}
    \mathcal X_{\rm so\ far}&=\widetilde O(1),\qquad
    a,\ v-1,\ \Lambda-I=\widetilde O(\epsilon),\qquad
    w=\widetilde O(1),\\
     |y_{j,i}-\xi_{j,i}|+
     |\sqrt n\,e_{j,i}-h_{j,i}^{\,0}|
         &\le p_i=b^{C}u_i^{\rm size},\qquad
                \sum_i p_i^2\le b^{C'} .                          \tag{9}
 \end{split}
$$
Here $e_j=h'_j/\sqrt{nv_j}$ is the actual unit query and $h_j^0$ uses the independent reference $\xi$ in every previous response. The first line for a current query uses only its already available scores. For the induction, earlier errors in the second line propagate through local fields by polylogarithmic Lipschitz bounds. They change a new score by at most a polylogarithm times $\sum_i u_i^{\rm size}p_i$ by (8). This proves the score estimate for all brackets available before the next innovation. At reference brackets the input Grams are identity, $[U,h]$ has reference value zero and $[h,h]$ has reference value one. Substitution gives the first line. In $Ya+Kh$ every coefficient on the earlier full answers and the public factors is $\widetilde O(\epsilon)$, since each $[A_\lambda,h]$ is a centered bracket. The same is true after projecting in (5), by the bounded or polylogarithmic empirical second norms and $\Lambda^{-1}$. The projected-out innovation in (6) has coefficients on $V$ with conditional covariance $\Lambda^{-1}/n$, hence $\widetilde O(\epsilon)$ outside probability $\nu$. Together these prove the two entrywise estimates by increasing the powers a fixed number of times. For fresh calls omit the frame and factor terms. This proof needs no uniform bounded high empirical moment of any public frame.

### 3. Hermite cutoff and exact marked coefficients

Apply [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) to the full residual matrices $G$ in (2) with the unit directions $e_j$ at private model calls. Indeed only their components perpendicular to earlier opposite private unit directions are needed from a new response of that lemma, followed by projection off the public opposite frame. The earlier observations supply the mean. Both projections together are $Q_V$ in (6). This follows also by observing that the span of the earlier opposite private unit inputs and the public opposite frame is the span of $V$, with the two subspaces orthogonal. Fresh calls may use separately simulated independent innovations as part of the seed. On a rank failure choose an auxiliary unit direction perpendicular to the same-side previous inputs and the public frame if needed and use its output with coefficient zero. The full program is exactly simulated by using actual projections on these rare histories. Equivalently stop with bounded output and arbitrary orthogonal continuation on detected exceptional Gram events, comparing to the original for smoothing.

In two independent simulations given $\Theta$ the reference model inputs $h_j^0,\widehat h_j^0$ are centered separately at each site, so their empirical bracket is $\widetilde O(\epsilon)$ outside probability $\nu$ by truncation and concentration. The same holds for the ordinary scalar product of the two unit query directions by (9). Norm one controls all remaining events, giving the overlap moments with $\gamma=1/2$ in the cited lemma. Smoothing the matrices by an independent Gaussian perturbation at $1-\rho_{\rm sm}=n^{-C}$ costs any prescribed inverse power in $L^2$ by choosing $C$ large, using the fixed raw program's polynomial Lipschitz bounds in $G$ on polynomial boxes with fresh draws coupled identically. This uses the unnormalized input reassembly for the raw inference, before the divisions in (5). It follows that for every fixed $D_0$ one may choose a fixed degree $e_*$ with
$$
          \mathbb E\|(I-\mathcal P_{\le e_*}^G)f\|_{2,G}^2
                         =O(n^{-D_0}).                            \tag{10}
$$
One may restrict to good public data by taking zero output on the complementary public event. All estimates are uniform there. Matrix dimension $n'$ in place of $n$ changes the polynomial bounds only by fixed factors.

Conditional on $\Theta$ write $\mu=\mathbb E F$ and $\sigma_\Theta^2=\mathbb E|F-\mu|^2$. In the coefficient calculations expectations over the private program and matrices are conditional unless otherwise indicated. At a positive degree $e\le e_*$ the ordered coefficient formula is
$$
       \mathcal P_e^G f=\frac1{e!}\sum_{\lambda}
               \mathbb E\big[(F-\mu):G_\lambda:\big]\,:G_\lambda: ,
                                                                    \tag{11}
$$
where $\lambda$ runs over ordered lists of $e$ named entries including repetitions. We give details of a useful choice of marks for this formula. Use a cutoff $\chi(\mathcal X)$ from [fourier marked quadrature](prediction.md#fourier-marked-quadrature), one on a box of radius $R=b^{C_R}$ chosen to contain (9) with slack. It is supported on its enlargement by one. Earlier Grams and all $v$ there lie strictly between $1/2$ and $2$ in spectrum for large $n$. Multiplying $(F-\mu)$ in (11) by $\chi$ costs $\nu$ in each entry by (9) and fixed Gaussian Wick moments. Use one common cutoff for all terms, with its polylogarithmic order specified with the integration accuracy in §5.

On the cutoff support the conditional mean increment and covariance decrement on $G$ at a model call are respectively
$$
      \frac{(y-d)_i}{\sqrt v}\,e_{j,l},
           \qquad (Q_V)_{ii'}e_{j,l}e_{j,l'}                       \tag{12}
$$
on the oriented entries $(i,l),(i',l')$. They follow by conditional projection of a standard Gaussian matrix on the input $e_j$ with output in the orthogonal complement of $V$. Future observations update further orthogonal coordinates conditional on their histories. Transpose the entries back for the opposite orientation. Fresh calls add no information on the residual matrices given the past. The conditional Hermite generating function of the full matrices has exponent the sum over these calls of the test variable contracted against the mean increments minus half its quadratic form against the covariance decrements. This is the usual Gaussian conditional generating function, including for adaptive queries by successive conditioning. The cutoff and $F$ are measurable in the actual responses.

In the independent simulation (6), conditional on all the actual responses and initial fresh local draws, the original $\xi_j$ used at model calls have their projected components $Q_V\xi_j=(y-d)/\sqrt v$ fixed and independent Gaussian fillers on $\operatorname{span}V$. Indeed these fillers do not enter any future equation of (6). Thus using full $\xi_j$ and identity covariance in (12) before integrating the fillers gives the same generating function, since the extra mean randomness cancels exactly the extra covariance term on $\operatorname{span}V$. Differentiate in the $e$ ordered occurrences, assigning each to a private model call of its name, with ends oriented following that call. The input end is called a tail and the output end a head. Partition the $2e$ ends by their **exact equality of labels**. For a vertex $a$ of this partition with label $i_a$ define
$$
    g_{a,i}=\prod_{\text{tails at }a}\sqrt n\,e_{j,i}
                    \prod_j {\rm He}_{d(a,j)}(\xi_{j,i}),           \tag{13}
$$
where $d(a,j)$ is the number of heads at $a$ assigned to call $j$, and $\mathrm{He}$ is the probabilists' Hermite polynomial. The derivative assigned to these calls and this equality pattern contributes
$$
        \epsilon^e
        \mathbb E\!\left[\chi(\mathcal X)(F-\mu)
                             \prod_a g_{a,i_a}\right]              \tag{14}
$$
on distinct vertex labels. This is also the coefficient identity of [dense feedback with site data](../theorems/DENSE_FEEDBACK_WITH_SITE_DATA.md), (5)–(6), with the common cutoff and scalar conditional centering. The derivation above only requires (12) on the good support and explains the independent full normal coordinates in (13).

### 4. A small Frobenius norm before computing a coefficient

Let $g_{a,i}^0$ be (13) with $\sqrt n\,e_{j,i}$ replaced by $h_{j,i}^0$ and let $\mu^0_{a,i}=\mathbb E g_{a,i}^0$ in the independent site law. These expectations are polylogarithmically bounded. For every leaf $\mu^0=0$, by model input centering at a tail and the centered Hermite at a head. It vanishes also at any vertex carrying a head of a latest assigned call. In fact the positive Hermite degree of that innovation is independent of every other factor, including the tails of that very call. Expand (14) as the product of $\mu^0_{a,i_a}$ at some vertices and a marked tensor at all remaining vertices $Z$,
$$
    C_Z(i_Z)=\mathbb E\left[\chi(\mathcal X)(F-\mu)
                             \prod_{a\in Z}(g_{a,i_a}-\mu^0_{a,i_a})\right].
                                                                    \tag{15}
$$
Terms with zero means at a chosen unmarked vertex are omitted. Thus $Z$ contains all leaves and at least one vertex. The labels in $Z$ are distinct. The same tensor applies to all choices of distinct unmarked labels disjoint from these.

We claim
$$
              \sum_{i_Z\ {\rm distinct}} |C_Z(i_Z)|^2
                         \le b^{C}\sigma_\Theta^2+\nu .            \tag{16}
$$
First restrict to the high probability event of (9), including all independent normal box bounds. Its complement costs $\nu$ even after summing over polynomially many labels. Indeed $\sqrt n\,e_{j,i}$ is bounded by $\sqrt n$ on every history, the $\xi$ have fixed Gaussian moments and $F,\chi$ are bounded. On this event write each marked factor as
$$
       (g_{a,i}^0-\mu^0_{a,i})+E_{a,i},\qquad
                     |E_{a,i}|\le b^{C}p_i
$$
by (9) and polynomial evaluation. Take a fixed subset $J\subseteq Z$ of positions using errors and hold their labels fixed. Products on the remaining positions of the centered $g^0-\mu^0$ are orthogonal for distinct **sets** of remaining labels, since some independent centered site then occurs only once. For each set there are at most $|Z|!$ orders, and every product has second norm bounded by $b^C$ by independence across sites. Thus the Gram of this family has operator norm at most $b^{C'}$. This applies to the family on the full independent site law, including the true simulation as a function of those independent variables. By Bessel's inequality in this bounded-Gram form, the sum over the remaining labels of the squared expectations is at most
$$
      b^{C'}\mathbb E\!\left[
          \mathbf1_{\rm good}\chi^2|F-\mu|^2\prod_{a\in J}|E_{a,i_a}|^2
                  \right]\le b^{C''}\sigma_\Theta^2\prod_{a\in J}p_{i_a}^2 .
$$
The good-event indicator is placed in the vector being tested against the family. No orthogonality on a truncated law is invoked. Sum the error labels using (9) and combine the bounded list of subsets by Cauchy-Schwarz. This proves (16).

The bound is for the complete tensor. In particular no representation-dependent estimate on the individual sizes in a separable factorization is needed for the probabilistic error.

### 5. Computing the tensor on distinct labels

For any chosen fixed $A$, we now produce $\mu$ and a separable dyadic approximation of each (15) on distinct tuples, to absolute entry error $n^{-A}$, in total $\widetilde O(n)$ size and printing after public preparation. The ranks and dyadic lengths are bounded by fixed powers of $b$. This is the coefficient calculation replacing the simulations of [Local reference directions](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md#local-reference-directions).

First integrate the independent fillers in (13) given the true responses, as justified after (12). Expand the Hermite polynomials by ordinary polynomial arithmetic. Their means use $(y-d)/\sqrt v$ at the specified sites, and Gaussian pairings use
$$
              (\Pi_V)_{ii'}=\epsilon^2 V_i\Lambda^{-1} V_{i'}^\top  \tag{17}
$$
where $V_i$ is a row. The scaled tails are $h'/\sqrt v$. The centering means $\mu^0$ are deterministic unary data. Thus each product after filler integration is a fixed finite sum of a rational or square-root expression in the brackets, times a product over marked labels of local factors in the individual site's arguments and public data. For instance (17) separates into finitely many pairs of unary factors with a common scalar coefficient. The same expansion uses $h'=h-Ua$ and $d$ from (5). Every remaining local factor is a fixed continuous piecewise polynomial with growth and Lipschitz bounds on Gaussian boxes at most polynomial in $n$ and the arguments, allowing the public factor and frame coordinates. All common scalar multipliers are bounded by powers of $n$ on the cutoff box, with the same bound on each fixed derivative there. Deterministic products and inverses on empty lists are omitted.

For a density formula perturb (6) by adding $\epsilon V\Lambda^{-1}\delta\eta$ where $\delta=n^{-D_1}$ and $\eta$ is a new independent standard normal of dimension $a_V$, the number of columns of $V$. Thus $u=w+\delta\eta$. On the perturbed past use the same formulas (5), with the stated linear expression for $w$ in the scores. The perturbation need not satisfy the earlier exact constraints. If any needed Gram eigenvalue or $v$ leaves $[1/2,2]$, fall back to independent standard responses. The expanded scalar and mark formulas are needed only on the cutoff support and can be set to zero otherwise. Extend the active formulas to the perturbed arguments by the same bracket expressions. In particular the mean $(y-d)/\sqrt v$ used for filler integration is the original expression extended algebraically. The perturbed process is used only for a change of integration variables.

This perturbation changes the required expectations by at most $O(n^{-A'})$ for any prescribed $A'$ by taking $D_1$ sufficiently large. On the event of (9) and bounded Gaussian innovations including $\eta$, all inverses retain fixed slack. A fixed induction on (5)–(6) bounds all changes by $n^{C}\delta$ using polynomial Lipschitz constants for the local maps, projections and sums. The clipped test needs only its Lipschitz bound. The cutoff is Lipschitz with a polylogarithmic constant and the unweighted expanded factors grow only polynomially on the boxes. Off that event, both the true marks and the guarded perturbed expressions with cutoff have polynomial fixed moments, uniformly for $\delta\le1$, by the safeguarded inverses and fixed polynomial growth. This proves the assertion by Cauchy-Schwarz. The powers in the perturbation estimate can be taken independently of the later fixed polylogarithmic cutoff order, since any such Lipschitz factor is at most $n$ eventually. The identical argument applies to the unmarked expectations of $F$, using (9) to remove the cutoff at a negligible cost.

Let $n_j$ be the dimension of the current orientation, either $n'$ or $n$. In the product reference law at the current call, $u=\epsilon V^\top y$ has conditional covariance $\Lambda$ and is independent of the perpendicular component $Q_V y$. In the perturbed law the constraint coordinates are normal with mean $w$ and covariance $\delta^2 I$. The perpendicular component has mean $B$ and covariance $v I$ on that space. The conditional likelihood ratio on the good support is therefore
$$
   \frac{\phi_{\delta^2 I}(u-w)}{\phi_\Lambda(u)}
    \exp\left\{-\frac{n_j-a_V}{2}\log v
      +\frac{1-v^{-1}}2
          (n_j+\sqrt{2n}\,\zeta-u^\top\Lambda^{-1}u)
      +\frac{B^\top y-\|B\|_{\rm Euc}^2/2}{v}\right\}.               \tag{18}
$$
Here the norm in the exponent is ordinary Euclidean. The perturbation has been expressed in the $u$ coordinates with the same Jacobian in numerator and denominator. The formula is valid also for empty $V$ on omitting the density factor. Multiply over the calls. The fallback does not occur on the cutoff support. This is the formula of [gaussian transcripts](../theorems/GAUSSIAN_TRANSCRIPTS.md) and [conditioned half-budget estimation](local-integrals.md#conditioned-half-budget), permitting the arbitrary empirical frames of (2).

To apply [fourier marked quadrature](prediction.md#fourier-marked-quadrature) put all numerator densities and the clipped function of $T$ or the constant test into its $H$ using (7). The remaining likelihood factors, times the common scalar expression of a marked term, give its $W$. All expressions are functions on the entire real score box, using the bracket coordinates before imposing identities on the random sum. Expand $B$ as in §2 on earlier columns $R$. Use $R^\top y=\epsilon^{-1}X(Ry)$, and their pairwise brackets for its squared norm. At every point of the enlarged box and even on complex polydiscs of radius one about it, the Gram matrices equal identity plus $\widetilde O(\epsilon)$, $v=1+\widetilde O(\epsilon)$ and the coefficients of $B$ on the earlier columns are $\widetilde O(\epsilon)$. Moreover $u,w,\zeta=\widetilde O(1)$ there. All these estimates are direct algebraic consequences of the bracket forms at reference values from §2 and the polylogarithmic window. They do not require independence of the score coordinates. Thus $B^\top y$ and its quadratic form are bounded by powers of $b$. In the complex extension use bilinear products. The only potential large exponent is canceled by
$$
            -\log v+(1-v^{-1})=O(|v-1|^2)
$$
near one, so even after multiplication by $n_j$ it is polylogarithmic. Determinants in the denominator densities are uniformly near one. This proves the required complex bound $\exp(b^C)$ and analyticity with the branches at one, uniformly for all terms. The approximation hypotheses in §5 of the Fourier proposition follow by its polynomial constructions, using the formulas just given. Local scores and marks involve only finitely many private arguments and arithmetic and maxima after their private expectation constants have been computed. The polynomial-time integration assertion in [local computation](../theorems/LOCAL_COMPUTATION.md) applies at any specified precision polynomial in $b$.

Compute $\mu$ first, using the constant and clipped scalar tests, then the marked terms separately for $F$ and for the constant. Multiply the latter estimate by the computed $\mu$ outside the quadrature. All resulting exact integrated factors before combination are bounded by fixed powers of $n$, from the Gaussian moments under the true or guarded perturbed process. Increasing $A'$ covers these polynomial amplifications. A common $\chi$ can be taken by selecting the cutoff order in §2 of the Fourier proposition large enough for the entire finite list of terms after fixing the window, perturbation scale and precision exponents. Smoothing and quadrature work with any larger such fixed order by increasing the frequency bounds. This proves the asserted cost and accuracy with exact public coefficients. The next section verifies that only the supplied public precision is needed.

### 6. Stability of the public inputs to the integral

The supplied public inputs do not in general have the precision of the intermediate Fourier computations. Comparing individual frequency terms to measured public values would be insufficient. We compare the integrals before Fourier inversion.

Use the independent shifted rounding of [dense feedback with site data](../theorems/DENSE_FEEDBACK_WITH_SITE_DATA.md) with mesh $2^{-\lfloor b/3\rfloor}$. Each grid origin is shifted by an independent uniform multiple of the mesh divided by $2^b$ in its first period. Exact and prepared public data differ on the good coupling by at most $2^{-b+o(b)}$ per supplied coordinate. The probability of disagreement of any rounded coordinate is negligible by the mesh ratio and a union bound over polynomially many coordinates. In the analysis condition also on the rounding coins. The ideal rounded data then depend only on $\Theta$ and these coins, so remain independent of $G$ conditional on $\Theta$. Their coordinate errors are bounded by $2^{-b/3+O(1)}$. Use the completed $G$ itself only in the final graph evaluations. A disagreement costs only its clipped failure probability.

From the rounded data use the site expressions and recompute all centers $P_i$ of local scores in that law. Means of the reference marks are treated in the same way, retaining the prescribed omitted patterns of §4. Use the same algebraic formulas in the score variables as above, keeping the structural constants at zero or one where they were known at the exact reference law. For other deterministic brackets or array coefficients one can recompute them from the rounded data by the same site integrations and fixed sums. This defines a nearby integral. It need not be the law of a Gaussian completion of some perturbed training history. Its site vectors are exactly centered in the independent law before numerical integration. They obey (1) and (2) of [fourier marked quadrature](prediction.md#fourier-marked-quadrature) with slack. Indeed every affected local function, scalar coefficient and score projection matrix changes by a negligible amount in the needed second norms or scalar magnitudes by the fixed Lipschitz and polynomial bounds. For the lower covariance bound keep the same set $D$ of sites, which is used only for the proof. The changes have negligible aggregate second norm even by summing the individual errors. All complex bounds following (18) persist, by the same structural constants and polynomially small discrepancies. Dyadic data can now be used at any internal guard precision. Exact recomputation of private Gaussian centers or scalar square roots in this nearby integral is understood as evaluation to the required number of bits using the local algorithms. For each polynomial requested in $b$, their approximation errors can be made smaller than $2^{-P(b)}$ for the prescribed polynomial $P$, with polynomial cost per site. Such internal errors are covered by the precision estimates of the Fourier proposition and its elementary polynomial approximations.

Here is the comparison in detail. Let $\mathcal L$ denote the **positive full product** of (18) in the perturbed law at the exact public data, including its numerator densities. Let $\widetilde{\mathcal L}$ denote the corresponding algebraic product using the rounded data and the centered site arguments just specified. Work in the single independent Gaussian reference space, and denote its exact and nearby score sums by $\mathcal X,\widetilde{\mathcal X}$. On the box where all reference normals have magnitude at most $b^{J_0}$ for an arbitrarily large fixed $J_0$, every scalar, array and score change is bounded by $n^{C}2^{-b/3+O(1)}$ by the local Lipschitz bounds, the fixed empirical reductions and bounded pivot inverses. Such estimates also hold for the differences of each marked local multiplier, common scalar factor and clipped function. The cutoff is polylogarithmically Lipschitz. Wherever either cutoff is nonzero the exact scores are in the window enlarged by two and the nearby scores differ negligibly. All operative Grams are uniformly invertible there. In particular
$$
       |\log\widetilde{\mathcal L}-\log\mathcal L|
                              \le n^{C'}2^{-b/3+O(1)} .            \tag{19}
$$
Indeed all operations in the log likelihood have polynomial Lipschitz bounds on these boxes, including the factors $\delta^{-2}$ in the Gaussian log densities. This loses a fixed power of $n$ only. On this region the original density $\mathcal L$ is the true likelihood of the guarded perturbation of (6), so the integral of $\mathcal L$ restricted to the region is at most one. By (19) the change of each full integrand on the box is bounded by $\mathcal L$ times a negligible quantity, using polynomial bounds on the other factors. This controls the integral even when the individual exponential terms after Fourier separation can be enormous.

For the discarded Gaussian tails of the independent reference space, either cutoff and the likelihood on its support are bounded by $n^C\exp(b^{C'})$ by the estimates following (18), for fixed exponents independent of $J_0$. Other marked local factors have polynomial moments there by their growth. Take $J_0$ sufficiently large that the Gaussian tails dominate this exponential, also after summing over the sites. This proves a negligible discrepancy between the nearby and original integrals. The construction of §5 thus gives the required simultaneous absolute entry accuracy on the supplied public data. All uses of the Frobenius bound below are conditional on the ideal rounded public record and coins, with the exact conditional variance $\sigma_\Theta^2$ from before rounding.

### 7. Extending labels, truncating and contracting

Choose $D_0$ in (10) large relative to $k$ and the inverse-noise exponent of [regular](../definitions/REGULAR.md), and keep $e_*$ fixed henceforth. All subsequent fixed absolute entry accuracies can be made arbitrarily high after this choice. Write $\widehat C_Z$ for the dyadic separated approximation on distinct tuples. From (16) and its at most $(n')^{|Z|}$ entries,
$$
        \|(\widehat C_Z)_{\rm distinct}\|_F
               \le b^C\sigma_\Theta+O(n^{-D_2})
$$
for an arbitrarily large fixed $D_2$ after increasing the requested entry accuracy. Use [distinct tensor extension](prediction.md#distinct-tensor-extension) to produce a new separable tensor $C'_Z$ equal to $\widehat C_Z$ on all distinct labels and satisfying
$$
                    \|C'_Z\|_F\le b^{C'}\sigma_\Theta+O(n^{-D_2+1}).
                                                                    \tag{20}
$$
The extension is a product mask forbidding repeated values in a polylogarithmic list of selected labels, so retains polylogarithmic dyadic length and rank. The construction is applied to the actual computed dyadic arrays. Use dyadic approximations to $\mu^0$ with the same requested accuracy at all unmarked vertices. A fixed number of centered terms and means are involved, and the tensor on distinct labels remains uniformly accurate after multiplication by these means by their polylogarithmic bounds. The zero patterns identified in §4 remain absent.

Now enforce distinctness of the entire label tuple in each term by ordinary inclusion-exclusion over vertex coincidences. This yields unrestricted graphs with possibly merged vertices. Each merged vertex is marked precisely if it contains at least one of the original marks. There are a fixed number of graphs before expanding their separated tensors. Let $v$ be the new number of vertices, $z$ the new number of marks, and $\ell$ the number of leaves. Then $z\ge\max(1,\ell)$ since all original leaves were marked and merging vertices of positive degree cannot produce another leaf. Write
$$
                              s=e-v+z .
$$
On the unrestricted label tuple the coefficient tensor before the common $\epsilon^e$ and fixed combinatorial constants has squared Frobenius norm at most
$$
                    b^{C} n^{v-z}\sigma_\Theta^2+O(n^{-D_3})       \tag{21}
$$
with $D_3$ as large as needed. Indeed the merged marked assignment injects into full tuples of $C'_Z$ on the corresponding diagonals. Sum there using (20), bound each unmarked factor by its maximum, and sum the $v-z$ remaining free labels. This proves (21) for the **whole separated expression**, irrespective of individual amplitudes. Every ordered edge-entry tuple in this graph determines all vertex labels, since no vertex is isolated before Wick inversion. The squared Gaussian norm of the entire Wick sum conditional on the public data and coins therefore costs at most $e!$ times this squared coefficient norm, by the Wick matching identity or orthogonal symmetrization. With $\epsilon^e$ restored the bound is
$$
                        b^C n^{-s}\sigma_\Theta^2 + O(n^{-D_3}).    \tag{22}
$$
The graph count here depends on the fixed architecture and cutoff only. Each of these graphs will be retained or discarded as a whole.

For the untruncated sum of these graphs the approximation error to (11) is as small as required. Indeed on distinct labels the extension is unchanged. Summing the fixed assignment and equality patterns recovers precisely the ordered coefficient arrays to the specified accuracy, with (14) costing an additional negligible error. The total squared norm of coefficient errors is bounded by $1/e!$ times the squared sum of entry errors in the ordered unsplit normalization of (11), using the same symmetrization argument. At most $O((n')^{2e})$ entries occur for a fixed degree. The degree-zero term is the computed $\mu$. Thus choosing the entry accuracy sufficiently high gives squared error $O(n^{-D_0})$ to the full retained Hermite projection.

For each graph $s\ge1$ and, if $s\le k$, its contractions cost $O((n')^{2+\lceil k/2\rceil})$ per separated summand by [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md) with $p=z$. In particular there are no positive-degree retained graphs at order zero. Set
$$
             V_*=\mathbb E\sigma_\Theta^2
                    =\mathbb E\operatorname{Var}(F\mid\Theta).
$$
From (10), (22) and the full approximation error, the matrix-dependent part of $f$ has squared norm at most $b^{C}n^{-1}V_*+O(n^{-D_0})$. By total variance and (4),
$$
       V_* = V_N+O(\nu)+\mathbb E\operatorname{Var}(f\mid\Theta)
                \le V_N+b^{C}n^{-1}V_*+O(n^{-D_0}).
$$
Here the true coupling can use a bounded zero fallback on bad public data at negligible cost. Taking $D_0$ above the regularity exponent proves $V_*=O(V_N)$. Now omit $s>k$. Summing (22) over the bounded number of graph types and using (10) gives total mean squared error
$$
           \widetilde O(V_N n^{-k-1})+O(n^{-D_0})
                     =\widetilde O(V_N n^{-k-1})                    \tag{23}
$$
if $D_0$ was chosen above the regularity exponent plus $k+1$. This avoids any lower bound of natural-scale type on the output variance, and includes readouts near or beyond a clipping boundary.

For a retained graph expand the polynomially many in $b$ separated summands of the extended tensor and multiply unary entries at every merged vertex. Wick inversion and elimination are exactly those of [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md), valid for repeated names and both orientations with labels unrestricted. Use the prepared dyadic $\widehat G$ in these calculations. Its difference from the true $G$ is negligible entrywise on the good coupling. Although some individual separated summands are large, for each fixed label tuple the **combined** coefficient is bounded by a fixed power of $n$ by (20) and the unmarked bounds. Thus evaluation of the retained polynomial at $\widehat G$ in place of $G$ costs only a polynomial multiple of the entrywise discrepancy on the Gaussian boxes, by its fixed degree and polynomial number of terms before graph elimination. This estimate requires no independence of the final table errors. To realize these cancellations unambiguously, perform the graph contractions in exact dyadic arithmetic, keeping the common powers $\epsilon^e$ and rational combinatorial factors outside. The depth of products in each graph is fixed, each sum has polynomial length and there are polylogarithmically many separated summands. All intermediate bit lengths are therefore polylogarithmic. The final common factors can be evaluated by bisection and division with polynomially many bits in $b$, taking extra guard bits even for the largest intermediate magnitudes. The final clipping to the output grid costs the stated endpoint and rounding error $O(2^{-b})$. Clipped failures cost at most four times their probability in squared error.

### 8. Remaining branches, advice and printing

At zero steps use [random wide networks are mechanistic at every order](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md). The direct scalar terminal cases and the branch without a live square use [Terminal sums](../theorems/LAZY_TRAINING_WITH_POLYNOMIAL_LOSS.md#terminal-sums) and the same box margins as in the critical interval theorem. That branch uses $\widetilde O(n)$ work for negligible absolute error and needs no advice. Its use of open boxes requires only fixed positive frequencies for a finite required list. We now treat a live square.

#### Few surviving model bits

If $t_I<n^2 b/16$ at arbitrarily large widths, the real **clipped** inference must be independent of all model square matrices, as a function on all formal inputs at all widths. To see this, use the few-surviving-bits argument of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md). Each such matrix has at least one off-diagonal word with fewer than $b/2$ surviving bits. At fixed other formal inputs on polynomial boxes, varying that word on its grid gives at most $2^{b/2}$ outputs. Uniform grid approximation and connectedness of the real clipped image bound its oscillation on every required polynomial interval by $n^{O(1)}2^{-b/2}$. Simultaneous permutation of sites gives this for every off-diagonal entry at arbitrary other formal values. One can vary all off-diagonal entries at negligible total cost by telescoping.

Suppose instead there is a fixed witness of a positive gap at width $n_0$ from changing only model square inputs. Replicate each site $m_0=\lfloor n/n_0\rfloor$ times. For large $n$, $m_0\ge2$. For each unscaled square matrix $M$ use in the copied block $(i,j)$ the constant $\sqrt{n/n_0} M_{ij}/m_0$. In each diagonal block put **zero on its main diagonal** and put $\sqrt{n/n_0}M_{ii}/(m_0-1)$ elsewhere. Each oriented normalized product on copied vectors reproduces the old answer at every copy by its row and column sums. Set cross blocks involving unused sites to zero, use fixed bounded local values there, replicate all vector entries and scale copied unscaled row entries by $\sqrt{n/n_0}/m_0$, with zeros on unused sites. The scalar-free row can be used only for its terminal reduction. Thus a row gives the same output, and a mean changes by $O(1/n)$ since only a bounded number of sites remain unused. All assignments lie in a polynomial box. The two new assignments differ only on model off-diagonals, with a clipped gap bounded below by a positive constant, a contradiction. This proof uses only the original path convention and the formal-word comparison, without any need to distinguish two uses of an operand in a scalar gate.

Set the model matrices to zero in the real calculation. We use the fresh-only construction of [fresh matrix recovery](observable-inputs.md#fresh-matrix-recovery), explaining carefully the finite moments and box requirement at fixed small $c$. Complete missing model vector and row digits by the capped independent procedure there. A completion agrees on the visible digits, preserves the rounded inference output for each fresh seed, and conditional on the true words has polylogarithmic maxima, fixed moments bounded by a constant times the corresponding true moment plus a constant, and a fixed positive chance of approximating a true bounded word within any given fixed tolerance. This follows by retaining each specified bit, drawing unobserved fractional bits fairly, taking unobserved integer bits of weight $2^j$ to be one with probability $2^{-(j+1)^2}$ up to a polylogarithmic cap and zero beyond, and enforcing sign and range validity as in that theorem. Simultaneous versions for any fixed finite list follow by conditional independence over the sites and the exponential inequality on the polylogarithmic boxes.

For the needed margins take prescribed upper bounds for the moments of order $p=2,3,\ldots$ of the original site tuple, each strictly greater than its initial Gaussian moment. Enumerate a countable rational basis of open boxes, and prescribe positive frequencies in smaller closed interior boxes using still smaller initial Gaussian boxes with fixed positive slack. For **each finite prefix** of these conditions the true trained tuples satisfy them outside probability $\nu$ for all sufficiently small $c_*$ and large $n$. In the slow and critical range this follows from the fixed-power comparison (3) of the critical interval theorem by choosing $c_*$ sufficiently small after the prefix. In the fast range use the empirical second-norm comparison of [logarithmic decay with maxima](../theorems/LOGARITHMIC_DECAY_WITH_MAXIMA.md) and polylogarithmic maxima, taking the exponent $C_*$ of that branch large enough for the finite list before the rate split. At each initial box use Gaussian concentration and bound the fraction leaving it by the squared displacement divided by the squared distance to the boundary of the chosen larger box. The grid coupling costs only negligible additional error. Consequently one may prescribe an entire countable sequence of moment bounds and closed interior box lower frequencies for the **completed** tuples, depending only on the initial bounds and completion law, such that each finite prefix is available in this same sense. These constants are chosen before deciding the size of the prefix. The empty tuple of local model variables is immediate.

In the fresh-only private reference construction of the cited result, a fixed finite prefix suffices to secure all positive private pivots and a fixed positive lower eigenvalue of the joint covariance of the opposing private constraints and the readout. For completeness, use raw input identities on the full formal space, with absence of any model matrix calls, to fix the retained list. If no prefix sufficed, take measures satisfying increasingly long prefixes with a failing or arbitrarily small pivot or covariance eigenvalue. Tightness from the second moment gives a weak subsequential limit. Upper bounds for all the higher moments give convergence of each fixed continuous polynomial-growth integral by truncation. Lower frequencies in the closed interior boxes imply full support by the closed-set inequality for weak convergence. At this limit every retained private input has positive pivot, since earlier raw replies have independent new normal innovations with positive scales and a zero residual would be a continuous identity on the full formal space. A zero covariance relation with nonzero readout coefficient would imply an exact scalar determined by the site data for all inputs, by summing the transpose identities as in §2 of [sparse gaussian observability](transfer.md#sparse-gaussian-observability). This contradicts regularity and the real independence of model squares just proved. With zero readout coefficient a latest innovation and orthonormality eliminate each constraint. Thus all limiting pivots and the joint covariance are strictly positive. Inductively, the finite formulas and their moments converge at each positive limiting pivot, using uniform convergence on compact sets and higher moments on tails. This is the required contradiction.

Fix that prefix now and choose the fast exponent large and the interval endpoint small enough once for these bounds. The list of moments and boxes concerns only the private reference law and its constraints, independently of $k$. For computation use the unmarked part of §§2,5–6 above with empty model list. Every remaining site is diffuse by the polylogarithmic maximum, and the covariance just proved gives (2) of the Fourier proposition. No additional constant high empirical moment is required for precision estimates. This gives the fresh-only scalar expectation to any prescribed inverse-polynomial accuracy in $\widetilde O(n)$ work after locating the words. Clipping and coupling transfer this expectation to the actual model with the required error. Indeed the completed grid inputs preserve the grid output by pruning. On these inputs the uniform continuous arithmetic comparison applies and the model matrices can be dropped in the real clipped function. Jensen then transfers the means over the fresh seed. Failures have bounded clipped cost. If the small-bit branch occurs only at finitely many widths, one inference copy there suffices by enlarging the constants.

#### Resource accounting

For $t_I\ge n^2 b/16$ use the original training advice of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md). Send each surviving random training input with a training child once, in first internal edge-tail order. The rest of the surviving inputs already occur at the model boundary. The list costs $O(t_T)$ and has length at most $t_T$ and at most $O(n^2 b)=O(t_I)$ in this branch. Use the printer timeout of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md) to decide whether to send it. Timeout implies $t_I>t_T$ so it is always safe to send the list then, even if ignored. Otherwise use the threshold above. This is a linear edge scan, printing in $O(1+t_T)$ and costing $O(t_T)$, including the empty case. The estimator regenerates the pruned templates in $\widetilde O(n^2)$ size and time for the live square branch, recovers the transmitted and directly visible inputs, and fills all other training bits independently. Those bits had no path to the output. This restores the joint law of the supplied model and training draws required for (4).

In the dense branch the preparation is $\widetilde O(n^2)$ and the separated coefficient, completion and scan work in §§5–7 is $\widetilde O(n)$ after that preparation. The retained graph evaluations in §7 cost $\widetilde O(n^{2+\lceil k/2\rceil})$ including all dyadic guard arithmetic. All fixed decisions, powers, schedules and tolerances can be selected as constants for a fixed architecture and order. The choice of the critical interval depended only on the finite training, pivot, covariance, trace and box margins, determined before any precision powers in this algorithm. Local polynomial-bit algorithms cost polynomially many NAND gates and printing operations in $b$ by bounded-loop simulation. All long loops use fixed address formulas or padded scans with masked choices. Public template and graph printing use the same conventions as [Wick expansion](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md#wick-expansion). A live square has $t_I=\Omega(n^2)$ by [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). At $m\ge K(1+\ln n)^K n^{\lceil k/2\rceil}$ the stated procedure therefore fits the estimator budget, using integer comparisons with a ceiling binary logarithm and sufficient constant slack. Ignore surplus budget. At smaller budgets and finitely many small widths use one inference copy with the standard budget convention. Positive $V_N$ absorbs any finite exceptional accuracy cases. Combining (4), (23) and the clipped transfer proves (1). $\square$

<a id="fourier-marked-quadrature"></a>

## Deterministic quadrature for marked sums with some diffuse directions

Here we prove a uniform low-rank computation of a single-run Gaussian likelihood integral. Its smooth multiplier may be exponentially large in a **power of $\log n$**, the nuisance scores can have a singular law or just a few large summands, the readout can be clipped and the constraint kernels can be very narrow. No central limit approximation of the nuisance scores is needed. The marks in this result are at distinct sites. [distinct tensor extension](prediction.md#distinct-tensor-extension) supplies the subsequent extension to repeated labels.

Use $n'=n+O(1)$, $b=\lceil\log_2(n+1)\rceil^2$, fixed dimensions throughout, and constants $C$ allowed to increase a fixed number of times. Let $z_i$ be independent standard normal vectors in $\mathbb R^d$. The centered site vectors $x_i(z_i)\in\mathbb R^p$ obey
$$
 |x_i(z)|\le u_i b^C(1+|z|)^C,\qquad
 |x_i(z)-x_i(z')|\le u_i b^C(1+|z|+|z'|)^C |z-z'|,
 \qquad \sum_i u_i^2\le b^C .                                     \tag{1}
$$
Set $X=\sum_i x_i(z_i)$. Let $M:\mathbb R^p\to\mathbb R^{r+1}$ have norm at most $b^C$. Its last row is the readout. The sole lower variance assumption is that, for some $D\subseteq[n']$ and some fixed $\delta_0>0$,
$$
     \max_{i\in D}u_i\le n^{-\delta_0},\qquad
     \operatorname{Cov}\!\left(\sum_{i\in D} Mx_i\right)
                  \succeq b^{-C} I.                                \tag{2}
$$
The variance of other directions may vanish. None of $D,u_i$ have to be computed. For a fixed mark count $m$ take local functions $L_{a,i}(z)$ of growth $\le n^C(1+|z|)^C$, for $a\in[m]$. Empty marks and zero-dimensional constraint lists are allowed.

Let $R\ge1$ be an integer bounded by $b^C$. On the enlarged box $[-R-1,R+1]^p$ use a real or complex function $W$ analytic on complex polydiscs of radius $b^{-C}$ about every point, bounded there by $\exp(b^C)$. Extend the product with the cutoff below by zero outside the box. In the last $r+1$ coordinates let
$$
 H(w,t)=\phi_{\delta^2 I_r}(w)\,h(t),\qquad n^{-C}\le\delta\le1 .    \tag{3}
$$
Here $\phi$ denotes Gaussian density and $h$ is a continuous piecewise affine function of fixed format with polynomial growth and Lipschitz constants $\le n^C$, including constants and clipped scalars. A fixed polynomial upper bound on $|h(0)|$ suffices.

Use the following numerical assumptions, verified directly for the application.

1. Matrix and scalar data are computable to $2^{-L}$ precision in $\operatorname{poly}(L,b)$ bit operations. All $L$ used below are powers of $b$. At each site one can integrate the characteristic functions with and without one indicated mark to $2^{-L}$ precision at any dyadic frequency of magnitude at most $b^{C'}$ and bit length $\le b^{C'}$ in polynomial bit time for each fixed $C'$. The same cost suffices for the moments centering $x_i$.
2. $W$ admits a piecewise rational-coefficient polynomial approximation to $2^{-L}$ in uniform absolute error on the enlarged box, produced in $\operatorname{poly}(L,b)$ bit operations in fixed dimension. The pieces have polynomial description complexity by polynomial tests. Integration of the product of this approximation with a polynomial or the cutoff below to the same absolute accuracy fits this polynomial cost. Piecewise affine $h$ on polynomial boxes has its analogous deterministic integration procedure.

**Proposition.** For each fixed $A$ there is a compact cutoff $\chi$ on the enlarged box, identically one on $[-R,R]^p$, between zero and one, and Lipschitz with polylogarithmic constant, for which the following tensor on **distinct** tuples is approximable to $n^{-A}$ uniformly in its entries:
$$
        \mathcal C(i_1,\ldots,i_m)
          =\mathbb E\left[
              \chi(X) W(X) H(MX)
                    \prod_{a=1}^m L_{a,i_a}(z_{i_a})\right].        \tag{4}
$$
The approximation has a separable expansion $\sum_\ell\prod_a u_{\ell,a}(i_a)$ with at most $b^{C_A}$ summands and dyadic data of at most $b^{C_A}$ bits per unary entry. An empty tuple just has a scalar approximation. All these unary tables are constructed in $\widetilde O(n)$ NAND size and uniform printing time from the data, counting the stated site computations at their bit costs. The size of an individual resulting summand need not be polynomial in $n$.

### 1. Decay from the diffuse sites

First prove the needed characteristic function estimate. For $s\in\mathbb R^p,\ t\in\mathbb R^{r+1}$ with $t\ne0$ and $|s|\le b^{-C_1}|t|$, write $v=M^\top t/|t|+s/|t|$. Choosing $C_1$ sufficiently large gives
$$
    \sum_{i\in D}\operatorname{Var}(v^\top x_i)\ge b^{-C_2}
$$
by the triangle inequality in the product second norm, (1) and (2). Ignore sites with $u_i=0$. For $f_i=v^\top x_i/u_i$, its growth and Lipschitz bounds are polynomial with polylogarithmic constants. There is a set $D'\subseteq D$ on which
$$
       \operatorname{Var}(f_i)\ge b^{-C_3},
                 \qquad \sum_{i\in D'}u_i^2\ge b^{-C_3}.           \tag{5}
$$
Indeed the low-variance sites contribute at most their variance threshold times the total squared weights, while all variances of $f_i$ are bounded above by polylogarithms. Removing the $m$ marked sites from $D'$ preserves the lower bound up to a factor two by (2).

Each $f_i$ in (5) pushes standard Gaussian measure to a law dominating Lebesgue measure times $b^{-C_4}$ on some interval of length $b^{-C_4}$. Here is a direct proof. On the ball of radius $K\sqrt{\log b}$ the Lipschitz constant is $\le b^{C'}$, and tails outside in the second moment can be made smaller than any prescribed fixed inverse power of $b$ by increasing $K$. Apply the same truncation to half the expected squared difference between independent copies of $f_i$. The oscillation in the ball is at least an inverse polylogarithm. Choose points witnessing this and perturb their joining segment by perpendicular translations of length at most $b^{-C''}$ for sufficiently large $C''$. The endpoints still cover a common interval of inverse-polylogarithmic length, by the Lipschitz bound on the enlarged ball. For each such segment the image covers that interval. For any Borel subset of it, the one-dimensional measure of the preimage along the segment is at least the measure of the subset divided by the Lipschitz constant, since a Lipschitz map expands outer length by at most that factor. Integrate over the translations and use the inverse-polylogarithmic lower bound on Gaussian density there. For $d=1$ one segment suffices. The interval and constants can be decreased to a common power for all sites and directions.

The characteristic function of a uniform law on an interval of length $\ell$ has modulus $|\sin(w\ell/2)/(w\ell/2)|$ at frequency $w$. The deficit from one is at least $c\,\min(1,w^2\ell^2)$ by Taylor expansion at zero, strict inequality away from zero, and decay at infinity. The preceding dominated interval is a mixture component of mass at least an inverse polylogarithm. Thus
$$
       1-\left|\mathbb E e^{\,\mathrm i(s+M^\top t)^\top x_i}\right|
        \ge b^{-C_5}\min(1,|t|^2u_i^2) \quad(i\in D').
$$
Multiply over the remaining unmarked sites of $D'$. The sum of the minima is at least
$$
        \frac{|t|^2\sum_{i\in D'\ {\rm unmarked}}u_i^2}
                  {1+|t|^2 n^{-2\delta_0}} .
$$
All unmarked factors elsewhere have modulus at most one and the fixed number of marked factors have polynomially bounded first moments. We conclude, writing $\mathcal M=\prod_a L_{a,i_a}(z_{i_a})$,
$$
 \left|\mathbb E e^{\,\mathrm i(s+M^\top t)^\top X}\mathcal M\right|
   \le n^{C_6}
      \exp\{-b^{-C_6}\min(|t|^2,n^{2\delta_0})\}                    \tag{6}
$$
whenever $|s|\le b^{-C_1}|t|$. This argument uses an interval only for one-dimensional projections. It makes no density assumption even on the full rough law.

### 2. Spectral truncation

Use the Fourier transform $\widehat f(s)=\int e^{-\mathrm i s^\top x}f(x)\,dx$. First replace $h$ outside a box of radius $b^{C_7}$ containing the last coordinate of $MX$ whenever $X\in[-R-1,R+1]^p$. Extend it by linear interpolation to zero over one additional unit on each side and zero thereafter. This does not change (4). Both the supremum and Lipschitz bounds of $H$ and its $L^1$ norm are now at most $n^{C_8}$, using the lower bound on $\delta$. Convolve $H$ with a centered Gaussian of standard deviation $\sigma=2^{-b^J}$, where $J$ is chosen large relative to $C,A$ and the preceding constants. The resulting error in (4) is at most
$$
              n^{C'}\exp(b^C)\sigma \le n^{-A-2}.
$$
Indeed the change of $H$ is at most its Lipschitz bound times $O(\sigma)$ everywhere, and $\chi$ will be bounded by one.

Choose an integer $l=b^{J'}$ with $J'>J+C+3$ sufficiently large. For one coordinate use a cutoff equal to one on $[-R,R]$, zero outside $[-R-1,R+1]$, and on the transition given by
$$
       B_l(u)=
        \frac{\int_0^u t^l(1-t)^l\,dt}{\int_0^1 t^l(1-t)^l\,dt},
              \qquad u=R+1-|x|.
$$
Take the product over coordinates for $\chi$. The cutoff is $C^l$. Its first derivative has size at most $O(l+1)$ by the identity $\int_0^1 t^l(1-t)^l dt=l!^2/(2l+1)!$ and the central binomial bound. On each piece derivatives of order $j\le l$ are bounded by $C'^l(C'l)^j$ by expanding the polynomial. The transition data and their coefficients have polynomial bit length in $l,\log R$. Put $U=\chi W$ extended by zero. Cauchy's estimates on the indicated discs and the product rule give, for any coordinate $k$,
$$
 \|U\|_1\le\exp(b^{C'}),\qquad
 \|\partial_k^l U\|_1\le
        \exp(b^C+O(l)+O(\log b)) (l b^{C'})^l .                   \tag{7}
$$
The exponent $C'$ of the second factor can be fixed independently of $l,J'$. For $|s|_\infty>T_1=b^{J_1}$ integrate by parts $l$ times along a largest coordinate, with vanishing boundary terms. Multiplying the derivative bound by $O_p(T_1^{p-l})$ bounds the integral of $|\widehat U|$ on that tail. Choose $J_1$ large compared to $J'$ and the exponents in (7). This tail integral is then at most $\exp(-l\log b)$. In the inner box $|\widehat U|\le\|U\|_1$.

Both transforms are now absolutely integrable, the one for the smoothed $H$ by its Gaussian multiplier. By Fourier inversion and Fubini the smoothed version of (4) is
$$
   (2\pi)^{-p-r-1}\iint
       \widehat U(s)\widehat H(t)e^{-\sigma^2|t|^2/2}
       \mathbb E\big[e^{\,\mathrm i(s+M^\top t)^\top X}\mathcal M\big]
       \,ds\,dt .                                                  \tag{8}
$$
For $|s|_\infty>T_1$ bound the last moment absolutely by $n^{C'}$ and the $t$ integral by $n^{C'}\sigma^{-(r+1)}$. By (7) this costs at most $n^{-A-2}$. For $|s|_\infty\le T_1$ and $|t|_\infty>T_2=b^{J_2}$ use (6), with $J_2$ sufficiently large compared to all preceding exponents. Indeed on this region $|s|\le b^{-C_1}|t|$. The uniform decay factor is at most
$$
        \exp\{-b^{-C_6}\min(T_2^2,n^{2\delta_0})\}.
$$
For large widths this dominates the preceding polynomial bounds, the factor $\sigma^{-(r+1)}$, $\|U\|_1$ and both $T_1^p$ and $n^{A+2}$. Thus (8) restricted to the polylogarithmic rectangle suffices. The Gaussian smoothing allowed an ordinary absolutely convergent integral over all frequencies before this truncation.

### 3. Polylogarithmic quadrature of the rectangle

Let $\mathcal I(s,t)$ denote the full integrand of (8). On the retained real rectangle every derivative of order $j\ge1$ in one of its coordinates satisfies a uniform bound
$$
       |\partial^j\mathcal I|
                \le \exp(b^{C_9})(b j)^{C_9 j}.                   \tag{9}
$$
Here $C_9$ is independent of $j$. To see the point concerning the many-site product, expand a centered scalar projection $v^\top X$ with $|v|\le b^C$ to even order $2j$. Only index patterns with each occurring index used at least twice remain by independence. Their Gaussian polynomial envelopes give a bound $(b j)^{C' 2j}$ times the product of the $u_i$ to the respective multiplicities. For a block of multiplicity $l'\ge2$, summing its weight costs at most $(\sum_i u_i^2)^{l'/2}$, even dropping the requirement that different blocks have different labels. There are at most $(2j)^{2j}$ patterns. Cauchy-Schwarz with the bounded second moment of $\mathcal M$ now bounds each differentiated expectation in (8) as in (9). Gaussian moments in this step follow, for example, by the even-moment recursion of a standard normal. Moments in $\widehat U$ use the compact support and (7) at order zero. Moments for $\widehat H(t)e^{-\sigma^2|t|^2/2}$ use the compact support of $h$, Gaussian constraint moments with $\delta\le1$, and convolution by a Gaussian with $\sigma\le1$. Combining by the product rule proves (9). No bound proportional to $n^j$ is needed.

Partition the frequency rectangle along each coordinate into intervals of length at most $b^{-J_3}$, using integer powers or dyadic lengths so all endpoints have polylogarithmic description. On each box integrate the tensor product interpolant at equidistant nodes of degree $j-1$ in each coordinate, with $j$ a power of two just above $b^{J_4}$ and using $j$ nodes with dyadic spacing (for example the left endpoints of the $j$ equal subintervals of a dyadic box). The one-variable supremum error is at most
$$
          \exp(b^{C_9})(b j)^{C_9 j} b^{-J_3 j}/j!
$$
up to a constant for complex values by the interpolation remainder. The operator norm of interpolation in one coordinate is at most $(C')^j$ by summing the absolute Lagrange polynomial bounds $j^{j-1}/(a!(j-1-a)!)$ over $0\le a<j$. The tensor error follows by telescoping these operators along the fixed number of coordinates. Choose first $J_4>C_9+2$, then $J_3$ sufficiently large compared to $J_4,C_9$. The integrated error including the volume is at most $n^{-A-2}$. There are only polylogarithmically many nodes and weights, since the dimension is fixed. The weights obtained by integrating the interpolation polynomials have polynomial bit lengths in $j,b$ by rational arithmetic, and their total absolute sum is at most $\exp(b^{C_{10}})$ by the same interpolation bound. Use dyadic subdivisions of a dyadic box with dyadic side lengths enlarged by a factor at most two when necessary, still satisfying the spectral cutoffs above.

### 4. Simultaneous separation over distinct labels

At one node of (8) write
$$
   \varphi_i=\mathbb E e^{\,\mathrm i(s+M^\top t)^\top x_i},\qquad
   \varphi_{a,i}=\mathbb E L_{a,i}(z_i)e^{\,\mathrm i(s+M^\top t)^\top x_i}.
$$
The last expectation in (8) is $\prod_{i\notin\{i_a\}}\varphi_i\prod_a\varphi_{a,i_a}$. One must allow individual $\varphi_i$ to vanish. Mark as exceptional a site whose computed $\varphi_i$ has modulus less than $3/4$, using at least $1/16$ absolute accuracy. Every such site has $|1-\varphi_i|\ge 1/8$, whereas (1) and $|e^{\mathrm i x}-1|\le |x|$ bound this by $b^{C'}u_i$ on the retained rectangle. Thus the exceptional set $E$ has size at most $b^{C'}$ by the sum of squares in (1). Every remaining true denominator has modulus at least $1/2$.

For this choice of exceptional sites the exact product expectation on distinct tuples is
$$
 \begin{split}
  \left(\prod_{i\notin E}\varphi_i\right)
  \sum_{S\subseteq[m]}\;\sum_{\pi:S\hookrightarrow E}
     \left(\prod_{i\in E\setminus\pi(S)}\varphi_i\right)
       \prod_{a\in S}\mathbf1_{\{i_a=\pi(a)\}}\varphi_{a,\pi(a)}
       \prod_{a\notin S}
              \mathbf1_{\{i_a\notin E\}}\frac{\varphi_{a,i_a}}{\varphi_{i_a}} .
                                                                    \tag{10}
 \end{split}
$$
On exceptional arguments take the indicated masked ratio to be zero. The identity follows by considering which marked labels belong to $E$. With $m$ fixed, this is a separable expression of polylogarithmic rank. Sum it over the frequency nodes with their common scalar factors and quadrature weights, absorbing scalar factors into the first unary position when $m>0$. For real outputs one may take real parts by expanding the product of real and imaginary parts at a fixed-factor rank cost.

We spell out precision and uniform costs. All transform values are bounded by $\exp(b^{C'})$ and are computable to $2^{-b^K}$ for any prescribed fixed $K$ in $\operatorname{poly}(b)$ bit operations under the numerical assumptions. For $\widehat U$ multiply the approximation of $W$ by the known piecewise polynomial cutoff and a Taylor approximation of $e^{-\mathrm i s^\top x}$ on the compact box. The argument has polylogarithmic size. The absolute uniform accuracy can be increased by any fixed power in the exponent to cover the factors $\exp(b^{C'})$ and the polylogarithmic volume. For $\widehat H$ use the Gaussian factor $e^{-\delta^2|t_{1:r}|^2/2}$ and the one-variable integral of the clipped function times an exponential on its compact interval. Taylor approximation suffices again, with the same precision available for the smoothing multiplier and the constant $(2\pi)^{-p-r-1}$. The latter uses elementary convergent series for $\pi$, for example those in [local computation](../theorems/LOCAL_COMPUTATION.md). Dyadic evaluation of $s+M^\top t$ to such precision is sufficient for the site calculations by (1) and the mark moment bounds. Any computed test of exceptionality works with the fixed slack above.

The long products of the $\varphi_i$ can be accumulated to this accuracy with additional $O(\log n)$ guard bits, since each exact factor has modulus at most one. Explicitly errors of size $\eta$ per factor or operation give total error at most $O(n\eta)(1+\eta)^{n+O(1)}$ by telescoping. The remaining products with marked factors and guarded ratios have fixed arity outside the same kind of products. The error after all weights and sums is at most $2^{-b^K}\exp(b^{C''})$ for a fixed $C''$ independent of the chosen large $K$. This includes final rounding of all unary data, as there are polylogarithmically many terms at a given tuple, and each remaining amplitude is at most $\exp(b^{C''})$. Choose $K$ large. Giving the cutoff and truncation error estimates fixed slack proves (4) with the stated accuracy.

Each bounded polynomial-bit algorithm on a fixed-dimensional argument can be unrolled in $\operatorname{poly}(b)$ gates and printing time. Long loops scan sites in fixed order. The exceptional list is obtained by a scan into a padded list of its known polylogarithmic maximum length, with masked inactive slots. Subsequent injective assignments in (10) can be enumerated on that length, and all unary tables computed by fixed scans and comparisons. Thus the circuits and their uniform printers cost $\widetilde O(n)$, as claimed. All arrays and large loops can use size guards and a bounded fallback beyond the estimates on the promised data. $\square$

### 5. A sufficient representation for the bit assumptions

Here is a directly useful special case of the two numerical hypotheses.

Suppose $x_i,L_{a,i}$ are fixed expressions in arithmetic and maxima with dyadic inputs or computable scalar data and bounds (1), including subtractions of fixed-dimensional Gaussian means. Their dimension and number of local operations are fixed. Products by deterministic coefficients of magnitude $n^C$ are allowed, superpolynomial measurement precision of the **rounded** inputs being freely reproducible as dyadics. On every Gaussian box of polylogarithmic radius ordinary Lipschitz constants polynomial in $n$ suffice. For any fixed $K$, truncating to a sufficiently large polylogarithmic Gaussian box gives an error $\le 2^{-b^K-2}$ in every local integral needed for (8),(10), by polynomial growth and the modulus-one bound of the exact characteristic function. On that box the argument of the complex exponential is polylogarithmic by (1), including for exceptional sites. Replace the scalar data by dyadics and Taylor-expand the exponential to a polynomial of polylogarithmic degree with the required precision. Multiply by the marks, approximate the Gaussian density and integrate piecewise polynomials in fixed dimension as in [local computation](../theorems/LOCAL_COMPUTATION.md), §1. To make explicit the complexity allowance there, after fixing the pieces all polynomial degrees, coefficient bit lengths, test counts and number of pieces have polynomial bounds in $b$. The polynomial-time sign decomposition, graph approximation and repeated one-variable integration of that proof apply with these parameters, fixed dimension and polynomial requested precision. No tower of integrations of depth depending on $b$ is used.

For $W$ suppose the argument consists of affine brackets in $X$ and rational combinations of fixed size with denominators bounded away from zero on the enlarged box. Allow logarithms, powers $1/2,-1/2$ and inverses of scalars within $1/2$ of one. Allow exponentials of fixed combinations whose values on the box have size at most a power of $b$, with intermediate quantities of size at most $n^C$ and with at most polynomial amplification of inner approximation errors before exponentiation. Inverses on fixed positive intervals can equally be expanded around a larger fixed constant. Use the convergent series for powers and logarithms, with polynomially many terms in $b$ for the requested precision, and Taylor series for the outer exponentials. Increasing the inner exponent of precision covers each amplification, including $\exp(b^{C'})$ from exponentiation. This constructs rational-coefficient polynomials of polylogarithmic degree and bit length, since the expression height and the dimension are fixed. On the rectangular pieces of the cutoff even direct antiderivatives suffice. For piecewise affine $h$, clipping on specified intervals permits the same procedure or direct one-dimensional integration. These observations verify the numerical hypotheses for the likelihoods used here.

<a id="distinct-tensor-extension"></a>

## Stable low-rank extension of distinct-index tensors

A complication in deterministic Wick coefficient calculations is that the marks at different vertices are evaluated at **distinct** sites. A separable expression giving accurate coefficients there need not control its values on repeated sites. Ordinary inclusion-exclusion on this arbitrary extension can therefore spoil the bounds required for truncation. The following elementary construction repairs the extension using only the supplied unary tables.

**Lemma.** Let $m$ be fixed, $n\ge1$ and $R\ge1$. Let
$$
                 A(i_1,\ldots,i_m)
                 =\sum_{\nu=1}^R\prod_{j=1}^m u_{j,\nu}(i_j)
$$
be any separable tensor on $[n]^m$ with real or complex entries. There is an explicit separable tensor $A'$ of rank at most $R(1+m^2R)^{\binom m2}$ agreeing with $A$ at all tuples with distinct entries, and satisfying
$$
                  \|A'\|_F\le C_m R^m \|A_{\rm distinct}\|_F .       \tag{1}
$$
Here the right-hand norm sums only over tuples of distinct indices. If $R$ and all unary dyadic bit lengths are bounded by powers of $\log(n+1)$, then $A'$ can be supplied as unary factors with $\widetilde O(n)$ NAND size and uniform printing time. This includes arbitrarily ill-conditioned, data-dependent unary spans and arbitrarily large entries within the stated bit lengths.

**Proof.** For a finite matrix with $R$ columns choose a subset of linearly independent columns spanning the column space, of cardinality $r$. Choose $r$ rows whose square minor on these columns is nonzero. While any remaining row has an expansion coefficient of modulus greater than 2 in this ordered row basis, replace the corresponding basis row by that row. This more than doubles the modulus of the square minor by multilinearity. There are only finitely many choices. The final selected rows give every row as a linear combination with all coefficient moduli at most 2. The expansion valid on the selected columns extends to all columns by column span. If $r=0$ use the empty list and the zero expansion. This is a direct determinant proof of the approximate barycentric spanner property.

For each mode $j$ apply this selection to the matrix of its rows $(u_{j,\nu}(i))_{\nu=1}^R$. Delete the chosen row indices and repeat until obtaining $m$ pairwise disjoint lists in that mode, allowing empty lists. Each list spans with the same coefficient bound all rows still present when it was chosen. Let $E$ be the union of all selected row indices over all modes and rounds. Then $|E|\le m^2R$. Define
$$
 A'(i_1,\ldots,i_m)=A(i_1,\ldots,i_m)
       \prod_{j<k}\left(1-\sum_{a\in E}
                         \mathbf1_{i_j=a}\mathbf1_{i_k=a}\right).
                                                                    \tag{2}
$$
This deletes exactly those tuples having a repeated value in $E$. Expansion gives the stated separable rank and every distinct tuple remains unchanged.

For a tuple with no repeated index in $E$, retain one occurrence of each distinct value and call the surplus occurrences free. At each free occurrence $j$, the value $i_j$ lies outside $E$, so its row has expansion coefficients of modulus at most 2 in each of the $m$ lists chosen for this mode. At least one list meets none of the values at the other $m-1$ positions by disjointness. Expand in that list. Multilinearity of $A$ now expresses the original value as a sum with at most $R$ terms, each having one more distinct index. Repeat at all free occurrences. The retained positions preserve all the starting labels. The resulting expansion contains at most $R^m$ entries on distinct tuples with coefficient moduli at most $2^m$. For a fixed original tuple take an order and list-selection rule deterministically, hence generated distinct tuples within its expansion occur at most once.

For a given resulting distinct tuple there are at most $m^m$ possible starting tuples, since each original index survives somewhere. By Cauchy-Schwarz and summation this gives
$$
          \sum |A'|^2\le 4^m m^m R^m \sum_{\rm distinct}|A|^2 ,
$$
stronger than (1). This also handles empty spans and the case $m>n$.

For dyadic data with $L$ bits use a common binary denominator $2^L$ for each real or imaginary part. A nonzero initial minor has modulus at least $2^{-rL}$, while every minor has modulus at most $r!\,2^{r(L+1)}$. At most $O(R(L+\log(2R)))$ exchanges per list are therefore needed. A greedy scan maintaining a basis of at most $R$ rows gives the initial basis. Restricting to these rows gives independent columns by the same method. Every step uses fixed-size loops, padded to size $R$, deciding ranks and computing ratios of minors by exact linear algebra of size polynomial in $R,L$. For example, rational elimination with pivoting and reduction after each operation keeps entries given by ratios of minors by the Schur complement determinant identity. Complex arithmetic reduces to rational arithmetic on each part. The temporary products before reduction have polynomial bit length as well. Exact comparisons use squared moduli. Each exchange costs a full scan over the $n$ rows to find the first violating coefficient and select the replacement, with inactive rows and post-termination steps masked. The logic depends only on supplied dyadic values and the predetermined loop limits. Lists and mask expansions are padded with inactive slots. Every elementary integer operation on these lengths uses polynomially many gates and printing time. This yields the claimed cost for (2). $\square$

The algorithm does not divide by singular values of the observed tensor, compute $n^m$ distinct entries or posit numerical conditioning of the supplied rank decomposition. In particular (1) applies to the actual rounded unary representation after its error on distinct tuples has been bounded.
