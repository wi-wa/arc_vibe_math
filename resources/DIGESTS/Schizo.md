# Completion Without Closure · The Web of Standpoints

## Orders and priority

**Definition.** Speculative completeness requires a self-presupposing beginning, internal derivation of the categories used, derivation of the form and necessity of what remains underivable, inclusion of the system's historical act of thinking, and stability under diagonal objections.

**Postulates.** Grounding, being and knowing exhaust priority. Their respective firsts are validity, existence and selfhood. A foreign first appears as concept in grounding, fact in being and certainty in knowing. With logical $L$, nature $N$ and spirit $G$, the three orders are $(L,N,G),(N,G,L),(G,L,N)$. The six foreign demands are validity or selfhood from being, existence or selfhood from grounding, and existence or validity from knowing.

**Definitions.** A first object is initial if it has exactly one arrow to every object. A terminal object has exactly one arrow from each. A weakly initial object requires existence alone. Let $s=(L\,N\,G)$. In the free category $\mathrm{Cyc}$, $\mathrm{Hom}(t,u)=\{j\ge0:s^jt=u\}$, composition is addition and identity is zero. With $[2]$ the chain $0\to1\to2$, an order is a functor $[2]\to\mathrm{Cyc}$ taking successive steps to length one.

**Cycle theorem.** On an $n$-cycle, $n\ge3$, the corresponding orders form a Latin square. Each omits exactly the closing generator. There are $n(n-1)$ foreign demands. Automorphisms are rotations. Only identities are isomorphisms. Every object has infinitely many returns. There is no initial or terminal object. Killing all returns makes every arrow invertible. Three is the least size distinguishing successor from predecessor.

**Proof.** Row $t$, column $i$ has value $s^it$. Each row and column is a permutation. Paths to $s^2t$ pass through $st$. Automorphisms preserve indecomposable arrows and commute with $s$. Lengths add and returns have lengths $jn$. Thus inverses require zero length and endomorphisms are never unique. A reverse path supplies both inverses after returns become identities. For $n=1,2$, $s^2=1$.

**Preservation of first objects.** Initial objects are uniquely isomorphic. Left adjoints preserve them.

**Proof.** The unique arrows between initial objects compose to their unique endomorphisms. If $F\dashv U$, then $\mathrm{Hom}(F0,Y)\cong\mathrm{Hom}(0,UY)$ is a singleton. Hence a proposed reduction by left adjoint identifies firsts, which excludes a left-adjoint reduction whenever a foreign first has noninitial image.

## Determinacy and representation

**Theorem.** The subterminal truth values on a two-stage chain are $0<m<1$ with $m\vee\neg m=m$ and $\neg\neg m=1$.

**Proof.** The upsets are empty, second stage only, and both stages. The largest upset disjoint from the middle one is empty.

**Theorems.** An initial $T$-algebra $\alpha:TA\to A$ is invertible. Powerset has no initial algebra on sets. Indefinite extensibility of determinations follows conditionally on admitting all subset distinctions.

**Proof.** For the unique algebra map $h:A\to TA$ into $(TA,T\alpha)$, initiality gives $\alpha h=1$. Thus $h\alpha=T(\alpha h)=1$. A surjection $a\mapsto S_a$ onto all subsets misses $\{a:a\notin S_a\}$.

**Modal collapse.** For propositions as sets of worlds, suppose each actual truth has an actual ground implying it at every world, and no contingent truth grounds itself. All actual truths are necessary.

**Proof.** If contingent truths exist, their intersection $C$ is contingent. Its ground $p$ is true and contained in $C$, hence contingent. Thus $C\subseteq p$ and $C=p$, impossible. On two worlds with one actual, ground the singleton actual truth respectively by the full set, empty set or itself to witness the necessity of implication, factivity or irreflexivity. Ground the full set by itself.

**Definition.** A presheaf $F$ assigns a set $F(c)$ to each object and a map $F(f):F(c)\to F(b)$ to each arrow $f:b\to c$, respecting identity and reversing composition. A natural transformation is a family of functions commuting with these maps. A presheaf is representable when naturally isomorphic to $\mathrm{Hom}(-,c)$ for some $c$.

**Yoneda theorem.** $F(c)\cong\operatorname{Nat}(\mathrm{Hom}(-,c),F)$ naturally. Yoneda is fully faithful. The terminal presheaf on $\mathrm{Cyc}$ is unrepresentable. Presheaves on a nonempty small category are not essentially small.

**Proof.** Evaluate at $1_c$. The inverse sends $x$ to $f\mapsto F(f)x$. Take $F$ representable for full faithfulness. Representation of the singleton presheaf would give a terminal object. Constant presheaves of distinct cardinalities are nonisomorphic.

**Lawvere fixed-point theorem.** In a category with finite products, if every $g:A\to Y$ has the form $\phi(-,a)$ for some point $a$ and fixed $\phi:A\times A\to Y$, every $f:Y\to Y$ has a fixed point.

**Proof.** Represent $g(x)=f(\phi(x,x))$ and evaluate at $a$. Taking negation on truth values excludes a universal internal truth predicate of this form.

**Modal Löb theorem.** On transitive conversely well-founded frames, $\Box(\Box p\to p)\to\Box p$. A provability system satisfying Löb's rule and proving all instances of its soundness schema proves every proposition.

**Proof.** A maximal accessible counterexample to $p$ satisfies $\Box p$ and hence $p$. Apply the rule to each provable $\Box p\to p$.

**Theory–model correspondence.** Write $\operatorname{Mod}(T)$ for the structures satisfying all sentences of $T$, and $\operatorname{Th}(K)$ for the sentences true in all structures in $K$. Then $K\subseteq\operatorname{Mod}(T)$ iff $T\subseteq\operatorname{Th}(K)$. Closed model classes are closed under intersection and cannot separate elementarily equivalent structures. A first-order theory with an infinite model has models of every infinite cardinality at least its language size.

**Proof.** Both inclusions assert universal satisfaction. Intersections correspond to unions of theories. The cardinality assertion is Löwenheim–Skolem.

**Interpretive premises.** Nature is assumed internally lawful. Satisfaction is independent of an actual knower. First-person awareness is presupposed by reflection. Resistance registers independent being in knowing. Freedom permits subordinating universal validity to particular will. Institutions can acquire impersonal regularity. Recognition extends to every self. Art, religion and philosophy express distinct orders. The Absolute is defined as their self-determining unity. The completeness claim assumes the three orders exhaustive, accepts the adopted logical derivations and distinguishes completeness of form from exhaustion of content. No substrate or output criterion alone establishes selfhood.

## Reading actions and measures

**Definitions.** A structure is a partial computable map on binary strings to binary strings. $C_p(s)=C(ps)$ is its residual. $C$ emulates $D$ if $C_p=D$ for some $p$. A universal structure emulates every structure in the class. A total structure is defined everywhere. A frame is a universal origin for
$$
\mu_C=\sum_{p\in A^*}r^{-|p|}\delta_{C_p}.
$$
A reading action satisfies $x_\epsilon=x$, $(x_p)_q=x_{pq}$. In its category of elements arrows are labeled by words $p:x\to x_p$.

**Return factorization.** Only identities are invertible. Returns form the free monoid on prefix-minimal nonempty returns. Universal objects are weakly initial. The one-letter successor action gives $\mathrm{Cyc}$. If the class contains a machine reading zero into each $U$, the universal subcategory has no initial or terminal object or representable terminal presheaf. Killing endomorphisms in this subcategory inverts all arrows.

**Proof.** Word lengths add. If $p,pq$ return, $q$ returns. Remove the shortest returning prefix recursively for unique factorization. A universal machine reaches its zero-prefixed wrapper at $p$ and returns along $p0$. Every pair of universal objects is mutually reachable. Each nonidentity return violates uniqueness of an endomorphism at an initial or terminal object. Any reverse path supplies an inverse when the functor kills returns.

**Theorems.** Balance means that all nonempty programs together weigh as much as the empty program. With $k$ letters this requires $r=2k$. Each binary universal frame is the unique maximum of its own measure with mass at least one, all other mass together at most one. In the ternary cycle the weights in successor order are $(8,4,2)/7$. Dividing the three cyclic shifts of this row by two gives a transition matrix with uniform stationary law, distinct from every frame.

**Proof.** Nonempty mass is $\sum_{j\ge1}(k/r)^j=k/(r-k)$. The empty word contributes one and universality distributes nonempty mass among distinct targets. Cycle entries are $\sum_{j\ge0}2^{-d-3j}$ for forward distance $d$. Both row and column sums after normalization are one.

**Frame-independent comparisons.** For distinct binary structures $a,b$, some $\epsilon>0$ satisfies $\mu_D(b)\ge\epsilon\mu_D(a)$ in every frame iff $a_q=b$ for some $q$. Uniform dominance with $\epsilon=1$ requires every nonempty residual of $a$ to equal $b$.

**Proof outline.** Appending $q$ injects programs reaching $a$ into those reaching $b$ at factor $4^{-|q|}$. Conversely put $a$ behind one branch and delay the universal branch arbitrarily far with intermediate states distinct from $b$. Without a path from $a$ to $b$ the ratio tends to zero. For full dominance the entire nonempty mass beneath $a$ must reach $b$, forcing $b$ constant or nowhere defined.

## Containment, rigidity and history

**Postulates on observers and experience.** Structures are identified extensionally, with outputs considered up to computable bijections. A world is modeled by a total structure. Containment of $M$ in $U$ at $p$ means $U_p=\sigma\circ M$ for such a bijection $\sigma$. Some structures are taken to be observer-moments. If $O$ is one, its continuation after experience $r$ is $O_r$. Time on a history is the prefix order. An agent is anchored at a universal frame.

**Lemma.** A present state and a next word determine a unique continuation. A continuation can have distinct predecessors.

**Proof.** The reading action is a function. Given $D$, choose two machines that on $0s$ run $D(s)$ but give different outputs on the empty word. Both reach $D$ on zero.

**Containment obstruction.** If the class contains the nowhere-defined map, no universal machine is a residual of a total one. With $L$ universal and $N$ total, the path $N\to G\to L$ cannot consist entirely of residual arrows.

**Proof.** Every residual of a total machine is total. A universal machine must have a nontotal residual. Compose the proposed arrows.

**Rigidity theorem.** A reading-equivariant map is determined by one universal image. Program-preserving automorphisms are exactly computable output permutations. Two universal machines agree on the same parameter-free infinitary sentences in the countable language with a relation $R_p(U,V)$ for every word $p$, meaning $U_p=V$, allowing countable conjunctions and disjunctions iff related by such a renaming.

**Proof outline.** For $V=U_p$, $F(V)=F(U)_p$. The rigidity assertion used here is that a program-preserving bijection fixes divergence and preserves the equality relation on defined outputs at all pairs of inputs. Thus it acts by a single permutation of output strings. Given an output string $x$, dovetail computations of $U(s)$ until one returns $x$. Evaluating $F(U)(s)$ gives its permuted value. Surjectivity implies a permutation fixing the machine is trivial. Scott's orbit characterization gives infinitary equivalence.

**Proposition.** Every permutation preserves the binary emulation relation on universal machines. Only output renamings preserve the program-labeled ternary relation with fixed programs.

**Proof.** Universality makes the binary relation full. A bijection preserving the labeled relation in both directions is exactly a program-preserving automorphism. The output-permutation characterization gives the claim.

**Faithful embedding.** There is a faithful three-cycle inside the universal web whose rotation does not extend to a program-preserving symmetry.

**Proof.** Define three machines with distinct empty outputs, zero advancing cyclically and one entering the same universal $U$. Each is universal. Send length $j$ to $0^j$. A rotation fixes the common one-residual $U$, forcing identity.

**Diagonal obstruction.** With closure under $V\mapsto(s\mapsto1V(ss))$, universality forces partiality. Under the corresponding total closure no total machine emulates every total machine. The equality test below also excludes universality up to output renaming. Frame mass is not uniformly computable from an index of its target.

**Proof.** An emulator at prefix $a$ satisfies $U(aa)=1U(aa)$, impossible for a finite output. For total $V$ define $D(1s)=1$ when $V(s0s)=V(s1s)$ and zero otherwise, with zero on all other inputs. At $s=a$, equality of $D(0a),D(1a)$ reverses equality of $V(a0a),V(a1a)$, which permutations preserve. For the measure claim use the Rice–Shapiro principle that a semidecidable extensional property of partial computable maps is upward closed under extension of the graph. If weights could be computed, both strict inequalities against each rational threshold would be semidecidable. All extensions of the nowhere-defined map would then have to have its weight, contradicting the strict frame maximum.

**Definition.** For binary universal machines define $d(U,V)=\min\{|p|:U_p=V\}$. The emulation walk assigns transition probabilities proportional to $4^{-d(U,V)}$ on universal targets. The normalizing sum lies in $[1,2]$ by choosing one shortest word per target. The quotient identifies machines related by computable output permutations.

**Premise on the walk.** The universal walk is transient. Neither it nor the quotient admits a stationary probability distribution.

**Invariant measures and joins.** Every nonzero invariant measure on the universal emulation chain or its renaming quotient is infinite. Prefix-free joins realize rational mixtures on total targets up to scale and are themselves frames.

**Proof outline.** Normalizing finite invariant mass would contradict the absence of a stationary distribution. Assign equal-length codewords with multiplicities proportional to rational weights. Each contributes its prefix weight times its frame measure. Incomplete selectors can be made partial. The join reaches a universal machine and uniquely maximizes its own measure. Transience means each fixed state is visited only finitely often almost surely. Existence and uniqueness up to scale of a $\sigma$-finite invariant measure remain open.

**Interpretive postulates.** Recognition is modeled by mutual emulation with a nonidentity return. A common measure for credence and care is an additional postulate. For agents with weights $\lambda_i$, measures $\mu_i$ and values $u_i$, compromise evaluates $\sum_i\lambda_i\int u_i\,d\mu_i$. Separately averaging values and measures gives $\sum_{ij}\lambda_i\lambda_j\int u_i\,d\mu_j$, introducing cross terms that can reverse unanimous rankings. Sentience is defined relative to a rooted experience tree, sapience relative to a frame. A total observer residual and a universal frame can therefore have distinct realizations.

**Periodicity theorem.** Finite autonomous dynamics and finite residual systems under constant input are eventually periodic. Infinite autonomous dynamics and driven single-state outputs need not be. Universal machines have infinitely many residuals.

**Proof.** A repeated state repeats the deterministic future. The successor map on naturals never repeats. A one-state transducer can copy an aperiodic input. A universal machine reaches infinitely many distinct constant machines.
