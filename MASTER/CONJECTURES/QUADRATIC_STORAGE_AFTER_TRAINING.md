# STATEMENT

**Conjecture 13.** Take the experiment of [[TRANSFER_AFTER_A_HIDDEN_LAYER_UPDATE|Conjecture 12]], without assuming its conclusion. For [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer]] on the matched test, every sequence of records of capacity $s_N=o(N^2)$ bits satisfies
$$
                    \liminf_{N\to\infty}a_{\rm matched}>0.
$$
Allow unlimited computation. Give the encoder and decoder the training input, including its quantile signs, and independent shared coins for free. The encoder may also see the initial and trained weights. Every other model-dependent datum available at disclosure counts toward $s_N$.

# MOTIVATION

One training sign $\tau_i$ tells us the value of the sign if the environment fixed that coordinate. It leaves the reveal indicator $J_i$ Bernoulli with parameter $p=1/4$. Given the training example, the variables $\tau_i(J_i-p)/\sqrt{p(1-p)}$ are independent, centred and of unit variance. Their products over pairs of distinct coordinates give a quadratic number of orthogonal tests. The key question is whether enough of their correlation with the network survives the simultaneous update.

The lower bound concerns information crossing disclosure. It would leave open the time needed to use a record containing the trained weights.
