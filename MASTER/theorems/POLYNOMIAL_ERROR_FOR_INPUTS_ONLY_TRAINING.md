# STATEMENT

**Theorem 35.** For the class of [[ADMISSIBLE|admissible]] architectures with inputs-only training, these statements are equivalent.

1. Each architecture has some estimator with a [[ERROR_SUMS_AND_POLYNOMIAL_ADVANTAGE|sublogarithmic error sum]].
2. Each architecture has some estimator with a bounded error sum.
3. There are common $C<\infty$ and $\gamma>0$ such that each architecture has an estimator satisfying
$$
 a_{N,m}\le C m^{-1-\gamma}
 \tag{1}
$$
for all $N,m$.

Thus an inputs-only obstruction to (1) even at a sparse sequence of individual budgets suffices for a negative answer to [[IS_ADVICE_ENOUGH|Question 8]]. The cost constant can depend on the architecture. The numerator in (1) is absolute, with no factor $V_N$.

# PROOF

The integral test gives $3\Rightarrow2$ and [[RELATIONS|Theorem 17]] gives $2\Rightarrow1$. Assume 1. We first prove (1) with architecture-dependent constants. Applying the result to the inputs-only architecture $U_0$ of [[UNIVERSAL_ARCHITECTURE|Theorem 34]] then gives common constants by pointwise transfer.

[[VARIANCE_REDUCTION_ACROSS_BUDGETS|Lemma 63]] saves a fixed fraction of variance on most models under a chosen law. We change the law at each stage to give more weight to models where the preceding savings were small. A reverse sampler supplies the auxiliary input bits when the actual model is already given.

## Observations and costs

Fix an inputs-only architecture $A$, let $s=t_I(A,N)$, and denote its uniform model bits by $W$. In particular $N=O_A(s)$ and the original circuit prints in $O_A(s)$ time. The sampler of [[ONE_OUTPUT_BIT|Theorem 3]] followed by an equal mixture with a fresh fair bit gives an observation $Y_0$ of mean
$$
 p(W)=1/4+\mu_N(W)/4\in[1/4,3/4].
$$
Conditional variance $v_0$ belongs to $[3/16,1/4]$ and the centered fourth moment is at most $10v_0^2$, since the fourth moment is at most $v_0$. All the observations below are signed dyadic words internal to a circuit. At every model $w$, $Y_i$ will have conditional mean $p(w)$, conditional variance $v_i(w)>0$ and fourth moment at most $10v_i(w)^2$ about its mean.

Use the constants of Lemma 63 with $C_*\ge1$ and write $c=1/4$. Reduce $\xi$ if necessary and choose a small dyadic $\eta>0$ with
$$
 (1+5\eta)\sqrt{1-\xi/4}<1,\qquad 0<\xi<1/2.
 \tag{2}
$$
Choose the total observation count $M$ of that lemma a large power of two and set
$$
 D=\lceil(1+4\eta)M\rceil\le(1+5\eta)M.
$$
Here $M$ is an internal constant, distinct from a cutoff in an error sum. The parameters producing this choice are specified below. A circuit with $q$ private bits and $s'$ edges is charged $s'+C_6 q$ as in Lemma 63. For a fixed sufficiently large $a$ use upper bounds
$$
 P_i=a s D^i
$$
on the charge of $Y_i$. Its signed word has length $O(1+i)$ at fixed parameters. In particular constant-length truncation in the variance step costs only a constant number of extra places per step.

For horizon $h$ a large integer put $l=\lfloor h/2\rfloor$. Use an initial observation $Y_l$ equal to the exact average of $M^l$ independent $Y_0$'s. This has $v_l=v_0/M^l$ and the required fourth moment by expansion. Its charge is at most $P_l$ and its construction takes $O_A(sM^l)$ steps by balanced addition. For $l\le i<h$ put $r_i(w)=M v_{i+1}(w)/v_i(w)$.

Let $G_i$ map uniform input bits $z$ to a model $w$ with law $\nu_i$. Initially $G_l=G_{l+1}$ is the identity. At stage $i$ the auxiliary process of Lemma 63 takes $z$ as part of its model, computes $w=G_i(z)$ during inference and uses $Y_i$ at $w$. All other model bits are independent and uniform. Denote the error statistic $b$ of that lemma at fixed $z$ by $b_i(z)$. Thus $0\le b_i\le L_B$.

To produce $Y_{i+1}$ at a given $w$, draw $z$ from a reverse sampler $Q_i(\cdot\mid w)$ supported on $G_i^{-1}(w)$, independently in each of the $J$ final blocks. With
$$
 \bar b_i(w)=\mathbb E_{z\sim Q_i(\cdot\mid w)} b_i(z)
$$
we have
$$
 c\le r_i(w)\le C_*,\qquad
 r_i(w)\le 1-\xi\quad\text{if }\bar b_i(w)\le\tau.
 \tag{3}
$$
Indeed, the law of $Y_i$ is the same for every such $z$. Average (7) of Lemma 63 over the reverse draw and use Cauchy–Schwarz across the draws and lists. The mean, variance bounds and fourth moment bound for each block survive mixing, so the independent block averaging argument still applies. These conclusions hold even on fallback in the reverse procedure.

## A bounded change of density

Fix $0<\delta_0<1/10$ so small that $(1+\delta_0)(1-\xi/2)/(1-\delta_0)^2\le1-\xi/4$. Given a candidate $w$ and circuits through $Y_{j+1}$, there is a test with success probability $a_j(w)$ satisfying
$$
 (1-\delta_0)r_j(w)/H\le a_j(w)\le (1+\delta_0)r_j(w)/H,
 \qquad a_j(w)\ge c/(2H),
 \tag{4}
$$
where $H$ is a fixed power of two exceeding $4C_*$. Indeed average a fixed large number of independent squared differences divided by two at each of the two stages. By the fourth moment estimate the relative variance is at most 40 divided by that number. Except with probability at most $\delta_0 c/(10H)$, both averages have relative error at most $\delta_0/20$. Divide $M$ times the later average by the earlier one and by $H$, setting zero denominators to $c/H$. Clamp to $[c/(2H),1]$ and round down to an absolute dyadic mesh of width at most $\delta_0c/(10H)$ containing both endpoints. Comparing with fair bits implements (4) for $\delta_0<1/10$. The all-zero string in that last comparison always forces acceptance. Apart from the circuit copies the procedure takes polynomial cost in $h$ at fixed parameters.

For $i\ge l+2$, make $A_0$ independent candidate draws via $G_{i-1}$, testing each with $a_{i-2}$. Use the first accepted candidate, or an extra independent candidate from $G_{i-1}$ when all tests fail. This defines $G_i$ and uses only observations through stage $i-1$. If
$$
 \bar a=\mathbb E_{\nu_{i-1}} a_{i-2},\qquad \beta=(1-\bar a)^{A_0},
$$
then
$$
 \frac{\nu_i(w)}{\nu_{i-1}(w)}
 =\beta+(1-\beta)\frac{a_{i-2}(w)}{\bar a}.
 \tag{5}
$$
Take $A_0$ an absolute constant large enough that $\beta\le\delta_0$ by (4). Every density increment is in $[c/(2H),2H/c]$. With $C_0=2H/c$, we will only need
$$
 \frac{\nu_i(w)}{\nu_{i-1}(w)}
 \ \ge\ \frac{(1-\delta_0)^2 r_{i-2}(w)}
 {(1+\delta_0)\mathbb E_{\nu_{i-1}} r_{i-2}}.
 \tag{6}
$$

## Recovering the input bits

For any fixed $0<\epsilon_0<1$ let $Q_i(\cdot\mid w)$ be the following reverse sampler. Its output has total variation distance at most $\epsilon_0$ from the uniform $z$ conditional on $G_i(z)=w$, simultaneously for all $i,w$. The latter law uses **all** input bits, including the trials ignored by the selection rule.

Consider one level $j$ on the way down from $i$ to $l+2$. To prepare a trial, choose a distinguished slot from the $A_0+1$ slots with equal probabilities, allowing a constant probability of discarding the trial for dyadic implementation. That is, choose uniformly among the next power of two, rejecting the surplus choices. Use $w$ for the distinguished candidate and generate the other input records independently by their original uniform laws. Evaluate all child generators for those records. Generate all local test randomness, including for the distinguished candidate if it is a tested slot. Accept the trial if and only if the rule in $G_j$ selects the distinguished slot. With $A_1$ the rounding power of two, its success probability is precisely
$$
 \frac{\nu_j(w)}{A_1\nu_{j-1}(w)}\ge \frac{1}{A_1 C_0}.
$$
In fact the probability of each successful trial record before normalization is the original probability of that record with the distinguished child output $w$ and that child selected, divided by $A_1\nu_{j-1}(w)$. The missing input record for this one child still has its original law conditional on child output $w$, independently of the rest of the trial. This follows because selection reads each child's output and its test randomness only.

Use the first accepted trial in $C_1(1+i-j)$ independent trials at level $j$. Choose $C_1$ large enough that failure there has probability at most $\epsilon_0 2^{-(i-j+1)}$. On failure use slot one, forcing its test coin string to accept. Generate all other records in this fallback in any fixed way. Descend to the distinguished child's generator just once, with the same $w$, and insert the result in its slot. At the identity use $w$ itself. With exact rejection sampling at each level this would realize the exact conditional input law by the factorization just proved. Coupling to that procedure and summing the failure bounds gives the assertion. Each finite branch maps to $w$.

## One architecture supplies all the auxiliary estimators

The following details fix the constants in the order required by (11) of Lemma 63. Construct a **single** architecture $A^\dagger$ for the fixed $A$. Its parameters at a scale are
$$
 (N,h,i;\ e,K,\lambda,B,M,F,p_0).
$$
Here $e$ is a candidate estimator program, $K$ an integer simulation bound, $\lambda$ a positive reciprocal power of two, $B$ a large power of four, and $M,F$ powers of two. The integer $p_0$ sets the reverse tolerance $\epsilon_0=2^{-p_0}$, $p_0\ge1$. Small universal rational constants in the variance step can be fixed once, with a dyadic multiplier. The finite tables, selector and truncation length are found by finite preparation depending only on the parameters after the semicolon. One can restrict $B$ to be above a fixed threshold sufficient for the finite searches. Impose the elementary divisibilities of Lemma 63, $\lambda L_1\ge1$ and $l\le i<h$. Malformed scales and cases outside these restrictions give an identity-padded fair inference bit.

There is an integer encoding with scale at most
$$
 C_{e,K,\lambda,B,M,F,p_0}\,(1+h)^{C_3}(N+1)
 \tag{A}
$$
for valid parameters. For instance start at the low end of the binary expansion and encode each parameter except $N$ by a self-delimiting binary code using at most twice its bit length plus a constant. Use the remaining high digits for $N$. Only the two varying parameters $h,i$ besides $N$ require polynomial dependence on $h$.

On such a scale prepare $Y_l$ and iterate through stage $i$. At a stage $a'$ prepare the auxiliary process just described using $Y_{a'}$ and the generator $G_{a'}$ formed from earlier stored circuits. Give it identity padding for the encoded scale and for the time spent preparing it, as detailed below. If $a'=i$, print that process. Otherwise, for every budget in the lists
$$
 \lambda L_d\le m<2\lambda L_d
 \quad(1\le d\le B)
$$
run $e$ on the exact encoded scale and inference circuit for stage $a'$, with advice length zero. Use a clock of $K m$ times the inference size for simulation and output checking, and replace invalid results or timeouts by a constant. Apply (8) of Lemma 63 and its independent block averaging with these circuits to form $Y_{a'+1}$. The reverse draws use only circuits already constructed. Earlier auxiliary processes, including their padding, are prepared by exactly the same prefix of this procedure whether the requested final stage is $i$ or an earlier one.

Each prefix uses its own stage number to compute its scale. The common calculation can be run with a counter for each stage's unpadded preparation work, starting with the construction of the auxiliary model and inference circuit from the stored observation circuits. Pad each auxiliary process to pay for that work, the encoded scale, and also the cumulative cost of the earlier simulation and observation construction. Include the fixed finite preparation costs in the first counter. Use fixed deterministic operation counts or a counter in a fixed interpreter, excluding the act of printing the padding itself, for which linear time suffices. Store only the subcircuits needed later. One may materialize the padding used as input to an earlier simulation, counting the linear work in the cost of that earlier stage. This guarantees admissibility even for candidates and parameters for which the desired size bounds fail. All loops are finite and the noise is positive by construction. No calculation needs an oracle for correct estimator programs.

## Cost of the generators
 For both gates and preparation work using stored circuit copies, including the input record lengths, the forward generator has bounds
$$
 F_l,F_{l+1}=O(s),\qquad
 F_i\le C_2 F_{i-1}+C_2P_{i-1}+\operatorname{poly}_{\rm par}(h)
 \quad (i\ge l+2).
$$
The notation $\operatorname{poly}_{\rm par}$ allows constants depending on fixed parameters. The leading $C_2$ is absolute by (4)–(5). Word arithmetic on the dyadics costs only the indicated additive polynomial. Take $M$ large enough that $D\ge 2C_2+2$. Then $F_i\le C_3P_{i-1}$ for an absolute $C_3$ and all large $h$, uniformly in $s$, since $P_l\ge D^l$ dominates every fixed polynomial. At the reverse level $j$ all unselected child records, candidate computations, tests, repeated trials and multiplexers cost at most
$$
 C_{\rm rev} (1+i-j)^{d_0}(P_{j-1}+\operatorname{poly}_{\rm par}(h)).
$$
Here $C_{\rm rev}$ may depend on $\epsilon_0$ and $d_0$ is absolute. One can run the trials simultaneously, select a trial record by first-success flags and insert the single missing child record by multiplexing its bits. This estimate includes private coin counts with the fixed multiplier of Lemma 63. Summation over $j$ costs at most $C_{\rm rev}^\prime P_{i-1}$ for $i\ge l+2$. No second recursive reverse draw is needed at any level. For the base cases there is no inverse cost. In particular $C_{\rm rev}^\prime$ is independent of $M,F$, the total observation and pool counts. Choosing $M$ sufficiently large after $B$ and $\epsilon_0$ makes the reverse cost even for all final blocks at most $\eta MP_i$ with slack. The forward cost is at most $P_i$ by increasing $M$.

We give the size verification for the chosen parameters. Fixed templates of the pool selector and of the finite table operations may be stored and copied. Each edge of a repeated template or a stored observation circuit is translated with an absolute constant number of word operations. In particular a selector on $q$ bits consists of copies of the same finite block for a fixed index length, with one last truncated block. The per-edge copying constant is independent of its block size. Comparisons, bookkeeping on the bounded lists and all other parameter-only work may cost fixed-parameter constants, or a fixed-parameter polynomial in $1+h$ for word operations on signed outputs. These costs are $o(P_{a'})$ for $a'\ge l$. Use contiguous model and coin indices, so renaming a private input or a model location needs one table access. A fixed RAM program can be simulated with constant overhead depending on its text, by storing its instructions and using indexed memory, with a list of touched cells for initialization. Increase $K$ to include this and validity checking for the program in question. Invalid outputs can also be rejected by elementary finite checks with padding. For valid circuits the linear checks just scan topological records and mark used slots. Thus the leading constant on preparation of the auxiliary circuit from the stored circuits in (9) of Lemma 63 is absolute, including printing time, including the forward generator.

For precision, the bounds on the successive computations can be arranged by induction as follows. Fix large absolute $C_4,C_5$. Use $P_{a'}$ as the charge bound for an observation, $C_4P_{a'}$ as the cumulative work bound through constructing it, and
$$
 C_5 BQ P_{a'}
 \tag{B}
$$
as the padded auxiliary size bound. Increasing $a$ in $P_i$ covers the initial construction. Given the first two bounds, the third follows by (9) of Lemma 63, the generator bounds, (A) and the padding rule, taking $C_5$ sufficiently large compared with $C_4$. For the transition charge use (10) of Lemma 63 with $\eta$ and allow an extra $\eta MP_{a'}$ for the estimator calls by choosing $\lambda$ sufficiently small compared with $\eta/(K C_5)$. Allow a further $\eta MP_{a'}$ for the reverse draws. This gives charge at most $(1+3\eta)MP_{a'}+o(MP_{a'})\le P_{a'+1}$. For the work bound the same count, with absolute multiplicative constants, covers all copies, including simulation once per budget, since each of those budgets is used at least once. Initializing the earlier auxiliary process and materializing it for the calls costs $O(C_5 BQ P_{a'})$. Take $M$ sufficiently large compared with $C_5 BQ$ so this is absorbed in $MP_{a'}$. The previous cumulative cost $C_4P_{a'}$ is absorbed in the same way. Thus one can first take $C_4$ larger than the absolute copying and construction constants, then $C_5$, then require small enough $\lambda$ and large enough $M$. All the lower-order terms here tend to zero relative to their indicated bounds uniformly in $N$ and in $l\le a'<h$ with parameters fixed. In particular the dependence of the fixed search times on the parameters does not multiply the coefficient in (B).

If necessary define the iteration on malformed or unsuccessful candidate computations by always using the specified output lengths, truncating to the allocated lengths and omitting unused inputs. In the verified bounds the signed arithmetic itself is exact, by allocating enough integer and fractional places for (8) of Lemma 63 at each step. Since the fixed clipping bounds and multipliers increase magnitude by at most a constant factor per stage and all shifts are fixed, this needs only $O(1+h)$ places. Dummy private and model bits can be connected to an output through tautologies where necessary. The original model can be retained in the observation calculation via the initial copies. In the auxiliary processes the overhead of retaining any unused model bits is linear in their number and covered by (B).

## Choosing parameters

Invoke 1 on $A^\dagger$ and take $e$ to be its estimator. Fix $K$ above its simulation and cost bounds, then $\lambda$ as above. Choose $B$ large enough that (11) of Lemma 63 gives $\mathbb E_{z\ {\rm uniform}} b_i(z)\le\epsilon$ for the required small $\epsilon$. Now choose $p_0$ large enough that $L_B\epsilon_0\le\epsilon$, then $M$ and $F$ and finally $h$ sufficiently large. The prefix construction ensures that every earlier call receives precisely the process for its own scale. This yields at every stage
$$
 \mathbb E_{\nu_i}\bar b_i\le \epsilon+L_B\epsilon_0
 \tag{7}
$$
because $0\le b_i(z)\le L_B$ and the exact conditional distribution reproduces the uniform input bits. The choices are possible since the constants in (2)–(6) precede $B$ and the sublogarithmic bounds are common to all encoded scales.

## Decay

By (7), Markov’s inequality and the upper density increment in (5), the probability of $\bar b_j>\tau$ under $\nu_{j+1}$ is at most $C_0(\epsilon+L_B\epsilon_0)/\tau$. Use $\epsilon, L_B\epsilon_0$ small enough that (3) gives
$$
 \mathbb E_{\nu_{j+1}} r_j\le1-\xi/2
 \qquad(l\le j\le h-2).
$$
By the choice of $\delta_0$, multiplying (6) over the successive stages gives
$$
 \nu_h(w)\ge \nu_l(w) (1-\xi/4)^{-(h-l-1)}
 \prod_{j=l}^{h-2} r_j(w).
$$
The last law $\nu_h$ is needed only in this argument and is defined by (5). Summing over $w$ and using $v_l=v_0/M^l$, $v_0\le1$ and $r_{h-1}\le C_*$ gives
$$
 \mathbb E_{\nu_l}v_h\le C_* M^{-h}(1-\xi/4)^{h-l-1}.
$$
By $l=\lfloor h/2\rfloor$ and (2), $D^h\mathbb E_{\nu_l}v_h\le C'2^{-c'h}$ for $c'>0$.

At budget $m$ take $h$ maximal with $D^h\le m$, using ordinary sampling for bounded $h$. Use $Y_h$ directly, undo $p=1/4+\mu_N/4$ and clip as in Theorem 3. The cost and printer time are $O_A(ms)$. The mean squared error is at most $16\mathbb E_{\nu_l}v_h$, proving (1) for $\gamma=c'\log_D2>0$.
