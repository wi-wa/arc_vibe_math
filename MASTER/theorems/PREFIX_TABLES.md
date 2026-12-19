# STATEMENT

**Lemma 61.** Let $B$ be a sufficiently large power of four, $R=B^8=2^r$, $T=2B-1$. At each of $T$ times put independent fair signs $Z_{t,d,i}$ at words $i$ of length $d$, $1\le d\le B$, over the alphabet of $R$ states, each a string of $r$ bits. All the tables are independent of one another.

A trajectory has states $x_1,\ldots,x_B$, initially independent uniform. At time $t$ it looks up the signs at the $B$ prefixes of this word. Emit the depth-one sign $F_t$. Simultaneously, for each $2\le d\le B$, the old state $x_d$ drops its oldest bit, appends the bit of the sign just read at depth $d$, and moves to position $d-1$. Fill the new last position with an independent uniform state. Call a state followed through these updates a stream. It emits a vote when it reaches the first position. In the joint law of the trajectory and the tables, all the signs on one trajectory are independent and fair because each time uses fresh tables.

The answer bit has probability
$$
 h(F_B,\ldots,F_T)
 =\frac12+\frac14\operatorname{clip}_{[-1,1]}
 \left(\frac{\sum_{e=B}^T F_e}{4\sqrt B}\right)
$$
of being one. This uses only dyadic probabilities. Let $g(Z)$ denote the mean over trajectory and answer randomness. The noise is at least $3/16$. Let $\mathcal F_{<d}$ be all signs at depths strictly less than $d$.

For $B\le e\le T$, put $t=e-d+1$. Upon visiting a prefix $i$ of length $d$ at $t$, denote by $D_{e,i}$ half the difference of the two possible votes at $e$ when choosing sign $+1$ or $-1$ there and keeping all other table signs unchanged. This is determined by $i$ and $\mathcal F_{<d}$, since after the first step only prefixes of lengths less than $d$ are needed. At $d=1$ take $D_{e,i}=1$. For $L_d=R^d$ put
$$
 S_d=\sum_{e=B}^T\sum_{|i|=d}\mathbf1_{\{D_{e,i}=1\}} Z_{e-d+1,d,i}.
$$
Then for absolute constants $C,c>0$,
$$
 \mathbb E\operatorname{Var}(g\mid\mathcal F_{<d})\le C/L_d,
 \qquad
 \mathbb E[g S_d]\ge c\sqrt B.
 \tag{1}
$$
In particular $\mathbb E S_d^2\le BL_d$. Each coefficient in $S_d$ is selected using only shallower tables.

# PROOF

## Agreement of prefixes

For two trajectories on the same tables with independent starting and replacement states, let $c_{t,d}$ be the probability that the first $d$ states agree just before time $t$. Then
$$
 c_{t,d}\le 2R^{-d}.
 \tag{2}
$$
Call the read in a stream shared if the two trajectories read the same entry for that stream. Think of each pair of corresponding streams as having two independent sequences of fresh signs to use at every time. Whenever a read is shared, use the first sequence for both trajectories instead. This gives the correct law. Different streams never access the same table entry, since their depths differ at each common time.

If no stream now in the prefix has ever shared a read, the event of agreement is contained in agreement of $d$ independent pairs of uniform states obtained without sharing. This costs at most $R^{-d}$. Otherwise let $i$ be the largest present position in the prefix whose stream has shared a read, and take one such read $l\ge1$ steps ago. This requires prefix agreement at $(t-l,i+l)$. For all $d-i$ later streams the final states must agree using their independent sequences, which are independent of the earlier prefix event. A stream with a later vote time cannot affect a stream with an earlier vote time. Consequently
$$
 c_{t,d}\le R^{-d}+\sum_{i=1}^d
 \sum_{\substack{1\le l<t\\i+l\le B}}c_{t-l,i+l}R^{-(d-i)}.
$$
Induction on time gives $R^d c_{t,d}\le 1+2d/(R-1)\le2$. This proves (2).

## Conditional variance

Resample a single entry at $(t,a,i)$ with $a\ge d$. For the squared change of $g$ use two independent trajectories on the common tables, each with its own random state choices held fixed in its two versions. Both must hit the specified entry for the product of the changes to be nonzero. Write $e=t+a-1$. All emitted votes strictly before $e$ agree between versions of each trajectory because their streams never depend on the changed entry. If $e>T$ there is no change.

Condition on the trajectories of all streams with vote times at most $e$, in both versions. This fixes the two hits. The tables for streams with later vote times are independent of this conditioning, because the pair (time, depth) fixes the vote time of a stream. The two versions of one trajectory share the initial states of later streams. To avoid assuming independence between those versions, first expand into its four signed terms, each involving only one version of each trajectory. In each term the initial states in the two trajectories are independent for every later stream, and one may use fresh independent signs until the first shared read in a later stream. At a fixed read before any sharing, agreement of the two independent states in that stream is necessary, with probability $1/R$ in the experiment without sharing. Taking the union bound over at most $TB$ reads gives an error of at most $TB/R$ separately in each of the four conditional expectations.

After replacement, the four terms factor back into the product of two changes in conditional expectations over independent fair later votes. In each change only the one vote at $e$ can differ. Thus the absolute product is at most $1/(64B)$ by the slope of $h$. Including the coupling error gives at most $C_0/B$ conditional on both hits. Summed over $i$ the joint hit probability is $c_{t,a}$, so the sum of the expected squared changes at this time and depth is at most $2C_0/(BR^a)$. Conditional Efron–Stein on the independent entries of depths $a\ge d$, followed by summation over the $T$ times and the geometric series in $a$, proves the first half of (1).

## Covariance

In the expectation against a summand of $S_d$, the trajectory has to hit that entry. Otherwise the unused sign is independent and centered. Given the prefix hit, compare the two choices for this sign. Later votes than $e$ can be averaged as independent fair signs in either choice, because their tables are fresh even given the earlier streams and $D_{e,i}$. Earlier votes are identical in both choices. With $D_{e,i}=1$, the half-difference in the averaged answer probability is nonnegative. It equals $1/(16\sqrt B)$ before averaging the later votes whenever the sum of the other votes has absolute value at most $4\sqrt B-1$.

For $d\ge2$, the opposite signs in the two choices prevent agreement of the two states of this stream while the appended bit remains. Until a shared read in this stream, the subsequent signs can be coupled to independent ones. After the original bit has dropped out, at a fixed candidate for first sharing, agreement requires equality of the last $r$ independent bits, of probability $1/R$. A union bound gives sharing probability at most $B/R$, including the terminal read. When the two terminal reads are distinct, their signs are fresh independent fair signs. These arguments apply conditional on the earlier streams, since a shared prefix still requires a shared state. In particular at a hit, $\Pr(D_{e,i}=1)\ge(1-B/R)/4$ for $d\ge2$, while $D_{e,i}=1$ for $d=1$.

Now sum over prefixes at the given $e$. The selected hit is always unique. In the experiment with fair later votes the other $B-1$ votes are independent fair signs marginally. Their sum exceeds $4\sqrt B-1$ in absolute value with probability at most $1/9$ by the second moment bound. The union bound leaves probability at least $1/10$ for both the central event and $D_{e,i}=1$ for the visited prefix. This yields the second half of (1), for example with $c=1/160$.
