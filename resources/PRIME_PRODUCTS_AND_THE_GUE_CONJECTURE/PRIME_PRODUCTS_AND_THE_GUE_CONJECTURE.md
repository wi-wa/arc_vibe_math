<!-- Converted from PRIME_PRODUCTS_AND_THE_GUE_CONJECTURE.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Prime products and the GUE conjecture

A finite Frobenius model and a reconstruction theorem

How much of the prime side of the explicit formula determines the full law of zeta zeros? The answer developed here uses primes up to any fixed power just above the square root of the observation height. It requires the full joint distribution of the prime sums.

Use natural logarithms unless indicated. Fix  $1/2 < b < 1$ , take  $U$  uniform on  $[T, 2T]$ , put  $L = \log T / (2\pi)$  and let  $\mathcal{S}$  denote the unit sine process, with correlation densities  $\det[S(x_i - x_j)]$ ,  $S(x) = \sin(\pi x) / (\pi x)$  and  $S(0) = 1$ . Write  $\hat{f}(u) = \int f(x) e^{-2\pi i u x} \, dx$ .

**Theorem 1** Let  $f$  range over real functions with  $\hat{f} \in C_c^\infty((-b, b))$ . Define

$$a_p = \frac{\log p}{\sqrt{p} \log T} \hat{f} \left( \frac{\log p}{\log T} \right), \quad X_T(f) = -2 \operatorname{Re} \sum_{p < T^b} a_p p^{iU}.$$

$$\operatorname{Re} \sum_{p \leq T^b}$$

Then full GUE for the ordinates of the nontrivial zeta zeros, counted with multiplicity, is equivalent to

$$\mathbb{E} e^{i\mathbb{X}_T(f)} \rightarrow D(f) := \mathbb{E}_{\mathcal{S}} \exp\left(i \sum_{x \in \mathcal{S}} f(x) - i\hat{f}(0)\right) \quad \text{for every } f. \quad (\text{P})$$

The equivalence uses no Riemann hypothesis. Page 8 reduces this to rational combinations of rational translates of a single function.

**Theorem 2** Page 9 gives an equivalent formulation. The terms supported on exact equality of prime products give a Gaussian characteristic function. Distinct coprime squarefree products of size at most  $H_T = o(T \log T)$  contribute  $o(1)$  in aggregate for  $H_T \geq T$ . The remaining signed sum is supported on larger products whose ratios differ from one by  $O((\log \log T)/T)$ .

**Theorem 3** The remaining sum cannot tend to zero on every test. Pages 15–16 prove this unconditionally for the actual primes. Pages 20–21 show that both products can be taken above  $T(\log T)^{2-\epsilon}/2$  and their difference above  $(\log T)^{1-\epsilon}$  for fixed  $0 < \epsilon < 1$ .

Unresolved I do not establish the limit of that remaining sum. The Frobenius construction on pages 2–3 and 18–19 is a restricted model for the proposed absolute shtukas. It describes exactly which tensor indices coincide. Theorem 2 shows why the arithmetic beyond those coincidences is essential.

The proofs in this draft are offered for scrutiny. Theorem 1 uses no results from the earlier Dyson generator argument. The supplied two-error theorem is used for the resource bound on page 3. Pages 18–21 identify the differences with extension orders and remove another range by a sieve.

<!-- page 2 -->

## 02 / GEOMETRY

## Finite modifications over the integers

A classical shtuka has a vector bundle and a Frobenius identification away from specified places [1]. In mixed characteristic there is a separate residue Frobenius for each prime. We give a concrete category with that feature and compatible tensor operations. A full theory over an absolute product of arithmetic curves would require additional geometric constructions.

## A model with commuting Frobenius lifts

Take a finite prime set  $P$ ,  $R = \mathbb{Z}[z, z^{-1}]$ , and the commuting ring homomorphisms  $\phi_p(z) = z^p$ .  $\phi_p|_{\mathbb{Z}} = \text{id}$  for  $p \in P$ . Each reduces to the  $p$ -power map modulo  $p$ . This is the toric example of Frobenius lifts from  $\Lambda$ -geometry [2]. The section  $z = 1$  is fixed by all of them.

Take finite free  $R$ -modules  $M$  with an isomorphism  $\phi_p^*M \rightarrow M$  after inverting  $p$  for each  $p \in P$ . In bases write its matrix  $A_p \in \mathrm{GL}_r(R[1/p])$ . Require

$$A_p \phi_p(A_q) = A_q \phi_q(A_p) \quad (p, q \in P). \quad (1)$$

A morphism  $C : M \rightarrow N$  is integral and satisfies  $CA_p = B_p \phi_p(C)$  for the target matrices  $B_p$ . The exceptional divisors are vertical, over the primes in  $P$ . Direct sums, tensor products and duals use block sums, Kronecker products and inverse transposes. They preserve (1) by matrix multiplication. The usual evaluation and coevaluation are morphisms. Restricting the prime set forgets the corresponding structures. Evaluation at  $z = 1$  gives a lattice with commuting rational automorphisms, each invertible over  $\mathbb{Z}[1/p]$  at its own index  $p$ .

## Classification of the lines

Assume  $2 \in P$ . A unit of  $R[1/p]$  has the form  $\epsilon_p p^{d_p} z^{m_p}$ ,  $\epsilon_p = \pm 1$ ,  $d_p, m_p \in \mathbb{Z}$ . Equation (1) forces

$$(p - 1)m_q = (q - 1)m_p.$$

Thus  $m_p = m_2(p - 1)$ , removed by the basis change  $z^{-m_2}$ . Integral basis changes are  $\pm z^k$ , so the remaining data  $(d, \epsilon)$  classify the lines. Tensor product adds  $d$  and multiplies signs. Duality negates  $d$  and preserves signs. For nonnegative  $d_p$ , the length of the cokernel of the comparison over the local ring at  $(p)$  is  $d_p$ .

For two constant lines a morphism is a Laurent polynomial  $c$  satisfying  $c(z^p) = \alpha_p c(z)$  for nonzero constants  $\alpha_p$ . A finite exponent set fixed under multiplication by two is contained in  $\{0\}$ . Hence the morphism group is  $\mathbb{Z}$  for equal labels and zero otherwise. This computes all morphisms between finite sums of these lines entry by entry.

We work only with this explicitly defined category. It supplies no general moduli theorem, cohomological trace formula, or identification with another proposed construction of absolute shtukas over Spec Z.

<!-- page 3 -->

## 03 / TENSOR GEOMETRY

## Exact matching and archimedean time

Give the line of label  $(d, \epsilon)$  the real degree  $d_\infty = \sum_{p \in P} d_p \log p$ . On positive lines, this is the logarithm of the product of the local indices. It extends additively to duals. Let  $L_p$  have exponent one at  $p$ , zero elsewhere, with positive signs. For  $V = \bigoplus_{p \in P} L_p$  the degree operator  $H$  is diagonal in the indicated basis,  $He_p = (\log p)e_p$ .

On  $V^{\otimes r} \otimes (V^\vee)^{\otimes s}$ , the induced degree is

$$\log(m/n), \quad m = p_1 \cdots p_r, \quad n = q_1 \cdots q_s.$$

Unique factorization and the line calculation identify the degree-zero submodule with the sum of the trivial lines. It records all ways of matching prime factors with multiplicity. Integration of  $\exp(iuH)$  for time  $u \in [T, 2T]$  gives instead the multiplier

$$K(T \log(m/n)), \quad K(v) = \int_1^2 e^{itv} dt. \quad (2)$$

On every fixed finite row it tends to the trivial-line projector. On rows growing with T the convergence can fail even in normalized Frobenius norm, as shown on page 11.

What arithmetic tensor geometry can certify

For  $r \geq 1$  the integral tensor

$$\sum_{p \in P} e_p^{\otimes r} \otimes (e_p^V)^{\otimes r}$$
is a morphism from the unit object since each term has zero label. It copies a single prime index across 2r factors. In the chosen bases its underlying tensor is the diagonal of dimension |P| from the supplied Arithmetic tensor geometry [3]. Place the factors at distinct planar sites S.

Conditional on [3, Corollary 1.2], fix  $P, S, r$  and take  $k$  copies. If the approximation is a sum of  $2^{o(k)}$  restrictions of wire products, has denominator dividing  $2^{b_k}$ , and the remaining errors are an entrywise multiple of  $2^{q_k}$  plus a vanishing relative Frobenius error,  $q_k \geq 1$ ,  $b_k = o(q_k)$ , some wire product has cost at least

$$k \Delta(S) \log_2 |P| - o(k),$$

where  $\Delta(S)$  is half the convex hull perimeter. Application of the corollary is direct, since forgetting the Frobenius maps preserves the local tensor restrictions. In particular, labeling primes by the lines above preserves the shared-index lower bound.

The archimedean evolution retains the actual degrees. Exact matching retains only whether their difference vanishes. Formula (2) makes the distinction quantitative at scale 1/T.

For a line of degree  $\log p$ , its Mellin weight is  $p^{-s}$ . Taking the negative derivative of  $\log(1 - p^{-s})^{-1}$  produces  $(\log p) \sum_{k\geq 1} p^{-ks}$  for  $s > 1$ . This explains the logarithmic weights used on the next pages.

<!-- page 4 -->

## 04 / THE EXPLICIT FORMULA

## Keeping the horizontal locations of zeros

For a nontrivial zero  $\rho = \beta + i\gamma$  form the marked point

$$z_\rho = L(U - \gamma) + \mathrm{i}L(\beta - 1/2) = x_\rho + \mathrm{i}y_\rho.$$

Use all zeros with multiplicities. The multiset  $Z_T$  is closed under conjugation by the functional equation. The reflected orientation gives the positive prime phase in (5). Since  $S$  is even, reflection preserves the target law. Let  $\Xi_T$  be its projection onto the real axis. Full GUE means convergence of the factorial measures of  $\Xi_T$  against continuous compact tests at every fixed order to those of  $\mathcal{S}$  [4]. Including negative ordinates has no effect on any fixed real window as  $T$  grows.

## Local tightness and tails

For each fixed integer  $j \geq 1$  let  $N_{\pm}(j)$  count the projected points from zero to  $\pm j$ . By Fujii's estimate and the zero counting formula [4, Theorem 34 and (37)],

$$\limsup_{T \rightarrow \infty} \mathbb{E} |N_{\pm}(j) - j|^{2k} \ll_k \log^k(3+j) \quad (k \geq 1). \quad (3)$$

The implied constant is uniform in j in this order of limits. The shift is j/L, eventually bounded by one, and the main term error is O(j/ log T). For negative shifts translate the height integral. Moreover expected counts of fixed intervals tend to their length, by averaging the counting formula or counting the heights that place each ordinate in the interval.

For each unit cell  $a \leq x < a + 1$ ,  $a \in \mathbb{Z}$ ,  $|a| \leq T$ , the expected number of points there with  $|y| > v$  is  $O(e^{-cv})$  for some  $c > 0$ , uniformly in  $v \geq 0$ . Indeed each zero is sampled on a set of heights of length at most  $1/L$ . All relevant ordinates lie in  $[T/2, 3T]$ . Apply the Selberg–Jutila density bound [5, Theorem 2.4] at displacement  $v/L$  on both sides, using  $1 - \bar{\rho}$  for the left side. At  $v = 0$  use the full count if needed.

Consequently, with probability at least 1 − ϵ, simultaneously in those cells,

$$\#\{a \leq x < a+1\} \leq C_\epsilon(2 + |a|)^2, \quad |y| \leq C_\epsilon \log(2 + |a|). \quad (4)$$

This follows by Markov's inequality and two summable union bounds. For  $|a| > T$  the deterministic estimates  $|y| \leq L/2$  and count  $O(\log(3 + T + |a|))$  suffice by the zero counting formula.

If  $\hat{f}$  is smooth and supported in  $[-b, b]$ , integration by parts gives  $|f(x + iy)| \leq C_{f,N} e^{2\pi b|y|} (1 + |x|)^{-N}$  for every  $N$ . By (4), the tail of  $\sum_{z \in Z_T} f(z)$  past  $|x| > R$  tends to zero in probability uniformly as  $R \rightarrow \infty$ . Choose the probability tolerance first, then  $N$ .

Off-line zeros are kept as conjugate pairs. Their marks need control in probability. Uniform high moments of the exponential of a mark are unnecessary.

<!-- page 5 -->

## Reduction to primes below a fixed power

The explicit formula for complex ordinates [5, Theorem 2.1] gives, for every real band test used on page 1,

$$\sum_{z \in Z_T} f(z) = \hat{f}(0) - 2 \operatorname{Re} \sum_{p^k \leq T^b} \frac{\log p}{p^{k/2} \log T} \hat{f} \left( \frac{k \log p}{\log T} \right) p^{ikU} + o(1). \quad (5)$$

In this convention the term with coefficient  $\hat{f}(k \log p / \log T)$  has phase  $p^{ikU}$ . To check the normalization, the transform of  $v \mapsto f(L(U - v))$  is  $L^{-1}e^{-2\pi iU\xi} \hat{f}(-\xi/L)$ . The archimedean density is  $\log(|v|/(2\pi))/(2\pi) + O(1/|v|)$  for large  $|v|$ . Integrating against the translated test gives  $\hat{f}(0) + O_f(1/\log T)$ . The pole terms at the two imaginary arguments of the unscaled test are negligible by page 4, since the real displacements have size comparable to  $TL$ . These errors are uniform in  $U$ .

For integers  $n \leq N = T^b$ , the off-diagonal matrix in the second moment of  $\sum c_n n^{iU}$  has row sums of absolute values  $O(N \log(2N)/T) = o(1)$ . Indeed  $|K(T \log(m/n))| \leq 2N/(T|m - n|)$  for  $m \neq n$ . Thus the part of (5) with  $k \geq 2$  has second moment

$$\ll_f (\log T)^{-2} \sum_p \sum_{k \geq 2} (\log p)^2 p^{-k} = O_f((\log T)^{-2}).$$

It follows that  $\sum_{z \in Z_T} f(z) - \hat{f}(0) - X_T(f) \rightarrow 0$  in probability, jointly for every finite list of tests.

## What survives in a subsequential limit

The bounds on page 4 give tightness of the marked point measures in the vague topology, jointly with their projections. On bounded real windows, the probability of a mark beyond  $M$  is  $O_R(e^{-cM})$ . Thus for every subsequential joint limit  $(Y, \Xi)$ , the real projection of  $Y$  equals  $\Xi$  almost surely. Each fixed real endpoint has zero probability of a point there, by the first-moment estimate. Counts have uniform moments of all fixed orders by (3). The intensity of  $\Xi$  is one.

A summable union bound in the limiting version of (3), with k large, gives almost surely

$$N_{\pm}^{\pm}(r) = r + O((1+r)^{1/3}), \quad |\operatorname{Im} z| \leq C \log(2 + |\operatorname{Re} z|) \quad (z \in Y). \quad (6)$$

For counts use integer  $r$  and monotonicity. For marks pass the cell estimates to the limit with a slightly enlarged cell and apply Borel–Cantelli. Truncation using (4) proves convergence in law of the sums in (5) along this subsequence to  $\sum_{z \in Y} f(z)$ .

The sine process also satisfies the counting bound (6). The count of an interval for a determinantal projection is a sum of independent Bernoulli variables in law. Its variance is  $O(\log(2 + r))$  by integrating  $|S(x - y)|^2$  across the boundary. Bernstein's inequality gives the stated discrepancy.

<!-- page 6 -->

06 / RECONSTRUCTION

## A gap in the data forces exponential decay

Suppose X,Y are conjugation-invariant configurations in C satisfying (6), with no point on the imaginary axis. Assume their sums agree on every band test from page 1. Complex linear combinations allow complex tests as well. Define the real entire function

$$P_Y(w) = \lim_{R \rightarrow \infty} \prod_{z \in Y, |\operatorname{Re} z| \leq R} (1 - w/z),$$

and similarly for  $X$ . The symmetric sum of  $1/z$  converges by (6), partial summation of the signed real counts, and the summable correction  $O(\log |x|/x^2)$  for large  $|x|$ . The sum of  $|z|^{-2}$  converges off a fixed compact set. Hence the products converge locally uniformly and have precisely the indicated zeros.

## Two growth bounds

Both functions are of finite exponential type. At radius  $r \geq 2$  bound the logarithms inside  $|x| \leq 2r$  from above by  $\log(1 + r/|x|)$  and sum in dyadic shells, using  $O(1 + R)$  points up to  $R$ . The result is  $O(r)$  with constants depending on the configuration. In the tail expand the logarithms to linear order and use the bounded signed reciprocal sum and  $O(1/r)$  square sum. More precisely,

$$\log |P_Y(iv)| = \pi v + o(v), \quad v \rightarrow +\infty. \quad (7)$$
For the real projections this is the sum of  $\frac{1}{2} \log(1 + v^2/x^2)$ . Integration against unit density gives  $\pi v$  by differentiation. Integrating the discrepancy in (6) by parts costs  $O(v^{1/3} + \log(2 + v))$ , splitting at one and using the absence of points near zero below one. Replacing  $x$  by  $x + iy$  changes denominator logarithms by a summable amount. For numerator logarithms the derivative in  $y$  has magnitude  $|v - y|/(x^2 + (v - y)^2)$ . For  $|x| \leq 2v$  this is  $O(1/v)$  for large  $v$ , and beyond  $2v$  it is  $O((v + \log(2 + |x|))/x^2)$ . Summation costs  $O(1 + \log^2(2 + v))$ . Conjugation gives the lower ray.

## A test for the logarithmic derivative

Choose  $1/2 < a < d < b$  and a smooth probability density  $\omega$  supported in  $(a, d)$ . For  $v > 0$  set

$$E_v(z) = \int \omega(r) e^{-2\pi(v+iz)r} \, dr, \quad g_v(z) = \frac{1 - E_v(z)}{iv - z} = -2\pi i \int \omega(r) \int_0^r e^{-2\pi(v+iz)t} \, dt \, dr.$$
The singularity is removable. Its Fourier support lies in [−d, 0], but the transform has a jump at zero. Page 7 treats this endpoint explicitly.

<!-- page 7 -->

## 07 / RECONSTRUCTION

## A unique splitting and a movable zero

Multiply  $g_v$  by  $\psi(\delta z)$ , where  $\psi$  is even with smooth compact Fourier support and  $\psi(0) = 1$ . For small  $\delta > 0$  the product is an admissible complex test. Its sums tend to the symmetrically ordered sums of  $g_v$  as  $\delta \downarrow 0$ . Here are the details. For fixed  $v$ , integration by parts in  $r$  gives  $g_v(z) = -1/x + O_v(\log(2 + |x|)/x^2)$  at large  $|x|$ , using (6). The factors  $\psi(\delta z)$  are uniformly bounded on that region for small  $\delta$ . Replacing them by  $\psi(\delta x)$  costs  $O(\log(2 + |x|)/|x|)$  per factor by the derivative estimate on page 4, since  $\delta \log(2 + |x|) \ll 1 + \log(2 + \delta|x|)$ . The leading signed  $1/x$  series passes to the limit by summation by parts, using the uniformly bounded total variation of  $\psi(\delta x)$  on the positive ray and evenness.

For large  $v$ ,  $\sum_{z \in Y} |E_v(z) / (iv - z)| \ll_N (1 + v)^N e^{-2\pi av}$  for some fixed large  $N$ . Indeed integration by parts  $N$  times gives a factor  $(1 + |x|)^{-N}$  against at most polynomial growth from  $e^{2\pi d|y|}$ . The denominator is bounded away from zero. Therefore the difference of the two logarithmic derivatives at  $iv$  is exponentially small with this same bound. Integrate along the ray and use (7) to obtain a nonzero constant  $c$  with

$$P_X(iv) - cP_Y(iv) = O(e^{-\eta v}) \quad \text{for any } 0 < \eta < 2\pi a - \pi. \quad (8)$$

On the lower ray the corresponding constant is $\bar{c}$.

## The splitting

An entire function of finite exponential type decaying exponentially on both imaginary rays is zero. Rotate by  $i$  and apply the  $L^2$  Paley–Wiener theorem. Its transform has compact support and is analytic in a strip by exponential decay. If  $c$  is real, (8) consequently gives  $X = Y$ . Otherwise

$$P_X = A + B, \quad A = \frac{\bar{c}}{\bar{c} - c} (P_X - cP_Y), \quad B = \overline{A(\bar{z})}$$

where $A$ decays on the upper ray and B on the lower ray. Such a splitting is unique by the same argument and remains a splitting after multiplication by a polynomial.

**Moving one zero** Suppose  $X$  is real and simple,  $X \neq Y$ , and replace  $x_0 \in X$  by a different  $x_1 \neq 0$  to get  $X'$ . If  $X'$  also has a distinct partner  $Y'$  agreeing in the band, then  $x_0 \in Y$ . Indeed  $(z - x_0)P_{X'} = (x_0/x_1)(z - x_1)P_X$ . Uniqueness forces the same identity for the upper parts. Evaluation at  $x_0$  gives  $A(x_0) = 0$ , hence  $P_Y(x_0) = 0$ .

The assertion is about a change to one configuration. The two partners $Y, Y'$ need not be related by a corresponding change. This is important when the only available information is equality in law.

<!-- page 8 -->

## Why the sine law is identifiable

Lemma Let X have the sine law and let Y have the properties of a subsequential limit on page 5. If their band statistics have the same joint distributions, then Y is real and has the sine law.

Choose a countable dense set of Fourier tests, taking a countable exhaustion by compact subintervals and the usual smooth topology on each. The sums are continuous in that topology by (6) and the bounds of page 4. Couple the configurations by conditioning each on its countable vector of statistics, which has the same law for both. Regular conditional distributions exist on the standard Borel spaces of locally finite point measures. Almost surely the sums now agree for every test, including all the tests used on pages 6–7.

Fix any rational interval I and restrict the coupled law to the event that $X \neq Y$ and $X$ has exactly one point in I. Condition this finite measure on the exterior of X. The conditional position in I is nonatomic. In fact the exterior conditional law of the sine process has a density in the one-point sector by Bufetov [6, Theorem 1.1]. Restriction to an event in the coupled space weights this conditional law by a number in [0, 1] before normalization, so it preserves absolute continuity.

Draw twice independently from this restricted conditional law. The two  $X$  configurations differ by moving the unique inside point almost surely, and both have distinct partners. Page 7 implies that the original inside point belongs to the original  $Y$ . Use all rational intervals to isolate every point of the simple process  $X$ . We conclude  $X \subseteq Y$  almost surely, also on the equality event. Since both real projections have intensity one, the expected extra count is zero on every bounded interval. Hence  $X = Y$  almost surely.  $\square$ 

## Proof of Theorem 1

Assume (P). Linear combinations of tests and (5) give the joint laws in the lemma for every subsequential limit by the characteristic function criterion. Thus every projected limit is sine. Uniform local count moments yield all factorial correlations. Conversely, full GUE yields local convergence to sine by [4] or the moment method. Every marked limit must be real, since any nonreal point would have a conjugate partner with identical projection, violating simplicity. Equation (5) and the tail bound now give (P). □

## One test function with many translates

Choose  $g$  with  $\hat{g}(u) = \exp(1 - 1/(1 - (u/b)^2))$  on  $|u| < b$ , zero elsewhere. Its support reaches the endpoints. The proof of (5) still applies since  $b < 1$ . If the statistics agree for rational translates, continuity gives agreement for all translates. Any interior test  $f$  is  $g * k$  for Schwartz  $k$  with transform  $\hat{f}/\hat{g}$ , extended by zero. Integrate the translate identity against  $k$ . The interchange is justified by polynomial growth of the sums of absolute translates from (6). The same coupling proof works. Rational coefficients suffice by continuity of characteristic functions.

The input is the joint law of linear statistics. Equality of factorial correlations on a restricted frequency region is weaker because products of sums also have repeated indices. Merging indices adds frequencies. See [7] for the lattice mimicry phenomenon.

<!-- page 9 -->

## 09 / THE ARITHMETIC RESIDUAL

## A finite sum over squarefree products

Write  $V(f) = \int_0^b u|\widehat{f}(u)|^2 du$  and  $V_T = \sum_p |a_p|^2$ . Partial summation and the prime number theorem give  $V_T \rightarrow V(f)$ . Also  $\max |a_p| = O_f(1/\log T)$ . Put  $s_p(u) = 2 \operatorname{Re}(a_p p^{iu})$  and

$$Q_T(u) = \prod_{p \leq T^b} (1 - \mathrm{i}s_p(u)).$$

This product satisfies  $|Q_T(u)| \leq e^{2V_T}$  uniformly. Expanding the logarithm of each factor at one gives

$$\sum_p \log(1 - \mathrm{i}s_p(U)) = \mathrm{i}X_T(f) + V_T + \mathrm{Re} \sum_p a_p^2 p^{2\mathrm{i}U} + O_f \left( \sum_p |a_p|^3 \right).$$
The last sum is  $o(1)$ , and the oscillatory term has mean square  $O(\sum |a_p|^4) = o(1)$  by page 5 with doubled frequencies. Uniform boundedness then gives  $\mathbb{E}e^{\mathrm{i}X_T(f)} = e^{-V_T} \mathbb{E}Q_T(U) + o(1)$ .

On squarefree products of primes at most  $T^b$  define

$$c_m = \prod_{p|m} (-\mathrm{i}a_p), \quad d_n = \prod_{p|n} (-\mathrm{i}\overline{a_p}).$$

Use one at the empty product and zero elsewhere. Expansion gives  $Q_T(u) = \sum_{(m,n)=1} c_m d_n (m/n)^{iu}$ . Each term uses a single line of page 2 with degree  $\log(m/n)$ . The equality contribution is exactly one.

Choose a nonnegative even Schwartz probability density  $\rho$  with angular transform  $\varphi(v) = \int \rho(u) e^{ivu} du$  supported on  $[-1, 1]$ . Square the inverse transform of a real even smooth bump on  $[-1/2, 1/2]$  and normalize. Put  $M_T = \log \log T$  and  $K_T(v) = K(v) \varphi(v/M_T)$ . This amounts to convolving  $\mathbf{1}_{[1,2]}$  with  $M_T \rho(M_T \cdot)$ , at  $L^1$  cost  $O(1/M_T)$  by translation. The uniform bound on  $Q_T$  makes the resulting error  $o(1)$ .

**Theorem 2** Let  $T \leq H_T = o(T \log T)$  and set

$$R_T(f) = \sum_{\substack{(m,n)=1, \max(m,n) > H_T \\ 0 < |\log(m/n)| \leq M_T/T}} c_m d_n K_T(T \log(m/n)).$$

Then  $\mathbb{E}e^{\mathrm{i}X_T(f)} = e^{-V(f)}(1 + R_T(f)) + o_f(1)$ . Thus GUE is equivalent to

$$R_T(f) \longrightarrow e^{V(f)}D(f) - 1 \quad \text{for every } f. \quad (\mathrm{R})$$

The sine target is explicit. With  $v = e^{\mathrm{i}f} - 1$ , multiply  $e^{-\mathrm{i}\widehat{f}(0)}$  by the Fredholm series with terms  $(k!)^{-1} \int \prod_i v(x_i) \det[S(x_i - x_j)] \, dx$ . Hadamard's inequality bounds each term by  $\|v\|_1^k / k!$ .

<!-- page 10 -->

## 10 / THE ARITHMETIC RESIDUAL

## Removing all products up to the cutoff

It remains to show that the distinct coprime pairs with  $\max(m, n) \leq H_T$  contribute  $o(1)$ . First for  $m, n \leq N_0 = T/(\log T)^2$  the off-diagonal row sums of absolute values of  $K_T(T \log(m/n))$  are  $O(N_0 \log(2N_0)/T) = o(1)$ , as on page 5. Both coefficient vectors have bounded squared norm  $\prod_p (1 + |a_p|^2)$ . Hence even the absolute sum over this square is  $o(1)$ .

## Where the squared coefficients lie

Let  $\tau$  denote the divisor count and set  $w(m) = \tau(m)|c_m|^2 = \tau(m)|d_m|^2$ . Its total mass is  $\prod_p(1 + 2|a_p|^2) = O_f(1)$ . For any  $X \geq N_0/2$ ,

$$\sum_{X \leq m \leq 4X} w(m) \log m = \sum_{\ell} w(\ell) \sum_{\substack{X / \ell \leq p \leq 4X / \ell}} 2|a_p|^2 \log p \ll_f 1. \quad (9)$$

The equality uses squarefreeness and  $\log m = \sum_{p|m} \log p$ . The inner bound uses  $|a_p|^2 \ll_f 1/p$  and  $\sum_{x \leq p \leq 4x} \log p/p = O(1)$  uniformly by Chebyshev's estimate. The mass in each such interval is consequently  $O_f(1/\log T)$ .

## A local operator bound

For  $m, n$  in  $[X/2, 2X]$  the matrix  $G_{mn} = K_T(T \log(m/n))$  has operator norm  $O(1 + X/T)$ . For the unsmoothed matrix, majorize the time density by a fixed nonnegative smooth compact function equal to one on  $[1, 2]$ . This majorizes the positive Gram form. The new entries are  $O((1 + T|m - n|/(2X))^{-2})$  by Fourier decay. Row summation and averaging diagonal unitary conjugations for the smoothing give the claim. The same bound holds for  $G - I$  and all rectangular submatrices. Partition maxima  $> N_0$  into dyadic intervals  $(X, 2X]$ , clipping the last at  $H_T$ . Since  $K_T$  vanishes outside the band on page 9, both integers then lie in  $[X/2, 2X]$ . The condition on the maximum is a difference of two square restrictions there. Write  $\mathbf{1}_{(m,n)=1} = \sum_{\ell|m, \ell|n} \mu(\ell)$ . For each square apply the norm bound after restricting both variables to multiples of  $\ell$  and sum over  $\ell$ . The squared coefficient norms sum to at most  $\sum_{X/2 \leq m \leq 2X} w(m)$ . Thus the total cost is

$$\ll_f \sum_X \frac{1 + X/T}{\log T} \ll_f \frac{\log \log T + H_T/T}{\log T} = o(1). \quad (10)$$

This proves Theorem 2. $\square$

One may take  $H_T = T\sqrt{\log T}$ . Both products in the remaining sum are then larger than  $H_T/2$  for large  $T$ . All their individual prime factors remain below  $T^b$ .

<!-- page 11 -->

## 11 / A GEOMETRIC OBSTRUCTION

## Near matches are plentiful at the next order

Take  $1/2 < \alpha < b$  and let  $P_0$  consist of primes in  $[T^\alpha, 2T^\alpha]$ . Consider the distinct products  $a = pq$  with  $p, q \in P_0$  and  $p \leq q$ . By unique factorization and the prime number theorem their number is

$$M \asymp T^{2\alpha} / (\log T)^2 \gg T.$$
Use the direct sum of the lines  $L_p \otimes L_q$  indexed by these products. On its tensor product with its dual the exact matching array is  $I_M$ . The averaged array in (2) is  $G_{a,c} = K(T \log(a/c))$ .

## The two arrays separate in norm

The numbers  $\log a$  lie in an interval of length  $\log 4$ . Split it into  $O(T)$  bins of length at most  $1/(2T)$ . If two products are in the same bin then  $|G_{a,c}| \geq 1/2$  by the integral formula. The sum of squared occupancies is  $\gg M^2/T$  by Cauchy–Schwarz. Removing  $M$  diagonal pairs leaves

$$\|G - I_M\|_F / \sqrt{M} \gg \sqrt{M/T} \longrightarrow \infty.$$

Conversely  $G$  itself has low rank approximations at high precision. Subtract a common center from all  $\log a$  and approximate the vector  $v(u) = (e^{iTu(\log a - \text{center})})_a$  on  $1 \leq u \leq 2$  by its Taylor polynomial of degree  $D$ . The coordinate error is at most  $(2T \log 4)^{D+1} / (D + 1)!$  by the real-parameter integral remainder. Taking  $D = C_1(T + \log M)$  with  $C_1$  large makes this at most  $M^{-3}$ . The Gram integral of the approximants has rank at most  $D + 1 = o(M)$  and entrywise error  $O(M^{-3})$ .

## Adding an integral correction cannot restore exact matching

For clarity, consider *any* sequence of dyadic rank- $o(M)$  matrices  $Z$ , denominator dividing  $2^d$ , and  $J$  entrywise in  $2^q \mathbb{Z}$ , with  $d = o(q)$  and  $q \geq 1$ . Then

$$\liminf \frac{\|I_M - Z - J\|_F}{\sqrt{M}} \geq 1.$$

Here is a direct minor proof in the style of [3, Theorem 2.1]. Otherwise along a subsequence the error is  $\leq \epsilon\sqrt{M}$  for fixed  $\epsilon < 1$ . The rank  $s$  of  $Z + J$  is at least  $(1 - \epsilon^2)M$  by its kernel. A nonzero minor of order  $s$  has modulus at least  $2^{q(s-r)-dr}$  for  $r = \text{rank } Z$ , by expanding rows. Page 12 treats growing and bounded moduli separately.

Large unweighted Frobenius error does not establish the sign of a weighted sum. That sign depends on cancellation. The calculation rules out replacing the time average by the exact matching projector in norm.

<!-- page 12 -->

## 12 / A GEOMETRIC OBSTRUCTION

## Changing signs preserves all exact matches

To finish page 11, if  $q \rightarrow \infty$  the minor lower bound has logarithm  $\gg qM$ , whereas the arithmetic-geometric mean bound on its singular values gives modulus at most  $((1 + \epsilon)\sqrt{M/s})^s = \exp(O_\epsilon(M))$ . If  $q$  stays bounded on a subsequence then  $d = 0$  eventually. The error is integral, so at least  $(1 - \epsilon^2)M$  columns have zero error. In these columns  $Z$  equals the corresponding identity columns modulo two, forcing rank at least  $(1 - \epsilon^2)M$  even over the rationals. Passing to one of the two subsequences exhausts the possibilities.  $\square$ 

## A test of what the tensor information determines

Give  $L_p$  the sign  $\varepsilon_p \in \{\pm 1\}$  at its own prime and keep all other signs positive. Apply this convention to every tensor power and dual. A tensor with degree label  $d$  acquires the character  $\prod \varepsilon_p^{d_p}$ . Equality of labels and every contraction between equal labels is unchanged. In particular all shared-index tensors of page 3 and all local lengths are unchanged. The signed trace inserts this character in addition to the time evolution. It replaces  $a_p$  by  $\varepsilon_p a_p$ .

**Proposition** Put  $r_p = |a_p|$ . For independent fair signs let  $C_T^\varepsilon(f) = \mathbb{E}_U \exp(-2\mathrm{i} \operatorname{Re} \sum_p \varepsilon_p a_p p^{\mathrm{i}U})$ .

Then

$$C_T^\varepsilon(f) \longrightarrow e^{-V(f)} \quad \text{in } L^2(\varepsilon). \quad (11)$$

Write  $h_p(u) = -2 \operatorname{Re}(a_p p^{\mathrm{i}u})$ . Taking expectation over signs gives  $\prod_p \cos h_p(U)$ . Its logarithm is  $-\frac{1}{2} \sum h_p(U)^2 + o(1)$  uniformly since  $\sum r_p^4 = o(1)$ . Also

$$\sum h_p(U)^2 = 2 \sum r_p^2 + 2 \operatorname{Re} \sum a_p^2 p^{2\mathrm{i}U} \longrightarrow 2V(f) \quad \text{in } L^2(U).$$

The oscillatory sum has second moment  $O(\sum r_p^4)$  by the row estimate on page 5 with doubled frequencies. This proves convergence of the mean of  $C_T^\varepsilon$ .

For its squared modulus take two independent heights  $U, U'$  and replace each  $h_p(U)$  in the cosine calculation by  $h_p(U) - h_p(U')$ . The cross term  $\sum h_p(U)h_p(U')$  tends to zero in  $L^2$ . Conditional on  $U'$ , page 5 bounds its second moment by  $O(\sum r_p^2 h_p(U')^2) = o(1)$ . The squared modulus therefore has expectation tending to  $e^{-2V(f)}$ , proving (11).  $\square$ 

The signed model is an alternative arithmetic trace. The construction makes no assertion about zeros of a signed Euler product. The example tests information retained by the invariants of pages 2–3. A proof for zeta can use additional structure special to the untwisted trace.

<!-- page 13 -->

## 13 / THE FIRST CORRECTION

## The fourth cumulant has a definite sign

For real band tests with  $b < 1$ , put  $g = \hat{f}\mathbf{1}_{(0,\infty)}$ . Define

$$I(f) = \int_1^{2b} (s-1) |(g * g)(s)|^2 ds.$$

Then the sine-process characteristic function near zero amplitude satisfies

$$\log D(\lambda f) = -\lambda^2 V(f) - \frac{1}{4} \lambda^4 I(f) + O_f(|\lambda|^5). \quad (12)$$

In particular (R) has a nonzero right side for some arbitrarily small amplitudes. Take g nonnegative and positive on a subinterval of (1/2, b) and extend by Hermitian symmetry to define f.

## Deriving the coefficient

The sine kernel projects onto frequencies  $[-1/2, 1/2]$ . For  $k \geq 2$  the  $k$ -th cumulant of  $\sum f$  is the integral on  $u_1 + \cdots + u_k = 0$  of  $\prod_j \hat{f}(u_j)$  times

Use  $du_1 \cdots du_{k-1}$  with  $u_k$  eliminated. The inner sum is over ordered partitions of the labeled indices into nonempty blocks. To verify (13), expand the log of the Fredholm series on page 9 in cycles. A cycle of length  $\ell$  has coefficient  $(-1)^{\ell-1} / \ell$  in the trace expansion. Allocate the  $k$  labeled derivatives among its factors  $e^{tf} - 1$ . In Fourier variables the remaining common frequency belongs to  $\ell$  translates of the unit interval, giving the positive part in (13). The expansions are valid at small  $t$  since  $f$  is bounded and integrable, and absolute cycle integrals are bounded by  $\|e^{tf} - 1\|_1^\ell$ .

For  $k = 2$  the multiplier is  $|u_1|$  in the band. For  $k = 3$  one sign occurs just once, and the positive total  $H$  is less than one. The constants sum to  $1 - 3 + 2 = 0$ . The ranges for two blocks contribute  $2H$  and those for three contribute  $-2H$ . Thus the variance is  $2V$  and the third cumulant vanishes.

## Four labels

First replace each  $(1 - r)_+$  by  $1 - r$ . The constants sum to  $1 - 7 + 12 - 6 = 0$ . If one sign occurs once, the contributions from the linear terms for two, three and four blocks are  $4H, -10H, 6H$ , respectively, and no clipping is needed. For example among the six possible merged pairs in three blocks, three have range  $H$  and the other three have ranges summing to  $2H$ .

The cumulant is taken on the sine side. Differentiating an unknown limit of the prime characteristic functions would require separate control of moments. The argument makes no such exchange.

<!-- page 14 -->

## 14 / THE FIRST CORRECTION

## A concrete target for the arithmetic

For the remaining case put  $(u_1, u_2, u_3, u_4) = (a, c, -d, -e)$ , where  $a + c = d + e = H$  and all magnitudes are positive. Write  $M = \max(a, c, d, e)$ . The linear terms give

| ℓ                                                                   | 2 |  | 3 | 4 |
|---------------------------------------------------------------------|---|--|---|---|
| contribution | $2H + 2M$ |  | $-6H - 4M$ | $4H + 2M$. |

For two blocks, singleton cuts give  $2H$ , the same-sign cut gives  $H$ , and the mixed cuts give  $|a - d| + |a - e| = 2M - H$ . In three blocks the two same-sign merges each have range  $H$ . The other four have ranges equal to the larger of the two unmerged magnitudes, with total  $H + 2M$ . Each merge has six orders. In four blocks the 16 orders with cyclically adjacent positive labels have range  $H$ , and the 8 alternating orders have range  $M$ . This verifies the cancellation.

Only range H can exceed one. Restoring the positive parts adds

$$(-2/2 + 12/3 - 16/4)(H - 1)_+ = -(H - 1)_+.$$

Summing the six assignments of signs gives the fourth cumulant −6I(f). Division by 4! proves (12). In particular the Gaussian limit (11) would fail (P) for these tests.

## The first three arithmetic coefficients

For a smooth compact probability weight  $w$  on  $(1, 2)$  in the variable  $U/T$ , the first three moments of  $X_T$  tend to  $0, 2V, 0$ . For the first and second moments this follows from Fourier decay and page 5. For the third, the only possibly close products are  $pq$  and a prime  $r \leq T^b$ . If  $pq > 2T^b$  their logarithmic separation exceeds  $\log 2$ . Otherwise they are distinct integers and their logarithmic separation is at least  $1/(2T^b)$ . The Fourier transform of  $w$  therefore gives an arbitrary power saving since  $b < 1$ . The absolute sum of coefficient products grows at most polynomially in  $T$ . The same reasoning works for the one-versus-three part of the fourth moment.

The unresolved calculation At degree four the balanced terms involve pq and rs. To infer moment asymptotics from GUE one must also justify uniform integrability for the prime observables. The bounded criterion (R) avoids that extra condition and specifies the required limit for all amplitudes. It still requires the signed contribution from large products. A fourth-moment calculation alone would not suffice.

The smooth height weight in this local calculation is explicit. The criteria (P) and (R) retain the original uniform height distribution. A smooth cutoff cannot be removed from unbounded moments just by an L 1 approximation.

<!-- page 15 -->

## 15 / UNCONDITIONAL NONVANISHING

## Two shifts that zeros cannot accommodate

There is a stronger conclusion than failure of a Gaussian model to predict the conjectured law. The *actual* prime statistics differ from that model, without assuming GUE or RH.

Enumerate the rational translates  $f_j$  of the function on page 8. For a marked configuration  $Y$  satisfying (6) write

$$Z(Y)_j = \sum_{z \in Y} f_j(z) - \hat{f}_j(0), \quad d(a)_j = f_j(a) - f_j(a_0).$$

Choose  $a_0 = 1$  and  $a_n = 1 + 1/n$  for  $n \geq 1$ . Exclude points whose real parts are in  $E = \{0, a_0, a_1, \dots\}$ . Every projected limit law gives this exceptional event probability zero by its intensity.

**Lemma** Among vectors  $Z(Y)$  of the allowed configurations there can be no triple

$$v, \quad v + d(a_i), \quad v + d(a_j) \quad (i, j \geq 1, i \neq j). \quad (14)$$

Indeed, let the configurations be  $Y, Y_i, Y_j$ . Then  $Y + a_i$  and  $Y_i + a_0$  agree on all band tests, by page 8, where  $+$  appends one point. They differ at  $a_i$  since  $Y_i$  avoids it. Similarly  $Y + a_j$  and  $Y_j + a_0$  agree in the band and are distinct. The two original configurations with appended points differ by moving  $a_i$  to  $a_j$ . The splitting proof on page 7 therefore puts  $a_i$  in  $Y_i + a_0$ , a contradiction. That proof uses only a simple moved point and conjugation symmetry of the remaining configuration. The other points may be complex or repeated.  $\square$ 

### Gaussian translations

Let  $\mathcal{G}$  be the centered real Gaussian law on the coordinates with covariance

$$C(f, g) = \int_{-b}^b |u| \hat{f}(u) \overline{\hat{g}(u)} \, du.$$

Its characteristic function for  $f$  is  $e^{-V(f)}$ . For any finite real linear combination  $f$  of the translates, Cauchy–Schwarz gives

$$|f(a) - f(a_0)|^2 \leq C(f, f) \int_{-b}^b \frac{|e^{2\pi i u a} - e^{2\pi i u a_0}|^2}{|u|} \, du \leq 4\pi^2 b^2 |a - a_0|^2 C(f, f).$$

Thus in each finite projection the shift is in the Gaussian support and has squared Mahalanobis norm at most  $4\pi^2 b^2 |a - a_0|^2$ , by duality on the range of the covariance. The Gaussian likelihood ratio formula and Cauchy–Schwarz bound total variation by  $\frac{1}{2}(\exp(4\pi^2 b^2 |a - a_0|^2) - 1)^{1/2}$ . The bound passes to the countable product by approximation with cylinder events.

The two shifts have zero total mass as signed measures. This makes the integral with denominator  $|u|$  finite. A single added point would give a divergent integral.

<!-- page 16 -->

## 16 / UNCONDITIONAL NONVANISHING

## A uniform result for the actual primes

**Theorem 3** Every subsequential law of  $(X_T(f_j))_{j \geq 1}$  is singular with respect to  $\mathcal{G}$ . For every  $\epsilon > 0$  there is a fixed bounded continuous test  $0 \leq F \leq 1$  on finitely many of these coordinates such that

$$\liminf_{T \rightarrow \infty} \mathbb{E}F((X_T(f_j))_j) \geq 1 - \epsilon, \quad \mathbb{E}_{\mathcal{G}} F \leq \epsilon. \quad (15)$$
In particular there are finitely many fixed tests  $h_1, \dots, h_k$  and a constant  $c > 0$  for which

$$\liminf_{T \rightarrow \infty} \max_{\ell \leq k} |R_T(h_\ell)| \geq c. \quad (16)$$
In particular there are finitely many fixed tests  $h_1, \dots, h_k$  and a constant  $c > 0$  for which

## Proof

Every Borel set  $B$  of allowed vectors in (14) has  $\mathcal{G}(B) = 0$ . Indeed  $\mathcal{G}(B \triangle (B - d(a_i))) \rightarrow 0$ . To see this, approximate its indicator in  $L^1(\mathcal{G})$  by a bounded continuous cylinder function. Translation of the approximation error costs at most the original error plus the total variation bound on page 15. The cylinder function itself is continuous under these translations in  $L^1$ . If  $B$  had positive measure, its intersection with two such translates for distinct large  $i, j$  would have positive measure, contrary to (14).

Take the closure, in the vague topology on complex point measures, of the configurations from (6) with both constants at most  $C$ , conjugation symmetry, and  $\text{dist}(\text{Re } z, E) \geq 1/C$  for every point. These closures are compact by the uniform local count bounds. All their elements still obey (6), by taking counts at continuity endpoints and then limits. The mark and avoidance bounds persist, and the map  $Z$  is continuous there by the uniform polynomial tail bound. Let  $B_C$  be the compact image. It is Gaussian-null by the preceding argument.

The union over integers  $C$  carries every subsequent law by (5)–(6). Even uniformly over those laws,  $B_C$  has probability at least  $1 - \epsilon$  for sufficiently large  $C$ . For counts use the summable moment bounds in (3), for marks the summable cell bounds on page 4, and for avoidance use that the length of the  $1/C$  neighborhood of the compact countable set  $E$  tends to zero. The Gaussian probabilities of the cylinders over successive finite projections of  $B_C$  decrease to zero by compactness. Choose one such projection and a continuous cutoff equal to one there, supported on an open neighborhood of Gaussian probability below  $\epsilon$ . Tightness from pages 4–5 now gives (15). If (16) failed for every finite collection from the countable rational span, diagonal selection would give  $T_n \rightarrow \infty$  with  $R_{T_n} \rightarrow 0$  on that span. Theorem 2 and tightness would force a subsequential law to equal  $\mathcal{G}$  by continuity of all finite characteristic functions. This contradicts singularity.  $\square$ 

Result (16) forces a contribution from distinct squarefree products larger than the cutoff. It gives neither the identity of an extremizing test nor the value and sign demanded by (R) for each test.

<!-- page 17 -->

## 17 / TENSOR PROGRAMS

## What can be estimated at a fixed height?

For rational  $1/2 < b < 1$  and the rational span of translates on page 8, all the finite measurements are computable using Yang's coordinate operations [8]. Give each coordinate a standard Gaussian  $G$  and a constant height  $T \geq 3$ . Define

$$U = T(1 + \Phi(G)), \quad A(G, T) = -2 \operatorname{Re} \sum_{p < T^b} \frac{\log p}{\sqrt{p} \log T} \hat{f} \left( \frac{\log p}{\log T} \right) e^{i U \log p},$$

where Φ is the standard normal distribution function. Output cos A and sin A. One can either compile the finite list at a fixed height or treat each composed output as one fixed activation of G and height. For the latter, extend to all real heights by replacing the input with max(T, 3). On a compact height range enumerate all primes up to any certified upper bound on the largest cutoff. The smooth multiplier vanishes to all orders at the endpoints. Thus no discontinuity or equality decision occurs when a prime enters the range. Both composed outputs are computable, bounded and locally Lipschitz.

## Finite sampling

Using  $m$  independent Gaussian coordinates, the empirical mean  $\hat{C}$  of the complex output has

$$\mathbb{P} \left( |\hat{C} - \mathbb{E}e^{iX_T(f)}| > \eta \right) \leq 4 \exp(-m\eta^2/4).$$

Apply Hoeffding to each real component at tolerance  $\eta/\sqrt{2}$ . These observations require no numerical zeta zeros. For fixed  $T$  and  $f$ , the unsigned product of page 9 can also be sampled directly with the uniform bound there. Direct enumeration of its  $3^{\pi(T^b)}$  terms is useful only for small checks.

## Independent checks in the companion

For  $T = 29$ ,  $b = 0.91$  and  $f(x) = 1.8g(x - 0.278)$ , eight primes enter. Direct quadrature of the unsmoothed  $Q_T$  and the sum of its 6,561 signed terms using (2) give

1.0005372399214 + 0.0199544448165 i.

The equality term is exactly one. This checks the product expansion before the limiting normalization and smoothing.

For the cumulants, the test program enumerates all ordered partitions in (13) with rational arithmetic. On the grid of nonzero multiples of 1/8 strictly between −1 and 1, all zero-sum tuples passed. The counts were 14 at order two, 126 at order three and 1,666 at order four.

Limit of the calculation The width controls sampling error at a specified height. The unresolved statement concerns the height limit of the mean itself. Section 16 forces a nonzero arithmetic contribution, while (R) specifies its value for every test.

The finite activation is allowed to take substantial time to evaluate. The regularity and computability assumptions alone impose no polynomial complexity bound. The companion uses floating point for the numerical trace and exact rational operations for the cumulant coefficients.

<!-- page 18 -->

## What changes when the maps are composed

There is a way to retain exact arithmetic distances in the category on page 2. It uses extension groups after composing the different Frobenius lifts. In this calculation take  $|P| \geq 2$  and restrict to effective objects, meaning all  $A_p$  have entries in  $R$  before inverting  $p$ . This part is closed under tensor product but generally loses duals. Write  $L(m)$  for the positive line with constant comparisons  $\alpha_p = p^{v_p(m)}$ , where  $m$  is supported on  $P$ . Set  $\beta_p = p^{v_p(n)}$  for  $L(n)$ .

Theorem 4 Use extensions split on the underlying modules. For  $m \neq n$  the group of extensions of L(n) by L(m) in the effective category is

$$\mathbb{Z}/g\mathbb{Z}, \quad g = \gcd_{\substack{p|P}} |\alpha_p - \beta_p|.$$

If the Frobenius maps are composed once each and evaluated at z = 1, the corresponding extension group in the category of lattices with one injective endomorphism is Z/|m − n|Z. The comparison map on extensions is injective, with image of order g.

## Eliminating the nonconstant terms

Using a splitting, write  $A_p = \begin{pmatrix} \alpha_p & u_p \\ 0 & \beta_p \end{pmatrix}$ ,  $u_p \in R$ . Set  $T_p = \alpha_p \phi_p - \beta_p$ . Equation (1) reads  $T_p u_q = T_q u_p$ . Changing the lift of the quotient generator adds  $T_p h$  to  $u_p$ , for one common  $h \in R$ . These describe extension classes with fixed end terms, with addition induced by addition of the upper entries.

Split Laurent polynomials into constants and the submodule spanned by all nonzero exponents. Over  $\mathbb{Q}$  the operator  $T_p$  on the latter submodule is injective, by the largest absolute exponent in a nonzero input. Its cokernel has basis  $z^j$  with  $j \neq 0$  and  $p \nmid j$ . Indeed each disjoint chain  $j, pj, p^2j, \dots$  reduces by  $z^{pj} \equiv (\beta_p / \alpha_p) z^j$  and the resulting evaluation on that chain annihilates the image.

Choose  $q \neq p$ . On this cokernel  $T_q$  is injective, since multiplication of the exponents by  $q$  preserves  $p \nmid j$  and increases the maximum absolute exponent. Thus  $T_q[u_p] = 0$  forces the nonconstant part of  $u_p$  to equal  $T_p h$  for some rational Laurent polynomial with no constant term. Commutation and injectivity imply  $u_q^{nc} = T_q h$  for every  $q$ . Here the superscript means the nonconstant part.

Cokernel reduction uses only finite Laurent series. Negative exponents form separate chains and obey exactly the same argument. The use of two distinct primes is essential to the integral descent on the next page.

<!-- page 19 -->

## 19 / INTEGRAL EXTENSIONS

## The residual as a sum over extension orders

For each  $p$ , solve  $T_p h = u_p^{\text{nc}}$  along each chain starting at an exponent indivisible by  $p$ . At  $j$  the equation is  $-\beta_p h_j = (u_p)_j$ . At  $p^k j$ ,  $k \geq 1$ , it is  $\alpha_p h_{p^{k-1}j} - \beta_p h_{p^k j} = (u_p)_{p^k j}$ . All coefficients of  $h$  belong to  $\mathbb{Z}[1/p]$  because  $\beta_p$  is a power of  $p$ . They therefore belong to  $\mathbb{Z}$  by intersecting two such rings. Subtract this integral coboundary.

The remaining constants satisfy  $(\alpha_p - \beta_p)u_q = (\alpha_q - \beta_q)u_p$ . For  $m \neq n$  this gives  $u_p = (\alpha_p - \beta_p)t$  with  $t \in g^{-1}\mathbb{Z}$ . Changing the constant splitting changes  $t$  by an integer. The group is thus  $g^{-1}\mathbb{Z}/\mathbb{Z}$ . For comparison, if  $m = n$  all constants are free and the extension group is  $\mathbb{Z}^P$ .

## Composition and loss of prime labels

Composing the commuting semilinear maps once each and then evaluating at  $z = 1$  gives a single injective lattice endomorphism. On the reduced triangular extension its diagonal entries are  $m, n$  and its upper entry is  $(m - n)t$  by telescoping. In the single-endomorphism category an arbitrary integral upper entry is allowed, with two entries equivalent exactly when their difference is in  $(m - n)\mathbb{Z}$ . The comparison sends  $t$  to  $(m - n)t$  modulo  $(m - n)\mathbb{Z}$ , hence is injective. This proves Theorem 4.  $\square$ 

For example,  $m = 35, n = 33$  yield orders 2 and 2, whereas  $m = 35, n = 39$  yield 2 and 4. The extra classes appear because a compatible factorization into all the individual prime maps is no longer required.

## A precise arithmetic use

Write  $E(m, n)$  for the order of the latter extension group for  $m \neq n$ . For coprime squarefree pairs the former order is  $\gcd_{p|mn}(p-1)$ . The latter order captures the full difference. In (R) set  $l = \min(m, n)$  and  $\sigma = \text{sgn}(m-n)$ . Exactly,

$$T\log(m/n) = \sigma T\log(1 + E(m, n)/l), \quad E(m, n) \leq l(e^{M_T/T} - 1)$$

where the inequality is the support condition. For m > n, grouping this part of the residual by h = E(m, n) gives the explicit weighted sum

$$\sum_{\substack{l, h \geq 1, (l, h)=1 \\ l+h > H_T, h \leq l(e^{M_T/T} - 1)}} c_{l+h} d_l K_T(T \log(1 + h/l)).$$

For  $n > m$  exchange  $c, d$  and reverse the sign in  $K_T$ .

This identifies the statistic an arithmetic trace theorem would have to evaluate. Classifying each extension group is exact, but it does not give the distribution of those orders against the two oscillating coefficient sequences.

<!-- page 20 -->

## Removing small extension groups

The coefficients from page 9 are sparse enough to improve both cutoffs. In this section  $M_T = \log \log T$  as before. Use  $\phi_E$  for Euler's totient.

**Theorem 5** For every fixed  $0 < \epsilon < 1$ , the conclusions (R) and (16) remain unchanged if the sum on page 9 is restricted to

$$\max(m, n) > T(\log T)^{2-\epsilon}, \quad |m - n| > (\log T)^{1-\epsilon}. \quad (17)$$

Both removals beyond the original cutoff T have total absolute cost o(1).

## A weighted elementary sieve

Let  $W(m) = \sqrt{m} |c_m| = \sqrt{m} |d_m|$  and  $C = \max(1, \|\hat{f}\|_{\infty})$ . Choose  $0 < \delta < \min(1/100, 1/(2C))$  and put  $z = T^{\delta}$ . For  $X \geq T/2$  and integers  $1 \leq h \leq X$ , put  $A = \log(3X) / \log T$ . We claim

$$\sum_{X < l < 2X} W(l)W(l+h) \ll_f e^{2CA} \frac{X}{(\log T)^2} \frac{h}{\varphi_E(h)}. \quad (18)$$

For each odd prime  $p \leq z$  independently activate the exclusion of  $l \equiv 0, -h \bmod p$  with probability  $s_p = 1 - C \log p / \log T$ . For each  $l$ , the probability of survival is the product of  $1 - s_p$  over the small odd primes dividing  $l(l + h)$ . A common prime only decreases the weight relative to this bound. The other prime factors of either integer contribute at most  $e^{CA}$ , since  $W(p) \leq C \log p / \log T \leq \exp(C \log p / \log T)$ . Square factors make the weight zero. It suffices to bound the expected survivor count.

Write  $g(p) = s_p(2 - \mathbf{1}_{p|h})/p$ ,  $v(p) = g(p)/(1 - g(p))$ , and extend both multiplicatively to square-free products of these sieve primes. Let  $D = \lfloor T^{1/10} \rfloor$ . For  $d \leq D$  formed from the sieve primes, let  $I_d(l)$  indicate that every prime dividing  $d$  excludes  $l$ , with  $I_1 = 1$ . The Chinese remainder theorem gives

$$\mathbb{E} \sum_{X < l < 2X} I_d(l) I_e(l) = Xg([d, e]) + O(2^{\omega([d, e])}),$$

where  $[d, e]$  is the least common multiple and  $\omega$  counts distinct prime factors. Use the upper bound  $(\sum_{d \leq D} \lambda_d I_d(l))^2$  for survival, with  $\lambda_1 = 1$ .

The random choices represent deterministic weights by averaging. They introduce no independence assumption about primality of the two integers. Only the chosen exclusions are independent.

<!-- page 21 -->

## 21 / A SIEVE FOR THE EXTENSIONS

## Summing the surviving differences

Put  $G = \sum_{r \leq D} v(r)$  over the same squarefree integers. Choose  $\lambda$  by finite Möbius inversion of

$$y_r = \sum_{r|d, d \leq D} g(d) \lambda_d = \mu(r) v(r) / G.$$

Then  $\lambda_1 = 1$  and  $|\lambda_d| \leq v(d)/g(d) \leq 3^{\omega(d)} \leq d$ . Since  $g([d, e]) = g(d)g(e) \sum_{r|(d,e)} 1/v(r)$ , the main quadratic form is  $\sum y_r^2/v(r) = 1/G$ . The total counting error is  $O(D^6)$  using  $2^{\omega([d,e])} \leq de$ .

The unrestricted product  $G_* = \prod_{3 \leq p \leq z} (1 - g(p))^{-1}$ , over primes, is  $\gg_f (\log T)^2 \varphi_E(h)/h$ . Indeed its logarithm is at least

$$2 \sum_{3 \leq p \leq z} 1/p - \sum_{p|h} 1/p - \frac{2C}{\log T} \sum_{p \leq z} \frac{\log p}{p}.$$

Use Mertens' estimates and  $\log(\varphi_E(h)/h) \leq -\sum_{p|h} 1/p$ . Under the probability weights  $v(r)/G_*$  on all squarefree products of sieve primes, the mean of  $\log r$  is  $\sum g(p) \log p \leq 2 \log z + O(1)$ . Markov's inequality gives  $G \geq G_*/2$  for large  $T$ . This proves (18), since  $D^6 \ll X/(\log T)^2$ .

## Applying the sieve

Use dyadic blocks  $X \leq l = \min(m, n) \leq 2X$  starting at  $T/2$ . The support condition implies  $h = |m - n| \leq 4M_T X/T$ . For  $H \geq 1$  the identity  $h/\varphi_E(h) = \sum_{d|h} \mu(d)^2/\varphi_E(d)$  gives  $\sum_{h \leq H} h/\varphi_E(h) \ll H$  by a convergent Euler product. Thus by (18) the absolute contribution from  $h \leq H$  on a block is  $\ll_f e^{2C^A H} / (\log T)^2$ .

Up to  $X = T(\log T)^{2-\epsilon}$ , take  $H = 4M_T X/T$  and sum the geometric series to get  $O_f(M_T(\log T)^{-\epsilon})$ . Next take  $H = (\log T)^{1-\epsilon}$  and sum to  $X = T^{B_T}$ , where  $B_T = 10 \log \log T / \log \log \log T$ . The bound is  $(\log T)^{-\epsilon+o(1)}$  since there are  $O(B_T \log T)$  blocks and  $e^{2CB_T} = (\log T)^{o(1)}$ .

Finally  $m > T^{B_T}$  needs at least  $B_T/b$  prime factors. The sum of  $|c_m|^2$  there is at most  $\sum_{k \geq B_T/b} V_T^k/k! \leq (\log T)^{-8}$  for large  $T$ . Each remaining fixed shift costs at most the square root of that bound times the bounded full coefficient norm, by Cauchy–Schwarz. This suffices even after summing the small shifts.  $\square$ 

Theorem 5 leaves a range in which the moduli of the coefficients alone give inadequate estimates. The unknown signed sum in (R) is unchanged by the two cuts in (17).

<!-- page 22 -->

## 22 / REFERENCES AND SCOPE

## Dependencies and the missing theorem

[1] P. Scholze and J. Weinstein, Berkeley Lectures on p-adic Geometry, Definition 1.1.1 and the discussion of legs. See also the MPIM lecture series on shtukas over Spec Z. These motivate the question. The restricted construction on page 2 is defined from scratch. [2] J. Borger, Λ-rings and the field with one element, Sections 2.2–2.5, for toric Frobenius lifts. [3] OpenAI, Arithmetic tensor geometry, supplied manuscript dated 9 December 2026, especially Corollary 1.2 and Theorem 2.1. The geometric lower bound on page 3 is conditional on that manuscript. The matrix obstruction on pages 11–12 includes its own minor proof. [4] J. Arias de Reyna and B. Rodgers, On convergence of points to limiting processes, with an application to zeta zeros, Theorem 2, Theorem 34 and equation (37). These identify the target and supply the local counting estimate. [5] K. Maples and B. Rodgers, Bootstrapped zero density estimates and a central limit theorem for the zeros of the zeta function, Theorems 2.1 and 2.4. These give the explicit formula with complex ordinates and the uniform density estimate. [6] A. I. Bufetov, Conditional measures of determinantal point processes, Theorem 1.1. Only the conditional absolute continuity of a single point of the sine process is used here. [7] J. C. Lagarias and B. Rodgers, Band-limited mimicry of point processes by point processes supported on a lattice. The factorial test convention is important for comparison with page 8. [8] G. Yang, Tensor Programs III. Neural Matrix Laws, especially Definition 2.1 and Theorem 2.10. The empirical mean on page 17 only needs the independent input case. [9] B. Rodgers, Arithmetic consequences of the GUE conjecture for zeta zeros, especially Theorem 2.4, for a related equivalence under RH involving the statistics of products of primes. The present argument uses bounded characteristic functions, a fixed band, and marked zero limits.

## Relation to the previous arithmetic question

The target in Theorem 1 is precisely the full sine-process limit in Mechanisms and Tensor programs and the GUE conjecture. If (R) were established for the untwisted prime weights, Theorem 1 would give that limit, and the necessity calculation in the latter note would give its Dyson identity. Theorems 1–5 here stand independently of that earlier reduction.

The missing theorem is a signed asymptotic for the large coprime squarefree products on page 9. Its right side is explicit and generally nonzero. Even after the sieve cuts (17), the matching rules, the rank bounds and the nonvanishing argument leave its value undetermined.
