<!-- Converted from FROM_PAIRS_TO_THE_SINE_PROCESS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## 01 / A VARIATIONAL PROBLEM IN ONE DIMENSION

## From pairs to the sine process

A fifth-power law at the end of pairing and a universal large-radius limit

Remove a typical point. How little information can the remaining configuration carry about its location if the observer sees only within radius R? Measure distance in mean spacings. The same optimization problem has a regime of isolated particles and pairs, an onset of larger groups, and a unique local limit.

**Main claims for review.** For stationary unit-intensity point processes satisfying the contact assumption on page 2, let  $m(R)$  be the infimum of the reduced Palm translation information  $I_R$ . A minimizer exists at every finite  $R > 0$ . Write  $R_c = 6/5$ ,  $\lambda_0 = 7.83734743894 \dots$  and  $I_* = 4\pi^2/3$ .

|              | m(R) = 0                              |                                                                            | (0 < R ≤ 1), |            |
|--------------|---------------------------------------|----------------------------------------------------------------------------|--------------|------------|
|              |                                       | \$m ( R ) = 8 \lambda _ 0 ( R - 1 ) / R ^ 3 \quad ( 1 < R \leq R _ c ) ,\$ |              | c, > R c), |
| m(R) − 8λ0(R | − 1)/R 3 (R − R) 5 ≍ I∗ − m(R) ≍ R −2 | c                                                                          | (R ↓ Rc, R   |            |

Every family  $P_R$  with  $I_R(P_R) - m(R) \rightarrow 0$  converges on every fixed bounded interval in total variation to the unit-intensity sine process. This includes all choices of exact minimizers.

A single family. The graph of all minimizers is compact and connected from the uniformly shifted lattice at R = 1 to the sine process at infinity. Pages 16–17 give a limit of finite linear programs for the value at any intermediate radius.

## What changes as the observation radius grows?

Pairing. Draw edges between successive points less than R apart. Up to 6/5, each component of an optimizer has at most two sites. At 6/5 every component is a pair. Above it, every optimizer has some components of at least three sites. The fraction of particles with two short adjacent gaps initially increases linearly.

Growth. At large radii the fraction of particles with a separating gap to their right is at most 81/(8R 3 ). A typical particle belongs to a group larger than any fixed size with probability tending to one. The mean number of companions in a randomly placed window containing the tagged point crosses successive integer levels in asymptotically separated ranges.

Scope. The proof distinguishes these changes from additional singularities of m(R), whose existence remains open. The fifth power is a two-sided order estimate. No two-sided fifth-order Taylor expansion is possible. This draft has not been independently reviewed. It neither assumes nor proves GUE for zeta zeros.

<!-- page 2 -->

## 02 / DEFINITIONS

## One optimization problem at every radius

Let  $P$  be a stationary law of locally finite counting measures  $X$  on  $\mathbb{R}$ , with intensity one. Write  $N_h = X[0, h]$  and assume

lim inf h0 h −2EP[Nh(Nh − 1)] = 0.

(1)

Covering a bounded interval with  $O(1/h)$  cells along this sequence proves simplicity. Without a contact restriction Poisson input would have zero information at every radius. Write  $\tau_x$  for right translation. The reduced Palm law, denoted by  $\mathbb{P}^{10}$  with expectation  $\mathbb{E}^{10}$ , is specified by

$$\mathbb{E}_P \sum_{x \in X} G(x, X - \delta_x) = \int_{\mathbb{R}} \mathbb{E}^{10} G(x, \tau_x \eta) \, dx.$$

It describes the view from a typical particle after its removal. We restore the point at zero when talking about successive gaps or components.

## The local score

Use the real span of  $f(\eta) = \int v(u)U(\tau_u\eta) du$  where  $v$  is smooth of compact support,  $U$  is bounded continuous depending on a compact set  $K$ , and  $K - \text{supp } v \subset (-R, R)$ . The translation derivative  $Df$  replaces  $v$  by  $-v'$ . Set

$$I_R(P) = \sup_f \{2\mathbb{E}^{10} D f - \mathbb{E}^{10} f^2\}, \quad m(R) = \inf_P I_R(P), \quad I_\infty = \sup_{R<\infty} I_R.$$

The open observation window is important. A point at its endpoint cannot affect the derivative of an allowed test. The functional uses the population law. A short list of tests ordinarily provides only a lower bound on the supremum.

If the information is finite, scaling the tests and applying Riesz representation gives a score  $H$  on their closed  $L^2$  span with  $\mathbb{E}^{10}H^2 = I_R$  and  $\mathbb{E}^{10}Hf = \mathbb{E}^{10}Df$ . Thus

$$I_R = 2\mathbb{E}^{10} D f - \mathbb{E}^{10} f^2 + \mathbb{E}^{10} (H - f)^2. \quad (2)$$

The information is convex under mixing laws of equal intensity and is nondecreasing in radius.

So is m(R) with respect to radius.

## What is to converge?

Write  $\text{Sine}_2$  for the point process with factorial densities  $\det[S(x_i - x_j)]$  for  $S(x) = \sin(\pi x) / (\pi x)$  and  $S(0) = 1$ . It satisfies (1) by its two-point density  $1 - S(x)^2$ . Total variation means the supremum of probability differences over all events. On a fixed interval this includes gap, count, and joint events of arbitrary complexity.

Proof map. Pages 3–5 give existence and a convex formulation. Pages 6–11 treat the end of pairing. Pages 11–13 quantify collective behavior. Pages 14–15 give a separate proof of convergence using quantum exclusion. Pages 16–17 give a convergent finite optimization hierarchy at every radius. Pages 18–19 present verification and the connected family of optimizers.

<!-- page 3 -->

## 03 / FROM THE OBSERVED LAW TO A STATE

## One interval suffices

Fix finite  $I_R$ ,  $R < \infty$ , and an open interval  $A$  of length  $a \leq R$ . We want a fermionic state on  $A$  whose position law is  $P|_A$ , and whose kinetic energy density is at most  $I_R/4$  almost everywhere. No consistency across different choices of  $A$  will be needed.

## Condition on the other sites within A

By optimizing scalar multiples of the tests,  $\mathbb{E}^{10}Df$  is represented on their closed span in  $L^2$  by some  $H$  of squared norm  $I_R$ . In the Campbell measure on page 2 take  $x \in A$  and retain only  $\zeta = (X - \delta_x)|_A$ . Call this finite measure  $C_A$ . Disintegrate it as  $\mu_\zeta(dx)Q(d\zeta)$  with conditional probabilities  $\mu_\zeta$  and second marginal  $Q$  of mass  $a$ . Let  $H_A$  be the conditional mean of  $H(\tau_{-x}(X - \delta_x))$  given  $(x, \zeta)$  under this restriction.

For  $v \in C_c^\infty(A)$ , continuous local  $U$  supported strictly inside  $A$ , the test on page 2 is permitted.

## Consequently

$$\int v'(x)U(\zeta) \, dC_A = - \int v(x)U(\zeta)H_A(x, \zeta) \, dC_A, \quad \int_{x \in D} |H_A|^2 \, dC_A \leq |D| I_R$$
for measurable  $D \subset A$ , by conditional Jensen. Extend to bounded measurable  $U$  by uniqueness of measures and use a countable dense family of  $v$ . Thus  $\mu'_\zeta = H_A \mu_\zeta$  in distributions. Integrating this finite signed measure once leaves a constant distribution, giving a density  $p_\zeta$  of bounded variation. Now  $p'_\zeta = H_A p_\zeta \in L^1$ . The chain rule for  $\sqrt{p_\zeta + \delta}$  and dominated convergence of derivatives in  $L^2$  give  $(\sqrt{p_\zeta})' = H_A \sqrt{p_\zeta} / 2$ .

## Collision traces and the sign

Integrate  $\mathbb{E}_P[N_h(N_h - 1)]$  over left endpoints  $a$  with  $[a, a + h] \subset A$ . By Campbell the result equals

$$\int Q(d\zeta) \int_{\{a:[a,a+h] \subset A\}} \sum_{y \in \zeta \cap [a,a+h]} \int_a^{a+h} p_{\zeta}(x) dx da.$$

After division by  $h^2$ , each interior site contributes  $p_\zeta(y)$  in the limit by continuity. Fatou and (1) make every such value zero almost surely.

Given  $m = X(A)$ , label sites uniformly. Each coordinate conditional on the others has the density above, since Campbell size bias is constant at fixed  $m$ . Forgetting coordinates gives mixtures of densities, so induction yields a symmetric joint density  $q_m$  for  $m > 0$ . Form

$$\Psi_m = \sqrt{q_m} \prod_{i<j} \text{sgn}(x_j - x_i).$$

The conditional square roots vanish at crossings. Slicing in each coordinate therefore preserves the derivative norms. Mixing the normalized antisymmetric vectors with the count probabilities, including vacuum for  $m = 0$ , gives the required state. In detail its energy density  $e_A$  satisfies

$$\int_D e_A = \sum_{m\geq 1} \mathbb{P}(X(A) = m) \sum_i \int \mathbf{1}_D(x_i) |\partial_i \Psi_m|^2 = \frac{1}{4} \int_{x\in D} |H_A|^2 \mathrm{d}C_A \leq |D| I_R/4. \quad (3)$$

<!-- page 4 -->

## 04 / EXISTENCE

## The variational problem is attained

A local bound preventing loss of particles

For an interval  $A$  of length  $a \leq R$ , the lowest Neumann energy of  $n$  fermions in  $A$  equals  $(\pi/a)^2 \sum_{j=0}^{n-1} j^2$ . Antisymmetrized products of distinct Neumann cosine modes diagonalize the form. Apply this to each count sector on page 3 to get

$$\mathbb{E}_P \sum_{i=0}^{X(A)-1} j^2 \leq \frac{a^3 I_R(P)}{4\pi^2}, \quad \mathbb{E}_P [X(A)(X(A)-1)] \leq \frac{a^3 I_R(P)}{2\pi^2}. \quad (4)$$

This gives a uniform third moment on every bounded interval for any family with bounded information and radii bounded away from zero. Cover larger intervals by finitely many smaller ones.

## A family of competitors

Take odd  $N \geq 3$  particles on a circle of circumference  $N$ , and repeat the configuration periodically on the line. Use the circular unitary ensemble (CUE) with density

$$q_N(\mathbf{x}) = \frac{1}{N! N^N} \prod_{i<j} |e^{2\pi i x_i/N} - e^{2\pi i x_j/N}|^2.$$

It has unit intensity, is stationary and has quadratic repulsion at contact. For R < N integration by parts in a uniformly tagged coordinate gives

$$I_R(P[q_N]) \leq \frac{4}{N} \int |\nabla \sqrt{q_N}|^2 = \frac{16\pi^2}{N^3} \sum_{i=-(N-1)/2}^{(N-1)/2} j^2 = I_*(1 - N^{-2}). \quad (5)$$

Indeed moving that coordinate differentiates a relative test as −D f since the tag’s other copies are outside the test. Its logarithmic derivative represents the functional, giving the bound by Cauchy–Schwarz. The energy follows by the Vandermonde determinant of the occupied plane waves [C], real up to a phase and a sign.

## Passing to limits

Take  $R_n \rightarrow R \in (0, \infty]$  and  $\sup_n I_{R_n}(P_n) < \infty$ . Stationarity and the first moments give local tightness in the vague topology. In any weak limit, (4) gives uniform integrability for local counts, hence intensity one. The second bound in (4) passes on open intervals by lower semicontinuity, so (1) holds. There are no fixed atoms. For each permitted test at  $R$  the Palm expectations of  $Df, f^2$  converge. Apply Campbell with a continuous compact averaging kernel of integral one. The sums are continuous by matching sites under vague convergence at simple configurations and are bounded by a constant times a local count. Each test is permitted eventually by its strict margin. Therefore

$$I_R(P) \leq \liminf_n I_{R_n}(P_n).$$

Using (5) and a minimizing sequence proves attainment at every finite  $R$ . CUE tends locally to  $\text{Sine}_2$  since its kernel  $\sin(\pi x) / (N \sin(\pi x / N))$  converges locally uniformly and the factorial determinants are bounded by one. Expanding local Laplace functionals justifies this limit.

<!-- page 5 -->

## 05 / REPARAMETRIZING THE PROBLEM

## A convex cost and the length of a gap

For  $R \geq 1$  divide all positions by  $R$ . The new radius is one, intensity  $R$ , and information per tagged point is multiplied by  $R^2$  by the translation chain rule. Use

$$t = 1 - 1/R, \quad F(t) = R^2 m(R), \quad 0 \leq t < 1.$$

In this normalization denote the information by J. The Palm law is taken per point, so Campbell has the additional factor of the intensity on the right.

## A description using a stationary sequence of gaps

Let  $G_i$  be the two-sided sequence of successive gaps under the Palm law, with  $G_0$  immediately to the right of the tag. It is stationary under index shifts. To see this, sum a bounded site mark over a long interval before and after moving each tag to its successor. Only two end marks can differ, so Campbell gives equal expectations. The gaps are finite almost surely under the Palm law. Disjoint intervals from each site to the next cover almost every location on nonempty realizations, giving  $\mathbb{E}^{10} G_0 \leq 1/R$ . Stationarity rules out a last or first site by translation invariance of its distribution.

Conversely a stationary positive gap sequence of mean  $a$  gives intensity  $1/a$  by placing its Palm tag at zero and averaging spatial translations over the first gap with normalization  $1/a$ . The sequence sums diverge in both directions by the ergodic theorem. Stationarity of this construction follows by cancellation of the two end integrals under the shift to the next site. To recover the Palm sequence, sum a marked Campbell test over all sites and shift indices in each summand to make that site the tag. The resulting spatial integrals tile  $\mathbb{R}$  exactly. Mixing with the empty process permits intensity  $R$  if  $a \leq 1/R$ .

## Clipping and convexity

Replace gaps longer than one by one. This preserves the visible configuration and every permitted derivative, since no new site enters the open window. It also preserves (1) by Campbell at small distances. For gaps  $G_i \leq 1$ ,  $1 - \mathbb{E}^{10}G_0$  measures the mean reduction from a full unit gap. The feasible constraint is  $1 - \mathbb{E}^{10}G_0 \geq t$ . Mixtures of stationary Palm sequences mix both this quantity and the local Palm law linearly. The supremum defining  $J$  is convex. Thus  $F$  is finite, nondecreasing and convex, hence continuous in the interior. Continuity at zero follows by convexity and  $F(0) = 0$  from the shifted lattice.

**No wasted gap length.** Pages 6–7 prove  $F(t) \geq 8\lambda_0 t$  with  $\lambda_0 > 0$ . Convexity then implies strict increase. If a minimizing law for  $R > 1$  had  $\mathbb{E}^{10} \min(G_0, 1) < 1/R$ , clipping would make its cost feasible at a strictly larger  $t$ . Hence every optimizer has  $G_i \leq 1$  and  $\mathbb{E}^{10} G_i = 1/R$ . It has no empty component. In original units its gaps never exceed  $R$ .

<!-- page 6 -->

## 06 / A SCALAR SPECTRAL PROBLEM

## The cost of bringing two sites together

Use the normalized radius of page 5. Write  $X = G_{-1}, Y = G_0$  for the neighboring gaps, both clipped to one. Write  $\mathbb{E}$  for expectation per tagged particle in this part. Let  $\varphi$  solve

$$-\varphi''(u) = \lambda_0(1-u)\varphi(u), \quad \varphi(0) = 0, \quad \varphi'(1) = 0, \quad \varphi(1) = 1$$

at the first eigenvalue. To evaluate it, put  $\varphi_s(u) = B_s(1 - u)$  with

$$B_s(y) = \sum_{j=0}^{\infty} \frac{(-s)^j y^{3j}}{\prod_{k=1}^j (3k)(3k-1)}.$$

The decreasing function  $B_s(1)$  on  $[0, 8]$  has opposite signs at 7 and 8. The differentiated alternating series has successive absolute ratios at most  $16/30$ , and alternating bounds certify the signs. The scaling  $B_s(y) = B_{sy^3}(1)$  proves positivity for  $y < 1$  up to the first root  $\lambda_0$ . The equation and uniqueness give a simple zero at  $u = 0$ . Write  $\varphi = \varphi_{\lambda_0}$  and  $g = \varphi^2 / \int_0^1 \varphi^2$ .

Let  $A = \varphi'^2 + \lambda_0(1-u)\varphi^2$ . Then  $A' = -\lambda_0\varphi^2$ . Integrating  $A'$  and  $(1-u)A'$  and using  $\int \varphi'^2 = \lambda_0 \int (1-u)\varphi^2$  gives

Z 1 0 (1 − u)g(u) du = 3 1 , Z 1 0 g g ′2 = 4λ0 3 . (6)

For  $s < \lambda_0$ ,  $s > 0$ , the bounded scores  $h_s = 2\varphi'_s/\varphi_s$  vanish with their derivatives at 1. They satisfy

$$-2h'_s - h_s^2 = 4s(1 - u), \quad h_s \uparrow h = g'/g \quad (s \uparrow \lambda_0)$$

on  $(0, 1]$  by comparison of the differential equations integrated backwards. Near zero  $h(u) \sim 2/u$ . Near one  $h(u) \sim \lambda_0(1-u)^2$  by integration. In particular  $h(u) \geq c(1-u)^2$ .

## Why nearest gaps can be used as tests

For a bounded smooth profile vanishing near 1, a right-gap test  $\psi(Y)$  has derivative  $\psi'(Y)$  in mean, and the left gap has the opposite sign. To justify this, mollify the translation on width  $\delta$ . At fixed small width the bounded measurable gap observable can be approximated by bounded continuous local functions in  $L^2$  of the mixture of translated Palm laws weighted by  $|v_\delta| + |v'_\delta|$ . Spatial integrals of continuous functions in a slightly larger interval generate the required sigma field. This passes both terms of (2).

Campbell bounds the crossing probability by  $\mathbb{E}_P [N_{2\delta} (N_{2\delta} - 1)] / (R\delta)$  in normalized units. Along (1) this is  $o(\delta)$  and the mollified derivative costs  $O(1/\delta)$ . Away from crossings use bounded convergence. Bounded  $C^1$  profiles vanishing at 1 are allowed by cutoff, with derivative taken as zero at the clipped endpoint. The cutoff derivatives are uniformly bounded because the profile vanishes linearly or faster.

<!-- page 7 -->

## 07 / THE FIRST TWO REGIMES

## A sum of nonnegative errors

Put  $U_s = h_s(X) - h_s(Y)$ . In normalized units let  $H$  be the score in (2). Since  $DU_s$  in expectation is  $-h_s'(X) - h_s'(Y)$ , expansion gives

$$J = 8s \mathbb{E}(1 - Y) + 2\mathbb{E}[h_s(X)h_s(Y)] + \mathbb{E}(H - U_s)^2.$$

The last term gives  $\mathbb{E}U_s^2 \leq 4J$ , and hence  $\mathbb{E}[h_s(X)^2 + h_s(Y)^2] \leq 5J$ . Thus monotone convergence and then  $L^2$  convergence allow  $s \uparrow \lambda_0$ . Write  $U = h(X) - h(Y)$  and define the excess  $\mathcal{D} = J - 8\lambda_0 t$ . We obtain

$$\mathcal{D} = 8\lambda_0 [\mathbb{E}(1 - Y) - t] + 2\mathbb{E}[h(X)h(Y)] + \mathbb{E}(H - U)^2. \quad (7)$$

All terms are nonnegative. In particular  $F(t) \geq 8\lambda_0 t$ . For a minimizing law the first term is zero by page 5.

## Equality identifies the two-gap distribution

Equality requires that  $X, Y$  cannot both be short, where short means strictly less than one. For any smooth test  $\psi$  compactly supported in  $(0, 1)$ , equation (2) gives  $\mathbb{E}\psi'(Y) = \mathbb{E}H\psi(Y) = -\mathbb{E}h(Y)\psi(Y)$ . Thus the restriction of the marginal to  $(0, 1)$  has density  $b\,g$ , since division by  $g$  leaves zero distributional derivative. Its remaining mass is at 1. By (6),  $b = 3t$ . Since the short-gap events are disjoint,  $2b \leq 1$ . Write  $t_c = 1/6$  and  $R_c = 6/5$ . Equality is impossible for  $t > t_c$ , including for the minimum by page 4.

## Attainment by cells

For  $0 \leq t \leq 1/6$ , concatenate independent cells consisting of either one point or two points at internal distance  $V$  of density  $g$ . End each cell with gap one to the next. Use two-point probability  $p = 3t/(1 - 3t)$ . Counting sites per cell, the tagged fraction in pairs is  $2p/(1 + p) = 6t$  and the mean gap is  $1 - t$ . Spatially stationarize as on page 5, equivalently averaging over a full cell and dividing by its mean length. Condition (1) follows from  $g(v) = O(v^2)$  at zero.

The reduced view is empty or contains a point at  $\pm V$  with equal orientation probabilities. For  $f_{\pm}(v) = f(\delta_{\pm v})$ , the paired part of the derivative is proportional to  $\int g(f'_{+} - f'_{-})$ . At  $v = 1$  the values agree and at zero  $g$  vanishes. Integration by parts gives score  $\mp h(V)$ , zero on the empty view. The information is at most  $6t \cdot 4\lambda_0/3 = 8\lambda_0 t$ . Therefore equality holds. At  $R \leq 1$  the shifted unit lattice gives zero. The identity before (7), valid also for intensity below one, forces every gap of any zero-cost law to be at least the physical radius.

The onset at R = 1 and the exact formula up to 6/5 recover the earlier nearest-gap calculation. Pages 8–11 determine how and why equality fails beyond its endpoint.

<!-- page 8 -->

## 08 / A FIFTH-POWER LOWER BOUND

## How much overlap is forced?

Take an optimizer with  $t = t_c + \delta$ ,  $\delta > 0$  small. Write  $b = \mathbb{P}(Y < 1)$  and  $d = \mathbb{P}(X < 1, Y < 1)$ . The normalized information  $J = F(t)$  stays bounded by (5). The restriction of the gap law to  $(0, 1)$  has a density bounded by  $1 + \sqrt{J}$ . Indeed testing  $\psi(Y)$  as on page 6 gives a distributional derivative of total variation at most  $\mathbb{E}|H| \leq \sqrt{J}$ . Its density thus has bounded variation, and its mass is at most one.

### One test controls the number of short gaps

Set

$$\psi(u) = \frac{1}{g(u)} \int_0^u (1 - v - 1/3)g(v) \, dv.$$

By (6) the numerator vanishes at both endpoints. At zero  $\psi = O(u)$ , at one  $\psi = O(1 - u)$ , and the differential equation gives a bounded derivative. In particular  $|\psi| \leq C\sqrt{h}$ . Use the endpoint convention of page 6. Since  $\psi' + h\psi = 1 - u - 1/3$  on the open interval, one obtains

$$t - b/3 = \mathbb{E}[(H - U)\psi(Y)] + \mathbb{E}[h(X)\psi(Y)].$$

The first term is bounded by  $C\sqrt{\mathcal{D}}$  by (7). For the second use

$$\mathbb{E}[h(X)|\psi(Y)|] \leq C(\mathbb{E}h(X))^{1/2}(\mathbb{E}h(X)h(Y))^{1/2} \leq C'\sqrt{\mathcal{D}}.$$

The gap scores have bounded second moments by page 7. Consequently

$$|b - 3t| \leq C\sqrt{\mathcal{D}}, \quad d \geq 2b - 1 \geq 6\delta - C'\sqrt{\mathcal{D}}. \quad (8)$$

### Why the exponent is five

If the last error in (8) exceeds  $3\delta$ , then  $\mathcal{D} \geq c\delta^2$ , already enough. Otherwise  $d \geq 3\delta$ . Remove the event where either short gap lies in  $(1 - \ell, 1)$ , with  $\ell = d/[4(1 + \sqrt{J})]$ . The bounded marginal density leaves probability at least  $d/2$  with both gaps at most  $1 - \ell$ . On that event  $h(X)h(Y) \geq c\ell^4$ . By (7),

$$\mathcal{D} \geq c'd^5 \geq c''\delta^5. \quad (9)$$

The estimate  $\mathcal{D} \geq c'd^5$  itself holds in either case. The constants are uniform for  $t$  in a fixed small right neighborhood.

A positive fraction of particles must have two short adjacent gaps. The least expensive place to put those gaps is near the visibility boundary, where each score vanishes quadratically. The two squared-distance factors and the probability of the event give the fifth power.

<!-- page 9 -->

## 09 / A MATCHING CONSTRUCTION

## Joining pairs into triples at small cost

Here is a cell construction valid for several gap profiles. In normalized coordinates prescribe the short right-gap density  $p(x)$  of mass  $b = (1 + d)/2$ . Require  $\int_0^1 (1 - x)p(x) \, dx = t$  and let  $0 < d < 1/3$ . A triple cell has successive internal gaps  $x, y$  whose joint measure per tagged site is

$$v(x, y) = \frac{2d}{\ell^2} \mathbf{1}_{\{0 < x, y < 1, x+y > 2-\ell\}}, \quad n(x) = \int_0^1 v(x, y) \, dy = \frac{2d}{\ell^2} (x - 1 + \ell)_+.$$
Here  $0 < \ell < 1$  and  $\int n = d$ . A pair cell has one internal gap with measure  $p - 2n$  per tagged site. Assume  $p \geq 2n$ . These are valid rates because  $2(b - 2d) + 3d = 1$ . Normalize both measures by their combined mass to sample independent cells. Separate cells by a unit gap and stationarize as on page 7. The mean gap is  $1 - t$ . The profiles below vanish quadratically at zero, giving (1).

## The boundary flux cancels

The two outside particles of a triple cannot see one another, since  $x + y > 1$ . Each orientation of a single neighbor has density  $p - n$ . A central particle sees the configuration  $\{-x, y\}$  with density  $\nu$ . For a test write  $f_-(x) = f(\delta_{-x})$ ,  $f_+(y) = f(\delta_y)$  and  $B(x, y) = f(\delta_{-x} + \delta_y)$ . Its derivative in the double view is  $(-\partial_x + \partial_y)B$  in the directional sense. The density  $\nu$  is constant along these lines. Integration along each line of fixed  $x + y$  gives

$$\iint \nu DB = \int_0^1 n'(x) [f_-(x) - f_+(x)] dx.$$

Indeed the endpoints are at  $y = 1$  and  $x = 1$ . Adding the single-view term  $\int (p - n)(f'_+ - f'_-)$  and integrating by parts leaves  $\int p'(f_- - f_+)$ . Thus a score is zero on the double view and  $\pm p' / (p - n)$  on the two single views. In particular

$$J \leq 2 \int_0^1 \frac{p'^2}{p-n}. \quad (10)$$

## Use the eigenfunction from page 6

For  $t = 1/6 + \delta$  set  $d = 6\delta$ ,  $p = 3t g$ ,  $\ell = 16d$ . For sufficiently small  $\delta$ ,  $n \leq 1/8$  and  $p \geq 1/2$  on its support since  $g(1) > 1$ . The mean constraint follows from (6). With  $h = p'/p$ ,

$$2 \int \frac{p'^2}{p-n} - 8\lambda_0 t = 2 \int h^2 \frac{p^n}{p-n} \leq C \ell^4 d = O(\delta^5).$$

Together with (9) this proves the fifth-power law for  $F$ . Since  $t - 1/6 = (R - 6/5)/[(6/5)R]$  and  $m(R) = F(t)/R^2$ , the same order holds in the physical radius.  $\square$ 

<!-- page 10 -->

## 10 / BEYOND THE ENDPOINT

## Pairs alone cannot become optimal again

## Isolated particles disappear

Suppose  $t \geq 1/6$  and a minimizer has isolated fraction  $a > 0$  under Palm sampling. At the endpoint this contradicts page 7. For  $t > 1/6$  first symmetrize by reflection. The result is still a minimizer with the same  $a$  by convexity. Its score can be chosen antisymmetric, hence zero on the empty view. Indeed the test span sees only the open window, and reflecting changes the sign of the derivative.

Replace each isolated point independently by either no site or a pair with internal density g, with equal probabilities. In the stationary gap sequence replace its outgoing unit gap by either the empty word or the two gaps (V, 1). The gap entering a run of isolated sites is one, so all retained nonisolated views are unchanged. There is one output site per input site in expectation. To stationarize the output index, average a mark summed over all outputs of the input tag, dividing by this mean. A shift by one output leaves the law invariant by cancellation of end terms over long blocks of inputs. The output is bi-infinite almost surely, including on all-isolated components.

The new mean reduction is  $t + a/6$  and the cost is at most  $F(t) + 8\lambda_0 a/6$  by the score of page 7. More explicitly the old score restricted off the empty view represents the retained derivative. Combine it with the new pair score by conditional expectation given the output view, and use Jensen. But the convex function  $F(t) - 8\lambda_0 t$  vanishes at  $1/6$  and is strictly positive afterwards, so it is strictly increasing there. This is a contradiction.

## If all components are pairs

This would force  $b = 1/2$  and  $t < 1/2$ . For one orientation let  $p$  be the short-gap density and  $\psi = \sqrt{2p}$ . Single-view tests give  $p'$  equal up to sign to the score times  $p$ , hence  $J \geq 2 \int p'^2/p = 4 \int \psi'^2$ . The square root lies in  $H^1$  by regularization, and  $\psi(0) = 0$  by (1) and the crossing bound on page 6. We require  $\int \psi^2 = 1$  and  $\int (1-x)\psi^2 = 2t$ . Conversely any smooth positive interior profile with zero at 0 meeting these constraints gives a paired competitor of this cost by the orientation cancellation on page 7.

The minimum of this one-dimensional energy is attained by a nonnegative  $\psi$ , by compactness in  $H^1$  weakly and in  $L^2$  strongly. Feasibility follows by varying smooth normalized bumps. Lagrange multipliers give

$$-\psi'' = [A(1-x) + B]\psi, \quad \psi(0) = 0, \quad \psi'(1) = 0.$$

The two constraint gradients are independent since  $1 - x$  is nonconstant on every set of positive measure. The solution is smooth and positive on  $(0, 1]$  by uniqueness. Positivity makes it the lowest eigenfunction for the potential  $-A(1 - x)$ . Comparing its Rayleigh quotient with  $\varphi$  for both potentials and adding gives  $(A - \lambda_0)(2t - 1/3) \geq 0$ . Equality of  $A$  and  $\lambda_0$  would force identical normalized profiles. Thus  $A > \lambda_0$  and  $B < 0$  by testing with  $\varphi$ .

<!-- page 11 -->

## 11 / INSTABILITY OF PURE PAIRING

## A competing law and growing components

## A strict variation

For the optimal paired profile of page 10 put  $p = \psi^2/2$ ,  $h_p = p'/p$ . Then  $h_p(1) = 0$ . Choose a smooth signed function  $v$  supported strictly inside  $(0, 1)$  with  $\int v = 1/2$  and  $\int (1-x)v = 0$ , using two disjoint bumps with distinct means. Use (10) with  $p_d = p + dv$  and  $n = dn_1$  for a fixed small  $\ell$ . The mass and mean constraints hold, and  $p_d \geq 2n$  for sufficiently small  $d > 0$  because  $p$  is positive on both supports. Differentiating the upper bound at zero gives

$$\frac{d}{dd} \Big|_0 2 \int \frac{p_d'^2}{p_d - dn_1} = 2 \int (2h_p v' - h_p^2 v + h_p^2 n_1)$$

$$= 4B + 2 \int h_p^2 n_1.$$

The last step uses  $-2h'_p - h_p^2 = 4[A(1-x) + B]$ . The probability density  $n_1$  is supported within  $\ell$  of one, so the derivative is negative for small  $\ell$ . This contradicts optimality of pairs for every  $t > 1/6$ .  $\square$ 

Consequently every optimizer past  $6/5$  has a positive fraction  $d$  of sites with two short adjacent gaps. With no isolated sites  $d = 2b - 1$ . By (8) and the matching upper bound,

$$d = 6(t - 1/6) + O((t - 1/6)^{5/2}).$$
This is a statement about the middle sites of runs. It does not constrain every growing component to have exactly three particles.

## How large must connected groups become?

Return to original units. Let  $q_R = \mathbb{P}^{10}(G_+ \geq R)$ , where  $G_+$  now denotes a physical gap. At an optimizer the only possible separating gap is exactly  $R$ . For  $0 < a < R$ , a void interval of length  $a$  has probability  $\mathbb{E}^{10}(G_+ - a)_+$  by integrating possible left endpoints within each gap. Page 5 rules out an empty component of the process. By the estimate on page 12,

$$(R - a)q_R \leq \mathbb{P}(N_a = 0) \leq \frac{3}{2a^2}.$$

Choosing  $a = 2R/3$  gives  $q_R \leq 81/(8R^3)$ . For a tagged component of size at most  $k$ , some separating gap occurs among the next  $k$  gaps. Index stationarity and a union bound give

$$\mathbb{P}^{10}(\text{component size} \leq k) \leq \min\{1, 81k/(8R^3)\}. \quad (11)$$

This holds for R > 1 and every optimizer. Infinite components are allowed. In particular a sequence of bounded-size cluster models cannot stay optimal as the observation radius grows.

<!-- page 12 -->

## 12 / EXCLUSION CONTROLS DENSITY

## A localized energy inequality

Work in original units. On an interval  $A$  of length  $a \leq R$  use the mixed state of page 3 with one-particle operator  $\gamma$ . Its kernel in the  $n$ -particle sector is  $n \int \Psi_n(x, \mathbf{z}) \overline{\Psi_n(y, \mathbf{z})} d\mathbf{z}$ , averaged over counts. Its diagonal is one. Antisymmetry implies  $0 \leq \gamma \leq 1$ , since occupation of a normalized orbital is a projection. This bound holds for every normalized fermion state below. For a real Lipschitz function  $\chi$  vanishing at the endpoints,  $0 \leq \chi \leq 1$ , write  $T = \int_A \chi^2 > 0$ ,  $Y = \sum_{x \in X \cap A} \chi(x)^2$ . Use  $e_{\tilde{\xi}}(x) = e^{2\pi i x \tilde{\xi}}$ . For any such state set  $n(\tilde{\xi}) = \langle \chi e_{\tilde{\xi}}, \gamma \chi e_{\tilde{\xi}} \rangle$ . Then  $n \leq T$ ,  $\int n = \mathbb{E} Y = u$ , and filling the lowest frequencies first gives

$$16\pi^2 \int \xi^2 n(\xi) \, d\xi \geq I_* u^3 / T^2. \quad (12)$$

Parseval on the zero-extended slices  $\chi(x_i)\Psi_n$  gives the left side as four times the kinetic integral of these slices. In the original state  $u = T$ . The cross term pairs  $\chi\chi'$  with the derivative of the constant density, so (3) bounds this expression by  $TI_R + 4 \int |\chi'|^2$ .

## A void reduces the available occupation

For the original state,  $n \leq (1 - \mathbb{P}(N_a = 0))T$  because the vacuum contributes zero. Repeating (12) with this smaller cap and  $\chi$  a Dirichlet sine on  $A$  gives

$$\frac{I_*}{(1 - \mathbb{P}(N_a = 0))^2} \leq I_R + \frac{4\pi^2}{a^2}. \quad (13)$$

At an optimizer  $I_R \leq I_*$  by (5), yielding  $\mathbb{P}(N_a = 0) \leq 3 / (2a^2)$ . Also, taking  $a = R$  and using the smallest odd  $N > R$  in (5) proves for  $R \geq 1$ 

$$\frac{I_*}{(R+2)^2} \leq I_* - m(R) \leq \frac{4\pi^2}{R^2}.$$

## A noisy observation of the weighted count

At an optimizer let  $Z = Y + G$  with  $G$  independent standard normal. Multiply every sector amplitude by  $\sqrt{\phi(z - Y)}$  with  $\phi$  the normal density. Normalize at each  $z$  with the conditional sector weights, then average (12) over  $Z$ . The mean mass at  $z$  is  $u_z = \mathbb{E}[Y \mid Z = z]$ . On the kinetic side the mixed derivative terms from the normal weight integrate to zero. Its Fisher integral is one, so the extra cost is  $\mathbb{E} \sum_i \chi(x_i)^2 |\partial_i Y|^2 = 4 \int \chi^4 |\chi'|^2$ . Thus  $I_* \mathbb{E} u_Z^3 / T^2 \leq I_* T + 8 \int |\chi'|^2$ . Using  $u^3 \geq T^3 + 3T^2(u - T) + 2T(u - T)^2$  and estimating  $Y$  by  $Z$  with mean squared error one gives

$$\text{Var } Y \leq 1 + (3/\pi^2) T \int |\chi'|^2. \quad (14)$$

<!-- page 13 -->

## 13 / ORGANIZATION ON INCREASING SCALES

## A sequence of observable crossings

A uniform count variance bound

For an optimizer and  $1 \leq a \leq R$ ,

$$\sqrt{\text{Var} N_a} \leq B(a) := 5 + 6\lceil \log_2 a \rceil. \quad (15)$$

Start with a cutoff  $\chi$  equal to one in the middle of  $[0, a]$ , rising as  $\sin(\pi x/(2w))$  within width  $w = a/4$  of the left endpoint, reflected at the right. Since  $T \leq a$  and  $\int |\chi'|^2 = \pi^2/a$ , (14) gives standard deviation at most 2. The residual weight at either end is  $r_w(x) = \cos^2(\pi x/(2w))$  on  $[0, w]$ , zero beyond. Split it as  $r_w - r_{w/2}$  plus  $r_{w/2}$  repeatedly until width at most one.

The square root of each difference vanishes at both ends and is Lipschitz with constant at most  $3\pi/(2w)$  at its current width  $w$ . On the first half it equals  $\sin v \sqrt{3 - 4 \sin^2 v}$  with  $v = \pi x/(2w)$ , and on the second it equals  $\cos v$ . Thus (14) bounds the standard deviation by 3 per end per step. Each final remainder has second moment at most  $5/3$  by (4). The triangle inequality for centered variables gives (15).

## An integer sequence with a precise meaning

Choose a typical particle and place an interval of length R around it, with the position of the tag uniform in the interval. Its expected number of other sites is

$$C_R(P) = \mathbb{E}^{10} \sum_{x \in \eta} (1 - |x|/R)_+ = \frac{\mathbb{E}_P[N_R(N_R - 1)]}{R} = R - 1 + \frac{\text{Var} N_R}{R}. \quad (16)$$

The middle equality follows by Campbell. All minimizers therefore have  $R - 1 \leq C_R(P) \leq R - 1 + B(R)^2/R$ .

For every integer  $k \geq 1$  some radius has a minimizer with  $C_R(P) = k$ . Indeed the minimizing sets are convex and compact, and the graph is closed by pages 4–5. In (16) the count expectation is continuous along converging laws and radii by the third moments in (4) and absence of endpoint atoms. Thus the attainable means at each radius form a compact interval. If  $k$  were skipped, the alternatives *all below* and *all above* would be disjoint open sets separating  $[1, k + 2]$ . Both occur at its ends by page 7 and (16).

Every such crossing lies at  $R = k + 1 - O(\log^2(k)/k)$  as  $k \rightarrow \infty$ . Indeed  $R \leq k + 1$  and  $k + 1 - R \leq B(R)^2/R$ , forcing  $R \rightarrow \infty$  and then  $R \sim k$ . The crossing ranges are disjoint for all sufficiently large  $k$ . These are crossings of a specified mean. They imply neither a jump of the minimizing law nor a new singularity of the energy at each integer.

<!-- page 14 -->

## 14 / THE LARGE-RADIUS LIMIT

## Why exclusion selects the filled band

Let  $R \rightarrow \infty$  and let  $P_R$  be any family with  $I_R(P_R) \leq m(R) + o(1)$ . We prove local convergence independently of the quantitative comparison in the earlier stability paper. Take the single state of page 3 on  $A = (-R/2, R/2)$ . Extend it to line Fock space with vacuum outside  $A$ . Put

$$\chi(x) = \cos(\pi x/R) \mathbf{1}_A(x), \quad T = R/2, \quad n_R(\xi) = T^{-1} \langle \chi e_{\xi}, \gamma \chi e_{\xi} \rangle.$$

Here  $\gamma$  is the one-particle operator in  $A$ . By page 12,  $0 \leq n_R \leq 1$ ,  $\int n_R = 1$ , and  $16\pi^2 \int \xi^2 n_R \leq I_* + o(1)$ . Put  $B = [-1/2, 1/2]$ . The difference from the minimum is exactly

$$16\pi^2 \int |\zeta^2 - 1/4| |n_R - \mathbf{1}_B| \, d\zeta.$$

This tends to zero. Discarding narrow strips around the two endpoints, then shrinking the strips using  $|n_R - \mathbf{1}_B| \leq 1$ , gives  $\|n_R - \mathbf{1}_B\|_1 \rightarrow 0$ .

## Averaging the origin without modifying particle positions

Let  $V_a f(x) = f(x - a)$ . View the extended state from  $a$  by testing it on  $V_a f$  for each test orbital  $f$ . Average with probability density  $\chi(a)^2/T$  on the line. Write  $\omega_R$  for this mixed state. Its one-particle quadratic form differs by  $o(1)$  for each fixed compactly supported  $f$  from

$$T^{-1} \int_{\mathbb{R}} \langle \chi V_a f, \gamma \chi V_a f \rangle \, da = \int_{\mathbb{R}} |\widehat{f}(\xi)|^2 n_R(\xi) \, d\xi. \quad (17)$$

The equality follows by Parseval in  $a$  after diagonalizing  $\gamma$ , with  $\widehat{f}(\xi) = \int f(x)e^{-2\pi ix \xi} \, dx$ . To estimate the difference, replace  $\chi V_a f$  by  $\chi(a) V_a f$ . For support in  $[-L, L]$  their squared difference in  $L^2(da \, dx/T)$  is at most  $L^2 \|\chi'\|_2^2 \|f\|_2^2/T$  by the translation inequality. Both vectors have norm  $\|f\|_2$  in this space. Use  $0 \leq \gamma \leq 1$ .

By polarization and density the limiting covariance is the orthogonal Fourier projection onto  $B$ . On the other hand for a fixed target interval  $J$ , the fraction of shifts with  $a + J$  crossing the boundary of  $A$  tends to zero. For all other shifts the measured positions in  $J$  have exactly law  $P_R|_J$  by stationarity.

The identity (17) controls only one-particle data. Its limiting covariance being a projection is the extra property that fixes the higher correlations. The finite-radius covariance itself is not required to determine the state.

<!-- page 15 -->

## 15 / THE LARGE-RADIUS LIMIT

# From one orbital to every local probability

## A projection fixes the entire fermion state

The canonical anticommutation relations are  $\{c(f), c(g)^*\} = \langle f, g \rangle$  and  $\{c(f), c(g)\} = 0$ , with  $c$  antilinear. Use annihilators  $c$  outside  $B$  and creators  $c^*$  inside  $B$  as excitation annihilators  $b$ , conjugating the input for holes. By (17) every fixed excitation mode has  $\omega_R(b^*b) \rightarrow 0$ .

Expand any finite product of fields into these modes, then move all excitation creators to the left by the anticommutation relations. Each nonconstant ordered product has expectation tending to zero by Cauchy–Schwarz, using its leftmost creator or rightmost annihilator. Only the vacuum contractions remain. They give the filled-band state. Its position law has the determinant densities with kernel  $S(x - y) = \int_B e^{2\pi i(x-y)\xi} d\xi$  by the fermion determinant formula [L]. This proves convergence on the field algebra by norm approximation.

## Why the convergence holds in total variation

For a fixed bounded interval  $J$ , condition the average in (17) on the good shifts  $a + J \subset A$ . The discarded mass is  $o(1)$ , so this does not alter convergence on the local field algebra. The reduced states on interval Fock space have uniformly bounded Neumann kinetic energy, at most  $|J|I_R(P_R)/4$  by (3). Indeed in each sector fix the outside labels and integrate the squared derivatives of the remaining coordinates. Summing the sectors gives precisely the restricted derivative integral. The same formula follows by expanding the interior coordinates in Neumann cosine modes.

The many-fermion Neumann operator has finite-rank spectral projection  $Q_M$  below any fixed energy  $M$ . Its modes have energies  $(\pi j/|J|)^2$  for  $j \geq 0$ , occupied at most once. Thus a local density matrix  $\sigma$  has  $\text{Tr}((1 - Q_M)\sigma) \leq C_J/M$ . Cauchy–Schwarz on the two cross blocks gives  $\|\sigma - Q_M\sigma Q_M\|_1 \leq 2\sqrt{C_J/M} + C_J/M$ . Finite-dimensional compactness yields trace-norm precompactness. A trace-norm limit is fixed by its expectations on the local field algebra, which acts irreducibly in Fock space. Hence all subsequences give the filled-band restriction, normal there since the compressed projection has finite trace  $|J|$ .

Position measurement cannot increase trace distance. The good shifts have exactly the target law. We have proved

$$d_{\text{TV}}(P_R|_J, \text{Sine}_2|_J) \longrightarrow 0. \quad (18)$$

In particular,  $I_\infty \geq I_*$  by (13), and page 4 gives attainment by  $\text{Sine}_2$ . Any other law attaining it would be a constant near-minimizing family in (18), so must coincide with  $\text{Sine}_2$ .

This argument works for fixed intervals and needs no factorization of the input process. It also implies local total variation convergence of the reduced Palm laws by Campbell. Use a unit interval of possible tags, truncate their count, apply (18) on the enlarged interval, then remove the truncation by (4).  $\square$ 

<!-- page 16 -->

## 16 / ALL INTERMEDIATE RADII

## A finite optimization hierarchy for the minimum

Here is a characterization of  $m(R)$  for every finite  $R \geq 1$ , including the range where there is no closed formula in this paper. It uses finite linear programs with a proved limit. The number of variables grows rapidly. The convergence proof gives no practical stopping rule for tight accuracy.

## A compact class in normalized coordinates

Fix  $R$  and put  $C = 16 + 66R^2$ . Optimize on stationary gap sequences in  $[0, 1]^\mathbb{Z}$  with

$$\mathbb{E}G_0 \leq 1/R, \quad \mathbb{E}G_0^{-2} \leq C, \quad (19)$$

where zero has infinite cost. No minimizing law is lost. Indeed concavity gives  $\varphi(x) \leq x\varphi'(0)$ , hence  $\varphi'(x) \geq (1 - 4x^2)\varphi'(0)$  from the equation on page 6. Thus  $h(x) \geq 1/x$  for  $0 < x \leq 1/4$ . The bound on  $\mathbb{E}h^2$  on page 7 and  $5R^2I_* < 66R^2$  prove (19) for optimal laws, including the unit lattice at  $R = 1$ .

Conversely the inverse moment excludes zero gaps. For either direction let  $S_n$  denote the sum of the first  $n$  gaps. By convexity,

$$\mathbb{P}(S_n \leq r) \leq r^2 \mathbb{E} S_n^{-2} \leq Cr^2/n^2.$$

The mean number of visible points within distance  $r$  of the tag is therefore  $O(r^2)$  at small  $r$ . Campbell gives (1) after stationarizing and adjusting intensity as on page 5. The class (19) is compact under weak convergence of sequence laws by lower semicontinuity.

A countable list of tests

Enumerate finite sums  $f_j$  of

$$\int v(u) \prod_{x \in \eta} w(x + u) \, du,$$

with continuous rational piecewise linear profiles on finite rational partitions,  $v$  compactly supported,  $0 \leq w \leq 1$  and  $w = 1$  off a compact set. Require  $\text{supp}(1 - w) - \text{supp } v \subset (-1, 1)$  for each summand. Use  $-v'$  for differentiation. These tests give the same supremum. Approximation of  $v$  and its derivative in  $L^1$  by smooth profiles preserves the strict support margin. Conversely the products form a multiplicative family including constants and separating finite configurations on each smaller window. Their generated sigma field contains the spatial integrals of continuous compact functions, for instance by approximating exponential products and taking logarithms. The bounded functional monotone class theorem gives density of the span in  $L^2$  of any finite law on the smaller window. Use the mixture of translated Palm laws weighted by  $|v| + |v'|$  as on page 6, with a slightly enlarged support inside the margin. Rational coefficients and piecewise linear approximation of the smoothing kernel finish the approximation.

For test  $j$  put  $A = \sum \|v\|_1$ ,  $B = \sum \|v'\|_1$  over its summands. Write  $A', B'$  for the same sums with each term multiplied by the Lipschitz constant of its own  $w$ . Put  $M_j = 2B + A^2$  and  $K_j = 2B' + 2AA'$ . Then  $Z_j = 2Df_j - f_j^2$  has absolute value at most  $M_j$  and is Lipschitz with constant  $K_j$  for the sum of matched site displacements by telescoping the products.

<!-- page 17 -->

## 17 / ALL INTERMEDIATE RADII

## Finite bounds that converge to the answer

At level  $n$ , use only the nearest  $n$  gaps on either side of the tag, in their natural order. Let  $Z_{j,n}$  be the value using the resulting  $2n$  sites in place of the full configuration. The probability that the truncation matters is at most  $2C/n^2$  by page 16. Round each retained gap upwards to the grid  $\{1/n^4, 2/n^4, \dots, 1\}$ . The total displacement of the  $2n$  sites is at most  $n(n+1)/n^4$ . The total error is bounded by

$$e_{j,n} = \frac{4CM_j}{n^2} + \frac{n(n+1)K_j}{n^4}. \quad (20)$$

**Finite linear program.** Use a probability vector  $\pi$  on grid words of length  $2n$ . Require equality of its prefix and suffix marginals of length  $2n - 1$ . Impose  $\mathbb{E}_\pi G_0 \leq 1/R + n^{-4}$  and  $\mathbb{E}_\pi G_0^{-2} \leq C$ . Minimize  $z \geq 0$  under the constraints

$$z \geq \mathbb{E}_\pi Z_{j,n} - e_{j,n}, \quad 1 \leq j \leq n.$$

Denote the value by  $a_n(R)$ . For rational  $R$  all coefficients are rational, since each integrand on a word is piecewise polynomial with rational breakpoints. Then

$$m(R) = R^{-2} \lim_{n \rightarrow \infty} a_n(R) = R^{-2} \sup_{n \geq 1} a_n(R). \quad (21)$$

## Proof of the limit

Round an optimizing Palm sequence from page 16. Stationarity persists, the inverse moment can only decrease and the mean increases by at most  $n^{-4}$ . Equation (20) shows  $a_n(R) \leq F(t)$ . Taking running maxima gives increasing lower bounds.

Conversely extend an optimal word vector to a stationary Markov sequence on overlapping words. At a prefix of positive mass the transition appends the last symbol with its conditional probability. The prefix-suffix equality is exactly invariance of the context distribution. Zero-mass contexts can be ignored. Take a subsequential weak limit of these sequence laws along the lower limit of  $a_n(R)$ . It satisfies (19).

For each fixed  $j$ , the expected  $Z_j$  passes to the limit. First truncate at a fixed depth  $k$ , where the function of the gaps is continuous even for coinciding sites if multiplicities are retained. The expectation error is bounded by  $4CM_j/k^2$  uniformly. Now let  $k \rightarrow \infty$ . The error from the original depth  $n$  and the slack  $e_{j,n}$  both vanish for this fixed  $j$ . Hence the limiting expectation is at most  $\liminf a_n(R)$ . Take the supremum over  $j$  and use the feasible reconstruction on page 5. This proves (21).  $\square$ 

The finite grid sequences themselves may have infinite information. The certification is a lower bound from each finite program and the limiting equality, without a claim that the finite optimizers are feasible upper bounds.

<!-- page 18 -->

## 18 / REPRODUCIBLE CHECKS

## Testing the fifth power without subtracting close numbers

The best explicit check here concerns the law constructed on page 9. Its normalized cost is the right side of (10). Indeed its displayed score is measurable in the open visible window. The test span is dense in that window's  $L^2$  by continuous local approximation on increasing compact subwindows followed by translation mollification. Thus the score represents the functional with its actual squared norm.

Write  $D_{\text{tr}} = J_{\text{trial}} - 8\lambda_0 t$ ,  $d = 6(t - 1/6)$ ,  $\ell = 16d$  and  $Z = \int_0^1 \varphi^2$ . In the last integral on page 9 set  $x = 1 - \ell u$  and  $n = (1 - u)/8$ . Then

Dtr d 5 = 4 · 164λ 2 0 Z 1 0 u 4 (1 − u) K(ℓu) 2 p(1 − ℓu) − n p(1 − ℓu) du, K(y) = 2 R 1 0 vBλ0 Bλ0 (y) (yv) dv .

This follows by integrating  $B'_{\lambda_0}(y) = -\lambda_0 y B_{\lambda_0}(y)$ . Thus the ratio has a finite positive limit with  $K(0) = 1$  and  $p(1) \rightarrow 1/(2Z)$ . For  $d \leq 1/64$ , put  $f_0 = 1 - \lambda_0 \ell^3/6$ . Then  $f_0 \leq B_{\lambda_0}(\ell u) \leq 1$  and  $1 \leq K(\ell u) \leq 1/f_0$ . With  $b = (1+d)/2$ , the factor  $n/p$  lies between  $Z(1-u)/(8b)$  and  $Z(1-u)/(8bf_0^2)$ .

## Rational enclosures for the trial family

The verifier brackets  $\lambda_0$  by alternating sums and  $Z$  by integrating squared polynomial bounds. It sums a geometric expansion of  $1/(1 - c(1 - u))$  against  $u^4(1 - u)$  using exact beta integrals and a tail bound. All numbers in the last column are rounded outwards.

| d       | Dtr(d)/d 5 numerically | Dtr(d)/Dtr(d/2) enclosed |
|---------|------------------------|--------------------------|
| 1/64    | 567017.0905            | [31.8180, 33.4001]       |
| 1/256   | 561393.4895            | [31.9944, 32.0185]       |
| 1/1024  | 561378.2970            | [31.9992, 31.9997]       |
| 1/65536 | 561401.9981            | [31.9999886, 31.9999887] |

The limiting coefficient is between 561402.39780 and 561402.39781 for this choice of  $\ell$  and this parameter  $d$ . The optimum has a two-sided fifth-power bound. Its leading coefficient and the existence of a limiting ratio are separate questions.

A second computation uses a hypergeometric representation at 70 decimal digits and compares full integration followed by subtraction against integration of the correction alone. Relative discrepancies were below  $10^{-42}$  in the five tested cases. The exact script also checks 675 monomial flux identities on triangles. These tests do not establish the universal lower bound or the limiting quantum argument.

<!-- page 19 -->

## 19 / THE CONNECTION AND ITS LIMITS

## A connected family of optimizers

Let  $\mathcal{M}_R$  be the set of minimizing stationary laws. Include  $R = \infty$  with  $I_\infty$  and give radii in  $[1, \infty]$  the coordinate  $t = 1 - 1/R$ . The graph

$$\mathcal{G} = \{(t, P) : P \in \mathcal{M}_R, 1 \leq R \leq \infty\}$$

is compact and connected in the product of this coordinate and weak convergence of point process laws. Indeed (4) gives compactness along sequences. Lower semicontinuity and continuity of m from pages 4–5 and 12 give closedness. Each fiber is nonempty and convex by mixing. A separation into two nonempty compact pieces would project to disjoint compact sets covering [0, 1], since no connected fiber can meet both. This is impossible.

At R = 1, (7) with zero cost forces both unclipped gaps to be at least one. Their mean is at most one, so the optimizer is uniquely the uniformly shifted unit lattice. The opposite endpoint is uniquely Sine2 by page 15. Thus the graph connects these two laws, including at radii of possible nonuniqueness. Connectedness by itself gives no continuous single-valued choice of optimizers.

## What the argument leaves open

Intermediate radii. Equation (21) specifies the value by a convergent hierarchy. A closed formula and a classification of all optimizing laws past 6/5 remain open. A regime consisting exclusively of triples is not inferred from the successful triple trial law.

Subsequent transitions. The end of pairing has a genuine singularity. The cost equals the paired formula on the left and differs by two-sided fifth-power bounds on the right. A two-sided Taylor expansion through order five is therefore impossible. The later crossings on page 13 concern a mean, and do not show further singularities.

Universality. The proof of (18) is for each fixed interval and also allows near-minimizers. The earlier draft How far must a particle see? proposes rates on growing intervals. No such estimate is required here. Applying this framework to arithmetic data would require separate information estimates for those data.

## Context and references

This draft continues An exact threshold for Palm information and How far must a particle see? The sign transformation and the relation of free fermions to determinants are established methods. The variational identification by log-gas free energy [E] concerns a different functional. Priority for the claims here has not been established.

[G] M. Girardeau, Relationship between systems of impenetrable bosons and fermions in one dimension (1960). [C] F. D. Cunden, F. Mezzadri and N. O’Connell, Free fermions and the classical compact groups, arXiv 1705.05932.

[L] E. Lytvynov, Fermion and boson random point processes as particle distributions of infinite free Fermi and Bose gases of finite density, arXiv math-ph/0112006. [E] M. Erbar, M. Huesmann and T. Leblé, The one-dimensional log-gas free energy has a unique minimiser, arXiv 1812.06929.
