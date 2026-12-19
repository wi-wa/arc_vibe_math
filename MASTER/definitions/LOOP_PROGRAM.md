# Loop program

A loop program has grammar

$$
P ::= x\gets\operatorname{gauss}(n_1,\ldots)
\mid x\gets\operatorname{op}(y_1,\ldots,y_j)
\mid P\,;P\mid \operatorname{repeat}\ n\ \{P\}.
$$

Sizes, counts, coefficients and precision $b$ are fixed expressions in $N$ built from polynomials, rounded rational powers and rounded logarithms. Variables are tensors of $b$-bit numbers as in [[motivation|the notation]]. Gaussian draws fill a tensor with independent $\gamma_b$ entries. Operations include entrywise sum, product, maximum and comparison $\mathbf1[x>y]$ between tensors or a tensor and a scalar or coefficient, matrix product, transpose and the sum of all entries. Use schoolbook NAND arithmetic. The model assumes a fixed family of NAND circuits for $\gamma_b$ of size polynomial in $b$. Both families must be printable in time linear in their size.

A **loop architecture** consists of loop programs $(T_A,I_A)$. Inference may read variables written by training, called model variables. Training reads nothing written by inference. The last variable of $I_A$ is a scalar $S$, clamped to $[0,2-2^{-b}]$ for output. Concatenate the programs and prune gates and inputs with no path to an output bit. The remaining gates and inputs of $T_A$ form the training part.

# RELATION TO MOTIVATION

[[motivation|M2 and M5]] call for a small language with fixed compilation and explicit precision. It lacks division and exponentials, so softmax and normalisation layers cannot be written literally. The general [[ARCHITECTURE|architecture]] allows them. An instruction for normalisation would let an untrained scalar-free program write

$$
u/\sqrt{\operatorname{mean}(u\odot u)}-u=-\tfrac1{\sqrt2}N^{-1/2}Gu+O(N^{-1}),\qquad G=\sqrt{N/2}\,\big(\operatorname{mean}(u\odot u)-1\big),
$$

for a Gaussian vector $u$. This vector has size $N^{-1/2}$ and a common random factor, like the one of [[ONE_STEP_AT_THE_CRITICAL_RATE_MAKES_A_SMALL_VECTOR|Theorem 29]]. So normalisation could enter the scalar-free classes only with a non-degeneracy condition.
