<!-- Converted from LOCAL_STABILITY_OF_FERMI_SEAS_AND_THE_SINE_PROCESS.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## 01 PRINCIPAL RESULTS

## Local stability of Fermi seas

## and the sine process

How much can an entire local probability law change at low energy?

Consider a stationary point process of intensity one on the line. Move a typical point to zero and delete it. The Fisher information I for translating the remaining configuration measures the detectability of the vacancy. We propose a sharp stability theorem for the sine process as the minimizer under the hypotheses on page 2. How far can we look before near-minimality ceases to guarantee universality?

**Proposed sharp answer.** For any of three observations of size  $L$ , including the entire configuration on an interval and the next  $L$  gaps, the largest possible total variation error from the sine law at information excess at most  $\delta$  is

$$\sup_{\delta(P) < \delta} d_L(P, S) \asymp \min\{1, L\sqrt{\delta}\}$$

The constants are independent of both parameters for  $L$  sufficiently large. In particular the full local law converges uniformly for  $L = o(\delta^{-1/2})$ . At the threshold the obstruction can already be seen with a bounded statistic of particle positions.

## A more general quantum question

We study arbitrary particle-number preserving states near a filled set of Fourier modes. Far from the Fermi surface we replace a few wave packets per momentum cell. Close to it we compare a correlated state to the Gaussian state with the same one-particle matrix. The proposed results include the following.

• For fixed windows in any dimension, a regularized particle–hole susceptibility determines the worst local trace norm error up to constants under explicit hypotheses. A single small void event gives the matching worst-case order.  
• For spherical Fermi seas this yields the square-root energy rate in dimensions at least two, with a finite-size correction. In one dimension a logarithmic loss is possible for inhomogeneous states. We isolate the entire loss in a single oscillatory amplitude.  
• In one dimension the square-root rate holds without the logarithm for translation-invariant states, with linear dependence on window length. We construct matching point processes using coherent pairs of particle–hole excitations.

Reading guide. Theorems A, B and C are stated on pages 2, 4 and 14. Pages 32–36 give consequences for circular Dyson motion and the energy response to weak local interactions. Pages 39–40 give reproducible finite examples.

Status. Research manuscript, 14 December 2026. These are proposed proofs for independent review. Background results and the parts requiring particular scrutiny are identified at the end. No priority claim is made.

<!-- page 2 -->

## 02 THE POINT PROCESS PROBLEM

## Two parameters and three observations

Let  $P$  be a stationary law of locally finite counting measures  $X$  on  $\mathbb{R}$  of intensity one. Define its reduced Palm law  $P^0$  by

$$\mathbb{E}_P \sum_{x \in X} F(x, \tau_{-x}(X - \delta_x)) = \int_{\mathbb{R}} \mathbb{E}^0 F(x, \eta) \, dx,$$

$$\zeta \in X$$

where  $\tau_t$  translates points to the right by  $t$ . Write  $D$  for differentiation of the test under  $\eta \mapsto \tau_t \eta$  at zero. Use real finite sums of  $f(\eta) = \int a(t) H(\tau_t \eta) dt$  for smooth compactly supported  $a$  and bounded continuous local  $H$  in the vague topology. Thus  $Df = - \int a'(t) H(\tau_t \eta) dt$ . Put

$$I(P) = \sup_c (2\mathbb{E}^0 Df - \mathbb{E}^0 f^2), \quad \delta(P) = I(P) - 4\pi^2/3.$$
Throughout the classical problem require  $I(P) < \infty$  and

$$P^0\{\eta[-r, r] > 0\} = o(r) \quad (r \downarrow 0). \quad (1)$$

The latter condition excludes collisions and rules out the Poisson example with zero information. Let  $S$  denote the determinantal point process of kernel  $\sin(\pi(x - y))/(\pi(x - y))$ . For any integer  $L \geq 1$  use one of these distances, with  $d_{\text{TV}}(\mu, \nu) = \sup_A |\mu(A) - \nu(A)|$ .

- •  $d_L^{\text{pos}}$  compares  $P$  and  $S$  on  $[-L, L]$ .
- •  $d_L^{\text{root}}$  compares  $P^0$  and  $S^0$  on  $[-L, L]$ .
- •  $d_L^{\text{gap}}$  compares the joint laws of the first  $L$  consecutive gaps to the right of the typical particle, starting with the gap from zero.

**Theorem A.** We have  $\delta(P) \geq 0$ , with equality exactly for  $S$ . For each choice of observation and all integers  $L \geq L_0$ ,  $\delta > 0$ ,

$$c \min(1, L\sqrt{\delta}) \leq \sup_{P: \delta(P) \leq \delta} d_L(P, S) \leq C \min(1, L\sqrt{\delta}). \quad (2)$$

The class in the supremum is as above. The upper bound holds for all  $L \geq 1$ . The same example gives the three lower bounds.

The earlier working paper [2] proposed an upper bound with an extra  $\sqrt{\log(2 + L)}$  and sharpness of the power at a fixed size. Here both parameters vary. We give the arguments needed for (2) independently of the conclusions of [2].

## Relation to the regularized deficit

The companion log-gas draft [6, page 21] proposes the identity  $\Delta_2 = I - 4\pi^2/3$  and derives (1) from finite regularized deficit. Under that identification the same upper bound reads  $CL\sqrt{\Delta_2}$ . The proof of Theorem A below works directly with the translation score and (1). Its conclusions do not depend on the regularized identity.

<!-- page 3 -->

## 03 THE QUANTUM PROBLEM

## Relative energy and the local state

On the torus of side  $T$  and volume  $V = T^d$ , the orthonormal Fourier modes are  $e_p(x) = V^{-1/2} e^{ip \cdot x}$  for  $p \in (2\pi/T)\mathbb{Z}^d$ . Write  $\mathcal{H} = L^2(\mathbb{T}_T^d)$ . Use gauge-invariant density matrices  $\omega$  on  $\bigoplus_{n \geq 0} \bigwedge^n \mathcal{H}$ , meaning block diagonal in particle number, with finite expected number. Translation invariance will be specified separately. Denote by  $\gamma$  the one-particle density matrix,  $0 \leq \gamma \leq 1$ . A filled sea  $\omega_*$  is the Slater determinant with projection  $P_*$  onto the finite set of occupied modes  $\Sigma$ . Let

$$r_p = |\gamma_{pp} - \mathbf{1}_{\{p \in \Sigma\}}|, \quad E = E(\omega) = V^{-1} \sum_p w_p r_p,$$
where  $w_p > 0$  are excitation costs. We consider finite  $E$  throughout. This is exactly the energy density above the ground state for the free Hamiltonian with eigenvalues  $-w_p$  on  $\Sigma$  and  $w_p$  elsewhere. The competing states can have arbitrary correlations within and between modes.

Let B be a fixed cube of positive side, centered at zero. Write B also for the spatial projection. Translate the input to view it at z and denote the reduced state on the Fock space of B by ωzB. Define

$$D_B(\omega, \nu) = \left( \frac{1}{V} \int_{\mathbb{T}_T^d} \|\omega_{z,B} - \nu_{z,B}\|_1^2 dz \right)^{1/2}. \quad (3)$$

Here  $\|\cdot\|_1$  denotes trace norm, and  $\|\cdot\|$  on operators denotes the largest singular value or its infinite-dimensional norm analogue. Use  $\|\cdot\|_{2,z}$  for root mean square with the same normalized measure. The distance is computed before averaging. It permits a different optimal measurement at each location. The position measurement is included. Throughout, reductions and products of even states use the fermionic tensor decomposition. All number-sector mixtures are allowed.

## Hypotheses for fixed cubes

Fix a bounded momentum cube K centered at zero and use it also for its Fourier projection.

For constants independent of T, require

$$\Sigma \subset K, \quad w_p \geq 1 \quad (p \notin K), \quad V^{-1} \#\{p : w_p \leq u\} \leq Au \quad (0 < u \leq 1). \quad (4)$$

For matching lower bounds assume in addition that both  $\Sigma$  and  $K \setminus \Sigma$  contain at least  $aV$  modes of cost at most  $A$  for some  $a > 0$ . These are the nondegeneracy hypotheses. Constants in the fixed-cube results can depend on  $A, a, B, K, d$ . We take  $T$  sufficiently large. We use  $\#K$  for the number of grid modes in  $K$  and  $|B|$  for spatial volume. No regularity in  $p$  is assumed in (4). The simplest example has  $\Sigma = \{|p| < \pi\}$  and costs  $\|p\|^2 - \pi^2$ . On an odd one-dimensional circle no momentum lies at the edge. Page 13 describes the minor adjustment for possible degeneracies in higher dimensions.

<!-- page 4 -->

## 04 A CLASSIFICATION

## The energy cost of changing a local law

At resolution  $\lambda > 0$  define the regularized particle–hole susceptibility

$$\chi_T(\lambda) = \sup_k \frac{1}{V} \sum_{\substack{p-q=k \\ p \in K \setminus \Sigma, q \in \Sigma}} \frac{1}{w_p + w_q + \lambda}. \quad (5)$$

The transfer  $k$  runs over the momentum grid. For a fixed small cube  $J \subset B$  let  $v_J(\omega; z)$  be the probability of no particles in  $z + J$ . Write  $\mathcal{G}(\gamma)$  for the gauge-invariant Gaussian state of covariance  $\gamma$ , defined on page 5.

Theorem B. Under (4) every state satisfies

$$D_B(\omega, \mathcal{G}(\gamma)) \leq C\sqrt{E}. \quad (6)$$
With nondegeneracy, for  $0 < e \leq 1$  and a single choice of  $J$  independent of  $e, T$ ,

$$\begin{aligned} \sup_{E(\omega) \leq e} D_B(\omega, \omega_*) &\asymp \sup_{E(\omega) \leq e} \|v_J(\omega; \cdot) - v_J(\omega_*; \cdot)\|_{2,z} \\ &\asymp \sqrt{e} \chi_T(\sqrt{e}). \end{aligned} \quad (7)$$

Without nondegeneracy the upper bound is  $C\sqrt{e(1 + \chi_T(\sqrt{e}))}$ . For translation-invariant inputs it is always  $C\sqrt{e}$  under (4).

In particular a uniform square-root estimate over all states is equivalent, with nondegeneracy, to a uniform bound on χT (0). The lower bound is attained in order by a single Slater determinant for each budget. Equation (7) compares suprema. It does not say that this void event distinguishes every individual state. A more specific statement for individual one-dimensional states is proved later.

## How the proof is organized

First we show that the part of the local state invisible to two-point functions costs at most order  $\sqrt{E}$ . This is the content of (6). It uses mode replacement in descending energy order and a cancellation in the finite fermionic algebra. Then Pauli exclusion controls the diagonal blocks of  $\gamma - P_*$ . The off-diagonal particle–hole block gives precisely (5) by Parseval. Finally we build an explicit rotation at a maximizing transfer. This gives the lower bound, including for the void probability.

**Conventions.** The letter  $C$  denotes a finite constant which may change between occurrences. Logs are natural. The notation  $f \lesssim g$  means  $f \leq Cg$ , and  $\asymp$  denotes both directions. All finite-volume estimates have constants independent of  $T$  unless stated otherwise.

<!-- page 5 -->

## 05 PRELIMINARIES

## Three facts about fermionic states

For annihilation  $a(f)$  and creation  $a^*(f)$  we use  $\{a(f), a^*(g)\} = \langle f, g \rangle$  and  $\{a(f), a(g)\} = 0$  where  $a(f)$  is antilinear. Both field norms equal  $\|f\|_2$ . We take  $\gamma_{pq} = \omega(a^*(e_q)a(e_p))$ . A local even observable commutes with fields supported outside its region. This follows by ordering local modes first in the exterior-product decomposition. In trace norm duality for gauge-invariant states we may average a test over the gauge group and take it self-adjoint and number preserving.

## Gaussian states

Diagonalize a positive trace-class contraction  $C$ . Occupy its eigenmodes independently with probabilities the respective eigenvalues. The resulting state  $\mathcal{G}(C)$  has normal-ordered expectations given by determinants of the corresponding two-point functions, by multilinearity in the eigenbasis. These expectations determine the state. Restriction to a spatial region gives  $\mathcal{G}(BCB)$ . We will use

$$\|\mathcal{G}(C) - \mathcal{G}(D)\|_1 \leq 2\|C - D\|_1. \quad (8)$$
This is the number-preserving case of [4, Theorem 1]. For a direct proof in finite dimension, differentiate along the segment from  $C$  to  $D$ . A rank-one covariance direction  $|v\rangle\langle v|$  for a unit vector  $v$  has state derivative equal to the difference of two states. They have  $v$  filled or empty, respectively, and both have the Gaussian marginal of the current state on  $v^\perp$ , independent of that mode. Indeed the derivative of each normal-ordered determinant is its cofactor obtained by deleting the row and column for  $v$ , or zero if one is absent. By spectral decomposition of  $D - C$  the derivative norm is at most  $2\|D - C\|_1$ . Integrate. In infinite dimension compress to increasing finite subspaces. The corresponding Gaussian states extended by the vacuum converge in trace norm, by the next observation.

## Cost of emptying modes

If a collection of modes has expected excitation number  $m$ , replacing it by its prescribed pure occupation pattern while retaining the complementary marginal costs at most  $4\sqrt{m}$  in trace norm. Indeed the projection onto the pattern has failure probability at most  $m$ . A purification and its normalized projection differ in trace norm by at most  $2\sqrt{m}$ , and the same comparison after the replacement channel gives the other half. For  $m \geq 1$  the bound is automatic.

We also use a vector version. Swap the modes with a fresh system in that pattern, using rotations that fix the joint excitation vacuum. On a purification the initial and final vectors differ by at most  $2\sqrt{m}$ , by projecting onto that vacuum. The first-system marginal after the swap is the stated replacement. Finite swaps suffice by a tail limit.

<!-- page 6 -->

## 06 OUTSIDE THE MOMENTUM CUBE

## Removing arbitrarily high frequencies

We first prove (6) for a fixed B. The proof for growing intervals later needs a different outer estimate. Write H = 1 − K. The one-particle space relevant to the outside modes in a measurement on B is the range of HB. Its orthogonal projection R satisfies

$$R \leq C_B HBH.$$

(9)

Indeed  $\|BKB\| \leq 1 - c_B$  with  $c_B > 0$  uniformly for sufficiently large  $T$ . The integral kernels on  $B$  converge uniformly by Riemann sums to the continuous Fourier-band kernel. Uniform kernel convergence on a bounded cube gives convergence in Hilbert–Schmidt norm. The limiting compression is compact and has norm strictly less than one. An eigenvector of eigenvalue one would be both supported in  $B$  and band limited, impossible by analyticity. Thus  $BHB \geq c_B$  on  $L^2(B)$ , and  $R = HB(BHB|_{L^2(B)})^{-1}BH$ . Constants can depend on  $K$  here.

For the translated state write  $\gamma_z$  for its covariance. Since  $R \leq H$  and the sea has all  $H$  modes empty, replacement of those modes has local cost at most

$$4(\text{Tr } R\gamma_z)^{1/2}.$$

In fact it is enough to empty the range of  $R$ . The measured one-particle subspace is contained in  $K\mathcal{H} \oplus R\mathcal{H}$ , so emptying the remaining modes does not affect this marginal. The translation average of  $\gamma_z$  is diagonal in momentum. By (9),

$$\frac{1}{V} \int \text{Tr} R \gamma_z \, dz \leq C_B \frac{|B|}{V} \sum_{p \notin K} r_p \leq C'_B E.$$

This proves the asserted  $O_B(\sqrt{E})$  error for each of the two inputs, the original state and its Gaussian counterpart. Both now have the same finite-dimensional active covariance.

Local overlap of a thin collection of modes

If  $U \subset K$  has  $m$  modes and  $P_U$  is its projection, then

$$\|BP_U\|_1 \leq C_{B,K} \sqrt{m/V}.$$

(10)

Expand  $V^{-1/2}e^{ip\cdot x}$  into its power series on  $K \times B$ . Each multi-index gives a rank-one operator of trace norm at most  $\sqrt{m|B|/V} C^{|\alpha|}/\alpha!$ . Sum absolutely. More generally weights  $s_p \geq 0$  on the columns replace  $m$  by  $\sum s_p^2$ . For a one-dimensional interval of length  $l$  and modes in an interval of width at most  $C_0/l$ , removing a common phase and rescaling gives the corresponding bound  $C \sqrt{l \sum s_p^2/T}$ .

<!-- page 7 -->

## 07 REPLACEMENT IN ENERGY ORDER

## What equal two-point functions buy

Replace the modes of  $K$  of cost above one first, then proceed through  $u/2 < w_p \leq u$  for  $u = 1, 1/2, \dots$ . Split each band into occupied and empty sides of the sea. Each finite torus terminates after finitely many nonempty bands. For a sub-band  $D$ , write  $c_p = a(e_p)$  on the empty side and  $c_p = a^*(e_p)$  on the filled side. These are the annihilators of excitations. Use a fresh, independent sea on a second copy and denote its excitation fields by  $d_p$ . Fields on different copies anticommute. The product state is well defined for even inputs.

For  $0 \leq \theta \leq \pi/2$  rotate the joint state by  $\exp(\theta G_D)$ , where

$$G_D = \sum_{p \in D} (c_p^* d_p - d_p^* c_p).$$

In fact  $[c_p, G_D] = d_p$  and  $[d_p, G_D] = -c_p$  on  $D$ , giving the two-mode rotations of the fields. At the endpoint the first system has the prescribed occupations on  $D$ , with all other first-system marginals unchanged. At every angle the two joint states being compared have identical two-point functions since the rotations are linear on fields. This applies to both normal and anomalous two-point functions.

For a self-adjoint even test  $F$  on  $B$ , joint expectation  $\Omega$  and a purification  $\Psi$ , the derivative is

$$2\Re \sum_{p \in D} \Omega(d_p^*[c_p, F]) = 2\Re \sum_{p \in D} \langle d_p \Psi, [c_p, F] \Psi \rangle. \quad (11)$$
It follows by expanding  $[F, G_D]$ . In this commutator the physical mode  $e_p$  may be replaced by  $Be_p$ . The vectors  $v_p(z) = d_p \Psi_z$  for the translated input satisfy

$$V^{-1} \int \langle v_p(z), v_q(z) \rangle dz = \delta_{pq} r_p \sin^2 \theta. \quad (12)$$

Previous full-band replacements leave the current marginal unchanged. The identity follows from the fresh vacuum and translation averaging. The vectors need not be orthogonal at a given z. One may take the vectorization of the square root of the joint density matrix for a measurable purification.

**Cancellation.** On a band of scale  $u$  all first-system modes outside  $U = \{w_p \leq u\} \cap K$  are in their sea pattern. Compress the commutator in (11) to this subspace. It is odd. Its part linear in active fields contributes identically to the two derivatives, since it probes only joint two-point functions. The remainder has a small operator norm.

The next two pages quantify this observation. For  $w_p > 1$  we will use the full commutator bound without cancellation. The letter  $U$  in the argument denotes the current set of still available modes. Modes already reset at the current scale may be included there harmlessly.

<!-- page 8 -->

## 08 THE ACTIVE ALGEBRA

## Two local derivatives of an odd operator

Choose an orthonormal basis  $(f_i)$  of the active space, separately on each side of the sea, by right singular vectors of its restriction to  $B$ . Write  $s_U = \sum_i \|Bf_i\|_2$ . By (4) and (10),  $s_U \leq C\sqrt{u}$ . Compress to the fixed outside pattern, ordering the active fields before the fixed ones. This compression preserves parity and commutes with left and right multiplication by active fields. In joint expectations put the fresh modes also before the fixed modes, or equivalently use excitation coordinates in which the fixed modes are empty. Only finitely many holes are involved.

For a mode  $v$  supported in  $B$ , let  $Y(v)$  be the compression of  $[a^\#(v), F]$  with the physical field choice fixed on the band. For each  $f_i$  form the two Majoranas  $a(f_i) + a^*(f_i)$  and  $i(a^*(f_i) - a(f_i))$ . List them as  $m_j$ , with underlying mode  $f(j)$ . They are self-adjoint, square to one and anticommute at distinct indices. For homogeneous parity define

$$\partial_j Z = m_j Z - (-1)^{|Z|} Z m_j, \quad Q_j Z = \frac{1}{2} m_j \partial_j Z, \quad P_j = 1 - Q_j.$$

On the basis of ordered products of distinct Majoranas,  $Q_j$  selects terms containing  $j$  and  $P_j$  removes them. This follows by conjugation by  $m_j$ . The products form a basis by trace orthogonality and dimension. Every nonempty product has zero trace by conjugating with a suitable Majorana, chosen inside the product in even degree and outside it in odd degree. The selectors commute and are contractions on each parity class.

Write  $Y_1$  for the degree-one terms of  $Y$ . Group the remaining monomials by their first two indices, inserting the contractions  $P_h$  for all skipped indices. Then

$$\|Y - Y_1\| \leq \sum_{i < j} \|Q_i Q_j Y\| \leq \frac{1}{4} \sum_{i < j} \|\partial_i \partial_j Y\|.$$

The derivatives may be taken before compression. The parts of the modes outside  $B$  graded commute with the local operators. For  $\|F\| \leq 1$  the double derivative is bounded by  $8\|Bf(i)\|_2\|Bf(j)\|_2\|v\|_2$ . Hence

$$\|Y(v) - Y_1(v)\| \leq Cs_U^2 \|v\|_2. \quad (13)$$

In the expansion of  $Y_1(v)$  in  $c_q, c_q^*$  the coefficient of  $c_q$  is the normalized trace of  $\{c_q^*, Y(v)\}$  on the active algebra. All terms from higher odd degrees have zero trace after this derivative. In particular this coefficient has modulus at most

$$C\|Be_q\|_2\|v\|_2.$$

(14)

This trace only extracts coefficients. The actual input states may have arbitrary correlations.

<!-- page 9 -->

## 09 THE REDUCTION THEOREM

## Taking the supremum before averaging

Suppose  $Z_z$  is a linear or antilinear map of a local mode  $v$  to vectors of norm at most  $M\|v\|_2$ .

For  $v_p(z)$  satisfying (12),

$$\left| \sum_{p \in D} \langle v_p(z), Z_z(B e_p) \rangle \right| \leq M \|B P_D \operatorname{diag}(\sqrt{r_p})\|_1. \quad (15)$$

Indeed omit zero weights and expand the operator on the right in singular vectors. For example, writing  $\sqrt{r_p}B e_p = \sum_j s_j u_j \overline{b_{jp}}$ , the pointwise bound for linear  $Z_z$  is

$$M \sum_j s_j \left| \sum_{p:r_p>0} b_{jp} v_p(z) / \sqrt{r_p} \right|.$$

For antilinear  $Z_z$  conjugate  $b_{jp}$ . Each inner norm has root mean square at most one by (12) since  $\sum_p |b_{jp}|^2 \leq 1$ . Sum by Minkowski. This also proves the inequality for the pointwise supremum over every admissible choice of  $Z_z$  because the bound for each term uses only the norm of the first vector. A countable family of finite matrix tests suffices for trace norm duality on a separable local Fock space.

## Summing the bands

For  $w_p > 1$  in  $K$  apply (15) to the full commutator acting on the joint vector, with  $M = 2$ . The weighted version of (10) gives cost  $C\sqrt{E}$ . For the other bands subtract the two derivatives in (11) and cancel the degree-one parts exactly. Apply (15) separately to the two remainders with  $M \leq Cu$  by (13). Since  $\sum_{p \in D} r_p/V \leq 2E/u$ , the root mean square cost of the band is bounded by

$$Cu\sqrt{E/u} = C\sqrt{uE}.$$

The angles have length  $\pi/2$  and there are at most two bands per scale. Integrating and summing gives  $C\sqrt{E}$ . After the final replacement the states agree. Page 6 takes care of  $K^c$ , proving (6).

Consequence for two arbitrary states. The same proof compares any pair with equal one-particle matrices. In particular it bounds the error of the Gaussian approximation to the entire local state, uniformly over measurements. The result does not require an assumption about decay of higher correlations.

For the rest of the fixed-window proof denote by  $\tilde{\gamma} = P_K \gamma P_K$  the covariance with outside frequencies emptied. Up to error  $C\sqrt{E}$  in (3), the original state can be compared with the sea by comparing  $\mathcal{G}(\tilde{\gamma})$  with  $\mathcal{G}(P_*)$ . Indeed Gaussian replacement on  $K^c$  retains the Gaussian marginal on  $K$ , and (6) and page 6 apply. By (8) we need only the local trace norm of  $\tilde{\gamma} - P_*$ .

<!-- page 10 -->

## 10 THE COVARIANCE

## Particles and holes on the same side

On  $K$  put  $P_- = P_*, P_+ = P_K - P_*,$  and decompose

$$\tilde{\gamma} - P_* = D_+ - D_- + C + C^*, \quad D_+ = P_+ \gamma P_+, \quad D_- = P_- (1 - \gamma) P_-, \quad C = P_+ \gamma P_-.$$

The notation  $C$  as a matrix will be confined to covariance calculations. Both  $D_{\pm}$  are positive contractions with diagonal  $r_p$  on their respective sets. We claim for either one, denoted by  $D$ ,

$$\|\text{Tr}(BD_zB)\|_{2,z} \lesssim \sqrt{E}. \quad (16)$$
Here  $D_z$  multiplies matrix entries by  $e^{i(p-q) \cdot z}$ , the convention of viewing the input at  $z$ . Positivity makes this a trace norm bound.

Partition the relevant modes into the dyadic cost shells on page 7, combining all costs above one as an additional scale of weight one. For a shell of scale  $u$  with projection  $P_u$ , put

$$t_u(z) = \text{Tr}(BP_u D_z P_u B), \quad g(z) = \sum_u u\, t_u(z).$$
Thus  $\mathbb{E}_z g \leq 2|B|E$ , where  $\mathbb{E}_z$  is normalized spatial integration. A duplicate top scale is harmless. For  $P_{\leq h}$  projecting on costs at most  $h$  with  $0 < h < 1$ , use  $D_z \leq 1$  and (4) to get

$$\|D_z^{1/2} P_{\leq h} B\|_{\text{HS}}^2 \leq \text{Tr}(BP_{\leq h} B) \leq Ch.$$
Decompose  $D_z^{1/2}B$  by inserting these projections and the remaining shell projections between its factors. For dyadic  $h$  the triangle inequality gives

$$(\text{Tr } BD_z B)^{1/2} \leq C\sqrt{h} + \sum_{u>h} \sqrt{t_u(z)} \leq C\sqrt{h} + C\sqrt{g(z)/h}.$$

The last inequality uses  $\sum_{u>h} u^{-1} \leq C/h$ , including the extra top scale. Choose  $h$  comparable to  $\sqrt{g(z)}$  when this is below one. Use the trivial band bound  $\text{Tr } BD_z B \leq |B| \# K/V$  when  $g \geq 1$ , and take a limit at zero. This proves  $(\text{Tr } BD_z B)^2 \lesssim g(z)$  and (16).

The off-diagonal block also has two simple bounds. From  $\gamma^2 \leq \gamma$  and  $(1 - \gamma)^2 \leq 1 - \gamma$ ,

$$CC^* \leq D_+, \quad C^*C \leq D_-, \quad V^{-1} \sum_p (w_p + w_q) |C_{pq}|^2 \leq E. \quad (17)$$
Finally  $V^{-1} \sum r_p \lesssim \sqrt{e}$  for  $E \leq e \leq 1$ , by splitting at  $w = \sqrt{e}$  in (4). Thus (17) still holds with right side  $O(e)$  after adding  $\sqrt{e}$  to the weight.

<!-- page 11 -->

## 11 THE SUSCEPTIBILITY

## An exact location for the possible loss

For the off-diagonal block put  $\lambda = \sqrt{e}$  and  $b_{pq} = w_p + w_q + \lambda$ . The kernel on  $B$  has the form

$$C_z(x, y) = V^{-1} \sum_{p \neq q} e^{i(p-q) \cdot z} C_{pq} e^{ip \cdot x - iq \cdot y}.$$
For scalar factors  $|\alpha_{pq}| \leq 1$ , Parseval and weighted Cauchy–Schwarz give

| V −1X p,q e i(p−q)·zαpqCpq 2,z = X k V −1 p−q=k X αpqCpq | (18) |
|----------------------------------------------------------|------|
|----------------------------------------------------------|------|

$$\leq \chi_T(\lambda) V^{-1} \sum_{p,q} b_{pq} |C_{pq}|^2 \lesssim e \chi_T(\lambda).$$

Expand each of the last two plane waves in the kernel into powers on K × B. Normalize the momentum monomials to be bounded by one. Each pair of multi-indices now contributes a rank-one spatial kernel with scalar coefficient bounded in root mean square by (18), times its convergent Taylor majorant. This yields

$$\| \|BC_z B\|_1 \|_{2,z} \lesssim \sqrt{e\chi_T(\sqrt{e})}.$$

Using (8), (16) and page 9 proves the upper bound in Theorem B. For an invariant state the covariance is diagonal, hence  $C = 0$ . Under nondegeneracy  $\chi_T(\lambda) \gtrsim 1$  for  $\lambda \leq 1$ . Indeed there are at least  $a^2 V^2$  eligible bounded-cost pairs and at most  $C_K V$  possible differences.

## An upper limit on a singular response

For any fixed transfer, the number of eligible pairs of total cost at most  $u$  is at most  $AVu$  for  $u \leq 1$ . Each first momentum occurs at most once. Summing dyadic costs between  $\lambda$  and one and bounding the two tails gives

$$\chi_T(\lambda) \lesssim \log(2/\lambda) \quad (0 < \lambda \leq 1). \quad (19)$$

Even this logarithm can matter. The obstruction involves coherence between an occupied and an empty mode at a common momentum transfer. The Gaussian comparison shows why higher correlations cannot give a larger order under (4).

<!-- page 12 -->

## 12 A MATCHING CONSTRUCTION

## Why a small empty box is enough in the worst case

Take a maximizing  $k$  in (5) and let  $\chi = \chi_T(\sqrt{e})$ . For each pair  $p - q = k$  replace the occupied mode  $e_q$  by

$$\sqrt{1 - \alpha_{pq}^2} e_q + \alpha_{pq} e_p, \quad \alpha_{pq} = \frac{b\sqrt{e}}{\sqrt{\chi} (w_p + w_q + \sqrt{e})},$$

where  $b > 0$  is fixed sufficiently small that  $\alpha_{pq} \leq 1/4$  and  $b \leq 1$ . The positive lower bound on  $\chi$  allows this choice. Pairs are disjoint because the two sides are disjoint and the transfer is fixed. Take the Slater determinant of the new orthonormal family. Its energy is at most  $b^2 e$  by (5). Put

$$M = V^{-1} \sum_{p-q=k} \alpha_{pq} \sqrt{1 - \alpha_{pq}^2} \asymp \sqrt{e} \chi.$$

−q

The diagonal changes cancel in the position density. At location  $x$  the density difference is exactly  $2M \cos(k \cdot x)$ . Pick a centered subcube  $J \subset B$  so small that the real part of  $e^{ik \cdot x}$  is at least  $3/4$  on  $J$  for every  $k \in K - K$ . Then the root mean square change of the expected count on  $z + J$  is at least  $cM|J|$  since  $k \neq 0$ .

## From a count to a bounded event

The void probability in a Gaussian state with compressed one-particle matrix  $D$  is  $\det(1 - D)$  by the independent occupation representation. For the two compressions  $D_0, D_1$  on  $z + J$  we have uniformly

$$\text{Tr } D_i \leq C_K |J|, \quad \|D_1 - D_0\|_1 \leq CM |J|.$$
The second estimate follows by summing the four rank-one changes per pair, using  $\|\mathbf{1}_{z+J}e_p\|^2 = |J|/V$ . For positive matrices of trace at most  $r < 1/2$ ,

$$|\det(1 - D_1) - \det(1 - D_0) + \text{Tr}(D_1 - D_0)| \leq Cr \|D_1 - D_0\|_1. \quad (20)$$

Differentiate along the segment. Both  $\det(1 - D)$  and  $(1 - D)^{-1}$  differ from their values at zero by  $O(r)$  in absolute value or operator norm. The finite-rank proof suffices here. Shrink  $J$  once more so the error is at most half the count signal in root mean square. This proves the lower bound in (7). A void event is a local projection and hence is controlled by trace norm, completing Theorem B.

<!-- page 13 -->

## 13 GEOMETRY

## Spherical seas and the dimension split

For  $\Sigma = \{|p| < \pi\}$  in dimension  $d \geq 2$ , put  $w_p = \max(T^{-1}, ||p|^2 - \pi^2|)$ , and let  $E_0$  denote the energy with the floor removed. Either convention for exactly resonant modes can be used if fixed throughout. Take  $K$  large, for example  $[-6, 6]^d$ . Attaching a momentum cube of side  $2\pi/T$  to each grid point shows (4) by the volume of the thickened spherical layer. There are at most  $CV/T$  modes affected by the floor. Thus  $E \leq E_0 + C/T^2$ .

**Corollary 1.** For every fixed cube and all gauge-invariant states in dimension  $d \geq 2$ ,

$$D_B(\omega, \omega_*) \leq C_{B,d}(\sqrt{E_0} + T^{-1}).$$

The power of energy is sharp in the large-volume limit. In dimension one use odd integer  $T$  and no floor. For any fixed interval the worst order at budget  $e \leq 1$  is

$$\sqrt{e \log(2 + \min(T, e^{-1/2}))}.$$

Translation invariance gives  $O_B(\sqrt{e})$  in every dimension with the stated cost convention.

**Proof in higher dimensions.** For a nonzero transfer  $k$  let  $h = |k|$  and take  $p$  exterior and  $q = p - k$  interior. The unfloored total cost is  $2p \cdot k - h^2$ . For cost at most  $u \leq 1$  we must have  $u \geq 1/T$  for the floored pairs. Thickening the grid as above leaves the exterior momentum in a radial layer of thickness  $Cu$  and a slab along  $k$  of width  $Cu/h$ . For  $h \leq C_d$ , thickening costs at most a constant multiple of those widths. On spheres of radii comparable to  $\pi$  the fraction in such a slab is at most  $C\min(1, \sqrt{u/h})$ . Indeed a coordinate of uniform surface measure has density proportional to  $(1 - x^2)^{(d-3)/2}$  on  $(-1, 1)$ , worst at tangency in dimension two. It follows that the pair count divided by  $V$  is at most  $Cu\min(1, \sqrt{u/h})$ .

All pair costs in  $K$  are at most  $C_d h$  since a nonzero grid transfer has  $h \geq 2\pi/T$ . Summing the reciprocal costs dyadically up to  $\min(1, C_d h)$  is uniformly bounded by the geometric sum of the square-root factors. Costs above one are harmless. This proves  $\chi_T(0) \leq C_d$ .

In one dimension the minimum cost is comparable to  $1/T$ , giving the upper bound by (19). At  $k = 2\pi$  the pairs  $q = -\pi + r$ ,  $p = \pi + r$  have total cost  $4\pi r$  for  $0 < r < 1$  on the half-shifted grid. Their harmonic sum gives the matching lower bound. Apply Theorem B.

<!-- page 14 -->

## 14 GROWING INTERVALS

## A sharper one-dimensional theorem

From here on take dimension one, odd integer  $T$ ,  $|p| < \pi$  filled and  $w_p = |p^2 - \pi^2|$ . Write  $B_l = [-l/2, l/2]$  with  $1 \leq l \leq T/100$  and abbreviate  $D_{B_l}$  to  $D_l$ . Let

$$H_l(e) = \log \left( 2 + \frac{1}{l(\sqrt{e} + 1/T)} \right).$$

**Theorem C.** For  $0 < e \leq 1$  the following bounds hold uniformly.

|                                   | E(ω)≤e sup Dl(ω, ω∗) ≍ min(1, lq eHl(e)),                                                                          | 21   |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------|------|
| Dl(ω, G(γ)) ≤ Clq E(ω).           |                                                                                                                    |      |
| For translation-invariant inputs, |                                                                                                                    |      |
|                                   | ∥ω0,Bl − (ω∗)0,Bl ∥1 ≤ Cl√ E.                                                                                      | (22) |
| for every input with E ≤ 1,       | For any fixed \$l\$ and all sufficiently large \$T\$ there is a fixed short interval \$J \subset B _ l\$ such that |      |
|                                   | Dl(ω, ω∗) ≤ Cl √ E + ∥vJ (ω; ·) − vJ (ω∗; ·)∥2,z                                                                 | (23) |

Thus for a particular sequence of inhomogeneous states, control of the translated void probability at order  $\sqrt{E}$  suffices for the same control of the full local state on fixed windows. In (23) the observation of one type of event is repeated over positions. One value at a single prescribed location does not suffice.

## The change from the fixed-window proof

The constant in (9) can deteriorate rapidly as l grows. We instead group momenta at distance greater than 1/l from both edges into cells of width comparable to 1/l. In each cell, a few polynomial modes capture the main part of the restriction to Bl . Replace all such modes together, with a single square-root probability cost. The remaining modes have factorially small local overlaps. Modes within 1/l of the edges require the cancellation on page 8. The only possible logarithmic enhancement comes from the cross covariance between the two opposite edges.

All local lengths are in units of the mean particle spacing of the sea. The energy has a chemical potential subtraction. An input need not have exactly T particles for (21)–(23).

<!-- page 15 -->

## 15 LOCAL FOURIER PACKETS

## High energies without a logarithm

Put  $d(p) = ||p| - \pi|$  and  $U = \{d(p) \leq 1/l\}$ . On each side of each edge divide its complement into consecutive cells  $D_j$ , of  $m_j \asymp T/l$  modes and width at most  $C/l$ , numbered outward from  $j = 1$ . Stop the two inward sequences at zero, assigning the zero mode just once. One can use groups of  $\lceil T/(10l) \rceil$  modes, merging a short final group with its predecessor. Then  $d(p) \asymp j/l$  and  $w_p \geq cj/l$  on  $D_j$ . There are at most four cells of each index. Let  $h_j = T^{-1} \sum_{p \in D_j} r_p$ , with the side index suppressed in sums. Then

$$\sum_i jh_j \leq ClE.$$

(24)

In each cell choose real orthonormal polynomials  $v_{jn}$  in the momentum coordinate with counting measure,  $0 \leq n < m_j$ , regarded as Fourier coefficient vectors or as physical wave functions. We use

$$\max_p |v_{jn}(p)| \leq \frac{C(n+1)^{3/2}}{\sqrt{m_j}}, \quad \|B_l v_{jn}\|_2 \leq C \frac{C_0^n}{n!}. \quad (25)$$

For the first inequality rescale the grid to  $[-1, 1]$ . A degree- $n$  polynomial has derivative bounded by  $C(n + 1)^3$  times its interval maximum. Indeed its Chebyshev coefficients are at most twice that maximum by the cosine formula, and the derivative norm of the  $k$ th Chebyshev polynomial is at most  $k^2$ . Thus an interval of length at least  $c/(n + 1)^3$  retains half the maximum. Count the grid points there, using the trivial bound one when  $m_j \leq C(n + 1)^3$ . For the second inequality subtract the Taylor polynomial of degree  $n - 1$  of the plane wave about the cell center, after removing its common phase. Orthogonality kills the polynomial. The remainder is bounded by  $CC_0^n/n!$  before summing the coefficients. The norm multiplier  $\sqrt{m_j l/T}$  is bounded.

For the translated input let  $r_{jn}(z)$  be the expected excitation occupation of this mode. All modes in a cell have the same sea status. By translation averaging and (25),

$$\mathbb{E}_z r_{jn}(z) = \sum_{p \in D_j} |v_{jn}(p)|^2 r_p \leq C(n+1)^3 l h_j. \quad (26)$$
For an invariant input this holds pointwise. For a mode not yet visited the occupation is unaffected by any replacements of orthogonal modes. This fact will allow us to use (26) even when a partial replacement breaks translation invariance.

<!-- page 16 -->

## 16 A COLLECTIVE REPLACEMENT

## The square root is taken only once

Let  $N_j = \lceil 1 + \log(1 + j) \rceil$ . First replace all  $v_{jn}$  for  $n < N_j$  in all outer cells simultaneously. By (26) their expected total excitation number averaged over  $z$  is bounded by

$$Cl \sum_i N_j^4 h_j \leq Cl \sum_i j h_j \leq Cl^2 E.$$

Here  $\sup_{j \geq 1} N_j^4/j < \infty$ . The projection estimate on page 5 gives cost  $Cl\sqrt{E}$  in (3). It is important to group these modes before taking a square root.

Next rotate the remaining modes in each cell singly, in increasing polynomial degree. By (11) applied to this one mode, the derivative of the expectation of an even local contraction is bounded by

$$4\sqrt{r_{jn}(z)} \|B_l v_{jn}\|_2.$$

Particle–hole conjugation for a filled cell makes the same statement for holes. By (25)–(26), the sum of the root mean square costs is at most

$$C \sum_i \sqrt{l}h_j \sum_{n > N_i} (n+1)^{3/2} \frac{C_0^n}{n!} \leq C \sum_i (1+j)^{-2} \sqrt{l}h_j \leq Cl\sqrt{E}. \quad (27)$$

The factorial tail at log(1 +j) is bounded by any fixed inverse power, with a constant depending on that power. The last step uses (24). For fixed T one may take finitely many cells and pass to the limit, since the total expected number of excitations in the omitted tail tends to zero. The collective replacement of the first degrees can also be defined as this trace norm limit. For intermediate estimates an equivalent order is to finish the remaining degrees one cell at a time after that collective step.

## Inside the two edge intervals

After the outer replacement only  $U$  is active. For  $u = 2^{-j}/l$  successively take  $u/2 < d(p) \leq u$ , separating the four sides. A strip  $d(p) \leq u$  has at most  $CTu$  modes, since on the odd circle the closest distance is  $\pi/T$ . By (10) on each edge  $s_U \leq C\sqrt{lu}$  for the current active strip. Equation (13) costs  $Clu$  per unit local vector. The weighted trace bound in (15) is  $C\sqrt{lE/u}$  because  $w_p \geq \pi d(p)$ . Thus for two inputs with equal covariance the inner cost is

## $$C \sum lu \sqrt{lE/u} \leq Cl\sqrt{E}.$$

This proves the second part of (21). In fact it suffices to keep the Gaussian state with that covariance on  $U$  and the sea outside  $U$ . The error from the original state is still  $Cl\sqrt{E}$ . The outer replacement retains the marginal on  $U$  exactly.

<!-- page 17 -->

## 17 AN OSCILLATORY AMPLITUDE

# The only term larger than the square-root scale

Use the Gaussian comparison at the end of page 16. Write  $\hat{\gamma} = P_U \gamma P_U + P_{U^c} P_*$ , and abbreviate the two parts of  $U$  by  $U_{\pm} = \{p : |p \mp \pi| \leq 1/l\}$ . Here the subscripts specify the right and left edges, independently of occupation. Define

$$A_l(z) = \frac{1}{T} \sum_{\substack{p \in U_+, q \in U_- \\ \mathbf{1}_p \in \Sigma \neq \mathbf{1}_{q \in \Sigma}}} e^{i(p-q)z} \gamma_{pq}, \quad v_{\pm}(x) = \mathbf{1}_{B_l}(x) e^{\pm i\pi x}.$$

Then

$$\begin{aligned} B_l(\hat{\gamma}_z - P_*) B_l &= A_l(z) |v_+\rangle \langle v_-| + \overline{A_l(z)} |v_-\rangle \langle v_+| + R_z, \\ \| R_z \|_1 \|_{2,z} &\leq C l \sqrt{E}. \end{aligned} \quad (28)$$

We give details since this is the distinction between the two rates. For equal occupation status, (16) applies with an extra factor  $l$  on the right. Indeed the low-cost trace bound becomes  $Clh$  and  $\mathbb{E}_z g \leq ClE$ , so the pointwise square bound is  $Clg$ . For opposite status at the same edge, the cost sum is comparable to  $|p - q|$ . At a fixed difference  $k$  there are at most  $CT|k|$  pairs. Their normalized sum of reciprocal cost is bounded. Apply (18) with the actual costs and expand only the offsets from the center of the edge. The Taylor majorant now has the factor  $l$  because the spatial vectors have norm  $\sqrt{l}$ , and  $l|p \mp \pi| \leq 1$ .

For opposite edges with opposite status, write  $p = \pi + s$  and  $q = -\pi + t$ . Then  $s, t$  have the same sign, and the total cost is comparable to  $|s| + |t|$ . Remove the constant term of the two offset plane waves. Each remaining Taylor term gains at least one factor  $l(|s| + |t|)$ . At fixed transfer, therefore,

$$\frac{1}{T} \sum_{p-q=k} \frac{l^2(|s| + |t|)^2}{w_p + w_q} \leq C,$$

where the sum is over these pairs. Indeed there are at most  $CT/l$  of them and each summand is  $O(l)$ . The proof of (18) term by term establishes (28). At the constant term itself, the same harmonic sum as on page 13, truncated at width  $1/l$  and regularized by  $\sqrt{e}$ , gives

$$\| A_l \|_{2,z} \leq C \sqrt{e H_l(e)}. \quad (29)$$

One can sum dyadic total costs down to  $\max(1/T, \sqrt{e})$  using at most  $CTu$  pairs of cost at most  $u$ . If  $\sqrt{e} > 1/l$  use the total number  $O(T/l)$  with denominator at least  $\sqrt{e}$ . This proves the upper bound of (21) by (8). Invariance gives  $A_l = 0$ , proving (22).

<!-- page 18 -->

## 18 DETECTION AND SHARPNESS

## A single local measurement

## Detecting the exceptional amplitude

Fix  $l$  and a small centered interval  $J \subset B_l$  of length  $b$ . The Gaussian covariance  $\hat{\gamma}$  is supported on  $|p| \leq \pi + 1$ , so both compressions on  $J$  have trace at most  $Cb$ . By (28) their difference has trace norm at most  $2b|A_l(z)| + \|R_z\|_1$  and trace

2 ℜAl(z) sin(πb) + Tr(1JRz1J ).

All frequencies of  $A_l$  are strictly positive since  $2\pi - 2/l > 0$ . Thus  $\|\Re A_l\|_{2,z} = \|A_l\|_{2,z}/\sqrt{2}$ . Apply (20) and compare the true state to the striped Gaussian by page 16. It follows that

$$cb\|A_l\|_{2,z} \leq \|v_J(\omega; \cdot) - v_J(\omega_*; \cdot)\|_{2,z} + Cl\sqrt{E} + Cb^2\|A_l\|_{2,z}.$$
Take b small and absorb the last term. Together with (8) and (28) this proves (23). The fixed-window statement is uniform in the input. There is no agreement requirement between the input and a fitted Gaussian other than the covariance used in the proof.

## Sharpness of the inhomogeneous estimate on growing intervals

Take  $e \leq l^{-2}$  first. For  $q = -\pi + r$ ,  $p = \pi + r$  with  $0 < r \leq 1/l$ , put

$$X = \frac{1}{T} \sum_r (4\pi r + \sqrt{e})^{-1}, \quad \alpha_r = \frac{b_0 \sqrt{e}}{\sqrt{X} (4\pi r + \sqrt{e})}.$$

The half-step grid and  $T \geq 100l$  give  $X \asymp H_l(e)$  by integral comparison, including a positive lower bound. Choose  $b_0$  small and perform the rotations on page 12. The energy is at most  $e$ . The covariance tested between the unit vectors  $l^{-1/2}v_+$  and  $l^{-1/2}v_-$  differs from that of the sea by a function whose Fourier coefficient at transfer  $2\pi$  is

$$\frac{l}{T} \sum_r \alpha_r \sqrt{1 - \alpha_r^2} \left( \frac{\sin(rl/2)}{rl/2} \right)^2 \geq cl \sqrt{eX}.$$

This observable is a creation times an annihilation on unit local modes, of norm at most one. Parseval gives the lower bound in (21). For  $e > l^{-2}$  use the example at  $l^{-2}$ . This completes Theorem C. The one-dimensional logarithm for inhomogeneous inputs is the signature here of the  $2k_F$  response discussed in [3].

<!-- page 19 -->

## 19 WEIGHTED OBSERVATIONS

## Keeping the bound when summing over roots

For the rest of the upper bound assume translation invariance and  $E \leq 1$ . Write  $N_A$  for the particle count on a unit subinterval  $A$  of  $B_l$ . We need

$$|(\omega - \omega_*)(F)| \leq Cl\sqrt{E} \quad \text{for real local position tests } |F| \leq N_A. \quad (30)$$

We first use bounded truncations. A concern is that the packet replacements break invariance before a cell is complete. We verify the needed uniform local moment.

## Kinetic energy in a unit interval

If the expected kinetic energy in  $A$  is bounded by  $C$ , the third moment of  $N_A$  is bounded by  $C'$  uniformly. Indeed restrict each position coordinate to  $A$  or its complement. With  $m$  coordinates in  $A$ , expand in exterior products of Neumann eigenfunctions in those coordinates at fixed other variables. The kinetic form there is bounded below by  $\sum_{j=0}^{m-1} \pi^2 j^2 \geq cm^3 - C$ . Integrate, sum the sectors and use linearity for mixed states. This uses the interval form and imposes no wall condition.

The initial covariance is diagonal with kinetic energy density bounded by a constant, by (4) and  $E \leq 1$ . After any number of complete momentum replacements the same holds. During the outer packet replacements use the following additional argument, centering  $B_l$  at zero. The initial empty-side covariance in a cell is  $\text{diag}(r_p)$ . At any intermediate step its first marginal is

$$Q \text{diag}(r_p) Q^*,$$

where  $Q$  removes the first  $n$  polynomial modes and possibly attenuates the next by a factor in  $[0, 1]$ . This follows directly by the fresh-copy rotation. All filled-side modes lie in  $|p| < \pi$  and their kinetic contribution is bounded by the full band by the Pauli bound. There are no cross terms between cells since the initial covariance was diagonal.

For an outer cell of center  $p_j$ , uniformly for  $x \in B_l$ ,

$$\max_{p \in D_i} |(Q(p' e^{ip'x})_{p' \in D_j})_p| \leq C(1 + |p_j|). \quad (31)$$

Indeed the polynomial coefficient of degree  $n$  of the vector in parentheses is at most  $C\sqrt{m_j}(1 + |p_j|)C_1^n/(\max(n - 1, 0))!$ , for all  $n \geq 0$ . Expand about  $p_j$  as in (25), allowing one extra power from  $p'$ . Multiply by the first bound of (25) and sum the factorial series. The estimate also holds with the conjugate phase.

<!-- page 20 -->

## 20 WEIGHTED OBSERVATIONS

## Completing the count estimate

The pointwise kinetic density contributed by empty-side outer cells is thus at most

$$C \sum (1 + |p_j|)^2 h_j \leq C'$$

by the excitation cost, the bound on the density of excitations, and (31). Any remaining low frequencies have bounded kinetic density by Pauli exclusion on a fixed band. This proves the moment bound on A at the endpoints of the collective replacement and throughout subsequent single-mode replacements. This argument applies to finite cutoffs as well as to their limits.

For the collective step use the vector estimate on page 5. The difference of expectations between two unit vectors  $\Psi, \Phi$  is bounded by  $\|\Psi - \Phi\|(\|F\Psi\| + \|F\Phi\|)$ . The second factor is bounded by the just-proved moment bound. For individual modes use

$$\|[a^{\#}(v), F]\Psi\| \leq C\|v\|_2.$$

In the term with  $F$  on the left use  $\|F\psi\| \leq \|N_A\psi\|$  and commute  $N_A$  through the field by  $[N_A, a^\#(v)] = \pm a^\#(\mathbf{1}_A v)$ . Thus (27) applies unchanged. The outer cost is  $Cl\sqrt{E}$ .

## Inner comparison directly to the sea

For the eigenmode rotations on the inner strips, every unit vector in the fixed-outside subspace has all physical occupations supported in  $|p| \leq \pi + 1$ . Its one-particle density is bounded by the band projection. Its expected kinetic energy on  $A$  is bounded by  $T^{-1} \sum_{|p| \leq \pi+1} p^2$ . Thus  $\|N_A \psi\| \leq C$  there for all unit vectors. Each compressed matrix element used in (13)–(14) has  $F$  between products of at most three localized fields in total. Commute  $N_A$  through the fields on the right as above. The same bounds hold up to absolute factors.

Now use (11) for the single state. At the start of the inner rotations the state is invariant because all outer modes have been fully reset. The current joint excitation covariances satisfy

$$\Omega(d_p^* c_q) = 0 \ (p \neq q), \quad |\Omega(d_p^* c_p)| \leq r_p, \quad \Omega(d_p^* c_q^*) = 0.$$
Indeed the initial covariance is diagonal and the joint rotation mixes only the same physical momentum. The coefficient estimate (14) gives a summed linear cost at most  $CIT^{-1} \sum_p r_p \leq Cl\sqrt{E}$ . The remainder costs  $Cl\sqrt{E}$  by page 16. Removing the truncation by dominated convergence proves (30).

<!-- page 21 -->

## 21 RARE EVENTS

## Certifying a block of gaps

Take  $s \geq 64(k+1)$ ,  $B = [0, 2s+1]$  of length  $l \leq T/100$ ,  $J = [1, s]$  and  $H_j = \{N_J \leq j\}$ . Set  $a = l\sqrt{E}$ . For invariant inputs and tests supported on  $B$ ,

$$|F| \leq k\mathbf{1}_{H_k} \implies |(\omega - \omega_*)(F)| \leq Cka(e^{-cs} + \sqrt{a}). \quad (32)$$

Translation of the packet construction to the center of B leaves the previous estimates unchanged.

## The filled core

On every unit vector with all modes  $|p| < \pi - 1/l$  filled,  $\mathbb{P}(H_{k+3}) \leq Ce^{-cs}$ . Let  $P_0$  project on the filled core of dimension  $m$  and  $D = \exp(-\mathbf{1}_J)$  on one-particle space. The operator  $e^{-N_J}$  acts by exterior powers of  $D$ . Its compression to the subspace with  $P_0$  filled equals  $\det D_{00}$  times the exterior powers of the Schur complement  $D_{11} - D_{10}D_{00}^{-1}D_{01}$  with respect to  $P_0 \oplus (1 - P_0)$ . This follows by evaluating bordered determinants between basis wedges. The complement is a positive contraction. Consequently the compressed norm is at most

$$\det D_{00} \leq \exp\{-(1 - e^{-1})m(s - 1)/T\}.$$

Since  $m/T \geq 1/2$ , exponential Markov gives the claim. This estimate holds throughout the inner compression, even for vectors that are not invariant.

## The two costs

Before and after the collective outer step and during every remaining outer rotation,  $\mathbb{P}(H_{k+3}) \leq C(e^{-cs} + a)$ . Indeed the initial law is close to the sea on  $B$  by (22), and the accumulated cost for bounded tests at any such step is at most  $Ca$  by pages 15–16, pointwise for the invariant starting law. At the two endpoints of the collective step bound  $\|F\Psi\|$  by  $k\sqrt{\mathbb{P}(H_k)}$  and apply the vector comparison on page 20. In the single-mode steps,

$$\|[a^\#(v), F]\Psi\| \leq Ck\|v\|_2 \sqrt{\mathbb{P}(H_{k+1})}.$$

A field changes the count in J by at most one, by splitting its spatial mode into two parts. This gives the outer contribution to (32). For (13)–(14) move the low-count projection through at most three fields on the right. The filled-core estimate now supplies a factor Cke−cs in those inequalities, with a possibly smaller c. Sum as on page 20 to finish (32).

<!-- page 22 -->

## 22 THE PALM SCORE

## A classical process as a fermionic state

We prove Theorem A. First we summarize the passage to finite quantum states, giving the details because the admissible class on page 2 assumes no count moments beyond intensity. The translation-smoothed tests are dense in Palm  $L^2$  by mollification and approximation by bounded continuous local functions. Scaling the variational formula gives a score  $h$  with  $\mathbb{E}^0 h^2 = I(P)$  and  $\mathbb{E}^0 Df = \mathbb{E}^0 h f$ . Campbell applied to a smoothed test with kernel  $v$  gives

$$\mathbb{E}_P \sum_{x \in X} \{v'(x) + v(x)h(\tau_{-x}(X - \delta_x))\} H(X - \delta_x) = 0. \quad (33)$$

For fixed smooth compactly supported v the two sides define finite signed measures on the deleted configuration. Thus H can now be any bounded measurable test, by uniqueness on a determining class.

## A bound at the collision set

Multiplicity is excluded by (1) and Campbell. For the first positive point  $d$  of  $\eta$ , take  $f = -1/(d+\lambda)$  with  $\lambda > 0$ . Then  $m(t) = \mathbb{E}^0 f(\tau_t \eta)$  is differentiable at zero with  $m'(0) = \mathbb{E}^0(d+\lambda)^{-2}$ . Indeed in the absence of a point in  $[-|t|, |t|]$  the quotient is bounded by  $\lambda^{-2}$  and converges. On the complementary event its expectation in absolute value is  $o(1)$  by (1). A missing successor gives value zero.

The score equation for a convolution of this measurable test is valid by (33). Smooth with a compactly supported approximate identity  $a_\epsilon(t) = \epsilon^{-1}a(t/\epsilon)$ . Then  $- \int a'_\epsilon m \rightarrow m'(0)$  by differentiability and the smoothed test converges to  $f$  in Palm  $L^2$  by continuity along translations almost surely. Cauchy–Schwarz yields  $\mathbb{E}^0(d + \lambda)^{-2} \leq I(P)$ . Let  $\lambda \downarrow 0$ .

A typical particle has infinitely many successors and predecessors since a stationary nonempty configuration cannot have a first or last point. Shifting the root to its next neighbor preserves the Palm law, by averaging over a long interval and losing at most two endpoints in a bounded test. Jensen applied to each sum of j intervening gaps gives

$$\mathbb{E}^0 \sum_{x \in n} x^{-2} \leq 2\zeta(2) I(P).$$

(34)

In particular the trace of a square-root wave function at collision faces can be controlled without assuming another inverse moment. This is the one place where the small-gap hypothesis enters the upper bound.

<!-- page 23 -->

## 23 FINITE BOXES

## The kinetic cost of a classical law

On  $\Lambda = (0, T)$  let  $p_n$  be the subprobability measure of the ordered points with count  $n$ . Inside the open chamber  $0 < x_1 < \cdots < x_n < T$  the measure has distributional derivatives

$$\partial_i p_n = b_i p_n, \quad b_i = \mathbb{E}_P [h(\tau_{-x_i}(X - \delta_{x_i})) \mid X|_{\Lambda}].$$

Indeed on disjoint ordered rational subintervals take v supported in the ith one in (33). In H require the other positions to be in the prescribed other intervals, with no remaining points in Λ in the deleted configuration. Include arbitrary tests of the other positions. Tensor products and a countable cover give the assertion.

Both mass and derivative masses are locally finite. Mollifying on smaller boxes and applying local compactness for functions of bounded variation gives a density. The equation makes it locally  $W^{1,1}$ . Apply the chain rule to  $\sqrt{p_n + \epsilon}$  and exhaust the chamber. The squared derivative is bounded by  $|b_i|^2 p_n / 4$ . Conditional Jensen and Campbell give

$$4 \sum_{n>1} \int |\nabla \sqrt{p_n}|^2 \leq TI(P).$$

(35)

Extend  $\sqrt{p_n}/\sqrt{n!}$  antisymmetrically to  $\Lambda^n$ . By (34), the integral of  $p_n \sum_{i < n} (x_{i+1} - x_i)^{-2}$  is finite for each  $n$ . Cut off near minimum gap  $\epsilon$  with transition to  $2\epsilon$ . The additional squared gradient cost tends to zero by this integrability on shrinking sets. Extend the cut functions and pass in  $H^1$ . The resulting sector vectors have squared norms equal to the sector masses. Take the direct sum of the rank-one density matrices including the empty sector. The position law is exactly the original box marginal.

## Closing the box

Choose smooth real  $\chi, \zeta$  with  $\chi^2 + \zeta^2 = 1$ ,  $\chi = 1$  on  $[1, T-1]$ ,  $\chi = 0$  near the walls, and bounded derivatives. Apply  $f \mapsto (\chi f, \zeta f)$  on every exterior power and retain the first system, tracing out the second. Positions are thinned independently with retention probability  $\chi(x)^2$ , by expansion over the two colors. The first copy is periodic since its functions vanish near the walls. The total kinetic cost in both copies increases by at most  $C$  since  $|(\chi f)'|^2 + |(\zeta f)'|^2 = |f'|^2 + (|\chi'|^2 + |\zeta'|^2)|f|^2$  and the original intensity is one. The second copy uses the interval form. Average over translations of the circle to obtain the invariant state  $\omega_T$  with expected count  $T - O(1)$ .

<!-- page 24 -->

## 24 PASSING TO THE LINE

## From excess energy to excess information

The sea has T occupied modes and kinetic energy per length

$$T^{-1} \sum_{|p| \leq \pi} p^2 = (\pi^2/3)(1 - T^{-2}).$$

For any state the energy  $E$  is the excess of kinetic energy minus  $\pi^2$  times particle number, divided by  $T$ . Thus the construction gives

$$0 \leq E_T \leq \delta(P)/4 + C/T. \quad (36)$$

Nonnegativity implies the classical lower bound on  $I$ . For fixed windows the position expectations of  $\omega_T$  converge to those of  $P$ , even for tests bounded by the count on a unit subinterval. Indeed only translates meeting the seam or the thinning region can differ. These form fraction  $O((1 + l)/T)$ , and each such translated count has mean at most one by thinning. The corresponding classical mean is one.

## The reference limit

The squared Slater determinant gives the circular unitary ensemble. Its factorial densities are the minors of the kernel

$$K_T(x, y) = T^{-1} \sum_{|p| < \pi} e^{ip(x-y)} = \frac{\sin \pi(x-y)}{T \sin(\pi(x-y)/T)}.$$

On bounded intervals the kernels converge uniformly to the sine kernel, and each correlation density is at most one by the Gram determinant inequality. For a window  $B$  the symmetric density with exactly  $m$  points, integrated against  $\mathrm{d}x_1 \cdots \mathrm{d}x_m/m!$ , is

$$\sum_{j \geq 0} \frac{(-1)^j}{j!} \int_{B^j} \rho_{m+j}(x, y) \, dy.$$

This is inclusion and exclusion of further particles. The double series is dominated even with count weights by  $\sum_{m,j} (1+m)|B|^{m+j}/(m!j!)$ . Thus the reference converges in total variation with these weights.

For an ordinary observation apply (22) and let  $T \rightarrow \infty$ . For the rooted observation sum the test over all roots in  $[0, 1]$  and use (30) on  $[-L, 1 + L]$ . Campbell identifies the limit. If  $\delta(P) \geq 1$  use the trivial bound, and otherwise (36) gives  $E_T \leq 1$  eventually. This proves the first two upper estimates. Equality of the information forces equality of all ordinary windows. The reference attains equality by the finite-circle argument on page 26 with the sea itself, since its Palm close-pair probability is  $O(r^3)$  by its pair density.

<!-- page 25 -->

25 GAPS

## A finite horizon with a uniform error

Fix a Borel event  $D$  of  $k$  consecutive gaps. Let  $F_s$  count roots in  $[0, 1]$  whose first  $k$  gaps are in  $D$  and whose  $k$ th successor is within distance  $s$ . For  $s_0 = 64(k + 1)$  page 20 gives

$$|(\omega_T - \omega_*)(F_{s_0})| \leq Ck\sqrt{E_T}.$$

For each  $s = 2^j s_0$  the increment  $F_{2s} - F_s$  is supported on  $H_k$  from page 21. Indeed  $[1, s]$  lies within distance  $s$  to the right of any such root, up to null endpoints. At most  $k$  of the roots in  $[0, 1]$  can have their  $k$ th successor beyond  $s$ , since all but the last  $k$  already see  $k$  successors in that unit interval. Hence (32) applies.

For  $\delta(P) < 1$  fix  $\delta(P)/4 < e \leq 1$ ,  $e > 0$ , and let  $s_*$  be the first dyadic multiple of  $s_0$  at least  $C_0 \log(2/e)$ . For large  $T$ ,  $2s_* + 1 \leq T/100$  and  $E_T \leq e$ . The exponential terms in (32) sum to  $O(k\sqrt{e})$ . If any increments are needed their starting sizes are below  $C_0 \log(2/e)$ . The other terms sum to at most

$$Ck e^{3/4} (1 + \log(2/e))^{3/2} \leq C' k \sqrt{e}.$$

Here e in powers and logarithm arguments is the energy budget. In exponential tails we use the natural exponential function. Consequently

$$|(\omega_T - \omega_*)(F_{s_*})| \leq Ck\sqrt{e}.$$

Pass to the limit on this fixed window. For the sine process the expected number of missed roots is at most  $Ck \exp(-cs_*)$ , by the count bound on page 21 and the deterministic bound of  $k$ . Choose  $C_0$  large enough. For the input law the full probability is at least the truncated one. Hence

$$\mathsf{G}_k(S)(D) - \mathsf{G}_k(P)(D) \leq Ck\sqrt{e},$$

where  $\mathbf{G}_k$  denotes the corresponding gap law. Apply this to complementary events and send  $e \downarrow \delta(P)/4$ . This completes the upper bound of Theorem A.

Why truncate in this direction? A configuration with rare long gaps can have a poorly controlled horizon. We use the reference tail only. The last step is valid because both full gap laws have total mass one, even when the stationary input has an empty component.

<!-- page 26 -->

## 26 THE REVERSE CONSTRUCTION

## Turning low-energy states into point processes

For the lower bound we use an implication in the other direction. Suppose a sequence of odd circles carries translation-invariant states with precisely  $T$  particles, all modes supported in a fixed band  $|p| \leq M$ , and  $\limsup E_T \leq e$ . Along a subsequence their position laws converge in total variation on every fixed interval, including tests bounded by any fixed power of its count, to a stationary process  $P$  with

$$I(P) \leq 4\pi^2/3 + 4e, \quad P^0\{\eta[-r, r] > 0\} = O_M(r^3). \quad (37)$$

To see compactness, replace position evaluation by the band evaluation vector  $u_x = (T^{-1/2} e^{-ipx})_{|p| \leq M}$ . Its norm and the norm of its derivative are bounded by  $C_M$ . The  $m$ th factorial density is the squared norm of  $a(u_{x_m}) \cdots a(u_{x_1})$  on a purification, by expansion of the position density in a Fourier basis. It is bounded by  $C_M^{2m}$  and equicontinous for fixed  $m$ . For a pair subtract  $u_x$  from  $u_y$  in the product, since  $a(u_x)^2 = 0$ . This gives  $\rho_2(x, y) \leq C'_M |x - y|^2$ .

Take a diagonal subsequence of locally uniformly convergent densities. Inclusion and exclusion as on page 24 gives the asserted convergence on bounded intervals and consistent limits. Integer windows determine a process on the line. Translation invariance and unit intensity pass to the limit. The pair estimate and Campbell imply the second part of (37).

## Bounding the Palm score

On each circle root at a uniform particle and delete it. For a smoothed local test  $f$  of page 2, differentiation in the root coordinate of the translated deleted environment gives  $-Df$ . Use a periodic extension with all copies of that root deleted, for  $T$  larger than twice the enlarged test support. For each normalized pure sector vector  $\Psi$ , integrate by parts on the torus against  $|\Psi|^2$  in that coordinate. The derivative of the density is  $2\Re(\bar{\Psi} \partial_i \Psi)$ . Completing the square, then averaging over labels and the mixture, gives

$$2\mathbb{E}_T^0 Df - \mathbb{E}_T^0 f^2 \leq 4T^{-1} \text{ expected kinetic energy.}$$

No logarithmic derivative at a node is needed. The test and its derivative are bounded local functions, so the Palm expectations converge by counting roots in a unit interval. At particle number  $T$  the kinetic excess per length is  $E_T$ . Taking the supremum after passage to the limit proves (37). Applied to  $\omega_*$  this finishes the equality assertion on page 24.

<!-- page 27 -->

## 27 THE LOWER BOUND

## Four packets per spatial cell

We build an input with energy  $O(t^2/l^2)$  and a change of order  $t$  in a bounded window statistic. A single particle–hole coherence between different momenta vanishes under translation averaging. Two simultaneous exchanges at opposite edges can have zero total momentum. They are the source of the linear response here.

Take  $l$  large and fixed,  $T$  arbitrarily large odd,  $\kappa > 0$  a small absolute constant and  $m = \lfloor \kappa T/l \rfloor$ . We use  $T$  large enough that  $\kappa/2 \leq ml/T \leq \kappa$ . Choose nonnegative  $b \in C_c^\infty((1, 3))$  with

X b(x + n) 2 = 1.

$$n \in \mathbb{Z}$$

Start with a smooth bump positive on a subinterval of length greater than one and normalize by its periodic square sum. Put  $b_r = m^{-1/2}b(r/m)$  and  $a_r = (2r + 1)\pi/T$ . For  $0 \leq j < m$  let  $y_j = jT/m$  and set

$$v_j^+(x) = T^{-1/2} \sum_r b_r e^{i(\pi - a_r)(x - y_j)}, \quad w_j^+(x) = T^{-1/2} \sum_r b_r e^{i(\pi + a_r)(x - y_j)},$$

$$v_j^- = \overline{v_j^+}, \quad \quad \quad w_j^- = \overline{w_j^+}.$$

The  $v$ 's are filled and the  $w$ 's empty. The four momentum bands are disjoint. Within each band the family is orthonormal since the weights  $b_r^2$  sum to  $1/m$  on every residue class modulo  $m$  and the phases give the discrete Fourier matrix. Each energy cost is  $O(m/T)$ . By summation by parts for any of the four packets  $u_j$ ,

$$|u_j(x)| \leq C_N \sqrt{m/T} (1 + (m/T) \text{dist}_T(x, y_j))^{-N}. \quad (38)$$
Indeed the  $\ell^1$  norm of the  $N$ th finite difference of the coefficients is at most  $C_N m^{1/2-N}$ , and multiplication by the corresponding power of  $1 - e^{2\pi i(x-y_j)/T}$  implements that difference. The bound without the distance factor follows by the triangle inequality.

Define

$$A_j = a^*(w_j^+)a^*(w_j^-)a(v_j^-)a(v_j^+), \quad G_j = A_j - A_j^*.$$

These generators commute at distinct  $j$  because the packets are orthogonal and each generator is even. Write  $\Psi_*$  for the filled sea and put  $\Psi_t = \exp(t \sum_j G_j) \Psi_*$ . This vector has  $T$  particles in a fixed bounded band. Each factor rotates its occupied pair into its empty pair with amplitude  $\sin t$ .

<!-- page 28 -->

## 28 RESPONSE ESTIMATES

## Uniform control in the number of packets

The one-particle matrix of  $\Psi_t$  differs from that of the sea on each four-mode group by subtracting  $\sin^2 t$  on both  $v$ 's and adding it on both  $w$ 's. A product of one creation and one annihilation cannot connect the two occupation patterns, which differ by two orbitals. Different groups are in a product of even states in the packet decomposition. Hence

$$E_T(\Psi_t) \leq C(m/T)^2 \sin^2 t \leq Ct^2/l^2. \quad (39)$$

Average the state over translations of the circle. This preserves energy and particle number. Equivalently keep the test fixed and average a common displacement  $y$  of all the centers, replacing  $y_j$  by  $y_j + y$ . The sea is unchanged as a state. In what follows packet-dependent quantities use these displaced centers.

## A Taylor bound for every bounded window test

Let  $D$  be an interval of length at most  $4l$  and let  $F$  be a bounded even observable supported there. Put  $b_j(D) = \sum_{u=v^\pm, w^\pm} \|\mathbf{1}_D u_j\|_2$ . For any  $N$ , (38) implies

$$b_j(D) \leq C_N(1 + (m/T) \operatorname{dist}_T(y_j + y, D))^{-N}.$$

The centers are spaced by  $T/m$  and  $m|D|/T \leq 4\kappa$ . Thus for every fixed  $a > 0$  the sum  $\sum_j b_j(D)^a$  is bounded uniformly in  $T, l, y$  by choosing  $N > 1/a$ . Since  $F$  commutes with all outside fields, expand its commutator with each product of four fields to get

$$\|[[F, G_j]]\| \leq C\|F\|b_j(D).$$
By Jacobi and commutation of the  $G_j$ ,

$$\|[[F, G_j], G_i]\| \leq C\|F\| \min(b_i(D), b_j(D)).$$

Summing is legitimate because the minimum is at most the geometric mean. The second derivative in  $t$  of the expectation of  $F$  is therefore bounded by  $C\|F\|$  uniformly, also after averaging  $y$ . In particular the Taylor remainder after the linear term is  $O(t^2\|F\|)$  independently of the number of groups.

The remaining task. A uniform first derivative must be exhibited for a measurement of positions. The energy calculation alone would allow a perturbation visible only in quantum phases. The next two pages identify a real bounded statistic with a strictly signed derivative after the translation average.

<!-- page 29 -->

## 29 A POSITION MEASUREMENT

## A determinant with two rows replaced

Choose a fixed real nonnegative, nonzero  $f \in C_c^\infty((0, 1))$  and write  $f_l(x) = f(x/l)$  on  $[0, l]$ , zero elsewhere. Let

$$Z = \sum_{x \in X} f_l(x) - \int f_l, \quad F = \cos(\theta Z),$$

where  $\theta > 0$  will be a small constant independent of  $l, T$ . Under the sea  $\mathbb{E}Z = 0$  and  $\mathbb{E}Z^2 \leq C_f$ .

Indeed the projection determinant formula gives variance

$$\frac{1}{2} \iint |f_l(x) - f_l(y)|^2 |K_T(x, y)|^2 \, dx \, dy.$$

At least one point must be in the support. For distance  $r = \text{dist}_T(x, y)$  use  $|K_T| \leq C/r$  and difference at most  $C \min(1, r/l)$ . Integration gives  $C l \int_0^\infty \min(1, r/l)^2 r^{-2} dr \leq C'$ .

Let  $U$  multiply by  $e^{i\theta f_l}$  and  $P = P_*$ . On the sea subspace set  $M = PUP$ . For small  $\theta$   $\|M - 1\| \leq C_f \theta < 1/2$ . The complex characteristic function is  $D_\theta = e^{-i\theta \int f_l} \det M = 1 + O_f(\theta^2)$  by the variance bound. The transition matrix element is

$$\langle A_j \Psi_*, e^{i\theta Z} \Psi_* \rangle = D_\theta \det \left[ \langle w_j^\sigma, U M^{-1} v_j^\tau \rangle \right]_{\sigma, \tau=+, -}. \quad (40)$$

To verify it, order an occupied orthonormal basis beginning with  $v_j^+, v_j^-$ . The state  $A_j\Psi$ , replaces these first two vectors by  $w_j^+, w_j^-$  in the same order. Exterior-power multiplication gives the determinant with two rows replaced. Multiply on the right by  $M^{-1}$ . The untouched rows become identity rows, leaving the displayed minor. The phase of the ordered sea cancels.

Write  $D = [0, l]$ ,  $b_j = b_j(D)$ . The entries of the minor are

(41)

$$i\theta \langle w_j^\sigma, f_l v_j^\tau \rangle + O_f(\theta^2 b_j^2).$$

Indeed the row  $w$  is orthogonal to the occupied space, so replace  $U$  on the left by  $U - 1$ , supported on  $D$ . Also  $\|(M^{-1} - 1)v\| \leq 2\|P(U - 1)v\| \leq C\theta\|1_D v\|$ . Both endpoints thus supply one local overlap. This feature makes the sum of remainders uniform.

<!-- page 30 -->

## 30 A NONZERO DERIVATIVE

## Constructive addition at the two edges

Set  $a_j = \langle w_j^+, f_l v_j^+ \rangle$  and  $d_j = \langle w_j^+, f_l v_j^- \rangle$ . Conjugation gives the other two entries of the first-order matrix. By (40)–(41), applied at both signs of  $\theta$  for the cosine, the derivative at  $t = 0$  of the expectation of  $F$  before translation averaging is

$$-2\theta^2 \sum_j (|a_j|^2 - |d_j|^2) + O_f(\theta^3). \quad (42)$$

Indeed  $G_j\Psi_* = A_j\Psi_*$ , and each error is  $O_f(\theta^3 b_j^4)$ , summable by page 28. We check the two sums separately.

## The same edge

Whenever the displaced center lies in  $[0, l]$ , unfold it there. The carriers at  $+\pi$  in  $w_j^+ v_j^+$  cancel. The remaining phases have absolute arguments at most  $2l \max_r a_r \leq C\kappa$  on the support of  $f_l$ , where the maximum is over nonzero coefficients. Fix  $\kappa$  sufficiently small. Since  $b_r \geq 0$  and  $\sum b_r \geq c\sqrt{m}$  for large  $m$  by Riemann sums,

$$\Re a_j \geq c_f lm/T \geq c'_f \kappa.$$

The average number of centers in  $[0, l]$  is  $ml/T \geq \kappa/2$ . Thus  $\mathbb{E}_y \sum_j |a_j|^2 \geq c''_f \kappa^3 > 0$ . Here  $\mathbb{E}_y$  averages a uniform common displacement.

## Opposite edges

Every frequency in the product  $w_j^+ v_j^-$  has magnitude at least  $\pi$  for sufficiently large  $l$ . Smoothness gives  $\left| \int f_l(x) e^{i\xi x} \, dx \right| \leq C_N l (1 + l|\xi|)^{-N}$ . Summing coefficients in absolute value gives  $\sup_j |d_j| \leq C_N l^{-N}$ , uniformly in  $y, T$ . Also  $\sum_j |d_j| \leq C \sum_j b_j^2 \leq C'$ . Their squared sum tends uniformly to zero.

Choose first  $l \geq l_0$  large enough, then  $\theta$  fixed sufficiently small. The average derivative in (42) is at most  $-c_0 < 0$  uniformly. By page 28, for  $0 < t \leq t_0$  small and the translation-averaged state  $\omega_t$ ,

$$|(\omega_t - \omega_*)(F)| \geq c_1 t.$$

(43)

The order of the choices is important. Both t0 and c1 are independent of l and of all sufficiently large T. This proves a position-law lower bound already on finite circles.

<!-- page 31 -->

## 31 THE THREE LOWER BOUNDS

## Transferring the response to a block of gaps

Let L be a large integer and l = L/10. From a root at zero consider the real bounded test

H(ξ) = 1{#ξ(0,2l]<L} l 1 Z l 0 F(τ−sξ) ds.

Here  $\xi$  is the rooted configuration including zero. The support of  $F$  is  $[0, l]$ . The test is determined by the first  $L$  gaps, since the  $L$ th successor decides the cutoff. It is also a rooted-window test on  $[-L, L]$ . In the invariant density-one circle laws its Palm expectation is the ordinary expectation of  $FW$ , where

$$W(X) = \frac{1}{l} \sum_{x \in X \cap [-l, 0]} \mathbf{1}_{\{\#X(x, x+2l) < L\}}.$$

This is Campbell with  $x = -s$  and an ordinary observation on  $[0, l]$ . At most  $L$  roots can contribute, so  $0 \leq W \leq 10$ .

Under the sea  $\|(W - 1)\Psi_*\| \rightarrow 0$  uniformly for  $T$  large relative to  $l$  as  $l \rightarrow \infty$ . Indeed if  $N_{[-l, 2l]} < L$  then  $W = N_{[-l, 0]}/l$ . On the complementary event the boundedness of  $W$  and Chebyshev suffice. The sea count variance on any interval is at most its mean by its determinantal two-point density. These estimates give  $O(l^{-1/2})$  for the norm.

To compare the derivatives for  $FW$  and  $F$ , write  $Y = F(W - 1)$ . Each summand  $\langle \Psi_*, [Y, G_j] \Psi_* \rangle$  is bounded by  $C\|(W - 1) \Psi_*\|$  and also by  $Cb_j([-l, 2l])$  by page 28. Sum the geometric means of these bounds. The result is  $o(1)$  as  $l \rightarrow \infty$ , uniformly in the translation. The second derivative for  $FW$  is uniformly bounded by page 28. Thus (43) holds as well for  $FW$ , after decreasing the constants. The Palm and gap tests therefore have a response of order  $t$ .

Use the sequence  $\omega_t$  in (37) for fixed  $L, t$ . Equations (39) and (43) and the weighted local convergence give a process with  $\delta(P) \leq C_* t^2 / l^2$  and all three distances at least  $c_* t$ . For bounded tests of norm one the conversion to total variation costs at most a factor two. Taking  $t = \min(t_0, l\sqrt{\delta/C_*})$  proves the lower bound in (2).

In particular the linear dependence on observation size is necessary even arbitrarily far below the threshold. A mixture of two different densities is unnecessary for this construction.

<!-- page 32 -->

### 32 CIRCULAR ENSEMBLES

## A finite-volume Fisher inequality

We give two applications to time-dependent statistics. Keep odd  $T$  and exactly  $T$  particles. For a test  $|f| \leq 1$  on any observation of page 2, let  $F$  be its average on a single periodic configuration over a uniform location or a uniform particle as appropriate. Write  $Q_T$  for the circle position law of the filled sea, and  $\bar{F} = F - \mathbb{E}_{Q_T} F$ . We first prove for every  $T$ -particle quantum state

$$|\omega(\bar{F})| \leq CL\sqrt{E}. \quad (44)$$

We may translate-average the state. The position and Palm cases follow by (22) and (30) for  $2L + 1 \leq T/100$ , using intensity one and the trivial estimate for  $E > 1$ . For large observations use the whole-state bound  $\|\omega - \omega_*\|_1 \leq CT\sqrt{E}$ . Indeed the first excited kinetic energy exceeds the ground energy by at least  $c/T$  on this sector. Thus the mass  $q$  off the ground vector is at most  $CT^2E$ , and purification gives trace norm at most  $2\sqrt{q}$ .

### Extremely small energies for gaps

In the gap case put  $k = L$  and take  $k \leq c_0 T$  for  $c_0$  a sufficiently small absolute constant. Larger  $k$  are covered by the whole-state bound. We may treat indicator events by complements and level sets. For  $0 < E \leq 1$  use the dyadic argument on page 25 at  $e = E$ , ending at the smaller of  $s_*$  and the last dyadic multiple  $s$  of  $s_0$  satisfying  $2s + 1 \leq T/100$ . If  $s_*$  is reached, the same one-sided reference tail proof works on the circle.

Otherwise  $s \geq cT$  and  $E \leq C \exp(-c'T)$  by the stopping rule. The remaining test  $Y$  counts roots in  $[0, 1]$  realizing the gap event with  $k$ th successor beyond  $s$ . Its norm is at most  $k$  and  $\|Y\Psi_*\| \leq Ck \exp(-c''T)$  by the filled-core estimate. Splitting the density matrix at the ground vector and using Cauchy–Schwarz gives

$$|(\omega - \omega_*)(Y)| \leq 2kq + 2\sqrt{q} \|Y\Psi_*\| \leq Ck\sqrt{E}.$$

Indeed  $T^2\sqrt{E}$  is bounded in this case. Finite small  $T$  are absorbed by increasing the constant. This proves (44) for all three observations.

This treatment avoids a finite-size error in front of a tiny information cost. It will matter when differentiating a pressure at zero perturbation.

<!-- page 33 -->

## 33 THE GROUND-STATE TRANSFORM

## Circular Dyson motion at unit spacing

Identify symmetric functions in  $L^2(Q_T)$  with antisymmetric periodic functions by multiplication by the normalized sea determinant  $\Psi_*$ . It is real up to a constant phase for odd  $T$  by conjugate pairing, and its modulus squared is the labelled density  $q_T$  with respect to Lebesgue measure. For smooth symmetric  $g$ ,

$$\int |\nabla g|^2 dQ_T = \int |\nabla(g\Psi_*)|^2 - \mathcal{E}_{*,T} \int |g\Psi_*|^2, \quad (45)$$
where  $\mathcal{E}_{*,T}$  is total ground kinetic energy and unmarked integrals use Lebesgue measure. Expand and integrate by parts using the ground eigenvalue. The closed form  $\mathcal{D}(g)$  on the left is unitarily equivalent to the entire shifted antisymmetric form. Indeed finite alternating Fourier sums are a form core. Each is divisible by the ground determinant as a Laurent polynomial, since after multiplication by a common monomial the alternating polynomial is divisible by each difference  $z_i - z_j$  for  $z_j = e^{2\pi i x_j/T}$ . The quotient is a smooth symmetric Laurent polynomial.

The closed gradient form is Markovian by smooth contraction and closure, with constants of zero energy. It defines the reversible circular Dyson semigroup used here, on configurations without labels. On symmetric smooth functions its generator is

$$\mathcal{L} = \sum_i \partial_i^2 + \frac{2\pi}{T} \sum_{i < j} \cot\left(\frac{\pi(x_i - x_j)}{T}\right) (\partial_i - \partial_j).$$

This fixes the time normalization. The stationary Markov process can equivalently be used via its semigroup and bounded additive functionals. On the compact quotient the gradient form is regular since smooth symmetric functions are uniformly dense in continuous functions and form a core.

**Corollary 2.** For an arbitrary law  $M$  of  $T$  points, let  $\mathcal{I}_T(M \mid Q_T) = 4\mathcal{D}(\sqrt{dM/dQ_T})$ . Infinite outside the form domain or without absolute continuity. For observations with uniform origin,

$$d_L(M, Q_T) \leq CL \sqrt{\mathcal{I}_T(M \mid Q_T)/T}. \quad (46)$$
Indeed insert  $g = \sqrt{dM/dQ_T}$  into (45) and apply (44). More generally for every  $g$  of norm one in the form domain,

$$\left| \int \bar{F} |g|^2 \mathrm{d}Q_T \right| \leq CL \sqrt{\mathcal{D}(g)/T}. \quad (47)$$

The same estimate holds for complex g by (45). It requires no regularity of the measured local event.

<!-- page 34 -->

### 34 DYNAMICS

## A time-dependent local universality bound

Let  $M_t$  be the evolution from  $M$  under the preceding semigroup. Write  $\mathsf{H}(M \mid Q_T)$  for relative entropy. For a stationary run  $X_s$  let  $F$  be a fixed spatially averaged bounded test as on page 32. For  $t > 0$ ,

**Corollary 3.**

$$d_L(M_t, Q_T) \leq CL \sqrt{\frac{\mathsf{H}(M \mid Q_T)}{Tt}}, \quad (48)$$

$$\mathbb{P}_{Q_T} \left( \left| t^{-1} \int_0^t \bar{F}(X_s) \, ds \right| \geq r \right) \leq 2 \exp(-cTtr^2/L^2), \quad r > 0.$$

The second estimate is for each preassigned test. In the first line the input need not be invariant. Both comparisons use a uniform observation origin. These are finite-volume statements. The first is informative for large  $t$  compared to  $L^2\mathsf{H}(M \mid Q_T)/T$ .

### Proof of the first estimate

For a strictly positive symmetric trigonometric polynomial density  $p$  let  $p_t = e^{t\mathcal{L}}p$ . It stays bounded below by its initial minimum and is smooth by (45) and the Fourier divisibility argument. Relative entropy has derivative  $-\mathcal{I}_T$ . Put  $v = \log p_t$  and  $V_T = -\log q_T$ . Integration by parts and  $\partial_t v = \mathcal{L}v + |\nabla v|^2$  give

$$\frac{d}{dt} \mathcal{I}_T = -2 \int p_t (\|\nabla^2 v\|_{\text{HS}}^2 + \nabla^2 V_T[\nabla v, \nabla v]) \, dQ_T \leq 0.$$

For details, use  $\mathcal{L}|\nabla v|^2 - 2\nabla v \cdot \nabla \mathcal{L}v$  equal to twice the displayed integrand without  $p_t$ . The two remaining gradient-square terms cancel by symmetry of the generator under the integral. The Hessian of  $V_T$  is a sum of nonnegative pair forms. Smooth symmetry gives  $\partial_i v - \partial_j v = O(|x_i - x_j|)$  at each diagonal in local circle coordinates, cancelling the squared poles. The generator on smooth symmetric functions is smooth by division of the derivative difference. The density vanishes quadratically at each diagonal. Thus the integrations have no boundary term.

It follows that  $t\mathcal{I}_T(M_t \mid Q_T) \leq \mathsf{H}(M \mid Q_T)$ . General finite-entropy densities are approximated in  $L^1$  and entropy by these initial densities. Clip above and below, approximate by bounded positive continuous symmetric functions, then by positive trigonometric polynomials and normalize. The semigroup contracts  $L^1$ , and the closed form is lower semicontinuous on the square roots. Now use (46).

<!-- page 35 -->

## 35 TIME AVERAGES

## Sharp order of the integrated variance

For real λ, Feynman–Kac and the variational principle for the top of the spectrum give

$$\log \mathbb{E}_{Q_T} \exp \left( \lambda T \int_0^t \bar{F}(X_s) \, ds \right) \leq t \sup_{\|g\|_2=1} \left\{ \lambda T \int \bar{F}|g|^2 \, dQ_T - \mathcal{D}(g) \right\}$$

## $$\leq C t T \lambda^2 L^2.$$

For bounded measurable  $F$  the first step also follows by expanding the exponential in time-ordered integrals and using the Markov property, giving the matrix element of  $e^{t(\mathcal{L} + \lambda T\bar{F})}$  between constants. The second step optimizes (47) in  $\sqrt{\mathcal{D}(g)}$ . Chernoff for both signs gives (48).

## A matching variance estimate

For fixed  $T$ , the constant eigenfunction of  $\mathcal{L}$  is simple and isolated by (45). Write  $p_F(\lambda) = T^{-1} \sup \text{spec}(\mathcal{L} + \lambda T \bar{F})$ . Differentiation at zero gives

$$p'_F(0) = 2T\langle \bar{F}, (-\mathcal{L})^{-1} \bar{F} \rangle = 2T \int_0^\infty \text{Cov}_{Q_T}(F(X_0), F(X_s)) \, ds.$$

Indeed the first derivative vanishes by centering. The derivative of the normalized eigenvector on the mean-zero space is  $T(-\mathcal{L})^{-1}\bar{F}$ . A bounded perturbation of a simple isolated eigenvalue is analytic nearby, also obtained by the convergent resolvent series around a small enclosing circle. Spectral integration gives the second equality.

For every large  $L$  and all sufficiently large odd  $T$  relative to  $L$ , pages 27–31 supply a test in each observation class with expectation change at least  $ct'$  at kinetic cost per length  $C(t')^2/L^2$ ,  $0 < t' \leq t_0$ . Flip the test sign if needed so the derivative is positive, and use the fixed sign furnished by (42). The spatially averaged test gives that same expectation on the invariant trial state. The variational principle with (45) allows mixed states by linearity. Thus  $p_F(\lambda) \geq c\lambda t' - C(t')^2/L^2$  for  $\lambda > 0$ . Take  $t'$  a small constant times  $\lambda L^2$  near zero. Together with the upper estimate this proves

$$\sup_F \int_0^\infty \text{Cov}_{Q_T}(F(X_0), F(X_s)) \, ds \asymp L^2/T. \quad (49)$$

The supremum is over the indicated spatial averages of tests of norm at most one. This verifies the scale of (48) at the level of long-time variance. It does not give matching lower tails for all deviations.

<!-- page 36 -->

## 36 DUALITY

## Response to a bounded local interaction

There is a separate consequence of Theorem B for the ground-state energy. Use the fixed-window hypotheses (4) and nondegeneracy. At each  $z$  choose a measurable local self-adjoint, number-preserving interaction  $F_z$  of norm at most one, supported on  $z + B$ . Define

$$G_T(\lambda) = \sup_{F_z} \sup_{\omega} \left\{ \frac{\lambda}{V} \int (\omega - \omega_*) (F_z) \, dz - E(\omega) \right\}, \quad 0 < \lambda \leq 1.$$

This is the largest reduction in ground-state energy per volume after subtracting the first-order expectation in the sea. The perturbed Hamiltonian can contain terms of arbitrary particle order. The optimization also admits a purely classical perturbing observable, diagonal in positions.

Corollary 4. Under the hypotheses just stated,

$$G_T(\lambda) \asymp \lambda^2 \chi_T(\lambda).$$

The lower bound already holds with  $F_z$  the projection onto a void in  $z + J$  times a signed cosine at a single transfer, with  $J$  fixed as on page 12.

**Upper bound.** For  $E \leq 1$  put  $s = \sqrt{E}$ . By (7) the gain is at most  $C\lambda s\sqrt{\chi_T(s)} - s^2$ . If  $s \geq \lambda$  use monotonicity and optimize. If  $s < \lambda$ , use  $s^2\chi_T(s) \leq \lambda^2\chi_T(\lambda)$  and the uniform lower bound on  $\chi_T(\lambda)$ . For  $E > 1$  the trivial bound  $2\lambda - E$  suffices, including the range  $\lambda \geq 1/2$  by increasing the constant.

Lower bound. At a maximizing transfer for χT (λ) repeat the disjoint pair construction on page 12 with

αpq = wp + wq + λ bλ .

This costs at most  $b^2\lambda^2\chi_T(\lambda)$  and yields  $M \asymp b\lambda\chi_T(\lambda)$  for  $0 < b \leq 1/4$ . Multiply the negative void projection by  $\cos(k \cdot z)$ . The first-order void signal integrated against this cosine is at least  $c|J|M$ , and (20) costs at most  $C|J|^2M$ . Fix  $J$  small and then  $b$  small so the gain dominates the energy.

For example in dimension one at a fixed local range this allows a response of order  $\lambda^2 \log(2 + \min(T, 1/\lambda))$  to an inhomogeneous interaction. For translation-invariant interactions one can average the competing state over translations, giving the upper bound  $C\lambda^2$  by Theorem B. At growing range  $L$  in dimension one the corresponding position-test pressure on page 35 has sharp quadratic coefficient of order  $L^2$ .

<!-- page 37 -->

## 37 REVIEW GUIDE

## Which conclusions depend on which steps?

## The finite-dimensional core

Pages 5–12. The covariance continuity estimate for Gaussian states is known [4]. The separate step to review is the passage from an arbitrary correlated state to its covariance-matched Gaussian. In (12) orthogonality holds only after averaging over position. In (15) one must therefore put the spatial average outside the optimized trace distance. The pointwise bound for each vector in the singular expansion permits exactly this order of operations. Equation (7) requires the stated nondegeneracy for its lower bound.

Pages 14–21. The polynomial basis is chosen at the observation location. Resetting a partial basis need not preserve translation invariance. Equations (25)–(27) only use initial occupations of the modes yet to be changed. For count-weighted tests, (31) also tracks the kinetic energy of the intermediate state. Dropping this check would leave a gap in the rooted estimate.

## The sine process

Pages 22–26. A collision condition is essential for the ordinary Fisher problem. Equations (35)–(36) give the forward comparison. The converse estimate (37) is only an upper bound on the classical cost of a trial state, which suffices for the construction. The proof uses no independence hypothesis on successive gaps.

Pages 27–31. The sharpness argument needs a uniform response after averaging the displacement of the packets. The signs of the two-row minor in (40), the sum of its error estimates and the Palm cutoff in the last page are important. The lower bound allows the competing process to depend on both the observation size and the information budget. It asserts no lower bound for each individual process.

## Time and interactions

Pages 32–36. The time estimates use speed fixed by the displayed generator, unit mean spacing and odd particle number. The point of page 32 is uniformity even at arbitrarily small energies for fixed particle number. The static response on page 36 uses spatially varying interactions. Neither it nor the worst-case bound (7) requires all local measurements to have the same sign.

**Limitations.** The constants have not been optimized. The argument for the sine process uses the determinantal temperature  $\beta = 2$ . It does not prove the corresponding optimal rate for the other log gases. It also supplies no cancellation result for actual zeta ordinates. Numerical examples can test the matrix algebra and scales. The uniform bounds and limiting arguments need mathematical verification.

<!-- page 38 -->

## 38 BACKGROUND AND NEXT QUESTIONS

## Relation to earlier work

The deleted-particle variational question comes from [1]. The fixed-size argument in [2] introduced the replacement of momentum bands for invariant inputs. The proof here revisits it using covariance matching, a collective spatial projection, and a distinct construction for the lower bound. The general-temperature draft [6] uses entropy of circular gap laws and a regularized score. None of its general-temperature conclusions is needed here.

The relation between one-dimensional impenetrable particles and antisymmetric wave functions goes back to Girardeau [5]. Energy relative to a filled sea, particle–hole response, and the singularity at twice the Fermi momentum in one dimension are established topics. In particular [3] analyzes the positive-density Lieb–Thirring problem and the singularity of the one-dimensional response. We use the finite-volume, regularized, one-direction sum (5), with its normalization specified explicitly. The claims to assess here concern the entire local quantum state, its approximation for general correlated inputs, matching void measurements and two-parameter optimality for classical sine statistics.

Dyson motion has a substantial independent curvature and entropy theory. See [7] for the infinite-dimensional setting. We use only the finite circular generator on page 33. Our variance comparison concerns spatially averaged, preassigned local tests and integrated time correlations.

## References

[1] A variational criterion for the GUE conjecture, supplied research note, 14 December 2026. [2] Sharp local stability at the sine process, earlier research draft, 14 December 2026. [3] R. L. Frank, M. Lewin, E. H. Lieb and R. Seiringer, A positive density analogue of the Lieb–Thirring inequality, Duke Math. J. 162 (2013), 435–495. arXiv 1108.4246, especially Section 2 on linear response. [4] L. Bittel, A. A. Mele, J. Eisert and L. Leone, Optimal trace-distance bounds for free-fermionic states: Testing and improved tomography, arXiv 2409.17953, Theorem 1, Eq. (9). [5] M. Girardeau, Relationship between Systems of Impenetrable Bosons and Fermions in One Dimension,  
J. Math. Phys. 1 (1960), 516–523. [6] Quantitative universality for the one-dimensional log gas, companion research draft, 14 December 2026, especially pages 15–21. [7] K. Suzuki, Curvature bound of Dyson Brownian Motion, arXiv 2301.00262.

## Two questions raised by these estimates

Does the same linear observation-size law hold for the regularized score at every  $\beta > 0$ ? In the spherical problem for  $d \geq 2$ , what power of a growing observation radius replaces the fixed-window constant? The arguments here leave both questions open.

<!-- page 39 -->

## 39 NUMERICAL APPENDIX

## A test of the two-row determinant

The accompanying Python program Fermi-Checks.py uses NumPy and no external data. These are deterministic numerical checks of finite formulas, carried out in double precision. They test sensitive factors in the lower bound. They supply no uniform error estimate for the proposed theorems.

## The paired perturbation

Use the bump  $f(x) = \exp(4 - 1/(x(1-x)))$  on  $(0, 1)$ , zero elsewhere. Set  $\theta = 0.4$ ,  $\kappa = 1/32$ ,  $T = 256l + 1$  and  $m = 8$ . Use the bump  $\exp(-1/(1 - (x - 2)^2))$  on  $(1, 3)$  for the packet, normalized as on page 27. Define

$$a = \frac{d}{dt} \omega_t (\cos(\theta Z)) \Big|_{t=0}, \quad c_E = \frac{m}{T} \sum_r 8\pi a_r b_r^2, \quad E_T(\Psi_t) = c_E \sin^2 t.$$

The coefficient  $c_E$  counts both edges. The last column normalizes the observed change by  $l$  times the square root of the available information bound  $4E_T$  at infinitesimal  $t$ .

| l  | T      | 105a     | l2 cE    | 105  a /(2l | √ cE) |
|----|--------|----------|----------|-------------|-------|
| 4  | 1 025  | −4.77864 | 0.317443 |             | 4.241 |
| 8  | 2 049  | −4.78330 | 0.317753 |             | 4.243 |
| 16 | 4 097  | −4.78561 | 0.317908 |             | 4.244 |
| 32 | 8 193  | −4.78676 | 0.317986 |             | 4.244 |
| 64 | 16 385 | −4.78734 | 0.318025 |             | 4.245 |

The signal persists after averaging translations. The normalized response changes little across this range. This statistic was chosen to make the sign explicit, with no attempt to maximize the constant. At fixed  $l = 16$  we also increased the number of groups from 4 to 64 at  $T = 32lm + 1$ . The signed derivative went from  $-4.8574 \cdot 10^{-5}$  to  $-4.7935 \cdot 10^{-5}$ .

## Implementation checks

For  $T = 81$  and 17 displacements we compared the original Slater matrix with two rows replaced to the  $2 \times 2$  minor using the same spatial quadrature. Maximum absolute difference was below  $6 \cdot 10^{-18}$  in this run. That test verifies algebra at fixed quadrature. For the table, use the determinant identity  $\det(1 + AB) = \det(1 + BA)$  to work on quadrature nodes. The script compares  $96 + 4l$  and  $144 + 5l$  Gauss–Legendre nodes, with 257 and 401 displacements respectively. The change was below  $10^{-12}$  for the quantities before rescaling. The refinement check provides no certified integration bound.

<!-- page 40 -->

## 40 NUMERICAL APPENDIX

## An inhomogeneous comparison

For each odd  $T$ , take the transfer  $2\pi$  of page 13 with  $0 < r \leq 1$ . In the rotation on page 12 use  $\alpha_r = 0.2/(1 + 4\pi rT)$ . The table records the partial sum

$$X = T^{-1} \sum_{0 < r \leq 1} (4\pi r + 1/T)^{-1}, \quad E = T^{-1} \sum_{0 < r \leq 1} 4\pi r \alpha_r^2$$

on the half-shifted grid, together with the root mean square void probability change v for an interval of length 0.1. This uses a particular strip of momenta and a particular transfer. The supremum in (5) could be larger.

| T      |         | X |                | E    |               | v | v/√ E   |
|--------|---------|---|----------------|------|---------------|---|---------|
| 129    | 0.06266 |   | 1.4881 · 10−7  |      | 1.3521 · 10−5 |   | 0.03505 |
| 513    | 0.07991 |   | 1.2030         | 10−8 | 4.3359 · 10−6 |   | 0.03953 |
| 2 049  | 0.09739 |   | 9.2061 · 10−10 |      | 1.3230 · 10−6 |   | 0.04360 |
| 8 193  | 0.11494 |   | 6.8043 · 10−11 |      | 3.9053 · 10−7 |   | 0.04734 |
| 32 769 | 0.13250 |   | 4.9074 · 10−12 |      | 1.1255 · 10−7 |   | 0.05081 |

The code uses the determinant for the empty interval with 30 Gauss–Legendre nodes and 64 equally spaced phases per period. As a normalization check it compares the change of the compressed trace against the direct integral of  $2M \cos(2\pi x)$  from page 12. The numerical void change is small in absolute value. Its ratio to  $\sqrt{E}$  increases with the partial sum  $X$ , as expected for the inhomogeneous construction.

## A check with a non-Gaussian input

The program compares a coherent superposition of occupations {1, 2} and {0, 3} with its dephased mixture. The two states have the same one-particle density. It adds a fresh mode and applies the rotation of page 7. For an observable equal to a product of two spatial mode counts, it extracts the linear component by normalized Majorana traces. At 23 angles the difference of the linear contributions was below 10−12, while the nonlinear contribution reached 0.125 in absolute value. This checks the cancellation in a case where the full derivatives differ.

Reproduction. Run python Fermi-Checks.py with Python 3.10 or later and NumPy. The code checks orthonormality, covariance cancellation, determinant reduction, numerical refinement, signed response and the count normalization. No simulation of the infinite point process or the Dyson dynamics is used.
