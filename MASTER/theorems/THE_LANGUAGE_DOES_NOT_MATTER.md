# STATEMENT

**Theorem 1.** For [[LANGUAGE|languages]] $L,L'$ there is a linear-time translation of every circuit over $L$ to one over $L'$ with identical inputs, outputs and function. Its cost lies between $1/c$ and $c$ times the original for a fixed $c$. It maps training to training and preserves the model. All the open statements are therefore invariant under the language choice.

# PROOF

Implement each $L$ gate by a fixed NAND circuit reading every input, retaining its value node. Replace training gates inside training, preserving closure under parents and the model nodes. To use an $L'$ pair on an $L$ process, translate the supplied part to $L'$, run the corresponding printer and translate its circuit back to $L$. Keep the order of the model nodes at the interface. If the explainer reads an internal replacement node, recompute it from the original training nodes. Costs and steps change by constant factors and errors are unchanged. Neither [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|Definition 13]] nor [[MECHANISTIC_TO_ORDER_K|Definition 14]] depends on $\kappa$. [[LOOP_PROGRAM|Definition 15]] uses NAND in every language.
