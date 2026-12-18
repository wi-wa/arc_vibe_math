<!-- Converted from HOMOGENEOUS_DEPTH-FIVE_LOWER_BOUNDS_FOR_ITERATED_MATRIX_MULTIPLICATION.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## Homogeneous depth-five lower bounds for iterated matrix multiplication

## OpenAI

September 25, 2026

## Abstract

Let  $\text{IMM}_{n,n}$  be the  $(1,1)$  entry of a product of  $n$  independent  $n \times n$  matrices of variables. Over every field of characteristic zero, every syntactically homogeneous  $\Sigma\Pi\Sigma\Pi\Sigma$  circuit computing  $\text{IMM}_{n,n}$  has at least  $n^{\sqrt{n}/400}$  gates for all sufficiently large  $n$ , with an absolute threshold independent of the field. Bottom linear forms may have arbitrary support, and arbitrary finite fan-in, fan-out, and gate sharing are allowed. Over every field, a block expansion gives such circuits with at most  $n^{\sqrt{n}+4}$  gates for  $n \geq 2$ . Thus the gate complexity over characteristic-zero fields is  $n^{\Theta(\sqrt{n})}$ .

## Contents

1 Introduction 2 2 1.1 Circuit model and main result . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 1.2 Historical context and previous bounds . . . . . . . . . . . . . . . . . . . . . . . . . . 3 1.3 Proof overview . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4 2 A rank measure from differentiation and multiplication 5 2.1 The operator and its homogeneous spaces . . . . . . . . . . . . . . . . . . . . . . . . 5 2.2 Choosing the degrees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6 7 3 The rank of a homogeneous depth-five circuit 3.1 Products and intermediate dimensions . . . . . . . . . . . . . . . . . . . . . . . . . 7 3.2 The cost of integer degrees . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8 3.3 From gates to products . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10 4 Trace moments for iterated matrix multiplication 11 4.1 Occupation moments . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 12 4.2 The first trace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13 4.3 Four paths in the second trace . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 14 4.4 A sum over pairing types . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 15 5 Bounding the path-type sum 16 19 6 Completion and consequences

<!-- page 2 -->

<span id="page-1-0"></span>

## 1 Introduction

We study how many gates are needed to compute iterated matrix multiplication with five homogeneous arithmetic layers. For integers  $w, d \geq 1$ , let  $X^{(1)}, \dots, X^{(d)}$  be  $w \times w$  matrices whose entries are distinct commuting variables. Define

| IMMw,d =  X(1) · · · X(d)  1,1 = ii X x (1) 1,i1 x i1,i2 (2) · · · x id−1,1 (d) | (1) |
|-----------------------------------------------------------------------------------|-----|
|-----------------------------------------------------------------------------------|-----|

For  $d = 1$ , the expression means  $x_{1,1}^{(1)}$ . The first index denotes matrix width and the second denotes degree. We retain all  $dw^2$  matrix-entry variables as ambient variables, including entries absent from the polynomial. Our target is  $\text{IMM}_{n,n}$ , of degree  $n$  in  $n^3$  ambient variables.

<span id="page-1-1"></span>

## 1.1 Circuit model and main result

An arithmetic circuit over a field K is a finite directed acyclic graph. Its leaves are variables or elements of K. A sum gate computes a K-linear combination of its inputs, and a product gate computes their product. Fan-in and fan-out are arbitrary and finite. Gates may be shared, and a gate may occur repeatedly among another gate’s inputs; repeated occurrences at a product gate are counted with their multiplicities. Scalar coefficients on sum inputs are part of the circuit and do not require additional gates.

A ΣΠΣΠΣ circuit has five computational layers, listed from output to leaves, with respective gate types +, ×, +, ×, + and a single output gate. Edges between computational gates join consecutive layers, and the bottom sums read leaves. Unary gates are allowed. In particular, no bound is placed on the number of variables in a bottom linear form.

The circuit is syntactically homogeneous if it has the following formal-degree assignment: variables have degree 1, constants have degree 0, product gates add their input degrees with multiplicity, and all inputs of a sum gate have the same degree, which is assigned to that gate. Empty sums and products, if present, compute 0 and 1 and have formal degree 0. Thus a zero polynomial at a gate still carries its assigned formal degree; cancellation does not reset that degree. All computations and equalities below concern formal polynomials.

We define size to be the number of vertices, including leaves. The number of computational gates excludes leaves, whereas wire size counts input occurrences. These quantities are not identified: our lower bound is on gates, and the circuit analysis also bounds the number of computational gates alone.

<span id="page-1-2"></span>**Theorem 1.1.** *There exist absolute constants  $c > 0$  and  $n_0$  such that, for every integer  $n \geq n_0$ , every syntactically homogeneous  $\Sigma \Pi \Sigma \Pi \Pi \Sigma$  circuit over  $\mathbb{C}$  computing  $\text{IMM}_{n,n}$  has size at least*

$$n^{c\sqrt{n}}.$$

One may take c = 1/400.

The model permits unrestricted bottom fan-in and support, constants, and shared subcircuits. Corollary 6.1 extends the  $n^{\sqrt{n}/400}$  lower bound to every field of characteristic zero, with the same absolute threshold. Proposition 6.2 gives an elementary block construction of size at most  $n^{\sqrt{n}+4}$  over every field for  $n \geq 2$ . It is homogeneous of depth four; inserting unary bottom sums makes it depth five, so the lower bound has the matching scale. Iterated matrix multiplication nevertheless has polynomial-size circuits when depth is unrestricted.

<!-- page 3 -->

<span id="page-2-0"></span>

## 1.2 Historical context and previous bounds

Iterated matrix multiplication has long served as a test of the cost of restricting arithmetic depth. Its path expansion connects matrix products with reachability, while its polynomial-size unrestricted circuits make it a natural target for lower bounds on weaker circuit models. Nisan and Wigderson used dimensions of partial-derivative spaces to prove lower bounds for homogeneous depth-three circuits and for constant-depth set-multilinear circuits. They asked for an explicit homogeneous polynomial requiring superpolynomial size at constant depth, even at depth five [19, Section 2.2 of the linked author journal manuscript].

Depth reduction gave this program a further motivation. Agrawal and Vinay reduced general arithmetic computation to depth four, and Koiran and Tavenas sharpened the size bounds [1, 14, 20]. For  $d = N^{O(1)}$ , Tavenas’s theorem converts a circuit of size  $N^{O(1)}$  computing a homogeneous degree- $d$  polynomial in  $N$  variables to a homogeneous depth-four circuit of size  $N^{O(\sqrt{d})}$  [20, Theorem 1 of the linked preprint]. This explains the square-root scale in depth-four lower bounds and in the block construction for IMM used here.

The progress toward this scale involved several distinct restrictions. Fournier, Limaye, Malod, and Srinivasan proved IMM lower bounds with bounds on both product-layer fan-ins and, separately, for homogeneous multilinear formulas [9, Theorems 16 and 29 of the cited author version]. Kayal, Limaye, Saha, and Srinivasan removed the bottom-fan-in restriction for homogeneous depth-four formulas, obtaining an exponential lower bound over characteristic zero for a Nisan–Wigderson design family [12, Theorem 1]. Kumar and Saraf proved a  $d^{\Omega(\sqrt{d})}$  lower bound for homogeneous depth-four circuits computing IMM $_{d^5,d}$ , over every field [16, Theorem 1.2 and Section 8.2 of the cited preprint]. In another direction, Kayal, Saha, and Tavenas obtained  $w^{\Omega(\sqrt{d})}$  for syntactically multilinear depth-four circuits computing IMM $_{w,d}$ , without homogeneity, in the range  $d \geq \log^2 w$ , over every field [13, Theorem 1.4 and the following comparison].

At depth five, Bera and Chakrabarti proved a lower bound with a restriction on bottom support. Their Theorem 1.1 states that, for every fixed  $0 \leq \mu < 1/2$ , there is an integer  $q = q(\mu) > 0$  such that homogeneous  $\Sigma \Pi \Sigma \Pi \Sigma$  circuits computing  $\text{IMM}_{d^q, d}$ , with  $N = d^{2q+1}$  ambient variables and bottom fan-in at most  $N^\mu$ , require  $N^{\Omega_\mu(\sqrt{d})}$  gates over every field [6, Theorem 1.1]. Their precise Theorem 4.2 proves the lower bound for a restricted IMM polynomial, using the number of distinct variables feeding each bottom linear gate as its support parameter [6, Theorem 4.2]. The Kumar–Saraf and Bera–Chakrabarti bounds use different width–degree regimes from  $w = d = n$ , and the latter restricts the bottom linear forms.

For a different hard family, Kumar and Saptharishi proved, over each fixed finite field  $\mathbb{F}_q$ ,  $\exp(\Omega_q(\sqrt{d}))$  lower bounds for homogeneous depth-five circuits without a bottom-support restriction [15, Theorem 1]. Their family is based on Nisan–Wigderson designs and lies in VNP. Armand, Behera, and Tavenas have since extended this finite-field approach to depth-five circuits whose top-product fan-in is bounded by a fixed polynomial in the degree  $d$ , without homogeneity [4, Corollary 1.3]. These finite-field theorems concern NW polynomials rather than IMM; both the field hypothesis and the exponential rate differ from those in Theorem 1.1.

Superpolynomial lower bounds for unrestricted-bottom depth-five circuits over characteristic zero were already established by the constant-depth results of Limaye, Srinivasan, and Tavenas [17, 18]. We use the theorem numbering of their ECCC revision 1. Their product-depth convention counts multiplication gates on a path, so our five-layer model has product-depth two. In the low-degree regime  $d \leq (\log w)/100$ , their Corollary 3 gives  $w^{\Omega(\sqrt{d})}$  for homogeneous product-depth-two circuits over every field [17, Corollary 3]. Their general-circuit results also imply superpolynomial lower bounds for IMM $_{n,n}$  over  $\mathbb{C}$  [17, Corollary 4 and the following discussion]. Bhargav, Dutta, and Saxena

<!-- page 4 -->

improved the constant-depth exponents in the low-degree regime [7]. Forbes subsequently established low-depth IMM lower bounds over arbitrary fields in the regime  $d = o(\log w)$  [8, Theorem 10].

Amireddy, Garg, Kayal, Saha, and Thankey gave a direct shifted-partials approach. For homogeneous product-depth-two formulas they obtain  $2^{-O(d)}w^{\Omega(\sqrt{d})}$  when  $w = \omega(d)$ , over every field [3, Theorem 24]. The degree-dependent loss and the hypothesis  $w = \omega(d)$  prevent direct substitution of  $w = d = n$ . The comparison addressed here is quantitative: we obtain the  $\sqrt{n}$  exponent in the balanced regime  $w = d = n$  for homogeneous five-layer circuits with unrestricted bottom linear forms.

<span id="page-3-0"></span>

## 1.3 Proof overview

The proof uses a derivative-based linear-algebraic measure. Dimensions of partial-derivative spaces were used by Nisan and Wigderson [19]; shifted partial derivatives were developed in work of Kayal [11] and Gupta, Kamath, Kayal, and Saptharishi [10]. We define the operator needed here directly and prove its estimates.

Partition the matrix layers into two groups containing  $k$  and  $m$  layers, where  $k+m = n$  and  $m-k$  is of order  $\sqrt{n}$ . Let  $V$  and  $U$  be the corresponding variable sets. For a homogeneous polynomial  $g$  of degree  $n$ , let  $g_{[k,m]}$  be the sum of its monomials having degree  $k$  in  $V$  and degree  $m$  in  $U$ . Replace its  $V$ -variables by partial derivatives and its  $U$ -variables by multiplication operators. On polynomials of fixed bidegree  $(a, b)$  this gives a linear map

$$F_g = g_{[k,m]}(\partial_V, U)$$

into polynomials of bidegree  $(a - k, b + m)$ . We choose  $a, b$  of order  $n^{5/2}$ , write  $D$  for the dimension of the source, and use  $R(g) = \operatorname{rank} F_g$  as the complexity measure. Differentiation in  $V$  commutes with multiplication in  $U$ ; the full substitution therefore respects products, while the finite map is linear in  $g$  and its rank is subadditive. Section 2 gives the definitions and parameters.

We first bound the rank of a circuit in Section 3. For a product of homogeneous factors, resolve each factor into its possible V -degrees. Apply first those factors whose V -degree exceeds their proportional share ke/n for a factor of degree e. Their composition passes through a smaller intermediate polynomial space, which bounds its rank. The distance of each proportional share from the integers controls the sum over all such decompositions. These are the same integer-degree discrepancies that underlie the residue method of Amireddy, Garg, Kayal, Saha, and Thankey [2, Definition 2.1 and Lemma 3.1]; here they control intermediate homogeneous dimensions. If all factor degrees are small, these distances give the required saving. If some factor has large degree, expand just one such factor into its bottom products of linear forms. This costs at most one additional factor of the circuit size. Proposition 3.1 gives, for a size-S circuit,

$$R(g) \leq 2S^2 D \exp(C \sqrt{n}) n^{-\sqrt{n}/100}$$

with an absolute constant C.

The opposite estimate uses the paths in matrix multiplication. Section 4 arranges the two groups of layers in a balanced order, with no adjacent  $V$ -layers. Declare the monomials  $z^M / \sqrt{M}$  orthonormal, where  $M$  is an exponent vector and  $M!$  is the product of its coordinate factorials. In these bases, differentiation and multiplication have coefficients given by square roots of exponents and their successors. For  $g = \text{IMM}_{n,n}$ , the first two trace moments of  $F_g^* F_g$  become weighted counts of paths and quadruples of paths. Exact factorial moments for uniform weak compositions compare these weights with independent geometric random variables. We verify the coefficient signs needed for that comparison.

<!-- page 5 -->

At each layer, a contributing quadruple has one of two pairing patterns. A change of pattern forces four vertex labels to agree and reduces the number of choices by a factor of n. Section 5 sums the resulting weights, treating isolated corrections and the two endpoints explicitly. The balanced order controls the weight accumulated along each run of one pattern. The trace inequality

$$\text{rank } H \geq \frac{(\text{tr } H)^2}{\text{tr}(H^2)} \quad (H \neq 0 \text{ positive semidefinite})$$

then yields  $R(\text{IMM}_{n,n}) \geq D \exp(-C' \sqrt{n})$ , as stated in Proposition 4.1. Section 6 compares the two rank estimates and proves the field extension and matching upper bound.

<span id="page-4-0"></span>

## 2 A rank measure from differentiation and multiplication

We associate a linear map to a polynomial by differentiating in one group of variables and multiplying in a disjoint group. The rank of this map is subadditive. More importantly, the map associated to a product can be factored through intermediate homogeneous spaces, whose dimensions will control the circuit upper bound.

<span id="page-4-1"></span>

## 2.1 The operator and its homogeneous spaces

Let  $K$  be a field, and let  $V, U$  be disjoint finite sets of variables, of cardinalities  $v, u \geq 1$ . For a variable set  $E$  and an integer  $t \geq 0$ , write  $\mathcal{H}_E(t) = K[E]_t$  for the vector space of homogeneous polynomials of degree  $t$ . Its dimension is

$$h(|E|, t), \quad h(r, t) = \binom{r+t-1}{t}.$$

For  $Q \in K[V, U]$ , let

$$T_Q = Q(\partial_V, U)$$
be the operator on  $K[V, U]$  obtained by replacing each variable in  $V$  by its formal partial derivative and each variable in  $U$  by multiplication by that variable. These operators commute because the two variable sets are disjoint. Thus  $T_{Q_1 Q_2} = T_{Q_1} T_{Q_2}$ . This identity holds over every field.

Fix integers  $k, m \geq 0$ ,  $a \geq k$ , and  $b \geq 0$ . If  $g$  is homogeneous of degree  $k + m$ , denote its component of  $V$ -degree  $k$  and  $U$ -degree  $m$  by  $g_{[k,m]}$ . Define the finite-dimensional map

<span id="page-4-2"></span>
$$F_g = g_{[k,m]}(\partial_V, U) : \mathcal{H}_V(a) \otimes \mathcal{H}_U(b) \longrightarrow \mathcal{H}_V(a - k) \otimes \mathcal{H}_U(b + m), \quad R(g) = \operatorname{rank} F_g. \quad (2)$$

The source dimension is  $D = h(v, a)h(u, b)$ . Projection to a bidegree and operator substitution are both linear, so

$$R(g_1 + g_2) \leq R(g_1) + R(g_2), \quad R(cg) = R(g) \quad (c \in K \setminus \{0\}).$$

Also  $R(0) = 0$ . The multiplicative identity for  $T_Q$  does not assert multiplicativity of  $g \mapsto F_g$ : the latter includes a fixed bidegree projection. We will first decompose products into their bidegree components and then use multiplicativity of  $T_Q$  on each contribution.

<!-- page 6 -->

<span id="page-5-0"></span>

## 2.2 Choosing the degrees

We now choose the spaces in (2) for degree- $n$  polynomials on the  $n$  matrix layers. Throughout the proof  $n$  is sufficiently large, and all implicit constants and thresholds are absolute. Let  $s$  be the largest integer at most  $\sqrt{n}$  having the same parity as  $n$ , and put

<span id="page-5-1"></span>
$$\begin{aligned}
 k &= \frac{n-s}{2}, & m &= \frac{n+s}{2}, & \rho &= \frac{k}{m}, & \lambda &= \frac{k}{n} = \frac{\rho}{1+\rho}, \\
 v &= kn^2, & u &= mn^2, & a &= \left\lceil \frac{v}{\sqrt{n-1}} \right\rceil, & \alpha &= \frac{a}{a+v}, \\
 b &= \left\lceil \frac{u\alpha^\rho}{1-\alpha^\rho} \right\rceil, & \beta &= \frac{b}{b+u}, & q &= \alpha^{(1+\rho)/2}, & D &= h(v, a)h(u, b).
 \end{aligned} \tag{3}$$

For now assign any  $k$  full matrix layers to  $V$  and the other  $m$  layers to  $U$ . Each layer retains all its  $n^2$  variables, including variables absent from the endpoint entry of the matrix product. Section 4 will specify their order when bounding the rank of  $\text{IMM}_{n,n}$  from below.

The small excess  $m - k = s$  makes the slope  $\lambda$  slightly less than  $1/2$ . For small positive even factor degrees  $e$ , this moves  $\lambda e$  away from the integers; Section 3 quantifies the resulting rank saving. The definitions of  $a, b$  balance the dimension decrease caused by differentiation against the dimension increase caused by multiplication. Without the ceiling in the definition of  $b$ , we would have  $\beta = \alpha^\rho$  and  $\alpha^k \beta^{-m} = 1$ . We record the rounding estimates explicitly, as their errors must stay small after many factors are combined.

<span id="page-5-2"></span>Lemma 2.1. For all sufficiently large n, the parameters in (3) satisfy

$$\begin{aligned} \frac{\sqrt{n}}{2} \leq s \leq \sqrt{n}, \quad \lambda \geq \frac{3}{8}, \quad 0 < \rho < 1, \quad v, u = \Theta(n^3), \quad a, b = \Theta(n^{5/2}), \\ a \geq k, \quad 2n \leq \frac{1}{2} \min(a, b), \quad n^{-1/2} \leq \alpha = n^{-1/2} \exp(O(1/a)), \quad \alpha^{-1} \leq \sqrt{n}, \\ \alpha^\rho \leq \beta \leq \alpha^\rho \exp(C/b), \quad \beta \leq \frac{2}{\sqrt{n}}, \\ q = n^{-1/2} \exp(O(s \log n/n + 1/a)), \quad n^{-1/2} \leq q \leq \frac{2}{\sqrt{n}} \leq n^{-2/5}, \quad q \leq \frac{1}{2}, \end{aligned}$$

## where C is an absolute constant.

*Proof.* The parity choice gives  $\sqrt{n} - 2 < s \leq \sqrt{n}$ , and hence the claims about  $s, k, m, \lambda, \rho, v, u$ . Write  $a_0 = v/(\sqrt{n} - 1)$ , so that  $a_0 \leq a < a_0 + 1$  and  $a_0/(a_0 + v) = n^{-1/2}$ . The function  $x/(x + v)$  is increasing, and the derivative of its logarithm is  $v/(x(x + v)) \leq 1/x$ . The mean value theorem therefore gives

$$0 \leq \log(\alpha n^{1/2}) \leq \frac{1}{a_0} = O(1/a).$$
In particular  $a = \Theta(n^{5/2})$  and  $\alpha^{-1} \leq \sqrt{n}$ .  
Since  $1 - \rho = s/m = O(s/n)$ , the preceding estimate implies

$$\alpha^\rho = n^{-1/2} \exp(O(s \log n/n + 1/a)) = n^{-1/2}(1 + o(1)).$$

Put  $b_0 = u\alpha^\rho/(1 - \alpha^\rho)$ . Then  $b_0 = \Theta(n^{5/2})$ ,  $b_0 \leq b < b_0 + 1$ , and  $b_0/(b_0 + u) = \alpha^\rho$ . Applying the same logarithmic derivative bound with  $u$  in place of  $v$  gives

$$0 \leq \log(\beta/\alpha^\rho) \leq 1/b_0 \leq C/b.$$

<!-- page 7 -->

This proves the assertions about  $b, \beta$ , including  $\beta \leq 2/\sqrt{n}$  eventually. The growth of  $a, b$  also gives  $a \geq k$  and  $2n \leq \min(a, b)/2$ .

## Finally,

$$\log q = -\frac{1+\rho}{4} \log n + O(1/a) = -\frac{1}{2} \log n + O(s \log n/n + 1/a).$$

Because  $0 < \alpha < 1$  and  $(1 + \rho)/2 \leq 1$ , we have  $q \geq \alpha \geq n^{-1/2}$ . The remaining upper bounds follow from the last display and  $s \log n/n \rightarrow 0$ .  $\square$ 

The estimate  $q \leq n^{-2/5}$  will suffice for the main power savings. The sharper  $q = O(n^{-1/2})$  will be essential when summing the smaller errors contributed by even factor degrees.

<span id="page-6-0"></span>

## 3 The rank of a homogeneous depth-five circuit

We now bound the rank measure in terms of circuit size. The argument is uniform over the choice of the k matrix layers assigned to V . Its first step bounds the rank of a product using only the degrees of its factors. We then expand one middle-layer sum when its degree is large, exposing its lower products of linear forms.

<span id="page-6-2"></span>**Proposition 3.1.** *There are absolute constants  $C > 0$  and  $n_0$  with the following property. For  $n \geq n_0$ , use the parameters in (3) and any partition of the matrix layers with  $k$  layers in  $V$  and  $m$  layers in  $U$ . Let  $K$  be a field, and let  $g \in K[V, U]$  be a homogeneous degree- $n$  polynomial computed by a syntactically homogeneous  $\Sigma \Pi \Sigma \Pi \Sigma \Pi$  circuit of size  $S$ . Then*

$$R(g) \leq 2S^2 D \exp(C\sqrt{n}) n^{-\sqrt{n}/100}.$$

All thresholds in this section are absorbed into a single absolute n0, independent of the field, the circuit, and the partition. Only the parameter estimates of Lemma 2.1 will be used.

<span id="page-6-1"></span>

## 3.1 Products and intermediate dimensions

For a positive integer e, define

He = i=0 Xe q |i−λe| .

These quantities account for all choices of bidegree in a product.

The quantities  $H_e$  use the same integer-degree discrepancies as the residue method of Amireddy, Garg, Kayal, Saha, and Thankey [2, Definition 2.1 and Lemma 3.1]. In the present argument they control the dimensions of the intermediate homogeneous spaces through which the differentiation-multiplication operator factors.

<span id="page-6-3"></span>**Lemma 3.2.** *Let  $K$  be a field, and let  $Q_1, \dots, Q_r \in K[V, U]$  be homogeneous of respective positive degrees  $e_1, \dots, e_r$ , with  $\sum_{j=1}^r e_j = n$ . Then*

$$R\left(\prod_{j=1}^r Q_j\right) \leq 2D \prod_{j=1}^r H_{e_j}.$$

Proof. Decompose each factor into its bidegree components. The component of their product that defines the rank measure is

$$\left( \prod_{j=1}^r Q_j \right)_{[k,m]} = \sum_{\substack{0 \leq i_j \leq e_j (1 \leq j \leq r) \\ \sum_j i_j = k}} \prod_{j=1}^r (Q_j)_{[i_j, e_j - i_j]}.$$

<!-- page 8 -->

Fix an assignment in this sum, and put  $\delta_j = i_j - \lambda e_j$ . Since  $\lambda n = k$ , we have  $\sum_j \delta_j = 0$ . The operators obtained by substituting  $\partial_V$  and  $U$  commute, so we may apply first the factors with  $\delta_j > 0$ . Write their total bidegree as

$$I = \sum_{\delta_j > 0} i_j, \quad J = \sum_{\delta_j > 0} (e_j - i_j).$$

The resulting intermediate space is  $\mathcal{H}_V(a - I) \otimes \mathcal{H}_U(b + J)$ . It is well defined because  $I \leq k \leq a$ ; also  $J \leq m$ . Its dimension bounds the rank of this contribution, including when the set of positive discrepancies is empty.

The successive ratios of binomial coefficients give

$$\begin{aligned} \frac{h(v, a - I)}{h(v, a)} &= \prod_{t=0}^{I-1} \frac{a - t}{a + v - 1 - t} \leq \left( \frac{a}{a + v - 1} \right)^I, \\ \frac{h(u, b + J)}{h(u, b)} &= \prod_{t=1}^J \frac{b + u + t - 1}{b + t} \leq \left( \frac{b + u}{b} \right)^J = \beta^{-J}. \end{aligned}$$

The first inequality follows because  $x/(x + v - 1)$  is nondecreasing for  $x > 0$ . Since  $\beta \geq \alpha^\rho$ , these inequalities imply

$$\frac{h(v, a - I)h(u, b + J)}{D} \leq \alpha^{I - \rho J} \left( 1 - \frac{1}{a + v} \right)^{-I} \leq 2\alpha^{I - \rho J}. \quad (4)$$

The last bound holds uniformly for  $I \leq n$ , because  $a + v = \Theta(n^3)$ . Empty products in the ratio formulas equal 1.

Using  $\lambda = \rho/(1 + \rho)$  and  $\sum_j \delta_j = 0$ , we obtain

$$I - \rho J = (1 + \rho) \sum_{\delta_j > 0} \delta_j = \frac{1 + \rho}{2} \sum_j |\delta_j|.$$

As  $q = \alpha^{(1+\rho)/2}$ , the rank of the fixed-assignment contribution is therefore at most

$$2D \prod_j q^{|i_j - \lambda e_j|}.$$

Rank subadditivity permits summing these bounds. Dropping the constraint  $\sum_j i_j = k$  increases the resulting nonnegative sum and makes it factor as  $2D \prod_j H_{e_j}$ . Zero bidegree components contribute rank zero throughout.  $\square$ 

<span id="page-7-0"></span>

### 3.2 The cost of integer degrees

The product estimate is effective because  $\lambda e$  is usually separated from the integers. Small even degrees require particular care: their separation can tend to zero, so a constant loss for each factor would be too large. We bound their combined error instead.

Put

$$d_e = \text{dist}(\lambda e, \mathbb{Z}), \quad t_0 = \frac{n}{4s}.$$

<span id="page-7-2"></span>**Lemma 3.3.** *For every integer  $e \geq 1$ ,*

<span id="page-7-1"></span>
$$H_e \leq q^{d_e} (1 + 4q^{1-2d_e}) \leq 5. \quad (5)$$

<!-- page 9 -->

If  $1 \leq e < t_0$ , then

<span id="page-8-0"></span>
$$d_e = \begin{cases} se/(2n), & e \text{ even,} \\ 1/2 - se/(2n), & e \text{ odd,} \end{cases} \quad d_e \geq \frac{se}{2n}. \quad (6)$$

In this range, odd degrees satisfy  $H_e \leq q^{de/2}$ , whereas even degrees satisfy

<span id="page-8-1"></span>
$$H_e \leq q^{de} \exp(4q^{1-se/n}). \quad (7)$$

There is an absolute constant  $C_1$  such that, for every finite list of positive integers  $e_1, \dots, e_r$  with  $\sum_j e_j \leq n$ ,

<span id="page-8-2"></span>
$$\sum_{\substack{j: e_j < t_0 \\ e_j \text{ even}}} q^{1-se_j/n} \leq C_1 \sqrt{n}. \quad (8)$$

*Proof.* Enlarge the sum defining  $H_e$  to all integers. Apart from one nearest integer to  $\lambda e$ , the terms have total at most  $2q^{1-d_e}/(1-q)$ . This remains valid when the nearest integer is not unique. Since  $q \leq 1/2$ , it gives the first inequality in (5); the second follows from  $0 \leq d_e \leq 1/2$  and  $0 < q < 1$ .

For  $e < t_0$ , write

$$\lambda e = \frac{e}{2} - \frac{se}{2n}, \quad 0 < \frac{se}{2n} < \frac{1}{8}.$$

The nearest integer is consequently  $e/2$  for even  $e$ , and  $(e - 1)/2$  for odd  $e$ . This proves (6). For odd  $e$  we have  $d_e \geq 3/8$ . By  $q \leq n^{-2/5}$ ,

$$q^{-d_e/2} \geq n^{d_e/5} \geq n^{3/40} \geq 5$$

after increasing  $n_0$ . Thus  $H_e \leq 5q^{de} \leq q^{de/2}$ . For even  $e$ , substitute  $2d_e = se/n$  in (5) and use  $1 + x \leq \exp(x)$  to obtain (7).

It remains to sum these even-degree errors. Increase  $n_0$  so that  $t_0 > 2$ , and for real  $z \in [2, t_0]$  define

$$f(z) = \frac{q^{1-sz/n}}{z}.$$

Its logarithm is convex, since  $(\log f)''(z) = 1/z^2 > 0$ . Hence  $f(z) \leq \max\{f(2), f(t_0)\}$ . The sharp estimate for  $q$  in Lemma 2.1 gives

$$f(2) = \frac{1}{2}n^{-1/2} \exp(O(s \log n/n + 1/a)) = O(n^{-1/2}).$$

At the other endpoint,  $s \leq \sqrt{n}$  and  $q \leq 2n^{-1/2}$  give

$$f(t_0) = \frac{4s}{n} q^{3/4} = O(n^{-7/8}).$$

Therefore  $q^{1-se/n} \leq C_1 e / \sqrt{n}$  uniformly over the low even degrees. Summing and using  $\sum_j e_j \leq n$  proves (8).  $\square$ 

These estimates control a product of factors below  $t_0$  regardless of their coefficients. A factor of degree at least  $t_0$  will instead supply many linear factors through its bottom-layer expansion.

<!-- page 10 -->

<span id="page-9-0"></span>

## 3.3 From gates to products

Proof of Proposition 3.1. If g = 0, the conclusion is immediate. Otherwise its formal output degree is n: induction on the gates shows that every nonzero polynomial at a formally homogeneous degree-d gate is homogeneous of degree d.

We first record exactly what the circuit layers provide. A bottom sum gate computes either a homogeneous linear form or a scalar, because all its leaf inputs have the same formal degree. A lower product of formal degree e > 0 therefore computes a scalar times a product of exactly e homogeneous linear-form occurrences. Degree-zero factors are absorbed into that scalar. A zero factor makes the whole product zero and its contribution can be discarded. A gate computing zero need not be assigned a different formal degree.

At either a middle sum or the output sum, repeated wires from the same predecessor gate can be combined by adding their scalar coefficients. There are at most S distinct predecessors. Thus g is a sum of at most S scalar multiples of products

<span id="page-9-1"></span>
$$G = \prod_{j=1}^r Q_j, \quad \deg Q_j = e_j \geq 1, \quad \sum_j e_j = n, \quad (9)$$

and each  $Q_j$  is a sum of at most  $S$  scalar multiples of products of  $e_j$  homogeneous linear forms. Zero upper terms have been discarded, and degree-zero factors in the remaining terms have been absorbed into their coefficients. If empty sums or products are allowed, they contribute only zero or a scalar and are handled in the same way.

In (9), inputs to a product are counted with multiplicity: repeated use of a gate gives repeated factors. Their positive degrees add to  $n$ , so  $r \leq n$ . Shared subcircuits do not affect the bounds on the number of distinct additive predecessors. In particular, this description does not charge for wires or impose any restriction on the support of a linear form.

Suppose first that every  $e_j < t_0$ . By (6),

$$\sum_j d_{e_j} \geq \frac{s}{2n} \sum_j e_j = \frac{s}{2}.$$

Apply Lemmas 3.2 and 3.3, weakening  $q^{de_j}$  to  $q^{de_j/2}$  for even degrees. The combined even-degree correction is at most  $\exp(4C_1\sqrt{n})$ . Consequently

<span id="page-9-2"></span>
$$R(G) \leq 2D \exp(4C_1\sqrt{n})q^{s/4} \leq 2D \exp(4C_1\sqrt{n})n^{-\sqrt{n}/20}, \quad (10)$$

where we used  $q \leq n^{-2/5}$  and  $s \geq \sqrt{n}/2$ .

Now suppose that one factor occurrence has degree  $e \geq t_0$ . Expand that occurrence, using its middle sum, into at most  $S$  products of  $e$  homogeneous linear forms. All other factors remain unexpanded. This includes any other occurrences of the same gate: expanding one occurrence in  $Q^h$  leaves its other  $h - 1$  occurrences unexpanded.

In each resulting product, the  $e$  newly supplied linear factors contribute  $H_1^e \leq q^{\lambda e/2}$  to the estimate of Lemma 3.2, because  $d_1 = \lambda$  and  $1 < t_0$ . There are at most  $n/t_0 = 4s$  remaining factor occurrences of degree at least  $t_0$ , and their  $H$ -factors are at most 5 each. The remaining low odd degrees contribute at most 1. The remaining low even degrees contribute at most  $\exp(4C_1\sqrt{n})$  after their favorable powers of  $q$  are dropped. Rank subadditivity over the expansion therefore yields

<span id="page-9-3"></span>
$$R(G) \leq 2SD 5^{4s} \exp(4C_1 \sqrt{n}) q^{\lambda t_0/2}$$

<!-- page 11 -->

Since  $5^{4s} \leq \exp(4 \log(5) \sqrt{n})$ , both (10) and (11) are at most

$$2SD \exp(C \sqrt{n}) n^{-\sqrt{n}/100}$$

for an absolute  $C$ . Multiplication by a nonzero scalar leaves rank unchanged, and multiplication by zero gives rank zero. Summing the at most  $S$  upper-product contributions proves the proposition.  $\square$ 

## 4 Trace moments for iterated matrix multiplication

<span id="page-10-0"></span>We now choose the partition of the layers and prove that its mixed operator has large rank on iterated matrix multiplication. The parameters remain those of (3). Arrange the groups along the matrix product in the order

<span id="page-10-2"></span>

| Uℓ1 V Uℓ2 | \$V U ^ { \ell _ 1 } V U ' ^ 2 \dots V U ^ { \ell _ 2 } , \quad \ell _ i = 1 + \left [ \frac { i s } { k } \right ] - \left [ \frac { ( i - 1 ) s } { k } \right ] . \quad ( 1 2 )\$ |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

For sufficiently large  $n$  we have  $0 < s/k < 1$ , so each  $\ell_i$  is either one or two. Their sum is  $k + s = m$ . Thus this word has exactly  $k$  layers in  $V$  and  $m$  in  $U$ , and no two  $V$  layers are adjacent. Every layer contributes all its  $n^2$  variables to its group, including the variables of the first and last matrices that do not occur in the  $(1, 1)$  entry.

Put  $f = \text{IMM}_{n,n}$  and  $L = n - 1$ . A path  $P$  is a sequence  $(p_0, \dots, p_n)$  with  $p_0 = p_n = 1$  and  $p_1, \dots, p_{n-1} \in [n]$ . Its coordinate in layer  $t$  is

## Et(P) = x (t) pt−1,pt .

There are  $n^L$  paths, and  $f$  is the sum of the products of their layer coordinates. In particular,  $f$  has bidegree  $(k, m)$ , so its finite map  $F_f$  is the restriction of the full operator  $T_f = f(\partial_V, U)$  to  $\mathcal{H}_V(a) \otimes \mathcal{H}_U(b)$ .

<span id="page-10-1"></span>Proposition 4.1. Over C, for the partition (12), there is an absolute constant C such that, for all sufficiently large n,

$$R(\text{IMM}_{n,n}) \geq D \exp(-C\sqrt{n}).$$

The proof uses two trace moments. Give every homogeneous polynomial space the inner product in which

$$\frac{z^M}{\sqrt{M!}}, \quad |M| = t, \quad M! = \prod_i M_i!,$$
is an orthonormal basis. This is the finite homogeneous part of the Bargmann–Fock polynomial normalization [5]. Use the tensor product of these inner products for the domain and codomain of  $F_f$ , and write

$$T = \text{tr}(F_f^* F_f), \quad T_2 = \text{tr}((F_f^* F_f)^2).$$

If  $T > 0$ , Cauchy–Schwarz applied to the nonzero eigenvalues of  $F_f^* F_f$  gives

$$R(f) \geq \frac{T^2}{T_2}. \quad (13)$$
Define

$$A = \frac{a}{v}, \quad B = \frac{b}{u}, \quad \mu = A^k(1+B)^m.$$

<!-- page 12 -->

We will prove the bounds

$$T \geq Dn^L \mu \exp(-O(n^{-1/2})), \quad T_2 \leq Dn^{2L} \mu^2 \exp(O(\sqrt{n})).$$

This section reduces the second bound to a sum over two-letter words; the next section bounds that sum and completes Proposition 4.1.

<span id="page-11-0"></span>

## 4.1 Occupation moments

A uniformly chosen basis vector of  $\mathcal{H}_V(a) \otimes \mathcal{H}_U(b)$  has two independent exponent vectors: one is uniform among weak compositions of  $a$  into  $v$  parts, and the other among weak compositions of  $b$  into  $u$  parts. We compare their moments with those of independent geometric variables. For an integer  $d \geq 0$ , write

$$(z)_d = z(z-1) \cdots (z-d+1), \quad r^{\bar{d}} = r(r+1) \cdots (r+d-1),$$

with both empty products equal to one.

<span id="page-11-3"></span>**Lemma 4.2.** *Let  $M = (M_1, \dots, M_r)$  be uniform among the weak compositions of an integer  $t \geq 0$  into  $r \geq 1$  parts. For integers  $d_i \geq 0$  and  $H = \sum_i d_i$ ,*

<span id="page-11-1"></span>
$$\mathbb{E} \prod_i (M_i)_{d_i} = \frac{(t)_H}{r^{\bar{H}}} \prod_i d_i!. \quad (14)$$

*The right side is zero when  $H > t$ .*

*Let  $Z_1, \dots, Z_r$  be independent geometric variables on the nonnegative integers with mean  $G = t/r$ . If a polynomial  $P$  has nonnegative coefficients in the basis  $\{\prod_i (z_i)_{d_i}\}$ , then*

<span id="page-11-2"></span>
$$\mathbb{E}P(M) \leq \mathbb{E}P(Z). \quad (15)$$

*If  $t > 0$  and all terms of that expansion have total order at most  $H_0 \leq t/2$ , then also*

$$\mathbb{E}P(M) \geq \exp\left(-\frac{H_0^2}{t} - \frac{H_0^2}{2r}\right) \mathbb{E}P(Z). \quad (16)$$

*Proof.* For  $d \geq 0$ ,

$$\sum_{j \geq 0} (j)_d y^j = \frac{d! y^d}{(1-y)^{d+1}}.$$

If  $H \leq t$ , coefficient extraction therefore gives

$$\sum_{|M|=t} \prod_i (M_i)_{d_i} = \left( \prod_i d_i! \right) \binom{t+r-1}{t-H}.$$

Divide by  $\binom{t+r-1}{t}$  to obtain (14). If  $H > t$ , every composition has  $M_i < d_i$  for some  $i$ , so every summand is zero, as is  $(t)_H$ .

For  $G > 0$ , the geometric law is

$$\Pr(Z_i = j) = \frac{1}{1+G} \left( \frac{G}{1+G} \right)^j \quad (j \geq 0),$$

<!-- page 13 -->

and its factorial moment is  $\mathbb{E}(Z_i)_d = d!G^d$ . For  $H \leq t$  the ratio of the moment in (14) to the corresponding independent geometric moment is

<span id="page-12-1"></span>j=0 1 1 + j/r . 1 − j/t H Y− (17)

It is at most one. For  $H > t$  the composition moment is zero, so the same upper comparison holds. When  $H \leq H_0 \leq t/2$ , the inequalities  $\log(1-x) \geq -2x$  for  $0 \leq x \leq 1/2$  and  $\log(1+x) \leq x$  for  $x \geq 0$  show that the logarithm of (17) is at least

$$- \sum_{i=0}^{H-1} \left( \frac{2j}{t} + \frac{j}{r} \right) \geq - \frac{H_0^2}{t} - \frac{H_0^2}{2r}.$$

Sum these comparisons with the nonnegative coefficients of P. If t = 0, both M and the geometric vector of mean zero are identically zero, giving (15) directly.

The comparison is termwise and does not assert independence of the coordinates of M. We apply it separately in the two groups. By Lemma 2.1, total orders at most 2n satisfy the lower-bound hypothesis, and their combined logarithmic loss is

<span id="page-12-2"></span>
$$O\left(\frac{n^2}{a} + \frac{n^2}{v} + \frac{n^2}{b} + \frac{n^2}{u}\right) = O(n^{-1/2}). \quad (18)$$

<span id="page-12-0"></span>

## 4.2 The first trace

In the chosen orthonormal bases, differentiation and multiplication act by

$$\partial_i \frac{z^M}{\sqrt{M!}} = \sqrt{M_i} \frac{z^{M-\mathbf{e}_i}}{\sqrt{(M-\mathbf{e}_i)!}}, \quad z_i \frac{z^M}{\sqrt{M!}} = \sqrt{M_i+1} \frac{z^{M+\mathbf{e}_i}}{\sqrt{(M+\mathbf{e}_i)!}}.$$

The derivative is zero when  $M_i = 0$ ; its displayed expression is used only when  $M_i \geq 1$ . Here  $\mathbf{e}_i$  is the coordinate unit vector. In particular, repeated differentiation of order  $d$  has coefficient  $\sqrt{(M_i)_d}$ , with no additional factorial divisor.

Index a domain basis vector by the combined exponent vector  $M$  on  $V \cup U$ , with totals  $a$  and  $b$  in the two groups. The summand of  $F_f$  corresponding to a path  $P$  shifts this vector by

with coefficient ϵ P = − t: V X eEt(P) + t: U X eEt(P) cP (M) = Y t: V MEt(P) t Y (MEt(P) + 1)!1/2 . (19) : U

A shift requiring a negative occupation contributes zero. We extend the coefficient notation by zero to invalid input indices as well. Different layers have disjoint coordinates, so a path never repeats a coordinate. Moreover, the shifts  $\epsilon_P$  are distinct: a shift specifies the coordinate in every layer and hence every vertex of  $P$ .

Consequently different paths from the same input reach different output indices. Summing the squared entries of  $F_f$  gives the exact identity

$$T = D \sum_P \mathbb{E} \left[ \prod_{t:V} M_{E_t(P)} \prod_{t:U} (M_{E_t(P)} + 1) \right],$$

<!-- page 14 -->

where the expectation is over the uniform domain indices. Every polynomial inside this expectation has nonnegative falling-factorial coefficients. Under independent geometric occupations of means  $A$  and  $B$ , its expectation is  $\mu$ . Lemma 4.2 and (18) therefore imply

<span id="page-13-3"></span>
$$T \geq Dn^L \mu \exp(-O(n^{-1/2})) > 0. \quad (20)$$

The inactive endpoint coordinates are included in the uniform compositions and in  $v, u$  throughout; they introduce no additional factor into this calculation.

<span id="page-13-0"></span>

### 4.3 Four paths in the second trace

The matrix entries of  $F_f$  in these bases are real and nonnegative. An entry of  $F_f^* F_f$  indexed by  $M, M'$  is the sum of  $c_P(M)c_Q(M')$  over pairs of paths satisfying  $M + \epsilon_P = M' + \epsilon_Q$ . Squaring its entries and summing yields

$$T_2 = D \mathbb{E}_M \sum_{P,Q,R,S: \epsilon_P - \epsilon_Q = \epsilon_R - \epsilon_S} c_P(M)c_Q(M')c_R(M)c_S(M'), \quad (21)$$

$$M' = M + \epsilon_P - \epsilon_Q.$$

<span id="page-13-1"></span>The zero convention handles invalid indices. There is no additional sum over  $M'$ , because  $M, P, Q$  determine it.

The condition on four paths holds separately in each layer. Denoting their four coordinates in that layer by  $p, q, r, s$ , respectively, it is  $\mathbf{e}_p - \mathbf{e}_q = \mathbf{e}_r - \mathbf{e}_s$ . If this difference is zero, then  $p = q$  and  $r = s$ . Otherwise its positive and negative coordinates force  $p = r$  and  $q = s$ , with  $p \neq q$ . Thus there are exactly two types:

$$\mathcal{N} \mid p = q = i, \quad r = s = j, \\ \mathcal{D} \mid p = r = i, \quad q = s = j, \quad i \neq j.$$

The all-equal case belongs to  $\mathcal{N}$ . For each compatible quadruple, the four-coefficient product in (21) is a product over layers of the following polynomials:

<span id="page-13-2"></span>
$$\begin{array}{c|} \hline V & \mathcal{N} & \mathcal{D} \\ & M_i M_j & M_i(M_j + 1) \\ \hline U & (M_i + 1)(M_j + 1) & (M_i + 1)M_j. \end{array} \quad (22)$$

Indeed, the shift from  $M$  to  $M'$  is zero in type  $\mathcal{N}$ . In a  $V$  layer of type  $\mathcal{D}$  it is  $-\mathbf{e}_i + \mathbf{e}_j$ , so the two coefficients at  $M$  contribute  $M_i$  and the two at  $M'$  contribute  $M_j + 1$ . In a  $U$  layer of type  $\mathcal{D}$  the shift is  $\mathbf{e}_i - \mathbf{e}_j$ , giving  $(M_i + 1)M_j$  instead.

These polynomial formulas also account for invalid indices. In type  $\mathcal{D}$ , a negative coordinate of  $M'$  requires  $M_i = 0$  in a  $V$  layer or  $M_j = 0$  in a  $U$  layer, and the corresponding table entry vanishes. In type  $\mathcal{N}$ , an unavailable derivative makes  $M_i M_j$  zero. Since different layers use distinct coordinates, these exhaust the possible failures. Thus the product in (22) equals the zero-extended contribution.

When  $i = j$  in type  $\mathcal{N}$ , the required expansions are

$$z^2 = (z)_2 + (z)_1, \quad (z + 1)^2 = (z)_2 + 3(z)_1 + 1.$$

All other table entries are products of  $(z)_1$  and  $(z)_1 + 1$  on distinct coordinates. Hence every product of local entries has nonnegative falling-factorial coefficients, with order at most  $2k$  in  $V$  and  $2m$  in  $U$ . Lemma 4.2 bounds its expectation by the expectation for independent geometric occupations.

<!-- page 15 -->

| Same neighboring types (N , N ) R S | Different neighboring types (N , D) |
|-------------------------------------|-------------------------------------|
| Two independent labels n 2 choices  | All four labels equal n choices     |

<span id="page-14-2"></span>Figure 1: Equality constraints on the four path labels at one internal vertex after the  $\mathcal{D}$  inequalities are relaxed. Type  $\mathcal{N}$  pairs  $P, Q$  and  $R, S$  (solid edges); type  $\mathcal{D}$  pairs  $P, R$  and  $Q, S$  (dashed edges). Equal neighboring types leave two free labels. A change of type identifies all four, contributing a factor  $n^{-1}$  to the count. The same two-label count holds for neighboring types  $\mathcal{D}, \mathcal{D}$ .

For a geometric variable  $Z$  of mean  $G$ ,  $\mathbb{E}Z^2 = 2G^2 + G$  and  $\mathbb{E}(Z + 1)^2 = 2G^2 + 3G + 1$ . Dividing the geometric expectations in each  $V$  layer by  $A^2$  and in each  $U$  layer by  $(1 + B)^2$ , we obtain

<span id="page-14-1"></span>

|                          | N |   | D      |      |
|--------------------------|---|---|--------|------|
| V U 1 1 + + α β1 −11{i=j |   | } | β α −1 | (23) |

Here  $(A+1)/A = \alpha^{-1}$  and  $B/(B+1) = \beta$ . For example, the repeated-coordinate  $V$  entry is  $(2A^2 + A)/A^2 = 1 + \alpha^{-1}$ , so the repeated factorial contribution has been retained. The product of the normalizing factors over all layers is  $\mu^2$ .

<span id="page-14-0"></span>

## 4.4 A sum over pairing types

Assign to a compatible quadruple its type word  $\tau \in \{\mathcal{N}, \mathcal{D}\}^n$ . For each such word, enlarge its class of quadruples by dropping the inequalities  $i \neq j$  at all  $\mathcal{D}$  layers. Keep their weights equal to  $\alpha^{-1}$  and  $\beta$  as in (23). These are assigned weights on the newly admitted tuples, not their geometric occupation moments. Every original tuple retains its weight, and every new weight is nonnegative, so this enlargement gives an upper bound.

Equality of matrix-entry coordinates equates the path labels at both ends of that layer. The relaxed equalities can therefore be counted independently at every internal vertex. A layer of type  $\mathcal{N}$  pairs the paths as  $\{P, Q\}, \{R, S\},$  while a layer of type  $\mathcal{D}$  pairs them as  $\{P, R\}, \{Q, S\},$ . At a vertex between layers of the same type, there are two free labels in  $[n]$ . At a vertex between different types the two pairings together identify all four labels, leaving one free label. These give  $n^2$  and  $n$  choices, respectively, as illustrated in Figure 1. The two external vertex labels are fixed to 1. Every independent choice at the internal vertices gives four paths, because all matrix entries are available, and every relaxed quadruple arises uniquely this way. The set of assignments is therefore a Cartesian product over internal vertices. If

$$w(\tau) = \#\{t \in \{1, \dots, n-1\} : \tau_t \neq \tau_{t+1}\},$$

the number of assignments is exactly  $n^{2L-w(\tau)}$ .

For a layer  $t$  of type  $\mathcal{N}$ , let  $h_t$  be the number of its end vertices that are internal and lie between two layers of type  $\mathcal{N}$ . At each of these vertices the two free labels are independent and uniform in  $[n]$ , so they agree with probability  $1/n$ . At an external vertex or an interface between different types the labels already agree. Consequently the two coordinates  $i, j$  of this  $\mathcal{N}$  layer agree with probability  $n^{-h_t}$ .

<!-- page 16 -->

The end-vertex sets of different V layers are disjoint, because no two V layers are adjacent in (12). Under the uniform distribution on the Cartesian product of relaxed vertex assignments, the equality events just described are therefore independent for the N layers in V . Their average weight is

Y (1 + α −1n −ht ). t: τt=N , t in V

For each  $\mathcal{N}$  layer in  $U$  we instead bound its weight pointwise by  $1 + \beta$ , so no independence assertion for these layers is needed.

Write  $d_V(\tau)$  and  $d_U(\tau)$  for the numbers of  $\mathcal{D}$  layers in  $V$  and  $U$ , respectively, and put  $N_V(\tau) = \{t : t \text{ is in } V, \tau_t = \mathcal{N}\}$ . Combining the occupation comparison, the relaxed assignment count, and the preceding weight estimates proves

<span id="page-15-1"></span>

| Dn2Lµ2 T2 ≤ (1 + β) m τ∈{N X ,D}n n −w(τ)α −dV (τ)β d() τ | Y τ) (1 + α −1n −ht ). t∈ NV ( U | (24) |
|-----------------------------------------------------------|----------------------------------|------|
|-----------------------------------------------------------|----------------------------------|------|

Since  $\beta \leq 2/\sqrt{n}$ , the factor  $(1 + \beta)^m$  is  $\exp(O(\sqrt{n}))$ . It remains to prove the same bound for the word sum in (24). Lemma 5.1 establishes this using the spacing of the  $V$  layers and the balanced schedule.

<span id="page-15-0"></span>

## 5 Bounding the path-type sum

We now bound the sum in (24). The coincidence factor at an interior V layer can be large only when both neighboring layers have the opposite type. Removing these isolated positions and bounding the endpoint factors will leave a sum controlled by the number of runs of D layers.

<span id="page-15-2"></span>**Lemma 5.1.** *For all sufficiently large  $n$ , use the layer schedule (12) and the parameters  $\alpha, \beta, \rho$  of (3). For a word  $\tau \in \{\mathcal{N}, \mathcal{D}\}^n$ , let  $w(\tau)$  be its number of switches, let  $d_V(\tau), d_U(\tau)$  count its  $\mathcal{D}$  positions in the respective variable groups, and let  $N_V(\tau)$  be its set of  $\mathcal{N}$  positions in group  $V$ . For  $t \in N_V(\tau)$ , let  $h_t$  be the number of internal vertices adjacent to layer  $t$  whose two incident layers both have type  $\mathcal{N}$ . There is an absolute constant  $C$  such that*

<span id="page-15-3"></span>
$$\sum_{\tau \in \{\mathcal{N}, \mathcal{D}\}^n} n^{-w(\tau)} \alpha^{-dV(\tau)} \beta^{dU(\tau)} \prod_{t \in N_V(\tau)} (1 + \alpha^{-1} n^{-h_t}) \leq \exp(C\sqrt{n}). \quad (25)$$

*Proof.* Denote the summand on the left of (25) by  $W(\tau)$ . Call a position isolated if it is an interior  $V$  layer with type  $\mathcal{N}$  and both its neighbors have type  $\mathcal{D}$ . Change every isolated position to type  $\mathcal{D}$ , obtaining a word  $F(\tau)$ . No two  $V$  layers are adjacent, so none of their neighbors is changed. It follows that  $F(\tau)$  has no isolated position, and the values of  $h_t$  at its remaining  $\mathcal{N}_V$  positions are unchanged.

Each changed position has  $h_t = 0$  before the change. Its two incident switches disappear, its factor  $1 + \alpha^{-1}$  disappears, and a factor  $\alpha^{-1}$  is introduced. Switches removed at distinct positions are distinct, even when those positions are separated by only one  $U$  layer. Thus, if  $j$  positions were changed,

$$\frac{W(\tau)}{W(F(\tau))} = \left( \frac{1 + \alpha}{n^2} \right)^j. \quad (26)$$

The preimages can be counted exactly. For a word y with no isolated position, let E(y) be the set of interior V positions whose type and both neighboring types are D. Its preimages are obtained by changing an arbitrary subset of E(y) to N . These positions are nonadjacent, their neighbors

<!-- page 17 -->

remain unchanged, and the operation creates precisely the isolated positions that are changed back by F. Consequently

## $$\sum_{\tau: F(\tau)=u} W(\tau) = W(y) \left(1 + \frac{1+\alpha}{n^2}\right)^{|E(y)|} \leq W(y) (1 + 2/n^2)^k,$$

where  $0 < \alpha < 1$  and  $|E(y)| \leq k$  were used.

In a word with no isolated position, every interior  $\mathcal{N}_V$  position has  $h_t \geq 1$ . An endpoint position can have  $h_t = 0$ ; there is at most one endpoint  $V$  layer, since the schedule starts with  $V$  and ends with  $U$ . Hence

<span id="page-16-1"></span>
$$\sum_{\tau} W(\tau) \leq (1 + 2/n^2)^k (1 + \alpha^{-1}) (1 + \alpha^{-1}/n)^k Z, \quad Z = \sum_{\tau} n^{-w(\tau)} \alpha^{-d_V(\tau)} \beta^{d_U(\tau)}. \quad (27)$$

Here we enlarged the final sum from words without isolated positions to all words. By Lemma 2.1,  $\alpha^{-1} \leq \sqrt{n}$  and  $k \leq n/2$ , so the logarithm of the prefactor is at most

$$\frac{2k}{n^2} + \log(1 + \sqrt{n}) + \frac{k}{\sqrt{n}} = O(\sqrt{n}).$$

It remains to bound  $Z$ . A run of  $\mathcal{D}$  positions is a maximal nonempty interval of such positions. Each interior run has two switches, contributing  $n^{-2}$ , whereas a run meeting exactly one endpoint has one switch. We will show that the product of layer weights on every run is at most  $n$  times a rounding factor. Thus the switch costs leave a factor  $n^{-1}$  for every interior run.

The relation between  $\alpha$  and  $\beta$  reduces the layer weight to a discrepancy between the two layer counts. For an interval  $I$  of consecutive layers, define

<span id="page-16-0"></span>
$$d(I) = \#\{V \text{ layers in } I\} - \rho \#\{U \text{ layers in } I\}.$$

We claim that

$$d(I) \leq 1 + \rho \quad \text{for every interval } I, \quad d([n]) = 0. \quad (28)$$
Indeed, r consecutive complete chunks of the schedule, starting after chunk j, contain r layers in V and r + E layers in U, where

$$E = \left\lfloor \frac{(j+r)s}{k} \right\rfloor - \left\lfloor \frac{js}{k} \right\rfloor, \quad |E - rs/k| < 1.$$

Using  $m = k + s$  and  $\rho = k/m$ , their discrepancy is

$$r - \rho(r + E) = \rho(rs/k - E) < \rho.$$

An interval spanning several chunks consists of consecutive complete chunks, possibly preceded by a proper terminal part of one chunk and followed by a proper initial part of another. The terminal part contains only  $U$  layers and has nonpositive discrepancy; the initial part contains at most one  $V$  layer and has discrepancy at most 1. An interval contained in a single chunk also has discrepancy at most 1. This proves the first assertion of (28). The second is the identity  $k - \rho m = 0$ .

By Lemma 2.1, the product of layer weights on a D run I is at most

$$\alpha^{-\#V(I)} \beta^{\#U(I)} \leq \alpha^{-d(I)} \exp(C \#U(I)/b) \leq n \exp(C \#U(I)/b).$$

For the last inequality, the sign of d(I) causes no difficulty:

$$\alpha^{-d(I)} \leq \alpha^{-(1+\rho)} \leq n^{(1+\rho)/2} \leq n,$$

<!-- page 18 -->

since  $0 < \alpha < 1$ ,  $\alpha \geq n^{-1/2}$ , and  $\rho < 1$ . The runs are disjoint, so all their rounding factors together contribute at most  $\exp(Cn/b)$ .

Consider a mixed word, meaning one containing both types. Let  $r$  be its number of interior  $\mathcal{D}$  runs and  $e$  its number of  $\mathcal{D}$  runs meeting an endpoint. A mixed word has no run meeting both endpoints, so  $e \in \{0, 1, 2\}$  and

$$w(\tau) = 2r + e.$$

There are r + e runs. Their weight, including the switch factors, is therefore at most

$$n^{-(2r+e)} n^{r+e} \exp(Cn/b) = n^{-r} \exp(Cn/b).$$

The initial type and the set of switch positions uniquely specify a word. Thus at most 2  n−1 2r+e  words have given values of r, e. Taking binomial coefficients outside their usual range to be zero, the mixed-word contribution to Z is at most

$$\exp(Cn/b) \sum_{e=0}^2 \sum_{r>0} 2 \binom{n-1}{2r+e} n^{-r} \leq 6n^2 \exp(\sqrt{n} + Cn/b).$$

To see the last inequality, for each  $e \in \{0, 1, 2\}$  use

$$\sum_{r>0} \binom{n-1}{2r+e} n^{-r} \leq \sum_{r>0} \frac{n^{r+e}}{(2r+e)!} \leq n^2 \sum_{r>0} \frac{(\sqrt{n})^{2r}}{(2r)!} \leq n^2 \exp(\sqrt{n}).$$

The constant word  $\mathcal{N}^n$  has weight 1. The other constant word has weight

$$\alpha^{-k} \beta^m \leq \alpha^{-k+\rho m} \exp(Cm/b) = \exp(Cm/b).$$

It follows that

$$Z \leq \exp(Cn/b) (2 + 6n^2 \exp(\sqrt{n})) = \exp(O(\sqrt{n})),$$
where  $b = \Theta(n^{5/2})$ . Combining this with (27) proves the lemma.

Completion of the proof of Proposition 4.1. Lemma 5.1, applied to (24), gives

$$T_2 \leq Dn^{2L} \mu^2 (1 + \beta)^m \exp(C \sqrt{n}) \leq Dn^{2L} \mu^2 \exp(C' \sqrt{n}),$$

because  $\beta \leq 2/\sqrt{n}$  and  $m \leq n$ . By (20),

$$T \geq Dn^L \mu \exp(-C'' n^{-1/2}) > 0.$$

For the positive semidefinite matrix  $H = F_f^* F_f$ , the Cauchy–Schwarz inequality applied to its nonzero eigenvalues yields

$$(\operatorname{tr} H)^2 \leq \operatorname{rank}(H) \operatorname{tr}(H^2).$$

Since  $T > 0$  and  $\text{rank}(H) = \text{rank}(F_f) = R(f)$ , the two moment bounds imply

$$R(f) \geq \frac{T^2}{T_2} \geq D \exp(-C''' \sqrt{n}).$$
This is the assertion of Proposition 4.1.

<!-- page 19 -->

<span id="page-18-0"></span>

## 6 Completion and consequences

We compare the two rank bounds for the balanced partition of the matrix layers. We then transfer the resulting lower bound to every field of characteristic zero and give an elementary upper bound of the same order in the exponent.

*Proof of Theorem 1.1.* Let a syntactically homogeneous  $\Sigma\Pi\Sigma\Pi\Sigma$  circuit over  $\mathbb{C}$  of size  $S$  compute  $f = \text{IMM}_{n,n}$ . Use the partition from Proposition 4.1. For all sufficiently large  $n$ , Propositions 4.1 and 3.1 give absolute constants  $C_1, C_2 > 0$  such that

$$D \exp(-C_1\sqrt{n}) \leq R(f) \leq 2S^2 D \exp(C_2\sqrt{n}) n^{-\sqrt{n}/100}.$$

Since  $D > 0$ , cancellation and square roots yield

$$S \geq 2^{-1/2} \exp\left(-\frac{C_1 + C_2}{2} \sqrt{n}\right) n^{\sqrt{n}/200}.$$

After increasing the absolute threshold for  $n$ , the exponential factor and  $2^{-1/2}$  are absorbed by  $n^{\sqrt{n}/400}$ . Therefore  $S \geq n^{\sqrt{n}/400}$ , as asserted.  $\square$ 

The inner products in Proposition 4.1 were used over  $\mathbb{C}$ , but its conclusion concerns the rank of a matrix defined over the integers. This gives a field-independent consequence.

<span id="page-18-1"></span>**Corollary 6.1.** *There is an absolute integer  $n_0$  such that, for every field  $K$  of characteristic zero and every  $n \geq n_0$ , every syntactically homogeneous  $\Sigma\Pi\Sigma\Pi\Sigma$  circuit over  $K$  computing  $\text{IMM}_{n,n}$  has at least  $n^{\sqrt{n}/400}$  gates. Bottom fan-in and bottom support are unrestricted.*

*Proof.* Fix  $n$  and the parameters and partition used in Proposition 4.1. Express  $F_{\text{IMM}_{n,n}}$  in ordinary monomial bases of both its domain and codomain. The coefficients of  $\text{IMM}_{n,n}$  are integers, multiplication has integral matrix entries, and differentiation has integral matrix entries: a repeated derivative acts by a product of falling factorials of nonnegative integers. Consequently this finite matrix has entries in  $\mathbb{Z}$ .

Every minor is an integer. Under the natural map  $\mathbb{Z} \rightarrow K$ , an integer is zero precisely when it was zero in  $\mathbb{Z}$ , because  $K$  has characteristic zero. The same holds over  $\mathbb{C}$ . Thus the largest order of a nonzero minor, and hence the rank, is the same over  $K$  and over  $\mathbb{C}$ . Changing from ordinary monomials to the normalized bases used in the complex moment argument does not change that complex rank. Proposition 4.1 therefore supplies its lower bound over  $K$ . Proposition 3.1 holds over every field, with the same constants. The preceding comparison proves the corollary with an absolute threshold independent of  $K$ .  $\square$ 

A direct block construction gives an upper bound of the form  $n^{\sqrt{n}+O(1)}$ . The next count includes variable leaves and permits the computed block entries to be shared.

<span id="page-18-2"></span>**Proposition 6.2.** *Let  $K$  be any field and  $n \geq 2$ . Put*

$$t = \lceil \sqrt{n} \rceil, \quad r = \left\lceil \frac{n}{t} \right\rceil.$$

*There is a syntactically homogeneous  $\Sigma\Pi\Sigma\Pi\Sigma$  circuit over  $K$  computing  $\text{IMM}_{n,n}$  whose number of gates, including leaves, is at most*

<span id="page-18-3"></span>
$$2n^3 + rn^2 + rn^{t+1} + n^{r-1} + 1 \leq n^{\sqrt{n}+4}. \quad (29)$$

<!-- page 20 -->

*Proof.* Partition the  $n$  consecutive matrix layers into  $r$  nonempty consecutive blocks, with lengths  $\ell_1, \dots, \ell_r \leq t$ . For block  $j$ , let  $Y^{(j)}$  be the product of its matrices. An entry  $Y_{a,b}^{(j)}$  is a sum of  $n^{\ell_j-1}$  monomials, one for each choice of the internal indices of that block, and each monomial has degree  $\ell_j$ .

At the bottom sum layer, use one identity sum gate for each variable, sharing it among all its uses. This requires at most  $n^3$  leaves and  $n^3$  bottom sum gates. For every block and each of its  $n^2$  entries, compute the displayed monomials by lower product gates and add them at a middle sum gate. Thus block  $j$  uses  $n^{\ell_j+1}$  lower product gates and  $n^2$  middle sum gates. When  $\ell_j = 1$ , the product and sum gates have one input; all five computational layers are still present.

Set  $a_0 = a_r = 1$ . Matrix multiplication now gives

$$\text{IMM}_{n,n} = \sum_{(a_1, \dots, a_{r-1}) \in [n]^{r-1}} \prod_{j=1}^r Y_{a_{j-1}, a_j}^{(j)}.$$

For  $r = 1$  the right-hand side means the single entry  $Y_{1,1}^{(1)}$ . Use one upper product gate for each of the  $n^{r-1}$  summands, and one output sum gate. Each block-entry gate is shared by all summands that use it. The upper products have formal degree  $\ell_1 + \dots + \ell_r = n$ , and every middle sum adds monomials of its block's degree. The bottom sums have degree one, so the whole circuit is syntactically homogeneous. Any gates that do not feed the output may be discarded.

The gate count is at most

$$2n^3 + rn^2 + \sum_{j=1}^r n^{\ell_j+1} + n^{r-1} + 1,$$

which proves the first bound in (29). For the second, note that  $r \leq t \leq n$ . If  $n \geq 3$ , then  $t \geq 2$  and the first bound is at most

$$3n^3 + n^{t+2} + n^{t-1} + 1 \leq 3n^{t+2} \leq n^{t+3} \leq n^{\sqrt{n}+4}.$$

Here  $3n^3 \leq n^{t+2}$  and  $n^{t-1} + 1 \leq n^{t+2}$  justify the middle estimate. For  $n = 2$ , the first bound is  $30 \leq 2^5$  and  $t = 2$ , giving the same conclusion.  $\square$ 

<span id="page-19-2"></span><span id="page-19-1"></span><span id="page-19-0"></span>

## References

1. [1] Manindra Agrawal and V. Vinay. Arithmetic circuits: A chasm at depth four. Technical Report TR08-062, Electronic Colloquium on Computational Complexity, 2008. URL <https://eccc.weizmann.ac.il/report/2008/062/>.
2. [2] Prashanth Amireddy, Ankit Garg, Neeraj Kayal, Chandan Saha, and Bhargav Thankey. Low-depth arithmetic circuit lower bounds via shifted partials, 2022. URL <https://arxiv.org/abs/2211.07691v1>. Version 1, 14 November 2022; full-version theorem and proof locators.
3. [3] Prashanth Amireddy, Ankit Garg, Neeraj Kayal, Chandan Saha, and Bhargav Thankey. Low-depth arithmetic circuit lower bounds: Bypassing set-multilinearization. In *50th International Colloquium on Automata, Languages, and Programming (ICALP 2023)*, volume 261 of *Leibniz International Proceedings in Informatics*, pages 12:1–12:20. Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2023. doi: 10.4230/LIPIcs.ICALP.2023.12. URL <https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ICALP.2023.12>.

<!-- page 21 -->

[4] Jules Armand, Amik Raj Behera, and Sébastien Tavenas. Lower bounds for depth-5 algebraic circuits with bounded fan-in of top product gates. Technical Report TR26-104, Electronic Colloquium on Computational Complexity, 2026. URL https://eccc.weizmann.ac.il/report/ 2026/104/. 24 June 2026. [5] V. Bargmann. Remarks on a Hilbert space of analytic functions. Proceedings of the National Academy of Sciences of the United States of America, 48(2):199–204, 1962. doi: 10.1073/pnas. 48.2.199. URL https://www.pnas.org/doi/pdf/10.1073/pnas.48.2.199. [6] Suman K. Bera and Amit Chakrabarti. A depth-five lower bound for iterated matrix multiplication. In David Zuckerman, editor, 30th Conference on Computational Complexity (CCC 2015), volume 33 of Leibniz International Proceedings in Informatics, pages 183– 197, Dagstuhl, Germany, 2015. Schloss Dagstuhl – Leibniz-Zentrum für Informatik. doi: 10.4230/LIPIcs.CCC.2015.183. URL https://drops.dagstuhl.de/entities/document/10. 4230/LIPIcs.CCC.2015.183. [7] C. S. Bhargav, Sagnik Dutta, and Nitin Saxena. Improved lower bound, and proof barrier, for constant depth algebraic circuits. In 47th International Symposium on Mathematical Foundations of Computer Science (MFCS 2022), volume 241 of Leibniz International Proceedings in Informatics, pages 18:1–18:16. Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2022. doi: 10.4230/LIPIcs.MFCS.2022.18. URL https://drops.dagstuhl.de/entities/document/10. 4230/LIPIcs.MFCS.2022.18. [8] Michael A. Forbes. Low-depth algebraic circuit lower bounds over any field. In 39th Computational Complexity Conference (CCC 2024), volume 300 of Leibniz International Proceedings in Informatics, pages 31:1–31:16. Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2024. doi: 10.4230/LIPIcs.CCC.2024.31. URL https://drops.dagstuhl.de/entities/document/ 10.4230/LIPIcs.CCC.2024.31. [9] Hervé Fournier, Nutan Limaye, Guillaume Malod, and Srikanth Srinivasan. Lower bounds for depth 4 formulas computing iterated matrix multiplication. SIAM Journal on Computing, 44 (5):1173–1201, 2015. doi: 10.1137/140990280. URL https://webusers.imj-prg.fr/~herve. fournier/publications/imm.pdf. Theorem locators refer to the linked author manuscript dated 6 June 2015. [10] Ankit Gupta, Pritish Kamath, Neeraj Kayal, and Ramprasad Saptharishi. Approaching the chasm at depth four. Journal of the ACM, 61(6):33:1–33:16, 2014. doi: 10.1145/2629541. URL https://eccc.weizmann.ac.il/report/2012/098/revision/3/download. Linked preprint: ECCC TR12-098, revision 3, 4 September 2013. [11] Neeraj Kayal. An exponential lower bound for the sum of powers of bounded degree polynomials. Technical Report TR12-081, Electronic Colloquium on Computational Complexity, 2012. URL https://eccc.weizmann.ac.il/report/2012/081/revision/1/download/. Revision 1, 7 September 2012. [12] Neeraj Kayal, Nutan Limaye, Chandan Saha, and Srikanth Srinivasan. An exponential lower bound for homogeneous depth four arithmetic formulas. Technical Report TR14-005, Electronic Colloquium on Computational Complexity, 2014. URL https://eccc.weizmann. ac.il/report/2014/005/.

<!-- page 22 -->

[13] Neeraj Kayal, Chandan Saha, and Sébastien Tavenas. On the size of homogeneous and of depth-four formulas with low individual degree. Theory of Computing, 14(16):1–46, 2018. doi: 10.4086/toc.2018.v014a016. URL https://theoryofcomputing.org/articles/v014a016/. [14] Pascal Koiran. Arithmetic circuits: The chasm at depth four gets wider. Theoretical Computer Science, 448:56–65, 2012. doi: 10.1016/j.tcs.2012.03.041. URL https://arxiv.org/abs/1006. 4700v4. Linked preprint: version 4, 23 March 2012; first posted in 2010. [15] Mrinal Kumar and Ramprasad Saptharishi. An exponential lower bound for homogeneous depth-5 circuits over finite fields. In Ryan O’Donnell, editor, 32nd Computational Complexity Conference (CCC 2017), volume 79 of Leibniz International Proceedings in Informatics (LIPIcs), pages 31:1–31:30. Schloss Dagstuhl – Leibniz-Zentrum für Informatik, 2017. doi: 10.4230/ LIPIcs.CCC.2017.31. URL https://doi.org/10.4230/LIPIcs.CCC.2017.31. [16] Mrinal Kumar and Shubhangi Saraf. On the power of homogeneous depth 4 arithmetic circuits. SIAM Journal on Computing, 46(1):336–387, 2017. doi: 10.1137/140999335. URL https://arxiv.org/abs/1404.1950v1. Theorem locators refer to arXiv:1404.1950v1, 7 April  
2014. ECCC TR14-045, revision 2, 13 January 2015. [17] Nutan Limaye, Srikanth Srinivasan, and Sébastien Tavenas. Superpolynomial lower bounds against low-depth algebraic circuits. Technical Report TR21-081, Electronic Colloquium on Computational Complexity, 2021. URL https://eccc.weizmann.ac.il/report/2021/081/ revision/1/download. Revision 1, 6 July 2021. [18] Nutan Limaye, Srikanth Srinivasan, and Sébastien Tavenas. Superpolynomial lower bounds against low-depth algebraic circuits. Journal of the ACM, 72(4):26, 2025. doi: 10.1145/3734215. URL https://doi.org/10.1145/3734215. Article 26, 35 pages. [19] Noam Nisan and Avi Wigderson. Lower bounds on arithmetic circuits via partial derivatives. In 36th Annual Symposium on Foundations of Computer Science, pages 16–25, 1995. URL https: //www.math.ias.edu/~avi/PUBLICATIONS/MYPAPERS/NW96/final.pdf. Section locators refer to the linked author journal manuscript. [20] Sébastien Tavenas. Improved bounds for reduction to depth 4 and depth 3. Information and Computation, 240:2–11, 2015. doi: 10.1016/j.ic.2014.09.004. URL https://arxiv.org/abs/ 1304.5777v2. Theorem locators refer to arXiv:1304.5777v2, 16 May 2014.
