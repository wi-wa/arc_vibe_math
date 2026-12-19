# STATEMENT

**Theorem 34.** A single [[ADMISSIBLE|admissible]] architecture $U$ suffices for [[IS_ADVICE_ENOUGH|Question 8]]. The following are equivalent.

1. Every admissible architecture has a pair with a sublogarithmic error sum.
2. $U$ has a pair with a sublogarithmic error sum.
3. There are **common** $K,\delta>0$ such that every admissible architecture has a pair satisfying the bound in [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|Definition 13]] with $K,\delta$.

The cost constants in 3 may depend on the original architecture. There is also a computable transformation from the text of an architecture to the two programs, given a single successful pair for $U$. Without a supplied bound on the architecture printer, this transformation preserves a common exponent, allowing the multiplicative error constant and the cost constant to depend on the architecture. With a supplied valid integer bound it gives the common constants in 3.

The equivalence and transformation also hold for bounded sums, with a common sum bound in 3. Both versions hold on restricting to inputs-only training ($t_T=0$), using an inputs-only $U_0$. In this class a pointwise bound $a_{n,m}(U_0)\le f(m)$ transfers with the same $f$ to every architecture given its printer bound. The pair for $U$ may depend on its program. A [[ANALYSER_AND_UNIVERSAL_PAIR|universal pair]] must handle arbitrary staged processes directly.

# PROOF

## The architecture $U$

Write the scale as $n=2^a o$ with $o$ odd. In the high and low digits of $(o-1)/2$ encode $N\ge1$ and a self-delimiting program $A$, respectively, parsing at the low end. For every fixed $A$ the odd part for $(A,N)$ is $O_A(N)$. With a fixed universal interpreter simulate $A(N)$ for $n$ steps, recording its printed circuit. Require a valid staged process with at most $n$ edges. A failed parse, invalid process or timeout uses an identity-padded fresh fair bit. In $U_0$ also require that the training have no gates.

On success let $C$ be that process, $T=t_T(C)$, $s=t_I(C)$, $r$ its output length. Add a fresh inference bit $\xi$ and append it, through gates, as the last output. Pad on the more expensive side.

* If $T<s$, extend the path from $\xi$ by $n$ identities in inference. The training part is unchanged.
* If $T\ge s$, add a fresh training input with a chain of $n$ identities ending at a new model node $z$. Compute the extra inference output as $\xi\oplus(z\land\neg z)$. The old model nodes can be kept first in the model order.

Use fixed gate implementations throughout. Writing $T',s'$ for the padded costs gives $T'=T$, $s'=s+O(n)$ in the first case, and $T'=T+O(n)$, $s'=s+O(1)$ in the second. In either case
$$
 f'=f_C+2^{-r}\xi,\qquad \mu'=\mu_C+2^{-r-1}.
 \tag{1}
$$
Thus noise is strictly positive even for an original noiseless process. Checking validity only needs the topological, parent, child and output conditions in [[CIRCUIT|Definition 2]] and [[STAGED_PROCESS|Definition 4]], and can be done in $O(n)$ time. One can clock the reading of records too, with fixed linear allowances for the valid format by [[SIZES|Theorem 2]]. The architecture has cost $\Theta(n)$ and prints in $O(n)$ time, including failures.

For any fixed admissible $A$ there is a distinguished scale $n=n(A,N)$ for every $N$. Run the simulation to completion, count its interpreter steps, and choose the **least** length with the prescribed odd part large enough for the clock and total edge count. This can be done in $O_A(T+s)$ time, with
$$
 T+s\le n\le C_A(T+s).
 \tag{2}
$$
Indeed the odd part is $O_A(N)=O_A(T+s)$, the interpreter has fixed overhead for fixed $A$, and the available lengths double. Use the same fixed simulation and record conventions in these calculations. At this scale $U$ prints precisely the specified padded circuit. In particular $T'=O_A(T)$ even when $T=0$, and $s'=O_A(s)$ in both cases.

For $U_0$ and a fixed inputs-only $A$, $T=0$ so $n=O_A(s)$. At any budget the estimator can reconstruct the padded inference circuit, run the estimator for $U_0$ at $(n,m)$ and subtract $2^{-r-1}$ exactly, clipping at zero. This costs $O_A(ms)$ and only decreases the squared error. In particular it transfers any bound $f(m)$ common to the scales of $U_0$.

## Transferring a pair with a known printer bound

Fix a pair $E_U,B_U$ for $U$. Suppose for now that a bound for $A$ in [[ADMISSIBLE|Definition 6]] is given. Fix a constant $D_A$ large enough for the original simulation and construction of $n$ in at most $D_A(T+s)$ steps, counting also the $N$ test and decoding work. We use the training prefix method in [[ADVICE_BUYS_SAMPLES|Theorem 6]] and [[TRAINING_CAN_BE_REMOVED_FROM_CONJECTURE_6|Theorem 19]].

The explainer knows $N,T$ and the training circuit. When $T=0$ it sends nothing. Otherwise attempt the construction with clock $2D_AT$, sufficient whenever $T\ge s$.

* On timeout or success with $T<s$, send the values of the training inputs with a training child, ordered by first occurrence as a training edge tail. There are at most $T$. The other inputs of training belong to the model by [[STAGED_PROCESS]]. These data and the model therefore suffice to reconstruct every training value. Use even advice length by appending one dummy bit if necessary. This branch occurs only when $T<s$.
* On success with $T\ge s$, simulate $E_U$ on the actual padded training part at the distinguished scale. The explainer generates the added training bit and its copies with its own independent fair coins and wires the old nodes to their actual values. It sends the new model bit $z$ and the advice from $E_U$. **Prepend** the ordinary average of $R_0$ independent samples on the actual model, where $R_0$ is the largest power of two at most $\min(T/s,2^q)$ and $q$ is the number of fresh inference bits in $C$. The average uses $r+\log_2 R_0$ bits. Use odd total length by appending a dummy bit if needed.

Copying through fixed identity gates makes all advice bits valid outputs. In the second branch the average costs $O(T)$ and uses $r+\log_2 R_0\le r+q\le 2s$ bits. The added model bit and the simulated advice fit $O(s)$ bits by (2). Computing and printing this branch, including simulation and preparation of all its inputs, takes $O_A(T)$ steps by (2). The first branch has the same cost bound and length $O(s)$, including the empty case. No long string of original training inputs is sent when $T\ge s$.

At budget $m$ the estimator knows $s$ and the inference part. If $m\ge2^q$ use exact enumeration as in [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. Otherwise attempt the same construction of $n$ with clock $2D_Ams$, sufficient when $T\le ms$.

On success the estimator can simulate the padded estimator on the correct inference part, scale and advice length. When $T<s$, reconstruct the training values using the even advice, simulate the padded explainer in the estimator circuit with fresh private bits, and pass its advice on. When $T\ge s$, read $z$ and the padded advice from the odd string. Their lengths and prefix location can be computed by printing $E_U$ at the padded scale. The construction fits $O_A(ms)$ edges and steps. In fact a completed simulation of the original printer in this clock implies $T\le 2D_Ams$ since printing the training edges alone takes at least $T$ steps. Repeated legitimate simulations use only a constant multiple of that cost. The estimator's private bits simulate $B_U$ independently. Thus the joint law on all inputs to the latter is exactly its law at the distinguished scale of $U$. Undo (1) by subtracting $2^{-r-1}$ and clipping below at zero with enough binary places. This cannot increase squared error.

On timeout $T>ms$, so $T\ge s$ and the advice is odd. Read the first $\min(2s,|\pi|)$ bits as a scalar. These include the whole average, and any extra bits perturb it by at most $2^{1-r}/R_0\le 1/R_0$. Since $V_C\le1$, the squared error is at most $4/R_0$. This branch occurs only at $m<\min(T/s,2^q)$ and so at most $2R_0$ times, irrespective of the cutoff. No prefix length or simulation of training is needed on timeout.

Writing $b_{n,m}$ for the squared errors of the pair on $U$, we have proved
$$
 \sum_{m\le M} a_{N,m}\le 8+\sum_{m\le M} b_{n(A,N),m}.
 \tag{3}
$$
The running time of the estimator and the cost of its circuit have a common multiplier depending only on $A$ and the fixed pair, as required by [[ESTIMATOR|Definition 7]]. Comparing powers of two to a budget need only continue while the power fits, and the counts and comparisons above have the linear-cost implementations of [[SAMPLING_THEN_ENUMERATION|Theorem 5]]. This gives $2\Rightarrow 3$ and the other implications are immediate.

## Programs from the architecture text alone

The following refinement avoids any need to recognize admissibility. For $b\ge1$ spend a clock of $b$ steps simulating the fixed successive procedure which runs the construction on $A(1), A(2),\ldots$ without artificial timeouts, recording the integer ceilings of the ratio of measured work to $T+s$. Use the maximum of 1 and the completed entries for $D(b)$. One can count original steps and stop the simulation of this procedure in linear time on the fixed RAM. All work of the running prefixes, including computations of their ceilings, may be included in the outer clock. At fixed admissible $A$, the sequence $D(b)$ is bounded and eventually equals a valid bound for **all** scales. Indeed a bounded set of positive integers has a maximum, attained at some finite scale. Each prefix through any fixed scale finishes in finite time.

Use $D(T)$ in the explainer for $T>0$ and $D(ms)$ in the estimator. They need not be equal. The distinguished scale on successful completion uses the actual measured work as before. The extra computations fit the budgets. On a completed estimation simulation use the **parity** of the advice to decide whether to reconstruct training or to read the prefix and simulated advice, even if $T\ge s$ with even advice. In the even case the simulator reconstructs all old training values and also generates the added bit independently if one is called for, then simulates $E_U$. On timeout with even advice use standard sampling.

Only finitely many $N$ can have $T\ge s$ but an insufficient explainer bound, by $T\ge N/(2K_A)$ then. Their advice lengths are bounded by an architecture-dependent constant times $s$, and (3) can lose only a finite architecture-dependent additive constant since enumeration still starts at $2^q$. Otherwise an estimation timeout with even advice and $T<s$ is possible only for bounded $ms$, hence bounded $m$. On odd advice the earlier prefix bound applies whenever $T>ms$, and any additional timeouts have bounded $m$ as well. This proves the transformation claim without input of a clock bound. The transformation returns program texts. It does not compute the unknown maximum of the running ratios.

For $U_0$ with no supplied printer bound the estimator uses $D(ms)$ in the same way and samples on timeout. Timeouts have bounded $m$ uniformly over scales, preserving the claimed sum bounds up to an additive constant.
