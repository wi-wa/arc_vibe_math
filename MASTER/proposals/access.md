# Reading the model and coupling Gaussian draws

[Master](../../MASTER.md) · **Proposed proof**

The inference template and the available model bits enter the cost. The last three arguments couple short private tapes to the original finite Gaussian draws.

1. [Reading model bits in linear time and discarding unavailable words](#linear-model-access)
2. [A pruned schoolbook product still has a quadratic price if many product digits matter](#schoolbook-product-cut)
3. [Precision savings at the smallest budgets](#small-budgets)
4. [An exact coupling for compressing fresh Gaussian matrices](#exact-discrete-gaussian-coupling)
5. [A fast finite quantile proxy with exact coupling](#short-quantile-proxy)
6. [Recovering exact uniform ranks from arbitrary discrete Gaussian samplers](#exact-quantile-recoding)

Section and equation numbers are local to each argument.

<a id="linear-model-access"></a>

## Reading model bits in linear time and discarding unavailable words

Write $s=t_I$, $\lambda=\lceil\log_2(N+1)\rceil$, $b=\lambda^2$. Use [loop program](../definitions/LOOP_PROGRAM.md) with its schoolbook arithmetic templates and pruning, and the word interface in [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md), where a gate and its operand positions survive path pruning. A word is a scalar or one entry of a vector, row or matrix. In particular a formal model word is the indicated signed binary representation, prior to deleting its unused bits. Each use of its surviving bits is a crossing edge. We describe the ordinary fixed schoolbook index loops explicitly to distinguish this statement from one about arbitrary Boolean synthesis.

### Traversal

For the fixed inference instructions of a [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) at a width $N$, the estimator printer can identify every model use and its bit position and actual node number in
$$
                 O_A(s)+\operatorname{poly}_A(b)              \tag{1}
$$
steps. The auxiliary term is charged **once**, irrespective of the number of words. Here the arithmetic and Gaussian draw templates on individual words are fixed and polynomial in $b$ with their given printers. Use ordinary schoolbook address conventions as follows.

* An unpruned gate name consists of the instruction, output site, optional summation or product index and the position inside an elementary template. Precompute each type of scalar template, including the single draw circuit, one summand, a step of an adder chain, sign and magnitude handling, rescaling and the final clamp, once with explicit parent tables. If a summation uses a balanced tree or widening integer widths, use level, position and $O(b+\lambda)$ possible word widths. These tables and the fixed scalar constants cost $\operatorname{poly}_A(b)$.
* Parent names are then available in constant word time from a template entry. At the boundary of a template copy, take the input position from that entry, plug in the current site or the summation index in the operand, interchange indices for a transpose, use the predecessor step or the two child indices for an addition, or move to the fixed preceding instruction supplying the operand. A formal model port specifies the word and digit. A fresh input specifies its draw name, site and coin position. At a broadcast one simply drops the unused site. For padded reduction trees the routing of boundary positions can also be precomputed in $O_A(N)$ once when a vector is live. These are structured names, so no offsets counting all earlier copies are required.
* The supplied circuit and its list of outputs are scanned once. Pair each ordered output with its known formal output bit and traverse ancestors, memoizing the formal name at each **supplied** node. At each gate use its actual ordered parents together with their formal names from the table. At a model input stop and record the correspondence found at the operand. Internal gate names need not be reconstructed from indices in the pruned order. Distinct uses of a parent point to the same node. The correspondence is correct by induction from the outputs, since the given circuit was obtained by deleting only gates with no surviving path. The proof does not use extendibility of arbitrary input assignments to the trained law.

There are $O(s)$ supplied nodes and $s$ parent positions. The visited arrays are indexed by supplied nodes. The tree routing supplement fits $O_A(s)$ by the live-reduction lower bound of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). This proves (1). For a retained collection of $w$ words, a dense array of their digits can now be filled in a further $O_A(s+b w)$ time. Missing bits admit the minimum-magnitude completion of that theorem, determined by a linear scan and elementary Boolean gates. In detail set free magnitude bits to zero except if a visible negative sign forces a nonzero value and every visible magnitude bit is zero. Then set the least free magnitude position, if necessary. A missing sign is set positive. The admissible support guarantees a valid choice. These rules have $O(b)$ cost per word. The completed values are polynomially bounded as in [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md). The arithmetic result on this completion equals the original clamped result, since no missing bit has a path to an output.

The traversal assumes local template instantiation and ordinary index loops, as do the schoolbook implementations just described. If one replaces them by arbitrary linear-time printers for unrelated equivalent circuits, or drops the identification of output and parent positions, (1) does not follow from a bound on pruned size alone. In such a model the later applications need (1) or a separate way to locate the operand bits. Nothing about the ordering of the training history is used.

### Few bits

The next observation adapts the connected-image proof of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md) to arbitrary scalar feedback, repeated operands and fresh vectors. Let $\nu$ denote any quantity smaller in absolute value than every fixed inverse power of $N$, up to the corresponding constants. Consider the real output with real interval clamp $[0,2]$, as a function of all model and fresh **words**, on a common polynomial box. Choose the box to contain all actual and minimum-magnitude completed words, extended by one on each side. On a larger polynomial box every formal value and every Lipschitz constant is polynomial by the finite-depth proof of [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md). In particular grid evaluation changes the output by at most $\delta=N^{O_A(1)}2^{-b}$, also when first rounding arbitrary inputs.

If an individual formal **model** word contributes fewer than $b/2$ digit positions to the surviving paths at its uses, fix the others and vary this one over the interval in the box. Its grid answers have at most $2^{b/2}$ values. The image of the real clipped function is connected and contained in the union of the $\delta$-neighborhoods of these values. Its diameter is at most $2^{1+b/2}\delta=\nu$. A surviving used position has an edge at its use. Digits of distinct formal entries with distinct operand slots are counted separately. The proof works also for tied repeated uses of the same word.

For **fresh** inputs use the distinct tape variables of the draw at the given site with paths to the answer, to allow for coincidences of output digits in a sampler. Distinct draws have independent input ports. When fewer than $b/2$ such bits survive, at fixed remaining formal data there are again at most $2^{b/2}$ answers on the draw's support. Restrict this word to $[-\sqrt b/4,\sqrt b/4]$. Every point therein lies within $2\cdot2^{-b}$ of this support. Indeed the midpoint-quantile mesh has spacing at most $2^{-4b}/\inf_{|x|\le\sqrt b/2}\phi(x)$ before rounding in the central range, where $\phi$ is the standard normal density. The same connected-image proof works on this interval by changing the polynomial in $\delta$. The excluded tail has probability $2^{-\Omega(b)}$ even after a union bound over all draws. Inputs in the argument can be fixed arbitrarily at the other formal word ports since the tape replacement only varies this draw.

The inference grammar is invariant in real arithmetic under simultaneous permutations of all sites. This statement is on formal parameters and fresh draws. It requires no symmetry of the model distribution. Thus a small oscillation on one off-diagonal entry holds throughout the off-diagonal orbit of that matrix, and likewise for all entries of a vector or row. Replace any polynomial number of such entries by zero, one at a time, at total cost $\nu$ in the real output.

In particular at every sufficiently large width we have these alternatives.

1. For a live square product, $s=\Omega_A(N^2)$ by [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). If $s<N^2 b/16$, every model square has a lightly read off-diagonal word. Drop the off-diagonals and retain only the diagonal bits and all other local data. The resulting matrices act coordinatewise even in transpose. Storing these digits fits $O_A(s)$. If $s\ge N^2 b/16$, store all the words in $O_A(s)$. Fresh square matrices can always be supplied separately by [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling).
2. In the absence of a live square product but with a live vector, $s=\Omega_A(N)$. If $s<N b/16$, drop all model and fresh vectors and rows by the same argument, keeping the scalar words only. The real zero-substituted inference can even be performed on one representative site with the appropriate scaling, as all sites are now equal. If $s\ge N b/16$, store all model digits in $O_A(s)$.

In each alternative deleted entries incur only $\nu$ error for the **proxy** outside a fresh event of probability $\nu$ uniformly in the model. The original correction sample, when used, is the original supplied circuit with its actual inputs. Squared differences in these couplings retain the same inverse-power bounds after choosing the proxy accuracy with slack. A finite small width can always be handled by [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md).

<a id="schoolbook-product-cut"></a>

## A pruned schoolbook product still has a quadratic price if many product digits matter

Consider the ordinary schoolbook template of [loop program](../definitions/LOOP_PROGRAM.md) on signed magnitudes with the following local convention. A scalar product uses the grid of binary partial products of the two operands, with a separate AND on each bit pair. The shifted rows are added to form the integer magnitude product, after which the scale, sign and clipping are handled, with the option to omit unneeded columns. Full precision inner products can equivalently accumulate these product words before final rescaling. We permit boundedly many ancillary flags per multiplication, e.g. a sign or zero test. We use the ordinary property that a surviving magnitude product digit of weight $2^j$ on the integer grid has every partial product of weights $2^i,2^{j-i}$ among its ancestors. In the usual ripple or tree summation that follows the diagonal column to the final sum, since the sum bit at each step uses the corresponding operand bits. The same argument applies for carry-save reduction followed by addition. This claim concerns the indicated arithmetic template. A Boolean optimizer, a multiplier hardwired for special constants, or a joint adder without individual product words need not have this property.

Write $n=N$, $s=t_I$, $b=\lceil\log_2(n+1)\rceil^2$. Fix a member of $\mathcal A_{\rm gd}$ with a live square product. At every sufficiently large width, either
$$
                        s\ \ge\ c_A n^2 b^2,                       \tag{1}
$$
or one may replace every **square's off-diagonal entries**, including those of fresh squares, by zero in the proxied real inference, with absolute error smaller than every inverse power uniformly on polynomial boxes. This is enough even when scalars, training steps and maxima are unrestricted. The original sample remains unchanged in a correction call.

The proof adapts the formal-word argument of [training and fresh factors](../theorems/TRAINING_AND_FRESH_FACTORS.md) and [linear model access](access.md#linear-model-access). For each live use of a formal square entry, list the magnitude product digits with surviving paths to the output. This is a cut after the raw multiplication. For $B=2b+1$ operand bits an ordinary column $0\le j\le 2B-2$ contains $\min(j+1,2B-1-j)$ partial products. The possible final carry column $2B-1$ has none of its own. If $l$ digits survive, the number of distinct surviving partial products in their own columns is at least $(l-1)_+^2/4$ by taking the shortest columns. They have separate gates and hence separate charged edges. If a trimmed implementation keeps only a consecutive middle range, this argument still counts the partial products in the retained columns. A fixed number of ancillary flags on the cut add just that many bits. Variable by vector products here are products of formal operands of the fixed template. The input vector is permitted to arise from arbitrary earlier operations.

Fix $d\ge1$ bounding the number of square instructions of the architecture. If the combined lists and flags for an off-diagonal word have at least $b/2$ bits, some use has $\ge b/(3d)$ magnitude digits at large $b$. It costs at least $c_d b^2$ edges. The relevant multipliers for distinct matrix entries are distinct in the fixed loops. A constant number of templates can be shared for repeated or transposed uses without changing the bound, because each different pair of site indices in the square has its own operands and multiplication slot. If (1) fails for a sufficiently small fixed $c_A$, every square matrix therefore has some off-diagonal word with fewer than $b/2$ bits on these cuts together. The constant can be replaced by a smaller explicit power of two in terms of $d$ and the fixed template sizes.

Fix the other formal inputs, round them as usual and vary just this word on the grid. For a fresh input the grid test is made at the arithmetic operand port after its draw. Product gates and their paths to the answers have already been fixed independently of the draw circuit. Thus the test is valid on arbitrary words installed there regardless of which fresh values are attainable. The concatenation of all the bits in its lists and flags determines the answer, since every path from that word to any output crosses one of these positions. This is true even though later multiplicands may themselves have depended on an earlier use of this word. Thus there are at most $2^{b/2}$ answers. As in [linear model access](access.md#linear-model-access), the clipped real function with the other formal inputs fixed has interval image covered by their neighborhoods of width $n^{O_A(1)}2^{-b}$ including all input rounding. Its diameter is negligible. Simultaneous site permutation transports this conclusion to every off-diagonal word, independently of the training law. Replace one word at a time and sum the negligible errors. This proves the alternative. $\square$

The proof is also applicable if a multiplication passes unscaled entries to a later scaling routine. If an implementation scales an operand first, use the product of that operand with the other variable as the cut, provided all uses of the raw scaled word are in these slots, and group repeated scaling flags as above. The statement always specifies exactly the cut and the partial-product count it needs. Where only surviving word positions, without this local multiplication convention, are controlled, the weaker [error sums for gradient architectures](error-sums.md#error-sums-for-gradient-architectures) is independent of this counting improvement.

<a id="small-budgets"></a>

## Precision savings at the smallest budgets

### Result

Write $s=t_I$, $\lambda=\lceil\log_2(N+1)\rceil$, $b=\lambda^2$. Fix $A\in\mathcal A_{\rm gd}$ with at least one live vector or row reduction and any constant $P\ge1$. There is an advice-free [estimator](../definitions/ESTIMATOR.md) such that
$$
                 \sum_{1\le m\le \lambda^P} a_{N,m}
                      \le C_P V_N\,\lambda^{-1/10}.           \tag{1}
$$
The constant may depend on $A$. The construction can run at every $m$ with the usual cost and use [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md) outside the indicated range. For a purely scalar live program the statement holds with advice.

The logs in the budget criterion of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md) can cost $\log\log N$ in a sum if the first polylogarithmically many budgets just use ordinary samples. The improvement here comes from $b$ being quadratic in $\lambda$. We can simulate a proxy at precision $O_A(\lambda)$ more cheaply, using one linear-time traversal to identify the model data. All precision changes are internal. The target and its noise are those of the unmodified finite circuit.

### A short Gaussian draw circuit

We use one elementary construction, giving details to avoid any claim about the degree of the assumed quantile sampler's polynomial cost. For an integer $c$ tending to infinity one can construct a bounded dyadic random variable $Z_c$, with $O(c)$ bits and cost and printing time $O(c^{9/5})$, coupled to a standard normal $Z$ with
$$
   |Z_c|\le C\sqrt c,\qquad
   \Pr\{|Z_c-Z|>2^{-c}\}=O(2^{-c}).                            \tag{2}
$$
Different draws use independent fair bits. This is an analytic coupling for a biased proxy in (1). No implementation of the common continuous variables is used.

Here and in this proof $O(t^{\log_2 3}\operatorname{polylog}(t+2))$ bit work on $t=O(c\operatorname{polylog}(c+2))$ costs $O(c^{9/5})$. Addition and subtraction on $t$ bits take $O(t)$ edges and time. Multiplication costs $O(t^{\log_2 3})$ by recursively splitting near the halfway point and computing the two diagonal products and the product of differences of halves. The difference magnitudes have half length and signs can be handled separately. Recombination uses only linearly many edges per node relative to its bit length. See also the background in [Integer multiplication on tapes](../../resources/THE_LOGARITHMIC_EXPONENT_OF_INTEGER_MULTIPLICATION_ON_TAPES/THE_LOGARITHMIC_EXPONENT_OF_INTEGER_MULTIPLICATION_ON_TAPES.md), §1.2. We use this elementary circuit bound, without a general simulation theorem for tapes.

Division to $t$ fractional places for numbers of $O(t)$ bits with nonzero denominator uses $O(\log(t+2))$ multiplications on $O(t)$ bits, plus shifts and additions. Normalize the denominator to $x\in[1,2)$ by a leading-bit circuit and logarithmically many stages of conditional shifts. Use $v\gets v(2-xv)$ starting from $1/2$. For reciprocal square roots of $x\in[1,4)$ use $v\gets v(3-xv^2)/2$ from $1/2$. In the first case $1-xv$ squares, and in the second $e=1-xv^2$ becomes $e^2(3+e)/4$. Both shrink to any $2^{-O(t)}$ accuracy in $O(\log(t+2))$ iterations, the initial errors lying in $[0,3/4]$. Rounding at a sufficiently large constant multiple of $t$ bits suffices by bounded derivatives near the iterates and polynomial accumulated amplification. Denormalization can cost a factor $2^{O(t)}$ absorbed by the guard constant. A square root is obtained with one further multiplication and even-power normalization, testing zero separately.

Here is an explicit fast construction of the transcendental quantities. For a positive midpoint $u$ of the $4c$-bit mesh, normalize $u=2^e y$ with $1/2\le y<1$. To evaluate $\log y$, take successive lower dyadic truncations $y_k$ of $y$ at $k=1,2,4,\ldots$, through the first power of two exceeding its bit length. Start at $\log(1/2)$ and add
$$
              \log(y_{2k}/y_k)=\log(1-z_k),\qquad
              z_k=(y_k-y_{2k})/y_k .
$$
The rational $z_k$ has $O(k)$ bits and $|z_k|\le 2^{1-k}$. At $k=1$ it is at most $1/2$ in magnitude. Compute $\log 2=-\log(1-1/2)$ once, and add $e\log 2$. Use the power series with terms $-z^j/j$ for the logarithms. For $\cos(2\pi v)$ on a second midpoint $v$ first compute $\pi/4=\arctan(1/2)+\arctan(1/3)$ by the arctangent series, valid by the angle addition formula. For a dyadic approximation $x$ of $2\pi v$ use $\operatorname{Re}\exp(ix)$, factoring the exponential into the exponential of the integer part and exponentials of $i$ times the differences of successive truncations at $0,1,2,4,\ldots$ fractional places. A difference starting at $k\ge1$ has size at most $2^{-k}$ and $O(k)$ bits. Compute the factors by their factorial series.

For any fixed $D$, $O_D(1+c/k)$ terms per stage give absolute error at most $2^{-Dc}$ by summing geometric tails, with $O_D(c)$ terms at the constant size stages. This last bound for the exponential of a bounded argument follows by bounding successive ratios by $1/2$ after a constant index. No exact large factorial or power is printed inefficiently. Carry a pair consisting of the current term and its preceding partial sum. At step $j$ add the term to the sum and multiply the term by the rational ratio
$$
     z\,j/(j+1),\qquad iz/(j+1),\qquad
                      -z^2(2j+1)/(2j+3)
$$
respectively for the logarithm, exponential at $iz$, and arctangent, with their respective starting terms $-z,1,z$. Each map is a fixed size matrix with a common positive denominator and integer (possibly complex) entries of $O(k+\log(c+2))$ bits. Multiply the $l$ successive matrices and denominators in order by a balanced tree. Lengths at level $h$ are $O(2^h(k+\log(c+2)))$ by fixed dimension, ending at length $O(l(k+\log(c+2)))=O_D(c\log(c+2))$. Summing the multiplication costs over each tree and the $O(\log(c+2))$ stages, including final divisions to dyadic precision, proves the stated bit bound. Every loop is fixed from $c$ and the desired accuracy constants. Addition of logarithms, multiplication of unit-modulus factors and the initial approximation to $\pi$ amplify the absolute errors by at most a fixed polynomial in $c$. Form
$$
                 \sqrt{\max(0,-2\log u)}\cos(2\pi v).
$$
The square root can cost half the exponent in an absolute error bound since $|\sqrt x-\sqrt y|\le\sqrt{|x-y|}$ for $x,y\ge0$. Taking $D$ sufficiently large therefore gives this value to $2^{-2c}$ absolute accuracy with the stated cost. Constant wires can be formed from an input bit by NAND.

To prove (2), couple $u,v$ to independent continuous uniforms in their bins. The same polar formula on those uniforms is standard normal by a change to polar coordinates. Outside the two intervals of length $2^{-c}$ adjoining $0,1$ for the first uniform, the derivative of the radial part is $O(2^{3c/2})$ throughout the bin and its magnitude is $O(\sqrt c)$. The midpoint replacement costs $o(2^{-c})$. Even the extremal midpoint gives magnitude $O(\sqrt c)$. This proves (2), with a circuit which can be printed as it is built. To couple with $\gamma_b$ analytically, take $\Phi(Z)$ as the original quantile variable and use its $4b$-bit bin. On $|Z|\le\sqrt b/4$ the midpoint quantile differs from $Z$ by $O(2^{-b})$ by the inverse derivative bound and rounding. The omitted probability is $2^{-\Omega(b)}$.

### Cost of a proxy

Fix $A_0>0$, later sufficiently large using [regular](../definitions/REGULAR.md). We construct a proxy $F$ for a sample $S$ with
$$
  \mathbb E[(S-F)^2\mid W]\le N^{-A_0},\qquad
  \text{one-time cost } O_A(s),\qquad
  \text{cost per copy } O_{A,A_0}(s\lambda^{-1/5}).             \tag{3}
$$
The costs apply both to circuit edges and to printing. The outputs are clipped to $[0,2-2^{-c}]$ at precision $c=C\lambda$, with $C$ sufficiently large and fixed. Work throughout at sufficiently large widths so $c\le b$. First use [linear model access](access.md#linear-model-access), selecting the indicated sets of inputs, filling in the available words and coarsening them once to $c$ fractional bits. The polynomial magnitude bounds need only $O_A(\lambda)$ integer bits.

* With a live vector and no live square, if $s\ge Nb/16$, simulate the fixed expression using $O_A(N)$ scalar operations and the draws (2), on words of $O_{A,A_0}(\lambda)$ bits. Use either exact dyadic products before the final rounding or round at each fixed operation. In the latter case take full sums at a common binary point before rounding. The $O_A(\lambda)$ additional integer bits for sums and the bounded multiplication depth suffice. The normalizations $1/N,1/\sqrt N$ and rational coefficients may be prepared once to the same accuracy. The cost $O_{A,A_0}(N\lambda^{9/5})$ fits (3). At $s<Nb/16$, set aside all vector and row inputs by [linear model access](access.md#linear-model-access). The remaining site-symmetric evaluation uses $O_A(1)$ scalar operations with the appropriate factors in reductions. Its cost fits (3) since $s\gtrsim N$.
* With a live square, use the compressed marginal circuit of [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) for the fresh matrices. Its local computations and draws cost $\widetilde O_{A,A_0}(N)$, allowing the full polynomial in $b$ per site, and $s\gtrsim N^2$. At $s<N^2 b/16$ the remaining model products after the substitutions of [linear model access](access.md#linear-model-access) are diagonal and fit this allowance. Otherwise their $O_A(N^2)$ scalar products and additions on $O_{A,A_0}(\lambda)$ bits cost $O_{A,A_0}(N^2\lambda^{9/5})$, which fits (3). When this proxy is needed only over polynomial budgets, one can also use the padded real Gaussian simulator from [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md) at sufficient logarithmic working precision.

To verify the variance claim, in the vector-only case the couplings of (2) with the original draws fail with probability $O_A(N2^{-c})+2^{-\Omega(b)}$. This comparison couples output **words**, so it does not depend on which fair tapes the specified draw template uses to realize $\gamma_b$. Off this event the finite polynomial Lipschitz and size bounds of [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md), plus the substitutions of [linear model access](access.md#linear-model-access), give an output difference at most $N^{O_A(1)}2^{-c}+\nu$ with $\nu$ smaller than any inverse power. On failure both outputs are clipped. In the square case apply the coupling theorem with accuracy exponent increased by a fixed amount and use the same substitutions. For the smaller output endpoint one may lose another $2^{-c}$. This proves (3) by choosing $C$ large.

### Summing

Take $L$ the largest power of two up to $m\lambda^{1/5}$. Use $L$ independent proxy calls on the same model and average with no further rounding. The balanced addition with widening accumulators costs $O(L(c+1))$, since the extra bits have geometrically decreasing multiplicities. This fits $O(ms)$ as do the clocks, traversal, constant formation, output identities and pruning. One can compute the dyadic counts by repeated halving, testing the fifth power of a candidate power of two against $m^5\lambda$ with a bounded number of machine words. At $m>\lambda^P$ switch first to the alternative method so that this count is needed only in the stated range. By conditional variance decomposition and (3),
$$
    a_{N,m}\le C'\left(\frac{V_N}{m\lambda^{1/5}}+N^{-A_0}\right).
$$
Sum over $m\le\lambda^P$ and use $V_N\ge(N+1)^{-K_A}$. Since $\log(\lambda+1)=O(\lambda^{1/10})$, this proves (1) at sufficiently large widths. Fixed exceptional widths use [sampling then enumeration](../theorems/SAMPLING_THEN_ENUMERATION.md) with a change in the constant.

For a purely scalar live program $s=\operatorname{poly}_A(b)$ at most. By [admissible](../definitions/ADMISSIBLE.md), $t_T\gtrsim N$ for large $N$. The one explainer of [advice buys samples](../theorems/ADVICE_BUYS_SAMPLES.md) gives error $O_A(V_Ns/N)$ per budget in this range, more than sufficient. The estimator can count to the cutoff in time $O_A(s)$ since $s\ge b$ by the output format and $\lambda\le b$. The scalar qualification concerns only inference with no live reduction or nonscalar instructions. $\square$

<a id="exact-discrete-gaussian-coupling"></a>

## An exact coupling for compressing fresh Gaussian matrices

### Statement

Consider the inference of any [gradient architecture](../definitions/GRADIENT_ARCHITECTURE.md) with a fixed number of steps, at sufficiently large width $N$, with $b=\lceil\log_2(N+1)\rceil^2$. Take its printed sample $S$ with its original model $W$. Only the following properties are needed.

1. Model words can be completed from the provided model bits as in [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md), with magnitudes $N^{O(1)}$.
2. The number of matrix queries, reuse and transposition allowed, and the number of the other instructions are fixed. Fresh square matrices are read solely through the linear queries of [wide architecture](../definitions/WIDE_ARCHITECTURE.md). Model square matrices may also be used.
3. Use the schoolbook semantics of [loop program](../definitions/LOOP_PROGRAM.md) with the original quantile circuits, and the polynomial size and Lipschitz bounds on polynomial boxes of [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md). Real inference is compared on the actual model and fresh draw words. There is no change of training precision.

For **each fixed $A>0$** we construct a deterministic proxy $F(W,R)$ using $q_F=O_A(N\log(N+1))$ independent fair bits. It has one-sample cost and printing time $\widetilde O(N)$ besides reading model data and applying the model square matrices to vectors. These products are ordinary products on numbers with $O_A(\log(N+1))$ bits if the model entries have first been coarsened as specified below. The proxy returns a clipped dyadic value with $O_A(\log(N+1))$ fractional bits. The tilde allows a fixed logarithmic power. There is a second circuit, of cost and printing time $\widetilde O(N^2)$ including the original sample, which returns a coupled pair with **both marginals exactly right** and
$$
        \mathbb E[(S-F)^2\mid W]\le N^{-A}.                 \tag{1}
$$
The bound is uniform over the actual model values. With no square product the pairing costs $\widetilde O(N)$ in the vector case by the direct coupling of [pairwise grid](../theorems/PAIRWISE_GRID.md). Here we prove the square case. All costs include coin uses. Finite exceptions can instead use original inference.

Thus for independent copies of this second circuit the sample average of $S-F$ is an exactly unbiased estimate of $\mu(W)-\mathbb E_R F(W,R)$, with at most $N^{-A}$ times the reciprocal sample count in conditional variance. No assertion about the difference of approximate marginal laws would suffice for this use. A coarse sample with its marginal correct to $N^{-A}$ in total variation may still leave a fixed nonzero bias as $m$ grows at this width.

The conditional Gaussian algorithm of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md) uses new normal innovations in the **real** experiment. Its coupling to finite circuits justifies polynomial budget conclusions. Our joint circuit works directly on two finite tapes, which permits correcting the error up to the original exact enumeration cutoff. The required small variance comes from a nearly orthogonal change of the discrete random variables that preserves the finite law exactly.

**Sampler convention.** First we prove the claim for the monotone quantile implementation in the notation of [motivation](../motivation.md). For an arbitrary prescribed polynomial-time sampler of the same law apply [Exact quantile recoding](access.md#exact-quantile-recoding). In the joint circuit run that sampler on its actual fresh tapes, then map each resulting value with independent extra bits to an exactly uniform $4b$-bit rank. In both implementations replace the numerical uses of $g_b$ and $g_c$ on ranks by the lemma's respective monotone functions $h_b,h_c$. Use the latter law throughout for the proxy instead of $\gamma_c$, including non-square draws. Equation (4) below remains valid because the boundary displacements increase by only $O(2^{-b})$. In (5) the initial error can then be $O(N2^{-b})$ per matrix, outside probability $O_A(N^2 2^{-4b})$. The same leading-bit estimate applies by the uniform closeness lemma. Costs and the theorem are unchanged. This also gives the one-dimensional exact coupling for arbitrary samplers without square products. Clipping the proxy at $2-2^{-c}$ instead of 2 adds at most $2^{-c}$ pointwise.

### Two coordinates

Write $M=2^{4b}$ and $g_b(u)$ for the prescribed draw at index $0\le u<M$. It is monotone and has magnitude at most $3\sqrt b$. A circuit can count the indices with $g_b(u)<a$ for a dyadic threshold of $O(b)$ bits by binary search using $O(b)$ evaluations of the original quantile circuit. All computations on one pair in this section take $\operatorname{poly}(b)$ edges and printing time, including all searches. The grid and disk below only use integers of $O(b)$ bits. A count of pairs may require $8b+1$ bits.

Let $R$ be an orthogonal reflection of $\mathbb R^2$ with $R^2=I$. Its matrix is supplied to entrywise error at most $2^{-b}$ by deterministic dyadic data. There is a randomized operation on two independent uniform indices giving two independent uniform output indices **exactly**, using additional independent bits. With $x$ and $x'$ the associated pairs of $g_b$ values,
$$
       \Pr\{\|x'-Rx\|>2^{-c b}\}\le C2^{-c b}                 \tag{2}
$$
for absolute $c,C>0$, uniformly in these data. This holds conditionally whenever the input pair is independent and uniform given the data that specify the reflection.

Partition the raw plane into half-open square bins of side $\Delta=2^{-\lfloor b/3\rfloor}$, indexed by $a\in\mathbb Z^2$ with center $x_a=\Delta(a+\mathbf1/2)$. The set of index pairs in bin $a$ is a product of integer intervals, possibly empty. Compute their number $n_a$ by binary search, and use lexicographic ranks from 0 through $n_a-1$. Finding the rank and reconstructing from a valid rank use just the interval endpoints and integer arithmetic. Define $d(a)$ by taking the bin containing the supplied dyadic approximation to $Rx_a$, applied with exact dyadic arithmetic. On nonempty bins
$$
               \|x_{d(a)}-R x_a\|\le 2\Delta
$$
for large $b$. In all reverse tests use the same deterministic rule on the proposed bin.

Let $L=2^{\lfloor b/6\rfloor}$. Choose a lattice point $v$ uniformly in the disk $\mathcal D=\{v\in\mathbb Z^2:\|v\|\le L\}$ by taking the first point in the disk from $b$ independent uniform draws in $[-2L,2L)^2\cap\mathbb Z^2$. If all miss, keep the input. This event has probability $2^{-\Omega(b)}$ since the disk contains a square of side $L$. Every $v\in\mathcal D$ has exactly the same unconditional proposal probability. At an input of bin $a$ and rank $r$ propose $a'=d(a)+v$. Move to the same rank $r$ there precisely when
$$
                 r<n_{a'},\qquad a-d(a')\in\mathcal D.       \tag{3}
$$
Otherwise keep the input. Use masked arithmetic at empty bins and invalid ranks.

The transition matrix on input index pairs is symmetric. Any nontrivial move has exactly one offset and the reverse has exactly one offset of the same probability. Both pass (3), and the same rank exists on both sides. All remaining mass stays on the diagonal. Thus uniformity is exact, even at the finite tails and with the dyadic rounding of $d$. There is no need to sample a uniform variable with a nontwo-power denominator by an unbounded loop.

To verify closeness, discard inputs outside $\|x\|\le\sqrt b/8$ at cost $2^{-\Omega(b)}$ in probability by the ordinary Gaussian tail estimate and the midpoint mesh. For a good input, $\|x_{a'}-R x_a\|\le (L+2)\Delta$ and $\|x_{a'}\|\le\sqrt b/4$ for large $b$. Both bins lie within $[-\sqrt b/2,\sqrt b/2]^2$. For a coordinate interval $I$ of such a bin,
$$
 \frac{\#\{u:g_b(u)\in I\}}{M}
       =\int_I \phi(t)\,dt+O(2^{-b}+M^{-1}),                 \tag{4}
$$
where $\phi$ is the standard normal density. Indeed nearest rounding only displaces the two boundaries by at most $2^{-b}$ and the midpoint count of any probability interval differs from its length by at most $2/M$. These intervals are far from clamping. On the displayed box the density is at least $c_1 2^{-b/4}$, so the error is $2^{-\Omega(b)}$ relative to the integral. Replacing the average density by the center value costs $O(\sqrt b\Delta)$ in relative error by the logarithmic derivative. Taking the product and using preservation of the Euclidean norm by $R$ gives, uniformly on these proposals,
$$
                       n_{a'}/n_a=1+O(2^{-\Omega(b)}).
$$
When conditioning on a bin rather than a point, it suffices to keep all bins meeting $\{\|x\|\le\sqrt b/8\}$, with unchanged bounds. Conditional rank is uniform in such a bin and independent of $v$. Losing the rank test on (3) therefore costs $2^{-\Omega(b)}$.

The reverse displacement satisfies $\|a-d(a')\|\le \|v\|+4$ since $R^2=I$ and both bins are nonempty. The disk shell $L-4<\|v\|\le L$ has $O(L)$ points, by surrounding each with its disjoint unit square and bounding the area of the enlarged annulus. This costs $O(1/L)$. On a successful move $\|x'-Rx\|\le (L+4)\Delta$. This proves (2).

### A compressed response algorithm

For each fresh matrix use a separate pair of bases, an output-side basis $U$ and input-side basis $V$, initially identities. They are stored as lists of planar orthogonal reflections, with each matrix of the list represented by dyadic approximations as described below. In coordinates $B=U^\top G V$ the state retains the entries in the first $r$ rows or first $s$ columns, initially $r=s=0$. We give the method for a forward call. A transpose call interchanges the two sides, transposes the retained data, and then restores the orientation. There are only a fixed number of calls, so we work with $N$ above that number. Each call adds one exposed column in its current orientation, even for zero or dependent inputs.

For an argument $u$ from the proxy computation, obtain $h=V^\top u$ to high precision. Use a list of $O(N)$ planar reflections on coordinates $s+1,\ldots,N$ to bring its unexposed part to the first of those coordinates, up to small numerical error. More precisely, to eliminate one coordinate against the leading one, at the current dyadic pair $(a,d)$ use the exact reflection
$$
                (a^2+d^2)^{-1/2}
               \begin{pmatrix}a&d\\d&-a\end{pmatrix}.
$$
For $(0,0)$ take $\operatorname{diag}(1,-1)$. Store the dyadic matrix used in computations, with a deterministic approximation of each entry. An orthogonal matrix in the proof always means the exact reflection at **that same computed pair**. Thus no comparison of directions at two different nearly zero vectors is needed. The product maps $h$ to $O^\top h$ and the basis changes to $V O$. Also apply the corresponding right multiplication by $O$ to the known rows of $B$. The old exposed columns are unaffected.

For the newly exposed column $s+1$ in the unknown rows, supply a new independent vector of $\gamma_c$ entries, $c=C\lceil\log_2(N+1)\rceil$. Distinct calls receive disjoint independent draws. The known rows already contain their entries there. With the new stored data, multiply the exposed part of the rotated argument, through $s+1$, by the exposed full columns. Discard the remaining part of the argument and transform back by $U$, including the original $N^{-1/2}$ normalization. Keep the new bases and the increased count for future calls. Other fresh vectors, rows and scalars use $\gamma_c$ as well. These are all the proxy draws. In particular the proxy does not inspect a full fresh table.

Use $c$ fractional places for coarsened model words and for ordinary arithmetic with enough integer places for polynomial magnitudes. In the reflection computations use, for example, $4b$ fractional places for pair data, stored matrices and rotated entries. The construction makes sense even with a crude small-vector test. In detail, round each nonzero pair's reflection entries within $2^{-4b}$ using dyadic comparisons to the squares of the candidate ratios with the signs restored. This is polynomial in $b$ even for the smallest nonzero stored pair. Round each application back to $4b$ places. The unitarity of each exact step bounds the total Euclidean error in applying $O(N)$ such steps to polynomial-size data by $N^{O(1)}2^{-4b}$. This follows by summing the rounding errors and multiplying the norm bounds $1+O(2^{-4b})$ for the computed matrices. In the elimination step the just-killed coordinate is of this same small order and is never used in a later reflection of that list. This proves the asserted residual bound for the actual computed choices, without any inverse pivot estimate. All states remain polynomially bounded because there are only finitely many insertions of bounded vectors and products with polynomially bounded arguments. The ordinary fixed-length program can apply a model matrix as an exact dyadic product on $O_A(\log(N+1))$-bit data followed by rounding. Bisection gives the normalizations. All templates have fixed bounded lengths or polynomial cost in $b$, and the rotation lists act on only a fixed number of vectors and retained rows. Hence the one-sample work and bit count have the stated bounds.

### The joint circuit and proof of (1)

Generate the full original tape and use it in an ordinary printed sample. Even when pruning permits unused fresh bits to be absent, fill the full tape for the joint calculation, with unused bits independent. For the proxy use the leading $4c$ bits of each original non-square fresh index. At each fresh square matrix keep, in addition to the proxy state, the entire unexposed rectangular array of fine indices. It starts as the original fresh matrix tape. These extra arrays are used only in the joint circuit.

During a change of basis, rotate all unexposed rows in the unexposed block by the two-coordinate operations of (2) in the specified order. Each rotation on that block operates on disjoint pairs within a step, with separate auxiliary bits. When exposing a column, take the leading $4c$ bits of each exposed fine index for the proxy. Delete those indices from the unexposed block. For a transpose query use the identical prescription in the transposed coordinates. In particular the fine array is never rotated on a coordinate in an already exposed slice where that operation would mix known and unknown entries. A column-side change uses only unexposed column indices, and known rows there are rotated by ordinary numerical arithmetic.

Here is the relevant conditioning. Fix the model and non-square random data and expose just the proxy history, with the possibility of also revealing the full indices of deleted entries. Do **not** condition on the original sample value, auxiliary transition coins, unused originals, or successes of (3). At each step all remaining rectangular arrays are conditionally independent products of uniform indices. The next choice of transformation depends only on already exposed data. The symmetry calculation of (2) therefore preserves this product law. Exposing a fixed slice of that product leaves its complement independent and uniform. The induction also holds across interleaved matrix names. The extracted coarse indices have exactly the independent law stipulated for every call of the proxy. The original sample still uses its original fair tape.

For the approximation argument use an event on which every planar operation succeeds to the tolerance of (2) and every revealed coarse draw differs from its fine value by at most $C_1 2^{-c}$. The first exceptional probability is $N^{O(1)}2^{-\Omega(b)}$ by the preceding conditional laws and a union bound over $O(N^2)$ pairs. For a uniform index, the leading-bit coupling has error $O(2^{-c})$ off probability $O(2^{-c})$ by the normal quantile derivative bound of [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). In particular it is valid on the revealed indices, and on all other proxy draws. The second exceptional probability is $O_A(N2^{-c})$. These are unconditional bounds given $W$.

On this event form the full analysis matrix $\widetilde B$ in the current coordinates, joining numerically retained values to the fine $g_b$ values of the unexposed block. For each fresh matrix with original fine table $G$ one has
$$
               \|\widetilde B-U^\top G V\|_F
                    \le N^{C_2}(2^{-c}+2^{-c_2 b}),          \tag{5}
$$
for a fixed exponent and some $c_2>0$. Initially this is equality to zero. Each exact orthogonal change preserves Frobenius distances, and the computed step differs from that change on the current data by the bounds of (2) on the unevaluated block and ordinary rotation error on the known rows. Inserting coarse values costs the indicated single-coordinate error. There are polynomially many transitions and entries. Summing proves (5) using the exact orthogonal matrices defined from the very same computed choices. No continuity of those choices is assumed.

Thus the returned vector differs from $N^{-1/2}Gu$ by at most $N^{C_3}(2^{-c}+2^{-c_2 b})$ in Euclidean norm, by (5), polynomial bounds on the argument and operator, the residual estimate and arithmetic errors. This is a local error on the proxy's actual argument. Comparing with the original argument next uses only the linearity and polynomial bound of the *original* matrix. The fixed number of ordinary operations has polynomial Lipschitz and rounding bounds on the boxes as in [rounding is negligible for regular architectures](../theorems/ROUNDING_IS_NEGLIGIBLE_FOR_REGULAR_ARCHITECTURES.md), including when coefficients and model words are coarsened and endpoints are clipped. The polynomial exponents can be fixed independently of $C$ since all original draws are $O(\sqrt b)$ and $c\le b$ for all sufficiently large widths. The final difference on this event has the same form with another fixed power of $N$. On failure use bounded clipped outputs. Choosing $C$ large enough proves (1).

The joint circuit uses $O(N^2)$ two-coordinate operations, on fixed pairs in prescribed loops. Row and column positions of the residual block are determined by the orientation sequence, not by branch decisions. Each arithmetic and binary search routine on the short words has a uniform circuit and printer of cost $\operatorname{poly}(b)$ by the given draw templates and schoolbook operations. Overflow and zero tests can be padded with fixed bounded fallback arithmetic, and each pair of (3) uses the same arithmetic conventions in both directions. Full templates can be expanded and pruned as in [sampling in batches on wide programs](../theorems/SAMPLING_IN_BATCHES_ON_WIDE_PROGRAMS.md). All extra fair inputs, all gates and printing steps are thus covered by $\widetilde O(N^2)$. $\square$

### Distinctions

1. The marginal equality is exact at every finite width where $c\le b$. The high-probability approximation controls the variance only. A failure of the closeness test is **not** a reason to condition, discard, or resample the pair.
2. The compressed argument does not claim that $G$ after a finite rotation is orthogonally invariant. The actual finite transition can keep its input on part of the space. The idempotent diagonal part is needed for exact mass balance.
3. Both the independent proxy sampler and the joint correction sampler use only final model inputs and their own fair coins. There is no need for training information, the value of a conditional mean, or a table of all outcomes of any circuit. The hidden full matrix in (5) is available for analysis of the joint circuit and absent from the compressed marginal implementation.
4. This result allows variance bounds at exponentially large budgets after an unbiased correction. It alone supplies no fast method to apply a given dense **model** matrix to many different columns.

<a id="short-quantile-proxy"></a>

## A fast finite quantile proxy with exact coupling

### Quantile approximation

Let $c$ be a positive integer and $U$ a $4c$-bit integer. There is a deterministic uniformly printed circuit with $O(c^{11/4})$ gates and printing time per call after $\operatorname{poly}(c)$ setup, computing a dyadic $g_c^*(U)$ with $c$ fractional places and
$$
         \left|g_c^*(U)-\Phi^{-1}\!\left((U+1/2)2^{-4c}\right)\right|
                \le 2\cdot2^{-c} .                                   \tag{1}
$$
The cost is for NAND and includes the edges for uses of precomputed coefficients. Precisions are internal to the estimator. No explicit algorithm for rounding an exact quantile near an arbitrary dyadic boundary is required.

Reflect the quantile about $1/2$ and solve $Q(x)=v$ with $Q=1-\Phi$, $v\in[2^{-4c-1},1/2]$ the nearer tail probability, and $x\in[0,4\lceil\sqrt c\rceil]$. Use sign symmetry at the end. On this interval for all large $c$ the normal density $\phi$ is at least $2^{-20c}$, and the upper endpoint has tail probability below $2^{-4c-1}$ by the Gaussian tail estimate.

Compute $Q$ and $\phi$ to absolute error $2^{-100c}$ using truncated Taylor series for the exponential of $-x^2/2$ and its integral from zero. The degree is $O(c)$ by the bound $|x^2/2|=O(c)$ and the factorial remainder bound, taking the constant sufficiently large. Evaluate the polynomials in $z=x^2/2$ by Horner's rule with a final multiplication by $x$ for the integral. A point about precision is important. Naive unscaled Horner steps for powers of $z$ can amplify errors by $c^{O(c)}$. Use $O(c\log(c+2))$ working bits throughout, with a sufficiently large fixed constant. This covers the entire increase of bit length, accumulated rounding errors, and coefficients with enough extra bits by the same bound. Prepare these fixed coefficients, including the normalizing factor, once in polynomial time using factorials, the elementary arctangent formulas and square root bisection. One evaluation now takes $O(c^{1+\log_2 3}\operatorname{polylog}(c+2))$ bit operations by the multiplication argument of [small budgets](access.md#small-budgets).

First bisect for $O(\log(c+2))$ steps to distance $1/c$. If the absolute residual using the approximation is at most $2^{-90c}$, freeze that point. Then the distance is at most $2^{-69c}$ by the slope lower bound. All other comparisons have the correct sign. Next take $O(\log(c+2))$ steps
$$
                x\longleftarrow x+(Q(x)-v)/\phi(x)
$$
projected to the original interval, with approximate $Q,\phi$ and division to absolute error at most $2^{-50c}$ in the resulting step. This accuracy follows from the lower bound for $\phi$, the residual bound 1 and the evaluation errors, with division as in [small budgets](access.md#small-budgets). For current distance $e\le1/c$, the logarithmic derivative of $\phi$ on the interval has absolute value $O(\sqrt c)$, so the derivative varies by at most $O(\sqrt c\,e)$ relative to its value at the iterate up to the root. The next error is at most $C\sqrt c\,e^2+2^{-50c}$. This stays in the indicated range at large $c$. While $e\ge 2^{-20c}$ the rescaled error $2C\sqrt c\,e$ squares or improves, and after entering $e<2^{-20c}$ this last bound persists. This proves (1) after the final rounding. All loops have prescribed lengths and use masks. Since $1+\log_2 3<11/4$, the stated costs follow.

### Use at every budget

In [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) use $c=C\lambda$ with $\lambda=\lceil\log_2(N+1)\rceil$. Replace the proxy draws in **both** circuits by $g_c^*$ applied to the same kinds of uniform ranks as there. The original fine sampler can still be arbitrary by [Exact quantile recoding](access.md#exact-quantile-recoding). The binary searches with guaranteed monotonicity are performed on the fine numerical function $h_b$ alone. The exposure procedure is unchanged. The leading-bit approximation to the fine draws remains accurate within $O(2^{-c})$ off probability $O(2^{-c})$. The proxy therefore has exactly its specified law, including when numerically rounded.

Use only $O_A(c)$ bits for the proxy bases. For a nonzero computed pair use exact comparisons of squared candidate ratios by bisection at $2c$ places to approximate the reflection. The operands and trial ratios take $O_A(c)$ bits and each of $O_A(c)$ steps takes $O_A(c^{\log_2 3})$ gates by exact multiplication. Keep the original zero convention, and round rotations and transformed entries at $2c$ places. In the *joint* circuit alone form a finer approximation to the exact reflection at this same pair, at $4b$ places. Use the finer one in the transition tests on unexposed entries, including both directions. This meets the error required in (2) of the coupling theorem and retains the same symmetry. It never changes the coarser updates of the known rows or of the bases used in the proxy.

In the proof of (5) there, measure errors against the exact orthogonal matrices defined from the computed pairs. Orthogonality and the telescoping bound on $O_A(N)$ steps now give $N^{O_A(1)}2^{-2c}$ error from the rotation arithmetic. Indeed the product of the step norms is bounded by $(1+O(2^{-2c}))^{O_A(N)}$, bounded for $c\ge\lambda$. The eliminated-coordinate errors have this same bound. Propagation through the rest of inference remains polynomial with exponents fixed before choosing $C$, since all bit errors are absolute and all denominators in reflections are handled by exact square comparisons. The same conditional $N^{-A}$ bound for any prescribed $A$ follows on increasing $C$.

Thus the proxy uses $O_A(N\lambda)$ independent bits, and its cost and printing time per call are
$$
                    O_A(N\lambda^{11/4})                            \tag{2}
$$
besides model preparation and ordinary $O_A(\lambda)$-bit products with the dense model matrices. This includes all the fresh matrix operations, even for repeated and transposed uses. One-time $\operatorname{poly}_A(\lambda)$ coefficient setup fits (2) at large widths. The joint correction retains its $\widetilde O_A(N^2)$ cost. The power margin below 3 in (2) will permit a sharper full price for large batches.

<a id="exact-quantile-recoding"></a>

## Recovering exact uniform ranks from arbitrary discrete Gaussian samplers

This removes a convention needed for the binary searches of [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling). It suffices for [loop program](../definitions/LOOP_PROGRAM.md) to supply a uniformly printable polynomial-size sampler with the specified law. No access to the inverse of its tape map or a monotone implementation of the exact normal quantile is required.

### Estimate

Put $M=2^{4b}$, $\delta=2^{-b}$ and let $g_b(u)$, $0\le u<M$, be the prescribed rounded normal quantile at $(u+1/2)/M$. For every sufficiently large $b$ the following maps have uniformly printed Boolean circuits of size and printing time $\operatorname{poly}(b)$.

1. A deterministic nondecreasing dyadic $h_b$ on $\{0,\ldots,M-1\}$ with $\sup_u |h_b(u)-g_b(u)|\le 24\delta$.
2. A randomized map from a **value** $X$ of law $\gamma_b$ to an integer $U\in\{0,\ldots,M-1\}$ using just $8b$ extra independent fair bits such that $U$ is exactly uniform and
$$
             \Pr\{|X-h_b(U)|>24\delta\}\le M^{-1}.                  \tag{1}
$$

All assertions hold conditionally on any external data given which $X$ has exactly its specified law and the additional bits are independent fair bits. A product of draws with independent auxiliary tapes gives a product of exact uniform indices, also at fixed model.

### Finding short bins with exact counts

Work with the ordinary normal distribution and take $R=3\lceil\sqrt b\rceil+1$. All the ordered midpoint quantiles lie in $[-3\sqrt b,3\sqrt b]$ for sufficiently large $b$ by the normal tail estimate. In particular there is no clamping. A boundary between grid values can be taken at $t=(j-\tfrac12)\delta$. When $M\Phi(t)$ is separated from the half-integers, there is no tie at the boundary and the number of ranks whose value is below the boundary is
$$
             \left\lfloor M\Phi(t)+\tfrac12\right\rfloor.           \tag{2}
$$

For every multiple $j$ of 16 with $|j|\delta\le R$, choose a shifted boundary $t+i\delta$, $0\le i\le6$, as follows. Approximate each $M\Phi(t+i\delta)$ to absolute error at most $2^{-18b}$. Use the first whose **computed** distance from the half-integers is at least $2^{-15b}$. All these evaluations have polynomial bit cost. For instance integrate the degree-$O(b)$ Taylor polynomial of $\exp(-x^2/2)$ on the interval from 0 to the argument. Since $x^2/2=O(b)$, a sufficiently large fixed multiple of $b$ terms gives the required precision by the factorial remainder bound. Use rational arithmetic and approximate $(2\pi)^{-1/2}$ to sufficient precision by the geometrically convergent arctangent formulas and bisection of [local computation](../theorems/LOCAL_COMPUTATION.md). Round only with a proved error below the given tolerance.

At least one such shift exists. Let $F=M\Phi$. The derivatives of orders 5 and 6 are $M\phi\,\mathrm{He}_4$ and $-M\phi\,\mathrm{He}_5$, for the normal density $\phi$ and probabilists' Hermites. Their two polynomial factors have no common real zero by the three-term recurrence down to $\mathrm{He}_0=1$. Therefore the maximum of their absolute values is bounded below by an absolute positive constant on the whole line. Choose $r\in\{5,6\}$ giving such a bound at $t$. Over $[t,t+6\delta]$ the same polynomial keeps its sign and at least half that bound, since its derivative grows only polynomially in $b$ there. Also $\phi(x)\ge2^{-8b}$ on all these intervals for sufficiently large $b$. For the $r$th forward difference this gives
$$
 \begin{aligned}
 \Delta_\delta^r F(t)
   &=\int_{[0,\delta]^r} F^{(r)}(t+x_1+\cdots+x_r)\,dx,\\
      2^{-11b}&<|\Delta_\delta^r F(t)|<\tfrac14 .
 \end{aligned}
$$
The lower bound uses $\delta^r M\,2^{-8b}\ge 2^{-10b}$. The upper bound follows from $\delta^r M\,\operatorname{poly}(b)=o(1)$. If every candidate failed the test, all $r+1$ values would be within $2^{-15b}+2^{-18b}$ of half-integers. Their forward difference would be within $2^r(2^{-15b}+2^{-18b})$ of an integer because the coefficients sum to zero. This contradicts the bounds. Thus (2) is exactly computable at every chosen boundary.

Use all chosen boundaries from $j=-R2^b$ to $j=R2^b$ inclusive. Their spacing lies between $10\delta$ and $22\delta$. Every output value lies in a bin between consecutive boundaries. The corresponding rank sets are consecutive integer intervals with endpoints given by (2), possibly empty. Given a rank, binary search the ordered boundary count function, allowing ties, to find its bin in $O(b+\log b)$ probes. Given a value, binary search the boundaries themselves. Neither search tabulates the exponentially many bins. Set $h_b$ to the leftmost grid point in each nonempty bin. It has the claimed monotonicity and accuracy.

The bin containing rank 0 contains exactly one rank. Indeed let $u_0,u_1$ be the unrounded quantiles of ranks 0 and 1. Then
$$
       1/M=\int_{u_0}^{u_1}\phi(x)\,dx\le (u_1-u_0)\phi(u_1),
       \qquad \phi(u_1)\le C(1+|u_1|)\Phi(u_1)=O(\sqrt b/M).
$$
The last inequality follows by integrating $\phi$ from $|u_1|$ to $|u_1|+(1+|u_1|)^{-1}$ and using the lower bound by a constant times $\phi(u_1)$ there. Consequently $u_1-u_0\ge c/\sqrt b$ and even after rounding they lie in distinct bins. Call this singleton the reserve.

### Exact dyadic balancing by the reserve

For each ordinary nonempty bin of rank interval $[a,a+n)$, define $K_n,r_n$ by
$$
           M^2=nK_n+r_n,\qquad 0\le r_n<n.
$$
If $X$ belongs to the bin, generate $T$ uniform in $[0,M^2)$ using the $8b$ fresh bits. If $T<nK_n$, return $U=a+\lfloor T/K_n\rfloor$. Otherwise return $U=0$. All of these operations take $\operatorname{poly}(b)$ bit work including integer division. Endpoints of cardinalities up to $M^2$ are represented with $8b+1$ bits.

When $X$ belongs to the reserve, use the same number of fresh bits to generate independent uniform $J,V\in[0,M)$. For $J\ne0$ compute the size $n$ of the bin at rank $J$ via the preceding search. Return $U=J$ if $V<r_n$ and return $U=0$ otherwise, also returning zero at $J=0$.

At each ordinary rank $j$ with bin size $n$, the exact probability is
$$
 \Pr(U=j)=\frac nM\frac{K_n}{M^2}
       +\frac1M\frac1M\frac{r_n}{M}=\frac1M.
$$
Thus zero has the same probability by normalization. A bin mismatch has exactly one of $U=0$ and $X$ in the reserve. The two directional mismatch probabilities agree because the two reserve probabilities equal $1/M$. For the direction out of the reserve, the probability is bounded by $M^{-1}\max_n(r_n/M)$. The largest bin has mass $O(\delta+M^{-1})<1/2$ for large $b$ by the normal density bound and midpoint mesh, so $r_n/M<n/M<1/2$. This gives total mismatch at most $1/M$. Within a common bin the error is bounded by $22\delta$. This proves (1). The reserve can be handled with just one proposed rank, so the work remains polynomial, with no summation over all ranks.

### Substituting into the joint circuit

Generate the true fresh values by any exact sampler in [loop program](../definitions/LOOP_PROGRAM.md), in particular before pruning, and run the ordinary sample with its original fresh data. Apply the preceding rank recoding independently to each fresh value, taking the new uniform indices as the initial full fine arrays. The new fine numerical function is $h_b$ throughout. Its proximity to the monotone $g_b$ is uniform, so the one-dimensional probability estimate in (4) of [exact discrete gaussian coupling](access.md#exact-discrete-gaussian-coupling) has the same $O(2^{-b}+M^{-1})$ absolute error on all the central bins. All the exact counts for the planar transitions can now be obtained by binary search of $h_b$ itself. The unexposed product law and its adaptive preservation remain exact.

For the independent proxy define every coarse draw as $h_c(J)$ for a uniform $4c$-bit integer $J$. In the joint circuit expose leading $4c$ bits as before. By the lemma at precisions $c,b$, approximate monotone values at either end change the leading-bit coupling error by at most $24(2^{-b}+2^{-c})$. The extra failure probability of the initial recodings is $O(N^2/M)$ by (1), and the extra initial discrepancy in Frobenius norm is $O(N2^{-b})$ per matrix on their successes. These additions are negligible in the stated conditional bound, while each of the two finite marginals remains exact for its own specified sampling rule. Independent proxy calls use only $4c$ fresh bits per scalar draw, as required. The extra $8b$ recoding bits per original value occur only in the quadratic-cost joint circuit.
