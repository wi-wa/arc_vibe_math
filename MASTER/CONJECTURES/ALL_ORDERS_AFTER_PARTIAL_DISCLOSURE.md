# STATEMENT

**Conjecture 11.** Take any $A\in\mathcal A^\circ_{\rm wide}$ from [[CLASSES]] and designate the quantile signs of one fresh Gaussian vector. For any fixed dyadic $0<p<1$, the reference and independent sign reveal tests at probability $p$ admit advice-free [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|transfer]] to every order.

The stronger target is the budget of [[RANDOM_WIDE_NETWORKS_ARE_MECHANISTIC_AT_EVERY_ORDER|Theorem 22(c)]]. At order zero use polylogarithmic passes. At fixed $k\ge1$ and $\delta>0$ aim for
$$
       \widetilde O(N^{\lfloor(k-1)/2\rfloor+1/4+\delta})
$$
passes, including compilation, record and decoding.

# MOTIVATION

[[INFORMATION_IN_A_TRANSFER_RECORD|Theorem 44]] gives $V_e\ge(1-p)V_{\rm ref}$. The accuracy scale therefore stays comparable to that of Theorem 22. The challenge is to reuse the calculation after the mask is disclosed.

For the network in [[RELU_NETWORKS_ARE_MECHANISTIC_TO_ORDERS_0_AND_1|Theorem 10]] a visible sign can be absorbed into the corresponding first-layer column. The coordinate then has a fresh Gaussian magnitude. A hidden coordinate is an ordinary fresh Gaussian. The independent mask is a finite public variable at each site. Extending [[MARKED_SITE_SUMS]] and [[GAUSSIAN_TRANSCRIPTS]] to these public variables would address the mixture of site laws. The current [[WIDE_ARCHITECTURE|wide syntax]] only draws Gaussian model variables.
