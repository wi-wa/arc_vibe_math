# Observable adjoints and cancellations

[Master](../../MASTER.md) · **Proposed proof**

The backward observations in the second argument give the extra cancellation in the third.

1. [A training criterion for arbitrary scalar-free inference](#transverse-training)
2. [Observable adjoints and direct estimation of a clipped mean](#observable-adjoints)
3. [The extra leaf cancellation](#adjoint-leaves)

Section and equation numbers are local to each argument.

<a id="transverse-training"></a>

## A training criterion for arbitrary scalar-free inference

### The hypothesis on the training history

Let a regular fixed-step [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) have scalar-free inference with a final mean or row product and at least one live square multiplication. Put $n=N$, $\epsilon=n^{-1/2}$, $b=\lceil\log_2(n+1)\rceil^2$, $L=1+\log n$. Use the notation of [conditioned half budget](local-integrals.md#conditioned-half-budget) for brackets, tildes, output scaling and operators. All lists have fixed lengths. Here is a sufficient condition on a training history. Its main geometric requirement involves **one orientation at a time**.

In a real coupling suppose there is a public history with a tuple $\eta_i$ at each site, including the model vectors and rows $c_i^0$ used by inference. Given this history, each trained model square operator in its chosen orientation has law
$$
       W=K+\epsilon Q_{D'}G Q_D,\qquad
       K=\sum_\alpha B_\alpha A_\alpha^\top/n,                     \tag{1}
$$
with independent standard Gaussian residual tables for the different names. The columns of $D,D',B,A$ are included in the history. The opposite orientation exchanges $D,D'$ and transposes $K$. Empty lists are permitted. The realization of $W$ need not be public. Assume the following.

1. There is a limiting site law $\eta$ of all finite moments. For any fixed finite list of tame tests $g$, with growth and Lipschitz constants on balls bounded by fixed powers of one plus the radius, the empirical averages differ from $\mathbb Eg(\eta)$ by $O_q(\epsilon\sqrt L)$ except on probability $O_q(n^{-q})$ for any fixed $q$. The differences divided by $\epsilon$ are tight. The maximum row norm is polylogarithmic with the same probability convention. It suffices to require these statements for the fixed tests used below and the requisite moment envelopes.
2. The marginal $c^0$ has full support in its real space, possibly zero dimensional. For either frame $D$ in (1) use the row as a column vector $d$ under the limiting law. Require
$$
              \mathbb E\,\operatorname{Cov}(d\mid c^0)\succ0         \tag{2}
$$
whenever the frame is nonempty. This includes the two separate conditions for $D,D'$. Frame entries can be dependent on all response data in $K$, and frames at distinct matrices and orientations need no joint rank property.
3. The population expectations used below can be computed to precision $2^{-m}$ in time polynomial in $m$, including the nested site integrals and fixed positive Gram normalizations. This holds in particular for a limiting $\eta$ given by fixed tame formulas using rational arithmetic, maxima, independent standard Gaussians, such integrations and positive constant pivots, by [local computation](../theorems/LOCAL_COMPUTATION.md). All finite choices of zero remainders and positive lower bounds can be hardwired. The assertion is for each fixed architecture and order.
4. The training coupling and access to $\eta_i,W$ meet the preparation and transfer requirements at the end of [conditioned half budget](local-integrals.md#conditioned-half-budget), with $C$ there initially the training history and the subsequent public calls constructed below. Concretely it suffices for an allowed explainer and estimator to reproduce the training inputs and compute $W$ and the history vectors to every fixed inverse-polynomial accuracy within $\widetilde O(n^2)$ printing and size, coupled to real training with the stated accuracy on outputs and noise. We supply the verification for a family of actual gradient programs separately.

**Theorem.** Under these hypotheses, for every fixed $k\ge0$ there is a pair with
$$
      a_{n,m}\le K_* L^{K_*} V_n n^{-k-1}
         \quad\text{if}\quad m\ge K_* L^{K_*} n^{\lceil k/2\rceil}.
                                                                    \tag{3}
$$
In addition $V_n\asymp\rho^2$ with $\rho=\epsilon$ for a mean and $\rho=1$ for a row. The pair needs no advice beyond the preparation in hypothesis 4. There is no restriction on the number of intervening nonlinear stages in the fixed inference program, or on transposition or reuse. In particular the scaled learning rate need not tend to zero.

### The limiting public and private construction

Start the public coordinates $c$ at $c^0$ and keep the history $\eta$. Initial private coordinates $z$ are independent Gaussian fresh site draws. The limiting law will always have the following properties. Conditional on $\eta$ the appended public coordinates have full support in the corresponding real space. The private coordinates are independent standard normals independent of the entire public history. All input fields visible in the computation are continuous tame functions of $(c,z)$, with **no additional dependence on $\eta$**. Hidden history enters only the law generating the appended public coordinates. Write $P$ for expectation over $z$.

Maintain lists for each matrix and orientation. For a model call with field $f(c,z)$ split into $Pf$ and $f-Pf$. For a fresh call use only a private list with $f$ itself. In each list orthogonalize against earlier retained inputs using the limiting inner product. If a remainder is nonzero divide by its norm. If it vanishes it is zero pointwise for all $(c,z)$ by full support, continuity and the independence of $z$. The function $Pf$ is tame by integration. A private model basis field $h$ has $Ph=0$ everywhere. For each retained private input give the response $R=r+y$ by (2) of [conditioned half budget](local-integrals.md#conditioned-half-budget), using limiting inner products, with a new independent normal $y$ appended to $z$. In the original call reassemble the answer with the same linear coefficients as the input. For a model call adding both input types the private input depends only on the earlier coordinates.

For a retained public input $p(c)$ append its **raw** answer as a new coordinate of $c$. Define its limiting law as follows. In the chosen orientation let $U$ consist of $D$ and all preceding public basis inputs in that orientation, and let $V$ consist of $D'$ and all preceding opposite public inputs. Write $Y,Z$ for their respective answers on the random part alone, zero on the frames and equal to the raw public answer minus the known response on each public basis input. In the following formulas the limiting bracket means expected product at the site. In the limiting interpretation of $K f$, use $\sum_\alpha B_\alpha \mathbb E(A_\alpha f)$ and the analogous transpose convention. Put
$$
  a=[U,U]^{-1}[U,p],\qquad p^\circ=p-Ua,\qquad v=[p^\circ,p^\circ].
$$
With $\xi$ a fresh standard normal independent of the history and earlier public coordinates, the new public coordinate is
$$
              Kp+Ya+V[V,V]^{-1}[Z,p^\circ]+\sqrt v\,\xi .            \tag{4}
$$

The joint Gram of the frame and all public inputs in an orientation is positive definite. Indeed if a linear combination of the frame equals a combination of functions of $c$, fix the history $\eta$. Full conditional support of the appended coordinates and continuity extend the identity to all values of these appended coordinates, for almost every history. Taking them equal to zero shows that the frame combination is measurable in $c^0$. By (2) its coefficients vanish. The public inputs on their own are orthonormal. This argument applies to the list including the input just proposed, so $v$ in (4) is positive. All successive appended coordinates thus have full conditional support, by triangular Gaussian translations with positive variances. This proves the induction, including every inverse used in (4).

The limiting coefficients are fixed numbers. The finite program can use exactly these coefficients even though the actual joint Gram matrices differ. In an actual computation take every public query first, applying $W$ to its prescribed $p(c)$. For the private queries use the fixed decompositions described above with the actual values of the earlier response variables. The identities of functions on $(c,z)$ make the reassembly exact for arbitrary numerical values of the raw responses, public and private. In particular, using the trained $W$ both in public and in private calls reproduces the original real inference. No training direction is required to be visible as a model vector in this construction.

### Quantitative finite public law

In the actual public generation use empirical brackets and the actual rank term in (1). Conditional on the earlier observations the next answer has precisely (4) with these changes and $Q_V\xi$ replacing $\xi$, by Gaussian conditioning. The $Y,Z$ now use the actual responses. Their columns need not be independent. Use the ordinary span formulas off the good Gram event. At each step all fixed empirical tests of the extended history still satisfy hypothesis 1.

To justify this latter assertion, suppose the test and size estimates are known for the previous history. Adjoin an independent standard normal vector $\xi$. For a fixed tame test of the enlarged tuple, its expectation conditional on each row is a tame function of that row. The fluctuations of the average around its conditional expectation are $O_q(\epsilon\sqrt L)$ outside $O_q(n^{-q})$. Truncate at a large multiple of $\sqrt L$ and apply Bernstein, using polynomial growth, polylogarithmic maxima and bounded empirical moments of the required orders. The same argument with conditional Chebyshev gives tightness on the $\epsilon$ scale. At all previous stages the scalar brackets in (4) are either finite combinations of averages of tame tests or rational functions of such averages, regular near their limiting values. This includes the columns of $Y,Z$ since $Kp$ uses only finite-rank factors and averages. Thus all coefficients have those same deviation bounds with stable inverses and square roots. The coefficients of $\Pi_V\xi$ are conditionally Gaussian with covariance $[V,V]^{-1}/n$ and satisfy the same estimates. The difference between the actual new entry and the limiting formula evaluated on the previous actual row and independent innovation is bounded by
$$
          O_q(\epsilon\sqrt L)\big(1+\|\text{row}\|+|\xi_i|\big)^C .
$$
The corresponding coefficient divided by $\epsilon$ is also tight. Tame test differences average with bounded envelope moments, proving the induction. Only finitely many tests are needed, by including their conditional averages and envelope moments successively backwards. The same argument proves that all maxima at these stages are polylogarithmic. This construction imposes no conditioning on a future success event.

After all public calls, the conditional model in this orientation is
$$
 W=K_*+\epsilon Q_V G_* Q_U,\qquad
 K_*=K+Y[U,U]^{-1}U^\top/n+
                 V[V,V]^{-1} Z^\top Q_U/n .                         \tag{5}
$$
Indeed $W-K$ is specified on $U$ and its transpose on $V$. On the remaining block its law is unchanged iid Gaussian in orthonormal bases. The completions are independent given the augmented history for all matrix names. Orthonormalize $U,V$ in empirical norm for use in [conditioned half budget](local-integrals.md#conditioned-half-budget), preserving their spans. Their normalized Gram lower bounds hold with slack. All factors of $K_*$ and both frames have the required moment and maximum bounds by the preceding induction. These calculations, using only known finite lists of vectors and matrix-vector multiplications, cost $O(n^2)$ arithmetic. The actual realized $G_*$ can be supplied by
$$
        \sqrt n(W-K_*)+G_0-Q_V G_0 Q_U
$$
with an independent standard table $G_0$ per name. This has the required joint law by orthogonality.

Evaluate the private fields at the resulting public coordinates $c_i$ and independent reference $z$. Conditional site averages of all the products in the score list are tame functions of these coordinates and history columns, allowing also the preceding convergent scalar coefficients. Their empirical means differ from the limiting ones by $O_q(\epsilon\sqrt L)$, tightly on the $\epsilon$ scale. This applies to every private input Gram and every product specifying $m_{jl}$. Thus the perturbed Gram version of [conditioned half budget](local-integrals.md#conditioned-half-budget) applies once we verify its readout assumption.

### Testing the readout by exact identities

Use each matrix in the orientation of a private query $j$. In the limiting site law put $R_j=r_j+y_j$. Write $g^\circ=g-Pg$ for sitewise centering here. Form the following list of functions.
* For every earlier opposite private query $l$ use $(h_l R_j-R_l h_j)^\circ$.
* For every opposite public basis input $p$ with raw answer $t$ use $p R_j-t h_j$.
* For every opposite training frame column $d$ with answer $a$ use $d R_j-a h_j$. Here $a$ is the corresponding column of the original deterministic part acting in that orientation since the random part kills the frame.

The last two types occur only at model matrices and are centered already. With finite empirical data these are exactly the site fields of the linear parts of the transpose constraints, up to the invertible changes of basis orthonormalizing the public lists. Indeed (4) of [conditioned half budget](local-integrals.md#conditioned-half-budget) cancels the known terms at an opposite private input, and each public input is killed by the residual in (5). The normalized sums of the **uncentered** expressions vanish identically in actual inference by transposition. The covariance of the linear parts is the Gram of the listed centered fields in the average private site law. Its empirical limit exists by the preceding quantitative argument. It stays positive definite by the triangular argument for the $u$ blocks in [conditioned half budget](local-integrals.md#conditioned-half-budget) and the uniformly bounded changes of bases.

Suppose the limiting readout Schur complement is zero. Then $o^\circ$ is a linear combination of these functions in the limiting law, with fixed coefficients. Conditional on almost every history $\eta$ the relation holds for **all** appended public coordinates and all $z$ by full conditional support and continuity. The only explicit dependence on the history beyond $c$ in this identity is in the last type of function.

We claim that every coefficient on that last type vanishes. Take two independent history rows conditional on the same $c^0$, evaluating the relation at the same arbitrary appended public coordinates and private values. Subtract. Take the latest $j$ with any nonzero coefficient on training-frame terms. Only its terms in this difference can involve the new coordinate $y_j$, because $h_j,r_j$ use only earlier private variables. Its coefficient is the specified linear combination of the differences of the opposite training frame columns. Thus the combination of those columns has zero conditional variance, contradicting (2). This proves the claim, including when the frame answers depend on the input columns.

The remaining relation extends to **all** $(c,z)$ by full support and continuity and no longer involves the hidden history. It therefore holds on every actual realization. Summing over sites and using transposition expresses the sum of $o$ as a function of $c$ alone. Explicitly subtract the same linear combination of the uncentered constraints from $o$. Its value equals its $P$-expectation at every site. Its summed value is the original sum since every such constraint sums to zero. Hence the real clamped output is model-determined. Under the coupling it would have arbitrarily small inverse-polynomial noise, contradicting [regular](../definitions/REGULAR.md). We conclude that the limiting Schur complement is strictly positive. The empirical one has a fixed positive lower bound with slack by convergence and regularity of the constraint inverse.

This argument isolates the role of the input directions in (2). It allows singular or deterministic limiting training responses and correlations between different frames. Simply assuming that a trained matrix still has iid entries on the original coordinates would give a false premise even after one step.

### Noise and computation

For a final mean put $s_0=\mathbb E o$ in the limiting law. For a final row this expectation is zero because the row has not previously been used, and the row entry must have zero limiting correlation with the vector in order that the scalar be regular. More explicitly, in the row case the unclipped scalar equals $\sqrt n\,\mathbb E o+O_q(\sqrt L)$ with the indicated failure bounds, by the preceding concentration and (7) of [conditioned half budget](local-integrals.md#conditioned-half-budget). A nonzero limit for $\mathbb E o$ would place it on a fixed side outside the clamp except with arbitrarily small probability. This contradicts regularity by transfer. The same argument requires $s_0\in[0,2]$ for a mean. It does not use an independence assumption for a model row after training.

With $s_C$ as in (3) of [conditioned half budget](local-integrals.md#conditioned-half-budget), $(s_C-s_0)/\epsilon$ for a mean and $s_C$ for a row are tight by the empirical estimate. The shift $\mu_C$ of the leading law is tight as well, since it is a bounded linear combination of Gram and opposite-product discrepancies divided by $\epsilon$. The variance $\lambda_C^2$ has both fixed lower and upper bounds on the good sets. Thus on an event of public probability bounded below, the leading scalar in coordinates centered at $s_0$ for a mean or at zero for a row, and divided by $\rho$, has bounded Gaussian mean and variance in a fixed positive compact interval. Choose two separated subintervals of $[0,1]$ if the centered clamp leaves that interval linear, and of $[-1,0]$ otherwise. Each has uniformly positive Gaussian probability. In these coordinates the scaled clamp has slope one there for large $n$. The two-copy identity gives a constant lower bound on $\mathbb E v_C$ in (16) of [conditioned half budget](local-integrals.md#conditioned-half-budget). Its upper bound follows from the Lipschitz clamp and bounded variances. This proves $V_n\asymp \rho^2$ after transfer.

The formulas for public fields and their Gram coefficients use only fixed-dimensional local Gaussian integration, empirical averaging and a fixed number of matrix-vector products. Under hypotheses 3 and 4 these have printing and edge cost $\widetilde O(n^2)$, with polynomial sensitivity to the public approximations on the good sets. The latter follows from tameness, fixed depth, and the positive Gram and private pivot bounds. Prescribe sufficiently high inverse-polynomial accuracy with guard bits as in [local computation](../theorems/LOCAL_COMPUTATION.md). Apply the uniform implementation result of [conditioned half budget](local-integrals.md#conditioned-half-budget) to (5), completing the proof of (3). $\square$

This proof also applies when $c^0$ is empty. With no training frames and $K=0$ it gives a second route to the scaling and budgets in [random wide networks are mechanistic at every order](../theorems/RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER.md). It uses the query cutoff from [adaptive gaussian queries](../theorems/ADAPTIVE_GAUSSIAN_QUERIES.md) and the derived singular-covariance integration theorem in place of the two-run change of measure.

<a id="observable-adjoints"></a>

## Observable adjoints and direct estimation of a clipped mean

The conditional Gaussian method of [conditioned half budget](local-integrals.md#conditioned-half-budget) can work **without** the conditioning history. Here we give explicit observable linear probes, including at a clipping boundary. We also give a componentwise cancellation strengthening the degree-one rule.

### Theorem

Use the setting of [transverse training](adjoints.md#transverse-training), including the real coupling of model inputs, conditional means and noise to any fixed inverse-polynomial accuracy, its first three hypotheses, and regularity. The population calculation assumption includes the fixed further local integrations here, as it does for the piecewise polynomial training applications. Drop algorithmic access to the training history. Assume the estimator can read the **final** real model variables to the indicated accuracy with arbitrarily small inverse-polynomial failure in $\widetilde O(n^2)$ work and printing, and $t_I=\Omega(n^2)$. Write $n=N$, $\epsilon=n^{-1/2}$, $L=1+\log n$, $W$ for a normalized matrix, $[U,V]=U^\top V/n$ and $\rho=\epsilon$ or $1$ for a mean or row respectively.

For every fixed $k\ge0$ there is an advice-free [estimator](../definitions/ESTIMATOR.md) achieving
$$
          a_{n,m}\le K L^K V_n n^{-k-1}
              \qquad(m\ge K L^K n^{\lceil k/2\rceil}).
                                                                    \tag{1}
$$
The estimator can be deterministic above the threshold given deterministic word access. The order-zero estimator needs only the following observations besides model vectors and rows.
* The public calls made in chronological order as in [transverse training](adjoints.md#transverse-training).
* At most **one additional call in the opposite orientation of each private model query**, made in reverse chronological order.

Higher orders use Wick polynomials of the residual from these observations. Every compatible hidden finite-rank completion satisfying the size bounds has the same leading Gaussian mean and variance up to $\widetilde O(\epsilon)$, as specified below.

Consequently (1) holds for every regular scalar-free test after the critical training of [tied matrices and trained biases](observable-inputs.md#tied-matrices-and-trained-biases) satisfying its single-step formal independence condition, with the schoolbook operand convention of [visible model words](observable-inputs.md#visible-model-words). This includes trained bias inputs, arbitrary fixed numbers of steps and repeated names in both training and inference. The final section verifies this application.

### Forward observations

Take the population private normalization and public observations of [transverse training](adjoints.md#transverse-training). Retain their fixed limiting coefficients at finite width. For site coordinates $c$ of all visible local data and observed public answers, use $P$ for integration in the independent private site variables, including the new reference normals $y_j$. Write $a^\circ=a-Pa$ and $X(a)=\epsilon\sum_i a_i^\circ$. The private input of query $j$ is $h_j$, its specified response is $R_j=r_j+y_j$, and the summand of the final scalar is $o$. The location $s_C$ of the scalar is known from the data by averaging $Po$ with the prescribed scaling. With $T=X(o)$ write
$$
        \psi(t)=\frac{\operatorname{cl}(s_C+\rho t)-\operatorname{cl}(s_C)}{\rho},
       \qquad S=s_C+\rho T .                                      \tag{2}
$$
These expressions use observable data and formal private arguments only. A further public query can be specified by any fixed continuous tame site function of the current $c$, including integration over independent private variables. Add its response on the actual model to $c$. Orthogonalize proposed inputs using population inner products in their orientation against the preceding public list. At a zero pivot use exact linear reassembly. Strictly positive pivots of the combined hidden and retained public lists, the full-support property, and quantitative concentration for all fixed tame tests continue to hold by (2) and (4) of [transverse training](adjoints.md#transverse-training). The new calls do not change the private normalization or the expressions in (2).

Use the inner product $(g,h)=n^{-1}\sum_i P(g_i h_i)$, with its limiting analogue denoted by the same symbol when specified. On centered site fields the inner product gives the covariance of the centered Gaussian score process $X^*$ in [conditioned half budget](local-integrals.md#conditioned-half-budget). Write $X_g^*$ for its value on $g$, implicitly centering $g$. Only a finite list and its linear span is ever needed. We compute the adjoint of the affine transformations (12) there.

### A backward step

Take any one completion of the public observations of the form
$$
          W=K+\epsilon Q_{V_0}G Q_{U_0}                              \tag{3}
$$
for each model matrix, oriented as in the current query, with both observed input spaces included in the respective frames. The frames are empirically orthonormal. The operator $K$ is a sum of a fixed number of terms $BA^\top/n$ and it and its transpose reproduce the observations. Sizes and moment bounds on factors and frames are those of [conditioned half budget](local-integrals.md#conditioned-half-budget). Distinct names have independent standard Gaussian residuals conditional on the chosen completion data. In particular all operator norms of $K$ are bounded by constants. A fresh query has empty deterministic frames and zero $K$. All inner products here use the reference law and are independent of the actual private variables.

At call $j$ use the notation
$$
 \begin{array}{ll}
 h=h_j,\quad R=R_j,\quad y=y_j,\quad r=r_j,\\
 H_s=(h_l)_{l<j,\text{ same side}},&
 H_o=(h_l)_{l<j,\text{ opposite side}},\\
 R_s=(R_l)_{l<j,\text{ same side}},&
 R_o=(R_l)_{l<j,\text{ opposite side}} .
 \end{array}
$$
Both earlier lists refer to this matrix alone. Lists are columns in site space, $(D,g)$ is a vector of inner products and $(D,D)$ its Gram. Set $J_s=(H_s,H_s)$, $J_o=(H_o,H_o)$ and
$$
          R_s'=R_s-H_o J_o^{-1}(H_o,R_s).
$$
Use the empty-list convention. Define affine score vectors
$$
\begin{split}
 w_o &= X^*_{R_o h-H_o r}+\epsilon^{-1}\{(R_o,h)-(H_o,r)\},\\
 a_s &= J_s^{-1}(X^*_{H_s h}+\epsilon^{-1}(H_s,h)),\\
 v_1 &= X^*_{h^2}+\epsilon^{-1}\{(h,h)-1\},\qquad
 z=(y^2-1)/\sqrt2 .
\end{split}                                                        \tag{4}
$$
Here $z$ is a local polynomial. All offsets in (4) are $O(\sqrt L)$ on the usual good sets.

Let $X_g^*+\mu$ be the current affine expression of the readout, initially $g=o^\circ,\ \mu=0$, and set $p=P(gy)$, a deterministic site vector. Pulling the expression back by the $j$th transformation of (12) in [conditioned half budget](local-integrals.md#conditioned-half-budget) gives
$$
\begin{split}
 X_g^*+\mu
 &+(g,yH_o) J_o^{-1}(w_o-X^*_{y H_o})
       +(g,yR_s')a_s +(g,z)v_1/\sqrt2\\
 &+ X^*_{h K^\top p - R\Pi_{V_0} p}.                              \tag{5}
\end{split}
$$
A scalar-first pairing with a list is a row. Omit the second line at fresh calls. All field products with lists are sitewise, and (5) is again a scalar plus the score of a centered field.

To check (5), the opposite deterministic frame and the earlier opposite private inputs are orthogonal in the reference law because $Ph_l=0$ at model calls. This is exact even at finite data. The same holds on the input side, and $PR_l=0$ at model calls. The private opposite constraint supplies the $J_o^{-1}$ term, the earlier same-side full responses supply the $a_s$ term by (10) there, and the variance translation gives the $z$ term. At a fresh query the deterministic list is empty, so the same three computations apply without centering the inputs. For a model query the deterministic-frame constraint supplies
$$
          X^*_{h K^\top\Pi_{V_0}p-R\Pi_{V_0}p}.
$$
Indeed its $w$ is $X^*_{(K^\top V_0)h-V_0 r}$ and its $u$ is $X^*_{V_0 y}$. For each $BA^\top/n$ in $K$ the remaining orthogonal-mean translation gives $[p,Q_{V_0}B]X^*_{Ah}$. Summing proves the last line. Neither a hidden Gram nor a hidden mean enters the first line.

### The additional observations

Use (5) in the **limiting** law, from last query to first, ignoring the offsets in (4). Denote the current limiting centered field by $\bar g$. At each model step propose the opposite public input
$$
                 \bar p=P(\bar g y),\qquad t=W^\top\bar p.          \tag{6}
$$
Obtain the raw answer $t$ by the public normalization and reassembly described above. In the second line of (5) use $X^*_{ht-R\bar p}$, exactly. Every factor is a known function of the current $c$ and private arguments. The coefficients to form $\bar p$ at a step use only the population law up to that step. Subsequent observations leave the marginals, and hence these coefficients, unchanged. The finite schedule uses the same limiting constants and site functions on its actual observed data. Every compatible (3) after these observations has
$$
              \Pi_{V_0}\bar p=\bar p,\qquad K^\top\bar p=t
$$
in the orientation of the probe. This remains true for a linear reassembly at zero pivot because that relation is pointwise. No inversion of a small **empirical** probe is being performed.

At finite width write $C$ for all observable local data and public answers, including (6). For each matrix let $P_o,Q_o$ project **off** the observed opposite and same-side input spans. An observable completion uses just these frames, with
$$
           K_o=(I-P_o)W+P_o W(I-Q_o).                              \tag{7}
$$
It can be computed from the public inputs and their answers. In particular it has bounded factors as in (3). Use $\mu_o,\lambda_o^2$ for the leading mean and variance of $T$ from (5) using (7), with finite empirical inner products and offsets. For any compatible completion (3) define $\mu,\lambda^2$ similarly.

**Stability lemma.** On the good observable data,
$$
       |\mu-\mu_o|+|\lambda^2-\lambda_o^2|
                    \le\widetilde O(\epsilon),\qquad
        |\mu|=O(\sqrt L),\qquad c_*\le\lambda^2\le C_*             \tag{8}
$$
for all such completions with the respective uniform bounds. In particular the Schur complement lower bound required in [conditioned half budget](local-integrals.md#conditioned-half-budget) is automatic for these completions. No relation among their unseen Gram matrices beyond (3) is assumed.

**Proof.** In (5) use the norm $\max_i(P|g_i|^2)^{1/2}$ on fields. All evaluations of the limiting fields on the actual sites have this norm at most a polylogarithm, by the site envelopes. At each step the linear part of the actual backward expression differs in this norm by $\widetilde O(\epsilon)$ from the evaluation of its limiting counterpart. Initially they coincide. In the first line of (5) each finite empirical inner product on limiting fields differs from the limiting inner product by $O(\epsilon\sqrt L)$ by concentration for fixed tame functions, and the Gram inverses have uniform slack. An error field contributes at most its norm times a polylogarithm by Cauchy–Schwarz with the test field (for $p$ use $P y^2=1$ sitewise). The maps $K^\top,\Pi_{V_0}$ from empirical Euclidean norm $\|u\|_2/\sqrt n$ to maximum norm have polylogarithmic bounds by their fixed factorizations. Their action on $\bar p$ is known exactly. The discrepancy in the second line therefore has the same bound. Centered field representatives are taken in all sums. This proves the induction. The scalar increments are bounded by $O(\sqrt L)$ since the inner products are bounded and (4) gives the only offsets. Between any two completions the increments differ by at most $\widetilde O(\epsilon)$ because the offsets coincide. The terminal variance is the squared norm for $(\, ,\,)$ of the final centered field. This proves the first two estimates in (8) and the upper bound.

For the lower bound one may use (7) alone. Its transpose constraints involve the observed list and private opposite pairs, without any training column. The joint limiting law of the independent coordinates of $c$ and the private normals has full support by transversality at every new observation. Use as coordinates the **retained** observations, reassembling the others. A zero limiting Schur complement for (7) would give a linear identity of the centered readout with the centered constraint fields on that entire space. Each uncentered constraint sums to zero on actual inference by transposition, including the additional probes in (6). Subtracting them therefore gives a model-determined scalar, contradicting regular noise and the coupling exactly as in [transverse training](adjoints.md#transverse-training). Thus this complement stays bounded below on the good data. The comparability of the Schur complement and leading variance in [conditioned half budget](local-integrals.md#conditioned-half-budget) before using the readout assumption gives $\lambda_o^2$ bounded below. It uses only the triangular constraint inverse and bounded free-coordinate transformations with bounded inverse. Those bounds apply uniformly to (3), so (8) now also gives a fixed lower bound for every required Schur complement. $\square$

The true conditioned law given the full history and observations is one such completion by (5) of [transverse training](adjoints.md#transverse-training). Denote it by
$$
         W=K_*+\epsilon P_*G Q_*,
          \qquad P_*\le P_o,\quad Q_*\le Q_o.                       \tag{9}
$$
Uniformity here means conditional on good data measurable in the full history. For (8) only the stated properties of $C$ and the deterministic bounds for the candidate completion are used. The leading mean and variance have now been stabilized **before** the test $\psi$ is applied. For $k=0$, (16) of [conditioned half budget](local-integrals.md#conditioned-half-budget) in (9) shows that the conditional expectation of $\psi(T)$ is approximated by $\mathbb E\psi(\mu+\lambda Z)$ in root mean square to $\widetilde O(\epsilon)$, $Z$ standard normal. Replacing its parameters by $\mu_o,\lambda_o$ costs $\widetilde O(\epsilon)$ by (8) and the Lipschitz property. This proves the order-zero assertion since $V_n\asymp\rho^2$ by [transverse training](adjoints.md#transverse-training).

### A polynomial approximation uniform in the hidden factors

Fix $C$, both frames in (3), and allow all the compatible choices of rank factors in (3). Keep the functions (2) fixed. For any fixed $J>0$,
$$
         \mathbb E_{\rm fresh}\psi(T)
\quad\text{has an }L^2(G)\text{ approximation to }
          \widetilde O(\epsilon^J)
\quad\text{polynomial of fixed degree in }G,A,B .                  \tag{10}
$$
The approximating polynomial can depend on the fixed frame and observable data. Its total degree and an exponent bounding its growth by a polynomial in $n$ and all input magnitudes are uniform. The assertion is analytic. The estimator never forms this polynomial with hidden inputs.

Use the Hermite cutoff (8) and the fixed-degree coefficient calculation (13) of [conditioned half budget](local-integrals.md#conditioned-half-budget) to the desired accuracy, increasing the fixed coefficient order to absorb even the $O(n^{2e})$ ordered lists in degree $e$. The cutoff applies uniformly because all private input fields, Gram errors, and polynomial bounds obey that theorem under (3). Smoothing and overlap exponents can be fixed using the operator and envelope bounds and the fixed program. Along the present family of (3), all the raw score covariances, site cumulants, conditional Hermite increments after finite expansion and likelihood expansion coefficients except the leading exponentials are polynomial in the factors. In fact the site fields $h_j,R_j,o$ are fixed. Every inverse in the series calculation uses an expansion about a Gram of the frames and private inputs, or $v=1$, independent of $A,B$. In the leading affine substitution (12) there the same is true. In particular the translated mean vector and covariance, including $\mu,\lambda^2$, are polynomial in the factors. We verify explicitly that the rough constraints and readout do not require any other nonpolynomial dependence.

Let $X^*$ be the raw score Gaussian, $u$ the concatenated new constraint blocks $X^*_{Vy}$ in (4) of [conditioned half budget](local-integrals.md#conditioned-half-budget), and $\Lambda_0=\operatorname{Cov}(u)$ their block diagonal covariance. It is independent of $A,B$ by sitewise centering, private input normalization and the fixed frames. Write $Mx-d$ for the full affine **constraint** vector $u-w$, omitting the readout, and $Tx$ for the readout linear form. Here $T$ denotes also this form. Define
$$
   J_u=\operatorname{Cov}(X^*,u)\Lambda_0^{-1},\qquad
   B_0=MJ_u,\qquad D=I-J_u B_0^{-1}M .
$$
Because $w$ uses earlier scores, $B_0$ is block unit lower triangular. Its inverse is polynomial in the strictly lower part. All empty blocks are allowed.

The derivatives in (2) of [partial smoothing](local-integrals.md#partial-smoothing) can be taken after replacing the narrow constraint densities by delta evaluation, in the precise marginal sense of (4) there. In fact that argument with the joint marginal of $(MX^*,TX^*)$ gives a smooth function of the shift $a$ with every required derivative at zero given by the same marginal formula. The covariance has a uniform lower bound by (8) and the triangular constraint bound. Removing the narrow density in that formula costs an arbitrarily small inverse power as already proved in [conditioned half budget](local-integrals.md#conditioned-half-budget). The marginal inverse in this justification need not occur in the resulting coefficients.

Write $U(x)$ for the smooth likelihood with the constraint numerators removed, including any other smooth bracket factors and cutoff. In the integral at shift $a$ change the independent Gaussian coordinate $u$ to $u-c_a$, $c_a=B_0^{-1}Ma$. Since $X^*-J_u u$ is independent of $u$, the resulting integral equals
$$
 \mathbb E\!\left[
  \delta_0(MX^*-d)\,U(X^*+Da)\,\psi(TX^*+TDa)
     \exp\{u^\top\Lambda_0^{-1}c_a-c_a^\top\Lambda_0^{-1}c_a/2\}
              \right].                                             \tag{11}
$$
This also follows first with a narrow density and then by continuity of the constraint marginal. Use the leading tilt $U_0(X^*)$ from the product of (11) in [conditioned half budget](local-integrals.md#conditioned-half-budget), with its perturbed Gram convention, to integrate out the constraints in (11). The resulting Gaussian $X'$ is the affine translation there. The multiplier besides the shifted test and displayed Gaussian shift factor is
$$
          \frac{U(X'+Da)}{U_0(X'+Da)}
              \ \frac{U_0(X'+Da)}{U_0(X')}.
$$
The second ratio is the exponential of a polynomial in $(X',a)$ vanishing at $a=0$, with coefficients polynomial in the factors. Its derivatives at zero are therefore polynomial. For the first ratio use the finite expansion with smooth cutoff and integrated remainder there. On the cutoff the likelihood ratio expansion and its required fixed derivatives have uniform remainder $\widetilde O(\epsilon^{H+1})$ through any fixed order $H$.

To take the shift derivatives without differentiating the possibly kinked test, write
$$
 X'=m+L_T(Y-\mu)+X_0,\qquad Y=TX'\sim N(\mu,\lambda^2),\qquad
 L_T=\operatorname{Cov}(X',Y)/\lambda^2,
$$
where $X_0$ is centered and independent of $Y$. Change $Y$ to $Y-TDa$ in every factor, including its density. This leaves $\psi(Y)$ unchanged. Derivatives at zero on the density are polynomial multiples of that density with only powers of $\lambda^2$ in denominators. All shifts and their coefficients are bounded up to fixed powers of $L$ by (8) and the earlier bounds. Thus the remainders retain the integrated estimate, by differentiating the smooth terms on the window and using $|\psi(Y)|\le |Y|$. Derivatives on the cutoff and removal of the cutoff cost arbitrarily small inverse powers by increasing the fixed window radius as in [conditioned half budget](local-integrals.md#conditioned-half-budget). This argument also bounds all finitely many higher auxiliary derivatives from [partial smoothing](local-integrals.md#partial-smoothing) by polylogarithms after the narrow densities are removed. Hence one can use the same truncations and ordered-list error estimates. No inverse on the support of $X_0$ is needed.

After integrating polynomials in $X_0$ by pairings, the only remaining nonpolynomial functions of hidden factors are inverse powers of $\lambda^2$ and integrals of the form
$$
        \int \psi(y)y^a\phi_{\mu,\lambda^2}(y)\,dy .
$$
Here $\phi_{\mu,v}$ is the normal density with mean $\mu$ and variance $v$. On the segment from $(\mu_o,\lambda_o^2)$ to $(\mu,\lambda^2)$ every fixed derivative in the two parameters is bounded by a polylogarithm, by (8) and differentiating the normal density. The variance stays in a fixed positive compact interval. By (8), Taylor expansion at the observable point thus approximates all these factors to any fixed inverse power with **fixed** degree. Its coefficients can depend on $C$ and are independent of the hidden data. All finite products and index sums have polynomial growth on polynomial boxes, and fixed Gaussian moments suffice in $L^2$. This proves (10), including the case of a clipping threshold in the center of the limiting distribution.

### Evaluating an observable Hermite projection at the actual model

Fix the full history and (9) on the good event. The observed residual and a deterministic function on full unscaled matrix tables are
$$
       R_{\rm obs}=\epsilon^{-1}(W-K_o),\qquad
       f(r)=\mathbb E_{\rm fresh}\psi(T)
           \quad\text{using } W(r)=K_o+\epsilon P_o r Q_o .          \tag{12}
$$
Use one table per model name. All observed public products are unchanged by replacing $W$ by $W(r)$, so the private formulas reconstruct actual inference at $r=R_{\rm obs}$. No independent rectangular filler is needed in (12), even on the observed spaces. The target at (12) is a function only of the trained parameters. We claim that at every fixed $J$ and some fixed $D$ it satisfies
$$
  \left\|f(R_{\rm obs})-\sum_{j=0}^D
         (\mathcal P_j^{\rm iid} f)(R_{\rm obs})\right\|_{L^2(G)}
                \le\widetilde O(\epsilon^J).                        \tag{13}
$$
The projection is taken under the independent standard Gaussian law of $r$, before evaluating at the displayed argument. No density of $R_{\rm obs}$ under that law is required.

For interpolation proceed as follows. For $0\le t\le1$ let $s=\sqrt{1-t^2}$ and put $a(t)=\mathbb E_Z f(tR_{\rm obs}+sZ)$ using a fresh standard table list $Z$. For a single name the normalized operator on this path is
$$
 K_o+t(K_*-K_o)+\epsilon P_*(tG+sZ)Q_*
       +\epsilon s\{(P_o-P_*)ZQ_o+P_*Z(Q_o-Q_*)\}.                 \tag{14}
$$
The three projections of $Z$ here are orthogonal and independent. The last two are finite-rank matrix changes when $Z$ is sampled. For example $P_o-P_*$ is $DD^\top/n$ with $D$ a normalized basis of the new directions. Then $\epsilon(P_o-P_*)ZQ_o$ has law $D(Q_o H)^\top/n$ with $H$ a fresh standard $n$ by $\dim D$ table. The other term uses the transpose construction. The basis columns have the required size and moment bounds by the joint Gram estimates. The added Gaussian factors have these bounds with arbitrary inverse-polynomial confidence by the fixed-rank projection formula, truncation and concentration. All terms outside the fully residual block reproduce the prescribed observations together.

Apply (10) to the resulting factors and average over the added Gaussian variables. In the fully residual block $tG+sG'$ is standard independently of the added factors. At each $t$ the error after averaging is $\widetilde O(\epsilon^J)$ in $L^2(G)$ by Jensen. On the removed exceptional rectangular data polynomial growth controls every fixed moment, so the same estimate holds after restoring the full expectation. One may take the Gaussian maximum cutoff $\log(n+1)$ and fixed moment cutoffs with slack, giving the needed failure powers simultaneously. In the polynomial every $s$ is accompanied by a centered Gaussian variable from the joint independent filler list, and conversely. Odd total powers disappear. Replacing $s^{2l}$ by $(1-t^2)^l$ gives a polynomial $q_J(t)$ of fixed degree $D$ approximating $a(t)$ uniformly in the $L^2$ bound. This use of (10) requires the same polynomial formula for the factors varied in (14), exactly the uniformity proved above.

For completeness, degree through $D$ of the Taylor expansion at zero gives the polynomials on the right in (13) multiplied by $t^j$. At fixed $r$ this follows by integrating the Taylor-expanded density of $tr+\sqrt{1-t^2}Z$ against the Hermite generating function. The coefficient of $t^j$ in that density divided by standard density is a polynomial in the integration argument whose Hermite pairings are precisely those of the reproducing kernel of degree $j$. The absolute integral of each density derivative through $D+1$ is polynomially bounded in $n,\|r\|$ for $t\in[0,1/2]$ by shifted Gaussian moments. As $|\psi|\le2/\rho$ and $R_{\rm obs}$ has polynomial moments, the Taylor remainder in $L^2$ is at most $n^B t^{D+1}$ for a fixed $B$.

Take a second approximation $q_{J'}$ of much higher fixed accuracy. Interpolation on fixed nodes of $[0,1]$ shows that all coefficients of $q_{J'}-q_J$ are $\widetilde O(\epsilon^J)$ in $L^2$, and those of $q_{J'}$ are $O(\sqrt n)$. For fixed $D$, interpolate the Taylor polynomial and the first $D+1$ terms of $q_{J'}$ at $ih$, $0\le i\le D$, $h=n^{-B-J-3}$. Their coefficient differences have $L^2$ norms at most
$$
            \widetilde O(h^{-D}\epsilon^{J'}+n^Bh+\sqrt n\,h).
$$
Indeed interpolation in $t/h$ is a fixed linear operation and scaling back costs at most $h^{-D}$. Choose $J'>J+2D(B+J+3)+2$ after fixing the other constants. This proves that all Taylor coefficients through $D$ are within $\widetilde O(\epsilon^J)$ of those of $q_J$. Evaluating at one proves (13). The argument also covers $D=0$.

### Componentwise cancellation in the coefficients

Apply (13) with $J=k+1$. Compute each coefficient of $\mathcal P_j^{\rm iid} f$ using the one-run calculation of [conditioned half budget](local-integrals.md#conditioned-half-budget) in the **observable** completion (7). Uniform errors $\widetilde O(\epsilon^H)$ per ordered list for $H>4D+k+2$ suffice since there are $O_D(n^{2D})$ entries to bound in the triangle inequality and each fixed Wick product at $R_{\rm obs}$ has bounded fixed moments. This count is not a proposed circuit. Each displayed coefficient term of positive degree has the representation
$$
  \epsilon^{e+p}A\sum_{\lambda:V\to[n]}
      \prod_{x\in V}w_x(\lambda(x))
        :\!\prod_{a=1}^e R_{{\rm obs},\lambda(s_a)\lambda(t_a)}^{(m_a)}\!:
                                                                    \tag{15}
$$
with the **iid** Wick convention, polylogarithmically bounded scalar and weights, no isolated vertex and unrestricted label sums. Orient each incidence internally according to input and output of the query to which its edge position was assigned, regardless of how the corresponding matrix is stored.

**Local rule.** One can take (15) with nonnegative integer charges at the vertices, totaling at most $p$. Every leaf is charged. Every component has a charged vertex. More precisely, from each uncharged output end one can follow an input of a strictly later call at the same vertex and continue along that edge. Repetition reaches a charged vertex within the fixed number of calls.

For a proof use the ordered derivative allocation (13)–(14) of [conditioned half budget](local-integrals.md#conditioned-half-budget). At a query extract the common input factor $h^\circ_{\rm proj}/\sqrt v$ per assigned position after removing $\epsilon$, where $h^\circ_{\rm proj}$ denotes the empirical orthogonal residual of that theorem. A singleton at its output has factor $(y-d)/\sqrt v$, and a covariance pair of outputs has factor $-{\bf1}_{i=i'}+(\Pi_V)_{ii'}$. Here $v,d,V$ have the meanings of (4)–(5) there. This splitting is legitimate even for a repeated entry by using ordered positions. The powers of $v^{-1/2}$ have regular series about one. On each input or singleton output expand its factor as its leading local mark $h$ or $y$ plus terms having their own positive order in $\epsilon$. Charge the latter to the corresponding end. A projected covariance pays one at each output end. A leading negative identity glues the two output labels. Expand local marks by (1) of [partial smoothing](local-integrals.md#partial-smoothing) and charge each tilted cumulant's order to its mark block. Other factors have nonnegative orders and require no charge. The perturbation offsets in (4) do not change any of these statements. In particular each uncorrected leading input or output of a **model** query is centered at its own site, so a surviving singleton block needs a charge.

At an uncharged vertex carrying an output, take the latest call among the incidences there. If the vertex contains no input later than its latest output, the latest output innovation $y$ is independent of every other mark there except identical copies of itself. An order-zero joint cumulant containing that $y$ vanishes unless the vertex is just a pair of such outputs. The cumulant in the latter case is one. It imposes equality of the two labels, exactly the identification obtained by the negative covariance identity. Toggle the two singleton outputs with this block against the negative identity pair of the same positions. The input factors are unchanged **including their corrections**, by the common square-root splitting. The tilted coefficients at all other vertices and every global score polynomial are unchanged. The two choices cancel. To implement disjoint toggles use the first offending vertex in an order fixed by the ordered incidences. An identity pair always has the same vertex and order as its reverse toggle. This argument holds with unrestricted labels even if some different blocks later receive equal labels, since the tilted cumulant identity is a sum over partitions without cross-block exclusions. Thus every surviving uncharged output vertex has an input later than all its outputs. Following that edge strictly increases the time. This proves the local rule.

In particular if $q_0$ is the number of components with no leaf, then
$$
                         p\ge\ell+q_0,                              \tag{16}
$$
where $\ell$ is the leaf count. The usual cancellation of every positive-degree term at $p=0$ is a special case. The $p=\ell$ case suffices below. This rule uses the query order in addition to the graph. It holds with the clamped test still present.

### The changed norm and work

Conditionally on the full history,
$$
  R_{\rm obs}=P_*GQ_*+\epsilon^{-1}(K_*-K_o).
$$
As a linear map on entries the Gaussian part is a contraction. Its covariance decrement from identity has entries $\widetilde O(\epsilon^2)$ by the fixed normalized frame bounds, and its mean shift has maximum $\widetilde O(\epsilon)$. Let $h_{\rm tr}$ count tree components, with loops and parallel pairs counted as cycles. The $L^2$ norm of (15) is
$$
          \widetilde O(\epsilon^d),\qquad d=e-|V|+p-h_{\rm tr}.
                                                                    \tag{17}
$$
Indeed factor the generating function into its linear and quadratic exponentials. A deterministic shift removes one edge and a covariance correction removes two, at cost $\widetilde O(\epsilon)$ per removed edge. For $s$ removed edges and $v'$ still incident vertices, sum the other labels absolutely at cost $n^{|V|-v'}$. An ordered list of surviving entry positions determines all $v'$ active labels. Thus the remaining coefficient array has Frobenius norm at most a polylogarithm times $n^{v'/2}$ before the extracted powers and inactive-label cost. Symmetrization and projection are contractions, and the Wick norm contributes at most a fixed factorial factor. The obtained exponent is $e-|V|+p+s-(|V|-v')$. In each component with a remaining edge root a spanning tree at a retained vertex. Every lost vertex charges its distinct parent edge among those removed. A fully removed component loses at most one more vertex than edges, with that deficit possible only in a tree. This proves (17).

Discard $d>k$ in (15). There are finitely many patterns, so this costs $\widetilde O(\epsilon^{k+1})$ in root mean square. Since $\ell\ge2h_{\rm tr}$ the retained graphs have
$$
 b_{\rm exc}=\sum_x(\deg(x)-2)_+
       =2d-(p-\ell)-(p-2h_{\rm tr})\le2k .
$$
Equality forces $p=\ell=2h_{\rm tr}$. Each tree is then a path and no other component has leaves. By (16) there are no other components. This gives $d=k=0$, already solved by (8). Thus for $k\ge1$ we have $b_{\rm exc}\le2k-1$ in every retained graph. Wick inversion never increases this quantity, so every ordinary component has cycle rank at most $k$ by [contracting wick graphs](../theorems/CONTRACTING_WICK_GRAPHS.md). Its stages give $O(n^{2+\lceil k/2\rceil})$ arithmetic. This establishes the work bound without a parity restriction on the readout.

### Implementation and application

The order-zero procedure and higher-order projection need only (2), (6), (7) and (12) from the actual model. The backward observations use the limiting version of (5) with no unknown frame. They need a fixed number of extra public matrix-vector products and site calculations. All are fixed expressions in tame functions, arithmetic with positive limiting pivots and independent Gaussian integrations. Population choices and constants have the effective status required by [transverse training](adjoints.md#transverse-training), including the decision to omit dependent public probes. Dependent probes are reassembled by their fixed exact coefficients in the real calculation. At finite data the bracket errors and affine shifts for the private reference lists, the Gaussian readout integrals and the Wick coefficients are computed as in the perturbed Gram and implementation sections of [conditioned half budget](local-integrals.md#conditioned-half-budget). In particular all required empirical tables have $\widetilde O(n)$ cost after the $\widetilde O(n^2)$ observation and residual calculations. The numerical implementation uses neither (14) nor the hidden coefficients in (10).

The number of additions per stage is polynomial, the products have fixed arity, and every inverse used in the implemented computation has a fixed positive lower bound on the good sets. Even the offsets dividing by $\epsilon$ incur only polynomial amplification. Give these tests fixed slack, cap intermediate magnitudes at sufficiently large powers of $n$ and use a bounded fallback on failures. Polynomial perturbation bounds and [local computation](../theorems/LOCAL_COMPUTATION.md) give any required fixed inverse-polynomial final accuracy with polylogarithmic guard bits and work per local expression. The exact inputs and graphs are analyzed first, so these deterministic error bounds need no independence between rounding and the residual. The same applies to approximate public inputs and responses, by a fixed induction. Take the coupling precision and all failure exponents large enough to dominate the desired squared error. The estimate before final clipping is
$$
         \widehat\mu=\operatorname{cl}(s_C)+\rho\,\widehat f .
$$
The root mean square error of $\widehat f$ on the real good sets is $\widetilde O(\epsilon^{k+1})$. Clipping and rounding on the prescribed grid, using conditional Jensen for the original model bits and fresh draws, and bounding clipped failures by four in squared error gives (1) by $V_n\asymp\rho^2$.

The finite stages have the printer and NAND bounds in [conditioned half budget](local-integrals.md#conditioned-half-budget). Use hardwired graph schedules at the fixed order, generating rational approximations to required constants, unrolling bounded local algorithms and addressing the long loops by fixed index schemes. The size and printing bounds are $\widetilde O(n^{2+\lceil k/2\rceil})$. By the assumed lower bound on $t_I$, at $m\ge K L^K n^{\lceil k/2\rceil}$ this fits the admissible budget after using a ceiling of the binary logarithm and increasing constants. Use capped integer comparisons, disregard surplus budget, and use one ordinary inference at smaller budgets and the finitely many small widths. Positive $V_n$ absorbs the finite-width cases. There is no advice.

For the application to [tied matrices and trained biases](observable-inputs.md#tied-matrices-and-trained-biases), that proof supplies the history (9) by conditioning on the initial training observations and subsequently extending the public queries. Its primitive-coordinate density and weighted tube bounds give the required quantitative estimates, effective population integrals including the new tame tests, and actual grid coupling. If there is no formally essential model square matrix use the deterministic version of [fresh matrix recovery](observable-inputs.md#fresh-matrix-recovery) instead, with its stronger absolute guarantee. Otherwise replace every formally inessential model name in the real inference by one fresh Gaussian variable of the same shape per name. This leaves the real clipped output unchanged on every input. The remaining $c^0$ still has full support by projection. The conditional variance condition on the hidden frames persists by conditioning on fewer local entries. The coupling for clamped conditional means and noise is unchanged. The lower noise and Schur arguments use only this coupling and the quantitative estimates and therefore remain valid, independently of any unused intermediate moments on substituted inputs. Read the remaining essential model variables by [visible model words](observable-inputs.md#visible-model-words) and its separate-slot condition. The bit threshold there is more than sufficient for polynomial accuracy, and the essential square matrix supplies $t_I=\Omega(n^2 b)$. Inference with only a fresh scalar draw is excluded by admissibility, and a constant has zero noise. This covers the remaining mean and row alternatives and proves the theorem. $\square$

<a id="adjoint-leaves"></a>

## The extra leaf cancellation

This note uses the hypotheses and notation of [observable adjoints](adjoints.md#observable-adjoints). It strengthens (15)–(17) after the opposite observations there. Before observing these adjoints one should keep the original charges. Write $\epsilon=n^{-1/2}$ and use tildes as there. All fixed orders are taken on the good data.

### 1. Cancellation in (15)–(17)

The local rule is valid. For the ordered positions assigned to query $j$, remove $\epsilon$ per position and write the generating function with position variables $s_a$. Put $H=h_{\rm proj}^\circ/\sqrt v$ and $Y=(y-d)/\sqrt v$ in (4)–(5) of [conditioned half budget](local-integrals.md#conditioned-half-budget). A position $a$ has input and output labels $b_a,i_a$. With query-oriented storage the factor is
$$
 \exp\left\{\sum_a s_a H_{b_a}Y_{i_a}
 -\tfrac12\sum_{a,c}s_a s_c H_{b_a}H_{b_c}
       (\mathbf 1_{i_a=i_c}-(\Pi_V)_{i_a i_c})\right\}.
$$
Extract the squarefree coefficient even when table entries coincide. This verifies the negative sign and unit multiplicity. A pair from the negative identity uses only the two corresponding output positions, so no other incidence at its glued vertex can occur prior to relabelling. All remaining vertices arise from independent choices of partition blocks in (1) of [partial smoothing](local-integrals.md#partial-smoothing). The blocks have unrestricted labels. At order zero the cumulant of the latest innovation with any earlier marks or the same call's inputs vanishes by independence. Its own cumulants vanish except the pair, which is one. On such an offending pair vertex switching singleton outputs against an identity leaves all inputs, all powers from their expansions and every external derivative unchanged. The same first offending pair is still first after the switch. This proves cancellation also for repeated names, transpose queries, nonzero Gram offsets and coincident labels in different blocks. The strict time increase to a charged vertex, and hence (16), follow. In particular the argument requires independence from **earlier site marks** at an uncharged block. The innovation need not be independent of the global scores.

For (17) expand in the true standard table with conditional mean shift and covariance decrement. A term with $s$ edges removed costs a factor $\widetilde O(\epsilon^s)$. For $v'$ vertices still incident, every ordered surviving entry list fixes all these labels, including at loops. Absolute summation of vanished labels and the Gaussian isometry then cost at most $\widetilde O(n^{v-v'}n^{v'/2})$ for $v=|V|$. The residual projection contracts the coefficient tensor. In a connected component having any surviving edge, choose a surviving root. The edge to its parent in a spanning tree is removed for each lost vertex, and these edges are distinct. For a fully removed component the possible deficiency of one edge occurs only for a tree. Combining proves exactly (17). The excess identity there and the parity step are valid, including for the union of path components at $k=0$.

### 2. A further gain after the observable adjoints

**Theorem.** In the observable calculation of (15), group terms of order $p=\ell$ with the same ordered query assignment, leaf endpoints and uncharged internal cumulant blocks. Let $m$ count output leaves at calls $j$ with no **input leaf** at a strictly later call. Then every positive-degree such group has $m\ge1$. Its coefficient, after extracting $\epsilon^{e+\ell}$, is a fixed sum of products of one-site functions with an extra overall $\widetilde O(\epsilon^m)$ bound. Equivalently one may increase $p$ by $m$ in (15) and (17), with polylogarithmically bounded scalar and weights. In particular one may always take
$$
       p\ge \ell+1,\qquad
       b_{\rm exc}\le 2k-2\quad\text{through order }k\ge1 .
       \tag{A}
$$
Thus in this calculation degree zero alone works at $k=0$ by the graph estimate, even without separating out the direct order-zero estimator. Saturation of the new excess bound is possible for every $k\ge1$.

**Proof.** At $p=\ell$ each leaf uses one unit of order, with no positive order left elsewhere. No negative identity remains after §1. Every output of the last assigned call must be a leaf. This proves $m\ge1$. Uncharged blocks supply just their original site cumulants. We compute the sum over all ways of producing the leaf factors.

For a call $j$ let $U_0,V_0$ be the empirically orthonormal deterministic input and output frames of its orientation in the observable completion. Put $Q_j=I-U_0 U_0^\top/n$ and $P_j=I-V_0 V_0^\top/n$. Use $X^*$ for the Gaussian field with original score covariance, $X'$ for the affine transformed field (12) of [conditioned half budget](local-integrals.md#conditioned-half-budget) with the perturbed-Gram convention. These fields may be enlarged by any fixed finite number of linear scores, even with large variance, for the following **Gaussian identities**. The one-run asymptotic expansion itself still uses the original fixed score list. For site $i$ take the deterministic vector $u=n e_i$, where $e_i$ is a coordinate vector, so $[u,g]=g_i$. For leaf $\alpha$ at its own site choose $u_\alpha$ this way, and put
$$
       Z_\alpha=X^*_{u_\alpha t_\alpha},\qquad
       t_\alpha=h_j \text{ at an input},\quad t_\alpha=y_j
          \text{ at an output}.
$$
Write $C_{\alpha\beta}=\operatorname{Cov}(Z_\alpha,Z_\beta)$. For two output leaves at the same call define $B_{\alpha\beta}=[u_\alpha,(I-P_j)u_\beta]$, and set $B_{\alpha\beta}=0$ otherwise. Define
$$
 L_\alpha=
 \begin{cases}
     X'_{(Q_j u_\alpha) h_j},&\alpha\text{ an input},\\
     X^*_{(P_j u_\alpha)y_j},&\alpha\text{ an output}.
 \end{cases}
 \tag{B}
$$

The total leaf factor including the readout test is the squarefree coefficient in the formal variables $s_\alpha$ of
$$
  \mathbb E\left[\psi(TX')
       \exp\big(s^\top L-\tfrac12s^\top(C-B)s\big)\right].
  \tag{C}
$$
Here $TX'$ denotes the scalar readout of the affine field. We verify (C) directly.

1. A first-order tilt of a centered singleton has derivative direction $P_i(t_\alpha g)$ for the list of centered local score functions $g$. This is exactly $\operatorname{Cov}(Z_\alpha,X^*)$. Simultaneous shift derivatives in these directions insert the corresponding joint Wick product of $Z$ by the Gaussian generating function, including singular score laws. Indeed weighting by $\exp(s^\top Z-s^\top Cs/2)$ translates the original score law by $\operatorname{Cov}(X^*,Z)s$. This identity includes derivatives acting on the other leaves' correction factors. It holds first for the compact cutoff and narrow constraint densities. The smooth constraint marginal with the readout and the affine integration rule of [conditioned half budget](local-integrals.md#conditioned-half-budget) allow the delta limit and removal of the cutoff in the leading coefficient. Equivalently apply the shift identity to the marginal delta expression by continuity. After the affine substitution the inserted linear factors are $X'_{u_\alpha t_\alpha}$ and the Wick subtraction remains $C$.
2. The other singleton choice at order one takes the original site expectation of the first correction. Terms proportional to the centered $h_j$ or $y_j$ have zero mean. At an input the correction is $-X'_{((I-Q_j)u_\alpha)h_j}$ since all earlier private input columns are sitewise centered and the public frame is orthogonal to them in population. Thus the sum of the two linear factors is the first line of (B).
3. At an output write $d=\epsilon d_1+O_{\rm coef}(\epsilon^2\operatorname{polylog} n)$ using (4), (10) and the perturbed-Gram convention of [conditioned half budget](local-integrals.md#conditioned-half-budget). With $u=u_\alpha$, the correction is $-[u,P_{\rm site}d_1(X')]$, where $P_{\rm site}$ averages local marks only. More explicitly $d_1=V\bar\Lambda^{-1}w+R_\perp\theta$ there, and
$$
 X'_{u y_j}= X^*_{u y_j}
       +[u,V_0](w_0(X')-X^*_{V_0 y_j})
       +(u,R_\perp)\theta(X') .
$$
Only this step affects the score $u y_j$ in the affine substitution. Earlier increments are orthogonal by the new innovation, and later increments by their own new innovations. The variance term is orthogonal as well. The private columns in $V$ have zero site mean and the frame block is orthonormal. Hence $[u,P_{\rm site}d_1(X')]=[u,V_0]w_0(X')+(u,R_\perp)\theta(X')$, proving the second line of (B).
4. A projected covariance pair using both leaves at order one each contributes $B_{\alpha\beta}$, with positive sign. Only the deterministic frame survives the separate zero-order singleton averages of its two columns. Enumerating disjoint choices of such pairs supplies $\exp(s^\top B s/2)$ in the squarefree coefficient. Pairing to a nonleaf would spend positive order on a nonleaf and is excluded.

Let $\mu=\mathbb E TX'$, $v=\operatorname{Var}(TX')$ and $\Psi(z)=\mathbb E\psi(z+\sqrt v\,Z)$ for a standard normal $Z$. By (8) of [observable adjoints](adjoints.md#observable-adjoints), $v$ stays in a fixed positive compact interval. Put $a=\mathbb E L$, $D=\operatorname{Cov}(L)-C+B$ and $q_\alpha=\operatorname{Cov}(TX',L_\alpha)$. Gaussian translation writes (C) as
$$
             \exp(s^\top a+s^\top D s/2)\ \Psi(\mu+s^\top q).
             \tag{D}
$$
All required derivatives of $\Psi$ are polylogarithmically bounded by Gaussian smoothing. The same bound holds for $a,D,q$ entrywise. To see the cancellation of potentially large terms at coincident sites, each $L_\alpha-Z_\alpha$ is a fixed linear combination of the original scores and constants with polylogarithmically bounded coefficients depending on the single site of $\alpha$. This follows from (12) and the deterministic projections. Covariances of $Z_\alpha$ with each original score are bounded local expectations, while $\operatorname{Cov}(Z_\alpha,Z_\beta)$ cancels exactly. Thus all entries in (D) are fixed sums of products of one-site functions with these bounds.

Now take one of the $m$ output leaves. Its $L_\alpha$ is an original centered innovation and is orthogonal to all input $L_\beta$ because these are affine in earlier scores at their respective calls. Its original cross-covariance $C_{\alpha\beta}$ with those inputs vanishes too. Its covariances with output $L_\beta$ equal $C_{\alpha\beta}-B_{\alpha\beta}$ exactly. Hence $a_\alpha=0$ and its row of $D$ vanishes. Its only possible factor in (D) is $q_\alpha$. At call $j$ write $g$ for the current **finite** backward field of (5) in [observable adjoints](adjoints.md#observable-adjoints), just before this backward step. Then
$$
      q_\alpha=[u_\alpha,P_j P_{\rm site}(g y_j)].
$$
Indeed the fresh direction $(P_j u_\alpha)y_j$ is orthogonal to every update term at that step. It is orthogonal to the frame, to the private opposite columns and same-side responses by sitewise centering, and to $z$ by Gaussian parity. Any deterministic rank column contribution on this side is an earlier score and also orthogonal. Earlier backward steps cannot change the pairing. In the **limiting** field the same projected vector vanishes pointwise by observation (6). The finite field error in maximum site $L^2$ is $\widetilde O(\epsilon)$ by the induction proving (8), and $P_j$ has polylogarithmic maximum row sum. Consequently $|q_\alpha|=\widetilde O(\epsilon)$. This holds simultaneously for the $m$ leaves, giving their full gain in the squarefree coefficient. The functions $q_\alpha/\epsilon$ remain one-site functions with polylogarithmic bounds. This proves the asserted grouping and improved form of (17). Substituting $p\ge\ell+1\ge2h_{\rm tr}+1$ in the excess identity gives (A). $\square$

The gain is usable without computing (C) if one drops the entire grouped order when its improved exponent is unnecessary. The grouping must precede such a drop. The large-variance auxiliary $Z_\alpha$ are a proof device only.
