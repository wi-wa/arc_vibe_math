# Dense windows and memory

[Master](../../MASTER.md) · [Window model](../theorems/ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES.md) · **Research claims under review**

Fix depth $d\ge2$ and target mean squared error $\widetilde O(V_N N^{-\beta})$ for fixed $\beta>0$. A scan reads the designated bits once in a common fixed order. Charge the product of scans and maximum state bits, including control and output. Charge at least one bit per scan. Allow private coins. Compare exponents of $N$, ignoring fixed logarithmic powers.

| Which bits are charged? | Two layers | Three or more layers |
|---|---|---|
| Only the last hidden matrix, with the other model bits freely readable | $\min(\beta,2)$ | $\min(\beta,2)$ |
| The entire model | $\max(1,\min(\beta,2))$ | $\min(1+\beta,2)$ |

The proposed lower bounds allow any fixed layout of the individual model bits or their independent sampler bits. The proposed upper bounds choose a suitable layout, with polynomial work and uniformly computable cutoffs. For the full model the same exponents are proposed for Boolean treewidth and pathwidth with a single vertex per input bit, including any computation that supplies advice.

At $\beta=1$ the last matrix alone costs exponent one at all depths. Charging the full input raises this to two at depth three. At $\beta=2$ every entry in the table is two. A memory bound by itself cannot settle whether the order-one budget of $\widetilde O(N^3)$ gates suffices.

## Where the upper bounds come from

For the last matrix alone one can trade recomputation for space. In the notation of Theorem 24 the selector $g$ is supported on at most a polylogarithmic number of coordinates outside a negligible event. Indeed, first bound $Nq$ and $|T|$ by squared logarithms, then use $\Pr(|uv|\le x)=O(x(1+|\log x|))$ for independent standard normals. Conditional binomial tails give the claim. Keep the selected coordinates of $R$ fresh samples and $R$ partial row sums. At each entry of the last matrix recompute the required coordinate of the preceding layer using the freely readable data. Recursing to fixed depth takes only a stack of fixed depth and logarithmic-length indices. The resulting state costs $\widetilde O(R)$ bits but the work can reach $\widetilde O(RN^{d+1})$. The sample average gives the exponent $\beta$ with $R$ of order $N^\beta$. Storing the whole matrix instead caps the exponent at two. The finite word version must also guard the support cutoff and account for pruned model bits.

For full scans at depth at least three, keeping two consecutive activation tables for $R$ samples costs $\widetilde O(NR)$ bits. Reading a layer a row at a time suffices. At depth two one can instead read the selectors and readout first, then the first matrix by columns and the second by rows. Store the active first-layer columns. For each of $R$ independent samples store only its inputs on the active coordinates and two running scalars for the readout and squared norm. At each row of the second matrix recompute the first activation vector of each sample in turn from the stored columns. Only the current row and one such vector need be in memory together. On the support cutoff this needs $\widetilde O(N+R)$ bits. For $R$ of order $N^\beta$ this gives the middle entry of the table through $\beta=2$. Beyond that point one can store both matrices. The schedule describes the upper bound on complete words. Transfer to arbitrary pruned words requires the visibility check above.

## What remains to check

The lower bounds need a communication argument on the true conditional mean. A cut through a scan can transmit the retained state at each crossing. A small Boolean separator can likewise transmit its gate values in topological order. Turning these observations into the exponents in the table requires a cut with sufficiently many independent private bits and a quantitative lower bound after conditioning on the public bits.

The critical test conditions on about $\beta\log_2 N-O(\log\log N)$ active selectors and no partial selector. It leaves a polynomial number of sign patterns. On the last matrix one has to retain the variation of the scalar readout across these patterns. At depth three and above one can instead cut the penultimate matrix. The last matrix then supplies independent comparisons of the resulting activations. The extra factor $N$ in the proposed lower bound depends on proving that those comparisons survive conditioning and clipping. The table is a record of the proposed tradeoffs. These communication estimates are not assumed in any work lower bound in the main text.
