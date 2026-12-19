# Motivation

- We are looking for the right definition of “neural network training and inference process”.
- We are looking for the right definition of “estimators” for this process.
- We are looking for the right definition of an estimator being “mechanistic”.

## Important motivating intuitions

**M1.** We want to be able to encode the whole definition of a neural network training process and how it processes a single sample.

**M2.** We want our definitions to allow for construction of algorithms.

**M3.** This definition should be rich enough to capture all common training processes, like transformers, backprop, optimizer steps, xlstms, cnns.

**M4.** If we take trained weights as inputs, we care about worst case. If we take as input random init and train samples, we care about average case.

**M5.** We want our definition to be as narrow as possible, so we can prove as strong things as possible, without ruling out anything that could happen in reality.

**M6.** Many definitions make all natural theorems impossible to prove, because of unbounded quantities, infinite precision, encoding NP-hard problems in objects. We think the way to rule out these is by carefully considering average vs worst case. The intuition for avg vs worst case is “Adversarially Selected things should be analysed worst-case, everything else average case, and we should be paranoid about what’s adversarially selected”.

**M7.** Sampling and cumulant propagation should be encodable as “estimators”.

## Two estimators

Sampling averages $m$ independent runs of inference on one model. Its mean squared error is the variance of one output divided by $m$, at the cost of $m$ forward passes. Summing over budgets gives logarithmic growth.

[[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s cumulant propagation]] reads the weights of a random width-$n$ multilayer perceptron and propagates approximate cumulants of the activations without sampling. For polynomial activations ARC obtains mean squared error $O(\varepsilon^2)$ in time $O(n/\varepsilon^2)$ when $\varepsilon^2=O(n^{-2})$. Sampling takes time of order $n^2/\varepsilon^2$. [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s broader conjecture]] asks whether every computation admits estimators with a bounded sum of squared errors over all budgets.

## How the definitions address the aims

1. A [[SPEC|spec]] determines the entire computation. A [[STAGED_PROCESS|staged process]] describes training and one inference. An [[ADMISSIBLE|admissible]] [[ARCHITECTURE|architecture]] describes the family across scales.
2. An [[ESTIMATOR|estimator]] prints a circuit on the weights, possibly helped by an [[EXPLAINER|explainer]]. Its budget is measured in samples. [[ERROR_AND_ADVANTAGE|Error and advantage]] measure its performance.
3. [[MECHANISTIC_TO_ORDER_K|Mechanistic to order k]] specifies accuracy. [[BLACK-BOX_ESTIMATOR|Black-box estimators]] and [[FORWARD-PASS_FORM|forward-pass forms]] help test this choice. On one family an estimator reaches every order, while forward-pass forms need about $N^{k+1}$ passes at order $k$, as many as independent sampling up to logarithms ([[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]]). The same separation holds on random ReLU networks ([[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]]). On scalar-free random networks, order $k$ is loop order $k$ of the diagram expansion ([[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]]). A structural definition remains open.

## Shared notation and conventions

- $N\ge1$ is the integer scale and $m\ge1$ the integer budget. Constants $\kappa,K,c,\gamma,\delta$ are independent of $N,m$. They may depend on the architecture and, for order statements, on $k$ unless specified otherwise.
- Deterministic programs run on a fixed random-access machine. Unit-cost words hold $N,m$ and a node name of any circuit being read or printed. Each edge costs one step to read or print. Only circuit inputs supply randomness.
- $|x|$ denotes text length or set size. A $b$-bit number lies in $2^{-b}\mathbb Z\cap[-2^b,2^b]$ and uses $2b+2$ bits. Round sums and products toward zero and clamp to that set.
- $\gamma_b$ is the law of the nearest $b$-bit number to $\Phi^{-1}((U+1/2)/2^{4b})$, with $U$ uniform on $\{0,\ldots,2^{4b}-1\}$ and $\Phi$ the standard normal distribution function.
- For a matrix with $N$ columns, $\bar M=N^{-1/2}M$. Apply $x_+=\max(x,0)$, $|x|$, $x^2$ and $\min(1,x)$ entrywise. Write $\odot$ for entrywise multiplication.
- Expectations and variances cover all random inputs unless conditioned. Every process computes one scalar.
