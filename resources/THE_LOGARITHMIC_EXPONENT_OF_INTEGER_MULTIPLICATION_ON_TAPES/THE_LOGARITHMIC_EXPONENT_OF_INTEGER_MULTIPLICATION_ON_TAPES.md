<!-- Converted from THE_LOGARITHMIC_EXPONENT_OF_INTEGER_MULTIPLICATION_ON_TAPES.pdf by tools/pdf2md.py. -->

<!-- page 1 -->

## The logarithmic exponent of integer multiplication on tapes

## OpenAI

November 24, 2026

## Abstract

A single deterministic multitape Turing machine multiplies two  $n$ -bit integers exactly in  $n(1 + \log n)^{1/2+o(1)}$  time and visits  $O(n)$  tape cells. Under the variable-count Weak Exponential Time Hypothesis for 3-SAT, every deterministic multitape multiplier requires  $\Omega(n\sqrt{\log n})$  steps in the worst case at each sufficiently large length. Under this hypothesis the optimal logarithmic exponent is therefore  $1/2$ . Exact integer division and integer square root have the same upper and conditional lower bounds.

<span id="page-0-2"></span>

## 1 Introduction

The product of two n-bit integers fits in 2n bits. Reading the operands and writing a string of that length takes only linear time. How much more work does it take to determine the bits of the product? On a tape the question concerns movement as well as arithmetic. A Fourier multiplication algorithm repeatedly combines digits stored far apart, and each tape head moves only one cell at a time.

We construct one machine whose worst-case time per input bit grows at most as (1 + log n) 1/2+o(1). The program, the alphabet and the number of tapes are fixed once for all lengths. Under a hypothesis about the time needed to solve satisfiability, the square-root exponent is optimal.

<span id="page-0-0"></span>**Theorem 1.1** (One multiplier for all lengths). *There is a deterministic multitape Turing machine that computes the full product of two  $n$ -bit integers in worst-case time at most  $n(1 + \log n)^{1/2+o(1)}$ , visiting  $O(n)$  tape cells.*

The assumption for the converse is *variable-count Weak ETH*. It says that for no fixed  $0 < \delta < 1$  can a deterministic algorithm decide 3-SAT on  $v$  variables in time  $2^{O(v^{1-\delta})}$  times a polynomial in the input length [41, 52]. For example, a running time of  $2^{O(v/\log v)}$  is compatible with this hypothesis.

<span id="page-0-1"></span>**Theorem 1.2** (Multiplication lower bound). *Assume variable-count Weak ETH. For every deterministic multitape machine that multiplies exactly there are constants  $c > 0$  and  $n_0$  such that, for each  $n \geq n_0$ , some pair of  $n$ -bit operands requires at least  $c n \sqrt{\log n}$  steps.*

<!-- page 2 -->

Both theorems use a fixed finite number of one-dimensional tapes, a fixed finite alphabet, and one head per tape. Each step reads or writes at the heads and moves each head by at most one cell. The operands are nonnegative integers given in binary, high bits first, with a delimiter between them. The inputs and outputs occupy prescribed contiguous tape intervals, one bit per cell. Leading zeros are allowed, and multiplication returns the full 2n-bit product. Space counts the cells ever visited, including temporary work tapes. All logarithms are to base two.

The upper bound in Theorem 1.1 means that the *same* machine takes  $O_\epsilon(n(1 + \log n)^{1/2+\epsilon})$  time for every fixed  $\epsilon > 0$ . Whether  $O(n\sqrt{\log n})$  time is attainable remains open. Theorem 1.2 is a statement at every sufficiently large length, with constants that may depend on the machine.

## 1.1 Division, square root and transposition

Exact division with remainder and the floor of the square root each have a single linear-space algorithm with the time bound of Theorem 1.1. Newton iteration reduces both tasks to products at a sequence of increasing precisions. There are also linear-time reductions in the reverse direction on exact binary inputs. One division, or three integer square roots, suffices to recover a product after padding the operands. The padding can hit every large target length. Thus under Weak ETH even computing the quotient alone or the floor square root requires  $\Omega(n\sqrt{\log n})$  worst-case time at every sufficiently large  $n$  (Corollaries 6.1 and 6.2).

Matrix transposition connects the two halves of the proof. Store a square array on a tape one row after another. A scan sees the entries in each row consecutively, while consecutive entries of a column are a whole row apart. Transposing the array writes out those columns consecutively. The multiplier uses fast changes of order of this kind to bring together the digits of its short Fourier transforms. Conversely, Harvey and van der Hoeven showed how to transpose a binary matrix using integer multiplication [29].

For a matrix of side  $N$ , let  $n = N^2$  denote its bit count. The reduction and Theorem 1.1 give a transposition algorithm with time at most  $n(1 + \log n)^{1/2+o(1)}$ . Our conditional lower bound for this task holds even on a subset of the inputs. For each fixed  $0 \leq \rho < 1 - 1/\sqrt{2}$ , a machine that returns the correct transpose by a common deadline on at least a  $2^{-\rho n}$  fraction of the matrices needs a deadline of  $\Omega(n\sqrt{\log n})$ , at every sufficiently large side length (Theorem 8.4).

## 1.2 Earlier bounds

Karatsuba and Ofman reduced a product to three products of half the length. Toom and Cook split the inputs into more pieces and used evaluation and interpolation to recover their product [17, 35, 57]. The nearly linear algorithms treat multiplication as convolution. Schönhage and Strassen obtained  $O(n \log n \log \log n)$  tape time using Fourier transforms over residue rings [51]. Fürer reduced the factor above  $n \log n$  to  $2^{O(\log^* n)}$  [24]. Modular arithmetic and short lattice vectors gave further constructions [21, 27, 30]. Harvey and van der Hoeven reached  $O(n \log n)$  on a multitape machine using Gaussian resampling to obtain multidimensional Fourier transforms of power-of-two side lengths [28].

An earlier fixed-tape algorithm combines resampling with a finite network that shares butterfly operations and address rearrangements. It gives worst-case time  $O(n(1 + \log n)^{1-2^{-182}})$  [45, Theorem 1]. Subsequent optimizations of the finite schedules give larger numerical

<!-- page 3 -->

savings under explicit assumptions on the cost of their component operations [15]. Our implementation uses the original stream algorithms and address changes. For the main convolution we use short cyclic factors and apply the Fourier operations to many occupied rows at once. The companion Fourier paper determines the exponent 1/2 for exact binary linear circuits, even when one circuit mixes the inputs of independent transforms [47, Theorem 1.1]. It also describes earlier savings in operation counts [3, 36, 43, 44, 56]. To obtain a tape algorithm we must move the rows into position, compute the coefficients to sufficient precision, and recover every product digit exactly.

For online multiplication, which must emit digits as the input arrives, Paterson, Fischer and Meyer obtained an  $\Omega(n \log n)$  bound even on mean time, building on the overlap argument of Cook and Aanderaa [18, 50]. For moving data, Stoß proved an  $\Omega(N^2 \log N)$  lower bound for transposing an  $N \times N$  bit matrix in a model that transports its entries intact [53]. An ordinary tape machine may read both operands before writing the product and may encode several input bits together before moving them.

Network coding gives a different route to lower bounds. Adler, Harvey, Jain, Kleinberg and Lehman connected the undirected multiple-unicast conjecture to matrix transposition [1]. Assuming that conjecture, Afshani, Freksen, Kamma and Larsen proved an  $\Omega(n \log n)$  multiplication lower bound for Boolean circuits with bounded fan-in and fan-out [2]. Two independent constructions exhibit undirected networks where coding exceeds the capacity of fractional routing [11, 58]. Our lower bound allows arbitrary local coding and charges for communicating the resulting bits. It assumes variable-count Weak ETH, which is equivalent to the Stearns–Hunt hypothesis for CNF satisfiability [41, Theorem 2.4]. Subexponential algorithms for 3-SAT [16, 46] refute the original Exponential Time Hypothesis [33] and are compatible with this weaker assumption.

## 1.3 How the algorithm saves tape scans

To multiply the integers, regard their blocks of binary digits as coefficients of polynomials. Choose the convolution length large enough that cyclic convolution gives the ordinary coefficient product. Once the coefficients are known, a scan propagates the carries. The work in between is to compute Fourier transforms and place the digits needed together at each stage. A bound on the number of linear gates in a Fourier circuit does not charge for moving their inputs across a tape or for representing a complex scalar to the required precision. The algorithm in Part I accounts for both costs.

Sharing the movement. On a power-of-two square array, transposing amounts to exchanging the row and column fields of the binary address. Divide each field into m chunks. Swapping the corresponding chunks in turn gives the desired permutation, but applying each swap separately entails a new pass over the array. We instead apply combinations of these swaps to many independent streams. Each swap has eigenvalues +1 and −1. In a basis that diagonalizes all the swaps, their product takes its sign from the parity of the number of minus signs.

The Fourier companion paper gives a way to compute this parity in bulk [47, Section 4]. Different sign shifts on the streams give a binomial distribution of counts at each frequency. On the central interval the parity sign is exactly a polynomial of degree  $O(\sqrt{m \log m})$  in the shifted queries. The exceptional streams depend on the frequency. A small set of linear combinations carries enough information into the common basis to recover the errors there,

<!-- page 4 -->

and further applications of the polynomial correct the full batch. This gives about  $\sqrt{m \log m}$  stages, each linear in all  $m$  swaps.

The tape algorithm must perform such a stage without paying for m separate rearrangements. It groups transfers between streams into rectangles of source and destination labels. A change of address layout at a rectangle endpoint can be used for every query there. In the new layout the shifts needed for each query are controlled by fields that a tape scan reads earlier. These shifts cost linear time. The number of smaller interchanges per stream in a stage grows more slowly than any prescribed positive power of m for a suitable choice of the finite construction. This is the saving required for the recursion in Theorem 2.1. Section 3 uses interchange to implement bitwise addition modulo two on selected address positions and to put records back in order after each transform.

Sharing the arithmetic. The construction uses many short, pairwise coprime cyclic factors. Their product is large enough to hold the digit convolution, and their padded ranges still fit in an array of linear bit volume. The Chinese remainder theorem converts the cyclic convolution to a convolution on this product. Padding each factor afresh for its Fourier transform could multiply the space requirements across all the factors. Instead, a short transform borrows occupied coordinates and restores their contents. This lets the short transforms use the same sequence of diagonal phases, address permutations and normalized Walsh transforms (Lemma 5.2).

The one-bit Walsh transform combines two values by taking their normalized sum and difference. On selected address bits it factors into transforms on smaller sets of bits, with the unselected bits indexing many independent copies. Lemma 4.1 shows how to gather those copies, share the work and return every record to its specified place on the tape. Our use of the normalized binary algorithm of the Fourier paper keeps intermediate errors under control [47, Proposition 5.2]. With  $O(\log n)$  bits per numerical record the total error in the convolution coefficients is less than one half. Rounding therefore recovers the exact coefficients before the carry scan. These steps give a multiplier for every fixed exponent greater than  $1/2$  (Theorem 5.1).

One machine. Choosing a new finite construction for each exponent gives a family of algorithms. Theorem 1.1 requires a single program with one linear bound on visited space. The finite constructions can be generated effectively, and each candidate can test its layout and precision conditions before use. To accommodate a candidate with a large space constant, the machine tries it on smaller chunks of the operands and assembles the product from the results. It runs the candidates with increasing time allowances on a fixed number of tapes, abandoning attempts that would cross fixed linear space limits. Every completed attempt gives the correct product. For each fixed exponent a suitable candidate eventually fits within the limits and incurs only a constant scheduling overhead (Section 6).

## 1.4 Why a fast transposer would contradict Weak ETH

To prove the lower bound in Part II, we record how the heads move in a tape run. For a binary N × N matrix, split time into epochs of N steps and each tape into blocks of N cells. Given the block containing a head at the start of an epoch, the head can visit only that block and its two neighbors. Fix the sequence of starting blocks for all heads. Each epoch is

<!-- page 5 -->

now a vertex of a network. An edge passes the contents of a tape block to the next epoch that can touch it, and neighboring epochs exchange the control state and head positions. A time bound  $T$  gives  $O(N + T/N)$  vertices. Even though the heads move in response to their data, there are only  $2^{O(1+T/N)}$  such coarse traces. Some trace is shared by enough successful inputs for the partial transposition bound to apply.

That bound prices the wires of the network using the tensor geometry of the companion papers [48, 49]. A wire carrying  $q$  bits between two sites costs  $q$  times their distance. Whatever is computed locally, independent bits delivered at prescribed pairs of sites cannot have greater total price than the wires supplying them. Weak ETH enters when choosing the sites. Uniform expansion for these distances would give a power saving in the variable exponent of a 3-SAT algorithm (Theorem 7.1). In the absence of expansion we find a placement with short network edges but with typical row and column terminals about one unit apart.

Every correctly transposed bit must appear at its row terminal and at its column terminal. If the trace succeeds on at least  $2^{-\rho n}$  of the arrays, for  $n = N^2$ , the successful arrays contain at least  $(1 - \rho)n$  bits of joint entropy. Over repeated copies this yields independent wires at the corresponding rates. An auxiliary vertex choosing the rows can supply them for at most  $n/\sqrt{2} + o(n)$  at our placement. For  $\rho < 1 - 1/\sqrt{2}$  a positive fraction of the demand is still unpaid. This forces the network to have  $\Omega(N\sqrt{\log N})$  vertices (Theorem 8.1), and hence forces the claimed transposition time.

Finally, given a multiplier at any operand length  $m$ , the reduction of Harvey and van der Hoeven transposes a matrix of side  $\lfloor \sqrt{m} \rfloor$  using a constant number of multiplications at that very length and  $O(m(1 + \log \log(2m)))$  other steps. This extra cost is smaller than the transposition lower bound. The argument therefore bounds multiplication at every sufficiently large  $m$ , without a monotonicity assumption on its running time [29, full version, Corollaries 6.2 and 6.3].

## Contents

| 1         | Introduction . . . . .                              | 1         |
|-----------|-----------------------------------------------------|-----------|
| <b>I</b>  | <b>The multiplication algorithm</b>                 | <b>6</b>  |
| 2         | Interchanging address fields on tapes . . . . .     | 6         |
| 3         | Permuting binary addresses on tapes . . . . .       | 13        |
| 4         | Normalized Walsh layers on tapes . . . . .          | 16        |
| 5         | Integer multiplication on fixed tapes . . . . .     | 20        |
| 6         | One machine for all exponents . . . . .             | 27        |
| <b>II</b> | <b>The conditional lower bound</b>                  | <b>32</b> |
| 7         | Why Weak ETH rules out spectral expansion . . . . . | 32        |
| 8         | The cost of partial transposition . . . . .         | 34        |
|           | References . . . . .                                | 40        |

<!-- page 6 -->

<span id="page-5-0"></span>

## Part I

## The multiplication algorithm

<span id="page-5-2"></span>

## 2 Interchanging address fields on tapes

A square matrix stored row by row becomes its transpose when the row and column fields of its address exchange places. Multiplication will need the same operation on selected fields of a much longer address. For example, the entry at  $(i, x, g, y, t)$  must be written at  $(i, y, g, x, t)$ . The blocks indexed by  $i$ , the intervening index  $g$ , and the records indexed by  $t$  can all be arbitrarily large. Their total volume affects the time linearly. It is the width of  $x$  and  $y$  that determines the overhead per symbol.

Write  $[d] = \{0, \dots, d - 1\}$  and store arrays in lexicographic order, most significant index first. The address is the position of a symbol in a stream. The machine never needs a separate address record for each symbol.

<span id="page-5-1"></span>Theorem 2.1 (Interchange on fixed tapes). For each $\alpha > 1/2$ there is a deterministic multitape Turing machine with a fixed finite alphabet and a fixed number of one-dimensional tapes with the following property. Given positive integers $P, G, B, u$ in canonical binary and a bit array in lexicographic order on

$$[P] \times [2^u] \times [G] \times [2^u] \times [B],$$

it writes the array obtained by interchanging the second and fourth indices. If $V = PGB\,2^{2u}$, it uses $O_\alpha(V u^\alpha)$ transitions and visits $O_\alpha(V)$ tape cells. In each transition each tape head moves by at most one cell. The same bounds hold for a stream over any fixed finite alphabet, with constants also depending on that alphabet.

For  $P = G = B = 1$ , Theorem 2.1 transposes a binary matrix of side  $2^u$ . A digit-by-digit implementation of the swap makes a separate linear-volume pass for each of the  $u$  pairs of digits. Our algorithm shares a smaller collection of passes among many pairs. We prove the result for  $1/2 < \alpha < 1$ , which implies all larger exponents as well.

## 2.1 Tape operations and the target for one recursive step

The recursion uses a prime radix $b$ chosen below. A field of $f$ consecutive digits takes values in $\mathbb{Z}/b^f\mathbb{Z}$. A call interchanges two such fields in a single stream, leaving all other coordinates fixed. At each level we charge separately for calls and for operations that take linear time in the stream volume.

Copying aligned streams, combining their entries by a fixed finite table, and splitting and merging streams at a fixed digit all take linear time. More generally, an invertible lower triangular rational change on a fixed number of fields, read in physical order, costs a linear number of tape steps. Apply the changes in descending order of the target field, so each controlling field still has its original value. A diagonal scaling acts on one field and each off-diagonal term shifts it by a multiple of an earlier field. These operations include preparation of the shifts in the presence of arbitrary intervening and trailing indices [45, Lemmas 3 and 4].

For instance, a fixed value of the controlling field precedes a run of at least  $b^f$  entries containing the shifted field. This run pays for reading the control and computing the wrap

<!-- page 7 -->

point. Rotating contiguous blocks implements the shift. Multiplication by a fixed positive integer that is a unit modulo  $b$  has a bounded number of increasing pieces, and a finite residue counter enumerates the outputs. Reversing the construction gives inverse scaling. For nested scans a binary counter on a separate tape tracks each range. Ripple carries, resets, and head returns cost linear time over each complete scan [45, Section 2]. For a general invertible rational change on  $d$  fields, factor its matrix as  $L_1\Pi L_2$  with lower triangular  $L_1, L_2$  and a field permutation  $\Pi$ . This requires at most  $d - 1$  calls in addition to the linear work [45, Lemma 9]. For this factorization see also [26]. We choose  $b$  after all the rational matrices and factorizations, avoiding their denominators and the numerators of their required units. They then specialize to every modulus  $b^f$ .

At a recursive step the two chunks each contain  $m$  main fields of width  $f$ . Let  $Q_j$  exchange the  $j$ th pair. Their product interchanges all main fields. On a fixed batch of independent streams, the prediction and exact repair of [47, Theorem 4.1] reduces this product to  $O(\sqrt{m\log(2m)})$  stages, together with conversions on a small fraction of the streams. Each stage combines the identity and the individual swaps linearly. Executing its  $m$  swaps separately would use up the saving in the number of stages.

To implement one stage, assign a label to each batch. For the jth swap each source and destination label will have its own way of expressing its physical tape address in a common coordinate system. Sending a stream to its own label in those coordinates performs the swap. We implement the identity on labels as the difference of two maps. The first mixes the labels through a matrix of small rank. The second cancels the unwanted off-diagonal transfers, whose support is partitioned into rectangles. In a rectangle every source sends to every destination, so we can add the sources together before making any copies. The cancellation is valid only if both contributions refer to the same logical address.

Two quantities therefore matter for the choice of labels. The rank *fraction* controls how many streams enter the full coordinate changes for individual swaps. The number of rectangles incident to one label and the dimension of an address change control the work shared by all swaps. For every  $\eta > 0$  we can arrange that the fraction is  $O(1/m)$  and that the latter two quantities are  $O(m^\eta)$  each. The calls per stream in one stage will then be  $O(m^{2\eta})$ . Even a very large number of labels costs only a fixed factor in the scans, since the labels are chosen before the recursion starts. This use of different fields for label transfers and address changes builds on [45]. For the index-coding interpretation see [6, 38], and for the intersection constructions underlying the two-field method see [4, 22, 39] and [45, Section 1.6].

## 2.2 A family of labels

Choose an odd prime  $p$  and a power of two  $q$ . Here  $p$  is the characteristic of the data. The address maps will be built over  $\mathbb{Q}$ . Set  $h = 2p - 1$  and let  $\mathcal{U} = [q]^h$ , of size  $n_0 = q^h$ . Call two elements of  $\mathcal{U}$  far if their Hamming distance is  $p$ . A label is an element of  $\mathcal{V} = \mathcal{U}^h$ , of size  $N = n_0^h$ . For  $v, w \in \mathcal{V}$  let  $k(v, w)$  be the number of coordinates in which the two inner words are far. Define the symmetric matrix  $P_*$  on  $\mathcal{V}$  by assigning a one to each diagonal entry and to each pair differing in exactly  $p$  coordinates with far inner words in all  $p$ . Give the other entries value zero.

<span id="page-6-0"></span>**Lemma 2.2.** *The rank  $r_*$  of  $P_*$  over  $\mathbb{F}_p$  satisfies  $r_*/N = O_p(q^{-p^2})$ . Its off-diagonal support is a disjoint union of directed rectangles. Each label belongs to at most*

$$\lambda = O_p(q^p(1 + \log q)^{p^2})$$

<!-- page 8 -->

*rectangles on either side. On each rectangle  $k(v, w) = p$  across the two sides, and  $k(v, w) = 0$  within either side.*

*Proof.* For inner words at distance  $d$ , the matrix  $P_0$  of equal or far pairs has entry  $1 - d^{p-1}$  in  $\mathbb{F}_p$ . Write  $d$  as the sum of coordinate inequality indicators and expand. Each resulting term depends on at most  $p - 1$  coordinates. It factors as a tensor product of matrices of rank at most  $q$  on those coordinates and all-ones matrices on the others. There are  $O_p(1)$  terms, so  $\text{rank}(P_0)/n_0 = O_p(q^{-p})$ . Writing  $e$  for the outer distance,  $P_*$  is the entrywise product of  $P_0^{\otimes h}$  and the matrix with entry  $1 - e^{p-1}$ . Expand the latter in outer coordinate indicators. In each term at least  $h - (p - 1) = p$  coordinates retain  $P_0$ , and each other coordinate has rank at most  $n_0$ . The tensor product rank bound and summation over  $O_p(1)$  terms give the claimed estimate.

For an ordered far pair of inner words, specify the  $p$  differing positions and the common letters elsewhere. At the first differing position fix both letters. At each other differing position partition ordered pairs of distinct letters into rectangles using the first bit at which their binary strings differ. A rectangle specifies the common prefix and the orientation of the two next bits. Each letter belongs to at most  $\log_2 q$  such rectangles on a specified side. This gives a disjoint inner decomposition with  $O_p(q(1 + \log q)^{p-1})$  incidences per word on either side. Words on one side can vary in only  $p - 1$  positions, so no two are far. For the outer pairs specify the  $p$  differing coordinates, fix the common inner words elsewhere, and take a product of these inner rectangles on the differing coordinates. This proves the incidence bound and both assertions about  $k$ .  $\square$ 

The scalar transfers will take place over  $\mathbb{F}_p$ . The same labels must also describe coordinate changes which can be prepared on tapes. For this purpose we use a rational vector space in which two labels on the same side of a rectangle have the same pairwise Gram block, while going to the other side exchanges the two coordinates.

On the rational vector space with two generators per label take the symmetric bilinear form whose  $(v, w)$  block is

<span id="page-7-0"></span>
$$\left(1 - \frac{k(v, w)}{p}\right) I_2 + \frac{k(v, w)}{p} \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. \quad (2.1)$$

Let  $\mathcal{D}$  be the quotient by its radical and denote the two resulting vectors by  $x_v, y_v$ . Its dimension  $D$  satisfies  $2 \leq D = O_p(n_0)$ . Indeed, each summand of  $k$  factors through the  $n_0$  inner words of one coordinate, and the constant matrix on labels has rank one. Each  $(x_v, y_v)$  is an orthonormal pair for the induced form. Put  $a = D - 2$  and  $\mathcal{D}_v = \langle x_v, y_v \rangle^\perp$ .

The parameter  $D$  measures the cost of a general change of layout. The two levels of the label construction brought the rank fraction down to  $O_p(q^{-p^2})$  while keeping  $D$  proportional to the number of *inner* words. These rational address changes specialize modulo  $b^f$ . The prime  $p$  continues to govern only the scalar data.

### 2.3 A shared application of a sum of swaps

Write the  $m$  pairs of main fields in physical order as  $H_1, \dots, H_m, N_1, \dots, N_m$ , and place  $a = D - 2$  reserved fields before and  $a$  after them. Every field has width  $f$  and ranges over all  $b^f$  values. The reserves index occupied data, so the algorithm must restore these fields. Unmentioned spectator indices keep their places. At each label there are  $R$  independent

<!-- page 9 -->

rows, each a stream over a fixed finite commutative  $\mathbb{F}_p$ -algebra. For  $Q_j$  the exchange of  $H_j$  and  $N_j$ , one stage acts by

<span id="page-8-2"></span>
$$A_0 + \sum_{j=1}^m A_j Q_j, \quad (2.2)$$

where the  $A_j$  are fixed  $R \times R$  scalar matrices independent of the label. The number of calls per input stream, averaged over all  $RN$  inputs, is at most

<span id="page-8-1"></span>
$$O\left(D(1+\lambda) \left(1 + \frac{mr_*}{N}\right)\right). \quad (2.3)$$

All other work costs linear time in the input volume, with a constant allowed to depend on the finite stage.

To prove this, choose a basis of  $\mathcal{D}_v$  once for each  $v$ . For query  $j$  the source address map  $S_{v,j}$  uses this basis for the early reserved fields and  $x_v, y_v$  for  $H_j, N_j$ . These  $D$  columns express the corresponding part of the address in  $\mathcal{D}$ . The late reserved fields and all spectators retain their values. The destination map  $T_{v,j}$  uses the same basis of  $\mathcal{D}_v$  and the reversed columns  $y_v, x_v$ . To specify the action of a scalar matrix  $M$  on labels, write  $X_v$  for the function giving the vector of  $R$  input symbols at each address of source  $v$ . For an address bijection  $U$  write  $(U_*X)(d) = X(U^{-1}d)$ . Map all source addresses into common coordinates  $z$ , apply the scalar transfers there, then use the inverse destination maps to return to physical addresses. With transfer matrix  $M$  on labels this gives the source-to-destination block  $M_{wv}(T_{w,j}^{-1}S_{v,j})_*$ .

At a fixed common address the output is consequently

<span id="page-8-0"></span>
$$Y_w(T_{w,j}^{-1} z) = \sum_v M_{wv} X_v(S_{v,j}^{-1} z). \quad (2.4)$$

For  $M = I$  only label  $w$  contributes to itself, and  $T_{w,j}^{-1}S_{w,j} = Q_j$ . Equation (2.4) is linear in  $M$ . Thus we can use the identity

$$I = P_* - \sum_{(L,K)} \mathbf{1}_K \mathbf{1}_L^{\top},$$

where $(L, K)$ ranges over the disjoint directed rectangles of Lemma 2.2, with sources in $L$ and destinations in $K$. The two terms may process addresses in different physical orders. At every addition or cancellation they must identify the same $z$.

Preparing one layout for all queries at an endpoint. A rectangle may choose its own physical order for the common addresses. We will change basis on the reserves once at each of its endpoints. After that preparation every query can reach the common layout using only shifts controlled by earlier fields.

Fix a rectangle of Lemma 2.2 and list its sources with orientation  $(x_v, y_v)$  and its destinations with orientation  $(y_w, x_w)$ . Write the resulting pairs as  $(u_i, z_i)$ . By (2.1) every mutual oriented Gram block is  $I_2$ . Choose a reference pair  $(u_0, z_0)$  and set

$$E = \text{span}\{u_i - u_0, z_i - z_0 : i\}, \quad U = E \oplus \langle u_0, z_0 \rangle.$$

Here $E$ lies in the orthogonal complement of every oriented pair. Thus the indicated sum is direct and $U$ is the span of all oriented vectors. Choose a complement $C$ to $U$ in $\mathcal{D}$ and fix bases of $C$ and $E$.

<!-- page 10 -->

At endpoint  $i$ , lift each chosen basis vector of  $C$  to the orthogonal complement of  $(u_i, z_i)$  by subtracting its projection onto this pair. The lifts together with the basis of  $E$  form a basis of that complement. Change the early reserved fields to coordinates in this basis. Exchange the  $E$  coordinates with a prescribed equal number of late spare fields. This change of address on the  $2a$  reserved fields costs  $O(D)$  calls and is independent of  $j$ . The early positions now include the lifted  $C$  coordinates, and the late positions include the  $E$  coordinates. For every  $j$  the remaining change to a common rectangle layout is lower triangular. In fact each lift differs from its chosen  $C$  vector by an element of  $U$ , and  $u_i - u_0, z_i - z_0$  lie in  $E$ . In physical order the common layout therefore has  $C$  coordinates early, the  $u_0, z_0$  coordinates at  $H_j, N_j$ , and  $E$  coordinates late. All displaced spare coordinates have the same positions at every endpoint. The forward lower triangular change at sources and the inverse at destinations both cost linear time. Figure 1 displays the blocks of this change in physical order.

<span id="page-9-0"></span>

| Once per endpoint                                            | For each query j                                                        |                   |   |
|--------------------------------------------------------------|-------------------------------------------------------------------------|-------------------|---|
| Put the early reserve in a basis of lifted C                 |                                                                         | lifts of C ui, zi | E |
| vectors and E vectors.                                       | C                                                                       | I 0               | 0 |
|                                                              | u0, z0                                                                  | I                 | 0 |
| Move E to the late reserve by exchanging equal-width fields. | E Early reserve, main pair, late reserve in physical order on both axes | ∗                 | I |

Figure 1. The address change at one endpoint of a directed rectangle. The left-hand preparation is shared by all queries. On the right, columns are the prepared endpoint coordinates, and rows are their coordinates in the common rectangle layout. Each possible off-diagonal block (∗) adds a contribution from an earlier field to a later one, so the remaining change and its inverse require only linear-time tape scans. Unshown fields retain their positions during this per-query change.

**Delivery by rectangles.** Write a directed rectangle as  $(L, K)$ , with sources  $L$  and destinations  $K$ . To implement  $M = I$ , evaluate (2.4) on  $P_*$  and subtract its value on each off-diagonal rectangle. For a given rectangle the quantity to send to every  $w \in K$  at a common address  $z$  is the same vector

$$X_{L,j}(z) = \sum_{v \in L} X_v(S_{v,j}^{-1} z).$$

Prepare the endpoint changes on the reserved fields once for every incidence, using copies at the sources. For each  $j$  the lower triangular operations then put the summands of  $X_{L,j}$  in the same physical order. Add them in a scan, retain a copy of their sum, and send its negative to the destinations of the rectangle. Apply  $A_j$  pointwise, and at each destination accumulate the resulting terms over  $j$  after the inverse lower triangular operations. Undo the change on the reserved fields only after this accumulation.

**Delivery at low rank.** For the  $P_*$  contribution choose  $r_*$  independent rows  $I$  and  $r_*$  independent columns  $J$ . Over  $\mathbb{F}_p$  we have

$$P_* = (P_*)_{:J} ((P_*)_{IJ})^{-1} (P_*)_{I:}.$$

<!-- page 11 -->

This factorization uses only  $r_*$  intermediate vectors at each common address. Gathering them directly in one fixed address order would require reordering all the source streams for each  $j$  before the first matrix could act. Instead, for basis row  $i \in I$  the vector required by  $(P_*)_I$ : at  $z$  is

$$X_i(S_{i,j}^{-1}z) + \sum_{(L,K): i \in K} X_{L,j}(z).$$

The singleton uses the source layout at  $i$ . Every other term is a rectangle sum already produced in its rectangle layout. Disjointness of the rectangles accounts for each source in the row support exactly once. There are at most  $1 + \lambda$  terms, irrespective of the number of sources in the support. Convert these terms to one fixed layout for  $z$ , then add. Each conversion acts on the early and late fields and  $H_j, N_j$ , hence costs  $O(D)$  calls per internal row. In the fixed layout apply  $((P_*)_{IJ})^{-1}$  and  $A_j$  pointwise.

The support of each column in  $J$  has the same decomposition on the destination side. Convert the corresponding intermediate vector to its singleton layout and to each incident rectangle layout, then distribute it by the destination lower triangular operations. These rectangle contributions enter the same destination sums before the endpoint changes are undone. Finally add together all destined rectangle contributions and direct singleton contributions at each destination in its ordinary layout (along with the  $A_0$  term).

Thus the changes on reserved fields cost  $O(RND(1+\lambda))$  calls for the entire stage. For each  $j$  the  $r_*$  basis rows and  $r_*$  basis columns use at most  $2Rr_*(1+\lambda)$  single-stream conversions. They cost  $O(mRr_*D(1+\lambda))$  calls in total, proving (2.3). The row matrices are fixed. Their applications use a finite number of tapes and table entries.

The first term in the call count prepares the endpoints once for all  $m$  queries. The second is the only term that pays a fresh coordinate change for each query. It does so on the  $r_*$  intermediate streams at each internal row index. Since  $mr_*/N$  stays bounded, these two costs are of the same order after averaging over input streams.

<span id="page-10-0"></span>

## 2.4 Spectral conversion and the choice of constants

Over odd characteristic the swaps  $Q_j$  have a common spectral coordinate system. On each two-element orbit of  $Q_j$  place the sum at the address with  $H_j < N_j$  and the difference (smaller address minus larger address) at the address with  $H_j > N_j$ . Leave equal pairs as they are. Apply these changes independently over all  $j$ . Each conversion in either direction requires one copied interchange per pair and pointwise operations, using  $1/2$  in the inverse. The sum and difference coordinates have eigenvalues 1 and  $-1$ , respectively. Since each positive-width field has at least two values, one may take a two-element orbit in every pair and independently choose its sum or difference. Thus all  $2^m$  sign patterns occur. To generate the comparisons in linear time, fix a prefix ending immediately before  $N_j$ . Its  $H_j$  is known, and its  $N_j$ -and-suffix fibre splits into three consecutive runs. If the suffix range is  $S$ , computing the run lengths takes  $\text{poly}(1 + f + \log S)$  steps per prefix, absorbed by the  $b^f S$  positions in the fibre. The elementary-streams lemma provides the nested scans and amortized counters. An arbitrarily long prefix index needs only to be advanced, while its controlled field  $H_j$  uses  $O(f)$  digits.

To compute the whole product Q j Qj , use the simultaneous repair program of [47, Theorem 4.1 and Corollary 4.5]. It specifies the batch width R and a fixed finite scalar extension over Fp, whose elements serve as the data alphabet throughout the recursion. At each common frequency a swap has eigenvalue +1 or −1. The program predicts the product of these signs on most of the batch and recovers the exceptional rows by interpolation. Its

<!-- page 12 -->

table needs only the sign pattern, which the scans just described generate. The result on every one of the R independent input streams is exact.

The program uses  $O(\sqrt{m \log m})$  stages of (2.2), pointwise operations, and at most  $4s$  full row conversions at each label, where  $s \leq R/(2m^3)$ . Each full conversion uses  $m$  calls. The correction thus costs at most  $4ms/R$  calls per input stream. The time spent in the stages is controlled by (2.3).  $\square$ 

Choose  $1/2 < \gamma < \alpha$ . Take  $q$  to be the smallest power of two at least  $m^{1/p^2}$ . Then  $mr_*/N = O_p(1)$ ,  $D = O_p(m^{(2p-1)/p^2})$ , and

$$D(1 + \lambda) \leq m^{(3p-1)/p^2 + o_p(1)} \qquad (m \longrightarrow \infty).$$

Choose  $p$  sufficiently large that  $1/2 + (3p - 1)/p^2 < \gamma$ . For sufficiently large fixed  $m$ , the complete computation of the main swaps on  $W = RN$  independent streams uses at most  $Wm^\gamma$  calls. This follows by multiplying (2.3) by the number of stages and adding  $4ms/R$  per stream for repair. Also choose  $m$  so that

<span id="page-11-0"></span>
$$2m^{\gamma} + 2a < m^{\alpha}. \quad (2.5)$$

All matrices, bases, row widths, and endpoint instructions have now been fixed. Choose a compatible radix prime $b > W$, with $W > 2$. All linear operations on data, including scalar extension arithmetic, are fixed finite tables. Recursive calls move symbols of this very same alphabet, regardless of the depth of recursion.

## 2.5 Running the recursion

*Proof of Theorem 2.1.* First consider two width- $e$  fields in radix  $b$ , with arbitrary spectator ranges. Set  $f = \lfloor (e - 1) / (m + 2a) \rfloor$ . If  $f = 0$  the width is bounded, and individual digit moves cost linear time. For  $f \geq 1$ , partition each width- $e$  field, from the front, into one digit,  $a$  fields of width  $f$ , the  $m$  main fields of width  $f$ , another  $a$  fields of width  $f$ , and a remainder of fewer than  $m + 2a$  digits. The first group of  $a$  fields in the earlier chunk supplies the early reserve. The second group of  $a$  fields in the later chunk supplies the late reserve.

Split on the first digit of the earlier chunk. Group its  $b$  values into batches of  $W$ , padding the last batch, and retain the batch number as a spectator. The result consists of  $W$  aligned streams, each of volume  $V'\lceil b/W\rceil/b \leq 2V'/W$ , where  $V'$  is the volume at this recursion node. Splitting, padding, and subsequent merging cost  $O_\alpha(V')$  independently of the prefix range. Run the finite main-swap computation, implementing each call by this same general interchange algorithm on a single stream. The complete operation applies the main swaps to each row separately and preserves every other address, including both occupied reserves. Discard the padding and merge. It remains to interchange  $2a$  corresponding pairs of width- $f$  fields and boundedly many pairs of individual digits. Perform the former recursively on the full stream and the latter directly.

Let $T(e)$ bound time per symbol of the input stream, uniformly over the three spectator ranges. The construction gives

$$T(e) \leq C_\alpha + (2m^\gamma + 2a)T(f).$$

Indeed the main computation makes at most  $Wm^\gamma$  calls on streams of relative volume at most  $2/W$ . The other  $2a$  calls each have relative volume one. Since  $f \leq e/m$ , (2.5) and induction give  $T(e) = O_\alpha(e^\alpha)$ .

<!-- page 13 -->

For the tape implementation use the depth-first parking schedule of [45, Proposition 11]. A main call parks the node's other live streams on stack tapes at their current ends. Returning to the node restores them from those ends. Clearing work areas, moving heads, and copying parked streams cost  $O_\alpha(V')$  at the node, including all its finitely many descents. The child descriptor collapses the spectator ranges to the prefix, gap, and suffix of its two fields. Its calculation and the local control stack use polynomial time in  $1 + \log V'$ , absorbed by  $O_\alpha(V')$ . Space at an active node is  $O_\alpha(V')$ . A main descent shrinks volume by a factor at most  $2/W < 1$ . During each of the  $2a$  full-volume descents the main streams have already been merged and their workspace cleared. Pass the active stream to the child and park only a descriptor and return instruction. Consequently the parked arrays sum geometrically along any path. The depth is  $O(1 + \log(e + 1))$  and the parked descriptors have total size  $O_\alpha((1 + \log(e + 1))(1 + \log V'))$  at a root of volume  $V'$ , which is  $O_\alpha(V')$ . Work tapes and their stack areas are reused, so these bounds also count visited cells.

Finally, for binary chunks take the least  $e$  with  $b^e \geq 2^u$ . Pad each of the two numerical ranges from  $2^u$  to  $b^e$  by lexicographic scans as in [45, Lemma 12]. The volume increases by a factor less than  $b^2$ , and the full swap preserves the set of genuine addresses. Scanning out those addresses returns the required stream. This costs linear additional time and space, and  $e = O(u)$ . Bits are represented by the distinct elements 0, 1 of the data algebra. A fixed larger input alphabet can be encoded in a fixed number of bit streams. This proves the theorem.  $\square$ 

<span id="page-12-0"></span>

## 3 Permuting binary addresses on tapes

Consider a stream of records with two binary address fields  $X, Y$ . One step of the Walsh algorithm sends the record at  $(X, Y)$  to  $(X, Y \oplus X)$ , where  $\oplus$  denotes bitwise addition modulo two. For three-bit fields, for instance, the record at  $(101, 011)$  goes to  $(101, 110)$ . Rotating  $Y$  by five modulo eight gives 000 in the target field because of the carry. Separately flipping every bit of  $Y$  would require a scan for each bit. We group bit flips into a small number of shifts and repair the records on which a carry crosses between groups. This gives a cost governed by the width of the two fields, which decreases at each level of the Walsh recursion.

Later, the conversion to Chinese remainder coordinates permutes small blocks of address bits according to other bits of the address. In that application the available budget depends on the width of the whole address. We derive both bounds from Theorem 2.1 and the bit packing of [45, Section 5.2].

Fix  $1/2 < \rho < 1$ . A stream of  $M$  records, each of  $R$  bits, has bit volume  $V = MR$ . Let  $k \geq 2$  bound the address width up to a constant factor, and assume  $R = \Theta(k)$  with fixed constants. Scanning the address counters once per record thus costs  $O(V)$ . All shapes have complete ranges in the binary fields on which we operate. A leading row range can have arbitrary positive integer length, and the spectator ranges between active fields may be combined. An address permutation moves whole records and requires no information about their contents.

The elementary stream operations of [45, Lemma 3] move a single address bit to any position, or permute the four values of any two specified bits, in O(V ) steps. The bounds include the binary counters, rewinds and cleanup. Descriptors of the fields are supplied in binary. Throughout this section, the tape count and alphabet are fixed, the constants in the block widths and polynomial preparation costs are fixed, and the time bounds include this

<!-- page 14 -->

preparation in the top parameter  $k$  even when the active fields are short. The space bound in each case is  $O(V) + k^{O(1)}$  visited cells. Interchanges take linear space, and a fixed number of streams suffices for the scans and sorts below. Adding an  $O(k)$ -bit address to a record increases its size by a constant factor.

## 3.1 Parallel flips in two address fields

<span id="page-13-0"></span>Lemma 3.1 (Bulk XOR between address chunks). Let X, Y, Z be disjoint complete binary chunks of a common width L = O(k), occurring in any order with arbitrary intervening spectator fields. For each target j in a specified set of positions in Y , choose a source position i(j) in X. The simultaneous changes

$$Y_j \leftarrow Y_j \oplus X_{i(j)}$$

take  $O(V(1 + L^\rho)(1 + \log k)) + k^{O(1)}$  fixed multitape steps. Every other address bit, including all of  $Z$ , is restored.

*Proof.* Choose a guard length  $G - 1$ , with  $G = C\lceil \log_2(2k) \rceil$  and a fixed integer  $C$  to be chosen below. For one pass, select disjoint segments of  $G$  consecutive bits in  $Y$  and the corresponding segments in  $Z$ . Write  $j$  for the low position of a segment, numbering from bit zero. We will flip  $Y_j$  according to a Boolean control  $c_j$  and restore all other bits of both segments. For this pass we may use any unchanged controls preceding both chunks, provided the functions  $c_j$  can be computed in  $k^{O(1)}$  steps from descriptions of size  $k^{O(1)}$ . For  $c_j = X_{i(j)}$ , interchange equal-width chunks to put  $X$  first and undo the change of layout at the end.

*A shift acting on several segments.* For two unrestricted integer coordinates  $u, w$ , let  $[u]_v$  indicate  $u \equiv h \pmod{2}$ . The following eight shifts use the current coordinate values in each assignment, in row order from left to right [45, Lemma 13, Equations (20)–(21)].

$$\begin{array}{ll} u \leftarrow u - c[w]_0 & w \leftarrow w - c[u]_0 \\ u \leftarrow u + c[w]_0 & w \leftarrow w + c[u]_0 \\ w \leftarrow w + c[u]_1 & u \leftarrow u + c[w]_1 \\ w \leftarrow w - c[u]_1 & u \leftarrow u - c[w]_1. \end{array}$$

For  $c = 0$  these shifts fix both integers. For  $c = 1$ , on each translated square  $\{2a, 2a + 1\} \times \{2b, 2b + 1\}$  the first four assignments cycle the low-bit pairs (00 01 10) and the last four cycle (01 10 11). Their composition flips the low bit of  $u$  and restores  $w$ .

Apply the shifts at all selected segments of Y, Z at once. For example, one assignment with target Y is the single rotation

$$Y \leftarrow Y \pm \sum_j 2^j c_j [Z_j = h] \pmod{2^L}.$$

Interchange  $Y$  and  $Z$  if necessary to place the target last among these chunks. For every prefix preceding the target, compute the shift amount from the control bits and the parity bits of the other chunk. The  $2^L$  target values occur consecutively as blocks with a common suffix length. Split the run at the wrap point and concatenate its two pieces in rotated order [45, Lemma 4], keeping each suffix block intact. Undo the interchange. Each prefix accounts for at least  $2^L \geq 2^G$  records whenever there is a segment. Choosing  $C$  sufficiently large covers the polynomial cost of calculating one offset per prefix. With a fixed number of field counters and Theorem 2.1, all eight rotations cost  $O(V(1 + L^\rho)) + k^{O(1)}$  steps.

<!-- page 15 -->

*Repairing carries.* The upper  $G - 1$  bits of each selected segment form its guard. Declare an address exceptional if any guard in  $Y$  or  $Z$  has one of its first ten or last ten values. At every other address the integer in each segment stays inside its  $G$  bits throughout the eight shifts, since its displacement is at most eight. Thus the performed permutation  $S$  agrees there with the desired controlled flips  $D$ . The map  $D$  preserves every guard. Both  $S$  and  $D$  are bijections and agree on the complement of the exceptional set  $\mathcal{B}$ , so they both preserve  $\mathcal{B}$ . The remaining permutation  $DS^{-1}$  need only be applied to records now in exceptional slots.

With  $s$  segment pairs the exceptional fraction is at most  $80s2^{-G}$ , also within any fixed row, since each guard assumes all  $2^{G-1}$  values equally often. A scan identifies these records in  $O(k)$  steps per address using prepared masks for the guards. It suffices to read their four low bits and test whether the higher bits are all zero or all one. Extract each exceptional record and attach its destination rank. Compute this rank from its current address by reversing the eight rotations and then performing the prescribed bit flips. This takes  $k^{O(1)}$  steps per extracted record, including address arithmetic in the rectangular layout. Sort these tagged records by destination with  $O(k)$  stable binary radix passes, then merge them into the exceptional slots in stream order. Beyond setup and full scans, this costs

$$|\mathcal{B}|(k^{O(1)} + O(kR)).$$

There are s = O(k) segment pairs. After fixing the polynomial bounds for the controls, offsets and rank calculations, take C large enough that this cost is O(V ). This proves an exact pass even when all auxiliary address values are occupied.

*Covering the targets.* Partition the target positions  $j$  with  $j + G \leq L$  by their residues modulo  $G$ . Within each class the segments are disjoint, so one pass with  $c_j = X_{i(j)}$  suffices. At most  $G - 1$  high positions have too little room for a guard. Treat each by the elementary two-bit operation on  $X_{i(j)}, Y_j$ . This also handles the entire case  $L < G$ . There are  $O(1 + \log k)$  passes in all.  $\square$ 

## 3.2 Permuting positions and blocks

<span id="page-14-0"></span>**Corollary 3.2** (Permutations of address positions). *An explicitly specified permutation of the  $k$  binary address positions of  $2^k$  records takes  $O_\rho(V(1+k)^\rho(1+\log k))$  deterministic fixed multitape steps.*

*Proof.* A permutation is a product of two involutions. On each cycle, number positions modulo its length and use the reflections  $i \mapsto -i$  and  $i \mapsto 1 - i$  in that order. It suffices to perform the disjoint pairs of exchanges in one involution. Split the address into three chunks of width  $\lfloor k/3 \rfloor$  and at most two remaining bits. Handle the pairs touching the remaining bits individually. Between any two chunks perform all exchanges with three simultaneous XORs, using the third chunk as the auxiliary chunk in Lemma 3.1. Within a single chunk, assign a distinct temporary position  $t$  in another chunk to each exchange  $(i, j)$ . The three cross-chunk exchanges  $(i, t), (j, t), (i, t)$  effect  $(i, j)$  and restore  $t$ . This uses a bounded number of applications of the lemma. The  $k^{O(1)}$  steps to prepare the cycle decompositions and position lists are absorbed by the full  $2^k$ -record volume.  $\square$ 

The Chinese remainder layout in Section 5 needs to rotate the values of each of several short fields by amounts determined by other address bits. The next lemma allows an arbitrary permutation table for each such field, including a different table for every assignment of the controls.

<!-- page 16 -->

<span id="page-15-1"></span>**Lemma 3.3** (Controlled permutations on small blocks). *On a full  $k$ -bit address space, take pairwise disjoint target blocks of  $O(\log(2k))$  specified bit positions each. Fix  $\delta > 0$  and a common set of at most  $(1 - \delta)k$  control positions disjoint from the targets. At each block prescribe a permutation of its values depending on the control bits. At any control setting its table must be generable in  $k^{O(1)}$  tape steps, with uniform polynomial bounds on this computation and its description. Applying all block permutations, or all their inverses, to the records takes*

$$O(V(1 + k)^\rho(1 + \log k)^3) + k^{O(1)}$$
deterministic fixed multitape steps.

*Proof.* We first perform controlled flips on a batch of  $b$  individual targets, where  $b \leq c_\delta k/G$  for a sufficiently small  $c_\delta > 0$  and  $G$  is the guard parameter above. By Corollary 3.2, place all controls first and the targets at the low positions of  $b$  disjoint  $G$ -bit segments of a chunk  $Y$ . Reserve a further  $bG$  positions for  $Z$ . The two chunks fit in the at least  $\delta k$  free positions. Use the guarded pass from Lemma 3.1 and undo the rearrangement. Including the two position permutations, the cost of one batch is  $O(V(1+k)^\rho(1 + \log k)) + k^{O(1)}$ . Thus a layer of flips on all targets costs  $O(V(1+k)^\rho(1 + \log k)^2) + k^{O(1)}$ . Bounded  $k$  can always be handled by a direct split and merge.

For arbitrary block permutations we also need the other bits of each active block as controls. Batch the blocks so that each batch uses at most  $\delta k/2$  positions and at most  $c_{\delta/2}k/G$  blocks. Greedily filling batches yields  $O(1 + \log k)$  batches. For large  $k$ , a width-limited batch occupies  $\Omega_{\delta}(k)$  positions since the next block has only  $O(\log k)$  bits. A count-limited batch contains  $\Omega_{\delta}(k/G)$  blocks.

Ignore empty blocks. On a  $d$ -bit block with  $d \geq 1$ , any permutation of the  $2^d$  values is realized by a Beneš network with  $2d - 1$  stages [7]. Each stage flips one fixed bit as a function of all other bits. For the construction, pair inputs differing in one chosen bit, and pair outputs the same way. The permutation gives a degree-two bipartite multigraph on the input and output pairs. Alternating colors on each cycle, including a doubled edge, assign one edge of each color to every pair. An input switch and an output switch along the chosen bit place the colors in separate classes. Recurse within each class on the remaining  $d - 1$  bits, with one switch when  $d = 1$ . The successive target positions are fixed, and the switch decisions are computable from the permutation table in time polynomial in  $2^d$ . Inverting the tables gives the inverse operation.

Align these schedules within each batch, padding shorter schedules by identities. At one stage keep all active block bits except the current targets among the controls. Together with the external controls they use at most  $(1 - \delta/2)k$  positions. There is at most one target per block, so a single batch of guarded flips implements the stage. Multiplying the cost of that batch by  $O(1 + \log k)$  stages and  $O(1 + \log k)$  block batches gives the bound.  $\square$ 

<span id="page-15-0"></span>

## 4 Normalized Walsh layers on tapes

The multiplication algorithm uses short Fourier transforms on several address fields at once. Their factorization in Section 5 requires a Walsh transform on one selected bit in each of several fields. On one bit the transform is the normalized butterfly

$$(u, v) \mapsto ((u + v)/\sqrt{2}, (u - v)/\sqrt{2}).$$

<!-- page 17 -->

Write  $H = 2^{-1/2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$  for its matrix. Given a set of bits in a  $k$ -bit address, a *selected-bit Walsh layer* applies  $H$  on those bits and the identity on the rest. Fixing the other bits gives independent copies of the same transform. The cost on tapes includes gathering those copies, performing the transform at fixed precision, and returning every record to the prescribed order.

<span id="page-16-0"></span>**Lemma 4.1** (Selected-bit Walsh layers). *Fix  $1/2 < \rho < 1$  and constants  $c, L, D > 0$ . Let  $N = 2^k$ ,  $k \geq 1$ , and specify  $s \leq ck/\log(2 + k)$  distinct address bits. There is a complex fixed-point format with fractional and signed integer widths equal to fixed multiples of  $k$  in each real component. The multiples depend only on  $\rho, c, L, D$ . Given  $N$  records in lexicographic order representing a vector  $x$  with  $\|x\|_2 \leq 2^{Lk}$ , a deterministic fixed multitape machine computes the selected-bit Walsh layer to absolute Euclidean error at most  $2^{-Dk}$ . Its output has the same format and order. It takes*

$$O_{\rho, c, L, D}(Nk(1+k)^\rho(1 + \log(2+k)))$$

steps, including address changes and scalar preparation, and visits Oρ,c,L,D(N k) cells. In the exact execution, the maps from the input to any intermediate numerical array and from an additive error in such an array to any later numerical array or output have operator norm at most C(1 + k) B for fixed C, B. The same bounds hold for the adjoint layer.

*Proof.* Use Corollary 3.2 to move the selected positions to the low  $s$  bits. The other bits now index  $q = 2^{k-s}$  spectator rows, each holding a complete range of  $2^s$  addresses. The empty selection is the identity. For odd  $s$  apply one butterfly directly and transform the remaining  $s - 1$  bits. Splitting into the two bit classes aligns the operands for a scan of sums, differences and scalings, followed by a merge. At the precision chosen below this takes  $O(Nk \log(2 + k))$  steps, including head returns. Bisection with dyadic integer-square comparisons prepares  $1/\sqrt{2}$  to that precision in  $k^{O(1)}$  steps. This settles  $s = 1$ . In every case undo the initial bit-position permutation after the arithmetic.

**A batch of transforms.** Use the normalized binary construction in [47, Proposition 5.2 Equation (5.3) and Section 5]. It supplies fixed integers  $A \geq 3$ ,  $W$  and  $\sigma$ . On  $W$  rows with  $Af$  address bits per row, it implements a normalized transform of those bits by  $\sigma$  child calls, each transforming one  $f$ -bit slot of one work row on all its fibers. Here  $f$  is even. The strict saving is

$$\sigma/W < A^\rho.$$

We may duplicate the batch and all its calls to obtain  $W \geq 2$ . Apart from the calls, the finite instruction list combines aligned rows and changes their addresses. Pointwise scalar choices depend on parities of sums of fixed functions of the  $f$  columns, each an  $A$ -bit tuple with one bit from each slot. An address change applies a fixed invertible binary matrix to every column. The scalars lie in a fixed finite dyadic list because the normalized child transforms already supply the normalization factors. The finite construction is effective for rational  $\rho$ . For any other admissible  $\rho$  one can use a rational exponent strictly between  $1/2$  and  $\rho$ .

Divide the even part of the selected width into pieces sized for this recursion. Write  $\lfloor s/2 \rfloor = \sum_{j=0}^j b_j A^j$ , with  $0 \leq b_j < A$ . Allocate  $b_j$  consecutive pieces of width  $2A^j$  and transform the pieces in succession. Append zero spectator rows to make  $q'$ , the padded leading row count, a multiple of  $W^J$ . Since  $W^J \leq (1+s)^{O_p(1)}$  and  $q \geq 2^{k/2}$  for large  $k$ ,

<!-- page 18 -->

we have  $q' \leq 2q$ . The bounded remaining widths admit direct butterflies. Each full piece transform acts independently on all spectator coordinates, so the added rows may be removed after the last piece.

**A recursive call on tapes.** At a node with  $a = 2A^j$  consecutive active bits,  $j > 0$ , the leading row count  $r$  is divisible by  $W^j$ . Set  $f = a/A$ . Split the leading rows by their residues modulo  $W$  onto  $W$  streams. The entries at the same position on these streams supply the aligned operands for one batch operation. Each stream has exactly  $1/W$  of the parent's volume and leading count  $r/W$ , divisible by  $W^{j-1}$ . Each child takes one work stream, designates one of its  $f$ -bit slots as active, and leaves every other field as a full spectator range. Figure 2 shows this repeated layout. The outputs merge by reversing the split. At  $a = 2$  use the four-point Walsh transform with coefficients  $\pm 1/2$ , splitting and merging its four bit classes in a bounded number of scans.

<span id="page-17-0"></span>

|                                    | A active slots of f bits each (A = 4 shown) |               |   |                         |
|------------------------------------|---------------------------------------------|---------------|---|-------------------------|
| Parent V bits                      |                                             | passive 1 2 3 | 4 | passive                 |
|                                    | split the r leading rows onto W streams     |               |   | one column of four bits |
| One stream V /W bits               | r/W                                         |               |   |                         |
| recurse on one slot of this stream |                                             |               |   |                         |
| One call V /W bits                 | r/W                                         | f bits        |   |                         |

Figure 2. One level of the Walsh recursion. The leading range counts rows. The orange marks pick the same offset in each slot, so a column change acts across slots. Each child transforms one whole slot on every setting of its spectator fields. Other work streams remain parked until the child returns.

Let V be the bit volume of the node, including spectator ranges and record widths. Binary elimination factors a column change into a fixed number of slot exchanges and slot additions. An exchange uses Theorem 2.1. For an addition, apply Lemma 3.1 with source and target slots of width f and a third slot as auxiliary. All three ranges are complete, the auxiliary contents are restored, and the leading range r/W may have arbitrary length. These address changes together take

$$O_\rho(V(1 + a^\rho)(1 + \log(2 + k))) + k^{O_\rho(1)}$$

steps, including the narrow slots handled by direct bit operations in Lemma 3.1. Pointwise passes take  $O_\rho(V \log(2+k)) + k^{O_\rho(1)}$  steps. To select a scalar, copy the slots from the address counter onto separate tapes, scan all the columns in parallel, accumulate the required parities, and rewind. Even a scan of the full  $O(k)$ -bit address per record is paid for by its width  $\Theta(k)$ . There are only finitely many operands per pointwise operation. Fixed dyadic scalings use short exact products before rounding. A general product of two  $O(k)$ -bit numbers, as in the direct butterfly, costs  $O(k \log(2+k))$  tape steps [28].

Work and visited space. Follow the depth-first schedule of [45, Proposition 11]. Park the other streams and the parent descriptor on end-access stacks while one child runs. On return, restore them to their marked work areas. Copying, parking, erasing and rewinding

<!-- page 19 -->

add  $O_\rho(V) + k^{O_\rho(1)}$  work per node. The child needs access only to its current work areas and descriptors. Row counts, active widths, and prefix, gap and suffix lengths fit in  $O_\rho(k)$ -bit descriptors and all fixed-arity descriptor computations take  $k^{O_\rho(1)}$  steps.

With the record width fixed throughout, divide time by volume and write T(a) for the resulting bound at active width a, omitting the additive polynomial setup costs. The V /W volume of each child gives

$$T(a) \leq C_\rho(1 + a^\rho)(1 + \log(2 + k)) + (\sigma/W)T(a/A).$$

Relative to  $a^\rho$ , successive levels have ratio  $\sigma/(WA^\rho) < 1$ . Geometric summation with the four-point base case yields  $T(a) = O_\rho(a^\rho(1 + \log(2 + k)))$ . Also  $\sum_j b_j(2A^j)^\rho = O_\rho(s^\rho)$ . Each piece has constant branching and depth  $O(\log(2 + k))$ , so all polynomial setup terms together remain  $k^{O_\rho(1)}$ , absorbed by  $N = 2^k$ . Including both position permutations and the one-bit butterfly gives the claimed time on a padded volume of  $O(Nk)$ .

One node needs a fixed number of  $O(V)$ -bit streams for its scans and for the sparse repair sort in Lemma 3.1. Theorem 2.1 also uses linear space. Along a single descent, the parked volumes are bounded by a constant multiple of  $V + V/W + V/W^2 + \cdots$ . Siblings and successive pieces reuse the same tape regions. The additional descriptor and word workspace along the stack is  $k^{O_{\rho}(1)}$ , so the total number of visited cells is  $O_{\rho,c,L,D}(Nk)$ .

Precision. Give each concatenated set of live numerical arrays its Euclidean norm. At one node there are a bounded number of operations on the live arrays. Each has bounded norm when a completed child is counted as one operation, since its transform on all fibers is unitary. Copies and pointwise combinations have bounded norm from their fixed coefficient and stream lists, and permutations are isometries. For an input-to-intermediate estimate, descend only into the successive calls containing the given array. An error originating inside a child can propagate through its returned stream to the first common ancestor of its operation and a later one, then down to the later array. At most a constant norm factor is incurred per visited level. The depth is logarithmic in k, giving polynomial gain. If the two operations occur in different pieces, all complete intervening pieces are unitary on the padded array. Padding and restriction themselves have norm at most one.

Round each real component after arithmetic to a grid of mesh  $2^{-p}$ . Choose  $1/\sqrt{2}$  to absolute error at most  $2^{-p}$  and store the fixed dyadic coefficients exactly. Temporarily allow unbounded integer parts. Rounding an array costs at most a constant times  $\sqrt{N} 2^{-p}$  in Euclidean norm. The approximate butterfly coefficient introduces an additional error of at most a constant times  $2^{-p}$  times the input norm. Thus while all preceding array norms are at most  $2^{(L+2)k}$ , a single operation incurs at most

$$C_\rho 2^{-p} (\sqrt{N} + 2^{(L+2)k}).$$

Each array contains at most a fixed multiple of  $N$  entries. There are  $k^{O_\rho(1)}$  array operations. Freeze their actual rounding faults and propagate these vectors through the exact linear maps. The polynomial gain bound then shows that  $p = \lceil C_{\rho,c,L,D} k \rceil$  makes the total error at any array at most  $2^{-Dk}$ , for a sufficiently large constant. The corresponding ideal intermediate norms are at most  $C(1+k)B^2L^k$ . For large  $k$  induction therefore preserves the assumed norm bound, justifying signed integer width  $O_{\rho,c,L,D}(k)$ . Temporary exact sums and products before rounding have the same order of width. Enlargement of the constant width factors covers the bounded remaining lengths. Finally, the layer is self-adjoint since  $H = H^*$ .  $\square$ 

<!-- page 20 -->

<span id="page-19-1"></span>

## 5 Integer multiplication on fixed tapes

Write each input as a polynomial evaluated at a power of two. To multiply the integers it suffices to convolve the coefficient lists exactly and propagate carries. We compute this convolution with two forward Fourier transforms, one coordinatewise product and one inverse transform. On tapes, the choice of the transform length determines how much time is spent reaching the records that each operation needs.

<span id="page-19-0"></span>Theorem 5.1 (Multiplication at a fixed exponent). For each ϵ > 0 there is a deterministic multitape Turing machine, with fixed alphabet and tape count, that computes the full product of two n-bit integers in worst-case time Oϵ(n(1 +log n) 1/2+ϵ ), visiting Oϵ(n) cells on its tapes.

Fix  $\epsilon > 0$ , and choose a rational exponent  $\frac{1}{2} < \rho < \min\{1, \frac{1}{2} + \epsilon\}$  for Theorem 2.1 and Lemma 4.1. We will store the digits in  $N = 2^k$  records of width  $O_\rho(k)$ , with  $k = \Theta(\log n)$  and  $Nk = \Theta(n)$ . We arrange the convolution on many short cyclic axes. Each transform then needs only  $O(\log k)$  layers of record permutations, phase multiplications and selected-bit Walsh transforms, preserving the Euclidean norm at every layer boundary. The time budget for Theorem 5.1 is

$$O_\rho(Nk(1+k)^\rho(1 + \log(2+k))^{O(1)}). \quad (5.1)$$
<span id="page-19-2"></span>Products within a single record of  $O(k)$  bits take  $O(k \log(2 + k))$  steps with the multitape multiplier of Harvey and van der Hoeven [28]. Marking the extents of its scratch areas lets us clear them and return the heads within the same time bound.

## 5.1 Packing the digits into short cyclic axes

For  $n = 1$  use direct multiplication. For  $n \geq 2$ , let  $X(t) = \sum_{u < h} x_u t^u$  and  $Y(t) = \sum_{u < h} y_u t^u$  be the radix- $2^b$  expansions of the inputs, with  $0 \leq x_u, y_u < 2^b$ . Set

$$b = \lceil \log_2 n \rceil, \quad h = \lfloor n/b \rfloor, \quad k = \lceil \log_2(4h) \rceil, \quad N = 2^k.$$

A cyclic convolution of length at least  $2h - 1$  recovers every coefficient of  $X(t)Y(t)$ . We choose its length  $S$  as a product of pairwise coprime factors  $a_i$ . Factor  $a_i$  has an address field of  $l_i$  bits, so its padded axis has  $2^{l_i}$  positions. We require

<span id="page-19-3"></span>
$$\sum_i l_i = k, \quad \max_i l_i = O(\log k), \quad d = O(k/\log k), \quad S := \prod_{i=1}^d a_i \geq 2h. \quad (5.2)$$

Short axes give polynomial-size tables in k. Filling a constant fraction of the padded box ensures that these tables can act on a stream of only O(h) records, even with separate binary address fields for all d axes.

For all sufficiently large  $k$ , put  $l = 20\lceil \log_2 k \rceil$  and  $x = 2^l$ . Take  $\lfloor k/l \rfloor$  distinct odd primes from  $[x(1 - k^{-2}), x]$ , each with  $l_i = l$ . If  $l$  does not divide  $k$ , append  $a_d = 2^k \bmod l$ , with  $l_d = k \bmod l$ . Baker, Harman and Pintz [5] give a prime in  $[y - y^{0.6}, y]$  for all sufficiently large  $y$ . The chosen interval contains  $k$  disjoint intervals of this form with right endpoints near  $x$ , since  $kx^{0.6} = o(x/k^2)$ . Enumeration and trial division take  $\text{poly}(k)$  bit steps because  $x = k^{O(1)}$ . The resulting volume satisfies

$$S \geq N(1 - k^{-2})^{\lfloor k/l \rfloor} \geq N/2 \geq 2h.$$

<!-- page 21 -->

The machine tests the size and coprimality conditions and uses direct multiplication on the bounded initial range where they fail.

Store the  $N$  positions in lexicographic order on the padded axes  $d, d-1, \dots, 1$ , with axis 1 varying fastest. A valid address has digits  $t_i < a_i$  for every  $i$ . In tape order, these valid addresses enumerate the ranks  $0, \dots, S-1$  in mixed radix. Count the input length with an amortized binary counter and reverse the streams to read their low bits first. As the machine enumerates the box it places the successive radix- $2^b$  digits at the first  $h$  valid addresses, writing zero at every other position. A simultaneous scan of the  $k$  address bits and the marked fields containing their limits tests validity in  $O(k)$  steps. The writes, scans and rewinds together cost  $O(Nk)$ .

## 5.2 Changing from digit order to residue order

The digits enter the tape in increasing order of their mixed-radix rank. For convolution the indices must add coordinatewise modulo the  $a_i$ . Put  $P_i = \prod_{j < i} a_j$  and  $\mu_i = P_i^{-1} \bmod a_i$ . If  $t = \sum_i P_i t_i$  has digits  $t_i$ , use the scaled residue

<span id="page-20-0"></span>
$$y_i = \mu_i t \bmod a_i = t_i + \mu_i \sum_{i < j} P_j t_j \bmod a_i. \quad (5.3)$$

These coordinates give an isomorphism  $\mathbb{Z}/S\mathbb{Z} \rightarrow \prod_i \mathbb{Z}/a_i \mathbb{Z}$ . The scaling by  $\mu_i$  makes the coefficient of the current digit one. The permutation can therefore use rotations controlled by earlier digits, as in the prime-factor algorithm [25] and the triangular layout of [45, Equation (42)].

Build a balanced binary tree of consecutive axis intervals, splitting an interval after the first  $\lfloor |I|/2 \rfloor$  axes. The map for  $I$  is Equation (5.3) with the sum restricted to  $j \in I$ . A leaf is the identity. Once the two child maps have been applied, each right-child axis  $i$  only needs the rotation

µi X Pj tj (mod ai). eft

The current left-child address determines its original digits  $t_j$  by solving the triangular equations in increasing order. Use zero rotation for an invalid left-child address and fix values outside  $[0, a_i)$  on each target axis. Each step is then a permutation of the full padded box. For the inverse map, reverse the depth order and negate the rotations.

Lemma 3.3 combines all disjoint intervals at one depth as a single controlled permutation. The control bits lie in the left children, which collectively contain at most half the axes. Since all fields except possibly the last have equal width, the controls occupy at most  $k/2 + O(\log k)$  bits. The target blocks have width  $O(\log k)$ . For a given control setting we can recover the left digits and generate all local rotation tables in  $\text{poly}(k)$  steps. The integers  $P_j$  have at most  $k + 1$  bits and a table has at most  $2^l = \text{poly}(k)$  entries. The lemma charges for generating these tables as well as for moving the records. A constant fraction of address bits lies outside the controls, so the lemma applies at every depth. The  $O(\log k)$  depths fit the budget in Equation (5.1) in both directions.

## 5.3 Short Fourier transforms on occupied fibers

After the CRT permutation, each factor has length  $a_i$ , but its address occupies  $l_i$  bits. A radix-two chirp computation may need several times as many coordinates as fit along that

<!-- page 22 -->

axis. Padding every axis by such a factor would increase the size of the tensor product exponentially in the number of axes. Instead we borrow coordinates from adjacent fibers, perform a short transform, and restore the borrowed values exactly in the ideal complex arithmetic.

Write  $e(t) = \exp(2\pi i t)$ , and put

$$U_a = (a^{-1/2} e(jh/a))_{0 \leq j, h < a}, \quad H = 2^{-1/2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}.$$

<span id="page-21-0"></span>**Lemma 5.2** (Synchronized short Fourier transforms). *For the axis lengths and widths of Equation (5.2), let  $k$  be sufficiently large. On the  $N = 2^k$  coordinates of the padded residue array, both*

$$\mathcal{U} = \bigotimes_i (U_{a_i} \oplus I_{2^{l_i} - a_i}) \qquad \text{and} \qquad \mathcal{U}^*$$

factor into $O(\log(2 + k))$ unitary layers. Partition the axes into disjoint consecutive blocks of $O(\log(2 + k))$ address bits each. Every layer has one of the following forms.

1. A permutation acting independently within each block.
2. A diagonal whose value at an address is the product of one unit-modulus coefficient from each block.
3. A normalized Walsh transform on one designated bit from each participating block, using  $O(k/\log(2+k))$  bits in total.

For any fixed  $C > 0$ , a deterministic fixed-tape machine constructs the schedule, the block permutations, and the block phase tables at  $Ck + O(\log(2 + k))$  fractional bits in  $\text{poly}_C(k)$  steps. It can then stream the coefficients of any full diagonal to absolute error  $2^{-Ck}$  in  $O_C(Nk \log(2 + k))$  steps.

Proof. It suffices to construct the forward transform. Reversing the schedule, inverting the permutations and conjugating the phases gives its adjoint.

**An exact transform on occupied coordinates.** Fix an axis of length  $a$ , and take the least power of two  $r \geq 2a - 1$ . Inside  $\mathbb{C}^{2r}$  let  $T$  be the space of the first  $a$  coordinates and  $P$  its orthogonal projection. We construct  $U_a \oplus I_{2r-a}$  in  $O(\log a)$  layers of permutations, phase diagonals and operations on disjoint pairs. The inequality  $2r < 8a$  will bound the number of neighboring values to borrow.

A truncated chirp gives a unitary  $V$  whose compression to  $T$  is a fixed positive multiple of  $U_a$ . In detail, zero-extend  $a^{-1/2}e(-h^2/(2a))$ ,  $|h| < a$ , to a cyclic kernel of length  $r$ . Its Fourier multipliers are

$$\lambda_\xi = a^{-1/2} \sum_{|h| < a} e(-h^2/(2a) + \xi h/r).$$

We show below that  $|\lambda_\xi| \leq 40$ , uniformly in  $a, \xi$ . Choose  $J = 64$  and  $\phi = \pi/(4J + 2)$ . With  $z = \lambda_\xi \sin \phi$  we have  $|z| \leq 40\pi/258 < 1/2$ . Apply  $U_r$  on the first  $r$  coordinates, act on each pair  $(\xi, r + \xi)$  by the unitary

$$L(z) = \begin{pmatrix} z & \sqrt{1-|z|^2} \\ \sqrt{1-|z|^2} & -\bar{z} \end{pmatrix},$$

<!-- page 23 -->

then apply  $U_r^*$  on the first  $r$  coordinates. The compression to these  $r$  coordinates is convolution by the truncated chirp times  $\sin \phi$ . The differences  $j - h$  of two indices of  $T$  lie in  $(-a, a)$ , so their representatives in this interval are unambiguous modulo  $r$ . Multiplying the active coordinates by  $e(j^2/(2a))$  before and after the convolution therefore gives Bluestein's factorization [9]. For the resulting unitary  $V$  we have  $PV|_T = \sin \phi U_a$ .

Amplitude amplification now makes the first block exact [8, 10, 42]. For each vector  $v$  of an orthonormal basis of  $T$ , put  $w_v = (I - P)Vv / \cos \phi$ . These vectors in  $T^\perp$  are orthonormal because both  $V$  and  $U_a$  are isometries. In the plane spanned by  $w_v, U_a v$ ,

$$Vv = \cos \phi w_v + \sin \phi U_a v.$$

The reflection  $I - 2P$  fixes  $w_v$  and reverses  $U_a v$ . On this plane  $2VPV^* - I$  reflects across  $Vv$ , since the other vectors of the basis of  $V(T)$  are orthogonal to the plane. The product of the reflections rotates through  $2\phi$  towards  $U_a v$ . Consequently

$$B = [(2VPV^* - I)(I - 2P)]^J V = U_a \oplus B'$$

for a unitary  $B'$  on  $T^\perp$ , since  $(2J+1)\phi = \pi/2$ . The only reflection we must implement in the original coordinates is a diagonal sign change.

To restore the neighboring values, we use  $B$  as a change of basis. The chirp

$$\chi(t) = e((t^2 + (a \bmod 2)t)/(2a))$$

is  $a$ -periodic, and  $\chi(j)\chi(-h)/\chi(j-h) = e(jh/a)$ . Thus  $U_a = D_1CD_3$ , where  $D_1(j) = \chi(j)$ , $D_3(h) = \chi(-h)$  and  $C$  is the circulant with kernel  $a^{-1/2}\overline{\chi(t)}$ . In the Fourier basis  $D_2 = U_aCU_a^*$  is a diagonal of phases,

$$D_2(\xi) = a^{-1/2} \sum_{h=0}^{a-1} \overline{\chi(h)} e(\xi h/a).$$

Extending each of the three diagonals by the identity gives

$$(D_1 \oplus I)B^*(D_2 \oplus I)B(D_3 \oplus I) = U_a \oplus I.$$

<span id="page-22-0"></span>Indeed the middle conjugation acts by  $C$  on  $T$  and by  $(B')^*B' = I$  on its complement. The identity holds on arbitrary data in the borrowed coordinates (Figure 3). Each use of  $U_r$  or its adjoint has radix-two depth  $O(\log a)$  [19], and the number of such uses is absolute.

*[Diagram: left, a quarter-plane with axes $w_v$ (horizontal) and $U_a v$ (vertical); the vector $Vv$ makes angle $\phi$ with $w_v$, and two successive arcs rotate it by $2\phi$ each towards $U_a v$. Right, an execution-order chain read left to right with two rows: row $T$ has boxes $D_3$, $U_a$, $D_2$, $U_a^*$, $D_1$ and row $T^\perp$ has boxes $I$, $B'$, $I$, $(B')^*$, $I$; the boxes $U_a$ and $B'$ are labelled $B$ and the boxes $U_a^*$ and $(B')^*$ are labelled $B^*$; the arrow ends in $U_a$ on row $T$ and $I$ on row $T^\perp$.]*

**Figure 3.** Building  $U_a \oplus I$  on occupied coordinates. In each plane spanned by  $w_v$  and  $U_a v$ , a pair of reflections rotates  $V v$  towards  $U_a v$  by  $2\phi$  (shown with  $J = 2$ ). On the right, the cyclic chirp multiplies by  $D_2$  in the amplified basis. The two transformations of the borrowed coordinates cancel.

<!-- page 24 -->

**The uniform multiplier bound.** Set  $u_h = e(-h^2/(2a) + \xi h/r)$  and  $\alpha_h = \xi/r - (h+1/2)/a$ , so that  $u_{h+1} = u_h e(\alpha_h)$ . Over  $|h| < a$  the  $\alpha_h$  traverse an interval of length less than two in steps of  $1/a$ . With  $\delta = 1/(4\sqrt{a})$ , at most three  $\delta$ -neighborhoods of integers meet that interval. They contain at most  $3(2a\delta + 2)$  terms, each of modulus one. The remaining terms split into at most four consecutive runs with  $\alpha_h \in [j + \delta, j + 1 - \delta]$  for some integer  $j$ . On each run write  $u_h = (u_h - u_{h+1})w_h$ , where

$$w_h = (1 - e(\alpha_h))^{-1} = \frac{1}{2} + \frac{i}{2} \cot(\pi \alpha_h).$$

Here  $|w_h| \leq (2 \sin(\pi \delta))^{-1}$  and the imaginary parts are monotone. Summation by parts bounds the sum on the run by the endpoint moduli plus the variation of  $w_h$ , at most  $2/ \sin(\pi \delta) \leq 1/\delta$ . Adding the contributions and normalizing gives

$$|\lambda_\xi| \leq a^{-1/2} (3(2a\delta + 2) + 4/\delta) \leq 40.$$
Thus the fixed number of reflections works for every axis length.

**Sharing the workspace.** Divide the axes into consecutive blocks of four to seven. Such a division is possible for large  $k$ , since the number of axes tends to infinity. Each block contains  $O(\log(2 + k))$  address bits and has only  $\text{poly}(k)$  coordinates. Process its axes in turn. For the chosen axis, the other padded axes give  $b_*$  fibers, a power of two at least eight. Divide them into eight equal batches. A batch of  $v = b_*/8$  fibers needs fewer than  $7va$  borrowed coordinates, since each of its  $a$ -point transforms uses  $2r - a < 7a$  more coordinates. The other seven batches supply at least  $7va$  coordinates. Allocate them disjointly to the active fibers and run the circuits in parallel. Only the first  $a$  entries of each active fiber change. Every borrowed entry is restored before the next batch, even when it holds an earlier transform output. The eight batches and at most seven axes keep the block depth  $O(\log(2 + k))$ .

**Three common layer types.** In a layer of pair operations, complete its matching with identity pairs. A block permutation routes the pairs to the edges of a single address bit. The radix-two factorizations and the  $L(z)$  steps require only pairs acting by  $H, L(z), L(z)^*$  or  $I$  once their permutations and phases are separated. We can realize all pairs with the same three Walsh rounds and pair-dependent phases.

For  $L(z)$ , first form  $Q = HL(z)$ . Every entry of  $Q$  has modulus at least

$$(\sqrt{1 - |z|^2} - |z|)/\sqrt{2} \geq (\sqrt{3} - 1)/(2\sqrt{2}).$$

Let  $c = |Q_{00}|$ ,  $s = |Q_{01}|$ ,  $\gamma = Q_{00}/c$ , and put

$$\begin{aligned} D_{\text{in}} &= \text{diag}(1, Q_{01}/(is\gamma)), \\ D_{\text{mid}} &= \text{diag}(c + is, c - is), \\ D_{\text{out}} &= \text{diag}(\gamma, Q_{10}/(is)). \end{aligned}$$

These are phase diagonals. The matrix  $HD_{\text{mid}}H$  has  $c$  on its diagonal and  $is$  off its diagonal. The unitary  $D_{\text{out}}HD_{\text{mid}}HD_{\text{in}}$  therefore agrees with  $Q$  on the first row and first column. Orthogonality determines the fourth entry, giving  $L(z) = HD_{\text{out}}HD_{\text{mid}}HD_{\text{in}}$ . For  $L(z)^*$  replace  $z$  by  $\bar{z}$ . For the identity use  $Q = H$  in the same formulas. For a pair requiring  $H$ ,

<!-- page 25 -->

three Walsh rounds with identity phases give  $H^3 = H$ . In particular all divisions used to prepare the phases have denominators bounded away from zero.

Undo the pair-routing permutation. The block schedules now consist entirely of permutations, phase diagonals and Walsh rounds. Cycle through the three types, advancing each block whenever its next type occurs. Blocks that are idle in a slot act by the identity. Each cycle advances every unfinished block, so the total number of global layers is  $O(\log(2 + k))$ . Lemma 3.3 implements the permutations with empty external controls. A global phase is the product of the local phases, and a global Walsh round acts on at most one bit per block.

**Streaming the coefficients.** Every block has polynomially many coordinates. Its assignments of borrowed positions, pair routings, radix-two permutations and layer schedules can all be constructed in  $\text{poly}(k)$  steps. The same holds for its phase tables with  $B_0 = \Theta(k)$  fractional bits. The chirp and radix-two phases are roots of unity of polynomial-size orders. The formulas for  $\lambda_\xi$ ,  $D_2(\xi)$  sum polynomially many such terms and scale by  $1/\sqrt{a}$ . Use range reduction and convergent sine and cosine series, for instance with a Machin formula for  $\pi$ , and bisection for positive square roots. The arguments  $1 - |z|^2$  are at least  $3/4$ , and the phase ratios above have uniformly bounded inverses of their denominators. Only a bounded number of such operations follows each sum.  $B_0 + O(\log(2 + k))$  fractional bits therefore suffice to make the local tables accurate to  $2^{-B_0}$ , by deterministic polynomial-time fixed-tape computations.

To obtain a diagonal in tape order, extend address prefixes one block at a time, from most to least significant. Start with the single coefficient 1. For each coefficient on the current prefix tape, scan the next block table, multiply by each of its entries, round, and append the products to a fresh tape. Rewind the table between prefixes and alternate the two prefix tapes. The length at least doubles per pass, so fewer than  $2N$  products are written in all. Each table rewind costs at most the scan it repeats. Multiplying  $O_C(k)$ -bit words takes  $O_C(k \log(2 + k))$  tape steps, giving  $O_C(Nk \log(2 + k))$  steps for the diagonal and the same bound to apply it to the records.

If a local phase and a rounded complex product each have absolute error at most  $u$ , the prefix error increases from  $E$  to at most  $(1+u)E + 2u$ , since every ideal prefix has modulus one. After at most  $k$  passes the error is  $O(ku)$  for  $ku \leq 1$ . Choosing the extra  $O(\log(2+k))$  guard bits gives absolute error  $2^{-Ck}$  in the full coefficients while preserving the  $O_C(k)$ -bit width.  $\square$ 

## 5.4 Rounding the convolution to the exact product

Write A, B for the two padded digit arrays in residue order. The subspace supported on valid addresses is invariant under U and its adjoint. There U is the normalized Fourier transform of a group of order S. Thus, with ⊙ denoting coordinatewise multiplication, character orthogonality gives

$$A * B = \sqrt{S} \mathcal{U}^*((\mathcal{U}A) \odot (\mathcal{U}B)).$$

After inverse CRT, entry  $t$  at a valid address is  $[z^t]X(z)Y(z)$ . Indeed,  $2h - 2 < S$ , so the ordinary product has no coefficient that wraps around the cyclic index. It suffices to compute the displayed vector to absolute Euclidean error less than  $1/2$ .

<!-- page 26 -->

**Precision for one transform.** Store the real and imaginary parts of every entry on signed fixed-point grids. Suppose a forward or adjoint transform receives represented data of norm at most  $2^{12k}$ . Implement each selected-bit Walsh layer with Lemma 4.1, using an input norm allowance of  $2^{13k}$  and an absolute Euclidean error allowance of  $2^{-50k}$ . Signed integer and fractional widths  $O_\rho(k)$  suffice. The proof of the lemma permits enlarging these widths to any larger fixed multiples of  $k$ .

For a phase layer, compute the coefficients to absolute error at most  $2^{-70k}$ , and round each complex product to absolute error at most  $2^{-70k}$ . A diagonal perturbation has operator norm equal to its largest entry error. On inputs of norm at most  $2^{13k}$ , the layer error, including rounding at  $N$  entries, is at most

$$2^{-70k} (2^{13k} + \sqrt{N}) < 2^{-50k}$$

for sufficiently large  $k$ . Permutations move entire records exactly. For an adjoint transform use inverse permutations and conjugate phase tables. Every exact layer is unitary, so existing errors pass through it with unchanged norm. Induction over the  $O(\log k)$  layers keeps the boundary norm below  $2^{13k}$  and the total error relative to the exact transform of the represented input below  $2^{-40k}$ . Lemma 4.1 also bounds the intermediate widths within each Walsh layer.

**Exact recovery.** A digit array has  $h$  nonzero entries at most, each less than  $2^b$ . Its norm is at most  $\sqrt{h} 2^b \leq 2^{4k}$  for all sufficiently large  $n$ , since  $b/k \rightarrow 1$ . Let  $x = \mathcal{UA}$ ,  $y = \mathcal{UB}$  and let  $x', y'$  be the rounded transform outputs. By  $\|v \odot w\|_2 \leq \|v\|_2 \|w\|_2$ ,

$$\|x' \odot y' - x \odot y\|_2 \leq \|x' - x\|_2 \|y'\|_2 + \|x\|_2 \|y' - y\|_2.$$

Rounding the products contributes at most  $\sqrt{N} 2^{-70k}$ . The stored vector therefore has error at most  $2^{-30k}$  and norm at most  $2^{12k}$ . On this input the adjoint transform introduces at most  $2^{-40k}$  further error. Compute  $\sqrt{S} \leq 2^{k/2}$  to absolute error  $2^{-70k}$  by an integer square root in  $\text{poly}(k)$  bit steps. Even after scaling the existing errors by  $\sqrt{S}$ , multiplying by this rounded scalar and rounding each entry, the final Euclidean error is less than  $1/2$ . All operands and temporary exact products fit in  $O_\rho(k)$  bits. Rounding the real part of each valid entry to the nearest integer now returns every convolution coefficient exactly. The bounded initial range of input lengths again admits direct multiplication.

After inverse CRT, scan the valid addresses in increasing mixed-radix rank. Each coefficient is less than  $h2^{2b}$ . Add the incoming carry, emit the low  $b$  bits, and pass the remaining high bits to the next coefficient. This recurrence keeps the carry within  $O(k)$  bits. Reverse the digit stream and trim or pad leading zeros to write exactly  $2n$  bits in most-significant-first order. These scans cost  $O(Nk)$ .

**Time and visited cells.** Parameter generation, trial division, and construction of the local permutation and phase tables take  $\text{poly}_\rho(k)$  steps. The full coefficient streams are generated as in Lemma 5.2. Each of the three transforms has  $O(\log k)$  layers. A record permutation or selected Walsh layer fits Equation (5.1). A phase layer, including its streamed coefficients, and the pointwise product each cost  $O_\rho(Nk \log(2+k)) + \text{poly}_\rho(k)$  steps. Holding a full stream while another input is processed costs  $O_\rho(Nk)$  steps for each copy or rewind. The  $O(\log k)$  factor for the number of layers is absorbed by the polylogarithmic factor in Equation (5.1). The number of tapes and the alphabet depend only on  $\rho$ .

<!-- page 27 -->

A constant number of full streams occupy  $O_\rho(Nk)$  cells. These include the two alternating prefix streams for the phase tables. The permutations of Lemma 3.3 sort at most  $N$  exceptional records with  $O(k)$ -bit destination keys. Their stream storage is  $O_\rho(Nk)$ , and their interchanges have linear space by Theorem 2.1. The Walsh layers visit  $O_\rho(Nk)$  cells by Lemma 4.1. The remaining parameter and short-word computations visit  $\text{poly}_\rho(k)$  cells by their time bounds. All work areas begin at marked positions and are reused after the heads return. Hence the union of the visited cells on all tapes has size  $O_\rho(Nk) + \text{poly}_\rho(k) = O_\rho(n)$ . Finally  $Nk = \Theta(n)$  and  $k = \Theta(\log n)$ . Our choice  $\rho < 1/2 + \epsilon$  absorbs the remaining powers of  $\log k$  in the time bound. This proves Theorem 5.1.

<span id="page-26-0"></span>

## 6 One machine for all exponents

Theorem 5.1 gives a multiplier for each exponent above 1/2. Choosing a better exponent may change its program, the number of tapes and the constant in its space bound. To prove Theorem 1.1 we construct one machine with a fixed number of heads and a fixed linear bound on the cells they visit. It runs a sequence of correct multiplication programs under time limits. Alongside each program it tries several operand lengths, so that even a program with a large space constant can succeed within the common space bound.

## 6.1 Constructing the candidate programs

For  $j \geq 1$  take the target exponent  $\theta_j = 1/2 + 1/(j + 2)$  in Theorem 5.1. Choose rational intermediate exponents with strict slack. We need a generator that, given  $j$ , constructs the corresponding finite templates and determines how much precision to use at any input length.

Finding the templates. The repair, Fourier and binary templates of [47, Sections 4 and 5, including Section 5.5], and the interchange template of Section 2, are built from finite sets, integer polynomials and linear algebra over explicitly presented rings or fields. Failing offsets can be enumerated, rational bases computed by elimination, and radix primes tested against the finite lists of numerators and denominators. Thus each completed construction supplies a definite list of instructions, widths and recursive calls. Enumerate the integer template parameters, interleaving the searches if necessary. Accept a construction when its call counts meet the strict inequalities in the two recursions. Raising to integer powers decides a comparison between a positive rational and a rational power of a positive integer. The existence proofs guarantee termination for every j.

For a given input length the generated program tries the trial divisions and checks the volume, coprimality and padding conditions of Equation (5.2). It verifies the space for borrowed coordinates and for row padding in a Walsh layer, and the digit-width bound  $b \leq 4k$  used in the precision estimates. Here  $N = 2^k$  is the padded number of numerical records. The direct splits of Section 3 apply at small address widths. Use schoolbook multiplication at degenerate lengths or if any required shape test fails. For a fixed  $j$  the asymptotic estimates prove that the fast construction applies at every sufficiently large length. The program can therefore handle short inputs without having to compute a cutoff from a prime-gap estimate.

Certifying enough precision. We describe how the program obtains its working widths from the finite description and the accepted data shape. At a pointwise instruction in the

<!-- page 28 -->

Walsh template, the sum of the absolute matrix entries bounds the operator norm on its live row registers. Include the identities on retained registers and take the maximum over the finite coefficient table. Copies and merges have bounds from their finite multiplicities. A permutation or a completed normalized child transform has norm one. Choose an integer  $C_j \geq 2$  that bounds the product of all the one-level instruction bounds, each enlarged to at least one, including the base case and the direct butterfly.

For template arity  $M \geq 2$  the recursion depth is at most  $d = 1 + \lceil \log_M(1 + k) \rceil$ . To propagate an error between two internal instructions, follow their paths to their common ancestor. Each path costs at most  $C_j^d$  in gain, and the instructions at the ancestor cost at most  $C_j$ . The same  $C_j^{2d+1}$  bound works across consecutive pieces since each completed piece is unitary. The number of array instructions is polynomial in  $1 + k$  with computable exponent, by fixed branching and logarithmic depth. Enumerating these instructions takes  $\text{poly}_j(1 + k)$  setup time. It gives explicit polynomial bounds on both individual gains and the sum of gains for propagated faults.

At the boundaries of the transforms use a norm cap at least two above the ideal Euclidean norms obtained from the digit bound, unitarity, the final scale  $\sqrt{S}$  and  $\|v \odot w\|_2 \leq \|v\|_2 \|w\|_2$ . The cap is  $2^{O(k+1)}$  on the accepted shapes. For a fractional grid  $2^{-P}$ , an error in a coefficient costs its absolute size times the operand norm. Coordinate rounding costs at most  $2\sqrt{N'} 2^{-P}$  in a stream of  $N' = O_j(N)$  padded records. Within a layer use the boundary cap times the computed gain, allowing one extra unit of internal Euclidean error. The roots and square roots in Section 5 give certified local tables. In a product of at most  $k$  phases, each with coefficient and rounding errors at most  $2^{-P}$ , the total coefficient error is bounded by  $2k(1 + 2^{-P})^k 2^{-P}$ . Taking  $2^P \geq 2k$  makes the parenthesized power at most two.

Multiply each local error bound by the corresponding propagation gain and sum. At the boundary of a completed linear layer the incoming discrepancy carries through with unit gain. At the one coordinatewise product, twice the norm cap bounds the gain from the larger of the two input discrepancies. Include the final scaling by  $\sqrt{S}$ . These operations give an integer majorant  $H_j(k) = 2^{O_j(k+1)}$  for the coefficient of  $2^{-P}$  in every error bound, including the internal errors of a layer executed on its represented input. Take

$$2^P > 8H_j(k) + 2k$$

and allow enough fractional bits to encode the fixed dyadic coefficients exactly. Take the integer width from the computed magnitude bounds, including the extra unit. Induction through the instructions now preserves the caps. Each internal discrepancy from the exact layer on its represented input is less than one, and the discrepancies at completed boundaries are less than  $1/4$ . Rounding the final coefficients gives the exact product. The working widths are  $O_j(1+k)$ , with the polynomial setup and time orders of Section 5. The calculation uses actual instruction counts, so it also certifies short accepted shapes.

## 6.2 Using a common number of tapes

At a template node the live streams are aligned arrays. Encode the finitely many roles of a fixed candidate as tracks of one sequence of records. To replace a track, scan its data to scratch, compute its new entries and merge them back by a scan. Several tracks can be accumulated successively. To split into finitely many residue classes, scan out one class at a time and mark its positions for the return merge. This serializes the fixed fanout in the

<!-- page 29 -->

radix streams. Elementary scalings and earlier-field controlled translations in an ordered affine map use the bounded number of fields, counters and rotation streams of a single elementary operation. Any fixed split or merge inside it can be serialized in the same way. The comparisons for the spectral table in Section 2.4 produce a binary mask on the role tape, one comparison at a time.

The resulting scans at a node cost  $O_j(V)$  for its local bit volume  $V$ . For a columnwise Walsh address selector, extract the finitely many address slots in separate passes. Merge each slot with the successive column tuples to append its bit to each tuple. A sequential pass then computes the selector. This takes  $O_j(k)$  per address, within the record-processing budget.

Before a recursive call, extract its single input stream. Park the other live tracks and the return descriptor at the end of a stack tape. A full-volume reserve descent of interchange parks only the descriptor. Restore the frame from that same end on return and merge the child’s output. All the extra scans belong to the parent and occur only a fixed number of times there. In particular the child receives its original volume, so the coefficients of the recursive costs in the interchange and Walsh bounds are preserved. A symbol of a fixed candidate alphabet can be carried as a fixed-length binary block during interchange.

Sorting, table iteration, arithmetic in a record, reversal and output use a bounded number of streams. The candidates share the fixed short-integer multiplier. Together with the track processors and end-access stacks these routines use a common number  $K$  of physical tapes over one fixed alphabet. The preceding construction therefore generates correct  $K$ -tape programs  $A_j$  with

$$T_j(u) = O_j(u(1 + \log u)^{\theta_j})$$

time on two u-bit operands. A fixed interpreter can simulate each candidate with one coded work tape per head and one tape for the transition list. For fixed j, scanning that list and updating the tapes take constant time per step. Generating the program is a constant setup cost for that j.

Let  $c_j(u+1)$  bound the physical cells visited by a complete interpreted run, including generation. Such a constant  $c_j$  exists by the fixed-template space bounds. The serialization uses a constant number of copies of each stream for fixed  $j$ , stores the same parent frames, and adds a finite program description. The schedule below never needs the value of  $c_j$ .

## 6.3 Scheduling within linear space

Mark a distance n + O(1) on either side of the origin of each candidate work tape, once in O(n) time. Abort a run if it reaches beyond its marked region, even during program generation. Maintain the original inputs, the tentative answer and the scheduling data on separate tapes of fixed linear capacity.

An attempt chooses a program index  $j \geq 1$  and a chunk count  $r = 2^k$ ,  $k \geq 0$ , with  $r \leq n$ . Skip larger counts. With  $u = \lceil n/r \rceil$ , left-pad each input to  $r$  digits in base  $2^u$ . Generate  $A_j$  and use it for the  $r^2$  digit products, one at a time. Accumulate the shifted products in  $2ru \leq 4n$  bits and discard the leading padding on output. Only an attempt that completes all these operations returns a result. Clear and reuse the visited candidate work area between calls. For fixed  $r$ , gathering the operands by sequential scans, positioning the additions and propagating carries cost  $O_r(n)$  in total. The loop counts and shifts use  $O(1 + \log n)$  bits. Unary position marks or amortized binary counters suffice during the scans.

<!-- page 30 -->

For each  $j$ , some fixed power of two  $r > 2c_j$  makes a digit multiplication fit within the marked tapes at every sufficiently large  $n$ , including its setup. That attempt runs to completion in time

$$O_{j,r}(n + r^2 u(1 + \log(2u))^{\theta_j}) = O_{j,r}(n(1 + \log n)^{\theta_j}).$$

All attempts, including ones that time out or cross a mark, share the same absolute O(n) bound on visited cells.

Use a weighted schedule as in universal search [37]. Number the pairs  $(j, k)$  in computable diagonal order, reserving index 1 for a schoolbook multiplier with its own fixed linear space allowance. In round  $s = 1, 2, \dots$ , restart the first  $s$  attempts in turn. Give index  $i$  at most  $2^{s-i}$  actual steps and stop at the first completed output. Decoding the pair, generating its candidate, copying operands and accumulating the tentative result all count against the budget. A clock for  $2^a$  steps is a binary counter with its head at the low end. Marking the highest nonzero bit detects exhaustion. Over  $v$  ticks the decrements and head returns cost  $O(a + v + 1)$  in total by summing the borrow lengths, including the initial decrement. At an abort or timeout, erase the visited scratch and tentative output and rewind the heads. Frontier marks track the visited intervals, so cleanup costs time proportional to the work of the attempt and its clock setup. The outer space marks stay in place across rounds.

The whole of round  $s$  costs  $O(2^s)$ , including the polynomial overhead in  $s$  for its clocks and control. Schoolbook multiplication terminates in  $O(n^2)$  steps, so the last round has  $s = O(1 + \log n)$ . All clocks and scheduling data fit within the claimed space bound. For a fixed successful attempt of index  $i$  taking  $t$  steps, round  $i + \lceil \log_2(t + 1) \rceil$  allows it to finish. The sum of all round costs up to that point is  $O(2^i(t + 1))$ , in addition to the one initial  $O(n)$  scan. For every  $j$  a fixed index has time  $O_j(n(1 + \log n)^{\theta_j})$  at sufficiently large  $n$ . Since  $\theta_j \downarrow 1/2$ , this one machine has the time bound  $n(1 + \log n)^{1/2+o(1)}$  and visits  $O(n)$  cells, proving Theorem 1.1.

## 6.4 Quotients and square roots

<span id="page-29-0"></span>**Corollary 6.1** (Exact division and integer square root). *On the finite-alphabet multitape model of Theorem 1.1, each of the following tasks has a single deterministic machine running in worst-case time  $m(1 + \log m)^{1/2+o(1)}$  with  $O(m)$  visited cells. For two  $m$ -bit integers  $a, b$  with  $b > 0$ , division returns  $\lfloor a/b \rfloor$  and  $a \bmod b$ , each in  $m$  bits. For an  $m$ -bit integer  $a$ , square root returns  $\lfloor \sqrt{a} \rfloor$  in  $m$  bits. Leading zeros are allowed.*

*Proof.* Use Newton's classical reductions [12], as for the earlier tape multiplier [45, Section 10 and Corollary 2]. At each stage the number of accurate bits doubles. The same machine from Theorem 1.1 performs all the multiplications. For each fixed  $\eta > 0$ , its cost on  $u$ -bit inputs is  $O_\eta(B_\eta(u))$ , where  $B_\eta(u) = u(1 + \log u)^{1/2+\eta}$ . Neither Newton routine takes  $\eta$  as input.

*Reciprocal.* Normalize the divisor as  $b = 2^h c$  with  $1 \leq c < 2$ . The update  $x \leftarrow x(2 - cx)$  squares the residual  $1 - cx$  in exact arithmetic. Truncate  $c$  to  $t$  fractional bits and round down each of the two products to this precision. When  $|1 - cx| \leq 1/2$ , the new absolute residual is at most

$$(1 - cx)^2 + 6 \cdot 2^{-t}.$$

The truncation contributes at most  $cx^2 2^{-t}$  and the product roundings at most  $(cx + c)2^{-t}$ . Here  $cx^2 \leq 9/4$  and  $cx + c \leq 7/2$ . The seed  $x = 5/8$  has residual at most  $3/8$ , so one step

<!-- page 31 -->

at  $t = 6$  gives residual below  $1/4$ . Given residual at most  $2^{-j-1}$ , take  $j' = \min(2j, P)$  and  $t = j' + 5$  for target precision  $P$ . The new residual is at most  $2^{-2j-2} + 6 \cdot 2^{-j'-5} < 2^{-j'-1}$ .

*Square root.* For a positive radicand write  $a = 2^{2e}c$ ,  $1 \leq c < 4$ . Start with  $x = 3/2$  and update  $x \leftarrow (x + c/x)/2$ . Its exact error is  $(x - \sqrt{c})^2/(2x)$ . In the range  $1/2 \leq x \leq 5/2$  the reciprocal routine, after a binary shift to normalize  $x$ , gives  $1/x$  to absolute error at most  $2^{-t}$  at target  $t$ . Indeed the residual is at most  $2^{-t-1}$  and  $1/x \leq 2$ . Truncating  $c$ , multiplying by the approximate reciprocal and rounding the average change the update by at most  $(9/2)2^{-t}$ . The quotient error is at most  $(1 + 4 + 2)2^{-t}$  before averaging. At  $t = 6$  the first step has error at most  $1/12 + (9/2)2^{-6} < 1/4$ . The same capped doubling schedule now preserves  $|x - \sqrt{c}| \leq 2^{-j-1}$  and keeps  $x$  in  $[3/4, 9/4]$ .

Use P = 2m + 4 in each routine, handling a zero dividend or radicand by a scan. Multiplying the normalized reciprocal by a and applying the binary scale gives an approximation to a/b with error less than 1/4. The rescaled root also has error less than 1/4. Take the floor and correct by at most one, testing the candidate against the input by exact multiplication and comparison. For division this also supplies the remainder.

Make a copy of the normalized input in one scan so that a stage of precision  $t$  reads only its own prefix. A reciprocal stage uses two  $O(t)$ -bit products, and a root stage uses one reciprocal computation and one additional product of that size. The sum of the precisions is  $O(P)$ . Since  $B_\eta(t)/t$  is nondecreasing, summing the reciprocal stages gives  $O_\eta(B_\eta(P))$  time. Applying this bound to the internal reciprocal calls and summing the root stages gives the same time. The initial scans, final products, corrections and linear output padding fit this budget. The fixed scratch tapes are reused at bounded call depth, and the total precision allocated along a call is  $O(m)$ . Rewinding and clearing each scratch area cost at most the time spent visiting it. The two routines accordingly visit  $O(m)$  cells.  $\square$ 

<span id="page-30-0"></span>**Corollary 6.2** (Lower bounds for division and integer square root). *Assume variable-count Weak ETH. Every fixed deterministic multitape machine computing either the quotient of two  $m$ -bit integers with positive divisor or the floor square root of an  $m$ -bit integer takes worst-case time  $\Omega(m\sqrt{\log m})$  at every sufficiently large  $m$ . The constant and threshold may depend on the machine.*

*Proof.* Brent proved linear equivalences among the corresponding operations at multiple floating-point precision [13, Theorem 3.1]. Here shifts and additions give reductions to exact integer operations at a prescribed length. Fix  $0 \leq r < 20$ . On  $k$ -bit inputs  $x, y$  set  $m = 20k + r$  and  $B = 2^{3k+7}$ , padding every argument of a division or square-root call to exactly  $m$  bits.

For division, one call yields

$$\left\lfloor \frac{Bx^2}{B-y} \right\rfloor = xB+xy, \quad 0 \leq \frac{xy^2}{B-y} < 1.$$

Subtracting the shift  $xB$  gives the product. For square root, let  $t$  be one of  $x, y, x + y$ . A call on  $B^4 + 4tB^3$  returns  $W = B^2 + 2Bt - 2t^2$ . Indeed  $0 \leq t < 2^{k+1}$  gives  $B > 8t^3$  and  $W \geq B^2$ , so

$$0 \leq B^4 + 4tB^3 - W^2 = 8Bt^3 - 4t^4 < 2W + 1.$$
Subtracting  $W$  from  $B^2 + 2Bt$  and shifting recovers  $t^2$ . The three squares yield  $2xy = (x + y)^2 - x^2 - y^2$ .

<!-- page 32 -->

For  $k \geq 4$  the largest square-root argument is less than  $2B^4 = 2^{12k+29} \leq 2^m$ , and both division arguments also fit. Constructing these arguments and extracting the result uses  $O(m)$  tape steps. If  $D(m)$  denotes the worst-case time of the given machine, each fixed  $r$  thus gives a multiplier with time  $O(D(20k + r) + k)$ , using schoolbook multiplication for  $k < 4$ . Theorem 1.2 applied to these twenty fixed multipliers gives the assertion on every residue class. Taking the smallest constant and the largest threshold gives the bound at every sufficiently large  $m$ .  $\square$ 

<span id="page-31-0"></span>

## Part II

# The conditional lower bound

<span id="page-31-1"></span>

## 7 Why Weak ETH rules out spectral expansion

Transposition sends each bit from its input row to its output column. A short tape computation would implement all these transfers with a bounded-degree network. To rule this out we will place the vertices in a metric space where the network edges are short and the row-to-column distances are typically large. The issue here is the existence of such placements. Uniform expansion in the relevant metrics would instead allow a deterministic algorithm to decide 3-SAT with a power saving in the number of variables.

### 7.1 Wire costs and expansion

In a rational tensor network each edge of width  $q$  carries a string of  $q$  bits. A vertex table assigns a rational coefficient to each tuple of incident strings and external indices. To contract the network, fix the external indices, multiply the table entries, and sum over all internal strings. A network with no external indices is *closed*. A *bit network* has width one on every edge.

The metric records the cost of sharing information. In the tensor language, a wire is equality of two external labels. A one-bit wire allows the joint labels  $(0, 0)$  and  $(1, 1)$ , each with coefficient one. To obtain a metric, take tensors over  $\mathbb{Q}$  at a finite set of at least two sites. A spectral point in Strassen's asymptotic spectrum takes nonnegative real values, preserves zero, one, direct sums and tensor products, and is monotone under a linear map at each site [54]. Its base-two logarithm, with a positive normalization, is a *price*. The prices of one-bit wires give a pseudometric on the sites. Thus a  $q$ -bit wire between two sites at distance  $d$  costs  $qd$ .

We use the class  $\mathcal{X}$  of complete CAT(0) spaces carrying compatible spectral prices for rational tensors on all finite subsets, with their distances given by the wire prices. Every finite spectral wire pseudometric occurs in a member of  $\mathcal{X}$  after sites at distance zero are identified. Rescaling prices and distances together is allowed [48, Sections 2 and 2.3, Theorem 4.3]. Place each vertex  $u$  at  $x_u$  in a member of  $\mathcal{X}$ . Applying the vertex tables as local maps to the product of the edge wires gives the contraction. Tables at coincident sites can be applied jointly. It follows by monotonicity and additivity of the price that any product of equality wires obtained in this way costs at most

$$\sum_{e=uv} q_e d(x_u, x_v).$$

<!-- page 33 -->

For r copies the right-hand side is multiplied by r, even when the local maps act jointly on all copies. If all vertices coincide, every wire costs zero.

Characteristic zero admits ports when there are symmetric regular multigraphs of arbitrarily large order, with a common bound on their degrees, and a constant C such that

$$\mathbb{E} d(x_U, x_V)^2 \leq C \mathbb{E} d(x_I, x_J)^2$$

for every placement of every such graph in X . Here U, V are independent uniform vertices and (I, J) is a uniform directed arc, with a diagonal arc counted once in the degree. This is the nonlinear Poincaré inequality for the wire metrics, which depend only on the characteristic [48, Definition 11.1].

<span id="page-32-0"></span>**Theorem 7.1** (Expansion and 3-SAT). *If characteristic zero admits ports, then for some  $\delta > 0$  a deterministic algorithm decides 3-SAT on  $v$  variables in  $2^{O(v^{1-\delta})}$  bit operations times a polynomial in the input length. In particular, under variable-count Weak ETH, characteristic zero does not admit ports.*

*Proof.* Suppose characteristic zero admits ports. By the enumerable contraction theorem [49, Theorem 13.1], there is  $0 < \eta < 1$  such that a closed bit network of volume  $s$  (vertices plus edges) and maximum degree at most  $s^{1/20}$  can be contracted deterministically in  $2^{O(s^{1-\eta})}$  bit operations plus the time for that many local entry queries when its entries are integers of polynomial bit length. The topology determines an enumerable formula with fixed rational constants. For the clause and equality tables below, each query takes constant work given its arguments.

A general 3-CNF can have order  $v^3$  clauses. To get a power saving in  $v$ , we branch into formulas of smaller volume by sunflower sparsification [34]. Choose a fixed rational  $0 < \alpha < 1/4$  so small that  $(1 + 4\alpha)(1 - \eta) < 1$ . Put  $r = \lceil v^\alpha \rceil$  and  $R = r^2$ , taking  $v \geq 2$ . Remove tautologies and duplicate literals, and handle an empty clause directly. Regard each remaining clause as a set of literals. At the outset and after every branch discard duplicate clauses and strict supersets of other clauses.

At each node choose the first applicable rule below, breaking ties canonically. Each rule selects clauses with a common center and pairwise disjoint, nonempty remainders, the petals. 1. If a literal occurs in at least r two-literal clauses, take r of them with that literal as center.

2. If a pair of literals occurs in at least  $R$  three-literal clauses, take  $R$  of them with that pair as center.
3. If a literal occurs in more than  $2R^2$  three-literal clauses, choose  $R$  of them with that literal as center and disjoint two-literal petals. A petal excludes at most  $2R$  candidates since the preceding rule does not apply, so greedy selection suffices.

One child adds the center as a clause. The other adds every petal as a clause. An assignment satisfying the parent either satisfies the center or must satisfy every petal. Both children imply the parent. Each new clause is a strict subset of a selected clause, so no existing clause is contained in it. The new petals are disjoint and hence all survive simplification.

Consider a root-to-leaf path. At most 2v unit clauses are added, since each persists. The initial run of the first rule adds only units. After that run, each literal belongs to fewer than r pairs. Subsequent branches on triples can add one pair or a set of disjoint pairs, so they

<!-- page 34 -->

raise each pair degree by at most one. The first rule has priority and only deletes pairs. Thus pair degrees stay at most  $r$ . At any node after the initial run there are  $O(vr)$  surviving pairs, and each subsequent unit can delete at most  $r$  of them. Only units delete pairs, so the total number of new pairs along the path is  $O(vr)$ . Each step adds a unit or a pair, giving depth  $O(vr)$ . Taking the child that adds all petals consumes at least  $r$  new units or  $R$  new pairs. Such a choice occurs only  $O(v/r)$  times. Recording the depths of these choices determines the leaf, hence there are at most  $2^{O((v/r) \log v)}$  leaves. Finding the branches and simplifying at each node take polynomial time in the input length.

At a leaf the three rules all fail, so there are  $O(vR^2)$  clauses. Construct a closed bit network with a clause indicator at each clause and a tree of ternary equality tables to distribute each variable to its occurrences. For each unused variable, a wire joining two all-ones unary tables supplies its two possible values. Every assignment has a unique compatible labeling of the copy wires, and the product of the indicators tests all clauses. Its contraction is therefore the number of satisfying assignments of this leaf. The network has degree at most three and volume  $O(v^{1+4\alpha})$ . For volumes too small to meet the degree hypothesis, direct contraction costs a constant.

Accept if any leaf contraction is positive. The logarithm of the total running time, apart from the polynomial input factor, is at most

$$O\left(v^{1-\alpha} \log v + v^{(1+4\alpha)(1-\eta)}\right).$$

Taking  $0 < \delta < \min\{\alpha, 1 - (1 + 4\alpha)(1 - \eta)\}$  gives the claimed bound, which variable-count Weak ETH excludes.  $\square$ 

For the tape lower bound we use the quantitative consequence of nonexpansion from [49, Theorem 4.2]. Under Weak ETH, for a regular graph on  $P \geq 2$  vertices of fixed positive degree, the Poincaré constant valid for all placements in  $\mathcal{X}$  must grow at least as  $\log P$ , up to a degree-dependent factor. One can therefore choose a placement with mean squared distance one between independent vertices and mean squared distance  $O(1/\log P)$  along an edge. Lemma 8.2 applies this fact to the graph of a tape computation and controls distances to the row and column terminals.

<span id="page-33-1"></span>

## 8 The cost of partial transposition

Transposing a binary matrix makes each input bit available at a new place. Bit  $(i, k)$  enters with row  $i$  and leaves with column  $k$ . On tapes the heads can decide where to move from the data they have already seen. Fixing their movements at a coarse resolution gives a small network, but only for the inputs that follow those movements. We first bound the size of a network that transposes correctly on even an exponentially small set of inputs.

<span id="page-33-0"></span>**Theorem 8.1** (Partial transposition). *Assume Weak ETH and fix  $0 \leq \rho < 1 - 1/\sqrt{2}$ . Let a rational tensor network have maximum degree  $D$  in edge bundles, each of width at most  $DN$  bits. Give its  $N$  input row strings and  $N$  output column strings of length  $N$  distinct terminals. Suppose that on a fraction at least  $2^{-\rho N^2}$  of all binary  $N \times N$  inputs, fixing the row strings gives a nonzero scalar multiple of the basis vector for the transposed output. Then the network has  $\Omega_{D,\rho}(N \sqrt{\log N})$  vertices for every sufficiently large  $N$ .*

<!-- page 35 -->

Two estimates give the bound. The first places the network so that the cost of its edges falls by a factor of order  $\sqrt{\log N}$  compared with that of typical row-to-column wires. The second turns the entropy of the successful inputs into a lower bound on the cost of those wires.

## 8.1 Charging the wires of a small network

Represent a shared string of  $q$  bits by a wire of width  $q$ . Place the vertices of the network in a spectral space from Section 7. The price of each wire is its width times the distance between its ends. If  $q_e$  is the width of edge  $e$ , the total supply price is

<span id="page-34-4"></span>
$$S = \sum_{e=uv} q_e d(x_u, x_v). \quad (8.1)$$

We need a placement with three properties. The network edges must be short, typical row and column terminals must be far apart, and there must be a central point from which we can identify the chosen input rows at moderate cost. We normalize the typical terminal distance to one.

<span id="page-34-0"></span>**Lemma 8.2** (Short edges and distant terminals). *Assume Weak ETH. Let a multigraph have  $P_0$  vertices, maximum degree  $D$ , and edge widths at most  $Db$ . For all sufficiently large  $P_0$  there is a placement in some  $X \in \mathcal{X}$  and a point  $o \in X$  with the following properties. Write  $P$  for the least power of two at least  $P_0$ . All constants below depend only on  $D$ .*

<span id="page-34-3"></span><span id="page-34-2"></span><span id="page-34-1"></span>
$$S \leq C_D b P / \sqrt{\log P}, \quad (8.2)$$

$$\mathbb{E}_{a \in A, t \in B} (d(x_a, x_t) - 1)^2 \leq C_D P / (N \log P), \quad (8.3)$$

$$\sum_v h_v d(x_v, o) \leq \frac{1}{\sqrt{2}} \sum_v h_v + C_D \left( \frac{P}{\log P} \sum_v h_v^2 \right)^{1/2}. \quad (8.4)$$

Here  $A, B$  are any two lists of  $N$  vertices distinct within each list, the draws from the two lists are independent and uniform, and  $h_v \geq 0$  are arbitrary. In particular, when  $P = O(N \sqrt{\log N} P_0)$ , the mean absolute deviation in (8.3) is  $o(1)$ . If also  $\max h_v = O(b)$  and  $\sum h_v = O(Nb)$ , the error in (8.4) is  $o(Nb)$ . These bounds are uniform over the lists, and the weights with the indicated bounds.

*Proof.* Add vertices to reach  $P$  and superimpose a scalar expander on all  $P$  vertices, of fixed degree and with a fixed spectral gap [23, 31]. Add diagonal arcs to make every degree equal to a fixed power of two  $d_0 \geq 2$  depending only on  $D$ . Each nonloop edge gives two reverse arcs, and each diagonal arc counts once. Under Weak ETH (Theorem 7.1), the logarithmic obstruction [49, Theorem 4.2], based on nonlinear spectral calculus [40], applies to  $\mathcal{X}$  (a class of Hadamard spaces without ports). It says that the best uniform Poincaré constant of this graph over  $\mathcal{X}$  (in the squared form) is at least  $c_{d_0} \log P$ . Thus for  $P$  large some placement in a rescaled space has

$$\mathbb{E}d(x_U, x_V)^2 = 1, \quad \mathbb{E}d(x_I, x_J)^2 = O_D(1/\log P).$$

Here  $U, V$  are independent uniform vertices and  $(I, J)$  a uniform directed arc of the augmented graph. Its  $d_0 P$  arcs include the original edges. Multiplying their mean length by  $d_0 P$  and by

<!-- page 36 -->

the maximum width  $Db$  gives (8.2) by Cauchy–Schwarz. The scalar Poincaré inequality on the expander subgraph now gives, for every real 1-Lipschitz  $f$  on  $X$ ,

<span id="page-35-0"></span>
$$\mathrm{Var} f(x_U) \leq C_D/\log P. \quad (8.5)$$

In particular, the bound holds for distance to any fixed point and for  $g(x) = \mathbb{E}d(x, x_U)$ . The conditional variance formula, applied first with  $V$  fixed and then to  $g(x_V)$ , gives  $\mathrm{Var} d(x_U, x_V) = O_D(1/\log P)$ . Since the second moment is one, the mean  $\mu$  is  $1 + O_D(1/\log P)$ .

A list of  $N$  distinct vertices has uniform density  $N/P$ . Consequently its average of a nonnegative function is at most  $P/N$  times the average over all vertices. For every  $t$  we therefore have  $\mathbb{E}_{a \in A}(d(x_a, x_t) - g(x_t))^2 \leq C_D P/(N \log P)$ . The same bound holds for  $\mathbb{E}_{t \in B}(g(x_t) - \mu)^2$ . Adding these deviations in  $L^2$  proves (8.3).

Take  $o$  to be the barycenter of the uniform distribution on the  $P$  points. In a complete CAT(0) space the mean squared distance to a finite distribution has a unique minimizer  $o$ , and its value at  $y$  exceeds its minimum by at least  $d(o, y)^2$ . Both facts follow from strong convexity along geodesics, first on midpoints of a minimizing sequence and then along the segment from  $o$  to  $y$  [14, 55]. Averaging the inequality at  $y = x_V$  gives  $2\mathbb{E}d(x_U, o)^2 \leq 1$ . Apply (8.5) to  $d(\cdot, o)$  and extend the weights by zero to the added vertices. Cauchy–Schwarz bounds the weighted deviations from the mean by the last term of (8.4).  $\square$ 

## 8.2 Turning successful inputs into independent wires

On a good input each bit of an array appears at two prescribed terminals. The bits need not be independent, and the network may produce an incorrect output on other inputs. To charge a price for the bits that do appear, allow a central source at  $o$  to select the local tables for a good input. A *pin* is the index of one such choice at a vertex, incorporating all choices at that vertex. Lemma 8.3 charges for transmitting the pins and credits each terminal pair with the new information in its bit. Write  $H$  for Shannon entropy in bits.

<span id="page-35-1"></span>**Lemma 8.3** (Entropy at paired terminals). *Let a network have pairs of indicated vertices (terminals)  $(a_j, t_j)$ ,  $1 \leq j \leq L$ , and let  $W = (W_1, \dots, W_L)$  be a random binary vector. For each  $w$  in its support, suppose pins  $C_v(w)$  at the vertices make the contracted tensor over the rationals equal to a nonzero scalar multiple of*

$$\bigotimes_{j=1}^L ((e_{w_j})_{a_j} \otimes (e_{w_j})_{t_j}).$$

*For every placement in  $X \in \mathcal{X}$ , every  $o \in X$ , and every ordering of the coordinates, numbered in that order, we have*

<span id="page-35-2"></span>
$$\sum_{j=1}^L H(W_j \mid W_1, \dots, W_{j-1}) d(x_{a_j}, x_{t_j}) \leq S + \sum_v H(C_v(W)) d(o, x_v). \quad (8.6)$$

*Proof.* To apply the price comparison we must extract a product of independent equality wires. Over many uses the two endpoints of pair  $j$  see the same binary column. We assign a label to that column so that the labels can be chosen independently, at a rate approaching the conditional entropy of coordinate  $j$ .

<!-- page 37 -->

It suffices by continuity to treat a rational probability law  $p$  on the given support. Take the tensor product of  $r$  copies of the network, allowing joint local maps at each vertex, and take  $r$  through multiples of a common denominator of  $p$ . We use arrays of  $r$  payloads having joint type  $p$ , meaning that each  $w$  occurs exactly  $rp(w)$  times. The number of possible  $j$ th columns compatible with a fixed prefix of the prescribed type is

$$M_j = \prod_{u \in \{0,1\}^{j-1}} \left( \begin{array}{c} r p(W_{<j} = u) \\ r p(W_{<j} = u, W_j = 1) \end{array} \right).$$

Each such extension still has the prescribed prefix type and can be continued to a full array. The type-counting estimate gives  $r^{-1} \log M_j \rightarrow H(W_j \mid W_{<j})$  [20, Theorem 11.1.3].

We need a map of the  $j$ th column alone, since its endpoints see only that column. Put  $\ell_j = \max(0, \lfloor \log(M_j/r^2) \rfloor)$ . There is a coloring of the binary  $r$ -columns by  $2^{\ell_j}$  colors such that every compatible prefix admits every color as an extension. Indeed, if  $\ell_j > 0$ , independent uniform colors miss a given color among the  $M_j$  extensions with probability at most  $\exp(-r^2)$ . There are at most  $2^{r(j-1)}$  prefixes and  $2^r$  colors, so the union bound applies for large  $r$  with  $L$  fixed. For  $\ell_j = 0$  the claim is immediate. Choosing columns successively, every tuple of colors has a preimage array of type  $p$ . Fix one such array for each tuple.

We now supply exactly the arrays selected by these labels. At  $v$  each array determines a stream of  $r$  pins whose type is the law of  $C_v(W)$ . There are at most  $2^{rH(C_v(W))}$  such streams, so a wire of  $\lceil rH(C_v(W)) \rceil$  bits from a new vertex at  $o$  can supply its index. A basis index for a stream  $(c_1, \dots, c_r)$  selects at  $v$  the tensor product of its  $r$  prescribed local tables. This defines a linear local map by extension from the basis indices. At  $o$  form the sum, over the color tuples, of the basis vectors for their joint pin indices. Distinct selected arrays give distinct pin streams somewhere in the network, because the pins determine every displayed bit. Each selected array has the same output scalar  $c_* = \prod_w c(w)^{rp(w)}$ , where  $c(w) \neq 0$  is the one-copy scalar. Divide the tensor at  $o$  by  $c_*$ . Applying the coloring map at both ends of every column now gives each possible tuple of labels exactly once, with coefficient one. The output is therefore the product of  $\ell_j$ -bit equality wires between  $a_j$  and  $t_j$ .

The original edges have total cost  $rS$ . Including the wires from  $o$ , the cost comparison using (8.1) reads

$$\sum_j \ell_j d(x_{a_j}, x_{t_j}) \leq rS + \sum_v \lceil rH(C_v(W)) \rceil d(o, x_v).$$

Divide by  $r$  and let  $r$  tend to infinity.  $\square$ 

### 8.3 The price gap for partial transposition

*Proof of Theorem 8.1.* Write  $n = N^2$  and  $A_i, B_k$  for row and column terminals. Take  $W$  uniform on the good arrays. At terminal  $A_i$ , pin its row and copy it to both the input and fresh external indices there. The resulting tensor has a pair of external copies of every bit of  $W$ , at its row and column (Figure 4). It suffices to consider networks with  $P_0 \leq N\sqrt{\log N}$  vertices.

In the placement of Lemma 8.2 with  $b = N$  the error in pricing all  $N^2$  terminal-pair distances at one unit, in any sum with weights in  $[0, 1]$ , is  $o(n)$ . Thus the left side of (8.6) is  $H(W)$  up to  $o(n)$  by the chain rule. Since row entropies are at most  $N$ , we can use (8.4) on

<!-- page 38 -->

the right side at a cost of  $\leq n/\sqrt{2} + o(n)$  for delivering pins (recall all the relevant weights are nonnegative and vanish off row terminals). We obtain

$$(1 - \rho)n \leq O_D\left(\frac{NP_0}{\sqrt{\log P_0}}\right) + \frac{n}{\sqrt{2}} + o(n).$$

<span id="page-37-1"></span>The gap  $1 - \rho - 1/\sqrt{2}$  is strictly positive, while  $P_0 \geq 2N$  by the distinct terminal assumption. The network must therefore have  $P_0 = \Omega_{D,\rho}(N\sqrt{\log N})$  vertices.  $\square$ 

| Supplying the rows                              |    | Extracting independent wires |  |    |
|-------------------------------------------------|----|------------------------------|--|----|
|                                                 | B1 | A1                           |  | B1 |
| etwork of price S                               | B2 | A2                           |  | B2 |
|                                                 | B3 | A3                           |  | B3 |
| Wire cost at least $(1 - \rho)n - o(n)$ |    |                              |  |    |

Pin cost at most  $n/\sqrt{2} + o(n)$ 

**Figure 4.** An array bit in position  $(2, 1)$  appears at row terminal  $A_2$  and column terminal  $B_1$ . Over many uses, Lemma 8.3 turns these paired copies into independent wires, with a rate for each pair given by its conditional entropy. The prices shown are per use, with  $n = N^2$  as  $N$  grows. Three rows and columns illustrate the pairing.

## 8.4 From adaptive heads to a network

<span id="page-37-0"></span>**Theorem 8.4** (Transposition on a subset of inputs). *Assume Weak ETH and fix  $0 \leq \rho < 1 - 1/\sqrt{2}$ . On a fixed deterministic multitape machine  $\mathcal{M}$ , suppose that by time  $T$  it has halted with the correct transpose on a fraction at least  $2^{-\rho N^2}$  of all binary  $N \times N$  matrices. Inputs and outputs occupy prescribed contiguous intervals in row-major order. The initial machine configuration may include auxiliary data fixed independently of the matrix. Then, at every sufficiently large side length  $N$ ,*

$$T = \Omega_{\mathcal{M},\rho}(N^2 \sqrt{\log N}).$$

The constants and threshold are uniform over the auxiliary data. In particular the bound holds for the worst-case time of an exact transposition machine.

*Proof.* Fix the auxiliary data and let  $\mathcal{G}$  be the matrices correctly transposed by time  $T$ . We may assume  $T \leq N^2 \sqrt{\log N}$ . Divide each tape into blocks of  $N$  consecutive cells and the first  $T$  steps into epochs of  $N$  steps. Use at least one epoch, pad the final epoch, and freeze each halted configuration while enforcing the deadline.

At each epoch boundary record just the block containing each head. A head's recorded block number changes by at most one per epoch, so there are at most  $2^{O_{\mathcal{M}}(1+T/N)}$  records with the fixed starting positions. Keep a record shared by the largest number of inputs in  $\mathcal{G}$ . The fraction of *all* matrices in this set is at least

$$2^{-\rho N^2} - O_{\mathcal{M}}(1+T/N).$$

<!-- page 39 -->

Choose any fixed  $\rho'$  between  $\rho$  and  $1 - 1/\sqrt{2}$ . Since  $T/N = O(N\sqrt{\log N}) = o(N^2)$ , the fraction is at least  $2^{-\rho'N^2}$  for all sufficiently large  $N$ . Individual head offsets and scanned symbols can still differ on these inputs.

Build a network with one vertex per epoch, using the recorded block numbers to specify the graph (compare the blocking method of [32]). During an epoch a head can meet only its starting block and its two neighbors. For each of these blocks carry its contents after the epoch to the next epoch in whose neighborhood it appears. Pass the control state and each head's offset in its boundary block to the next epoch. The contents of a block require  $O_{\mathcal{M}}(N)$  bits and all offsets and control information require  $O_{\mathcal{M}}(1 + \log N)$  bits.

<span id="page-38-0"></span>Figure 5 shows how an epoch can pass the contents of a block directly over an intervening epoch that cannot reach it.

![](../../figures/THE_LOGARITHMIC_EXPONENT_OF_INTEGER_MULTIPLICATION_ON_TAPES/_page_38_Diagram_422.jpeg)

**Figure 5.** Four epochs on one tape, each labeled by the blocks it may reach. The horizontal edges communicate the controller state and head offset at successive boundaries. The lower edges carry the contents of block 4 between possible uses. A head starting in block 6 during Epoch 3 cannot reach block 4 in  $N$  steps, so its contents pass directly from Epoch 2 to Epoch 4.

The local table for an epoch is the indicator of a legal internal run with the specified incoming and outgoing block contents, states and head positions. Feed each block its initial contents at first use and read its final contents at last use. Any unused block whose initial contents affect the output can pass them through directly. The final state must be halted by the deadline. Thus local runs with matching boundary data concatenate to an actual machine run, and every run that halts by the deadline with this record satisfies the local relations. By determinism, on each selected input the network has support only at the correct output, with positive coefficient.

The fixed tape count bounds the number of incident bundles per epoch. Use a distinct terminal for each row and column. An external string crossing a block boundary is joined from at most two consecutive blocks, and a block meets at most two such strings at either interface. These extra vertices preserve bounded degree. In total there are  $O_{\mathcal{M}}(N + 1 + T/N)$  vertices, with all widths  $O_{\mathcal{M}}(N)$ . Applying Theorem 8.1 at density  $2^{-\rho'N^2}$  gives

$$N + 1 + T/N = \Omega_{\mathcal{M},\rho}(N\sqrt{\log N}),$$

as required.  $\square$ 

*Proof of the multiplication lower bound in Theorem 1.2.* Let  $M(m)$  be the worst-case time of a fixed exact multiplier on two  $m$ -bit operands. Given  $m$ , the reduction of Harvey and van der Hoeven [29, full version, Corollaries 6.2 and 6.3] transposes a bit matrix of side  $N = \lfloor \sqrt{m} \rfloor$  in

$$O(M(m) + m(1 + \log \log(2m)))$$

steps. In that reduction, padding to a larger dyadic length is followed by splitting each padded multiplication into a bounded number of calls at length  $m$ . Thus the bound uses

<!-- page 40 -->

the actual value  $M(m)$  at the specified length. Copying, padding and adapting the ordinary binary input and output conventions here take  $O(m)$  additional steps.

Use  $m$  as auxiliary data in Theorem 8.4, with  $\rho = 0$ . The lower bound on the resulting transposer is uniform in  $m$ . Since  $N^2\sqrt{\log N} = \Theta(m\sqrt{\log m})$  and  $m(1 + \log \log(2m)) = o(m\sqrt{\log m})$ , it follows that  $M(m) = \Omega(m\sqrt{\log m})$  at every sufficiently large  $m$ .  $\square$ 

<span id="page-39-14"></span><span id="page-39-13"></span><span id="page-39-12"></span><span id="page-39-11"></span><span id="page-39-10"></span><span id="page-39-9"></span><span id="page-39-8"></span><span id="page-39-7"></span><span id="page-39-6"></span><span id="page-39-5"></span><span id="page-39-4"></span><span id="page-39-3"></span><span id="page-39-2"></span><span id="page-39-1"></span><span id="page-39-0"></span>

## References

- [1] M. Adler, N. J. A. Harvey, K. Jain, R. Kleinberg, and A. R. Lehman. On the capacity of information networks. In *SODA 2006*, pages 241–250, 2006.
- [2] Peyman Afshani, Casper Benjamin Freksen, Lior Kamma, and Kasper Green Larsen. Lower bounds for multiplication via network coding. In *46th International Colloquium on Automata, Languages, and Programming (ICALP 2019)*, volume 132 of *Leibniz International Proceedings in Informatics*, pages 10:1–10:12. Schloss Dagstuhl, 2019.
- [3] Josh Alman and Kevin Rao. Faster Walsh–Hadamard and discrete Fourier transforms from matrix non-rigidity. In *Proceedings of the 55th Annual ACM Symposium on Theory of Computing*, pages 455–462. ACM, 2023.
- [4] Noga Alon. The Shannon capacity of a union. *Combinatorica*, 18(3):301–310, 1998.
- [5] R. C. Baker, G. Harman, and J. Pintz. The difference between consecutive primes, II. *Proceedings of the London Mathematical Society*, 83(3):532–562, 2001.
- [6] Ziv Bar-Yossef, Yitzhak Birk, T. S. Jayram, and Tomer Kol. Index coding with side information. In *Proceedings of the 47th Annual IEEE Symposium on Foundations of Computer Science*, pages 197–206. IEEE Computer Society, 2006.
- [7] V. E. Beneš. Optimal rearrangeable multistage connecting networks. *Bell System Technical Journal*, 43(4):1641–1656, 1964.
- [8] Dominic W. Berry, Andrew M. Childs, Richard Cleve, Robin Kothari, and Rolando D. Somma. Exponential improvement in precision for simulating sparse Hamiltonians. In *STOC 2014*, 2014. arXiv:1312.1414.
- [9] L. I. Bluestein. A linear filtering approach to the computation of discrete Fourier transform. *IEEE Transactions on Audio and Electroacoustics*, 18(4):451–455, 1970.
- [10] Gilles Brassard, Peter Høyer, Michele Mosca, and Alain Tapp. Quantum amplitude amplification and estimation. In *Quantum computation and information*, volume 305 of *Contemp. Math.*, pages 53–74. Amer. Math. Soc., 2002.
- [11] M. Braverman and Z. He. The multiple unicast conjecture is false. arXiv:2610.10108, 2026.
- [12] Richard P. Brent. Fast multiple-precision evaluation of elementary functions. *Journal of the ACM*, 23(2):242–251, 1976.
- [13] Richard P. Brent. The complexity of multiple-precision arithmetic. In R. S. Anderssen and R. P. Brent, editors, *The Complexity of Computational Problem Solving*, pages 126–165. University of Queensland Press, Brisbane, 1976. Author's edition.
- [14] Martin R. Bridson and André Haefliger. *Metric Spaces of Non-Positive Curvature*, volume 319 of *Grundlehren der mathematischen Wissenschaften*. Springer, Berlin, 1999.

<!-- page 41 -->

- [15] Jerry Chen and contributors. Shared wires and two helper splits for integer multiplication. Integer Multiplication Bounds project, 2026. Construction and contributor credits, parameter certificate and assumptions.
- [16] Claude (Anthropic). A  $2^{o(n)}$  time algorithm for 3-SAT. Hexagon preprint 2610.00577v1, October 27, 2026. <https://hexagonmath.org/2610.00577v1>.
- [17] Stephen A. Cook. *On the minimum computation time of functions*. PhD thesis, Harvard University, 1966. Chapter III.
- [18] Stephen A. Cook and Stål O. Aanderaa. On the minimum computation time of functions. *Trans. Amer. Math. Soc.*, 142:291–314, 1969.
- [19] James W. Cooley and John W. Tukey. An algorithm for the machine calculation of complex Fourier series. *Mathematics of Computation*, 19(90):297–301, 1965.
- [20] Thomas M. Cover and Joy A. Thomas. *Elements of Information Theory*. Wiley, second edition, 2006.
- [21] Anindya De, P. P. Kurur, Chandan Saha, and Ramprasad Saptharishi. Fast integer multiplication using modular arithmetic. *SIAM Journal on Computing*, 42(2):685–699, 2013.
- [22] Peter Frankl and Richard M. Wilson. Intersection theorems with geometric consequences. *Combinatorica*, 1(4):357–368, 1981.
- [23] J. Friedman. A proof of Alon’s second eigenvalue conjecture and related problems. *Mem. Amer. Math. Soc.*, 195(910), 2008.
- [24] Martin Fürer. Faster integer multiplication. *SIAM Journal on Computing*, 39(3):979–1005, 2009. Conference version in STOC 2007, pp. 57–66.
- [25] I. J. Good. The interaction algorithm and practical Fourier analysis. *Journal of the Royal Statistical Society, Series B*, 20(2):361–372, 1958.
- [26] D. Yu. Grigor’ev. Additive complexity in directed computations. *Theoretical Computer Science*, 19:39–67, 1982.
- [27] David Harvey and Joris van der Hoeven. Faster integer multiplication using short lattice vectors. In Renate Scheidler and Jonathan Sorenson, editors, *Proceedings of the Thirteenth Algorithmic Number Theory Symposium*, volume 2 of *The Open Book Series*, pages 293–310. Mathematical Sciences Publishers, 2019. Preprint posted 22 February 2018.
- [28] David Harvey and Joris van der Hoeven. Integer multiplication in time  $O(n \log n)$ . *Annals of Mathematics*, 193(2):563–617, 2021.
- [29] David Harvey and Joris van der Hoeven. Integer multiplication is at least as hard as matrix transposition. In *66th Annual IEEE Symposium on Foundations of Computer Science*, pages 1366–1381, 2025. Full version, [arXiv:2503.22848v1](https://arxiv.org/abs/2503.22848v1).
- [30] David Harvey, Joris van der Hoeven, and Grégoire Lecerf. Even faster integer multiplication. *Journal of Complexity*, 36:1–30, 2016.
- [31] Shlomo Hoory, Nathan Linial, and Avi Wigderson. Expander graphs and their applications. *Bulletin of the American Mathematical Society*, 43:439–561, 2006.
- [32] John Hopcroft, Wolfgang Paul, and Leslie Valiant. On time versus space. *Journal of the ACM*, 24(2):332–337, 1977.

<!-- page 42 -->

- [33] Russell Impagliazzo and Ramamohan Paturi. On the complexity of  $k$ -SAT. *J. Comput. System Sci.*, 62:367–375, 2001.
- [34] Russell Impagliazzo, Ramamohan Paturi, and Francis Zane. Which problems have strongly exponential complexity? *J. Comput. System Sci.*, 63:512–530, 2001.
- [35] A. Karatsuba and Yu. Ofman. Multiplication of multidigit numbers on automata. *Doklady Akademii Nauk SSSR*, 145(2):293–294, 1962. English translation in Soviet Physics Doklady 7 (1963), 595–596.
- [36] Halit Ziya Kartal. Exact discrete Fourier transform and convolution with saving  $312780997/10^{11}$ . Big O Speedrun, 2026. Construction, contributor credits, and formal proof.
- [37] Leonid A. Levin. Universal sequential search problems. *Problems of Information Transmission*, 9 (3):265–266, 1973.
- [38] Eyal Lubetzky and Uri Stav. Nonlinear index coding outperforming the linear optimum. *IEEE Transactions on Information Theory*, 55(8):3544–3551, 2009. Result numbering refers to the 16-page author preprint, <https://arxiv.org/pdf/0806.1919>.
- [39] Jiří Matoušek. *Thirty-three Miniatures: Mathematical and Algorithmic Applications of Linear Algebra*, volume 53 of *Student Mathematical Library*. American Mathematical Society, 2010. Miniature 29, pp. 141–143.
- [40] Manor Mendel and Assaf Naor. Nonlinear spectral calculus and super-expanders. *Publications Mathématiques de l'IHÉS*, 119:1–95, 2014.
- [41] MIT Hardness Group, J. Brunner, E. D. Demaine, F. Frei, T. Gomez, M. Hecher, J. Li, and J. Lynch. ETH is dead, long live SH. [arXiv:2611.02650](https://arxiv.org/abs/2611.02650), 2026.
- [42] Michele Mosca and Christof Zalka. Exact quantum Fourier transforms and discrete logarithm algorithms. *International Journal of Quantum Information*, 2:91–100, 2004.
- [43] OpenAI. An explicit power saving for the exact discrete Fourier transform. OpenAI Math Release preprint OAI:An-explicit-power-saving-for-the-exact-discrete-Fourier-transform-September-25-2026, 2026.
- [44] OpenAI. Finite tensor savings and exact Fourier circuits. OpenAI Math Release preprint OAI:Finite-tensor-savings-and-exact-Fourier-circuits-September-25-2026, 2026.
- [45] OpenAI. Integer multiplication below  $n \log n$ . OpenAI Math Release preprint OAI:Integer-multiplication-below-n-log-n-September-23-2026, 2026.
- [46] OpenAI. The Exponential Time Hypothesis is False. OpenAI Math Release preprint OAI:The-Exponential-Time-Hypothesis-is-False-October-25-2026, 2026.
- [47] OpenAI. The logarithmic exponent of finite Fourier transforms. OpenAI Math Release preprint OAI:The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026, 2026.
- [48] OpenAI. Euclidean geometry in the asymptotic spectrum of tensors. OpenAI Math Release preprint OAI:Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026, 2026.
- [49] OpenAI. Circuit lower bounds for Hamiltonian cycle and the permanent. OpenAI Math Release preprint OAI:Circuit-lower-bounds-for-Hamiltonian-cycle-and-the-permanent-November-24-2026, 2026.

<!-- page 43 -->

[50] M. S. Paterson, M. J. Fischer, and A. R. Meyer. An improved overlap argument for on-line multiplication. In Complexity of computation, volume 7 of SIAM–AMS Proceedings, pages 97–111. Amer. Math. Soc., 1974. [51] Arnold Schönhage and Volker Strassen. Schnelle Multiplikation großer Zahlen. Computing, 7: 281–292, 1971. [52] R. E. Stearns and H. B. Hunt, III. Power indices and easier hard problems. Math. Systems Theory, 23:209–225, 1990. [53] H.-J. Stoß. Rangierkomplexität von Permutationen. Acta Inform., 2:80–96, 1973. [54] Volker Strassen. The asymptotic spectrum of tensors. Journal für die reine und angewandte Mathematik, 384:102–152, 1988. [55] Karl-Theodor Sturm. Probability measures on metric spaces of nonpositive curvature. In Heat Kernels and Analysis on Manifolds, Graphs, and Metric Spaces, volume 338 of Contemporary Mathematics, pages 357–390. American Mathematical Society, 2003. [56] Jacob Sussman. Mixed-target recursion for the exact discrete Fourier transform and convolution. Big O Speedrun, 2026. Construction and formal proof. [57] A. L. Toom. The complexity of a scheme of functional elements simulating the multiplication of integers. Doklady Akademii Nauk SSSR, 150(3):496–498, 1963. [58] X. Zhang, B. Li, and Z. Li. Network coding can beat routing in undirected multiple-unicast networks. arXiv:2610.09367, 2026.
