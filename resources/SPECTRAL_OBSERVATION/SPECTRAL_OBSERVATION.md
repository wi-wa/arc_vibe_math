<!-- Converted from SPECTRAL_OBSERVATION.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Spectral Observation

## A unified framework for hidden counts, model uncertainty and finite observation

Imagine two experiments. Each hides the first part of a random spectrum and shows the remaining levels without their original indices. One uses the ordinary hard edge of index zero, the other index two. In each experiment an observer who knows the model can recover the number of missing levels exactly. If the two experiments are equally likely and their labels are withheld, even the best observer can do little better than a coin toss as the gap grows. How can both statements hold?

The object determined by the exterior is a shifted count. In the hard-edge families studied here, let N(L) count the levels through L and let h be an effective parameter of the model. The unindexed exterior determines

$$Q_L = N(L) + h/2$$

almost surely. Knowledge of h turns this into an exact count. Several possible values of h can explain the same observation.

## Abstract

We present a common description of ordinary hard edges, finitely many fixed singularities and specified critical covariance spikes. A resolvent average identifies the parameter shift under deletion. A change of measure then compares the laws of complete and remote spectra. We derive the optimal limiting probability of an exact count for a finite list of possible models and construct a finite-band estimator.

For determinantal processes we quantify what a smaller observation can reveal. A lower bound for conditional fluctuations and an explicit weighted count give matching asymptotic bounds for estimation, exact guesses and mutual information. At one choice of width the observed band supplies one bit of information in the limit. It predicts an above-average count with probability 5/6, while its advantage in predicting parity vanishes. We specify which conclusions transfer to perturbed hard edges.

## RESEARCH MANUSCRIPT / PROPOSED RESULTS FOR INDEPENDENT REVIEW

The proofs consolidate the hard-edge classification, multi-site, recovery and observation drafts. Independent verification and a priority review remain outstanding. Finite calculations illustrate the claims. All spectral limits are taken before the observation radius grows.

<!-- page 2 -->

<span id="page-1-0"></span>

## 02 FRAMEWORK

## Coordinates, models and reading guide

A hard edge is a fixed lower endpoint of the spectrum. We work with a locally finite increasing list  $X$  of positive points, in its specified coordinate system. Write  $X_{>L}$  for the points above  $L$  without their original indices. Set  $N(L) = \#(X \cap (0, L])$ . For a list behind a final wall we measure from that wall. Unless otherwise stated, the density scale is normalized to one.

## The reference model

With  $\beta > 0$ ,  $b = \beta/2$ ,  $a > -1$ ,  $\alpha = b(a + 1) - 1$  and  $\Delta(x) = \prod_{i < j} (x_j - x_i)$ , the ordinary hard edge  $\mathcal{B}_{\beta,a}$  is the limit of the ordered Laguerre density

$$Z_N^{-1} \Delta(x)^\beta \prod_{i=1}^N x_i^\alpha e^{-bx_i/N}, \quad 0 < x_1 < \cdots < x_N. \quad (\text{S1})$$

Here  $x = N\lambda$  in the convention of [2, 3]. The ordinary limit and convergence of its first finitely many points are inputs. All lists below have  $\sum_x (1+x)^{-1} < \infty$  almost surely.

## How the effective parameter is assigned

**Ordinary.** Set  $h = a$ . For a general scale  $d > 0$  in the appendix, first multiply right coordinates by  $d^2$  to return to unit scale.

**Spiked.** Set  $h = a - r$  for  $r$  exceptional covariance eigenvalues with  $N\sigma_{i,N} \rightarrow c_i \in (0, \infty)$ . All others equal one. For  $r = 1$  we use the bidiagonal model for every  $\beta > 0$ . For  $r \geq 2$  we use the invariant models for  $\beta = 1, 2, 4$  on page 9.

**Marked.** Place fixed singularities of powers  $\alpha_j > -1$  and trap  $K$  moving particles in the bounded chambers. On the right list alone use  $h = (1 + \sum_j \alpha_j)/b - 1 + 2K$ . The appendix describes the extra shift from allowed fixed atoms.

One offset, three mechanisms. One critical spike decreases h/2 by half a unit at fixed a. One trapped particle raises h/2 by a unit at fixed powers. Removing one point from any observed list raises the index read from that list by two. The effective h may be at or below −1, even though the reference index a must exceed −1.

## Reading guide

| 03–04 | Main statements and model uncertainty          | Theorems A–C               |
|-------|------------------------------------------------|----------------------------|
| 05–08 | Logarithmic averages and their fluctuations    | Ordinary case              |
| 09–15 | Common measures and remote observations        | Perturbations              |
| 16–17 | Counting from a finite band                    | Every fixed β > 0 in scope |
| 18–30 | Optimal observation and transfer               | Theorems D1–D7 and E       |
| 31–35 | Bulk laws, thermal smoothing and finite checks | Comparisons                |
| 36–43 | Conditional laws and fixed masses              | Appendix                   |
| 44–45 | Review priorities, references and reproduction | Back matter                |

Parentheses identify equations. Square brackets identify sources. The letters S, D and G group spectral, determinantal and conditional-law calculations respectively.

<!-- page 3 -->

<span id="page-2-0"></span>

## 03 MAIN RESULTS

## What survives erasure?

## Theorem A Full observation and deletion

For the three families on page 2 form the field and two averages of the observed list Z,

$$Y_Z(u) = \sum_{z \in Z} \frac{e^u}{z + e^u} - e^{u/2},$$

$$M_T(Z) = T^{-1} \int_0^T Y_Z(u) du, \quad V_T(Z) = T^{-1} \int_0^T (Y_Z(u) - M_T(Z))^2 du.$$

Write  $M, V$  for the limits of the averages along  $T = j^2$ ,  $j \rightarrow \infty$ , and put  $c_\beta = -1/4 + 1/(2\beta)$ ,  $\mu_{\beta,h} = c_\beta - h/2$ . Almost surely  $M(X) = \mu_{\beta,h}$  and  $V(X) = 1/(8\beta)$ . Removing any finite number  $m$  of points lowers  $M$  by  $m$  and leaves  $V$  unchanged. In particular, simultaneously for all  $L > 0$ ,

$$\beta = \frac{1}{8V(X_{>L})}, \quad \mathbf{Q}_L = c_\beta - M(X_{>L}) = N(L) + h/2. \quad (\text{S2})$$
Two complete list laws are mutually absolutely continuous exactly when their pairs  $(\beta, h)$  coincide. Otherwise they are mutually singular. The observed list in the marked case is always the right list. The proof is on pages 5–14.

## Theorem B

## Remote observations

Let  $P, P'$  denote two of these laws. Total variation is the supremum of the probability difference over events. For every finite  $L$ , the two exterior laws have distance one if  $\beta \neq \beta'$  or  $h - h' \notin 2\mathbb{Z}$ . Otherwise their distance tends to zero as  $L \rightarrow \infty$ . In the latter case,

$$\|\mathcal{L}_P(\mathbb{Q}_L, X_{>L}) - \mathcal{L}_{P'}(\mathbb{Q}_L, X_{>L})\|_{\text{TV}} \rightarrow 0. \quad (\text{S3})$$
Each side uses its own offset. This strengthening follows because (S2) makes the shift a common measurable function of the exterior. Page 15 proves the result.

## Theorem C A finite observation

For known  $\beta$  and any fixed  $\varepsilon > 0$ , a statistic of the points in  $(L, L^{1+\varepsilon}]$  alone estimates  $\mathbb{Q}_L$  with error tending to zero almost surely, for all real  $L \rightarrow \infty$ . When  $h$  is known, subtract  $h/2$  and round to recover  $N(L)$  eventually. Pages 16–17 give a formula, the error distribution and its proof.

Three different observations. The full spectrum identifies h. The full exterior of a bounded gap identifies h modulo two and the shifted count. A growing finite band suffices to approximate the shifted count. All three statements concern observations with no index labels.

## What if the band is smaller?

For the ordinary Bessel model with  $\beta = 2$ , put  $R = 2\sqrt{L}$  and measure width in the coordinate  $s = 2\sqrt{x}$ . With  $h$  known, a band of width  $R^{3/4}$  gives one bit about the count in the limit. The best probability of an exact count tends to zero. A width much larger than  $R$  permits success tending to one. Page 30 shows how much of this conclusion applies when the law is perturbed.

<!-- page 4 -->

<span id="page-3-0"></span>

## 04 DECISION THEORY

## The cost of an unknown model

Suppose  $\beta$  is known. One of  $J$  models from page 2 is used, with distinct known indices  $h_1, \dots, h_J$  but an unknown label. Partition the labels into classes  $C$  by

$$i \equiv j \iff h_i - h_j \in 2\mathbb{Z}.$$

We score an exact guess of N(L), the number of missing points of the specified list. Randomized rules are allowed. The observation may be the full exterior or the finite band of Theorem C.

**Corollary to Theorems A–C.** For prior probabilities  $\pi_j$ , the largest average success probability tends to  $\sum_C \max_{j \in C} \pi_j$ . The largest worst-case success probability tends to

1 (S4) maxC |C| .

For the full exterior the indistinguishability within a class is asymptotic, even though the shifted count is available exactly at every radius.

## Proof

Use the full exterior for the upper bound. Within a class fix one reference model. By Theorem B the joint laws of the shifted count and record may all be replaced by its law at cost  $o(1)$  in success probability, uniformly over rules. At any given shifted count  $q$  the targets  $q - h_j/2$  within the class are distinct. Probabilities assigned to them sum to at most one. Weighting by the prior gives at most the largest class member's prior mass. A uniform prior on a largest class gives the worst-case upper bound.

For the lower bounds use only the finite band. The union of the finitely many lattices  $h_j/2 + \mathbb{Z}$  has a strictly positive minimum spacing between distinct values. Round the estimate from Theorem C to this union. With probability tending to one, this recovers both the shifted count and the class. Pick a most probable label within that class for the prior criterion, or a uniform random label for the worst-case criterion. Subtract half its index. Any negative outputs can be replaced by zero. The bounds match.

## Two experiments with the same ambiguity

Ordinary indices 0 and 2. At equal odds a record with shifted count q calls for the answer q under the first model and q − 1 under the second. Each specified model permits eventual perfect counting. Without its label the limiting optimum is 1/2. Page 34 tests the common estimate.

**An extra chamber behind a wall.** Fix the powers and let  $K$  vary. Put  $h_0 = (1 + \sum_j \alpha_j)/b - 1$ . Then  $\mathbb{Q}_L - h_0/2 = N(L) + K$ . The entire hidden population can be counted without knowing  $K$ . Its split across the wall is subject to (S4). For count decisions over several arrangements of the same  $K$ , group their prior weights. Their comparison errors still vanish by Theorem B.

## What one extra message buys

If a helper knows the true label and can send a message with  $B$  possible values, the limiting worst-case success becomes  $\min(1, B/ \max_C |C|)$ . For the upper bound each message can select at most one correct target at a given record, so summing over labels in one class gives at most  $B + o(1)$ . For achievability share a random ordering within each class, assign distinct messages to the first  $B$  labels and use the decoded class. Every label has the stated chance of inclusion. This statement allows shared randomness.

<!-- page 5 -->

<span id="page-4-0"></span>

## 05 ORDINARY HARD EDGE

### A loop equation for the resolvent

For the next four pages use (S1) or its ordinary limit. At  $t > 0$  put

$$S_t = \sum_i (x_i + t)^{-1}, \quad Q_t = \sum_i (x_i + t)^{-2}, \quad D_t = \sum_i \frac{x_i}{x_i + t} \partial_{x_i}, \quad A_t = btS_t^2 + (1 - b)tQ_t + \alpha S_t.$$

The same definitions apply for complex  $t$  in the right half-plane. For the finite law,

$$\mathbb{E}[(A_t - b + btS_t/N)F + D_tF] = 0. \quad (S5)$$

Indeed the derivative of the field is  $t/(x + t)^2$  and its divided difference is  $t/((x + t)(y + t))$ . Pair the gap forces before integration. The exponential in (S1) contributes  $-b(1 - tS_t/N)$ .

For precision, use the change of variables  $x \mapsto x + \epsilon x/(x + t)$  for real  $t$  and small real  $\epsilon$ . It is an increasing bijection of the positive axis. The ratio of each gap to its old value has bounded logarithmic derivative near zero, as does the single-site power. The exponential changes by a bounded factor at fixed  $N, t$ . This justifies differentiation even at small  $\beta$  or negative  $\alpha$ . We use smooth bounded functions of finitely many initial coordinates with compact support and polynomials in resolvent sums and their parameter derivatives. At fixed  $N$  these tests and their needed derivatives are bounded. Complex fields follow by analytic continuation with the observable held fixed.

### Uniform integrability and control of the remote points

Use  $F = S_t^j$  for real  $t \geq 1$  and integers  $j \geq 0$ . Since  $tQ_t \leq S_t$  and  $-D_tS_t \leq S_t/(4t)$ ,

$$bt\mathbb{E}S_t^{j+2} \leq C\mathbb{E}S_t^{j+1} + (b + j/(4t))\mathbb{E}S_t^j.$$

Hölder's inequality and a quadratic bound for  $\|S_t\|_{j+2}$  give, for every fixed  $p \geq 1$ ,

$$\sup_N \|S_t\|_p \leq C_p t^{-1/2}, \quad \sum_{x_i > R} 1/x_i \leq 2S_R \quad (R \geq 1). \quad (S6)$$

For the first  $k$  points we have joint convergence by [2, 3]. The probability of more than  $k$  points below  $R$  is bounded by  $2R\mathbb{E}S_R/k$ . First choosing  $R$  large and then  $k$  large bounds the discarded reciprocal tail in probability, uniformly in  $N$ . Padding finite lists by zeros *after* taking reciprocals proves convergence of  $(1/x_i)_i$  in law in  $\ell^1$  by truncation. Positivity of the first limiting point suffices, even if its reciprocal lacks a mean.

### The limiting equation

The sums and differentiated observables in (S5) are continuous under this convergence at positive configurations. At fixed parameters they are bounded by polynomials in  $S_1$  with constants independent of  $N$ . This uses  $|x + t|^{-1} \leq C_t/(1 + x)$  and bounded cylinder derivatives. Hence (S6) gives uniform integrability and kills the term with  $N^{-1}$ . For the ordinary infinite spectrum we have

$$\mathbb{E}[(A_t - b)F + D_tF] = 0. \quad (S7)$$

All moment estimates (S6) pass to the limit. The same convergence in  $\ell^1$  holds for  $N - m$  particles with confinement  $b/N$  for fixed  $m$ , by the dilation  $N/(N - m)$ .

<!-- page 6 -->

## 06 TWO SCALES

## The covariance of the centered fluctuations

Use  $z$  in  $|z - t| \leq t/2$  for real  $t \geq 1$ , and  $B_z = A_z - b$ . In (S7) take the field with parameter  $z$  and  $F = \bar{B}_z |B_z|^{2q-2}$ ,  $q \geq 1$  integral. For  $w = z, \bar{z}$ ,

$$|D_z A_w| \leq C(S_t^2 + S_t/t).$$

Indeed the field has bounded modulus, differentiating  $S_w$  costs  $CS_t/t$  and differentiating  $Q_w$  costs  $CS_t/t^2$ . Thus

$$\mathbb{E}|B_z|^{2q} \leq Cq\mathbb{E}[|B_z|^{2q-2}(S_t^2 + S_t/t)], \quad \|B_z\|_{2q} \leq C_q/\sqrt{t}$$
by Hölder and (S6). Write  $Y(z) = zS_z - \sqrt{z}$  with the principal root. Since each term in  $\sqrt{z}S_z$  has positive real part,  $|\sqrt{z}S_z + 1| \geq 1$ . Factor  $zS_z^2 - 1$  and bound  $|(1 - b)zQ_z + \alpha S_z| \leq CS_t$  to obtain  $\|Y(z)\|_p \leq C_p$ . The series defining  $S_z$  is locally uniformly convergent almost surely. Cauchy's formula and Minkowski now give

$$\|Y^{(j)}(t)\|_p \leq C_{j,p} t^{-j}, \quad j = 0, 1, 2, \dots. \quad (\text{S8})$$

## Centering and the two-scale derivative

Let  $t = e^u$ ,  $s = e^v$ ,  $u, v \geq 0$ . Put  $X_u = Y(t) - \mu_{\beta,a}$  in the ordinary law. Since  $t^2 Q_t = \sqrt{t}/2 + Y(t) - tY'(t)$ ,

$$\sqrt{t}B_t = \beta X_u + R_u, \quad R_u = \frac{Yb(t)^2 + \alpha Y(t) + (1-b)(Y(t) - tY'(t))}{\sqrt{t}}, \quad \|R_u\|_p \leq C_p e^{-u/2}. \quad (\text{S9})$$

The derivative of the statistic at a second scale is

$$K_{uv} = -\sqrt{t} D_t X_v = \sqrt{t} s \sum_i \frac{x_i}{(x_i + t)(x_i + s)^2} = -\sqrt{t} s \partial_s \frac{t S_t - s S_s}{t - s}.$$

The leading term replaces  $tS_t$  by  $\sqrt{t}$ . The divided difference becomes  $1/(\sqrt{t} + \sqrt{s})$ . Consequently

$$\kappa(u - v) = \frac{\sqrt{t}s}{2(\sqrt{t} + \sqrt{s})^2} = \frac{1}{8} \operatorname{sech}^2((u - v)/4), \quad \|K_{uv} - \kappa(u - v)\|_p \leq C_p e^{-\max(u, v)/2}. \quad (\text{S10})$$
For  $t/2 \leq s \leq 2t$  differentiate the integral of  $Y'$  along the segment and apply (S8) to  $Y''$ . The cost is  $C_p\sqrt{t}s/t^2$ . Otherwise use (S8) to bound the cost by  $C_p\sqrt{t}s(1/(s|t-s|) + 1/|t-s|^2)$ . These give (S10), including  $s = t$  by continuity. Both the one-variable error in (S9) and the two-variable error in (S10) are integrable in their respective logarithmic coordinates.

<!-- page 7 -->

## 07 ALMOST-SURE RECOVERY

## Reading the parameters from one spectrum

Set  $C(w) = \kappa(w)/\beta$ . Combining (S7), (S9) and (S10), for  $F = F(X_{v_1}, \dots, X_{v_l})$  a polynomial,

$$\mathbb{E}[X_u F] = \sum_{i=1}^l C(u - v_i) \mathbb{E}[\partial_i F] + \mathcal{E}, \quad |\mathcal{E}| \leq C_* \left( e^{-u/2} \|F\|_2 + \sum_i e^{-\max(u, v_i)/2} \|\partial_i F\|_2 \right). \quad (\text{S11})$$
This follows directly by moving  $R_u F$  to the right and using the chain rule. The constant  $C_*$  depends on the fixed model. All fixed monomials have uniformly bounded norms by (S8).

## A law of large numbers in logarithmic scale

Put  $F = 1$  and then  $F = X_v$ , applying (S11) at the larger of the two times in the second calculation. This yields

$$\mathbb{E}X_u = O(e^{-u/2}), \quad \mathbb{E}X_u X_v = C(u - v) + O(e^{-\max(u,v)/2}).$$
For  $u \geq v$  apply (S11) at  $u$  with  $F = X_u X_v^2$ , counting each occurrence separately, to get

$$\mathbb{E} X_u^2 X_v^2 = C(0) \mathbb{E} X_v^2 + 2C(u - v) \mathbb{E} X_u X_v + O(e^{-u/2}).$$

In particular  $|\text{Cov}(X_u^2, X_v^2)| \leq C_*(C(u - v)^2 + e^{-\max(u, v)/2})$ . Since  $C$  and  $C^2$  are integrable and  $\int_{\mathbb{R}} C(w) dw = 1/\beta$ ,

$$\mathbb{E} \left( \int_0^T X_u du \right)^2 = T/\beta + O(1), \quad \mathbb{E} \left( \int_0^T (X_u^2 - C(0)) du \right)^2 = O(T+1).$$

The first estimate uses  $\int |w|C(w) dw < \infty$ . The second also uses the integrable bias at equal times. Chebyshev and Borel–Cantelli at  $T = j^2$  therefore prove the two limits of Theorem A for the ordinary spectrum, since  $C(0) = 1/(8\beta)$ .

## A deletion changes the mean by an integer

If  $m$  points  $x_i$  are removed, the change in  $Y_X(u)$  is  $-m + \sum_{\text{removed}} x_i/(x_i + e^u)$ . The remainder is bounded by  $e^{-u} \sum_{\text{removed}} x_i$ , path by path. Its time-averaged square vanishes, so Cauchy–Schwarz and the second-moment limit show that  $V_T$  is unchanged in the limit. This works on a single event of probability one for all finite deletions. Finite insertions obey the reverse rule.

Write  $M, V$  for the limits along squares. The observed data give  $\hat{\beta} = 1/(8V)$  and  $\hat{h} = -2M - 1/2 + 1/\hat{\beta}$ . A deletion of  $m$  points changes  $\hat{h}$  by  $2m$ . These are measurable statistics. For example the integral in  $TM_T$  equals  $\sum_x \log((x + e^T)/(x + 1)) - 2(e^{T/2} - 1)$ , absolutely convergent by (S6).

<!-- page 8 -->

## 08 FLUCTUATIONS

## Why the limits survive a change of measure

We prove the fluctuation statement used for the band estimator in Theorem C. Test convergence also against any fixed bounded measurable function  $H$  of the spectrum, with limiting expectations multiplied by  $\mathbb{E}H$ . This is sometimes called mixing convergence. First take  $H$  smooth with compact support in finitely many initial coordinates or  $H = 1$ . In (S11) insert  $H$  inside every expectation. The extra term costs at most  $C_H e^{-u/2} \|F\|_2$  because  $|\sqrt{t}D_t H| \leq C_H/\sqrt{t}$ .

## On a fixed interval far out in scale

For fixed shifts  $v_i$  use (S11) at times  $U + v_i$  and let  $U \rightarrow \infty$ . Induction on the degree pairs the first factor with every remaining factor, with coefficients  $C(v_i - v_j)$ . This is Wick's recursion with prefactor  $\mathbb{E}H$ . The Gaussian law is moment determinate. For nonnegative  $H$  of positive mean use  $H/\mathbb{E}H$  as a density, then use linearity. Tightness on compact time intervals follows from (S8), since  $\|X_u - X_v\|_4 \leq C_*|u - v|$ . Thus the limiting continuous field is centered stationary Gaussian with covariance  $C$ .

## On intervals whose lengths tend to infinity

Let  $f$  be a bounded real step function of compact support in  $[0, \infty)$ . Set

$$Z = \int_0^{\infty} f(u) X_u du, \quad L_f = \iint f(u) f(v) C(u - v) du dv.$$

Apply (S11) to products and integrate, or use Riemann sums and (S8). For integers $p \geq 2$ ,

$$\mathbb{E}[H Z^p] = (p-1)L_f \mathbb{E}[H Z^{p-2}] + O_{p,H,f} \left( \|Z\|_p^{p-1} + \|Z\|_p^{p-2} \right). \quad (\text{S12})$$

The constant depends on  $f$  only through  $\|f\|_\infty$ . Indeed the residual with  $Z^{p-1}$  uses (S9) in  $L^p$  and the one with  $Z^{p-2}$  uses (S10) in  $L^p$ , followed by Hölder and integration of the two error envelopes. Also  $\mathbb{E}[HZ] = O_H(\|f\|_\infty)$ . For even  $p$  with  $H = 1$ , solving the resulting quadratic gives  $\|Z\|_p \leq C_p(1 + \sqrt{L_f})$  when  $\|f\|_\infty \leq 1$ .

Now take  $f(u) = g(u/T)$  for a fixed step function  $g$  supported on  $[0, 1]$ . Translation continuity in  $L^2$  and dominated convergence give  $L_f/T \rightarrow \int_0^1 g^2/\beta$ . Divide (S12) by  $T^{p/2}$  and use the even-moment bounds also for odd orders. The errors vanish. The Gaussian recursion and linear combinations give convergence of finite-dimensional distributions to Brownian motion with variance rate  $1/\beta$  for

$$s \mapsto T^{-1/2} \int_0^{Ts} X_u du, \quad 0 \leq s \leq 1.$$

For an interval of length  $\ell \geq 1$  the fourth moment of its integral is at most  $C_*\ell^2$  by (S12). For  $\ell < 1$  use (S8) to get  $C_*\ell^4$ . This proves tightness by the fourth-moment criterion. Finally bounded continuous path tests allow approximation of any integrable  $H$  in  $L^1$  by smooth cylinder functions under the ordinary law. Both limits therefore hold under every absolutely continuous change of probability.

<!-- page 9 -->

<span id="page-8-0"></span>

## 09 COVARIANCE SPIKES

## A density for the finite perturbed spectrum

Let  $X = \text{diag}(x_1, \dots, x_N)$  initially have (S1). In the classical cases let  $\mathbb{F}$  be the real, complex or quaternion field of real dimension  $\beta$ . The unspiked matrix  $W$  has these eigenvalues and independent Haar eigenvectors. Equivalently its matrix density on positive definite matrices is proportional to  $(\det W)^\alpha \exp(-b \text{tr } W/N)$  by the invariant matrix integration formula. Use real trace and the product of the real eigenvalues for the determinant on quaternion Hermitian matrices. Congruence by  $\Sigma^{1/2}$  with  $\Sigma = \text{diag}(\sigma_{1,N}, \dots, \sigma_{r,N}, 1, \dots, 1)$  gives the spiked matrix. Its ordered eigenvalue density equals (S1) times a constant and

$$\Phi_N(x) = \mathbb{E}_Q \exp\{-b \operatorname{tr}(H_N Q^* X Q)\}, \quad H_N = \operatorname{diag}((\sigma_{i,N}^{-1} - 1)/N)_{i=1}^r. \quad (\text{S13})$$

Here Q is a Haar N by r orthonormal frame. Indeed the matrix substitution has constant Jacobian and the determinant power changes by a constant. Integrate the new exponential over the old angles. In the rectangular Gaussian case this is the sample covariance model of [3], in scaled units.

## One critical direction at arbitrary β

Let  $B$  be upper bidiagonal, with independent diagonal entries  $\chi_{\beta(N+a-i+1)}/\sqrt{\beta}$  and superdiagonal entries  $\chi_{\beta(N-i)}/\sqrt{\beta}$ , indexed from  $i = 1$ . Put  $W = NB^*B$ . The transpose convention in [4, Theorem 3.4] gives (S1) and says that the squared first eigenvector coordinates, in order, are independent of the eigenvalues and have the Dirichlet law with all parameters  $b$ .

Multiply the first column of  $B$  by  $\sqrt{\sigma_{1,N}}$  as in [3, (1.2)]. This changes only  $B_{11}$ . The density ratio for that entry is a constant times  $\exp(-b(\sigma_{1,N}^{-1} - 1)B_{11}^2)$ , where  $B_{11}$  denotes the argument of the density. Since  $W_{11} = NB_{11}^2$ , conditioning on  $x$  gives exactly (S13), now with  $Q^*X Q = \sum_i x_i q_i$  for Dirichlet weights  $q_i$ . Swapping  $B^*B$  with  $BB^*$  preserves the spectrum.

## Tightness at both endpoints

Under this coupling write  $\tilde{x}_i$  for the spiked points. Eventually  $\Sigma \leq I$ . The spiked inverse is isospectral to  $W^{-1/2}\Sigma^{-1}W^{-1/2}$ , a positive rank- $r$  addition to  $W^{-1}$ . Interlacing yields  $x_{i-r} \leq \tilde{x}_i \leq x_i$  for  $i > r$ , and the upper bound for every  $i$ . Moreover, by the mean squared coordinates of the frame or the Dirichlet weights,

$$\mathbb{E} \left[ \sum_i \tilde{x}_i^{-1} \mid x \right] = (1 + \operatorname{tr} H_N) \sum_i x_i^{-1}.$$

The right side is tight by page 5. Conditional Markov, first restricting this right side to a bounded set, gives tightness of  $\sum_i \tilde{x}_i^{-1}$ . No expectation of the smallest reciprocal is assumed. Thus every subsequential ordered limit has positive finite entries. Interlacing and (S6) also control the reciprocal tail after discarding  $r$  additional indices.

<!-- page 10 -->

## 10 COVARIANCE SPIKES

## A positive density from a random Gram matrix

For a positive ordered list  $x$  with  $\sum_i 1/x_i < \infty$  and at least  $r$  entries, let  $f_x$  be the density of the following auxiliary variable, independent of the matrix angles given  $x$ .

$$U_x = \sum_i G_i/x_i, \quad \begin{cases} G_i \text{ independent Gamma variables of shape and rate } b, & r = 1, \\ G_i = g_i g_i^*, \ g_i \in \mathbb{F}^r \text{ independent standard Gaussian}, & r > 1. \end{cases}$$

Each real component of  $g_i$  has variance  $1/\beta$ . Thus  $\mathbb{E}G_i = I$ , with scalar interpretation at  $r = 1$ . For  $r > 1$  use Lebesgue measure on the real vector space  $\mathcal{H}$  of Hermitian matrices. Set  $D = \dim_{\mathbb{R}} \mathcal{H} = r + \beta r(r - 1)/2$ , including  $D = 1$  for  $r = 1$ . The sum exists almost surely by the finite expected trace at fixed  $x$ .

An exact finite identity

For  $N$  large enough and  $H_N$  positive definite,

$$\Phi_N(x) = \mathrm{const}_{N,H_N}\, f_x(H_N) \prod_{i=1}^N x_i^{-br}. \quad (\text{S14})$$

For  $r = 1$  use the independent gamma variables before division by  $x_i$ . Given their sum, the proportions are Dirichlet and independent of the sum. Changing the rates to  $bx_i$  multiplies the joint density at arguments  $z_i$  by  $\prod_i x_i^b \exp[-b \sum_i (x_i - 1) z_i]$ .

For  $r > 1$  let  $G$  have rows  $g_i^*$ . Given  $U = G^*G$ , the frame  $GU^{-1/2}$  is Haar by left invariance. Scaling row  $i$  by  $x_i^{-1/2}$  multiplies the density at  $G$  by  $\prod_i x_i^{br} \exp[-b \operatorname{tr}(G^*(X - I)G)]$ . In both cases condition on the unscaled Gram variable at  $H_N$ . Its density and  $\exp(b \operatorname{tr} H_N)$  are independent of  $x$ . This proves (S14), first almost everywhere in the argument and then by continuity.

## Why the limiting density stays positive and finite

Choose  $L \geq r$  with  $bL > D$ . If  $x_L \leq M$ , the characteristic function at  $T \in \mathcal{H}$  has modulus

$$\prod_i \prod_{j=1}^r \left(1 + \lambda_j(T)^2/(bx_i)^2\right)^{-b/2} \leq (1 + c_M \|T\|^2)^{-bL/2}.$$

Diagonalize  $T$  and use the scalar gamma transform. One eigenvalue has modulus at least  $\|T\|/\sqrt{r}$  in the Euclidean norm given by  $\text{tr}(T^2)$ . Fourier inversion gives a uniform density bound and joint continuity under reciprocal  $\ell^1$  convergence and convergence of the argument. Indeed coupling the summands gives  $L^1$  convergence of the sums.

The first  $L$  terms have a strictly positive density on the positive definite cone. For matrices the full-rank Gram map is a submersion there, since varying  $G$  by  $G(G^*G)^{-1}A/2$  changes  $G^*G$  to first order by any Hermitian  $A$ . Local coordinates and the positive Gaussian density give a positive lower bound in a neighborhood of any target. For scalars use gamma convolution. The remaining sum has positive probability to have arbitrarily small trace by truncation, Markov and independence. Convolution proves strict positivity of  $f_x$  at every positive definite argument.

<!-- page 11 -->

## 11 THE REFERENCE MEASURE

## A common law after a finite deletion

The following measure supplies the common reference for Theorem A. Put  $h = a - r$ ,  $\gamma = b(h+1) - 1$ ,  $H = \text{diag}(1/c_i)$ . For  $r = 0$  interpret  $f_x(H) = 1$ . Combining (S1) and (S14) gives the finite density up to normalization,

$$f_x(H_N) \Delta(x)^\beta \prod x_i^\gamma e^{-bx_i/N}. \quad (\text{S15})$$

It is possible that  $\gamma \leq -1$ . In that case using an ordinary Bessel law with index  $h$  would be invalid. Instead take *any* fixed  $m \geq 0$  large enough that  $h + 2m > -1$ . Split  $x = (w, y)$  after its first  $m$  entries. Define a sigma-finite reference

$$d\mathcal{R}_{\beta,h,m} = \mathbf{1}_{\{0 < w_1 < \dots < w_m < y_1\}} dw\, d\mathcal{B}_{\beta,h+2m}(y). \quad (\text{S16})$$

For m = 0 suppress the w variables. With x = (w, y) define

$$J(x) = f_x(H) \Delta(w)^\beta \prod_{i \leq m} w_i^\gamma \prod_{i \leq m, j \geq 1} (1 - w_i/y_j)^\beta. \quad (\text{S17})$$

**Change of measure.** The limiting law has density  $J/\int J d\mathcal{R}_{\beta,h,m}$  with respect to (S16). The normalizer is strictly positive and finite. Every factor in (S17) is positive on the ordered domain almost surely.

## Proof by localization

In (S15) factor each cross gap as  $y_j(1 - w_i/y_j)$ . The power of each  $y_j$  becomes  $\gamma + \beta m = b(h + 2m + 1) - 1$ . This gives the exact finite analogue of (S16)–(S17), using  $N - m$  ordinary points with confinement  $b/N$ , the finite product,  $H_N$  and the extra factor  $e^{-b \sum w_i/N}$ . Denote its unnormalized measure by  $\nu_N$  and its mass by  $Z'_N$ .

Use bounded continuous cylinder tests with a continuous cutoff supported on  $x_1 \geq \delta > 0$  and  $x_l \leq M$ , where  $l \geq \max(m + 1, L)$  and  $L$  is from page 10 (take  $L = 1$  when unspiked). Couple the ordinary reciprocal lists to converge almost surely in  $\ell^1$  by page 5. The  $w$  variables belong to  $[\delta, M]^m$ . The factor  $f_x(H_N)$  is uniformly bounded by page 10. Cross factors are at most one. The ordered constraint converges for almost every  $w$  and the products converge by the reciprocal tail bound. Thus  $\nu_N$  on these tests converges by domination to  $\nu = J\mathcal{R}_{\beta, h, m}$ .

Take a weakly convergent subsequence of the probabilities  $\nu_N/Z'_N$  in compactified ordered coordinates, with limit  $P$ . By page 9 all its entries are positive and finite, even before excluding ties. Choose cutoffs of the indicated type increasing to one there. Some cutoff  $\psi$  has both  $P\psi > 0$  and  $\nu\psi > 0$ , since  $\nu$  is nonzero by positivity. Thus  $Z'_N \rightarrow \nu\psi/P\psi \in (0, \infty)$  along this subsequence. Using the entire exhaustion gives  $\nu(1) = \lim Z'_N$  and  $P = \nu/\nu(1)$ . This excludes singular mass and identifies all subsequences. No unlocalized assertion of uniform integrability is needed.

<!-- page 12 -->

## 12 FIXED SINGULARITIES

## Counting particles across several walls

Place sites  $0 = p_0 < \cdots < p_l = P_0$  with powers  $\alpha_j > -1$ . Fix numbers of particles in the bounded intervals between sites and let  $K$  be their sum. Write  $z$  for the ordered bounded particles and  $P_0 + u_i$  for the  $N$  particles to the right. For the full list  $X$  use the density

$$\text{const } \Delta(X)^\beta \prod_{x \in X} \left( e^{-bx/N} \prod_{j=0}^l |x - p_j|^{\alpha_j} \right). \quad (\text{S18})$$

Observe only the right coordinates  $u = (u_i)$  in their translated frame. Put

$$\theta = \sum_{j=0}^l \alpha_j + \beta K, \quad h = \frac{\theta + 1}{b} - 1.$$

**Marked-law representation.** The limiting right law exists and is equivalent to (S16), interpreted on the combined right list, for every  $m$  with  $h + 2m > -1$ . Consequently, given the site powers, the entire right-hand spectrum determines the total hidden count almost surely by

$$K = \frac{b(\hat{h} + 1) - 1 - \sum_j \alpha_j}{\beta}.$$
It cannot determine the allocation between two different admissible count vectors of the same total with certainty. Their right-hand laws are equivalent.

## Proof of the measure formula

Write  $c_j = P_0 - p_j$ ,  $d_i = P_0 - z_i$  and

$$L_z(u) = u^{\alpha_l} \prod_{j < l} (u + c_j)^{\alpha_j} \prod_{i=1}^K (u + d_i)^\beta, \quad W(z) = \Delta(z)^\beta \prod_{i,j} |z_i - p_j|^{\alpha_j}.$$

Split the right list into  $(w, y)$  after  $m$ . As in (S15)–(S17) the unnormalized density relative to  $dz d\mathcal{R}_{\beta,h,m}$  is, in the limit,

$$W(z) \Delta(w)^\beta \prod_{i \leq m} L_z(w_i) \prod_{i \leq m, j \geq 1} (1 - w_i/y_j)^\beta \prod_{j \geq 1} \frac{L_z(y_j)}{y_j^\theta}. \quad (\text{S19})$$

The finite factorization uses the same  $N - m$  ordinary law as on page 11, and an additional exponential  $e^{-b(\sum z_i + \sum w_i)/N}$  up to constants. In (S19) the last product has absolute log bounded by  $C \sum_j 1/y_j$ , by  $\log(1 + t) \leq t$ . It is strictly positive.

Use the localization proof on page 11 with  $w_1 \geq \delta$  if  $m > 0$ ,  $y_1 \geq \delta$ ,  $y_1 \leq M$ , and now also  $\sum_j 1/y_j \leq M$ , imposed by continuous cutoffs. All products are bounded on this support, apart from the integrable factor  $W(z)$ . Convergence in  $\ell^1$  gives convergence of the products, with integration over the compact closure of the bounded chambers. Thus (S19) and normalization follow once the finite laws have subsequential limits with positive finite right coordinates and reciprocal convergence. Page 13 proves this directly. Integrating the strictly positive density over the assigned  $z$  domain yields the marked-law representation. The fluctuation argument on page 8 therefore applies after deletion.

<!-- page 13 -->

## 13 FIXED SINGULARITIES

## The limiting marked ensemble

For (S18) use the notation  $S_t, Q_t, D_t$  of page 5 on the right list  $u_i$ . At fixed  $z$  the logarithmic derivative of  $L_z$  multiplied by  $u$  is

$$B_z(u) = \alpha_l + \sum_{j < l} \frac{\alpha_j u}{u + c_j} + \sum_{i \leq K} \frac{\beta u}{u + d_i}.$$

Thus  $|B_z| + u|B'_z| \leq C$  uniformly, including as a trapped particle approaches the last site. The field on page 5 acts only on the right. Equation (S5) holds with

$$A_t = btS_t^2 + (1-b)tQ_t + \sum B_z(u_i)/(u_i + t), \quad |A_t - btS_t^2| \leq CS_t.$$

For the finite conditional ensemble at each fixed  $z$ , differentiating single factors is justified by their bounded logarithmic derivatives along the field. We obtain (S6) exactly as before. In particular  $N_R = \#\{i : u_i \leq R\}$  satisfies  $\mathbb{E}N_R \leq C\sqrt{R}$  for  $R \geq 1$ .

## Arbitrarily many finite coordinates

For real  $t \geq 1$  set  $F = A_t - b + btS_t/N$  in (S5). The bound on  $uB'_z$  and the elementary differentiated sums give

$$|D_t A_t| \leq C(S_t^2 + S_t/t), \quad \mathbb{E}F^2 = -\mathbb{E}D_t F \leq C/t + C/(N\sqrt{t}).$$

Consequently for each fixed  $t \geq 1$ ,

$$\limsup_{N \rightarrow \infty} \|\sqrt{t}S_t - 1\|_2 \leq C/\sqrt{t}.$$

Indeed bound  $|tS_t^2 - 1|$  first and divide by  $\sqrt{tS_t + 1}$ . Extract a subsequence in compactified ordered coordinates for  $u$  and on the compact closure for  $z$ . By (S6) and the bound on  $N_R$ , the subsequence has a locally finite limiting list, allowing zeros, ties or infinite entries initially. More precisely, the vectors  $((1 + u_i)^{-1})_i$  converge in law along it in  $\ell^1$ , by the truncation argument of page 5, with  $\infty$  giving zero. Hence the limiting  $S_t$  has the same displayed bound by lower semicontinuity. A finite list would have  $\sqrt{tS_t} \rightarrow 0$ , while along  $t = j^2$  the bound forces convergence to one almost surely. All ordered coordinates are therefore finite.

## Positivity and simplicity

For fixed  $k \geq 1$  condition on the right tail after  $k$ . The conditional density in  $z, u_1, \dots, u_k$  is proportional to the internal factors of (S18) times

$$\prod_{j>k} \left[ \prod_{i \leq k} (1 - u_i/u_j)^\beta \prod_{i \leq K} (1 + d_i/u_j)^\beta \right], \quad u_k < u_{k+1}.$$

Couple the weighted tails to converge almost surely in  $\ell^1$ . Wherever the limiting  $u_{k+1}$  is positive and finite, the exterior products converge almost everywhere on a common bounded integration region and are bounded by a constant along that sequence. Indeed on this event reciprocal tails also converge in  $\ell^1$ . The single-site powers dominate up to a constant and are integrable. Normalized densities thus converge in total variation, since the limiting integral is positive. Testing with a continuous cutoff in  $u_{k+1}$  supported inside  $(0, \infty)$  transfers this conditional density to the limit there. Almost surely some  $k$  beyond any specified index has  $0 < u_{k+1} < \infty$  by local finiteness. Exhaustion excludes zeros and ties and gives reciprocal  $\ell^1$  convergence as required.

<!-- page 14 -->

## 14 FULL OBSERVATION

## Equivalence, deletion and conditional locations

## A common class of laws

The only input needed here about a perturbation is the following representation. For every sufficiently large fixed integer m the list, split as (w, y) after m points, has a finite strictly positive density almost everywhere with respect to

$$\mathbf{1}_{\{0 < w_1 < \dots < w_m < y_1\}} dw d\mathcal{B}_{\beta, h+2m}(y).$$

This is (S16) on page 11 for ordinary and spiked spectra. For the marked laws, integrate (S19) over the assigned chambers. All factors are strictly positive in their interiors. Finiteness almost everywhere follows from integrability. The reference is sigma-finite and its projection to  $y$  has density  $y_1^m/m!$  relative to the ordinary law. Thus deletion leaves a law equivalent to  $\mathcal{B}_{\beta, h+2m}$ .

Choosing the same  $m$  for two laws with the same  $\beta, h$  proves equivalence. When  $h \leq -1$  the deletion step is essential, since the ordinary law at that index would be undefined. All equalities of laws here refer to the normalized coordinates of page 2.

## Restoring the deleted particles

The limits of page 7 transfer by absolute continuity. The restored m entries add m to the limiting mean and leave the limiting variance unchanged. Since

$$\mu_{\beta,h+2m} + m = \mu_{\beta,h},$$

this proves (S2). Distinct parameter pairs yield disjoint events of full measure for the two laws completing Theorem A. The translated Gaussian and integrated Brownian limits also transfer. Page 8 permits the marginal density of  $y$  as a change of measure. Restoring the points changes the centered field by  $-\sum_{i \leq m} w_i / (w_i + e^u)$ , which tends to zero and has finite time integral almost surely.

A concrete equivalence. A single critical direction at a = 1 has h = 0. Its full spectrum and an ordinary spectrum at a = 0 assign zero probability to the same events. For one known critical direction, different positive limiting spike strengths also give equivalent laws. Neither fact implies that the distributions coincide.

## A rigid count still leaves random positions

For a fixed model remove the points of any bounded Borel set  $D \subset (0, L]$ . Their number is determined by (S2), with the same deletion calculation for  $D$ . Thus the exterior determines  $N(L)$  too. Choose  $m > N(L)$  large enough for (S16). On each possible value of  $m$ , the tail  $y$  is known and  $y_1 > L$ . The conditional density of the first  $m$  points given  $y$  is positive on the ordered simplex. Split the simplex by which entries are in  $D$  and disintegrate by the other entries. All interleavings together give a law equivalent to ordered Lebesgue measure for the missing positions, for almost every exterior with positive missing count. Thus knowing the count leaves freedom in where to place the points.

<!-- page 15 -->

## 15 REMOTE OBSERVATION

## What the distant exterior forgets

## The ordinary tail is trivial

First,  $x_j \sim (\pi j/2)^2$  almost surely under  $\mathcal{B}_{\beta,a}$ . By (S8),  $\sqrt{t}S_t \rightarrow 1$  along  $t = j^2$  almost surely, and monotonicity of  $S_t$  fills the gaps. To see the implication, weight  $L^{-1/2} \sum_i \delta_{x_i/L}$  by  $(1+x)^{-1}$  in the rescaled variable. On the compactified half-line these measures have bounded mass and their integrals of  $(1+x)/(c+x)$  tend to  $1/\sqrt{c}$  for every  $c > 0$ . These tests determine the limit, since derivatives in  $c$  at one generate powers of  $(1+x)^{-1}$ . Direct integration gives the limit  $dx/(\pi\sqrt{x}(1+x))$ . Restrict to  $[0, 1]$  and undo the weight to obtain  $\#\{x_i \leq L\} \sim 2\sqrt{L}/\pi$ . Inversion gives the claim.

By (S16)–(S17) with  $r = 0, m = n$ , the conditional density of the first  $n$  given the indexed tail  $y = (x_j)_{j>n}$  is proportional to

$$\Delta(w)^\beta \prod_{i=1}^n w_i^\alpha \prod_{i < n, j > n} (1 - w_i/y_j)^\beta, \quad 0 < w_1 < \cdots < w_n < y_{n+1}.$$

,j> Y

This kernel is stochastically increasing in the tail, and scaling the entire tail scales the sample exactly. For order, the density satisfies the lattice inequality. Single factors cancel, and each log gap has positive mixed derivative on the crossed rectangle inside the ordered domain. Apply the finite FKG inequality [8] on truncated grids, put zero density outside the ordered domain, then take Riemann sums and exhaust by integrability. For two ordered tails the smaller density divided by the larger is decreasing, extended by zero beyond the smaller wall. Positive association under the larger density proves the order. The ratios involve convergent products and are bounded for fixed tails. Approximation on the grids applies directly to continuous increasing tests.

Take two independent ordinary samples with identical parameters. Almost surely, beyond index  $n$  their tails lie within multiplicative factors  $e^{\pm\epsilon}$  of one another for every fixed  $\epsilon > 0$  and all sufficiently large  $n$ . For a bounded continuous increasing function of a fixed initial block, compare the two conditional expectations using order and scaling. Average over both samples. Their expected absolute difference has limsup at most the mean difference of that test on the first sample scaled by  $e^\epsilon$  and  $e^{-\epsilon}$ . This vanishes with  $\epsilon$ . By Jensen and reverse martingale convergence, the indexed tail is independent of every such test and hence trivial, since the tests determine the law. Spatial tail events belong to the completed indexed tail. For each fixed  $n$  the restriction above  $R$  uses only indices above  $n$  except on  $\{x_n > R\}$ , whose probability vanishes.

## Proof of Theorem B

Different  $\beta$  or different  $h$  modulo two are separated at every  $R$  by applying (S2) to the visible list. Otherwise delete fixed initial blocks of lengths  $m, m'$  so that  $h + 2m = h' + 2m' > -1$ . The two remaining laws are equivalent to the same ordinary law by page 14. Their densities restricted to the exterior above  $R$  are conditional expectations of the original densities. Both converge in  $L^1$  to one by tail triviality. Deleting the blocks changes the exterior with probability tending to zero. The triangle inequality proves the asserted total variation limit.

Apply the same measurable map  $Z \mapsto (c_{1/(8V(Z))} - M(Z), Z)$  to the two exterior laws, extending it arbitrarily when the limits fail. Total variation contracts under this map. This gives (S3), also after any deterministic restriction of the second coordinate to an observation set. The restriction need not itself determine the shifted count.

<!-- page 16 -->

<span id="page-15-0"></span>

## 16 FINITE OBSERVATION

## An explicit rule for a growing interval

Here  $R$  denotes the original cutoff  $L$  of page 3. Equation (S2) uses an infinite exterior. The observation is now finite at every radius, and the number of hidden points grows without bound. Work in the infinite hard-edge law throughout, with known  $\beta, h$  in the normalization used above. The result also holds for the right list of page 12.

**Theorem C, explicit form.** Fix any  $\varepsilon > 0$ . For  $R > 1$ , observe only the unindexed points in  $(R, R^{1+\varepsilon}]$ . There is an explicit statistic  $D_R$  of these points such that almost surely

$$\text{round}(D_R) = N(R) := \#\{x \leq R\} \quad \text{for every sufficiently large real } R. \quad (\text{S20})$$
The random threshold is unknown. For fixed  $1 < p < q < 1 + \varepsilon$ , let  $\ell = (q - p) \log R$ . The unrounded error satisfies

$$\sqrt{\beta \ell} (D_R - N(R)) \implies \mathcal{N}(0, 1).$$
For the ordinary spectrum the probability of a rounding error is  $O_j((\log R)^{-j})$  for every fixed positive integer  $j$ .

## Construction

Select an integer  $m \geq 1$  with

$$m(p-1) > 1/2, \quad m(1+\varepsilon-q) > (1+\varepsilon)/2.$$

Use the polynomial and the positive constant

$$F_m(z) = \frac{\int_0^z t^{m-1} (1-t)^{m-1} dt}{\int_0^1 t^{m-1} (1-t)^{m-1} dt} = \sum_{k=1}^{2m-1} c_k z^k, \quad A_m = \sum_{k=1}^{2m-1} c_k \prod_{j=1}^{k-1} \left(1 - \frac{1}{2^j}\right).$$

Indeed  $A_m = \int_0^\infty F_m(1/(1+x)) dx/(\pi\sqrt{x}) > 0$  by the beta integral. Empty products are one. Put  $a_R = p \log R$ ,  $b_R = q \log R$ ,  $z_x(u) = e^u/(x + e^u)$  and compute

$$D_R = \mu_{\beta,h} + \frac{2A_m(e^{b_R/2} - e^{a_R/2}) - \sum_{R < x \leq R^{1+\varepsilon}} \int_{a_R}^{b_R} F_m(z_x(u)) du}{\ell}. \quad (\text{S21})$$

No numerical integration is necessary. An antiderivative of  $z_x^k$  is

$$\log(1 + e^u/x) - \sum_{j=1}^{k-1} z_x(u)^j/j,$$

since  $z'_x = z_x(1 - z_x)$ . For example  $\varepsilon = 1$ ,  $p = 1.25$ ,  $q = 1.6$ ,  $m = 3$  give  $F_3 = 10z^3 - 15z^4 + 6z^5$  and  $A_3 = 45/64$ . This is the example on page 34.

## The rule without the index

Set  $h = 0$  in (S21) regardless of the true index. This adds exactly  $h_{\text{true}}/2$  to the known-model estimate. The resulting error relative to  $Q_R$  is identical, point by point, to the known-model error relative to  $N(R)$ . This is the version used on pages 3–4.

<!-- page 17 -->

## 17 FINITE OBSERVATION

## Controlling the omitted particles

Write  $X_u = Y_X(u) - \mu_{\beta,h}$  for the centered field of the law in question. For the ordinary law  $h = a$ . We first record three almost-sure facts valid for all these laws:

$$N(R) = O(\sqrt{R}), \quad \int_0^T X_u du = o(T), \quad \sup_{n < u < n+1} |\partial_u^k X_u| = o(n) \quad (k = 0, 1, \dots). \quad (\text{S22})$$

For the ordinary law use page 15 for the count. Interpolate the averages of page 7 between consecutive squares by Cauchy–Schwarz. The intervening interval has length  $O(\sqrt{T})$  and the integrated square through the next square is  $O(T)$ . For the last claim, (S8) bounds all  $L^s$  norms of the derivatives at a fixed logarithmic time uniformly. Integrating the next derivative over a unit interval bounds the supremum in  $L^2$ , so Borel–Cantelli applies. By (S16) or (S19), deleting a fixed initial block leaves a law equivalent to an ordinary one. Restoring the points changes the centered field and each fixed derivative by  $O_X(e^{-u})$ . This proves (S22) for the other laws and transfers the Brownian limit as on page 14.

## Step 1 The integral over the full spectrum

Since  $z_x^{k+1} = (1 - \partial_u/k)z_x^k$ ,

$$\sum_x F_m(z_x(u)) = P_m(\partial_u)(e^{u/2} + \mu_{\beta,h} + X_u), \quad P_m(s) = \sum_k c_k \prod_{j < k, j \geq 1} (1 - s/j).$$

The sums can be differentiated locally by reciprocal summability. Here  $P_m(0) = 1$  and  $P_m(1/2) = A_m$ . Write  $P_m(s) = 1 + sQ_m(s)$ . On integrating over  $[a_R, b_R]$ , the centered part gives  $\int_{a_R}^{b_R} X_u du$  plus the endpoint difference of  $Q_m(\partial_u)X_u$ . That difference is  $o(\ell)$  almost surely by (S22). It is also bounded in probability by (S8) for the ordinary law, and by absolute continuity and the finite block correction for every law considered.

## Step 2 What the finite observation omits

Set  $L = R^{1+\varepsilon}$ . On the integration interval,  $1 - F_m(z) \leq C_m(1 - z)^m$  and  $F_m(z) \leq C_m z^m$  give

$$\sum_{x \leq R} (1 - F_m(z_x)) \leq C_m N(R) R^{-m(p-1)}, \quad \sum_{x > L} F_m(z_x) \leq C_m R^{mq} \sum_{x > L} x^{-m}.$$
By dyadic summation the last sum of powers is  $O_X(L^{1/2-m})$  from (S22). Both errors therefore decay as negative powers of  $R$ . For the ordinary law this also holds in every fixed  $L^s$ , using  $N(R) \leq 2RS_R$  and  $\sum_{x>L} x^{-m} \leq 2L^{1-m}S_L$  with (S6).

Thus  $D_R - N(R)$  is  $-\ell^{-1} \int_{a_R}^{b_R} X_u du$  plus an error  $o(1)$  almost surely and  $o_{\mathbb{P}}(\ell^{-1/2})$ . Equation (S22) gives eventual rounding for all real  $R$ . Apply page 8 at  $T = b_R$  to the increment from  $p/q$  to one to obtain the normal limit. In the ordinary case (S12), (S8) and the two trimming bounds give  $\|D_R - N(R)\|_{2j} = O_j(\ell^{-1/2})$ . Markov at  $1/2$  proves the error bound.

<!-- page 18 -->

<span id="page-17-0"></span>

## 18 INFORMATION BUDGET

## A common law for several spectra

Theorem C gives sufficient data for eventual success. We now ask how much can be inferred with a smaller budget. Here  $\alpha$  denotes a width exponent, separate from the Laguerre power in (S1). The radius  $R$  uses the phase coordinate below. All probabilities average over the specified law.

A determinantal point process has joint intensities  $\det[K(x_i, x_j)]$  relative to a background measure. We use Hermitian locally trace-class kernels  $0 \leq K \leq I$  with the diagonal given by local spectral expansion. Hide a region  $A$ , let  $N$  count its points and observe the full configuration  $Y$  on a deterministic exterior set  $W$ . Write

$$S = \text{Var } N, \quad \mathcal{M} = \inf_g \mathbb{E}(N - g(Y))^2, \quad p_{\text{hit}} = \sup_g \mathbb{P}\{N = g(Y)\}, \quad \mathcal{I} = I(N; Y) \quad \text{in bits.}$$

Both optimizations allow all measurable predictors. For exact guesses use integer values. The ambient process and its parameters are known. The models and coordinates are as follows.

**Fermi sphere.** Project in Fourier space onto the unit ball in  $\mathbb{R}^d$ , in angular frequency. In dimension one we also use the unit-density sine kernel  $\sin(\pi(x - y))/(\pi(x - y))$ , a fixed dilation. Hide the ball of radius  $R$ . The shell  $W_w$  has outer radius  $R + w$ .

**Lattice.** Use  $K_{ij} = \sin(\pi(i-j)/2) / (\pi(i-j))$ ,  $K_{ii} = 1/2$  on  $\mathbb{Z}$ . Hide  $2R$  consecutive sites. The shell consists of the next  $w$  sites on either side. Round widths to integers.

**Hard and soft edges.** For the ordinary  $(\beta = 2)$  Bessel kernel of fixed index  $\nu > -1$  use  $s = \sqrt{\xi} = 2\sqrt{x}$ , where  $\xi = 4x$  is the standard Bessel variable and  $x$  is from (S1) [10]. For the Airy kernel put  $s = 2(-x)^{3/2}/3$  for  $x < 0$  and include  $x \geq 0$  in the hidden region. Hide through  $s = R$  and observe  $R < s \leq R + w$ . Measure exterior lengths in  $s$ . In particular an interval  $(a, b]$  in  $\xi$  has length  $\sqrt{b} - \sqrt{a}$  for this budget.

## Theorem D1 Optimal observation at a fixed exponent

Let  $R \rightarrow \infty$  and  $w = R^\alpha$  with  $0 < \alpha < 1$ . Optimize over deterministic exterior observations of volume or length at most  $|W_w|$ . Then

$$\inf_W \mathcal{M} \sim (1 - \alpha) S, \qquad \sup_W p_{\text{hit}} \sim \frac{1}{\sqrt{2\pi(1 - \alpha)S}}, \qquad \sup_W \mathcal{I} = \frac{1}{2} \log_2 \frac{1}{1 - \alpha} + o(1). \quad (\text{D1})$$

The shell attains all three asymptotics. Its proof for the two edges appears on pages 25–26 and for the bulk and lattice on pages 31–32. Its linear prediction rule on page 19, with a linear taper and rounding for guesses, attains the first two. The variance  $S$  is asymptotic to  $c_d R^{d-1} \log R$  for the Fermi sphere,  $\pi^{-2} \log R$  on the lattice or for the sine kernel, and  $(2\pi^2)^{-1} \log R$  for either edge. The constant  $c_d$  is given on page 31.

**Example.** At  $\alpha = 3/4$  the minimum squared error approaches one quarter of the original variance. The chance of an exact hit is asymptotically twice the chance with no information. Both probabilities tend to zero. When  $R = 128$  in the lattice experiment the measured information is only about 0.597 bits. Convergence can be slow.

All unmarked logarithms are natural. The optimization in (D1) fixes the size of the region. It does not constrain the realized number of points in it.

<!-- page 19 -->

## 19 PREDICTION

## A bound that applies to every decision rule

Assume  $\mathbb{E}N < \infty$ . Let  $K_{AB} = \mathbf{1}_A K \mathbf{1}_B$  denote a block,  $K_A = K_{AA}$ , and  $U$  the complement of  $A \cup W$ . Define

$$\begin{aligned} B &= S - \|K_{AW}\|_{\mathrm{HS}}^2 \\ &= \operatorname{tr} \mathbf{1}_A (K - K^2) \mathbf{1}_A + \|K_{AU}\|_{\mathrm{HS}}^2 \ \geq 0, \\ S &= \operatorname{tr}(K_A - K_A^2). \end{aligned} \quad (\text{D2})$$

Here  $\|T\|_{\text{HS}}^2 = \text{tr}(TT^*)$ . For a projection,  $B$  is simply the integral of  $|K(x, y)|^2$  across  $A$  and the unseen exterior  $U$ . For a general contraction there is also a contribution from  $K - K^2$  even when  $U$  is empty.

**Theorem D2.** Let  $V = \text{Var}(N \mid Y)$ . For  $B > 0$  and  $0 < \delta < 1$ ,

$$\mathcal{M} = \mathbb{E}V \geq B, \quad \mathbb{P}\{V < (1 - \delta)^2 B\} \leq \frac{1}{2\delta^2 B}, \quad 1 - p_{\text{hit}} \geq \frac{B}{3 + 2B}. \quad (\text{D3})$$

The first and third inequalities hold also at $B = 0$.

## A matching construction

Use a bounded real weight  $f$  equal to one on  $A$  and zero on  $U$ . Require  $\int |f| K(x, x) dx < \infty$ , writing  $dx$  for the background measure. The observable predictor and its mean squared error are

$$\begin{aligned} g_f(Y) &= \int f(x) K(x, x)\, dx - \sum_{x \in Y} f(x), \\ \mathcal{E}(f) &= \operatorname{Var} \sum_x f(x) = \frac{1}{2} \iint |f(x) - f(y)|^2 |K(x, y)|^2\, dx\, dy + \operatorname{tr} f(K - K^2) f. \end{aligned} \quad (\text{D4})$$

The identity follows by expanding the one- and two-point intensities. In trace formulas a function denotes the multiplication operator. Rounding gives a failure probability at most $4\mathcal{E}(f)$. The infimum of (D4) is a quadratic minimization problem. For a finite set, solve the linear system of covariance normal equations. With an ordinary shell use $f = 1$ inside and decrease linearly from one to zero over width $w$ unless another taper is specified.

## Why a variance bound alone is insufficient

A large mean squared error could be caused by rare large mistakes. The lower-tail bound in (D3) controls how often the posterior itself can be sharply concentrated. This will allow a result for exact guessing and for information, including the leading constants.

<!-- page 20 -->

## 20 CONDITIONAL KERNELS

## A martingale with rank-one increments

First restrict to a finite kernel  $K$  on  $A \cup W$  and add an auxiliary copy of this space. The block matrix

$$P = \begin{pmatrix} K & \sqrt{K(I-K)} \\ \sqrt{K(I-K)} & I-K \end{pmatrix}$$

is an orthogonal projection. Restriction to the original space gives the same determinantal law.

Write  $G$  for the auxiliary copy,  $T = P_{AG}$ . Then  $\|T\|_{\text{HS}}^2 = B$ . In this argument  $K$  is the original *restriction*, so (D2) automatically incorporates any discarded points.

## A martingale of rank-one changes

Reveal the occupation of each site of W. If the current kernel has block form  p v∗ v D  , the next kernel on the remaining sites is

 $D - vv^*/p$  with probability  $p$ ,      $D + vv^*/(1 - p)$  with probability  $1 - p$ .

These are Schur complements from conditioning on presence or absence, by the determinantal inclusion probabilities. At  $p = 0, 1$  the only possible update leaves  $D$  unchanged. Compress throughout to the fixed space  $A \cup G$ , giving a matrix martingale  $Q_j$  with rank at most one for each increment. Put  $Q = Q_{\text{final}}$ ,  $T_Y = Q_{AG}$ . Then

$$V = \text{tr}(Q_A - Q_A^2) \geq \|T_Y\|_{\text{HS}}^2, \quad \mathbb{E}T_Y = T.$$

The inequality follows by  $Q^2 \leq Q$ . Jensen gives  $\mathbb{E}V \geq B$ .

For a fixed Hermitian  $F$ , write  $\Delta_j = Q_j - Q_{j-1}$ . Since  $\Delta_j$  has rank at most one,  $(\text{tr } F \Delta_j)^2 = \text{tr}(F \Delta_j F \Delta_j)$ . Martingale orthogonality now gives

$$\text{Var}(\text{tr } FQ) = \mathbb{E} \text{tr}(FQ FQ) - \text{tr}(FQ_0 FQ_0) \leq \text{tr } F^2.$$

Indeed  $\text{tr}(FQFQ) = \|Q^{1/2}FQ^{1/2}\|_{\text{HS}}^2$  for positive contractions. Take  $F = \frac{1}{2} \begin{pmatrix} 0 & T \\ T^* & 0 \end{pmatrix}$ . The real variable  $Z = \text{tr}(FQ)$  satisfies

$$\mathbb{E}Z = B, \quad \text{Var } Z \leq B/2, \quad Z^2 \leq BV. \quad (D5)$$

The middle assertion of (D3) follows by Chebyshev. Cauchy–Schwarz gives

$$B^2 \leq \mathbb{E} \frac{Z^2}{B+Z^2} \mathbb{E}(B+Z^2) \leq \mathbb{E} \frac{V}{1+V} (B^2 + 3B/2).$$

The conditional count is a sum of independent Bernoulli variables in distribution, by its determinant generating function [11]. Its characteristic function has modulus at most  $\exp(-2V\sin^2(t/2))$ . Bounding this by  $(1 + 2V\sin^2(t/2))^{-1}$  and integrating over a period gives maximal atom at most  $(1 + 2V)^{-1/2}$ . Hence conditional error is at least  $V/(2(1 + V))$ . Averaging proves (D3).

<!-- page 21 -->

## 21 CONTINUOUS OBSERVATIONS

## Why exact particle positions are covered

Conditional determinantal processes and their kernel martingales are studied in [12]. We give an approximation argument to justify (D3) for continuous records. We assume a standard Borel space with a sigma-finite background measure and a countable generating family, including the Euclidean and countable examples here. All posteriors are regular conditional laws.

## Approximation on a region of finite trace

First suppose  $D = AUW$  has finite expected count. The restricted kernel is trace class. Approximate it by  $K_n = P_n K_D P_n$  using finite-rank projections onto normalized indicators of disjoint finite-measure cells, each lying in  $A$  or  $W$ . Refine and exhaust so that  $P_n$  tends strongly to the identity on  $L^2(D)$ . Finite-rank approximation gives trace-norm convergence of  $K_n$ . Each process is an ordinary finite determinantal process on the cells followed by independently locating each selected point according to normalized background measure in its cell. This follows by expanding the intensity determinants, which vanish for repeated cells. Exact within-cell positions give no extra count information.

The configuration laws converge in total variation. Here are details of this step. The  $k$ th factorial moment measure divided by  $k!$  is the diagonal measure of the positive operator  $\wedge^k K_D$  on the antisymmetric subspace, embedded in the ordered tensor product. Its density is the intensity determinant divided by  $k!$ , by spectral expansion. Trace-norm convergence of each fixed exterior power follows from the tensor product expansion. Diagonal measures converge in variation since testing against a bounded multiplication operator costs at most its norm times the trace norm. The masses are bounded by  $M^k/k!$  with  $M = \sup_n \text{tr } K_n + \text{tr } K_D$ . To test a bounded function of a finite configuration, use inclusion-exclusion over subsets. Its coefficient on each  $k$ -subset is the alternating sum over sub-subsets, bounded by  $2^k$  times the original supremum norm. Since  $\sum_k 2^k M^k/k! < \infty$ , convergence is uniform over tests of norm at most one.

## Passage to the posterior law

Write  $\pi_n(Y)$  and  $\pi(Y)$  for the conditional count probabilities, taking arbitrary versions where needed. Under the true record distribution,

$$\mathbb{E} \| \pi_n(Y) - \pi(Y) \|_{\text{TV}} \leq 2 \| \mathcal{L}_n(N, Y) - \mathcal{L}(N, Y) \|_{\text{TV}}.$$

Insert the joint law using the true record marginal with kernel  $\pi_n$ , then use contraction for the record marginal. Conditional first and second moments converge in probability as well. Truncate the count first, then use the uniform exponential moments of the counts, from  $\mathbb{E}e^{sN} \leq \exp(M(e^s - 1))$  for  $s > 0$ . Markov bounds for conditional tails transfer between the record laws by total variation. Also  $\mathcal{M}_n \rightarrow \mathcal{M}$  by the fourth-moment bound under the approximating laws. In (D2),  $B_n \rightarrow B$  by trace-norm convergence. The open lower-tail event in (D3) passes by lower semicontinuity, and the guessing probability passes by total variation.

For unbounded observations exhaust W by increasing finite-trace pieces. Conditional probabilities and first two moments converge by the martingale convergence theorem. This gives (D3) by the same argument. Almost every posterior is a limit of Bernoulli sums in distribution and in first two moments, by taking a subsequence, also under this exhaustion.

<!-- page 22 -->

## 22 INFORMATION AND GUESSING

## Sharp bounds from a comparison of variances

For a count with variance  $v$  that is a sum of independent Bernoulli variables, write  $p_j$  for its masses and  $m$  for its mean. Let  $\phi$  denote the standard normal density and  $H$  Shannon entropy in bits.

Uniformly as  $v \rightarrow \infty$ ,

$$\sup_j |\sqrt{v} p_j - \phi((j - m)/\sqrt{v})| \rightarrow 0, \quad \mathbf{H}(p) = \frac{1}{2} \log_2(2\pi e v) + o(1). \quad (\text{D6})$$

Both conclusions hold also for the limits on page 21. For the local central limit result compare [13]. To check uniformity, at frequency  $t/\sqrt{v}$  the centered log characteristic function is  $-t^2/2 + O(|t|^3/\sqrt{v})$  for bounded  $t$ . This follows by Taylor expansion of each Bernoulli term, whose third absolute centered moment is at most its variance. On  $|t| \leq \pi\sqrt{v}$  the modulus bound of page 20 is at most  $e^{-2t^2/\pi^2}$ . Fourier inversion and dominated convergence prove the first claim. All these estimates pass to limits with matching moments.

For the entropy upper bound add an independent uniform variable on  $[-1/2, 1/2]$  and use the Gaussian entropy bound to get  $\mathsf{H}(p) \leq \frac{1}{2} \log_2(2\pi e(v + 1/12))$ . For the lower bound, subtract  $\frac{1}{2} \log_2 v$  and sum  $-p_j \log_2(\sqrt{v}p_j)$  first over  $|j - m| \leq M\sqrt{v}$ . These terms converge in sum to the corresponding Gaussian integral by (D6). The omitted terms are nonnegative for large  $v$  by the maximum bound on page 20. Send  $M$  to infinity.

## Theorem D3 A comparison principle

Suppose a sequence of observations has a common lower bound  $B \geq b_0 \rightarrow \infty$ . Uniformly over these observations,

$$p_{\text{hit}} \leq \frac{1 + o(1)}{\sqrt{2\pi b_0}}, \quad \mathcal{I} \leq \frac{1}{2} \log_2(S/b_0) + o(1). \quad (\text{D7})$$
If for one observation a rule has mean squared error at most (1+o(1))b0, it attains both bounds, the first after rounding. In the second conclusion the rule itself retains the same asymptotic information as the record if its output is kept unrounded.

**Proof.** Take  $\delta = b_0^{-1/8}$  in (D3). Except on an event of probability  $O(b_0^{-3/4})$ ,  $V \geq (1 - \delta)^2 b_0$ . Apply (D6) conditionally. The exceptional probability is  $o(1/\sqrt{b_0})$  and its product with  $\log b_0$  vanishes. This gives the upper success bound and a lower bound  $\frac{1}{2} \log_2(2\pi e b_0) + o(1)$  on conditional entropy.

Subtract from the unconditional entropy (D6).

If  $g$  attains the stated squared error,  $V/b_0 \rightarrow 1$  in probability by the lower-tail bound and  $\mathbb{E}V/b_0 \rightarrow 1$ . Orthogonality gives  $\mathbb{E}|g - \mathbb{E}[N \mid Y]|^2 = o(b_0)$ . Thus the conditional mass at the rounded guess times  $\sqrt{b_0}$  converges in probability to  $\phi(0)$  by (D6), giving the matching lower bound by nonnegativity. For the information retained by  $g$ , use the entropy upper bound conditionally on  $g$ , Jensen, and  $\mathbb{E} \text{Var}(N \mid g) \leq \mathbb{E}|N - g|^2$ . Data processing finishes the proof.

<!-- page 23 -->

## 23 COMPRESSION

## What one number retains

The comparison in Theorem D3 gives a compression result. To see its precision, suppose  $B \geq b_0$ ,  $\mathbb{E}(N - g)^2 \sim b_0 \rightarrow \infty$ , and  $b_0/S \rightarrow \rho \in [0, 1]$ . Then

$$\left( \frac{g - \mathbb{E}N}{\sqrt{S}}, \frac{N - g}{\sqrt{b_0}} \right) \implies (\sqrt{1 - \rho} Z_1, Z_2), \quad (D8)$$

where  $Z_1, Z_2$  are independent standard normals. The second coordinate has an asymptotically normal conditional distribution given the record, in probability. Indeed  $V/b_0 \rightarrow 1$  and the error of replacing the posterior mean by  $g$  is  $o_{\mathbb{P}}(\sqrt{b_0})$ . The Bernoulli characteristic function proof on page 22 gives the conditional limit. Multiply the conditional characteristic function by a bounded phase depending on  $g$  and average. Tightness of the first coordinate follows by the second moments. Since  $(N - \mathbb{E}N)/\sqrt{S}$  tends to a standard normal, division of characteristic functions identifies the first coordinate and independence.

**For an optimal shell,**  $\rho = 1 - \alpha$ . At  $\alpha = 3/4$ , the two terms in  $N - \mathbb{E}N$  contribute asymptotically 75% and 25% of its variance. The scalar  $g_f$  retains all but  $o(1)$  bits of the full position record's information *about the count*. Its evaluation uses the positions and a known deterministic centering integral. Rounding  $g_f$  also retains all but  $o(1)$  bits, since it changes the root mean squared error by at most 1/2 and Theorem D3 applies again.

## How much does a wider shell buy?

In the regime of Theorem D1 the formula can be inverted. For a fixed information target of  $k > 0$  bits, the shell exponent is  $\alpha = 1 - 4^{-k}$ . This is an exponent-level statement, insensitive to fixed multiplicative factors in the width.

| Limiting bits | Width exponent | Remaining variance | Hit-rate multiplier |
|---------------|----------------|--------------------|---------------------|
| 1/2           | 1/2            | 1/2                | √ 2                 |
| 1             | 3/4            | 1/4                | 2                   |
| 2             | 15/16          | 1/16               | 4                   |
| 3             | 63/64          | 1/64               | 8                   |

Each multiplier is relative to the best guess without observing the exterior. For fixed k the success probability still tends to zero. The fixed-exponent formula cannot simply be evaluated at an exponent tending to one.

## When the bound is not sharp

On four sites take a projection onto the two orthonormal columns of the matrix with rows  $(1, 1)/2$ ,  $(1, -1)/2$ ,  $(1, 0)/\sqrt{2}$ ,  $(0, 1)/\sqrt{2}$ . Observe the first two sites and predict the third. The fourth is invisible. The third and fourth have zero cross entry, so  $B = 0$ . With probability  $1/2$  exactly one observed site is occupied, leaving the third a fair coin. Otherwise its value is determined by the total count two. The optimal success is  $3/4$  and the information is half a bit. A vanishing  $B$  alone is insufficient.

<!-- page 24 -->

## 24 COMPARISON OF EXPERIMENTS

## One integer serves every bounded decision

Let  $\mu = \mathbb{E}N$ ,  $X = (N - \mu)/\sqrt{S}$  and  $\rho = 1 - \alpha$ . In Theorem D1, let  $J$  be the nearest integer to the linear taper prediction on the adjacent shell. Write  $Y_W$  for a competing observation, which can include the entire shell itself.

**Theorem D4.** For every allowed  $W$  there is a randomized map  $Q_W$  from integers to configurations on  $W$  such that

$$\sup_W \| \mathcal{L}(N, Y_W) - \mathcal{L}(N, Q_W(J)) \|_{\mathrm{TV}} = o(1). \quad (\text{D9})$$

The map uses $J$ and private randomness. It has no access to $N$. For every loss in [0, 1] depending on the count and the decision, a rule based on $J$ can therefore match or improve the risk from any allowed observation up to $o(1)$.

This comparison in the spirit of Blackwell [21] averages over the given count distribution. There is no uniform claim conditional on each possible count. Simulation preserves a joint law, without reconstructing the actual exterior. The same proof works in Theorem D3 when  $b_0/S \rightarrow \rho \in (0, 1)$  and a matching estimator exists.

## Proof Removing a common Gaussian error

For any competitor let  $m = \mathbb{E}[X \mid Y_W]$ ,  $v = V/S$ , and define

$$H = m + \sqrt{(v - \rho)_+} U, \quad D(h) = \text{Law}(\text{round}(\mu + \sqrt{S}(h + \sqrt{\rho} Z))),$$

where  $U, Z$  are independent standard normals independent of the process. By (D3),  $(\rho - v)_+ \rightarrow 0$  in probability. The expected total variation distance between the posterior count law given  $Y_W$  and the mixture  $\mathbb{E}[D(H) \mid Y_W]$  tends to zero. Indeed (D6) approximates a Bernoulli sum by a rounded normal of matching moments in total variation as  $V \rightarrow \infty$ . Sum its uniform local errors over a fixed number of standard deviations, then bound the two tails by Chebyshev. The mixture replaces  $v$  by  $\max(v, \rho)$ , a change of vanishing total variation in probability by continuity of normal densities at positive variances.

It follows that  $H + \sqrt{\rho} Z$  converges in distribution to a standard normal, since rounding changes the scaled variable by at most  $1/(2\sqrt{S})$ . Dividing characteristic functions gives  $H \Rightarrow \mathcal{N}(0, 1 - \rho)$ . For the shell, write  $h_* = (J - \mu)/\sqrt{S}$ . By pages 22–23,  $h_* \Rightarrow \mathcal{N}(0, 1 - \rho)$ ,  $v \rightarrow \rho$  and  $m - h_* \rightarrow 0$  in probability there. Thus the posterior given the shell, and by averaging also that given  $J$ , is within  $o(1)$  of  $D(h_*)$  in mean total variation.

Couple  $h_*$  and  $H$  by their quantiles, so  $h_* - H \rightarrow 0$  in probability. Given  $J$ , draw  $H$  from this coupling, then draw  $Y_W$  from its conditional law given  $H$  in the competitor construction. Replacing  $D(h_*)$  by  $D(H)$  costs  $o(1)$  in mean total variation by translation continuity. The mixture approximation proves (D9). All steps hold for every sequence of competitors, which gives uniformity. Applying the competing rule to the simulated record proves the risk claim.

<!-- page 25 -->

## 25 TWO EDGES

## The Bessel and Airy kernels in phase coordinates

Use the ordinary determinantal projections [5, 15, 16]. In the coordinate  $s = \sqrt{\xi} = 2\sqrt{x}$  the standard Bessel kernel, including the square roots of the Jacobians, is

$$K(s, t) = \sqrt{st} \int_0^1 J_\nu(rs) J_\nu(rt) r \, dr = \sqrt{st} \frac{J_\nu(s) t J'_\nu(t) - s J'_\nu(s) J_\nu(t)}{s^2 - t^2}.$$

A fixed change of spectral units does not affect the exponents. For the Airy kernel use

$$K_{\text{Ai}}(x, y) = \frac{\text{Ai}(x) \text{Ai}'(y) - \text{Ai}'(x) \text{Ai}(y)}{x - y}.$$

For  $x = -X < 0$ ,  $y = -Y < 0$  set  $s = 2X^{3/2}/3$  and  $t = 2Y^{3/2}/3$ . The transformed kernel is  $(XY)^{-1/4}K_{\text{Ai}}(-X, -Y)$ . The region  $x \geq 0$  remains in its ordinary coordinate. The head of either process, meaning  $s < 1$  together with that positive Airy region when present, has finite expected count.

## Estimates needed for both projections

For  $s \geq 1$ ,  $s \leq t \leq 2s$  and  $t - s \geq 1$  one has

$$K(s, t) = \frac{\sin(t - s)}{\pi(t - s)} + O(1/s). \quad (\text{D10})$$
For  $0 \leq t - s < 1$  the kernel is bounded. For  $t \geq 2s \geq 2$  one has

$$|K(s, t)| \leq C s^{-\eta} t^{\eta-1}, \quad \eta = 0 \text{ for Bessel,} \quad \eta = 1/3 \text{ for Airy.} \quad (D11)$$

Moreover the squared kernel integrated over the head at fixed large  $t$  is  $O(t^{2\eta-2})$ .

For Bessel, set  $\phi = \pi\nu/2 + \pi/4$ . The large-argument expansions [17] give the leading sum

$$\frac{\sin(t - s)}{\pi(t - s)} + \frac{\sin(t + s - 2\phi)}{\pi(t + s)}.$$
The remainder for  $t - s \geq 1$  is  $O(1/(s(t - s)))$ . For the head use  $J_\nu(s), sJ'_\nu(s) = O(s^\nu)$  at zero and  $\nu > -1$ . For Airy, put  $S_0 = s + \pi/4, T_0 = t + \pi/4$ . The leading terms from [17] give

$$\frac{Y^{-1/2} \cos S_0 \sin T_0 - X^{-1/2} \sin S_0 \cos T_0}{-(Y - X)}$$

with error  $O((X^{-1/2} + Y^{-1/2})/(s|Y - X|))$ . For comparable  $s, t$ , replace  $Y^{-1/2}$  by  $X^{-1/2}$  in the numerator and use  $dX/ds = X^{-1/2}$  to get (D10). For  $t \geq 2s$  this gives (D11). On the Airy head use boundedness on compact sets and exponential decay at positive infinity. Boundedness across the diagonal in both cases follows by the diagonal formulas or Cauchy–Schwarz for the projection and the same expansions on the diagonal.

<!-- page 26 -->

## 26 TWO EDGES

## What a second boundary would change

For either edge,  $A$  contains the head and  $1 \leq s \leq R$ . For  $0 \leq w \leq R$ ,  $B_w$  integrates  $|K|^2$  over  $s \in A$ ,  $t > R + w$ . The head contributes  $O(1)$ . The separated part with  $1 \leq s \leq R$ ,  $t \geq 2s$  costs at most

$$C \int_1^R s^{-2\eta} ds \int_R^\infty t^{2\eta-2} dt = O(1)$$

since  $\eta < 1/2$ . On the remaining part  $s \geq R/2$ . At fixed displacement  $z = t - s$  the permitted  $s$  have length  $(z - w)_+$  for  $0 < z < R/2$  on the comparable part. Larger comparable displacements cost  $O(1)$ . For  $1 \leq z < R/2$  the integrated error from squaring (D10) is bounded by  $C \int_1^{R/2} z(1/(Rz) + 1/R^2) dz$ .

Thus

$$B_w = \frac{1}{\pi^2} \int_1^{R/2} (z - w) + \frac{\sin^2 z}{z^2} dz + O(1) = \frac{1}{2\pi^2} \log \frac{R}{1+w} + O(1). \quad (\text{D12})$$

There is only one exposed boundary. The same integral accounts for one of the two ends of a bulk interval.

For  $t \geq R + w$  with  $w \geq 1$ , (D10)–(D11) give  $\int_A |K(s, t)|^2 ds \leq C/w$ . Indeed on comparable scales integrate  $C/(t - s)^2$ , and on separated scales the bound is  $C/t$ . Thus any other observation of length at most  $w$  can remove at most a further  $O(1)$ . For the linear taper of width  $w \leq R$ , a point  $t$  in the shell contributes  $O(1/w)$  in (D4) from all comparable points by the same calculation as (D17). The integral against separated points is  $O(1/t)$  by (D11) and the head estimate. Consequently  $\mathcal{E}(f) \leq B_w + O(1)$ , proving Theorem D1 at the two edges.

## A region of length proportional to R cannot suffice

Fix  $C_0 < \infty$  and allow any exterior observation of length at most  $C_0 R$ . Consider the rectangle  $R/2 \leq s \leq R$ ,  $MR \leq t \leq 2MR$ , with  $M > 4$  fixed. Under  $s = Ru$ ,  $t = Rv$ , the leading expressions on page 25 are  $R^{-1}$  times sums of oscillatory terms with smooth amplitudes. Integrating their squares and sending  $R$  to infinity replaces squared sines or cosines by  $1/2$  and kills mixed terms, by the Riemann–Lebesgue lemma.

For Bessel the resulting integral is bounded below by  $c/M$ , from the difference sine term alone. For Airy the squared term with  $X^{-1/2}$  gives a lower bound  $cM^{-1/3}$ , since  $RX^{-1/2}/(Y - X)$  is comparable to  $M^{-2/3}$  on this rectangle. The constants can be taken independent of  $M > 4$ . The error terms vanish for each fixed  $M$ . An observation removes at most  $CC_0M^{2\eta-2}$  by (D11) and the area it occupies. Taking  $M$  large first, then  $R$  large, shows  $\liminf B(W) > 0$ . Inequality (D3) rules out success tending to one.

<!-- page 27 -->

## 27 EXACT RECOVERY

# A sharp threshold in one dimension

**Theorem D5.** For the sine, lattice, Bessel and Airy processes of page 18, let  $p^*$  be the best chance of an exact guess over all deterministic exterior sets with at most the size of a shell of width  $w$ . As  $R \rightarrow \infty$ ,

$$p^* \rightarrow 0 \iff w/R \rightarrow 0, \quad p^* \rightarrow 1 \iff w/R \rightarrow \infty.$$

If  $w/R$  stays between two positive constants,  $p^*$  stays away from both zero and one. The adjacent shell gives the same classification.

For  $1 \leq w = o(R)$  the edge estimates above and the bulk estimates on pages 31–32 give  $B \geq c \log(R/(1+w)) - O(1)$  for any such set, with the relevant model constant. The same lower bound up to constants holds for smaller  $w$  by allowing width one. Use (D7). When  $w \geq c_0 R$  the adjacent linear taper over width  $\min(w, R)$  has bounded squared error by (D16)–(D18) or (D12). This gives a positive lower bound on the success of some rule. Indeed a fixed number of integers around that prediction captures at least half the mass by Chebyshev. The best conditional guess has probability at least the average over these integers. When  $w = O(R)$ , (D19) and its lattice or edge counterpart give  $B$  bounded away from zero. Use (D3). These statements apply on subsequences as well.

### A logarithmic taper when $w/R \rightarrow \infty$

Set  $L = R + w$ ,  $\ell = \log(L/R)$  and let  $f = 1$  through  $R$ ,  $f = 0$  past  $L$ , and  $f(s) = \log(L/s)/\ell$  in between, where  $s$  is absolute distance from the origin in the sine model. Then

$$\mathcal{E}(f) \leq C/\ell, \quad \ell \geq 1. \quad (\text{D13})$$

For the two edges take  $t \geq s \geq 1$  and put  $s = e^u$ ,  $t = e^{u+v}$ . By (D10)–(D11) the transformed squared kernel, including both Jacobians, is bounded by  $C/v^2$  for  $0 < v \leq 1$  and  $Ce^{-(1-2\eta)v}$  beyond one. For the sine kernel the same bound holds with  $\eta = 0$  on each pair of rays, using  $|x - y| \geq |s - t|$ . The head costs  $O(R^{2\eta-1}/\ell^2)$  by integrating  $t^{2\eta-2} \log^2(t/R)/\ell^2$  from  $R$  upward. Extend  $g(u) = f(e^u)$  to be one on the left. Then

$$\int_{\mathbb{R}} |g(u+v) - g(u)|^2 du \leq v^2 \int |g'|^2 = v^2/\ell.$$

Integration proves (D13). On the lattice center the interval at its midpoint and use the same values at half-integer distances. For site pairs at distance at least two compare directly to the continuous integral with envelope  $C/|x - y|^2$ , since distances across the two unit cells differ from the site distance by at most one. On disjoint unit cells the continuous values differ from their center values by at most  $C/(\ell|i|)$  on transition cells with radius  $|i| \geq R - 1$ , and zero elsewhere. Squared errors sum to  $O(1/(R\ell^2))$  after weighting by the summable squared kernel. Neighboring pairs cost the same order by the derivative bound. The continuous calculation gives (D13). Rounding and the subsequence observations above finish the proof.

<!-- page 28 -->

## 28 TWO BINARY DECISIONS

## Five in six, or a coin toss?

Consider two games played with exactly the same observations. In the first, predict whether  $N > \mu$ . In the second, predict whether  $N$  is even. Let  $p_>$  and  $p_{\text{even}}$  denote the best respective probabilities of success, optimizing over all observation sets and all rules from Theorem D1.

**Corollary.** For each fixed  $0 < \alpha < 1$ ,

$$p_> \rightarrow \frac{1}{2} + \frac{\arcsin \sqrt{\alpha}}{\pi}, \quad p_{\text{even}} \rightarrow \frac{1}{2}. \quad (\text{D14})$$

At  $\alpha = 3/4$  the first limit is  $5/6$ . Both games have limiting success  $1/2$  without observation. Even with observation, the best chance of naming the exact count tends to zero.

## Why the two answers differ

By (D9) it suffices to use  $J$ . Under  $D(h_*)$  the conditional chance of an above-average count is  $\Phi(h_*/\sqrt{\rho}) + O(S^{-1/2})$  uniformly, with  $\Phi$  the standard normal distribution function. Predicting yes when  $J > \mu$  is asymptotically optimal. In (D8) the standardized prediction and the standardized count have limiting correlation  $\sqrt{\alpha}$ . The two signs agree with probability  $1 - \arccos(\sqrt{\alpha})/\pi$ . Indeed represent them by projections of a rotationally symmetric standard Gaussian in the plane onto two axes separated by that angle. The two sectors of disagreement have total angle twice the separation. For parity, the conditional bias in favor of either answer is bounded by  $\frac{1}{2}e^{-2V}$  by the characteristic function at  $\pi$  on page 20. Its expectation vanishes uniformly by (D3). More generally  $N$  modulo any fixed integer  $q \geq 2$  becomes conditionally uniform in mean total variation. Use  $\exp(-2V \sin^2(\pi k/q))$  at frequencies  $1 \leq k < q$  and invert the finite transform. The unconditional claims follow from (D6) and the corresponding Fourier bound with  $S$ .

## A finite check on the same six lattice intervals

Each entry is the chance of the best answer. The second column uses only the prior. The last two use every observed occupation and the conditional distribution on page 35.

| R     | Above mean, prior only | Above mean, shell | Parity, shell |
|-------|------------------------|-------------------|---------------|
| 4     | 0.7964                 | 0.8413            | 0.6776        |
| 8     | 0.7763                 | 0.8374            | 0.6625        |
| 16    | 0.7597                 | 0.8230            | 0.6488        |
| 32    | 0.7457                 | 0.8280            | 0.6318        |
| 64    | 0.7337                 | 0.8258            | 0.6276        |
| 128   | 0.7233                 | 0.8240            | 0.6165        |
| Limit | 1/2                    | 5/6               | 1/2           |

Here  $\mu = R$ . A tie belongs to  $N \leq R$ , so the prior answer already has an appreciable advantage at these sizes. The last four shell rows use the samples of page 35. Estimated standard errors are below 0.0048 for the threshold and 0.0022 for parity. The limit row comes from (D14).

<!-- page 29 -->

## 29 COMMUNICATION

## What one binary message can convey

The information in a record and the number of bits needed to transmit a useful prediction are different quantities. Suppose the observer may inspect any allowed  $W$  in Theorem D1 and send one of  $M$  messages. A second person estimates  $N$  from that message. Let  $\mathcal{M}_M$  be the smallest achievable mean squared error, with  $M$  fixed as  $R$  grows.

For a standard normal Z define the classical squared quantization error

$$d_M = \inf_{a_1, \dots, a_M \in \mathbb{R}} \mathbb{E} \min_{j \leq M} |Z - a_j|^2.$$

Theorem D6. In the setting of Theorem D1,

$$\frac{\mathcal{M}_M}{S} \longrightarrow 1 - \alpha + \alpha\, d_M, \qquad \frac{\mathcal{M}_2}{S} \longrightarrow 1 - \frac{2\alpha}{\pi}. \quad (\text{D15})$$

At  $\alpha = 3/4$ , the full record removes 75% of the original squared error. With a single binary message the greatest possible reduction tends to  $3/(2\pi)$ , about 47.75%. Sending the sign of  $J - \mu$  attains this second limit.

## Proof The optimal message for squared error

Use the variable  $H$  from page 24 for a competing record. For any message  $C$  derived from the record with independent randomization,  $\mathbb{E}[X \mid C] = \mathbb{E}[H \mid C]$ . Thus the fraction of original error removed by the optimal receiver is

$$\text{Var}(\mathbb{E}[H \mid C]) \leq \mathbb{E}H^2 - e_M(H)^2, \quad e_M(H) = \inf_{a_1, \dots, a_M} \left\| \min_j |H - a_j| \right\|_2.$$

This follows by using the  $M$  conditional means as reproduction values. Now  $\mathbb{E}H^2 = 1 - \rho + \mathbb{E}(\rho - v)_+ \rightarrow \alpha$  by total variance and (D3). Together with the Gaussian limit, this gives convergence in mean square under the quantile coupling. Indeed the coupled variables converge almost surely and their squares are uniformly integrable by convergence of second moments. The distance to a fixed set is 1-Lipschitz, so  $|e_M(H) - e_M(H')| \leq \|H - H'\|_2$  under any coupling. This proves the lower bound in (D15).

On the shell use the nearest of  $M$  fixed reproduction values for  $h_*$ , rescaled back to count units. Equation (D8) gives limiting normalized risk  $\rho$  plus the squared quantization error for  $\mathcal{N}(0, \alpha)$ . Ties have zero limiting probability for distinct values, and  $X^2$  is uniformly integrable by the count limit with matching second moments. Take the infimum.

For two values the nearest rule is a threshold. At threshold  $t$  for a standard normal, the two conditional means explain variance  $\phi(t)^2/(\Phi(t)\Phi(-t))$ . The reciprocal equals

$$\left( \int_0^\infty e^{tu-u^2/2} du \right) \left( \int_0^\infty e^{-tu-u^2/2} du \right) \geq \pi/2$$

by Cauchy–Schwarz with equality at zero. Hence  $d_2 = 1 - 2/\pi$ . The receiver uses  $\mu \pm \sqrt{2\alpha S/\pi}$  according to the transmitted sign, assigning equality either way.

<!-- page 30 -->

<span id="page-29-0"></span>

## 30 TRANSFER

## Which conclusions survive a change of law?

We can now combine the two parts of the argument. Let  $P$  be any specified hard-edge law from page 2 with  $\beta = 2$ . Choose an integer  $m \geq 0$  such that  $\nu = h + 2m > -1$  and write  $P_* = \mathcal{B}_{2,\nu}$ . For both laws use phase coordinate  $s = 2\sqrt{x}$ , hide  $s \leq R$  and take an observation  $Y_W$  on a deterministic  $W \subset (R, \infty)$ . Write  $N, N_*$  for the respective counts through  $L = R^2/4$ .

Theorem E Transfer of bounded decisions. Uniformly over all such W,

sup ∥LP (N, YW ) − LP∗ (N∗ + m, YW )∥TV = o(1). (T)

Thus a perturbed law inherits the three regimes of Theorem D5. For fixed  $0 < \alpha < 1$ , a shell of width  $R^\alpha$  and its rounded reference prediction plus  $m$  have the comparison property of Theorem D4 under  $P$ .

## Proof

In (S3) the common target is  $N + h/2$  under  $P$  and  $N_* + h/2 + m$  under  $P_*$ . Subtract  $h/2$  and restrict the record to  $W$ . The common upper bound is the total variation distance at the full exterior, independent of the restriction. This proves (T).

Under a fixed  $[0, 1]$  loss, any rule changes its risk by at most the distance in (T) after translating the target. This remains true for an optimizing sequence of sets and rules, which proves the threshold assertion. For the comparison define  $J_*$  by applying (D4) with kernel  $P_*$  to the shell record and rounding. From  $J_* + m$  subtract  $m$  and run the simulator of page 24 for  $P_*$ . Apply (T) first to the shell, then to the competing set. By contraction the two additional errors sum to  $o(1)$ . No determinantal representation of  $P$  is needed.

## The precise scope of the transfer

For the event  $N > m + \mathbb{E}_* N_*$  the same limiting optimum as in (D14) follows. For parity, flip the reference answer if  $m$  is odd. The exact count probability still vanishes for a sublinear width. The threshold in the first event is explicitly the shifted reference mean. Substituting  $\mathbb{E}_P N$  would require moment control.

Total variation alone supplies an additive o(1) for bounded risks. The leading relative hit rate, unbounded squared loss and entropy on a growing alphabet need stronger estimates. We make no claim here that their sharp constants transfer.

A one-sided information consequence

Nevertheless, in a shell of width  $R^\alpha$ ,

$$\liminf_{R \rightarrow \infty} I_P(N; Y_{\text{shell}}) \geq -\frac{1}{2} \log_2(1 - \alpha).$$

Indeed, center  $N - m$  and  $J_*$  at  $\mathbb{E}_*N_*$  and scale both by  $\sqrt{\text{Var}_*N_*}$ . Under the reference law the corresponding pair converges by (D8) to a Gaussian pair of correlation  $\sqrt{\alpha}$ . Rounding costs  $o(1)$  on that scale. By (T) the same weak limit holds under  $P$ . For each fixed finite interval partition of both axes, the cell probabilities and discrete mutual information converge. Data processing bounds these from above by the full information. Refining generating partitions gives the Gaussian information by the partition formula for relative entropy. This proves the lower bound.

**Coordinates.** In the original variable the shell ends at  $L(1 + w/R)^2$ . Thus  $w/R \rightarrow \infty$  is equivalent to the ratio of outer and inner endpoints tending to infinity. Theorem C gives almost-sure recovery for power ratios. Theorem E locates the threshold in probability.

<!-- page 31 -->

<span id="page-30-0"></span>

## 31 BULK MODELS

## Why dimension cancels from the information

For the Fermi sphere [14] take  $A = \{|x| \leq R\}$  and use

$$K(x, y) = k(x - y) = (2\pi)^{-d} \int_{|\xi| < 1} e^{i\xi \cdot (x-y)} d\xi, \quad k(r) = (2\pi)^{-d/2} r^{-d/2} J_{d/2}(r), \quad r = |x - y|.$$

Write  $v_j$  for the volume of the unit  $j$ -ball with  $v_0 = 1$ , and  $\omega_{d-1}$  for the surface area of the unit sphere. By the fixed-order Bessel expansion [17],

$$|k(r)|^2 \leq C_d(1+r)^{-d-1}, \quad |k(r)|^2 = \frac{1 + \cos(2r - \varphi_d)}{\pi(2\pi)d^d r^{d+1}} + O_d(r^{-d-2}) \quad (r \geq 1)$$

for a constant phase. For the shell of width  $w \geq 0$ , (D2) gives

$$B_w = \omega_{d-1} \int_0^\infty |k(r)|^2 r^{d-1} D_w(r) dr, \quad D_w(r) = |\{x \in A : |x + re_1| > R + w\}|.$$

For  $r \leq w$ ,  $D_w = 0$ . For  $w \leq r \leq R$ ,

$$D_w(r) = v_{d-1}R^{d-1}r + O_d(R^{d-2}r^2 + R^{d-1}w).$$

For  $w = 0$  slice the ball perpendicular to the displacement. The lost length is the lesser of  $r$  and the chord length. The boundary layer of chords shorter than  $r$  has cross-sectional measure  $O_d(R^{d-2}r)$  or is empty in dimension one. Increasing the second radius costs at most the volume of its added shell.

For  $r > R$  use  $D_w \leq v_d R^d$ . That part contributes  $O_d(R^{d-1})$ , as does  $r < 1$  using  $D_w \leq D_0$ . On the remaining range the two geometric errors integrate to  $O_d(R^{d-1})$  and the cosine integral against  $dr/r$  stays bounded by integration by parts. Uniformly for  $0 \leq w \leq R$ ,

$$B_w = c_d R^{d-1} \log\left(\frac{R}{1+w}\right) + O_d(R^{d-1}), \quad c_d = \frac{\omega_{d-1} v_{d-1}}{\pi(2\pi)^d}. \quad (\text{D16})$$

The prior variance is  $B_0$ . For the sine process of density one the fixed change of length units replaces the oscillation frequency and leaves  $c_1 = 1/\pi^2$  unchanged.

Why scattered observations cannot improve the leading term

For  $1 \leq w \leq R$ , at any exterior location  $y$  beyond the shell,

$$\int_A |K(x, y)|^2 dx \leq C_d/w$$

by radial integration of the envelope. A deterministic observation set of volume at most  $|W_w| \leq C_d R^{d-1} w$  can thus remove at most  $O_d(R^{d-1})$  additional mass beyond the shell. It follows that  $B(W) \geq B_w - O_d(R^{d-1})$ , uniformly even for disconnected sets.

<!-- page 32 -->

### 32 BULK MODELS

## An explicit rule and a dimensional obstruction

For the shell  $1 \leq w \leq R$  take  $f = 1$  on  $A$  and  $f(x) = (1 - (|x| - R)/w)_+$  outside. In (D4) the cost of pairs between  $A$  and the unseen region is exactly  $B_w$ . Every other nonzero contribution involves at least one point in the shell. The additional cost is at most

$$|W_w| \int_{\mathbb{R}^d} C_d (1 + |z|)^{-d-1} \min(1, |z|^2/w^2) dz \leq C'_d R^{d-1}. \quad (D17)$$

Split the radial integral at  $w$  to obtain the factor  $1/w$ . Equations (D16)–(D17) imply Theorem D1 for the bulk models by page 22, since  $B_w \sim (1 - \alpha)S$  and  $S/R^{d-1} \rightarrow \infty$ .

### The lattice version

The half-filled lattice kernel is the Fourier projection on  $[-\pi/2, \pi/2]$  with representation measure  $d\xi/(2\pi)$ . For  $2R$  hidden sites and  $w$  observed sites on each side,

$$B_w = \frac{2}{\pi^2} \sum_{j > w} \frac{\sin^2(\pi j/2)}{j^2} \min(j - w, 2R) = \frac{1}{\pi^2} \log \frac{R}{1 + w} + O(1), \quad 0 \leq w \leq R. \quad (D18)$$

Count pairs at displacement  $j$  in each direction. The odd harmonic sum has half the leading logarithm and the term involving  $w/j^2$  is bounded. The same exterior and taper estimates follow by summing  $C/(1 + j^2)$  instead of integrating. This proves (D1) on the lattice.

### A much larger necessary budget in higher dimensions

Let  $L \geq R$  and allow any predetermined exterior set of volume at most  $L^d$ . For  $R$  large, the following bound holds with a constant depending only on the dimension.

$$B(W) \geq c R^d/L. \quad (D19)$$

Indeed consider the unseen contribution before observing  $W$ , at locations with  $ML \leq |y| \leq 2ML$ , for a large fixed  $M$ . For every  $x \in A$  this annulus contains all  $y$  with  $ML + R \leq |y - x| \leq 2ML - R$ . Its squared kernel integral is at least  $c'_d/(ML)$  by the radial asymptotic, since the oscillatory contribution is  $O_d((ML)^{-2})$ . For that  $x$  the observation can remove at most  $C_d L^d/(ML)^{d+1}$ . Choose  $M$  large and integrate in  $x$ .

**Consequence.** In dimensions  $d \geq 2$ , if the observation volume is  $o(R^{d^2})$ , even the best hit probability tends to zero. Use  $L = \max(R, |W|^{1/d})$  and (D7). In three dimensions the necessary scale is at least of order  $R^9$  for a chance bounded away from zero. This is a lower bound on required volume. Sufficiency at that scale is open in this argument.

The corresponding one-dimensional bound on the lattice follows by counting odd displacements in an interval of length comparable to  $ML$  and subtracting at most  $L$  terms of size  $O((ML)^{-2})$  per hidden site.

<!-- page 33 -->

## 33 THERMAL SMOOTHING

## How temperature can prevent recovery

Consider the one-dimensional translation-invariant kernel with Fourier multiplier

$$p_{\tau}(\xi) = \frac{1}{1 + \exp((|\xi| - 1/2)/\tau)}, \quad k_{\tau}(s) = \int_{\mathbb{R}} p_{\tau}(\xi) e^{2\pi i s \xi} d\xi.$$

Here  $0 < \tau \leq 1$  may vary with  $R$ . At  $\tau = 0$  take the unit-density sine projection. This particular Fermi–Dirac model uses linear dispersion. For background on finite-temperature kernels see [18]. Hide  $[-R, R]$  and allow a budget of  $2w$  in exterior length.

**Theorem D7.** The optimal probability of an exact guess tends to one precisely when  $w/R \rightarrow \infty$  and  $R\tau \rightarrow 0$ . If  $R\tau \rightarrow \infty$ , the probability tends to zero even with the entire exterior. If  $R\tau/\log R \rightarrow \infty$ , the information from that entire exterior tends to zero in bits.

By direct integration the first term of (D2) is

$$D = 2R \int p_\tau(1 - p_\tau) d\xi = \frac{4R\tau}{1 + e^{-1/(2\tau)}}.$$

Thus  $B \geq D$ , which gives the temperature necessity and the zero-success conclusion by (D3) and (D7). Uniformly  $|k_\tau(s)| \leq C/(1+|s|)$  by bounded variation, and  $\|k_\tau - k_0\|_\infty \leq C\tau$  by the multiplier  $L^1$  difference. If  $R\tau \rightarrow 0$  the annulus argument of (D19) applies on a fixed large multiple of  $R$ , with  $o(1)$  integrated error. This forces  $w/R \rightarrow \infty$ . Conversely use the logarithmic taper up to  $L = \min(R + w, \sqrt{R/\tau})$  with the second term interpreted as infinity at zero. Under both conditions  $L/R \rightarrow \infty$  and its cost is  $O(1/\log(L/R) + \tau L) = o(1)$  by (D4). Finally  $S \leq D + C \log(2 + R)$  by the uniform kernel envelope. When  $D/\log R \rightarrow \infty$ , (D7) with  $b_0 = D$  proves the information claim.

## A continuous change in the information law

Suppose  $\tau = \lambda \log R/R$  for fixed  $\lambda \geq 0$  and  $w = R^\alpha$ ,  $0 < \alpha < 1$ . Write  $c = 1/\pi^2$ . Then the optimal information tends to

$$\frac{1}{2} \log_2 \frac{c+4\lambda}{c(1-\alpha)+4\lambda}. \quad (\text{D20})$$
Indeed truncate the displacement integral for the cross term at  $r_* = R/\log^2 R$ . Up to this distance replacing  $k_\tau$  by  $k_0$  costs at most  $C\tau \int_0^{r_*} r/(1+r) dr = o(1)$ . The omitted part is  $O(\log \log R)$  for either kernel by the envelope and the crossing length bound  $2 \min(r, 2R)$ . Thus (D16) still gives the leading cross term at  $w$  and at zero. Add  $D$ . The arbitrary-set comparison costs  $O(1)$  as before. The linear taper adds  $O(1 + \tau w)$  beyond  $B_w$ . Apply (D7) and its matching construction. The same argument gives the respective leading mean squared error and hit probability by taking  $b_0 \sim [c(1 - \alpha) + 4\lambda] \log R$ .

<!-- page 34 -->

## 34 FINITE CHECK 1

## A test of the shifted count

We compared two ordinary Laguerre models at  $\beta = 2$  with  $a = 0$  and  $a = 2$ . For each index we generated 512 independent bidiagonal matrices of size 8,192 using page 9. Each spectrum was used at four cutoffs. The rule saw the points in  $(L, L^2]$  and the value of  $L$ , without the index or any ranks. We used  $p = 1.25$ ,  $q = 1.6$  and polynomial degree five in (S21).

## One estimator for both models

Evaluate (S21) at  $h = 0$  in both experiments and call the result  $U$ . The target is  $\mathbf{Q}_L = N(L) + a/2$ . A decoder given the label can subtract  $a/2$  after rounding. A decoder without the label can instead flip a fair coin to choose between  $\text{round}(U)$  and  $\text{round}(U) - 1$ . The last column averages this coin exactly on the simulated spectra, with the two models equally weighted.

| L   | Hits at a = 0 | Hits at a = 2 | Combined hits | RMSE of U | Fair choice |
|-----|---------------|---------------|---------------|-----------|-------------|
| 16  | 459/512       | 459/512       | 918/1024      | 0.3032    | 47.66%      |
| 32  | 463/512       | 469/512       | 932/1024      | 0.2957    | 48.05%      |
| 64  | 456/512       | 478/512       | 934/1024      | 0.2948    | 48.29%      |
| 128 | 455/512       | 478/512       | 933/1024      | 0.2929    | 48.29%      |

At L = 128 the same calculation estimated the shifted count correctly in 933/1024 cases, or 91.1%. Averaging the fair choice gave 48.3% success on the raw count. These numbers describe two explicit procedures on finite matrices. The experiment does not optimize over unlabeled rules or certify the asymptotic upper bound.

At this cutoff the mean raw counts were 7.201 and 6.295. After adding the prescribed shifts, the means were 7.201 and 7.295. The comparison in (S3) concerns the joint distributions with the exterior. Agreement of means alone could never establish it.

## A second check at a nonclassical interaction strength

For  $\beta = 3$ ,  $a = 1$  we used the known label in 128 independent matrices of the same size. The rounded band rule hit 126, 122, 120, 116 times at  $L = 16, 32, 64, 128$ . A fixed estimate  $2\sqrt{L}/\pi + \mu_{\beta,a}$  rounded to the nearest integer hit 118, 109, 62, 78 times. The band hit rate decreases across these cutoffs. The theorem takes the infinite-matrix limit first.

## Uncertainty

At a fixed radius the 1,024 observations are independent within and across the two groups. For the combined success rate and the averaged coin score, the standard deviation of the sample mean is at most  $1/(2\sqrt{1024})$ , or 1.57 percentage points. The four rows reuse the same draws. Reproduction details are on page 45.

<!-- page 35 -->

### 35 FINITE CHECK 2

## Reconstructing a conditional count law

We use the infinite half-filled lattice on page 18, restricted to the hidden and visible sites. Sites beyond those recorded are integrated out exactly by kernel restriction. At each integer  $R$  the visible width is  $w = \text{round}(R^{3/4})$  on each side. All entropies here use base two.

### Calculating the full conditional distribution

In each run, update the compressed kernel site by site as on page 20. For a given visible word  $Y$ , let  $p_j$  be the eigenvalues of the final kernel on the  $2R$  hidden sites. The coefficient of  $z^m$  in

$$\prod_{j=1}^{2R} (1 - p_j + p_j z)$$

gives the conditional probability of count  $m$ . This yields its entropy, variance, maximal probability and the probability at any proposed integer. Thus each sampled observation scores every possible hidden count without drawing a hidden realization.

For comparison let  $\eta$  be the vector of visible occupations,  $C$  its covariance matrix and  $v = \text{Cov}(\eta, N)$ . The optimal affine predictor is

$$g = R + v^\top C^{-1} \left( \eta - \frac{1}{2} \mathbf{1} \right).$$

Its mean squared error is  $S - v^\top C^{-1} v$ . The covariance on distinct sites is  $-|K_{ij}|^2$  and the single-site variance is  $1/4$ . Here  $C$  is invertible because each finite compression of the kernel and its complement is positive definite, by the Fourier representation and uniqueness of trigonometric polynomials. All finite words then have positive probability. We compare the rounded prediction with the conditional mode, which maximizes the chance of a hit.

### Information and exact guessing

| $R$ | Visible sites | Bits   | Best hit | Linear hit | Method    |
|-----|---------------|--------|----------|------------|-----------|
| 4   | 6             | 0.3882 | 0.67454  | 0.67454    | all words |
| 8   | 10            | 0.4426 | 0.65814  | 0.65814    | all words |
| 16  | 16            | 0.4837 | 0.64296  | 0.64290    | sampled   |
| 32  | 26            | 0.5192 | 0.62399  | 0.62397    | sampled   |
| 64  | 46            | 0.5673 | 0.61889  | 0.61888    | sampled   |
| 128 | 76            | 0.5968 | 0.60582  | 0.60579    | sampled   |

For the first two rows we sum the probabilities of every word, using floating-point arithmetic. Each other row uses 1,024 independent visible words. Estimated sampling standard errors are below 0.0009 bits for information and 0.0024 for each hit probability. The two hit measurements use the same words. Rounded figures can coincide even if the predictors differ.

### Checks on the calculation

For nine small kernels we also obtained the joint mass of every binary word  $\omega$  by inclusion-exclusion as  $(-1)^{\#\{i: \omega_i=0\}} \det(K - \text{diag}(1 - \omega))$ . Summing by visible word and hidden count agreed with sequential conditioning within the code tolerances. The example on page 23 gave exactly the expected values to numerical precision. For  $R = 128$ , mean posterior variance was estimated at 0.34616 with standard error 0.00022. The analytic lower bound was 0.20731 and the best affine error was 0.34632. The finite gap is substantial. The limits in (D1) rely on the proof.

<!-- page 36 -->

<span id="page-35-0"></span>

## The conditional law within each chamber

This appendix derives the class of fixed-site laws used on pages 12–13. Here the last site is  $P$  and  $r$  counts bounded chambers. Fix  $\beta > 0$ ,  $b = \beta/2$ ,  $0 = p_0 < \cdots < p_r = P$ , and exponents  $\alpha_j > -1$ . Allow  $r = 0$ , so  $P = 0$ . Write

$$W(x) = \prod_{j=0}^r |x - p_j|^{\alpha_j}, \quad \mathcal{W}(X) = \prod_{x \in X} W(x) \prod_{x < x' \text{ in } X} (x' - x)^\beta$$

for a finite set of distinct moving particles off the sites. All densities use ordered Lebesgue coordinates. Assume a simple configuration with no points at the marked sites and  $\sum_x (1+x)^{-1} < \infty$  almost surely. Number the particles in each bounded chamber  $(p_{j-1}, p_j)$ , with counts  $\mathbf{k} = (k_1, \dots, k_r)$ . Write  $z = (z_i)_{i \leq K}$  for all these positions in order,  $K = \sum k_j$ . Write  $P + u_i$  for the remaining points,  $0 < u_1 < u_2 < \dots$ , possibly finite in number.

## The conditional rule (G)

For every  $R > 0$ , condition on  $\mathbf{k}$ , the count  $n$  of  $u_i < R$ , and the tail  $y$  of all  $u_i \geq R$ . The joint law of  $z, u_1, \dots, u_n$  has density proportional to

$$\mathcal{W}(X) \prod_{y_j \in y} \prod_{x \in X} \left(1 - \frac{x - P}{y_j}\right)^\beta, \quad X = \{z_i\}_{i \leq K} \cup \{P + u_i\}_{i \leq n}. \quad (\text{G})$$

Here  $z$  ranges over its assigned chambers and  $0 < u_1 < \cdots < u_n < R$ . Far products converge by reciprocal summability. The integral is finite and positive since all exponents exceed  $-1$  and all gaps in a bounded window are bounded above. Factoring the density at a smaller cutoff proves consistency. A countable unbounded sequence of cutoffs suffices. In particular any fixed location is almost surely unoccupied.

## Proposition G1

Put  $N(L) = \#\{i : u_i \leq L\}$  and  $\theta = \sum_{j=0}^r \alpha_j + \beta K$ . Under (G) the scale  $d$  exists almost surely as a finite limit

$$d = \lim_{L \rightarrow \infty} \frac{\pi N(L)}{2\sqrt{L}}. \quad (\text{G1})$$
For fixed  $\mathbf{k}$  and  $d > 0$  there is exactly one law  $\Pi_{\mathbf{k},d}^{\boldsymbol{\alpha}}$ . At  $d = 0$  the last count  $l$  is finite. The allowed values are  $l = 0$  and those  $l \geq 1$  with

$$\theta + \beta(l-1) < -1. \quad (\text{G2})$$

For each such $l$ the unique law has density proportional to $\mathcal{W}(X)$ on its full chamber. All solutions are mixtures of these laws.

The parameters are recoverable from the configuration. Conditioning on  $\mathbf{k}$  preserves (G), so we work at fixed  $\mathbf{k}$ . Constants may depend on the fixed sites, exponents,  $\beta$  and  $\mathbf{k}$ , and on  $d$  where fixed. For  $r = 0, d = 1$  the law is the Bessel process in the normalization of [2] with  $a = (1 + \alpha_0)/b - 1$ .

<!-- page 37 -->

## Deriving a scale from the conditional law

Keep z fixed when differentiating right particles. For t > 0 define

$$S_t = \sum_i \frac{1}{u_i + t}, \quad Q_t = \sum_i \frac{1}{(u_i + t)^2}, \quad v_t(u) = \frac{u}{u + t}, \quad D_v = \sum_i v(u_i) \partial_{u_i}, \quad D_t = D_{v_t}.$$

The part of the force due to the marked sites and bounded chambers, multiplied by u, is

$$H_z(u) = \alpha_r + \sum_{j < r} \alpha_j \frac{u}{u + P - p_j} + \beta \sum_{i \leq K} \frac{u}{u + P - z_i}.$$

Crucially  $|H_z| + u|H'_z| \leq C$  uniformly even when  $z_K$  approaches  $P$ . Set

$$A_t = btS_t^2 + (1 - b)tQ_t + \sum_i \frac{H_z(u_i)}{u_i + t}. \quad |A_t - btS_t^2| \leq CS_t. \quad (\text{G3})$$

## Subtract two fields before removing the cutoff

Let  $h = h_M(S_1)$ , with  $h_M$  a smooth nonincreasing cutoff equal to one up to  $M$  and zero from  $2M$  onward,  $M \geq 1$ . For  $1 \leq s \leq t$  put  $w = v_t - v_s$ . Then

$$\mathbb{E}[(A_t - A_s)F + D_w F] = 0, \quad F = h \text{ or } (A_t - A_s)h. \quad (\text{G4})$$

Indeed for a smooth compact field v with v(0) = 0, integration by parts under (G), conditioning also on z, gives coefficient

$$(1-b) \sum_i v'(u_i) + b \sum_{i,j} \frac{v(u_i) - v(u_j)}{u_i - u_j} + \sum_i H_z(u_i) \frac{v(u_i)}{u_i}. \quad (\text{G5})$$

The diagonal is  $v'$ . The boundary term at zero is  $O(u^{1+\alpha_r})$  for other positions fixed, and the collision flux vanishes by  $\beta > 0$ . Pair terms before unconditioning. One can first exclude gaps below  $\epsilon$  and the wall strip  $u < \epsilon$ . At gap  $\epsilon$  the normal field is  $O(\epsilon)$ , and the two wall factors there integrate as  $\int_{\epsilon}^R u^{\alpha_r} (u + \epsilon)^{\alpha_r} du$ . Multiplication by  $\epsilon^{1+\beta}$  sends this to zero since  $\alpha_r > -1$ . Other variables have integrable weights. Choose the outer wall beyond the field support.

In  $q = (1+u)^{-1}$  the field  $w$  is smooth and zero at both ends. Cutting off below  $q = \epsilon$  with transition up to  $2\epsilon$  gives uniformly bounded  $q$ -derivatives. Thus the divided difference in (G5) is bounded by  $C_{s,tq_i}q_j$  and the last summand by  $C_{s,tq_i}$ . The differentiated observables are bounded on  $S_1 \leq 2M$  by (G3) and  $|u|H'_z| \leq C$ , since the fields are  $O(u)$  at zero. Dominated convergence gives (G4) using the divided difference  $t/((u+t)(u'+t))$  of  $v_t$ .

## Two useful derivatives

We have  $|D_w S_1| \leq S_1/s$ . For  $a \in \{s, t\}$ ,

$$|D_w A_a| \leq C(S_a^2 + S_a/s).$$
Indeed  $|w| \leq 1$  and  $|w(u)|/u \leq 1/s$ . The derivative of  $aS_a^2$  costs at most  $2aS_aQ_a \leq 2S_a^2$ . Differentiating the other resolvent factors costs  $CS_a/a$ . The derivative landing on  $H_z$  costs  $CS_a/s$  by the uniform bound on  $u|H_z'|$ .

<!-- page 38 -->

## The scale and the zero-density exception

Using (G4) first with  $s = 1, F = h$ , and then with  $F = (A_t - A_s)h$ , gives

$$\sup_{t \geq 1} \mathbb{E}[\mathbf{1}_{S_1 \leq M} (tS_t^2 + |A_t|)] \leq C_M, \quad \mathbb{E}[\mathbf{1}_{S_1 \leq M} |A_t - A_s|^2] \leq C_M/s. \quad (\text{G6})$$

For the first inequality use (G3) and  $S_t \leq S_1$ . For the second use the derivative bounds on page 37. The derivative of the cutoff costs at most  $C_M/s$  times  $|A_t| + |A_s|$  on  $S_1 \leq 2M$ , handled by the first inequality at  $2M$ .

## Identifying the tail variable

The  $L^2$  limits of  $A_t$  on  $\{S_1 \leq M\}$  agree on overlaps. Write the limit as  $bd^2$ ,  $d \geq 0$ , since  $S_t \rightarrow 0$  almost surely. The squared error on these sets is at most  $C_M/t$ . Borel–Cantelli along  $t = j^2$  gives  $\sqrt{t}S_t \rightarrow d$  there, and monotonicity of  $S_t$  fills the gaps. Take the union over integer  $M$ .

Let  $\nu_L = L^{-1/2} \sum_i \delta_{u_i/L}$ . For each  $a > 0$  its integral against  $(x + a)^{-1}$  tends to  $d/\sqrt{a}$ . The finite measures  $(1 + x)^{-1} \nu_L$  have bounded masses on the compactified half-line. The tests  $(1 + x)/(x + a)$  determine the limit, since their derivatives in  $a$  at 1 generate the powers of  $(1 + x)^{-1}$ . Its density is  $d/(\pi\sqrt{x}(1 + x))$  by direct integration. Restriction to  $[0, 1]$  proves (G1). When  $d > 0$  this gives

$$u_j \sim q_j = (\pi j/(2d))^2. \quad (\text{G7})$$
Changing a bounded window preserves  $d$ . Disintegrate (G) by  $d$  using countably many radii and determining tests. Under each such conditional law (G6) holds afresh. Letting  $t \rightarrow \infty$  in (G4) for a fixed smooth test  $F$  cut off in  $S_1$  gives

$$\mathbb{E}[(A_s - bd^2)F + D_s F] = 0. \quad (\text{G8})$$
Here we use functions of finitely many  $S_a$  for  $a > 0$ , multiplied by a cutoff in  $S_1$ . The argument for (G4) applies verbatim and  $|D_t S_a| \leq S_a / t$ . For  $s < 1$  the same cutoff proof works at fixed  $s$ .

## Why only finitely many particles survive when $d = 0$

Use  $F = h$  in (G8). Since  $D_s h \geq 0$ ,  $bs\mathbb{E}[S_s^2 h] \leq C\mathbb{E}[S_sh]$ . Cauchy–Schwarz gives  $\mathbb{E}[sS_sh] \leq C/b$ . Let  $M$  and then  $s$  go to infinity. Fatou yields a finite expected last count. Given count  $l$ , restricting to all  $u_i < R$  gives the density  $\mathcal{W}$  truncated at  $P + R$ . These restrictions exhaust the law. For  $l \geq 1$ , sending the largest particle to infinity with all others in disjoint compact intervals forces (G2). Conversely, each right particle above one in  $u$  contributes at most  $C(1 + u)^{\theta + \beta(l-1)}$  after bounding each gap by the product of the two factors  $1 + u_i$ . Near the sites all single powers are integrable. This proves sufficiency, including the automatic case  $l = 0$ .

<!-- page 39 -->

## Comparing two boundary conditions

Fix  $\mathbf{k}$  and  $d > 0$ . Set  $F = S_s^j h$  in (G8) for integers  $j \geq 0$ ,  $s \geq 1$ . Since  $-D_s S_s \leq S_s/(4s)$  and  $D_s h \geq 0$ ,

$$b_s \mathbb{E}[S_s^{j+2} h] \leq C \mathbb{E}[S_s^{j+1} h] + (bd^2 + j/(4s)) \mathbb{E}[S_s^j h].$$
With  $X = (\mathbb{E}[S_s^{j+2}h])^{1/(j+2)}$  the right side is at most  $CX^{j+1} + (bd^2 + j/(4s))X^j$ . Solve the quadratic and let  $M \rightarrow \infty$ . For  $q \geq 2$ ,

$$\|S_s\|_q \leq C(d/\sqrt{s} + \sqrt{q}/s), \quad \mathbb{E}e^{cS_1^2} < \infty \text{ for some } c > 0. \quad (\text{G9})$$

Interpolation or rounding up gives noninteger q. The exponential bound follows by expanding in moments and holds uniformly for these parameters.

No global moment assumption. These constants hold at fixed d, k. Mixing over arbitrarily large scales or counts can destroy even a first moment. The estimates below apply within each conditional law.

## Order in every exterior particle

For an increasing infinite tail  $y = (y_j)_{j>n}$  with  $\sum 1/y_j < \infty$ , let  $\mathcal{K}_n(y)$  sample  $z, u_1, \dots, u_n$  with weight (G) up to  $y_{n+1}$  and append  $y$  unchanged. Under any infinite solution this is the conditional law given the right tail. Indeed on  $u_n < R < y_{n+1}$  the restrictions given by (G) are proportional to the same weight. Take rational  $R$  increasing to the wall. The constants agree on overlaps with positive mass, and the restrictions exhaust the chamber.

For  $y \leq y'$  coordinatewise,  $\mathcal{K}_n(y) \preceq \mathcal{K}_n(y')$  on bounded increasing tests of the full configuration in ordered coordinates. To see this, the upper kernel is positively associated. The ordered domain is closed under coordinatewise extrema. The single-coordinate weights cancel in the lattice inequality and every log gap has nonnegative mixed derivative. In the crossed case the rectangle stays in the gap domain. Apply FKG [8] on grids away from singular endpoints with density zero outside the ordered domain, then take Riemann sums and exhaust by integrability. Approximation extends the result to bounded increasing tests. The ratio of the lower to the upper weight is decreasing, extended by zero beyond the lower wall. Each factor is a power of

$$\frac{1 - (x - P)/y_j}{1 - (x - P)/y'_j}$$

which decreases also for x < P. The products are bounded for fixed tails by summability. Reweight by this ratio, then compare the appended tails.

## A dilation and its exact cost

Let  $T_h$  fix  $z$  and replace all  $u$  by  $e^h u$ . Pull  $\mathcal{K}_n(e^h y)$  back by  $T_{-h}$ . Relative to  $\mathcal{K}_n(y)$  the right gaps Jacobian and power at  $P$  contribute constants, and the right exterior ratios cancel. Divide each remaining moving right factor by its homogeneous scaling constant. The next page bounds the resulting unnormalized ratio  $R_h$ .

<!-- page 40 -->

## Uniqueness and the normalized loop equation

For each right position  $u$  and each offset  $c = P - p_j$  ( $j < r$ ) or  $c = P - z_i$ , the remaining log ratio, before its exponent, is

$$\log \frac{u + e^{-h}c}{u + c}.$$

For each exterior  $y_j$  and bounded particle  $z_i$  the expression is the same with  $u = y_j$ ,  $c = P - z_i$ . For  $|h| \leq 1$  the derivative in  $h$  has magnitude at most  $C_P/(1 + u)$  because  $0 \leq c \leq P$ . Summing gives

$$|\log R_h| \leq C|h|S_1, \quad \mathbb{E} \left\| \mathcal{K}_n(e^h Y) - (T_h)_* \mathcal{K}_n(Y) \right\|_{\text{TV}} \leq C|h|. \quad (\text{G10})$$
Here  $Y$  is the random tail of a solution and  $S_1$  includes it. We use total variation as the supremum on tests in  $[0, 1]$ . For a probability  $\pi$ , normalization of a weight  $R$  costs at most  $2\pi|R-1|$  in this distance, by inserting the unnormalized integral. Apply this conditionally and integrate using  $|R_h-1| \leq C|h|S_1 e^{CS_1}$  and (G9). No uniform lower bound on a conditional normalizer is needed.

## A comparison that also gives rates

Let  $Y$  be the tail of  $X \sim \Pi$ . Couple it to any admissible tail  $Z$ . Put  $\delta_n = \sup_{j>n} |\log(Z_j/Y_j)|$ . For every increasing  $0 \leq f \leq 1$  and  $0 < h \leq 1$ , order and (G10) imply

$$\mathbb{E}f(T_{-h}X) - e_h \leq \mathbb{E}[\mathcal{K}_n(Z)f] \leq \mathbb{E}f(T_hX) + e_h, \quad e_h = Ch + \Pr(\delta_n > h). \quad (\text{G11})$$
Indeed on  $\delta_n \leq h$  use the two scaled tails and elsewhere pay at most one. Take  $Z$  from an independent solution with the same  $d, \mathbf{k}$ . By (G7),  $\delta_n \rightarrow 0$  almost surely. Send  $n \rightarrow \infty$  then  $h \downarrow 0$  for continuous increasing cylinder tests. They determine joint laws by upper orthants. This proves uniqueness. At  $d = 1$  the limit on page 13 obeys (G) by its prefix conditionals. For any  $d > 0$  first use sites  $d^2 p_j$  and then divide all positions by  $d^2$ . This gives the prescribed sites and scale.

## The normalized loop equation (L)

Now allow any positive Radon measure  $\mu$  on  $[0, \infty)$  with  $M = \mu\omega < \infty$  almost surely, where  $\omega(x) = (1 + x)^{-1}$  and  $\mu f = \int f d\mu$ . Fix  $d_* \geq 0$ . Let  $v(x) = V(\omega(x))$ ,  $V \in C^1[0, 1]$ ,  $v(p_j) = 0$ , and  $f(x) = \omega(x)g(\omega(x))$  with  $g \in C^1[0, 1]$  strictly positive. Define

$$L_v^\alpha = (1-b)\mu v' + b \iint \frac{v(x) - v(y)}{x - y} d\mu(x) d\mu(y) + \sum_i \alpha_j \mu \left( \frac{v(x)}{x - p_j} \right).$$

At coincidences use the derivative. The proposed hierarchy is

$$\mathbb{E} [e^{-\mu f} \{L_v^\alpha - bd_*^2 V(0) - \mu(v f')\}] = 0. \quad (\text{L})$$

The bound  $|L_v^\alpha| \leq C_V(M + M^2)$  follows from

$$\frac{v(x) - v(y)}{x - y} = -q' \frac{V(q) - V(q')}{q - q'}, \quad \frac{v(x)}{x - p_i} = q \frac{V(q)}{1 - (1 + p_i)q}, \quad q = \omega(x), \quad q' = \omega(y).$$

The removable quotients are continuous. The exponential in (L) is at most  $e^{-(\min g)M}$ , so the entire test is bounded without moments of  $M$ .

<!-- page 41 -->

## Which sites allow fractional mass?

Write  $a_j = (\alpha_j + 1)/b - 1$ , so  $a_j > -1$ .

**Proposition G2.** A law satisfies (L) exactly when it is a mixture of the following laws. Choose masses  $m_j \in \{0, -a_j\} \cap [0, \infty)$  and put  $\alpha'_j = \alpha_j + \beta m_j$ . Choose chamber counts  $\mathbf{k}$ . Take the law of Proposition G1 at  $d = d_*$  with exponents  $\boldsymbol{\alpha}'$ , choosing also an allowed last count at  $d_* = 0$ . Add  $\sum_j m_j \delta_{p_j}$ . For counting measures all marked masses must vanish.

The change  $\alpha_j \mapsto \alpha'_j$  changes  $a_j$  to  $a_j + 2m_j$ . Thus every nonzero choice reflects  $a_j$  to  $-a_j$ . For a single wall and  $d_* = 1$  the only possible extra law is  $(-a_0)\delta_0 + \mathcal{B}_{\beta, -a_0}$  when  $-1 < a_0 < 0$ . For example  $a_0 = -1/2$  permits a half unit of mass.

## Identifying each marked mass

Take  $v_\epsilon(x) = (x - p_j)\chi((x - p_j)/\epsilon)$ , where  $\chi$  is smooth compact and one near zero. The divided differences on a fixed compact are uniformly bounded. With one argument far away the bound is  $C\omega(x)\omega(y)$ , also valid globally with a larger constant. The diagonal at  $p_j$  survives, as does the ratio at that site. All other terms tend to zero. With  $m_j = \mu\{p_j\}$ , (L) gives

$$\mathbb{E}[e^{-\mu f} b m_j(m_j + a_j)] = 0.$$

Such tests determine the signed density. Indeed weight first by  $e^{-M}$ . Varying  $g$  around 1 in finitely many directions determines the Laplace transform near zero of the corresponding integrals against the finite measure  $\omega\mu$  in the  $q$  coordinate. It extends to imaginary parameters by exponential domination. Fourier uniqueness and a countable determining family give the assertion. Thus each marked mass has one of the stated values.

## Conditioning and removing the fixed atoms

The test formula extends to  $e^{-\mu f} e^{i\mu h}$  with the product derivative for  $h = \omega g_1(\omega)$ ,  $g_1$  real  $C^1$ . This follows by analytic continuation in  $f + \zeta h$  on a strip around the imaginary axis. Use for  $h$  linear combinations of bumps shrinking to the marked sites. The derivative contribution vanishes by dominated convergence since  $v(p_j) = 0$  and  $vh'$  is uniformly bounded with pointwise limit zero. Fourier uniqueness conditions (L) on  $\mathbf{m}$ .

$$L_v^\alpha \left( \nu + \sum_j m_j \delta_{p_j} \right) = L_v^{\alpha+\beta \mathbf{m}}(\nu) + b \sum_j m_j (m_j + a_j) v'(p_j). \quad (\text{G12})$$

This follows by expansion, with no cross term between distinct marked sites. The exponential gains a constant factor and its transport derivative ignores the atoms. This proves the reduction in both directions. Below, relabel the shifted exponents as  $\alpha$  and assume zero mass on all sites.

<!-- page 42 -->

## From positive measures to individual particles

Tilt by  $e^{-M}/\mathbb{E}e^{-M}$  and write  $\hat{\mathbb{E}}$  for the tilted expectation. By the analytic continuation on page 41 and differentiation along compact tests, (L) gives

$$\hat{\mathbb{E}}[(L_v^\alpha - bd_*^2 V(0) - \mu(v\omega'))Z + \mathcal{D}_v Z] = 0, \quad \mathcal{D}_v(\mu h) = \mu(vh'). \quad (\text{G13})$$

Here  $Z$  may be  $e^{i\mu h}$  times a polynomial in smooth compact linear statistics, with the product and chain rules. Complex fields follow by linearity. The tilted law has all moments of  $M$ .

## Unit masses off the marked sites

Take smooth amplitudes  $p, q$  with compact support away from all sites,  $v = pe^{i\lambda x}$  and  $Z = \mu(qe^{-i\lambda x})e^{i\mu h}$ . Divide (G13) by  $i\lambda$  and average over  $1 \leq \lambda \leq T$ . On a fixed compact square the divided difference after division is uniformly bounded, converges to zero off the diagonal and has leading diagonal term  $p(x)e^{i\lambda x}$ . Outside a sufficiently large square the integrated remainder from this term is  $O(M^2/\lambda)$  before multiplying by  $Z$ . All undifferentiated single-field terms vanish. The derivative of the oscillating statistic contributes  $-\mu(pq)e^{i\mu h}$ . Since the averaged phase  $e^{i\lambda(x-z)}$  selects  $x = z$ , domination by  $C(1 + M)^3$  yields

$$\hat{\mathbb{E}} \left[ e^{i\mu h} \left( \sum_{x \text{ atom}} p(x) q(x) \{ (1 - b) m_x^2 + b m_x^3 \} - \mu(pq) \right) \right] = 0, \qquad m_x = \mu\{x\}.$$

Use Fourier uniqueness on finite families of  $h$ , then a countable determining family of  $p$ , choosing  $q = 1$  near its support. The random measure in parentheses vanishes almost surely. This eliminates diffuse mass and gives  $(m_x - 1)(1 + bm_x) = 0$  at every positive atom. The tilted and original laws are equivalent. Both are simple off the sites.

## Localize one particle

Take  $\text{supp } v \Subset J$  inside one chamber. Approximate  $\mathbf{1}_J$  by smooth compact tests equal to one near  $\text{supp } v$  and use these together with exterior tests in the exponent of (G13). The derivative of  $Z$  vanishes. Fourier uniqueness gives the identity against  $\mathbf{1}_{\{\mu(J)=1\}}$  times any bounded exterior test. Choose endpoints avoiding fixed atoms, of which there are at most countably many under the tilted law. For the isolated point  $x$  the coefficient becomes

$$v'(x) + v(x) \left( \sum_j \frac{\alpha_j}{x - p_j} + \beta \sum_{y \neq x} \frac{1}{x - y} - \omega'(x) \right).$$

The exterior force is smooth on compact subintervals by reciprocal summability. Now condition as in (G) under the tilted law, and isolate one coordinate at a time in boxes of disjoint ordered intervals. On the single-point event the other positions, absence of extra points, and conditioning data can all be tested outside $J$.

<!-- page 43 -->

## Identifying the scale in the loop equation

Use countably many boxes with endpoints in a dense set avoiding fixed atoms and a countable dense family of smooth tensor tests. By disintegration the conditional law  $\nu$  satisfies  $\partial_i \nu = (\partial_i \log U) \nu$  in distributions. Here  $U$  is (G) times  $\prod_{x \in X} e^{-\omega(x)}$ . The coefficients are smooth on compact subboxes for each exterior. The gradient of  $\nu/U$  vanishes on the connected ordered domain, so convolution on balls makes it a constant multiple of Lebesgue measure. No mass lies on excluded boundaries. Undo the tilt conditionally to obtain (G).

## Selecting d and proving the converse

One may condition (L) on  $\mathbf{k}$  using smooth approximations to chamber indicators in the phase on page 41. Again  $v$  vanishes at every endpoint. Take the field zero on the left and  $v_t$  on the right in the coordinate  $u$ . A smooth cutoff to zero in a shrinking right neighborhood of  $P$  is legitimate by the bounded derivative and absence of an atom there. Then  $L_v^\alpha = A_t$  and  $V(0) = 1$ . Multiply the Laplace test by  $h_B(\mu\omega)$  at a fixed level  $B$  via Fourier inversion with the product derivative, taking a smooth compact extension of the cutoff to  $\mathbb{R}$ . Since  $S_1 \leq (1 + P)\mu\omega$ , (G6) applies on its support. The derivative of the test tends to zero as  $t \rightarrow \infty$  by  $|f'| \leq C\omega^2$  and pointwise decay of the field. Hence

$$\mathbb{E}[(d^2 - d_*^2) h_B(\mu\omega) e^{-\mu f}] = 0.$$

The limit variable is integrable on the cutoff by (G6). Laplace uniqueness followed by exhaustion fixes  $d = d_*$ .

Conversely, for (G) at fixed  $d_*$  and  $\mathbf{k}$ , subtract  $V(0)v_t$  on the right from any field in (L). The result vanishes at infinity and at each site. Use conditional integration by parts with this field and the Laplace test. Cut off at infinity as on page 37. At each fixed site  $v$  vanishes linearly. The gap and wall estimates on page 37 apply on either side, with cross-site pair terms bounded since the field vanishes at the separating site. The grouped coefficient is dominated by  $C_t(M + M^2)$ , where here  $M = \mu\omega$ . Now let  $t \rightarrow \infty$ . By (G6) the coefficient  $A_t$  tends locally in  $L^2$  to  $bd_*^2$ . Also (G9) gives bounded second moments of  $tS_t^2$  for  $t \geq 1$  (or use the finite count at  $d = 0$ ). This gives (L) by uniform integrability. Equation (G12) and mixing finish the converse.

## Returning to the observation problem

At positive fixed scale rescale by  $d_*^2$  about the last site. In a component with marked masses  $m_j$  and  $K$  trapped moving particles, the right law from page 12 has

$$h = (1 + \sum_j \alpha_j)/b - 1 + 2 \sum_j m_j + 2K.$$

Writing N for the observed model’s hidden right count, the recovered value N + h/2 therefore includes the marked masses and all trapped particles. With known unshifted powers it gives their combined mass with N. Separating them requires further information. This statement is componentwise and assumes the scale is known or recovered from a full exterior.

<!-- page 44 -->

<span id="page-43-0"></span>

## 44 DISCUSSION AND REFERENCES

## How to test the framework

## Which part can be checked independently?

The proof of ordinary count recovery ends on page 7. Pages 9–13 reduce the perturbations to an ordinary law after deletion. The main issues are the dimensions in the Gram density, the cutoff exhaustion and the power gained from each deleted point. The finite-choice result on page 4 uses only Theorems A–C. Check that the target is translated before comparing risks.

The information argument begins afresh on page 18. The critical steps are the rank-one martingale calculation, the passage to continuous records and the uniform local limit estimate. The coupling on page 24 is averaged over the count distribution. Its transfer on page 30 uses a common shifted count. A direct comparison of the two unshifted targets would give a different claim.

## Open questions

Can one obtain a sharp width threshold at general β? Does the exact information constant pass to marked and spiked laws? A rate in (T), together with a tail bound for the count, could control entropy errors. A separate question is whether adaptive choices of the observation set change the optimal budget. The present proofs allow only sets specified before seeing the process.

## Hard edges and conditional measures

Number rigidity and parameter recovery have substantial prior literature [1, 5–7]. Our conditional appendix fixes chamber counts, while [9] treats a particular determinantal conditioning. The proposed implications here require review against that work and later developments.

[1] P. Y. Gaudreau Lamarre, P. Ghosal, W. Li and Y. Liao, *Rigidity of the Stochastic Airy Operator*, [arXiv 2112.10607](#), Problem 1.2.

[2] J. A. Ramírez and B. Rider, *Diffusion at the random matrix hard edge*, [arXiv 0803.2043](#), equation (1.1) and Theorem 1. We use the ordinary spectral limit in the normalization also given by [3].

[3] J. A. Ramírez and B. Rider, *Spiking the random matrix hard edge*, [arXiv 1506.04988](#), equation (1.2) and Theorems 1 and 2. The finite spectra in the corresponding models identify the operator limits. The scalar case  $c = \infty$  includes the ordinary hard edge.

[4] I. Dumitriu and A. Edelman, *Matrix Models for Beta Ensembles*, [arXiv math-ph/0206043](#), Theorem 3.4. Use their Laguerre shape  $\beta(N + a)/2$  and divide the squared matrix by  $\beta$  before rescaling by  $N$ .

[5] A. I. Bufetov, *Rigidity of determinantal point processes with the Airy, the Bessel and the Gamma kernel*, [arXiv 1506.07581](#).

[6] A. I. Bufetov, P. P. Nikitin and Y. Qiu, *On Number Rigidity for Pfaffian Point Processes*, [arXiv 1810.09223](#), Theorem 1.2.

[7] P. Y. Gaudreau Lamarre, *Recovering Parameters from Edge Fluctuations: Beta-Ensembles and Critically-Spiked Models*, [arXiv 2503.14414](#).

[8] C. M. Fortuin, P. W. Kasteleyn and J. Ginibre, *Correlation inequalities on some partially ordered sets*, Commun. Math. Phys. 22 (1971), 89–103.

[9] L. Molag and M. Stevens, *Universality for conditional measures of the Bessel point process*, [arXiv 1904.04349](#).

[10] F. Bornemann, *A note on the expansion of the smallest eigenvalue distribution of the LUE at the hard edge*, [arXiv 1504.00235](#). See the kernel scaling near  $\xi/(4N)$ .

<!-- page 45 -->

## 45 REFERENCES AND REPRODUCTION

## Determinantal inputs and numerical checks

The count representation [11], conditional kernel theory [12], local limits [13] and comparison of experiments [21] provide context for the second part. Classical rigidity asks what the entire exterior determines [5, 19]. Here the central optimization fixes the size of the observation.

[11] J. B. Hough, M. Krishnapur, Y. Peres and B. Virág, Determinantal Processes and Independence, arXiv math/0503110. Bernoulli decomposition of counts. [12] A. I. Bufetov, Y. Qiu and A. Shamov, Kernels of conditional determinantal measures and the proof of the Lyons–Peres Conjecture, arXiv 1612.06751. See the local properties and Proposition 4.1 of the preprint. [13] P. J. Forrester and J. L. Lebowitz, Local Central Limit Theorem for Determinantal Point Processes, arXiv 1311.7126. [14] S. Torquato, A. Scardicchio and C. E. Zachary, Point processes in arbitrary dimension from fermionic gases, random matrix theory, and number theory, arXiv 0809.0449. [15] C. A. Tracy and H. Widom, Level-Spacing Distributions and the Bessel Kernel, arXiv hep-th/9304063. [16] C. A. Tracy and H. Widom, Level-Spacing Distributions and the Airy Kernel, arXiv hep-th/9211141. [17] NIST Digital Library of Mathematical Functions, §9.7 and §10.17. Fixed-order asymptotic expansions and derivatives. [18] K. Johansson and G. Lambert, Gaussian and non-Gaussian fluctuations for mesoscopic linear statistics in determinantal processes, arXiv 1504.06455. Related thermal transitions. Page 33 uses its own explicitly specified multiplier. [19] S. Ghosh, Determinantal processes and completeness of random exponentials: the critical case, arXiv 1211.2435. Background on rigidity and the sine process. [20] T. Claeys and G. Glesner, Determinantal point processes conditioned on randomly incomplete configurations, arXiv 2112.10642. [21] D. Blackwell, Equivalent Comparisons of Experiments, Ann. Math. Statist. 24 (1953), 265–272. Background on comparing experiments by randomization.

## Reproducing the numerical checks

Use the accompanying source archive. From its top directory run the commands below with Python 3, NumPy, SciPy and threadpoolctl installed. Each script accepts –quick for a smaller check.

python Shifted-Count.py python Band-Decoder.py python Hidden-Count.py

The first two scripts use a symmetric tridiagonal eigensolver and check the scale integral against quadrature. Seeds are  $491602 + a$  and  $20261215$ . The lattice experiment uses seed  $81608253 + R$  where sampled. It checks four random projections, four contractions and a lattice kernel by direct enumeration. The tables use double precision with extended precision for the scale integral where available. The archive includes the original output and build instructions.

These experiments check particular calculations. They cannot establish novelty or certify an infinite-system limit.
