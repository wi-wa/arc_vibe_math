# Motivation

We want definitions of neural network training and inference, of estimators for the conditional mean of a model’s output, and of what makes an estimator mechanistic.

## Design goals

- **M1.** Encode training and one inference on a fresh sample in full.
- **M2.** Make the definitions constructive enough to specify algorithms.
- **M3.** Cover common architectures and training procedures, including transformers, xLSTMs, CNNs, backpropagation and optimiser steps.
- **M4.** Analyse supplied weights in the worst case. Average over random initialisation and training data when those are the inputs.
- **M5.** Keep each class as narrow as its intended applications allow.
- **M6.** Treat anything an adversary can select in the worst case. Make randomness, precision and costs explicit so that a definition cannot hide unbounded quantities or hard computations.
- **M7.** Include sampling and cumulant propagation as estimators.

## Reusing an explanation

Training can change what a hidden unit detects. Can we use the resulting weights to predict behaviour when the input law changes? In [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer]] we compile those weights before learning which law to use. Once the law is disclosed we allow a constant number of passes up to logarithms, even at high accuracy. The [[FEATURE_LEARNING|feature-learning class]] tests whether this works when training changes hidden responses on fresh inputs from the same environment. [[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]] separates the information lost in the record from the error of computing with it.

## Two estimators

Sampling averages $m$ independent runs of inference on one model. Its mean squared error is the variance of one output divided by $m$, at the cost of $m$ forward passes. Summing over budgets gives logarithmic growth.

[[resources/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING/ESTIMATING_THE_EXPECTED_OUTPUT_OF_WIDE_RANDOM_MLPS_MORE_EFFICIENTLY_THAN_SAMPLING.md|ARC’s cumulant propagation]] reads the weights of a random width-$n$ multilayer perceptron and propagates approximate cumulants of the activations without sampling. For polynomial activations ARC obtains mean squared error $O(\varepsilon^2)$ in time $O(n/\varepsilon^2)$ when $\varepsilon^2=O(n^{-2})$. Sampling takes time of order $n^2/\varepsilon^2$. [[resources/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS/OUTPERFORMING_MONTE_CARLO_IN_THE_AVERAGE_CASE_USING_MECHANISTIC_ESTIMATORS.md|ARC’s broader conjecture]] asks whether every computation admits estimators with a bounded sum of squared errors over all budgets.

## How the definitions fit together

A [[SPEC|spec]] determines a [[STAGED_PROCESS|staged process]] at one scale. An [[ADMISSIBLE|admissible]] [[ARCHITECTURE|architecture]] describes the family across scales. An [[ESTIMATOR|estimator]] prints a circuit on the weights, optionally with advice from an [[EXPLAINER|explainer]]. Its budget is measured in samples. [[ERROR_AND_ADVANTAGE|Error and advantage]] measure its performance.

[[MECHANISTIC_TO_ORDER_K|Order $k$]] asks for the accuracy of about $N^{k+1}$ samples at the cost of about $N^k$ passes. [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22]] achieves this on scalar-free random networks with a budget exponent of only $\lceil k/2\rceil$. [[FORWARD-PASS_FORM|Forward-pass forms]] still need about $N^{k+1}$ passes on ReLU networks ([[SAMPLING_IS_NOT_MECHANISTIC_ON_RELU_NETWORKS|Theorem 31]]) and, with polynomially bounded sums of absolute coefficients, on a one-layer window network ([[ONE_DENSE_LAYER_SEPARATES_ORDER_K_FROM_FORWARD_PASSES|Theorem 24]]). A structural definition remains open. See [[CLASSES|classes]] for the trained cases.

## Shared notation and conventions

- $N\ge1$ is the integer scale and $m\ge1$ the integer budget. Constants $\kappa,K,c,\gamma,\delta$ are independent of $N,m$. They may depend on the architecture and, for order statements, on $k$ unless specified otherwise.
- Deterministic programs run on a fixed random-access machine. Unit-cost words hold $N,m$ and a node name of any circuit being read or printed. Each edge costs one step to read or print. Only circuit inputs supply randomness.
- $|x|$ denotes text length or set size. A $b$-bit number lies in $2^{-b}\mathbb Z\cap[-2^b,2^b]$ and uses $2b+2$ bits (sign and binary magnitude, with a unique zero). Round sums and products toward zero and clamp to that set.
- $\gamma_b$ is the law of the nearest $b$-bit number to $\Phi^{-1}((U+1/2)/2^{4b})$, with ties rounded toward zero, $U$ uniform on $\{0,\ldots,2^{4b}-1\}$ and $\Phi$ the standard normal distribution function.
- For a matrix with $N$ columns, $\bar M=N^{-1/2}M$. Apply $x_+=\max(x,0)$, $|x|$, $x^2$ and $\min(1,x)$ entrywise. Write $\odot$ for entrywise multiplication.
- Expectations and variances cover all random inputs unless conditioned. Every process computes one scalar.

## Two comparisons

[[REPLICATION_ACROSS_BUDGETS|Theorem 41]] tests the change of an estimator when the budget doubles. [[GAUSSIAN_REPLICA_OBSTRUCTION|Theorem 42]] tests whether a change in width can be realised by recoding a smaller Gaussian input. The first concerns errors summed over budgets. The second concerns the dimension of a joint Gaussian representation. See the [main text](../MASTER.md) for the scope of each result.
