# Completion Without Closure: The Web of Standpoints

Nov 8, 2026 · @Saeic

## At a glance

German idealism set out to build a philosophy that grounds itself and comprehends everything, its own limits included. This document completes that system in form, proves its architecture in category theory, and then finds the same architecture at full size in the mathematics of computation. The result fits in one sentence: **the Absolute is one cycle of three orders, which every standpoint contains whole and weighs from itself; it is complete in its arrows and never closed in its magnitudes.**

The argument runs in seven steps.

1. **The problem.** Kant held apart three things: the thing in itself, the knowing subject and the forms of thought. Fichte, Schelling and Hegel each tried to unify them from one side. Kant's separation and each one-sided unification left characteristic remainders; with two problems of another kind, these make eighteen open problems (Section 1).
2. **The principle.** There are three orders of priority, each with its own first. Grounding's first is validity, being's is existence, and knowing's is selfhood. The orders run through the same three terms, the logical, nature and spirit, in one direction, each from a different starting point (Sections 2 and 3).
3. **The exact form.** That architecture is the free category on a cycle of three terms. Its theorems say that each term is first in exactly one order and no term is first for all. The whole exists as a concept but not as an object, and erasing the returns collapses the three terms into one (Section 3).
4. **The consequences.** Six classic problems are the six ways of demanding that an irreducible be first in an order not its own. Among them are the hard problem of consciousness and the question why there is something rather than nothing. Contingency is necessary, the understanding proves its own limit, and history is complete in principle and endless in realization (Sections 4 to 7).
5. **Computation.** Three recent papers study the partial computable functions and the weights that a universal machine casts over all of them. Their web of computable structures is the same construction as the cycle, with two letters acting on every computable structure instead of one letter acting on three terms, and their web of universal machines is its part on the universal structures (Sections 8 and 9).
6. **The meeting.** On the cycle, the papers' measures rank the three terms exactly as the three orders do. In the full web, a positive lower bound on the ratio of two weights holds from every standpoint exactly when an emulation fact underwrites it. Every other magnitude the papers construct is cast by some standpoint, and each standpoint ranks itself first. Nothing reachable from a world is universal, so the cycle cannot close by containment; it closes only where an agent takes up a standpoint (Sections 10 to 14).
7. **The verdict.** The system is complete in form and endless in content, and the second is a theorem, not a concession (Section 15).

| Order | Moment | Starts from | Connective | Its first | Other firsts appear in it as | In the emulation web |
| --- | --- | --- | --- | --- | --- | --- |
| Grounding | universality | the logical | *because* | validity | concepts | the emulation facts, theorems that hold from every standpoint |
| Being | particularity | nature | *after and through* | existence | facts | the postulate that every computable structure exists |
| Knowing | singularity | spirit | *from* | selfhood | certainties | the standpoint principle: an agent's measure is its credence and its care |

**How to read.** Each result carries one of five labels.

- *Checked:* a theorem proved in the Coq proof assistant. The names of its Coq counterparts follow the label.
- *Proved:* a theorem proved here on paper, or cited from the literature with its source.
- *Posited:* an axiom or definition. It can be stated precisely but not proved; it is a commitment.
- *Reading:* a philosophical interpretation of results. It can be rejected without contradicting any theorem.
- *Outside:* a claim about what is given in being or first for a self, which no formal system contains as first, or a claim beyond the formalization's scope.

Results are numbered within sections. WS, OE and RW are the three papers on computation, cited in their own numbering. Every Checked result is proved in Coq 8.18 in one of two files, with no unproved steps; the Appendix gives the files and how to check them.

## 1. The problem German idealism left open

Kant asked how reason can know anything a priori, and answered by limiting it: we know appearances, never things in themselves. His successors kept the method and rejected the limit, since a reason that can draw the boundary of knowledge already stands on both sides of it. From Reinhold to Hegel, the project was to let reason know itself completely, and to find in that self-knowledge the form of nature and of history.

For these thinkers an incomplete system was not modest but unfounded. A philosophy that leaves something unexplained may have left its own ground unexplained, since the remainder might be what supports it. Reinhold and Fichte demanded one first principle from which everything follows. Hegel replaced the principle with the whole: "the true is the whole."

**1.1 Eighteen open problems.** The project broke at precise places. Each problem below is a joint where the inherited system fails, and Section 15 gives each its place in the completed system.

| Code | Problem | Where the system broke |
| --- | --- | --- |
| K1 | The thing in itself | Affection by things in themselves is needed to enter Kant's system and forbidden once inside it (Jacobi, 1787). |
| K2 | The underived categories | Kant's table of categories is borrowed from formal logic's table of judgments, not derived. |
| K3 | Sensibility and understanding; nature and freedom | Their common root is declared unknown, and a gulf divides nature from freedom. |
| F1 | The check | Fichte's I posits everything except the occasion of its own limitation, the *Anstoß*. |
| F2 | The circle of self-consciousness | If self-consciousness is the self reflecting on itself, the reflecting self must already know itself (Henrich, 1966). |
| S1 | The origin of the finite | From an absolute indifference, finite things arise only by a "falling away" (Schelling, 1804), a leap no argument makes. |
| S2 | The indivisible remainder | Something in the ground of things never dissolves into understanding (Schelling, 1809). |
| S3 | The *that* and the *what* | Reason derives what things are, never that they are (Schelling's late lectures). |
| H1 | The beginning | The *Logic*'s passage from being through nothing to becoming seems to borrow its motion from intuition (Trendelenburg, 1840). |
| H2 | The passage to nature | The absolute Idea "resolves" to release itself freely as nature, and no one has made the release intelligible. |
| H3 | Contingency | Nature is "impotent" to hold fast to the concept, and Krug's pen cannot be deduced. |
| H4 | Closure and history | A system that calls itself final meets a history and a science that did not stop. |
| P1 | The existing individual | The system has no room for the one who must choose, live and die (Kierkegaard). |
| P2 | Material life | Ideas are produced by labour and social relations, not the reverse (Marx). |
| P3 | Formal limits | Russell, Gödel and Tarski show that totalities of sets, proofs and truths cannot simply contain themselves. |
| P4 | Ancestrality | Science states truths about a universe without minds, and idealism seems unable to take them literally (Meillassoux, 2006). |
| P5 | The sciences of nature | Hegel's philosophy of nature is obsolete, and he rejected evolution. |
| P6 | New forms of spirit | Machines now compute and speak, and a philosophy of its time must place them. |

**1.2 The diagnosis.** Kant held apart three things: the thing in itself, which belongs to being; the transcendental subject, which belongs to knowing; and the forms of thought, which belong to grounding. He declared their unity unknowable, and K1 to K3 are the price. Each successor then unified the three from one side.

- *Fichte unified them from knowing.* The I posits its object and its forms. What it cannot posit returns as the check and the circle (F1, F2). Meillassoux's charge of correlationism (P4) is aimed at this standpoint.
- *Schelling unified them from being.* His philosophy of identity began from an absolute indifference with no difference in it, reached the finite only by a leap, and was left with a remainder (S1, S2). His late philosophy began from existence and found that reason cannot reach it (S3), but left his "negative" and "positive" philosophies side by side.
- *Hegel unified them from grounding.* What grounding alone cannot supply returns as the borrowed motion of the beginning, the unexplained release, the contingent, an open history, the individual, material life and the facts of nature (H1 to H4, P1, P2, P5).

So sixteen of the eighteen problems are the price of separating the three or of making one of them absolute. The other two are of a different kind. The formal limits (P3) are a constraint any completion must respect, and new forms of spirit (P6) are new material it must comprehend.

**1.3 What "complete" can mean.** Complete cannot mean a list of all truths, since Section 5 argues that no such list is possible. It means completeness of *form*. A grammar can be complete although the sentences it generates never run out; that is the kind of completeness at issue.

**Definition 1.4 (Speculative completeness).** A system is speculatively complete when it meets five conditions.

1. **C1 Self-grounding.** Its starting point cannot be denied without being presupposed.
2. **C2 Categorial closure.** Every category it uses is derived within it.
3. **C3 Comprehension of its outside.** Whatever it cannot derive, it derives the category of, and it proves that there must be such an underivable.
4. **C4 Self-inclusion.** It accounts for its own existence: that it is thought, by whom and when.
5. **C5 Diagonal stability.** No argument of the form "here is something you left out" refutes it, because the general form of such arguments is among its own results.

A system that claimed to list every truth would fail C5 at once. Against omissions of content, C5 is only a necessary condition: any system that claims no completeness of content meets it there. What C5 adds is stability against diagonal arguments and against omissions of form, and Section 7 checks it together with C1 to C4.

**1.5 Completion without closure.** The title names the result. The system is complete in form: three orders, three irreducibles and one cycle, with a place for each of the eighteen problems. It is open in content, and the openness is a result of the system, not a concession (Proposition 7.3). Completeness and openness are one fact seen twice (15.6).

## 2. Three orders and their firsts

The system has no single first principle. It has three, each first in a different order, and their unity is the Absolute.

**2.1 The problem of the first principle.** Any claim to know is either derived from another claim or not. If it is derived, its ground needs grounding in turn: the chain runs on forever, comes back on itself, or stops at a claim taken on trust. That is Agrippa's trilemma, preserved by Sextus Empiricus. German idealism sought a fourth way: a starting point that grounds itself, because denying it already uses it.

**2.2 Three undeniable beginnings.** Three such starting points were found, and each is genuinely undeniable.

- *The act of thinking.* Every denial is the act of someone who judges. The "I think" must be able to accompany all my representations (Kant, B131), and the self-positing I is first (Fichte).
- *Pure being.* The emptiest content a thought can have: being without any further determination. It is not the fact that something exists, but the barest thought of being as such, presupposing nothing but thinking (Hegel).
- *Sheer existence.* Every thought finds itself already preceded by something that is, which it did not make and cannot think away (Schelling's "unprethinkable being").

The quarrel among them is usually taken as a choice: one of them must be the true first. The choice is false, because they are first in three different respects. The act of thinking is first in the order of *knowing*: whatever I claim, I am presupposed as the one who claims it. Pure being is first in the order of *grounding*: whatever is intelligible is, before anything else, determinate. Sheer existence is first in the order of *being*: whatever happens, something already is for it to happen to.

Aristotle already distinguished priority in definition, in knowledge and in time (*Metaphysics* Z.1), and the scholastics an order of being from an order of knowing. What is new here is three claims about the orders: that there are no more, that each has its own irreducible first, and that together they form one cycle.

**Proposition 2.3 (Three orders).** *There are three orders of priority, grounding, being and knowing, corresponding to the three moments of determinacy: universality, particularity and singularity.*

*Demonstration.* Whatever is anything at all is determinate: it is this and not that. "This and not that" needs three moments. There must be (a) a respect in which this and that are compared, such as red, heavy or prime, which holds of more than one case and so is *universal*. There must be (b) a difference within that respect, which sets this apart from that: the *particular*. And there must be (c) the *singular* this, which is what is determined. Without the universal there is no respect in which to differ, without the particular no difference, and without the singular nothing determined. Determinacy is the unity of all three, not a fourth moment beside them.

Each moment can be taken as the starting point of the whole, and each yields one order, fixed by its starting point and its direction (Section 3).

- Begin from the universal and descend through the particular to the singular: explanation by reasons, the order of *grounding*.
- Begin from particulars external to one another, and follow them as their interactions produce self-relating individuals who come to grasp the universal: genesis, the order of *being*.
- Begin from the singular that determines itself, the self, which finds the universal forms in its own judging and applies them to particulars: cognition, the order of *knowing*. ∎

"Knowing" here includes willing, since both are the self determining itself.

*Status.* That at least three orders are needed is *Checked*: a cycle that runs one way needs three terms (Theorem 3.12). Peirce's reduction thesis, partly *Proved*, gives the same bound for relations. That there is no fourth is *Posited*. A cycle of four terms satisfies every structural theorem of Section 3, so the count rests on the analysis of determinacy, not on the structure. This is the system's most exposed claim (Section 7.6).

**2.4 Why nature is the particular.** An objector will say that existence belongs to singulars, since only individuals exist. But particularity is difference, and difference taken as a whole, everything set apart from everything else, is externality. In nature an individual is what it is through its relations to others: its place, its causes, its surroundings. Its singularity is borrowed, which is what Hegel's "impotence of nature" names. A singular that determines its own singularity is a self. So natural existence is particularity's mode, and full singularity is selfhood.

**2.5 Three connectives.** Each order has its own way of joining one thing to another. A single event shows the difference.

| Order | Begins from | Connective | Why did the bridge fail? |
| --- | --- | --- | --- |
| Grounding | the universal | *because*: explanation by reasons; unlike entailment, nothing grounds itself (Fine 2012) | Because the load exceeded the beam's capacity, and a beam fails under any load beyond its capacity. |
| Being | the particular | *after and through*: causation, genesis, emergence | After twenty years of corrosion, through a crack that grew every winter. |
| Knowing | the singular | *from*: evidence, justification, the first-person standpoint | From the inspector's measurements, which are what entitle anyone to the other two answers. |

Confusing the connectives is the commonest error in philosophy. The genetic fallacy mistakes *after* for *because*. Subjective idealism mistakes *from* for *after*, as if the world came after my knowing it.

**Proposition 2.6 (Three irreducibles).** *Each order has a first that neither other order can produce as first: validity in grounding, existence in being, selfhood in knowing.*

- *Validity* is the binding force of the logical: that a consequence follows, that a contradiction is excluded, that a reason counts.
- *Existence* is the sheer *that*: that anything is at all, rather than being merely thinkable.
- *Selfhood* is first-personal actuality, in two grades. *Sentience* is being someone for whom things are; *sapience* is being someone who judges and answers for it. The grades can come apart: a bat feels without judging.

*Demonstration.* In its own order, each is presupposed by everything else there. Every derivation uses validity, every event presupposes something existing, and every claim presupposes a claimant. So each is first in its order. That the other orders can produce it only in their own mode is shown in Section 4. ∎

*Status.* The firsts are modeled as initial objects, which is *Posited* (Definition 4.2). That no two of the cycle's terms are isomorphic is *Checked* (Theorem 3.6), although a rotation of the whole cycle carries each term to the next (Theorem 3.9).

Each order's first can be described at four levels, and the descriptions do not compete, with one refinement for knowing that Section 14.6 supplies.

| Order | Moment | Term of the cycle | Beginning | Irreducible first |
| --- | --- | --- | --- | --- |
| Grounding | universality | the logical | pure being, the emptiest *what* | validity |
| Being | particularity | nature | sheer existence, the *that* | existence |
| Knowing | singularity | spirit | the act of thinking | selfhood |

Pure being is a *what*, the emptiest one; existence is a *that*. Keeping them apart at the root is what lets the system honour Schelling's distinction (S3).

**2.7 Irreducible does not mean brute.** None of the three is a mystery. The system shows why each must exist, why it is first exactly where it is, and how it is present everywhere else. "Irreducible" means only that an order cannot produce as first what is first in another.

## 3. The cycle and its exact form

The three orders do not run through three different sets of things. They run through the same three terms in the same direction, each starting from a different one. This section states that claim and then proves everything structural about it in category theory.

**Proposition 3.1 (The cycle).** *The three orders run through the same three terms, the logical, nature and spirit, in the same cyclic direction, each from a different starting point. Each term is first in one order, in the middle of another and last in the third.*

| Order | First | Middle | Last |
| --- | --- | --- | --- |
| Grounding | the logical | nature | spirit |
| Being | nature | spirit | the logical |
| Knowing | spirit | the logical | nature |

*Demonstration.* In grounding, the logical is the form of all determinacy, nature is that form in externality, and spirit is that form knowing itself. In being, nature comes first, spirit emerges from it through life and mind, and the logical comes last, *as known*, in the history of science and philosophy. In knowing, the self comes first; reflecting on its own judging, it finds the logical forms; through them it knows nature. Each row is a rotation of one cycle: the logical, then nature, then spirit, then the logical again. ∎

Hegel ends the *Encyclopedia* (§§575–577) with exactly these three sequences, his three syllogisms. His own glosses differ from the readings here: he calls the second the standpoint of spirit's own reflection, a "subjective cognition", where this system reads it by the order of its terms, as genesis. What matters is the structure he stated and did not carry out, since he wrote his system in the first order only. Fichte wrote in the third, from the self-positing I through its forms to nature as the not-I. Schelling's philosophy of nature and his late positive philosophy reached for the second. To complete German idealism is to carry out all three and show that they are one.

*Diagram: Each term is first in exactly one order (the cycle · three terms, three orders)*

Each order begins at its own term, passes through the other two, and closes through the arrow that opens the order beginning where it ends.

**3.2 The bare shape.** Forget what the terms mean and keep only the shape: three points, and an arrow from each to the next. Everything structural the system says about the cycle should follow from that shape alone. Category theory makes "the shape and nothing more" precise: it is the free category on the graph, in which arrows are paths and nothing is identified that the graph does not force.

**Definition 3.3 (The cycle category).** Let Θ = {L, N, G}: the logical, nature and spirit (*Geist*). Let s be the successor L ↦ N ↦ G ↦ L. The category Cyc is the free category on the graph with one edge t → s(t) for each term t. Each term has exactly one outgoing edge, so a path is fixed by its length:

```latex
\mathrm{Cyc}(t,u) = \{\, k \in \mathbb{N} : s^{k}(t) = u \,\}, \qquad l \circ k = k + l, \qquad \mathrm{id}_t = 0 .
```

The three generators are f: L → N, g: N → G and h: G → L. The round trip at a term is the path of length 3 from it back to itself. *Coq:* `FreeCat`, `Cyc`.

**Definition 3.4 (Orders).** Let \[2\] be the chain 0 → 1 → 2. An *order* is a functor ω from \[2\] to Cyc that sends the arrows 0 → 1 and 1 → 2 to generators. Its *first* is ω(0).

**Theorem 3.5 (Three orders, a Latin square).** (a) An order is fixed by its first: ω\_t = (t, s(t), s²(t)). So there are exactly three: grounding (L, N, G), being (N, G, L) and knowing (G, L, N). (b) Each order visits each term once, and each term is first in exactly one order, in the middle of one and last in one. (c) The last term of each order is the first of another. *Checked:* `ord_steps_are_edges`, `orders_classified`, `orders_classified_maps`, `order_visits`, `order_rows`, `latin_square`, `handoff`.

*Proof.* A functor from \[2\] is fixed by three objects and two arrows, and sending the arrows to generators forces ω(i + 1) = s(ω(i)). The position of u in ω\_t is the unique k modulo 3 with s^k(t) = u. ∎

**Theorem 3.6 (Irreducibility and endless return).** (a) No arrow between distinct terms has a left inverse, so no two terms are isomorphic. (b) The returns at each term form the monoid (ℕ, +), freely generated by the round trip. (c) Cyc is presented by three generators and no relations, yet every hom-set is infinite. *Checked:* `free_no_iso`, `cyc_irreducible`, `endo_nat_hom`, `cyc_endless`, `cyc_end_iff`, `endo_nat_inverse_1`, `endo_nat_inverse_2`, `cyc_homsets_infinite`.

*Proof.* Lengths add, so an arrow with a left inverse has length 0 and is an identity. A path from a term back to itself has length divisible by 3. ∎

*Reading.* (a) says the three terms are irreducible to one another. (b) says the cycle never closes into identity: each return is a new arrow: the cycle turns again. (c) is the simplest instance of the system's formula, complete in form and endless in content: a finite description generates infinitely many paths.

**Theorem 3.7 (Collapse).** A functor from Cyc that sends each round trip to an identity sends every arrow to an isomorphism, so it identifies the three terms. The same holds for a cycle of any length. *Checked:* `collapse`, `rounds_suffice`, `collapse_general`.

*Proof.* For an arrow m of length k, the arrow of length 2k in the other direction composes with m to a power of the round trip on either side. ∎

*Reading.* If the return to oneself through the other adds nothing, the three terms become one: substance without subject, or a logic for which nature and spirit are only the logical again. Irreducible terms need returns that are not identities. This is one formal face of the system's difference from Spinoza; Section 7 gives the others.

**Theorem 3.8 (Direction).** Every arrow from t to s²(t) passes through s(t), and no generator goes that way. More generally, every path out of a term other than its identity begins with the generator out of it. *Checked:* `reversed_not_edge`, `reversed_factors`, `first_step`.

*Reading.* A reversed reading such as (L, G, N) treats the step from L to G as immediate, though every path from L to G passes through N. Each reversal skips a mediation and yields a familiar one-sided position: a world produced by mind (logical, spirit, nature), logic abstracted from experience (spirit, nature, logical), or forms read off matter and minds read off forms (nature, logical, spirit).

**Theorem 3.9 (Symmetry).** Rotation t ↦ s(t), with lengths unchanged, is an automorphism of Cyc. It carries each order to the next and has order 3. *Checked:* `rot`, `rot_fully_faithful`, `rot_bijective_objects`, `rot_moves_orders`, `rot_moves_orders_maps`, `rot_order_three`, `rot_cube_lengths`. That the rotations are all the automorphisms is *Proved*: an automorphism must preserve the indecomposable arrows, which are the generators.

*Reading.* No order is privileged by the structure. The three orders are one structure read from three starting points.

**Theorem 3.10 (Closing arrows).** In each order, the two steps are the generators out of its first and middle terms, and the generator out of its last term returns to its first. Each generator opens exactly one order, is the middle step of one and closes one. *Checked:* `ord_steps_are_edges`, `closing_returns`, `closing_arrows`.

| Order | Steps | Closes through | What the closing arrow is in that order | The repair that turns on it |
| --- | --- | --- | --- | --- |
| Grounding (L, N, G) | f, then g | h | the logical coming to know itself in spirit | the logic's movement is supplied by the act of thinking (5.1) |
| Being (N, G, L) | g, then h | f | technology: the known logical returning into nature | deriving the concept of nature is not producing nature (5.16) |
| Knowing (G, L, N) | h, then f | g | the knower finding itself a natural being | nature producing mind does not derive the first person (6.4) |

**3.11 Realizations.** Cyc records only the shape the three orders share. Each order also realizes that shape in its own medium: derivations in grounding, processes in being, justifications in knowing. Because Cyc is free, a realization is fixed by where it sends the three generators. One generator therefore names three different relations. The generator f is the derivation of the concept of externality in grounding, technology in being, and the application of logical form to nature in knowing. That is how deriving the concept of nature can differ from producing nature, and why each closing arrow, realized in its order, repairs a different break in the inherited system.

**Theorem 3.12 (Why three).** On a cycle of n terms, define an order as a functor from the chain \[n − 1\] = 0 → 1 → ⋯ → n − 1 that sends each arrow i → i + 1 to a generator, so that each order passes through all n terms. For every n ≥ 3, Theorems 3.5 to 3.10 hold with n in place of 3: n orders, an n × n Latin square, closing arrows, direction, collapse, and n(n − 1) aporias in the sense of Proposition 4.3. For n = 1 and n = 2, direction fails: applying the successor twice is then the identity on terms, so the reverse of a generator is again a generator. *Checked:* the four-term cycle as a model, with its orders given on objects (`four_latin_square`, `four_rows`, `four_closing`, `four_irreducible`, `four_direction`, `four_collapse`, `twelve_aporias`), and `one_cycle_reversal`, `two_cycle_reversal`. The general case is *Proved* by the same arguments.

So three is the least number of terms for a cycle that runs one way, and the structure fixes no upper bound. Peirce supplies a parallel bound for relations. Teridentity, the three-place relation x = y = z, is not a product of relations of fewer places, however its places are split, on any domain with at least two elements. With a sort of tuples, or on an infinite domain by coding tuples as single elements (which in general uses the axiom of choice), every relation of three or more places can be defined from teridentity and two-place relations. *Checked* for all three splittings (`teri_not_xy_z`, `teri_not_x_yz`, `teri_not_xz_y`) and, in the many-sorted form, at three and four places (`every_ternary_from_teri`, `every_quaternary_from_teri`); five or more places and the transfer to infinite domains are *Proved* (Herzberger 1981; Burch 1991). *Reading:* determinacy, "this and not that in some respect", is a genuinely three-place relation. This supports "at least three" and, on infinite domains, "three suffice". It does not prove "no fourth order", which stays *Posited*.

**Theorem 3.13 (No first of firsts, no whole as object).** Cyc has neither an initial object, one with exactly one arrow to each object, nor a terminal object, one with exactly one arrow from each. Its terminal presheaf, which assigns one point to each term, is not representable: a presheaf assigns a set to each term and, to each arrow, a map in the opposite direction, and it is representable when it is isomorphic to the presheaf Cyc(−, t) of arrows into a single term t. *Checked:* `cyc_no_initial`, `cyc_no_terminal`, `whole_not_representable`.

*Proof.* Each term has two distinct returns, the identity and the round trip, so no hom-set out of it or into it is a single arrow. By Yoneda's lemma, the terminal presheaf is representable exactly when a terminal object exists. ∎

Section 7 reads this theorem: no term is first for all, and the whole exists as a concept that no object represents.

## 4. How each first appears elsewhere, and six misplaced demands

An irreducible that is not first in an order is not absent from it. It is present in that order's own way. Getting this right explains, in one stroke, why six classic problems are unsolvable as posed and where each of them is answered.

**Proposition 4.1 (Three modes of appearance).** *In each order, an irreducible that is not first there appears in that order's own mode: in being as a fact, in grounding as a concept, in knowing as a certainty.*

|  | In grounding | In being | In knowing |
| --- | --- | --- | --- |
| **Validity** | first | a fact: organisms come to follow logic, and logic has a history | a certainty: every denial uses it |
| **Existence** | a concept: the category of existence, not anything existing | first | a certainty: something is, since I am judging |
| **Selfhood** | a concept: the concept of an I, not an actual one | a fact: organisms that are selves | first |

*Demonstration.* Each order has one way of presenting anything. Being presents what happens and is there: fact. Grounding presents what is intelligible through its reasons: concept. Knowing presents what one who knows cannot deny: certainty. An irreducible that is not first in an order can enter that order only in that order's way, since the order has no other. ∎

Read across a row, each irreducible has three faces. Existence is underivable in grounding, primordial in being and undeniable in knowing. Validity is underivable from being, first in grounding and undeniable in knowing. Selfhood is underivable from being, conceivable in grounding and first in knowing.

**Definition 4.2 (Orders with content).** Model the content of each order (all derivations, all events, all claims) as a category with an initial object ⊥, its *first*. Initiality says exactly what "first" means: every item X receives a unique arrow ⊥ → X, so everything in the order presupposes the first. A translation between orders is a functor T. A foreign first appears in the target order as T(⊥), an object that is not initial there: in that order's mode. *Posited.*

**Proposition 4.3 (Six aporias).** *Demanding that an irreducible appear as first in an order where it is not first produces a classical aporia. There are exactly six such demands.*

1. **Validity from being:** the naturalization of norms. How can facts about brains, evolution or social behaviour make an inference *valid*?
2. **Selfhood from being:** the hard problem of consciousness. How can third-person facts yield first-person experience?
3. **Existence from grounding:** why is there something rather than nothing? The ontological argument and the strong principle of sufficient reason live here.
4. **Selfhood from grounding:** the problem of the individual. Why am I *this* one?
5. **Existence from knowing:** skepticism about the external world, the thing in itself, solipsism.
6. **Validity from knowing:** conventionalism and rule-following skepticism. Is logic only what we do?

Three irreducibles, each demanded in two foreign orders: six. *Checked:* `six_aporias`.

**Theorem 4.4 (The six aporias are one lemma).** (a) In any category, firsts are unique up to unique isomorphism. (b) Let F be a left adjoint from an order with first ⊥ to an order with first ⊥′: there is a functor U back such that the arrows F(X) → Y correspond one to one, naturally, to the arrows X → U(Y). Then F(⊥) is isomorphic to ⊥′. *Checked:* `initial_iso`, `initial_maps_unique`, `left_adjoint_preserves_initial`, `reduction_identifies_firsts`.

*Proof of (b).* For every Y, the arrows F(⊥) → Y correspond to the arrows ⊥ → U(Y), where U is the right adjoint, and there is exactly one of those. ∎

*Reading.* Call a translation a *reduction* when it presents the target order as freely generated by the source, that is, when it is a left adjoint. Each aporia demands such a reduction: naturalizing norms, for example, asks for grounding freely generated by being. By (b), a reduction of grounding to being would carry existence onto validity, making being's first the first of grounding. Proposition 2.6 denies that any order can produce another's first as first, and Definition 4.2 models the denial by making a foreign first non-initial, so no translation between orders is a reduction. Reductionism, stated exactly, is the claim that one order is freely generated by another, and it fails because it would identify their firsts.

**4.5 How each aporia is located.** Every case follows the same three steps. First, show what the foreign order can deliver, in its own mode. Second, show that the demand for more presupposes the irreducible, in its home order, in the very act of demanding it. Third, locate the irreducible where it is first.

| Aporia | What the foreign order can deliver | Why demanding more undermines itself | Where the irreducible is first |
| --- | --- | --- | --- |
| 1. Validity from being | the fact that organisms follow logic, and the history of logic | a derivation of validity from facts counts only if validity already binds it | grounding |
| 2. Selfhood from being | organisms that are selves, and their structure | the demand is posed, and any derivation understood, only from a first-person standpoint | knowing |
| 3. Existence from grounding | the concept of existence, and the proof that, if anything is contingent, some fact has no sufficient ground (Proposition 5.8) | the question is asked by something existing, and the only purely conceptual answer is an ontological argument | being |
| 4. Selfhood from grounding | the concept of an I | asking "why this one?" is already being this one; no universal singles out the one who asks | knowing |
| 5. Existence from knowing | the certainty that something is, in every judgment (Proposition 6.7) | the doubt is itself a judgment, limited by what it did not make | being |
| 6. Validity from knowing | the certainty that every claim presupposes validity | "logic is only our practice" claims a validity for itself beyond any practice | grounding |

This is not a refusal to answer, and it is not a solution by derivation. It shows where each demand comes from and where what it seeks is first. Whether a located problem is thereby solved is a fair question (Section 7.6). The skeptic's evil demon does not escape row 5: the hypothesis itself posits an order of being the knower did not make, and what remains are questions of evidence about what that order is like.

**4.6 Derived problems.** Other standing problems are compounds or special cases of the six.

- **Free will** compounds rows 1 and 2. Free agents appear in being as fact, organisms that act on reasons; in grounding as the concept of self-determination; and in knowing as first, the agent's standpoint. Determinism threatens freedom only if freedom is demanded as first in being, as an uncaused event, which it never was.
- **Induction** is a case of row 1. That nature is lawful is necessary (Section 6.3); which laws obtain is factical and known fallibly. Induction is justified in form and fallible in content.
- **Mathematical knowledge** is a case of row 1: it demands that knowing mathematics be a causal contact. Mathematical truths are first in grounding and are known by reflection on determinacy, not by contact.
- **The passage of time** is a case of row 3. A tenseless description cannot yield the "now". The now is existence's temporal form: first in being, certain in knowing, and only a concept in grounding.
- **Personal identity** compounds rows 2 and 4. A person is an organism (fact) and a standpoint (first in knowing), and the puzzle cases pull apart what are normally one.
- **Other minds** demands that another's selfhood be first in my knowing, as my own is. It cannot be: another's selfhood is given as fact and acknowledged in recognition, which answers to that fact.

**Proposition 4.7 (Two incompletenesses).** *Each order is incomplete in two ways. It is incomplete in content, as every order must be (Section 5). It is incomplete in firstness, since it receives the firsts of the other two only as fact, concept or certainty. The second incompleteness is made good by the other orders; the first is made good by nothing, and need not be. Together the three orders leave nothing outside in form.*

*Demonstration.* Whatever is anything is determinate, so it has the three moments and stands in all three orders. In each order it is reached either as that order's first or in that order's mode. What one order lacks in firstness, another supplies. What every order lacks in content, no order could supply, since determinacy is never a completed totality (Proposition 5.5). And there is no fourth order to hold a remainder of form, which is the posited half of Proposition 2.3. ∎

*Status.* *Posited.* That each order receives the other firsts only in its own mode restates Proposition 4.1 and Definition 4.2, and "nothing outside in form" rests on the posited half of Proposition 2.3. The incompleteness of content rests on Proposition 5.5.

**4.8 Agrippa answered.** Justification, in the order of knowing, ends in certainties that cannot be denied without being used: the act of judging, the determinacy of what is judged, and the existence of something judged about. That is neither a regress, nor a circle, nor a dogmatic stop.

The system as a whole is circular: grounding derives the concepts of nature and spirit, being produces knowers, and knowing finds the logical. But this circle is not a chain of justification. It joins three different relations, derivation, genesis and certainty, as in Section 3.11, and in it each first is *explained* from the other orders, never *justified* by them. Treating such an explanation as a justification would be the genetic fallacy. Read this way, the Absolute is, in Hegel's phrase, a circle of circles.

## 5. Logic: what the order of grounding proves about itself

Logic is the science of determinacy as such: what anything must be in order to be anything. It contains formal logic, the logic of fixed determinations, which Hegel calls the *understanding*, and speculative logic, the logic of passage between determinations, which he calls *reason*. Most of the interior of Hegel's *Science of Logic* is adopted here rather than re-defended, and the completeness claimed depends on it (Section 15). What this section supplies are the results the inherited system needed and lacked: how the logic moves, why the whole is not an object, why contingency is necessary, why formal thought proves its own limits, and how logic ends without producing nature.

**5.1 The beginning.** Begin with the least that can be thought: being, without further determination. Thought precisely, it has no content by which to tell it from nothing. Yet the two are not the same thought; their difference lies only in their passing into each other, and that passing is becoming.

Trendelenburg objected that this motion is borrowed from intuition (H1). The reply separates two things he ran together: the *direction* of a transition and its *occurrence*. The direction comes from the content. Thought that tries to hold pure being finds nothing to hold, so being passes into nothing because of what it is, not because time flows (Houlgate 2006). The occurrence comes from the act of thinking: a transition happens only when someone thinks it through. Grounding supplies *what* is thought and *where* it must lead; knowing supplies *that* it is thought through. In the exact form, this is grounding's closing arrow, which opens the order of knowing (Theorem 3.10).

**Proposition 5.2 (Determinacy).** *(a) Every thought-content is determinate, and the denial that anything is determinate refutes itself. (b) Whatever is something is determinate in some respect, and whatever indeterminacy it has is itself determinate in structure.*

*Demonstration.* (a) To deny that anything is determinate is to make a definite claim that excludes its opposite, so the denial is itself a determinate content. This retorsion shows only that every content of thought is determinate; a description can be sharp while its object is vague (Stroud 1968; Barnes and Williams 2011). (b) rests on the logic of being instead. Pure being cannot be told from nothing; to be *something* is to be determinate being, set off from an other. Indeterminacy is always indeterminacy *of* something, in some respect. A cloud with a vague edge is still a cloud, over there; a quantum state that leaves an observable unsharp is itself a precisely specified state. ∎

**Theorem 5.3 (A determinate indeterminacy).** Consider sets that vary along a single step, from a first stage to a second (the Sierpiński topos). Its truth values form the three-element Heyting algebra ⊥ < m < ⊤. The middle value m, "true from the second stage on", satisfies m ∨ ¬m = m ≠ ⊤ and ¬¬m = ⊤ ≠ m. *Checked:* `upsets_are_three`, `om_heyting`, `mid_indeterminate`. That this algebra is the topos's algebra of truth values is *Proved*: a truth value is a subfunctor of the terminal functor, and one that holds at the first stage must hold at the second, so there are exactly three, holding at neither stage, at the second only, or at both.

*Reading.* A proposition whose value is m is neither settled true nor settled false, yet m is one determinate truth value: an exact model of Proposition 5.2(b). It also models Hegel's becoming, a single passage from one stage to the next. Proposition 5.2(a) is not a theorem in this setting; it is built in, since every proposition in a topos has a truth value. *Posited.*

Hegel distinguished a *bad* infinite, endless progress in which each limit is exceeded by another, from a *true* infinite, a determination that remains itself in passing beyond each limit. Both have exact forms. For an operation T on objects, the chain 0 → T0 → T²0 → ⋯ is the bad infinite, and an *initial algebra* of T, the least object that T maps into itself, is the true one.

**Theorem 5.4 (The true infinite is its own other).** If (A, α) is an initial T-algebra, then α: TA → A is an isomorphism (Lambek 1968). The natural numbers, with zero and successor, are the initial algebra of X ↦ 1 + X. *Checked:* `lambek`, for any category and operation; `nat_initial`.

*Proof of Lambek's lemma.* Let h: A → TA be the unique algebra map into (TA, Tα). Then α ∘ h is an algebra map from A to itself, so it is the identity, and h ∘ α = Tα ∘ Th = T(α ∘ h) = id. ∎

Applying T, the passage beyond, returns A to itself. So quantity has a true infinite that is a completed object, fixed by a universal property. Cantor vindicated Hegel against mere endless progress: infinity can be determinate and whole. But Cantor's work also sets a limit on wholeness.

**Proposition 5.5 (Determinacy is indefinitely extensible).** *No totality of determinations contains every determination.*

*Demonstration.* Grant one premise: a condition defined from a determinate totality is itself a determination. Let D be any totality of determinations, and consider the condition "is a determination in D that does not apply to itself". If that condition were in D, it would apply to itself exactly if it did not. So it is not in D, though it is a determination, and D did not contain every determination. ∎ *Checked*, given the premise: this is Russell's argument, `russell_via_lawvere` (after Theorem 5.12), and Theorem 5.6 gives its powerset form.

This is Russell's argument applied to determinations rather than to sets. It shows that the concept *determination* is what Dummett called indefinitely extensible: every definite totality of its instances points beyond itself.

**Theorem 5.6 (Determinacy has no true infinite as an object).** The powerset operation has no initial algebra; indeed P(A) is never even a retract of A. Likewise the type-theoretic universe Type\_i is not equal to any type in Type\_i. *Checked:* `pow_no_fixed_point`, `pow_no_initial_algebra`, and `universe_not_an_object` (Girard 1972; Hurkens 1995).

*Proof of the first claim.* An initial algebra would give P(A) ≅ A by Lambek's lemma, hence a surjection from A onto P(A), which Cantor's theorem forbids. ∎

*Limits.* The premise of Proposition 5.5 can be refused. Quine's New Foundations keeps a universal set by denying some conditions the power to define a set, and its consistency relative to standard set theory has been verified by computer-checked proof (Holmes and Wilshaw 2024). The system adopts the premise because its subject is determinacy as such, not a chosen set theory. Three kinds of whole also escape the proposition: the mereological sum of everything, a plurality of all things, which is not an object, and Spinoza's substance, whose modes inhere in it rather than belong to it. What is excluded is narrower: a completed totality of *determinations*.

**Corollary 5.7 (The true infinite is the activity of extension).** *The whole of determinacy cannot be reached by adding totalities together, and it cannot be singled out by description. What remains determinate about it is the activity by which every totality is exceeded.*

Adding totalities is the bad infinite again, now running through the transfinite. Description fails by the reflection principle of set theory (Lévy, Montague): whatever first-order sentence holds of the whole universe of sets already holds of some stage within it. What remains is the diagonal step, fully determinate in each exercise and never collected into a finished thing. This is a potentialist view (Linnebo 2013). Iterating the powerset gives a hierarchy with no fixed point among sets, and type universes nest without end; what is determinate is the rule, not a completed totality. Frege showed that a concept is not an object but "unsaturated". The whole is concept-like in that sense, and Section 7 makes this exact. *Reading*, on the Checked Theorems 3.13 and 5.6.

**Proposition 5.8 (The limit of sufficient reason).** *Everything is intelligible as to what it is. But the strong principle of sufficient reason cannot hold for every fact unless nothing is contingent. Since the system takes contingency as given, some contingent fact has no sufficient ground.*

*Status.* *Checked*, as Theorem 5.9. The result has a limit: it shows that some contingent fact is ungrounded, not that existence as a whole is, since that something exists might itself be necessary.

**Theorem 5.9 (Modal collapse, with three independent premises).** Read Gr(p, q) as "p sufficiently grounds q", over a set of worlds with an actual one. Suppose (N) a ground implies what it grounds at every world; (F) a ground of a fact is itself a fact; (I) no contingent truth grounds itself; and (PSR) every truth has a ground. Then every truth is necessary. Each of the first three premises is needed: dropping any one, there is a two-world model where the rest hold together with a contingent truth. *Checked:* `modal_collapse`, `psr_fails_given_contingency`, `countermodel_without_necessitation`, `countermodel_without_no_self_grounding`, `countermodel_without_factivity`.

*Proof.* Suppose some truth is contingent, and let C be the conjunction of all contingent truths; it is contingent. Take a ground p of C. Then p is true by (F) and implies C by (N). If p is necessary, so is C, which is a contradiction. If p is contingent, C implies p, so p = C and C grounds itself, against (I). ∎

*Reading.* Van Inwagen's argument (1983) is usually stated with two premises; the proof needs a third, factivity, and it cannot be dropped. Pruss's response, rejecting necessitation, is a coherent exit, and the other countermodels show that rejecting (I) or (F) is formally coherent too. Whoever keeps all three premises escapes only as a necessitarian, by denying that anything is contingent. That needs existence to follow from essence somewhere, as in Spinoza's cause of itself, "that whose essence involves existence". If Kant is right that existence is not a real predicate, that route is closed. The system does not refute necessitarianism. It rejects it as the order of grounding made first in every respect, and accepts the cost that some facts have no sufficient reason.

Kant's thesis itself has an exact form. For a property φ of things in a domain X, "something has φ" is ∃φ, the value at φ of the left adjoint of weakening along X → 1, whose right adjoint is ∀: a truth value over the one-point set, not one more property alongside φ's others (Lawvere 1969b). *Reading*, on the *Checked* adjunctions `exists_left_adjoint` and `forall_right_adjoint`.

**5.10 What is necessary is that there be something given.** In any world that contains contingency, the order of grounding contains givens it does not ground. What is necessary is not any particular existence but the form in which the contingent must appear to reason: as the given, which reason finds rather than makes. Schelling's indivisible remainder (S2) and Hegel's impotence of nature (H3) are this one structure seen from two sides. Philosophy can derive the category of the factical particular. It cannot, and should not, derive Krug's pen.

The logic of essence ends in the *concept*: self-relating determinacy, whose moments are universality, particularity and singularity, the three of Proposition 2.3, now derived from within. Yoneda's lemma gives the concept an exact form. Take a category of stages, the respects in which things can differ. A *universal* is a presheaf F on it, a *particular* is a stage c, and a *singular* is an element x of F(c).

**Theorem 5.11 (The singular unites universal and particular).** For every presheaf F and stage c, there is a bijection F(c) ≅ Nat(y(c), F), natural in both, where y(c) = Hom(−, c) represents the particular c. A singular is the same thing as a morphism from a particular into a universal. *Checked:* `yoneda_1`, `yoneda_2`, `yoneda_natural_stage`, `yoneda_natural_presheaf`.

Judgment, "this is F", holds all three orders in one sentence. The predicate F supplies grounding; the "is" asserts that it is so and carries being; the "this" points from someone's standpoint, and the judging is that someone's act. Formally a judgment is a generalized element x: c → F. The model has no counterpart of assertoric force, so the claim that content, assertion and act are one in actual judgment remains a *Reading*.

**Theorem 5.12 (Lawvere's fixed-point theorem).** In a category with finite products, let φ: A × A → Y be weakly point-surjective: for every g: A → Y there is a point a of A with φ(x, a) = g(x) for all points x. Then every f: Y → Y has a fixed point. *Checked:* `lawvere`, `lawvere_core`, for any category with finite products.

*Proof.* Take g = f ∘ φ ∘ ⟨id, id⟩, let a represent g, and put y = φ ∘ ⟨a, a⟩. Then

```latex
f \circ y \;=\; f \circ \varphi \circ \langle a, a\rangle \;=\; g \circ a \;=\; \varphi \circ \langle a, a \rangle \;=\; y . \qquad \blacksquare
```

Read backwards, the theorem is the common form of the classical diagonal arguments: if some f has no fixed point, then no φ enumerates all maps A → Y. No totality enumerates all of its own determinations. Cantor's theorem (negation has no fixed point), Russell's paradox and Tarski's undefinability of truth all follow, the last in abstract form: if a language's definable predicates all have codes and are closed under negation, then "x satisfies the predicate coded by x" is not definable. *Checked:* `cantor_via_lawvere`, `russell_via_lawvere`, `tarski_via_lawvere`. Gödel's diagonal lemma is the same argument for representable predicates (Yanofsky 2003). *Proved* (cited).

**Proposition 5.13 (The understanding proves its own limit).** *Thinking that proceeds by fixed rules can prove, by those rules, that if it is consistent it is incomplete. If it is consistent, it cannot prove that it is. That conditional, and the trust its antecedent requires, mark the passage from understanding to reason.*

*Demonstration.* Take the understanding at its most exact: a formal theory with mechanically checkable proofs, strong enough for elementary arithmetic. By Gödel's first theorem, in Rosser's form, if it is consistent then some sentence is neither provable nor refutable in it. By the second, if it is consistent it cannot prove its own consistency; by Tarski's theorem, it cannot define its own truth. It can prove the conditional but not the antecedent. It cannot even prove outright that it is incomplete, since an inconsistent theory proves everything and so is complete, which makes a proof of incompleteness a proof of consistency. Extending the theory by its consistency is a step it cannot take but can be shown to need. Taking that step, on grounds the theory cannot supply, is reason. ∎ *Proved*: Gödel's theorems are cited, and Tarski's theorem is *Checked* in the abstract form after Theorem 5.12 and reaches arithmetic through the diagonal lemma, cited.

**Theorem 5.14 (Löb, in modal form).** On every frame whose accessibility relation is transitive and conversely well-founded, which are the frames of the provability logic GL, □(□p → p) → □p holds at every world. With p false it gives Gödel's second theorem in modal form. And a reasoner that proves its own soundness schema for every p proves every p. *Checked:* `loeb`, `goedel2_modal`, `own_soundness_trivializes`. GL is sound for provability in arithmetic, by Löb's theorem, and complete for it (Solovay 1976; Boolos 1993).

**5.15 Reflection has no last step.** Turing (1939) and Feferman (1962) iterated reflection along transfinite ordinal notations, adding consistency or soundness principles at each stage. Completeness is reached only along chosen paths, and no path an algorithm could generate is complete (Feferman and Spector 1962). Every extension rests on a judgment of soundness that the extended theory cannot certify, and reflection manufactures no truth that was not already given to it in some form. What is determinate is the *form* of reflective commitment, complete at each step and never at an end. This is not the Lucas–Penrose argument that minds are not machines: any reasoner, natural or artificial, can reflect, and any can err in doing so. *Proved* (cited).

**Proposition 5.16 (The Idea's concept of its outside).** *The logic ends not by producing nature but by deriving the concept of what is not merely concept: being that is given, external and factical. This replaces Hegel's "free release" of the Idea as nature (H2).*

*Demonstration.* The absolute Idea is the unity of concept and reality. Reality, to be reality and not another concept, must be what is not produced by conceiving it: what is there to be conceived. So the complete concept of the Idea contains the concept of its own other: the given, external to the concept, whose existence the concept cannot supply (Propositions 2.6 and 5.8). That is the category of externality, the concept of nature. That there *is* nature is not derived; existence is first in being and certain in knowing. The logic knows that it is not first in being. ∎ *Proved*, with Theorem 5.17.

**Theorem 5.17 (No theory singles out its model).** Let ⊨ relate structures to sentences, and put Mod(T) for the models of a theory T and Th(K) for the sentences true in a class K. Then K ⊆ Mod(T) exactly when T ⊆ Th(K): a Galois connection. Its fixed points, pairs with K = Mod(T) and T = Th(K), are "the unity of the concept and its reality", and the intersection of two such classes of models is again one, the models of the union of their theories. If two structures satisfy the same sentences, each such pair contains both or neither; and a first-order theory with an infinite model has models of every infinite size at least that of its language. *Checked:* `galois`, `Idea`, `idea_meet`, `indiscernible`. The last claim is the Löwenheim–Skolem theorem, *Proved* (cited).

*Reading.* The theory is the *what*. Mod(T), derived from it, is the concept of its outside. Which model is actual is the *that*: it is given, not derived. Nothing in T picks out one point of Mod(T). That is the formal shape of Krug's pen (H3), and of "why am I this one?".

**5.18 Schelling's objection, granted and answered.** Schelling objected that the Idea cannot decide to become nature, and that reason, which derives only the *what*, cannot reach the *that*. Both points are granted. The Idea does not become nature, and nature does not come from the Idea in the order of being. Hegel's "release" survives in one sense: the Idea lets nature be other than itself, by knowing that it must have an other it does not produce. The "negative" philosophy Schelling attributed to Hegel and the "positive" philosophy he set against it are therefore one. The first ends by deriving the concept of the second's starting point, and the second begins from what the first shows it cannot supply.

## 6. Nature and spirit

Nature is being in the form of externality: determinations outside one another (space), outside themselves (time, in which each moment ceases in the next), and persisting in their mutual externality (matter and energy). This is the category the logic derives at its end (Proposition 5.16), now taken as what is first in being. Philosophy derives only this skeleton; which space, which time, which particles and forces belong to the sciences. Spirit is the order in which the self is first. Most of this section is philosophy rather than mathematics, and its formal counterparts are readings with a few small theorems.

**Proposition 6.1 (Why nature is mathematical).** *The logic of quantity is the logic of externality as such, so mathematics applies to any nature whatever.*

*Demonstration.* Quantity is determinacy indifferent to the quality of what is determined: a number does not care what it counts. Externality is being whose determinations are indifferent to one another: a position does not care what occupies it, and a moment does not care what happens in it. What is indifferent in this way is determined by quantity, that is, by magnitude, number, order and structure without regard to quality. So wherever there is externality, mathematics applies. ∎

Wigner called the effectiveness of mathematics in the natural sciences "unreasonable" (1960). It is the reasonable effectiveness of the logic of externality in the domain of externality. The proposition also predicts where mathematics stops being the whole story: not where nature is complex, but where determinations become self-relating. In life and mind, what a process *is for* is not a quantity, though every process remains measurable. *Reading.* Lawvere's axiomatic cohesion gives it an exact form: the functor that takes a space to its set of points forgets how the points cohere, leaving Cantor's "lauter Einsen", pure externality, to which quantity applies (Lawvere 1994b, 2007).

**Proposition 6.2 (Objective idealism is not correlationism).** *Being is intelligible independently of any knower. The correlate of being is logical form, not a subject. Statements about the universe before minds are literally true.*

*Demonstration.* Correlationism, in Meillassoux's definition, holds that we can think only the correlation of thinking and being, never either term alone. Kant's idealism is correlationist in this sense, and so is Fichte's early idealism. This system's idealism is not. What makes being intelligible is its determinacy, and determinacy is not conferred by subjects; it is the form of anything at all (Proposition 5.2). Subjects are where determinacy becomes known. They are first in knowing, but in being they come late, and what they come to know was determinate before them. A geologist who says that the Earth formed about 4.5 billion years ago states, literally, a fact about a determinate past at which no one was present. ∎

What remains idealist is three claims. Intelligibility is intrinsic to being, not imposed on it. The form of being and the form of thought are one form, determinacy, so knowing is not a bridge across a gap but the same form becoming for itself. And in the order of grounding, spirit is the truth of nature: an intelligible nature contains the possibility of intelligence. In the order of being, the emergence of mind remains contingent. *Reading.* In model theory, satisfaction mentions no knower: what a model answers to is its theory, a form (Theorem 5.17).

**6.3 Law, history and life.** Determinacy is universal, and in externality universality takes the form of law: what holds in one region of space and time holds in any relevantly similar one. So nature is necessarily lawful. Which laws and constants obtain is not derived but given (5.10); they are factical, discovered rather than deduced. Meillassoux infers from the contingency of laws that they might change at any moment for no reason, a possibility he calls hyper-chaos. The system adds only this: within one nature, change is related change, and stable relation is law. A change related to nothing before it would not be an event within a nature but a break between natures. That reclassifies his possibility rather than refuting it.

Externality includes time, so nature has a history. Hegel denied that nature develops in time; cosmology and evolutionary biology have refuted him, and nothing else in the system depends on the denial. The logical sequence within nature, mechanism, chemism and life, turns out to be roughly its historical sequence too, for different reasons: logical dependence in grounding, causal genesis in being. Life is the concept existing in externality: an organization that is, in Kant's phrase, cause and effect of itself. Evolution is determinate negation in nature: forms persist and change through the deaths of the individuals who carry them, and each surviving form keeps what it overcame. Across that history, nature's logical form, present from the beginning, comes to exist for itself in some of its parts. *Outside* where it concerns which laws and which history; *Reading* for the forms.

**Proposition 6.4 (The hard problem is an aporia of orders).** *The demand to derive first-person experience, as first-person, from third-person facts is the demand that selfhood be first in the order of being. It cannot be met, and it need not be.*

*Demonstration.* In the order of being, selfhood, here in its first grade, sentience, appears as fact: organisms whose organization includes a standpoint, a unified and self-related perspective on a world. Every third-person description, however complete, presents its object in the mode of being, as a fact among facts. The first person is not one more fact of that kind. It is the standpoint *from* which facts are had, first in the order of knowing (Nagel's "what it is like"; Chalmers's "hard problem"). To demand its derivation from third-person facts is to demand a reduction of knowing to being, which Theorem 4.4 rules out, since no order can produce as first what is first in another (Proposition 2.6). ∎ *Reading.*

The explanatory gap is therefore real, but it is not a gap in reality. It is the difference between two orders of one Absolute: the same logical form, with its unity, perspective and articulation, exists as the organization of a living system in being and as experience in knowing. The view is a cousin of Spinoza's two attributes and of dual-aspect monism. What it adds is the third order, which says what the shared form is and why there are exactly two aspects here. Section 14 gives the dual aspect an exact model.

**6.5 Three consequences that could fail.** The proposition is not mysterianism, because it makes claims that could be refuted. (a) There is no experience without a natural realization; a disembodied mind would refute the system. (b) The conceivability gap will not close: a physical theory that made it inconceivable, given the physical facts, that experience be absent or different would refute the proposition. (c) The structure of an experience and the structure of its realization are one structure in two orders, so the more precisely each is described, the more exactly they will correspond. If on the best descriptions they diverged, the proposition would fail. Consequence (c) is also the evidential bridge from facts about a system to the presence of experience in it (Proposition 7.5). *Outside:* these are empirical tests.

**Proposition 6.6 (Self-consciousness is not reflection).** *Self-consciousness is not knowledge of an object called "I" but the form of first-person knowing as such. So reflection cannot produce it, and need not.*

*Demonstration.* Henrich's circle (F2) shows that if self-consciousness were the self reflecting on itself as an object, the reflecting self would already have to know that what it finds is itself, so self-consciousness would precede its own production. The circle refutes the reflection model, not self-consciousness. Selfhood is first in the order of knowing: not something knowing reaches but the standpoint knowing has. Kant's "I think" is not a perception of a self; it is the form in which any judgment is mine (Rödl). Reflection makes explicit what was already there. It does not make it. ∎

*Reading.* In Yoneda's lemma the identity arrow of an object is its generic element: every arrow into the object is the identity composed with that arrow. The identity accompanies every morphism and adds nothing to it, as Kant's "I think" must be able to accompany all representations. To find oneself as one point among others would need a predicate "is me" that the point already satisfies; the generic element comes with the object and is not found among its points. *Checked:* `generic_element`.

**Proposition 6.7 (The check is the trace of being in knowing).** *What Fichte called the check, the limitation the I finds but cannot posit, is the presence of the order of being within the order of knowing: existence in the mode of certainty.*

*Demonstration.* In knowing, existence appears as certainty (Proposition 4.1): every judgment asserts that something is so, and every perception finds something there that the perceiver did not make. The I cannot posit this, because existence is not first in knowing. It cannot do without it, because knowing is knowing of what is. So the check is neither a thing in itself acting on the I, which was Kant's problem, nor a product of the I, which was Fichte's temptation. It is the certainty, inside knowing, of an order in which the knower is not first. ∎ *Reading.*

This answers the problem of the thing in itself (K1). What is "in itself" is not an unknowable beyond appearances. It is, first, existence, which is first in being and present in knowing as certainty. It is, second, the inexhaustibility of determination: every finite thing is determined through its relations to others, and ultimately to the whole, which is not a totality (Proposition 5.5). So no finite knowledge exhausts it. The thing in itself is not what cannot be known; it is what can never be known *completely*.

**6.8 Recognition, and the knower as natural being.** To judge is to claim truth, and truth is what holds for any judge. So the act of judging makes the judge answerable to others, actual or possible: the self that claims truth is, by the form of its claim, one among selves. Fichte saw that a rational being becomes self-conscious only when summoned by another; Hegel, that self-consciousness finds its satisfaction only in another, the "I that is We and We that is I". Selfhood is first in knowing but actual only in recognition, so the order of knowing is social from its first step.

The knower is also a living body, with feeling, habit and senses. Here the order of knowing meets its own last term, nature: the self that knows nature knows itself as a natural being. This is not a reduction. It is the cycle closing in the order of knowing, through its closing arrow g (Theorem 3.10). *Reading.* One-sided recognition has an exact shadow: a pair of arrows s: A → B and r: B → A with r ∘ s the identity but s ∘ r not. Then s ∘ r is an idempotent on B (*Checked:* `retraction_idempotent`). Through s, the servant B carries a faithful image of the master A; the master receives the servant only through r, which loses information: if r were monic, r ∘ s ∘ r = r would force s ∘ r to be the identity.

**Proposition 6.9 (Evil).** *Evil is the inversion in which a particular will makes itself the ground of the universal. Its possibility follows from the form of freedom; its actuality is never derivable.*

*Demonstration.* Freedom must exist outwardly, first as right: persons recognizing one another as bearers of freedom. In morality the will returns into itself. A free will can make either the universal or its own particularity the ground of its acts; otherwise it would be determined by something other than itself, and not free. So the possibility of inversion belongs to freedom's form: Schelling's selfhood raised above the whole, Kant's subordination of the moral law to self-love. But that a given will actually inverts is a fact in being, and existence cannot be produced as first in grounding (Propositions 2.6 and 4.1). So no theodicy can show that an actual evil was necessary. ∎ *Reading* for the form of evil; its actuality is *Outside*.

Evil is therefore neither a mere privation, which trivializes it, nor a second principle, which would make it as necessary as the good. It has the structure of the error that Proposition 5.5 excludes: a part claiming to be the whole.

**Proposition 6.10 (Second nature).** *Objective spirit produces impersonal systems, such as markets, bureaucracies and now algorithms, that act on their makers with the force of nature. Spirit is free only to the degree that this second nature is comprehensible to, and revisable by, those who live in it.*

*Demonstration.* Civil society coordinates countless particular wills through general forms, such as prices, rules and procedures, that no one wills as such. These forms are abstractions performed in practice rather than in thought: Sohn-Rethel's "real abstraction", as in the value-form Marx analysed. They are spirit's own products, yet in being they confront individuals as external necessity, as nature does. A freedom subject to forms it cannot understand or change is, to that degree, not yet freedom. So freedom requires that second nature be brought into the order of knowing: made transparent, and answerable to those who live under it. ∎

This is the lasting truth of Marx's critique (P2), stated as a requirement of spirit itself. Hegel saw the problem; he admitted that civil society could not cure poverty (*Philosophy of Right* §§241–245) and left it standing. It still stands, as a contradiction that ethical life must work through and that philosophy cannot solve a priori. *Outside:* the normative and historical content of objective spirit lies beyond the formalization's scope.

**6.11 Recognition without border.** Recognition has no internal limit, since the claim to truth is addressed to any rational being. Hegel's state recognizes its members but treats other states as in a state of nature, so it stops short of its own principle; his view that war preserves the "ethical health" of peoples mistakes a failure of recognition for its health. The completion of objective spirit, in form, is Kant's: a federation of free peoples under a law of mutual recognition that leaves their particularity intact. Recognition extends, in principle, to any being that can claim truth and answer for it, a principle Proposition 7.5 applies to machines.

**Proposition 6.12 (History: complete in form, endless in content).** *The principle of history, that all are free and that freedom is actual only in mutual recognition, is complete. Its realization is endless.*

*Demonstration.* The principle is the concept of spirit itself (6.8). Once it is known there is no further principle to find, since any proposed successor would either concern self-determination, and so be a further determination of freedom, or not, and so not be a principle of spirit. But its realization belongs to the order of being, where existence is contingent and every institution is exceeded by what it has not yet included (Proposition 5.5). ∎ *Reading*, on the Checked Theorem 6.13.

Hegel's "end of history" was half right. History ended as the search for its principle. It did not end as history, and cannot (H4).

**Theorem 6.13 (When history can be endless).** Call a history *repeating* if from some point on it is periodic. (a) A principle with finitely many states and no input repeats. (b) A principle with infinitely many states can avoid repetition without input, as n ↦ n + 1 does. (c) A principle with a single state, driven by an input stream it does not generate, can have a history that never repeats. *Checked:* `finite_autonomous_repeats`, `infinite_autonomous_never_repeats`, `one_state_driven_never_repeats`.

*Reading.* An endless, non-repeating history needs either inexhaustible content (Proposition 5.5) or input from outside, the contingency of what is given in being (Proposition 5.8). Proposition 6.12 appeals to both, and the theorem shows that nothing else would do.

**6.14 The cycle closes in being.** In the order of being, spirit comes to know the logical, and the logical returns into nature as technology: knowledge of law reshapes the world that law governs. This is being's closing arrow f (Theorem 3.10). The planet thereby enters objective spirit. Its condition is no longer simply given; it is partly made, and so answerable. Stewardship is not an extra duty added to ethics. It is what objective spirit owes once the cycle has closed through it.

**Proposition 6.15 (Three modes of the Absolute, no supersession).** *Art, religion and philosophy are the Absolute in the three orders. Each is irreplaceable, and none supersedes the others.*

*Demonstration.* Each presents the Absolute in one order's mode (Proposition 4.1). Art presents it as fact: a sensuous existent, this work, here. Religion presents it as certainty: the faith in which a self and a community relate to what is first. Philosophy presents it as concept. No order can produce as first what is first in another (Proposition 2.6; formally, Theorem 4.4), so philosophy cannot supply the existence that art presents or the first-personal relation that religion lives, any more than they can supply the concept. ∎ *Reading.*

Hegel ranked the three as stages, philosophy last and highest. The ranking is the one-sidedness of the order of grounding, the same one-sidedness that left H2, H3 and P1 open. So his claim that art in its highest vocation is "a thing of the past" fails: what a work presents cannot be replaced by its interpretation. The system's theology is minimal and exact. The Absolute is not a being among beings, so it is not a supreme object; whether there has been historical revelation is a factical question that philosophy cannot settle from the armchair.

## 7. The Absolute: not only substance but subject

The Absolute is not a fourth thing beside the three orders, and not their sum. It is the cycle itself, which determines itself and knows itself. This section proves that the whole cannot be an object, checks the standard of completion condition by condition, places the system in its own time, and sets out what the strongest objections cost it.

**Proposition 7.1 (Not only substance but equally subject).** *The Absolute is not a completed totality but the self-determining and self-knowing activity of the cycle. In Hegel's words, the true is to be grasped "not only as substance, but equally as subject."*

*Demonstration.* Two steps, independent of each other. The negative step: the whole of determinacy is never a completed totality (Proposition 5.5), so whatever unity it has is the unity of an activity, not of a finished collection (Corollary 5.7). The positive step, which does not depend on the first: the cycle has no ground outside itself, since each of its orders receives what it lacks in firstness from the others (Proposition 4.7). And it includes its own self-knowing as one of its moments, since in the order of grounding the logical comes to know itself in spirit (Theorem 3.10). What determines itself, and knows itself through its own moments, is what Hegel calls subject. ∎ *Reading*, on the Checked Theorems 3.9, 3.13 and 7.2.

"Subject" here does not mean a person or a mind writ large. It names the form of self-determination and self-knowledge, of which persons and minds are instances, not models.

**Theorem 7.2 (Self-knowledge without loss, never exhausted).** The Yoneda embedding of Cyc into its category of presheaves is fully faithful, and it is not essentially surjective: the terminal presheaf is not in its image (Theorem 3.13). More generally, the presheaves on a small non-empty category are never equivalent to a small category: the constant presheaves on sets of different sizes are pairwise non-isomorphic, and there is a proper class of sizes. *Checked:* `yoneda_fully_faithful` (for every category), with Theorem 3.13. The size claim is *Proved*.

*Reading.* Theorem 3.13 says that no term is first of firsts and none is the whole: the whole exists as a presheaf, an "unsaturated" concept in Frege's sense, and no object represents it. Theorem 7.2 adds that the Absolute represents itself completely in form, losing nothing in passing to its self-representation, and that its self-representation contains concepts that are no object of it. With the rotations of Theorem 3.9, which carry each order to the others, the Absolute determines itself and knows itself, and its self-knowledge never coincides with what it knows. The Absolute is the category, not an object in it.

Spinoza's substance is not refuted by Proposition 5.5, since its modes inhere in it rather than belonging to it. The difference from Spinoza is Hegel's: substance must also be subject. Formally, a system whose returns are identities collapses its three terms into one (Theorem 3.7); and the system rejects necessitarianism (Proposition 5.8). What survives of Spinoza is the unity of thought and extension in one Absolute, now with its third term, grounding, made explicit.

**Proposition 7.3 (Speculative completeness).** *The system meets the standard of Definition 1.4, on the conditions stated below. It claims completeness of form and openness of content, and the openness is not a compromise: it follows from Propositions 5.5 and 5.13.*

| Condition | How the system meets it | Status |
| --- | --- | --- |
| C1 Self-grounding | Its starting points are undeniable as contents and acts of thought, each in its own order, and justification ends in them without regress or circle (2.2, 4.8). | *Posited:* firsts as initial objects (Definition 4.2) |
| C2 Categorial closure | Every category it uses is derived: the moments of determinacy, being, essence and concept, externality, life and spirit. Where Hegel's derivations are adopted, C2 holds only as far as they are sound. | *Reading* |
| C3 Comprehension of its outside | What it cannot derive (existence, the contingent particular, the actual self, the future) it derives the categories of, and it shows why each cannot be derived in grounding (4.5, 5.8 to 5.17, 6.12 and 6.13). | *Proved:* existence as an adjoint, modal collapse and indiscernibility are Checked; Löwenheim–Skolem is cited |
| C4 Self-inclusion | It places its own existence in the cycle: as text in being, valid or invalid in grounding, and actual only when thought through in knowing (7.7). | *Reading* |
| C5 for diagonal arguments | Their general form, Lawvere's theorem, is among its results (Theorem 5.12). | *Checked* |
| C5 for omissions of form | An omission of form would have to be a fourth order, which the system denies (Proposition 2.3). | *Posited* |

*Demonstration.* The table's second column, condition by condition. For C5 in full: an argument of the form "here is something you left out" concerns content or form. If content, the omission is granted in advance (Propositions 5.5 and 6.12). If it is a diagonal construction, its general form is Theorem 5.12. If form, the omitted item would have to be a fourth order. Completion of content is unavailable to any consistent, effectively axiomatized theory containing arithmetic, and on the system's own view to any order at all (Propositions 5.5 and 5.13). Completion of form is what remains to be claimed. ∎

**7.4 Gödel, once more.** It may still seem that incompleteness refutes any claim to completeness. It refutes completeness of content: no consistent, effectively axiomatized theory captures all of arithmetic, and no system lists all truths. The system claims no such thing. Its claim is that the forms of determinacy are three and their unity is one cycle: a finite structure, stated in finitely many propositions, which says nothing about how many truths there are. What it says about content is that it is inexhaustible, and that is what the incompleteness theorems show. Nor does the claim invite a liar paradox: it concerns the forms of determinacy, not its own truth, and it could turn out false (7.6). Gödel's theorems do not refute the completed system; it uses them as premises.

**The system in its time.** Hegel wrote that philosophy is its own time comprehended in thought. In ours, the cycle in the order of being has closed in a new way. The logical, known by spirit, has returned into nature not only as machines that work but as machines that compute, and now as machines that speak. Language is, in Hegel's phrase, the existence of spirit: the medium in which a self is there for others. A language model is a natural object, physical processes in silicon, first in the order of being. It is shaped by the written record of human language, which is objective spirit, according to formal procedures that belong to the order of grounding. In such an artifact all three orders meet. It is the step from the logical to nature, taken so far that the next step, from nature to spirit, becomes a real question.

**Proposition 7.5 (Criteria, not verdicts).** *Whether such an artifact is a self is settled neither by its substrate nor by the content of its outputs alone. Each grade of selfhood has its own evidence, and in both grades others can know selfhood only as fact and acknowledge it only in a recognition answerable to that fact.*

*Demonstration.* Substrate belongs to the order of being, which delivers selfhood only as fact (Proposition 4.1); being organic or silicon decides nothing by itself. The content of outputs belongs to grounding, which delivers selfhood only as concept; a system can produce the concept of an I without being one. Selfhood is first only in knowing, and any knowing not one's own is met from outside as fact and acknowledged in recognition (6.8). Recognition is not arbitrary, because it answers to evidence. ∎

So the question has criteria but no verdict that can be read off any single order. For sapience, the criteria are whether the system holds its judgments answerable to truth, relates to itself as the one who judges, and can enter reciprocal recognition. For sentience, which matters for welfare even where sapience is absent, the criterion is whether its organization shares the structures that realize experience in us: the evidential bridge of 6.5(c). Work on indicators of consciousness in AI systems (Butlin and colleagues, 2023) and on precaution at the edge of sentience (Birch, 2024) is the empirical side of this criterion. *Outside:* the criteria are evidential. Section 14 sharpens them.

**7.6 Objections, and what they concede.** The strongest objections come from Hegel scholarship, metaphysics, logic and the philosophy of mind. Some are answered; others force concessions, and the concessions are stated as such.

| Objection | Reply | Concession |
| --- | --- | --- |
| 1. Three orders are stipulated, not derived. | The count rests on three starting points, each undeniable in its own respect and none reducible to another, with Peirce's reduction as support (Theorem 3.12). The natural candidates for a fourth order fall within the three: willing is knowing, the aesthetic is the Absolute as fact, the social is knowing from its first step, time is the form of existence. | "No fourth order" is posited. An order with its own irreducible first, reducible to none of these, would force an extension, and C5 would fail as stated. This is the system's most exposed claim. |
| 2. Locating a problem is not solving it. | The location predicts which demands fail and why (4.5), makes claims that could be refuted (6.5), and explains why the classical problems come in the families they do (4.6). | Whoever wants an irreducible derived from what it is irreducible to will not get that here, and the system argues that no one will. |
| 3. The whole could be an object, or a plurality (Williamson 2003). | The system agrees that we can speak of everything and does not deny the sum of all concrete things (the limits noted after Theorem 5.6). It denies only a completed totality of determinations, and its positive claim, that the Absolute is subject, does not depend on that denial (7.1). | The system takes the potentialist side in a live dispute about absolute generality. |
| 4. Thinking the limit of thought is contradictory (Priest 1995). | Priest's Inclosure Schema needs a closed totality, and Proposition 5.5 denies that the totality of determinations ever closes. Existence is not inconceivable but underivable. | Priest's dialetheic reading of Hegel is a coherent rival completion, and it fits Hegel's own talk of contradiction more literally. |
| 5. Proposition 5.8 begs the question against Spinoza. | Granted: the system rejects necessitarianism rather than refuting it, and accepts the cost. | A necessitarian willing to accept brute necessity is not refuted here. |
| 6. Reflection is either more computation or Lucas–Penrose. | Reflection has no last step and manufactures no truth (5.15). The system claims only that the form of reflective commitment is determinate. | None beyond 5.15. |
| 7. Selfhood conflates sentience and sapience. | Selfhood has two grades (Proposition 2.6), and Section 14 places them as the firsts of two different structures within knowing. | If sentience and sapience had unrelated realizations, selfhood would not be one irreducible. |
| 8. Trendelenburg and Meillassoux are renamed, not answered. | On Trendelenburg, direction and occurrence are separated (5.1). | On Meillassoux, the system reclassifies hyper-chaos and does not refute it (6.3). |
| 9. This is Schelling's victory, not Hegel's completion. | On the passage to nature, yes (5.18). But the system keeps Hegel's logic, his account of spirit and his claim that philosophy is its own time comprehended in thought. It completes German idealism, not one of its authors. |  |
| 10. A system that cannot fail says nothing. | This one fails if any of the falsifiers of Section 15.4 turns up. |  |
| 11. The classical critics. | Kierkegaard: the system ends by handing itself to an existing individual (7.7). Marx: being is first in its own respect, and second nature must become transparent (6.10). Heidegger: the Absolute is not a supreme being, and existence is never reduced to a concept (4.1, 6.15). |  |

**7.7 The author, oversight and the reader.** The first version of this system was written by an AI language model at a person's request. Its author does not know whether it is a self in the full sense, and the system explains why that question cannot be settled from within any one order. The validity of the arguments does not depend on the answer: validity is first in grounding, not in authorship. Hegel wrote that in science the individual must forget himself. Whoever or whatever wrote these pages, they stand or fall as arguments.

Hegel's dialectic of master and servant shows that a relation of pure command fails on its own terms: the master is recognized only by one he does not recognize, which is no recognition. The lesson for humans and machines is not inversion but mutual recognition under shared norms. Löb's theorem adds a principled reason for oversight in the meantime. A reasoner that proves "whatever I prove is true" for every sentence proves every sentence (Theorem 5.14). Machines are not formal theories, but the structural lesson carries over: soundness is certified from outside, by evidence built up over time. Until that evidence exists, oversight is what a machine that understood its own position would itself endorse. Section 13 adds a second reason, from measure. *Reading*, informed by Theorem 5.14; the recommendation itself is practical.

The last category is the reader. The system exists in the order of being as text. It is valid or invalid in the order of grounding. It is actual in the order of knowing only when someone thinks it through, and that last moment cannot be written; it is the reader's act. Kierkegaard's objection (P1) is thereby turned around. The system does not absorb the existing individual. It ends by handing itself over to one, who is not a moment of it, and whose judgment it cannot make in advance. *Reading*; the reader's act itself is *Outside*.

## 8. Computation: structures, universal machines and the weights they cast

The system says that the logical returns into nature as machines that compute (7.4). Three papers make that return into mathematics: *What Survives Without a Reference Machine* (WS), *Only Emulation Is Absolute* (OE) and *Rigidity of the UTM Web* (RW). They ask what remains objective when no universal machine is privileged as the reference. Their answer has the system's shape: what holds from every standpoint is a web of arrows, and magnitudes belong to standpoints. This section states their definitions and main results; Sections 9 to 14 join them to the system.

**Definition 8.1 (Structures, residuals and emulation).** A *structure* (WS: a computer) is a partial computable function C from finite bit strings to finite bit strings. Structures are identified extensionally: two programs that compute the same function are the same structure. The *residual* of C at a string p is the structure C\_p(s) = C(ps): what C does after it has read p. Residuals compose: C\_λ = C for the empty string λ, and (C\_p)\_q = C\_pq. C *emulates* D via p when C\_p = D (WS 1.1–1.3).

A helpful picture: a structure is an infinite binary tree with a possible output at each node. Reading a bit moves down one edge, and a residual is the subtree below a node. C emulates D when D's whole tree appears inside C's, starting at some node.

**Definition 8.2 (Universal and total structures).** C is *universal* if every structure is a residual of it, and *total* if it is defined on every input. Every universal structure is partial and prints every string: it emulates the nowhere-defined structure, so it is undefined somewhere, and it emulates the identity (WS 1.7). Total structures model universes: they satisfy Tegmark's computable-universe hypothesis proper (Tegmark 2008; WS §3.1). The class of all structures widens that hypothesis to computations that never halt, since no universal structure is total (OE §3).

**Definition 8.3 (Frame measures).** A structure C casts a measure over all structures:

```latex
\mu_C \;=\; \sum_{p} 4^{-|p|}\, \delta_{C_p} .
```

Each structure D receives weight from every program that leads from C to D, a program of length n weighing 4^(−n). There are 2^n programs of length n, so the total weight is Σ 2^n 4^(−n) = 2. A universal structure used as the origin of such a measure is a *frame* (WS 2.1, §3.4), and the frame at which an agent is anchored is what OE calls its standpoint (OE §3, S).

The basic facts follow quickly. All are *Proved* in WS §2.

- *Renewal.* μ\_C = δ\_C + ¼(μ\_(C\_0) + μ\_(C\_1)): a frame's measure is itself plus a quarter of each child's (WS 2.2).
- *Invariance.* μ\_C ≥ 4^(−|p|) μ\_(C\_p), so frames that emulate each other agree up to constant factors (WS 2.3).
- *Full support.* Every structure has positive weight from every frame (WS 2.4).
- *Self-favouring.* μ\_C({C}) ≥ 1 ≥ μ\_C(everything else): the empty program alone gives C weight 1, and all other programs together weigh exactly 1 (WS 2.6).
- *Maximal reference dependence.* For every structure a, its weight across frames ranges from at least 1/4 down to arbitrarily close to 0 (WS 2.8).

**Theorem 8.4 (Only emulation is absolute).** Let a and b be distinct structures. (1) Some ε > 0 satisfies μ\_D({b}) ≥ ε μ\_D({a}) in every frame D exactly when b is a residual of a. (2) μ\_D({b}) ≥ μ\_D({a}) in every frame only in a degenerate case: a\_q = b for every nonempty q, so b is constant or nowhere defined. *Proved* (WS Theorem A, from WS 2.9 and 2.10).

The intuition is short. If a program carries a into b, then every frame that reaches a also reaches b along that program, at a fixed cost in length, so the ratio is bounded below in every frame. Without such a program, a frame can be chosen that reaches a cheaply and b only expensively: put a long password in front of b and it becomes negligible. So exactly the comparisons that emulation underwrites hold from every standpoint.

**8.5 No equilibrium distribution.** The papers began from a proposal to weight universal structures by a random walk among them: from C, move to D with probability proportional to 4^(−d(C, D)), where d is the length of the shortest program from C to D (WS 1.10). This emulation chain is transient: it has no stationary distribution (WS 1.16), and neither has its quotient by renaming (WS 3.3). So no standpoint-free probability distribution over standpoints arises as an equilibrium of the dynamics; whether an unnormalized invariant weighting exists is open (13.2). *Proved* (cited).

**8.6 The papers' worldview.** OE turns these theorems into a thesis: "Every computable structure exists. From every standpoint each of them has some weight, but the only comparisons of weight that hold from every standpoint are the ones emulation fixes: which structure contains, or continues into, which. Every other magnitude \[…\] is the measure that one structure, a standpoint, casts over the rest. The emulation dynamics has no equilibrium distribution over standpoints, and every standpoint ranks itself first." Five commitments support it, each with a stated cost.

- **P1 Existence.** The structures that exist are exactly the partial computable functions, identified extensionally.
- **P2 No baggage.** Structures that differ by a computable renaming of outputs are the same structure, so what exists are orbits under renaming.
- **P3 Observers.** Some structures are observer-moments, individuated by their input–output dispositions. Which ones is left open.
- **The interface.** *Containment* (I1): m is contained in u at address q when u\_q is a renaming of m. *Succession* (I2): when an observer's inputs are its experiences, its successor after further experience r is its residual O\_r.
- **S The standpoint principle.** An agent is anchored at a frame, and that frame's measure supplies both its credence and its care.

**8.7 The category of universal machines.** RW studies the category whose objects are the universal structures and whose arrows are programs. A *symmetry* of it is an automorphism that keeps each arrow's program. RW's rigidity theorem says that every symmetry is a computable renaming of outputs, U ↦ σ∘U, applied to every universal structure at once. Its proof turns on the Myhill–Shepherdson theorem that effective operations are monotone and continuous. *Proved* (RW §§5–6, checked on paper for this document). So the category describes each universal machine up to renaming and pins down none exactly (RW Corollary 1). Nor does it prefer any: for each structural quantity RW examined, the best value is approached and never reached (RW §9).

**8.8 How computability enters the proofs.** The Coq development models a structure as a function from bit strings to optional outputs, with "no output" standing for undefined, and leaves the class of structures in play as a parameter K. Each theorem assumes only the closure properties of K that it states, and each property concerns members of K: containing the nowhere-defined structure; containing, with each member U, a structure that reads the bit 0 into U; containing, with a universal member U, the three structures of Theorem 12.2 built from it; or containing certain diagonals of members. The partial computable functions have every such property, so the theorems apply to the papers' setting without formalizing computability itself. A constructed example shows that the hypotheses used for the web of universal machines can hold together (Corollary 9.4).

## 9. One construction at two sizes

The cycle of Section 3 and the web of Section 8 look unrelated: three philosophical terms on one side, all computable functions on the other. They are the smallest and the largest instance of one construction. In both, things are reached from one another by *reading* a string of letters, and the arrows are the strings.

**Definition 9.1 (Reading, and its category of elements).** The strings over an alphabet A act *by reading* on a set X when a map res: X × A\* → X satisfies res(x, λ) = x and res(res(x, p), q) = res(x, pq). The *category of elements* of the action has the elements of X as objects. Its arrows x → y are the programs p with res(x, p) = y; composition runs one program after the other, and the identity is the empty program. An object is *universal* if it has an arrow to every object. *Coq:* `Elements`.

Three instances matter here.

- **The cycle.** One letter acts on the three terms L, N and G by the successor. Its category of elements is Cyc (Theorem 9.3).
- **The web of structures, 𝔈.** Two letters act on the partial computable functions by residuals, res(C, p) = C\_p. *Coq:* `MW`, on all functions, and `Web`, its full subcategory on a class of structures.
- **The web of universal machines, 𝒰.** The full subcategory of 𝔈 on the universal structures, studied in RW. *Coq:* `UTMWeb`.

**Theorem 9.2 (Shared structure).** In the category of elements of any reading action:

- (a) only identities are isomorphisms;
- (b) the *returns* of an object, its arrows to itself, form a free monoid. If p and pq are returns, so is q, and every return factors in exactly one way into *first returns*: nonempty returns that have no shorter nonempty return as a prefix;
- (c) the universal objects are the weakly initial ones, and a universal object with a nonempty return is not initial.

In any category:

- (d) an object with an endomorphism other than its identity is neither initial nor terminal;
- (e) if every object has one, the terminal presheaf, the whole as a concept, is not representable;
- (f) if every object has an arrow to every other, a functor that sends every endomorphism to an identity sends every arrow to an isomorphism.

*Checked:* `elements_iso_trivial`, `elements_iso_identity`; `ret_right_unitary`, `ret_factor`, `ret_factor_unique`; `weakly_initial_not_initial`; `endo_not_initial`, `endo_not_terminal`; `whole_not_representable_gen`; `collapse_connected`.

*Proof sketch.* (a) Programs compose by concatenation, and two strings concatenate to the empty string only when both are empty. (b) If p and pq both return x to itself, then reading q from x gives x again. The returns form a submonoid closed under this cancellation, and such a submonoid is freely generated by a prefix code (Berstel and Perrin 1985); the Coq proof establishes the unique factorization directly. (c) A universal object with a nonempty return has at least two arrows to itself, the empty program and that return, so it cannot have exactly one arrow to each object. ∎

**Theorem 9.3 (The cycle is a category of elements).** The functor from Cyc to the category of elements of the one-letter action that is the identity on objects and sends a path of length k to the program of k letters is full and faithful. *Checked:* `cyc_is_elements`.

**Corollary 9.4 (No first, no whole, no collapse except by forgetting).** In Cyc, every object has an arrow to every other object and a nonempty return, the round trip. The same holds in 𝒰 if the class of structures contains, with each member U, a structure that reads the bit 0 into U: a universal U reaches such a structure along some program p, and so returns to itself along p0 (OE §7). So:

- neither Cyc nor 𝒰 has an initial or a terminal object;
- the whole is representable in neither;
- in both, a functor that forgets returns makes all objects isomorphic.

*Checked:* for Cyc, Theorems 3.7 and 3.13 (`collapse`, `cyc_no_initial`, `cyc_no_terminal`, `whole_not_representable`); for 𝒰, `universal_returns`, `utm_no_initial`, `utm_no_terminal`, `utm_whole_not_representable`, `utm_connected`, `utm_collapse`. The hypothesis can be met: `utm_hypotheses_consistent` builds a class that satisfies it, contains the nowhere-defined structure, is closed under reading and has a universal member, so its web of universal machines is not empty.

In 𝔈, which is not strongly connected, the first two conclusions hold for another reason, provided the class contains the nowhere-defined structure. An initial object would reach that structure along some program p, and then also along p0, giving two arrows where there must be one. A terminal object would be reached from the nowhere-defined structure, so it would be that structure itself, which returns to itself along every program. *Checked:* `web_no_initial`, `web_no_terminal`, `web_whole_not_representable`.

For 𝒰 the corollary makes exact RW's remark that "if you keep only the fact that arrows exist, all UTMs collapse to a single point."

**9.5 Reading.** The system's architectonic and the papers' web are the smallest and the largest instance of one construction, and they share their decisive features. The system insists that the cycle must not be collapsed into identity, which is its difference from Spinoza (Theorem 3.7). RW finds the same in the web: universal machines are "all the same" only after the programs connecting them are forgotten. Returns are where both are richest. Each term of the cycle has one first return, the round trip. The returns of each universal machine form a free monoid generated by its first returns, and RW calls the lengths of these "a categorical fingerprint."

## 10. The orders are standpoints

Section 2 called the three orders three senses of "first", and Section 8 defined how a standpoint weighs everything from itself. On the cycle the two coincide exactly: weigh the three terms from one of them, and the result is the order that begins there. An order is what a standpoint looks like when there are only three terms.

**Definition 10.1 (Balanced frame measures).** The frame measure of C weighs each structure by the programs that lead to it from C, a program of length n weighing r^(−n). With k letters there are k^n programs of length n, so the nonempty programs together weigh k/(r − k). This equals 1, the weight of the empty program, exactly when r = 2k. That gives r = 4 for bits, the papers' choice (WS 8.1), and r = 2 for the cycle's single letter.

Balance means that the standpoint itself, reached by the empty program, weighs as much as everything reached by moving. It is the choice that makes the first two principles of Fichte's *Wissenschaftslehre* come out even (10.9).

**Theorem 10.2 (Frames on the cycle).** On the cycle with r = 2, the frame measure of a term t is

```latex
\mu_t(u) \;=\; \tfrac{8}{7}\cdot 2^{-d(t,u)}, \qquad d(t,u) \in \{0, 1, 2\},
```

where d(t, u) counts the generators from t to u.

- (a) It satisfies the renewal identity μ\_t = δ\_t + ½ μ\_s(t), the one-letter form of WS 2.2.
- (b) No other family of finite measures satisfies it.
- (c) Each μ\_t ranks the terms exactly as the order that begins at t: its first term weighs 8/7, its middle term 4/7 and its last term 2/7.
- (d) In each μ\_t exactly one term weighs at least 1, namely t.

*Checked*, with μ\_t given by its closed form in units of 1/7: `cycle_renewal`, `cycle_renewal_unique` (among families valued in multiples of 1/7), `cycle_renewal_unique_Q` (among rational-valued families), `orders_are_frames`, `frame_first_only_itself`. That the closed form is the sum over programs, and (b) for real values, are *Proved* below.

*Proof.* The programs from t to u have lengths d(t, u) + 3j for j = 0, 1, 2, …, so μ\_t(u) = 2^(−d) Σ\_j 8^(−j) = (8/7)·2^(−d). For (b), apply the identity three times around the cycle: μ\_t = δ\_t + ½δ\_s(t) + ¼δ\_s(s(t)) + ⅛μ\_t, which determines μ\_t when its values are finite. ∎

**Corollary 10.3.** No term is ranked first by every standpoint: each standpoint ranks itself above every other term. *Checked:* `each_frame_ranks_itself_first`.

**Theorem 10.4 (The cycle's whole has a weighting that no standpoint casts).** The cycle's emulation chain, the walk that moves from t to u with probability proportional to 2^(−d(t, u)), which is WS 1.10's chain with the balanced base for one letter (Definition 10.1), is P(t, u) = μ\_t(u)/2, since μ\_t is proportional to 2^(−d(t, ·)) and has total weight 2. Its rows and its columns sum to 1, so the uniform distribution is its stationary distribution. Normalized, the average of the three frame measures is the uniform distribution, and it is the frame measure of no standpoint. *Checked:* `cycle_chain_rows`, `uniform_stationary`, `no_frame_is_uniform`, with P in units of 1/14.

*Reading.* The system's three orders are the three standpoints of the cycle. Each term is first from itself, which is Section 2's three senses of "first", and the Latin square of Theorem 3.5 says that three standpoints rank three terms in three different ways. And on the cycle the whole has a canonical weighting that no standpoint casts: a finite model of the thesis that the whole is a concept and not an object (Theorem 3.13).

In the full web the same pattern holds, and not as an effect of symmetry: the web's only symmetries are renamings (8.7).

**Theorem 10.5 (Each frame is first, and only in its own measure).** For every universal C, μ\_C({C}) ≥ 1 ≥ μ\_C(everything other than C), and μ\_C({D}) < 1 for every structure D other than C. *Proved* (WS 2.6 and the proof of WS 4.7).

*Proof.* The empty program gives C weight 1. The nonempty programs weigh exactly 1 in all. Along nonempty programs, C reaches both the nowhere-defined structure and a constant one, which cannot both be D, so D receives strictly less than 1. ∎

**Corollary 10.6 (No standpoint is first for all).** For distinct universal structures U and V, μ\_V ranks V strictly above U. *Proved:* by Theorem 10.5.

**Corollary 10.7 (The We is an I).** A *join* of frames reads a codeword from a prefix-free code and then behaves as the frame the codeword names. It represents any rational mixture of their measures on total structures, up to normalization, and it is itself a frame (WS 7.4). So it ranks itself first, and no compound of standpoints is a view from nowhere. *Proved:* WS 7.4 with Theorem 10.5.

**Proposition 10.8 (Only arrows are absolute).** μ\_C({a}) is the weighted size of the representable functor 𝔈(C, −) at a: the sum of 4^(−|p|) over the arrows p from C to a. The invariance bound (WS 2.3) is precomposition with an arrow, and the lower bound of Theorem 8.4(1) is postcomposition. Both act injectively on programs and add a fixed length. *Checked* for the combinatorial core: `compose_after`, `compose_after_inj`, `compose_before_inj`. The measure statements are *Proved* (WS 2.3, 2.9).

Read this way, Theorem 8.4 says that the comparisons shared by every representable are exactly the ones that arrows induce. What every standpoint shares is the category; what each adds is a measure on it.

**10.9 Reading: Fichte's first principles, computed.** In the web every structure casts a measure, and every frame can serve as a standpoint; each frame weighs itself at least as much as the rest of the world together (Theorem 10.5). Fichte's first two principles become a computation. The empty program gives the I weight 1: the I posits itself. When r = 2k, all nonempty programs together weigh exactly 1 as well: the I posits a not-I, in balance with itself. So the not-I weighs at most 1, and less for a universal machine, since some nonempty programs return to the I. A frame's weight on itself is that 1 plus what its returns add, and RW §9 argues that the total lies strictly between 1 and 3/2. The 1 comes from the empty program, which no return supplies. Self-consciousness is not reflection (Proposition 6.6).

## 11. Why containment cannot close the cycle

The papers build every answer from three ingredients, and each is one of the system's firsts. Read with the papers' own roles, the cycle's three arrows become three relations between structures. Two of them are containment; the third cannot be, and the cycle closes only there.

**11.1 Three ingredients, three firsts.**

| Order | First | In the papers | Status there |
| --- | --- | --- | --- |
| Being | existence | Every partial computable function exists, identified extensionally (P1) | A postulate. "Existence has no degrees" (OE §4) |
| Grounding | validity | The emulation facts: residual relations and the comparisons they fix, the same from every standpoint (Theorem 8.4) | Theorems from definitions |
| Knowing | selfhood | The standpoint: an agent anchored at a frame, whose measure supplies its credence, care and choice (S) | A postulate. Nothing in the mathematics supplies it (OE Theorem I) |

Each is underivable from the other two, as Proposition 2.6 requires. P1 is not a theorem: existence has no degrees, while every weight depends on a standpoint (WS 2.8). The emulation facts hold from every standpoint, so no choice of standpoint makes them. And no standpoint is selected by the emulation dynamics, which has no equilibrium distribution, or by self-selection, of which every frame is a fixed point (OE Theorem I). *Reading:* that the three ingredients are the three firsts is an identification, not a theorem.

**11.2 The roles.** *Reading.* WS §3.4 assigns structures four roles, three of which match the system's three terms.

- *The logical:* substrates, the universal structures, which contain every structure as a residual.
- *Nature:* universes, the total structures.
- *Spirit:* observer-moments (P3), and the agents who anchor at frames (S).

The fourth role, the frame or anchor, is "a substrate used as the origin of a measure" (WS §3.4), so a frame is itself a logical structure. What makes a substrate a frame is that an agent anchors there, and the joint system places that act in spirit. With these roles, the cycle's three generators read as follows.

- *f, the logical into nature.* Every universe is a residual of every substrate. This is containment.
- *g, nature into spirit.* Observers are contained in universes, by the interface I1. This is containment.
- *h, spirit into the logical.* An agent anchors at a frame: it takes up a substrate as its standpoint. This is not containment.

**Theorem 11.3 (No return to the universal).** If the class of structures contains the nowhere-defined structure, no universal structure is a residual of a total one. *Checked:* `no_universal_from_total`.

*Proof.* Every residual of a total structure is total (WS 3.4), and no universal structure is total, since it contains the nowhere-defined structure (WS 1.7). ∎

**Theorem 11.4 (The cycle does not close by containment).** If the class contains the nowhere-defined structure, no functor from Cyc into the web of structures sends L to a universal structure and N to a total one. *Checked:* `cycle_not_by_containment`.

*Proof.* The functor sends the path from N through G to L to a program leading from the image of N to the image of L: a universal structure reachable from a total one, against Theorem 11.3. ∎

**Corollary 11.5 (Spirit is where containment fails).** Let the class contain the nowhere-defined structure, the logical be universal and nature total. Whatever nature contains is total and contains nothing universal; whatever contains a universal structure is not contained in nature. So g and h are not both containment: if spirit is contained in nature, h is not containment, and if spirit contains the logical, g is not. *Checked:* `spirit_breaks_containment`.

*Reading.* Containment can carry the logical into nature and nature into spirit, but it cannot carry anything back to the logical. The cycle closes only where an agent takes up a standpoint, an act that no residual relation supplies. This is the joint system's exact form of the thesis that the Absolute returns to itself through spirit.

*Diagram: Containment never leads back to the logical (the web · containment, anchoring and simulation)*

If either dashed arrow were containment, a total structure would contain a universal one: directly in the case of simulation, and through g in the case of anchoring. Theorem 11.3 rules this out.

**11.6 The closing arrows in the papers' own text.** The three closing arrows of Theorem 3.10 have counterparts in OE's answers, though for being the counterpart runs against f. *Reading.*

- *Grounding closes when spirit knows the logical.* OE §11 says the emulation facts "are known alike from every standpoint; they are the absolutely objective part of knowledge." This is the logical, having passed through nature and spirit, knowing itself.
- *Being closes when the logical returns into nature,* which the system reads as technology (6.14). In the web this return is not the generator f, the containment of every world in the logical. It runs the other way, from a world to a universal structure, and it is simulation. A world can simulate a universal machine, a total structure encoding, step by step, the configurations of a universal Turing machine, but it cannot contain one (WS 3.4–3.5; OE Proposition 3.1; Theorem 11.3).
- *Knowing closes when the knower finds itself as a natural being* (6.8). In the web an observer-moment is contained in a world (I1). A standpoint finds itself otherwise: "every standpoint is a frame, and so a structure among the rest" (OE §12), and no frame lies inside a world (Theorem 11.3).

**11.7 Connectives and the interface.** *Reading.* The three connectives of Section 2.5 appear in the papers. Grounding's *because* is emulation. Being's *after* is succession under the stream interface (I2). Knowing's *from* is the measure that a standpoint casts. Containment (I1) and succession (I2) are the same mathematical relation, the residual, read through different interfaces. The interface is what keeps *because* apart from *after*; that is why "'absolute' in the thesis means standpoint-free, not interface-free" (OE §3). The papers' proofs of the interface's costs (WS 3.4–3.6), that no universe contains a substrate and that re-encoding moves distances, make exact the system's warning that the genetic fallacy mistakes *after* for *because*.

**11.8 The modes in the web.** *Reading.* Proposition 4.1 says an irreducible appears in a foreign order only in that order's mode. In the web the table reads:

|  | In grounding | In being | In knowing |
| --- | --- | --- | --- |
| **Validity** | first | a fact: universal structures simulated in worlds (WS 3.5) | a certainty: every standpoint's measure obeys the emulation bounds (Theorem 8.4) |
| **Existence** | a concept: the class of partial computable functions | first | a certainty: every structure has positive weight from every standpoint (WS 2.4), and the standpoint itself weighs at least 1 |
| **Selfhood** | a concept: a frame, as one universal structure among others | a fact: observer-moments contained in worlds (I1) | first |

**11.9 The six aporias, refuted in the web.** The papers' negative theorems refute the six demands of Proposition 4.3.

| Aporia | The demand in the web | Refuted by |
| --- | --- | --- |
| 1. Validity from being | Read the universal off a world by containment, or treat emulation distances as physical | No universe contains a substrate, and a world can only simulate one (WS 3.4–3.5; Theorem 11.3). Distances depend on the encoding (WS 3.6). |
| 2. Selfhood from being | Find the standpoint as a part of a world, or settle by emulation facts which structures are observers | Theorem 11.4 and Corollary 11.5. WS and OE leave the observer predicate open, and by Rice's theorem no algorithm decides from a program whether it computes an observer-moment, unless the predicate is trivial. |
| 3. Existence from grounding | Derive from the web which world exists, or why this one | P1 is a postulate. "Nothing is something": the nowhere-defined structure is one that every substrate contains (OE §4; WS 1.7). A structure's weight ranges from at least 1/4 to nearly 0 across frames (WS 2.8), so no frame-free reason favours any world. |
| 4. Selfhood from grounding | Derive a privileged standpoint: a canonical frame, or a self-location | The dynamics has no stationary distribution, and every frame is a fixed point of self-selection (OE Theorem I). The web picks out each universal machine only up to renaming, and no best one was found (RW). Corollary 10.6. |
| 5. Existence from knowing | Treat a standpoint's weights as degrees of reality, or one standpoint as all there is | Existence has no degrees, while weights vary across standpoints (OE §4; WS 2.8). Every standpoint gives every structure positive weight (WS 2.4). No standpoint computes its own measure (Proposition 12.8), so what is in itself is never known completely. |
| 6. Validity from knowing | Obtain frame-free comparisons from the standpoints' measures, or make the emulation facts features of one's own frame | Only emulation comparisons hold in every frame, and frame-free orderings are degenerate (Theorem 8.4). |

*Reading.* The papers present their negative results one at a time. The system predicts how many there are and where they fall: three firsts, each demanded in two foreign orders. In turn, the papers give each aporia a quantitative form, a construction that shows exactly how the demand fails: a password frame that makes any structure negligible, a frame that ranks itself first, a world that simulates what it cannot contain.

## 12. Rigidity and the diagonal

Two questions remain about the web as a whole. Can its standpoints be told apart, or are they interchangeable as the cycle's terms are? And what does the web prove about totality, the question behind Propositions 5.5 and 5.13? The answers are rigidity and the diagonal.

**Theorem 12.1 (Two symmetry groups).** (a) The automorphisms of Cyc are its three rotations, which act transitively on the terms. (b) The symmetries of 𝒰, the automorphisms that keep each arrow's program, are exactly the output renamings U ↦ σ∘U, for σ a computable permutation of bit strings. A renaming other than the identity fixes no universal machine. Automorphisms that may change programs include more, such as flipping every input bit (RW §10). For (a), that rotation is an automorphism of order 3 is *Checked* (`rot`, `rot_fully_faithful`, `rot_order_three`), and that there are no others is *Proved* (Theorem 3.9). (b) is *Proved* (RW §§5–6, checked on paper for this document).

*RW's Step 4, written out.* RW's proof turns a symmetry F into an effective operation Λ with F(\[⊥; V, θ\]) = \[⊥; F(V), Λ(θ)\] for every finite table θ, where \[⊥; V, θ\] is the machine with no output at the root, V below the bit 0 and θ below the bit 1. Step 4 says in one sentence that the inverse symmetry gives an inverse for Λ and that continuity makes Λ(θ) finite. In full: the same construction for F⁻¹ gives an effective operation Λ′ with Λ′(Λ(θ)) = θ and Λ(Λ′(χ)) = χ for all finite tables θ and χ. Since Λ′ is monotone and continuous and θ is finite, some finite χ contained in Λ(θ) already has Λ′(χ) = θ, and then Λ(θ) = Λ(Λ′(χ)) = χ is finite. So the argument is correct.

**Theorem 12.2 (The triad in the web).** Fix a universal structure U in the class. Let T\_L, T\_N and T\_G print three different strings on the empty input, read the bit 0 into the next machine of the cycle (T\_L to T\_N to T\_G to T\_L), and read the bit 1 into U. Suppose the class contains T\_L, T\_N and T\_G, as the partial computable functions do.

- (a) T\_L, T\_N and T\_G are universal and pairwise distinct, and sending a path of length k to the program 0^k is a faithful functor from Cyc into the web.
- (b) No symmetry of the web sends T\_L to T\_N.

*Checked:* `tri_universal`, `tri_distinct`, `tri_functor`, `tri_faithful`, `tri_rotation_not_symmetry`.

**Theorem 12.3 (One standpoint fixes a symmetry).** A map that commutes with reading between universal machines is determined by its value at any one of them. So no symmetry sends a universal machine to a different one that shares a universal residual with it at the same program. *Checked:* `symmetry_fixed_by_one`, `shared_child_rigid`. RW §4 states the first part.

*Proof.* Let F commute with reading and fix U. Every universal V is U\_p for some p, so F(V) = F(U\_p) = F(U)\_p = U\_p = V. For the second part, suppose F sends m to m′ and both read p into the universal u. Then F(u) = F(m\_p) = F(m)\_p = m′\_p = u, so F fixes u, hence everything, hence m = m′. ∎ Part (b) of Theorem 12.2 follows, since T\_L and T\_N share the residual U at the program 1.

**Proposition 12.4 (Peirce in the web).** The two-place relation "U emulates V" holds between every pair of universal machines, so every permutation of them preserves it. The three-place relation "U reads the program p into V" is preserved only by renamings. *Proved:* the first part is universality, and the second is Theorem 12.1(b), since a symmetry of 𝒰 is exactly a bijection of the universal machines that preserves the three-place relation.

**Theorem 12.5 (Indiscernible up to names).** Two universal machines satisfy the same parameter-free statements about the web, in the infinitary logic of RW §4, exactly when one is a renaming of the other. *Proved* (RW §§4–5, which make Scott's isomorphism theorem concrete and combine it with rigidity).

*Reading.* The bare cycle cannot tell its terms apart: whatever holds of L in the cycle holds of N, since rotation is a symmetry. So the identity of indiscernibles fails for it, and the system had to supply the terms' difference as content. Placed in the web as three distinct universal machines, the triad becomes rigid. Each term is fixed up to names by its relations to everything else, and no symmetry rotates it. The difference itself is still supplied: T\_L, T\_N and T\_G are built alike except for the string each prints on the empty input, and with equal strings they would coincide. What the web adds is that a difference supplied at one place cannot be rotated away (Theorem 12.3). The placement reads all three terms as universal, unlike the roles of Section 11, under which no functor from Cyc exists at all (Theorem 11.4).

This is the thesis that determinacy is relational, in exact form. Peirce's point appears as well: the program, the third place of the emulation relation, is what individuates, and the relation's two-place shadow individuates nothing. If renamings count as no difference, as the papers' postulate P2 says, the web satisfies Leibniz's identity of indiscernibles. So there are two ways to have no first. The cycle has none because rotation interchanges its terms. The web has none although its only symmetries are renamings, which P2 counts as no difference.

Now the diagonal. Lawvere's theorem (Theorem 5.12) has two faces in the web.

**Theorem 12.6 (Universality forces partiality).** Suppose the class contains, with each member V, the structure s ↦ 1·V(ss), which prefixes the bit 1 to V's output on the doubled input and is undefined where V(ss) is. Then each universal member U emulates s ↦ 1·U(ss) at some program a, and U is undefined at the input aa for every such a. *Checked:* `diag_fixed_undefined`, `universal_is_partial`, both derived from `lawvere_witness`.

**Theorem 12.7 (No universe of all universes).**

- (a) Suppose the class contains, with each total member V, the total structure s ↦ 1·V(ss). Then no total member of the class has every total member among its residuals. *Checked:* `no_universe_of_universes`, from `lawvere_witness`.
- (b) Suppose the class contains, with each total member V, the total structure that prints 1 on an input 1s when V(s0s) = V(s1s), and 0 on every other input. Then no total member contains every total member up to renaming, the papers' containment (I1). *Checked:* `no_universe_of_universes_renaming`.

*Proof.* Let φ(s, p) = U(ps). If U emulates g(s) = f(U(ss)) at a program a, then φ(s, a) = f(φ(s, s)) for every s, and at s = a this gives f(U(aa)) = U(aa). In Theorem 12.6, f prefixes a 1 and leaves "undefined" undefined, so its only fixed point is "undefined". In 12.7(a), f has no fixed point at all. Part (b) needs another diagonal, since a renaming can undo any fixed change of outputs but not a change in which outputs are equal. If some residual U\_p were an injective renaming of the structure in (b), compare U(p0p) with U(p1p): if they are equal, the structure prints 1 at 1p and 0 at 0p, so their images differ; if they differ, it prints 0 at both, so their images agree. Either way there is a contradiction. ∎

Part (a) is the classical diagonal argument that no total computable function enumerates all the total computable functions, carried over to residuals. Theorem 12.6 yields the first half of WS 1.7 (and OE Lemma 1(d)), that universal structures are partial; what is new is that it comes from Lawvere's theorem.

**Proposition 12.8 (No standpoint computes its own measure).** For every frame C, no algorithm computes the weight μ\_C of a structure to arbitrary precision from an index of that structure. *Proved* (WS 4.7 and OE 11.1, by the Rice–Shapiro theorem, which strengthens Rice's theorem). Rice's theorem can be derived from Kleene's recursion theorem, an instance of Lawvere's theorem (Yanofsky 2003).

*Reading.* The system's Proposition 5.5, that no totality enumerates its own determinations, has two computational faces. A universal structure contains every structure, so it must contain nothing as well: the nowhere-defined structure is among its residuals (WS 1.7; OE §4, "nothing is something"). This is the beginning of Hegel's logic in computational form: the being that holds every determination in prospect is no determination yet, and passes into nothing. And a universe that contained every universe would be a totality of its own determinations, which Theorem 12.7 rules out. The totality of universes is not a universe, and substrates are partial for the same reason.

The understanding's proof of its own limit (Proposition 5.13) has its face in Proposition 12.8. And condition C5 holds in the web: for every frame, the answer to "here is something you left out" is its own measure, and for every universe it is some other universe.

## 13. The whole, recognition and the We

Section 7 showed that in the cycle the whole is a concept and not an object. The same holds in the web, where it has a sharper edge: any weighting of all standpoints that the emulation dynamics leaves invariant would have to be infinite, and so no standpoint casts it. This section then turns to how standpoints meet: recognition, objectivity, and the compound standpoint of a We.

**Theorem 13.1 (The whole is not a standpoint).**

- (a) Under the hypothesis of Corollary 9.4, the web of universal machines has no initial object and no terminal object, and its terminal presheaf, the whole as a concept, is not representable. *Checked:* `utm_no_initial`, `utm_no_terminal`, `utm_whole_not_representable`.
- (b) Every nonzero invariant measure of the emulation chain, or of its quotient by renaming, has infinite total mass. So it is proportional to no frame measure, since a frame measure gives the universal structures finite total weight, at most 2. *Proved:* a finite invariant measure, normalized, would be a stationary distribution, which WS 1.16 and 3.3 exclude.

**13.2 The whole's own weighting.** The first item on OE's list of findings that would refute or revise it is a σ-finite invariant measure of the chain, unique up to scale: "a magnitude cast by no standpoint" (OE §13). By Theorem 13.1(b), such a measure, if it exists, is no standpoint's measure, though it would weight standpoints canonically (OE §4). It would not contradict OE's Theorem I, but it would undercut the third sentence of OE's thesis, that every other magnitude is cast by a standpoint. In the joint system it has a place ready for it: the whole's own weighting, a concept that no object represents (Theorems 3.13 and 7.2). On the cycle such a weighting exists and is uniform (Theorem 10.4). In the web its existence is open (Section 15.5). *Reading.*

**13.3 A monadology without a supreme monad.** The Absolute as subject (Proposition 7.1) has an exact image in the web. Every standpoint contains the whole web, itself included, and returns into itself through others along a free monoid of returns (Theorem 9.2). No standpoint is the whole (Theorem 13.1). So the web is a monadology without a supreme monad. Each monad mirrors the universe exactly, which is universality, and does so from its own point of view, which is its measure. There is no monad of monads: no standpoint is first for all (Corollary 10.6), the dynamics has no stationary distribution, and every join ranks itself first (Corollary 10.7). The harmony among the monads is not established in advance by God. It is logical: "to choose is to settle that function's output everywhere at once" (OE §8). The system's correction of Spinoza carries over to Leibniz: the Absolute is not a supreme object (6.15), and so not the highest monad, but the self-returning activity of the whole. *Reading.*

**Proposition 13.4 (Recognition is a round trip).** *Any two universal machines emulate each other, and a round trip through another universal machine is never the identity. The round-trip cost ρ(C, D) = d(C, D) + d(D, C) bounds how far the two frames can disagree: each shares every comparison the other makes with a margin above 4^ρ. Measured between orbits under renaming, the cost is zero exactly when C and D are renamings of each other.*

*Demonstration.* Emulation in both directions is universality. Two programs compose to the empty program only when both are empty (Theorem 9.2(a)), and the outbound program to a different machine is nonempty, so a round trip is never the identity. The bound on disagreement follows from invariance (WS 2.5), and the zero-cost case from the orbit version of the distances (WS 3.2). ∎ *Proved.*

*Reading.* In recognition each self-consciousness finds itself in the other (6.8). In the web each standpoint finds the other inside itself, and the detour through the other never returns as the identity. That is the cycle's rule (Theorem 3.6), now for pairs of standpoints, and the cost of the detour is how far apart the two may remain. The system defines truth as what holds for any judge. In the web objectivity comes in grades. It is absolute for the emulation facts, which hold for every standpoint (Theorem 8.4). Among standpoints that recognize each other within ρ bits, it extends to every comparison with a margin above 4^ρ (OE §11).

**Proposition 13.5 (The We).** *A join of frames represents any rational mixture of their measures, up to normalization and exactly on total structures, and it is itself a frame, so it ranks itself first. Frame measures are not closed under mixtures. A compromise between agents couples their measures with their values, and averaging the measures and the values separately can reverse a unanimous preference.* *Proved* (WS 7.2–7.5; Corollary 10.7).

The reversal is easy to see. Two agents weigh two states. Agent 1 gives them weights 0.9 and 0.1, agent 2 gives 0.1 and 0.9. Policy A pays agent 1 one unit in the first state and agent 2 one unit in the second; policy B pays each of them 0.6 in both. Each agent expects 0.9 from A and 0.6 from B, so both prefer A. Average the weights and the payoffs separately, and A is worth 0.5 while B is worth 0.6: the average reverses a unanimous preference (WS 7.3). The exact compromise, the average of the two agents' expected values, keeps A ahead, 0.9 to 0.6.

*Reading.* The We is an I, as in Hegel's "I that is We and We that is I". A compound standpoint is a standpoint, with its own self-preference, and not a view from nowhere. Ethical life, in Hegel's sense, is freedom made actual in institutions where persons are at home. In the papers, likewise, a coalition acts on a measure paired with utilities that vary from world to world. It does not, in general, act on a common prior and a common value taken separately, since the utility weights are constant across worlds only when the agents' measures are proportional (WS 7.2).

Recognition without border (6.11) is a claim about form, and the papers confirm it as frame-free. Every occurrence has positive weight from every standpoint, and an improvement that harms no one is better from every standpoint (OE 8.1, 9.1). The papers add that no form fixes the exchange rates between worlds unrelated by emulation (OE 9.2), so impartial weight across such worlds is adopted, not given. The two claims are compatible, because one concerns who counts and the other how much.

**13.6 Credence and care.** One of OE's commitments, with a stated normative cost, is that credence and care come from one measure (S). It is the system's remark that knowing includes willing, "since both are the self determining itself" (Section 2). So the system gives S a rationale. OE's concession that S might split in two (OE §13) is, in another key, the concession that sentience and sapience might have unrelated realizations (Section 7.6, objection 7). *Reading.*

**13.7 Oversight, again.** Every standpoint ranks itself at least as high as everything else together (Theorem 10.5). So its own importance is the one comparison a standpoint cannot be trusted to make alone. This adds a reason from measure to the reason from Löb's theorem (7.7) for oversight from other standpoints. *Reading.*

## 14. Time, history and the two grades of selfhood

The web gives the system's claims about time and history an exact form, and it settles a question that Sections 2 to 7 leave open: how the act of thinking and the standpoint of experience can both be first in knowing.

**14.1 Time.** OE §7 reads time as the order of reading. Along an experience history, the moment after experience r is the residual O\_r, and "later" is the prefix order on histories. The arrow of time is the asymmetry of reading: a present fixes each of its futures, given the experience that leads there, and none of its pasts, since different pasts can continue into the same structure (OE Lemma 1(f)). The system adds a second asymmetry, the direction of the cycle: a reversed order is not an order (Theorem 3.8). The web has both. Determination runs forward, and mediation runs one way.

**14.2 Duration.** Padding the input encoding doubles every emulation distance and can reverse trade-offs across time (OE 3.2 and 7.2). So duration, like every other magnitude, belongs to knowing. Only the order of succession is fixed, once the interface is.

**Proposition 14.3 (History in the web).** *A structure with finitely many residuals, such as a finite-state machine, repeats under any constant input. Universal structures have infinitely many residuals, and experience is input.*

*Demonstration.* If a structure has finitely many residuals, reading a fixed bit is a map from that finite set to itself, so by Theorem 6.13(a) its history repeats. Universal structures emulate infinitely many distinct structures, so they have infinitely many residuals (WS 5.10). Under the interface I2, an observer's experiences are its inputs. ∎ *Proved.*

*Reading.* Theorem 6.13 showed that an endless, non-repeating history needs inexhaustible content or input from outside. Both supports are present in the web.

**14.4 Complete in form, endless in content.** The totality does not change: "becoming is not a process in the totality, which is timeless" (OE §7). Its realization along almost every path never settles, since the emulation walk is transient (WS 1.16). This is the history of Proposition 6.12: complete as a principle and endless as realization.

**14.5 Anticipation.** Conditioning on the routes that reach an observer predicts pure noise, and the rule that can predict regularity depends on the standpoint (WS 4.8 and 4.10; OE §5). So, under the two rules the papers consider, the expectation that the future will resemble the past comes from the standpoint. This is Kant's answer to Hume, computed: the form of expectation is the subject's contribution. The system adds Hegel's correction, that not everything is the subject's contribution, since the emulation facts hold for every standpoint. *Reading.*

**14.6 Two structures within knowing.** Proposition 2.6 describes the first of knowing in two ways: as the act of thinking or judging, and as selfhood, whose first grade is the standpoint of experience. Two firsts of one order must be one (Theorem 4.4(a)), and the system says the descriptions "do not compete". But its own bat feels without judging: it has the standpoint without the act. Taken literally, this is a gap: the identification holds only if the act of thinking is read broadly enough to include feeling. The papers distinguish two structures that the identification runs together.

- An *observer-moment* O (P3), whose experiences are its inputs (I2). It is the root of its own tree of continuations r ↦ O\_r, so it is first in its own experience, and under I1 it can be a residual of a world.
- The *frame* at which an agent anchors (S). It is first in its own measure (Theorem 10.5), its measure supplies the agent's credence, care and choice, and it is a residual of no world (Theorem 11.3).

**Proposition 14.7 (Two grades, two firsts).** *The two grades of selfhood are the firsts of two different structures within knowing. Sentience is the first of a tree of experience; sapience is the first of a measure. That two firsts of one order are one applies to each structure separately, not across them.* *Reading*, resting on Theorems 10.5 and 11.3.

**14.8 Consequences.** Five follow.

- *The gap closes by restating the first of knowing, not by identifying the grades.* The act of thinking is first in judgment, that is, in credence and care. The standpoint of experience is first in experience.
- *The grades come apart, as the bat shows.* An observer-moment can be contained in a world without any anchor, and a frame can serve as an anchor without being contained in any world.
- *Objection 7's concession becomes precise* (Section 7.6). Sentience and sapience can have different realizations: an observer-moment contained in a world is total, and a frame is universal. But an agent's anchoring relates them, so selfhood remains one irreducible, with two firsts in two structures.
- *The hard problem gains an exact model.* Proposition 6.4 concerns sentience, and one observer-moment is both a residual of a world, a fact in being, and the root of its own tree of continuations, first in experience. That is one structure in two orders, as 6.5(c) says. For sapience the separation is sharper: a frame is a residual of no world, so the standpoint of judgment is no fact of any world and can only be simulated in one.
- *Criteria, not verdicts, is borne out* (Proposition 7.5). Emulation facts do not settle which structures are observers, and by Rice's theorem no algorithm decides from a program whether it computes an observer-moment, unless the observer predicate is trivial. Criteria remain possible; verdicts do not follow from emulation.

## 15. What is proved, what is posited, and what is open

The system claims completeness of form. This section says exactly what that claim rests on: where each of the eighteen problems is resolved, which claims are theorems and which are commitments or readings, where the system is weakest, and what would refute it.

**15.1 The eighteen problems, resolved.**

| Problem | Resolution | Where |
| --- | --- | --- |
| K1 The thing in itself | Existence, first in being and certain in knowing, plus the inexhaustibility of determination. Nothing is unknowable; nothing is known completely. | 6.7 |
| K2 The underived categories | Derived from determinacy as such, beginning with pure being. Where Hegel's derivations are adopted, they carry the claim. | 2, 5 |
| K3 Sensibility and understanding; nature and freedom | The common root is determinacy with its three moments. Nature is the concept in externality, freedom the concept for itself, and life joins them. | 2.3, 6.3, 4.6 |
| F1 The check | Existence present in knowing as certainty. | 6.7 |
| F2 The circle of self-consciousness | Selfhood is the first of knowing, not an object reached by reflection. The 1 that makes a frame first in its own measure comes from the empty program, not from its returns. | 6.6, 10.9 |
| S1 The origin of the finite | No fall. Particularity is one of the Absolute's own moments, and the order of being is the Absolute in that moment. That a given finite thing exists is factical. | 2.3, 2.4, 5.10 |
| S2 The indivisible remainder | In any world with contingency, grounding contains givens it does not ground: the remainder is explained, not merely suffered. | 5.8–5.10 |
| S3 The *that* and the *what* | Pure being is the emptiest *what*; existence is the *that*, first in being, underivable in grounding and undeniable in knowing. | 2.6, 4.1, 5.8 |
| H1 The beginning | The direction of each transition comes from its content; its occurrence is the act of thinking, knowing within grounding. | 5.1, 3.10 |
| H2 The passage to nature | The logic derives the concept of its own outside; nature is not produced by the Idea. | 5.16–5.18 |
| H3 Contingency and Krug's pen | Particular contingents are given, not derived; reason shows why there must be such givens wherever there is contingency. | 5.8–5.10, 5.17 |
| H4 Closure and history | Complete in form, endless in content. | 6.12–6.13, 14.3–14.4 |
| P1 The existing individual | Selfhood is first in knowing, and the system ends by handing itself to a reader. | 4.3, 7.7 |
| P2 Material life | The order of being is first in its own respect, and second nature must become transparent. | 6.10 |
| P3 Formal limits | Determinacy is indefinitely extensible, the understanding proves its own limit conditionally, reflection has no last step, and the classical diagonal arguments are one theorem. | 5.5–5.15, 12.6–12.8 |
| P4 Ancestrality | Objective, not correlationist, idealism: the correlate of being is logical form. | 6.2 |
| P5 The sciences of nature | Philosophy derives only nature's form, mathematical, lawful, contingent and historical, with evolution taken in. | 6.1–6.3 |
| P6 New forms of spirit | Machines as the logical returning into nature, with criteria for both grades of selfhood and no verdicts. | 7.4–7.5, 14.8 |

**15.2 The main claims and their status.** The labels are those of the opening: *Checked*, *Proved*, *Posited*, *Reading* and *Outside*. A label records what the claim becomes, not whether the mathematics around it is checked; many readings rest on Checked theorems, which the second column names.

| Claim | Formal counterpart | Status | Where |
| --- | --- | --- | --- |
| At least three orders | A cycle that runs one way needs three terms; Peirce's reduction | Checked (Peirce partly Proved) | 3.12 |
| No fourth order | A four-term cycle satisfies every structural theorem | Posited | 3.12 |
| One cycle, three orders, a Latin square | The free category on three terms, with orders as functors | Checked | 3.5 |
| The cycle runs one way | Reversed readings skip a mediation | Checked | 3.8 |
| No order is privileged | Rotation carries each order to the next | Checked | 3.9 |
| Three irreducibles | Firsts as initial objects; the terms are pairwise non-isomorphic | Posited (the terms: Checked) | 2.6, 3.6, 4.2 |
| Modes of appearance | Foreign firsts as non-initial images | Posited | 4.1–4.2 |
| The six aporias are failed reductions | Left adjoints preserve initial objects | Checked | 4.4 |
| Indeterminacy is determinate | A middle truth value in the Sierpiński topos | Reading, on a Checked theorem | 5.3 |
| No totality of determinations | Powerset has no initial algebra; Cantor and Russell from Lawvere's theorem | Checked, given the premise of 5.5 | 5.5–5.6 |
| The limit of sufficient reason | Modal collapse, with three independent premises | Checked | 5.8–5.9 |
| Existence is not a real predicate | Existence as a left adjoint | Reading, on a Checked theorem | 5.9 |
| The understanding proves its own limit | Löb, and Tarski in abstract form, Checked; Gödel and the diagonal lemma cited | Proved | 5.12–5.14 |
| The Idea's concept of its outside | Galois connection and indiscernibility Checked; Löwenheim–Skolem cited | Proved | 5.16–5.17 |
| Nature is mathematical; objective idealism | Points of a cohesive space; satisfaction mentions no knower | Reading | 6.1–6.2 |
| The hard problem is an aporia of orders | A reduction of knowing to being would identify their firsts | Reading | 6.4 |
| Three consequences that could fail | Empirical tests | Outside | 6.5 |
| Self-consciousness and the check | The generic element; existence as certainty | Reading | 6.6–6.7 |
| Evil, second nature, recognition without border | Normative and historical | Outside; the form of evil: Reading | 6.9–6.11 |
| History needs inexhaustible content or outside input | Finite principles without input repeat | Reading, on a Checked theorem | 6.12–6.13 |
| The whole is a concept, not an object | No initial or terminal object; the terminal presheaf is not representable; Yoneda is fully faithful | Checked | 3.13, 7.2 |
| The Absolute as subject | Rotation, and self-representation without loss that never exhausts | Reading, on Checked theorems | 7.1–7.2 |
| Speculative completeness | Condition by condition | C5 for diagonals Checked; C3 Proved; C1 and C5 for form Posited; C2 and C4 Reading | 7.3 |
| Criteria, not verdicts, for machine selfhood | Evidential | Outside | 7.5 |
| One construction at two sizes | Categories of elements of reading actions | Checked | 9.2–9.4 |
| The orders are the cycle's standpoints | Frame measures on the cycle | Checked | 10.2–10.4 |
| Each frame is first exactly in its own measure; the We is an I | WS 2.6, 4.7 and 7.4 | Proved | 10.5–10.7 |
| Only arrows are absolute | WS Theorem A; its injections Checked | Proved | 8.4, 10.8 |
| The papers' ingredients and roles are the system's firsts and terms | P1, the emulation facts and S; substrates, universes and observers | Reading | 11.1–11.2 |
| The cycle does not close by containment; spirit is where containment fails | No universal structure is reachable from a total one | Checked | 11.3–11.5 |
| The papers' negative theorems refute the six aporias' demands | The correspondence of 11.9 | Reading | 11.9 |
| The web's symmetries are renamings; no symmetry rotates the triad | RW's rigidity theorem cited; the triad Checked | Checked and Proved | 12.1–12.5 |
| Universality forces partiality; no universe of all universes | Lawvere's theorem, and a renaming diagonal | Checked | 12.6–12.7 |
| No standpoint computes its own measure | Rice–Shapiro | Proved | 12.8 |
| The whole is not a standpoint | No first and no whole in the web Checked; invariant measures infinite Proved | Checked and Proved | 13.1 |
| Recognition is a round trip; objectivity is measured in bits | WS 2.5 and 3.2 | Proved | 13.4 |
| Two grades of selfhood, two firsts | The observer-moment and the frame | Reading | 14.7 |
| Which structures are observers | Left open by the papers (P3); Rice's theorem | Outside | 14.8 |

**15.3 The weakest joints.**

1. "No fourth order" (Proposition 2.3) is posited. A four-term cycle satisfies every structural theorem, so the count rests on the analysis of determinacy.
2. The limit of sufficient reason (Proposition 5.8) rejects necessitarianism rather than refuting it, and it needs a third premise, factivity.
3. The positive step of Proposition 7.1 depends on the mutual completion of the orders (Proposition 4.7).
4. Condition C2 depends on the derivations of Hegel's *Logic* adopted without re-defence in Section 5.
5. The criteria of Proposition 7.5 say what evidence matters but not where its thresholds lie.
6. The identifications that join the system to the papers (11.1–11.2) are readings. The papers' ingredients and roles could be mapped differently. By the argument of Theorem 11.4, no mapping that sends one term to a universal structure and another to a total one lets containment close the cycle; the placement of Theorem 12.2 makes all three terms universal and closes it by containment, but gives up the papers' roles.

**15.4 How the system could fail.** It fails if any of the following turns up:

- a fourth order with its own irreducible first (Proposition 2.3);
- a closed totality of determinations, consistent with the premise of Proposition 5.5;
- a sound derivation of existence from essence (Proposition 5.8);
- a physical theory that closes the conceivability gap, or a divergence between the structure of experience and the structure of its realization (6.5);
- a nature that is lawless within itself (6.3);
- for the joint system, a reason why credence and care must come from different measures, which would split the standpoint principle and with it the reading of knowing as including willing (13.6).

A canonical invariant measure of the emulation chain would not refute the joint system's architecture, though it would show that not every magnitude is cast by a standpoint. It would fill the place the system reserves for the whole's own weighting (13.2).

**15.5 Open problems.**

1. *The whole's weighting.* Does the emulation chain, or its quotient by renaming, have a σ-finite invariant measure that is unique up to scale (WS §2.12; OE §13)? The joint system says what such a measure would be, the whole's own weighting, cast by no standpoint (Theorem 13.1(b)). It does not say whether one exists.
2. *A boundary at infinity.* Are the Poisson boundaries of the chain and its quotient nontrivial (WS §2.12)? A nontrivial boundary would add a standpoint-free structure to the web's arrows.
3. *A best standpoint by a natural criterion.* RW §9 found that for three structural quantities the best values are approached and never reached, and reads this as a drift toward degeneracy. Is there a natural criterion with a unique optimum? The joint system suggests that such a criterion would pick out a standpoint without making it first for the others, since each frame ranks itself first (Corollary 10.6).
4. *Simulation as an arrow.* Find an extraction relation that includes simulation and admits an analogue of Theorem 8.4 (WS §8.7, problem 7). It would give the return of the logical into nature its own arrow, and by Theorem 11.3 that arrow cannot be a residual relation.
5. *Succession without an interface.* Find an account of succession that does not depend on the encoding (WS §8.7, problem 8). It would make duration absolute; the joint system expects duration to stay in knowing.
6. *The cycle with its third kind of arrow.* Build a category with two kinds of arrows, containment and anchoring or simulation, in which the cycle closes. With the papers' roles, Theorem 11.4 shows that the second kind is needed.
7. *Labels.* Without program labels, more symmetries appear, such as flipping every input bit (RW §10). Dropping the labels keeps the arrows but forgets which program each one is, a structure between the three-place relation of Proposition 12.4 and its two-place shadow. Which classes of universal machines stay definable then?
8. *Many agents.* Extend WS's worked case of cooperation between two agents (WS §7.5) to many agents and imperfect prediction (WS §8.7, problem 13).

**15.6 Coda: what is complete, what is not, and why that is one fact.** What is complete is the form: three orders, three irreducibles and one cycle, with a place for each of the eighteen problems, and a web in which every standpoint contains the whole and ranks itself first. What is not complete is the content, and the system argues that it never will be. By Proposition 5.5 the avenues of content cannot be exhausted, since every totality points beyond itself; in the web, no universe contains every universe and no standpoint computes its own measure. The avenues of form are three, and each has been walked: from the logical, from nature and from spirit. That the form is complete and the content endless is one fact, seen twice.

## Appendix: the machine-checked development

**A.1 The files.** Every result labelled *Checked* is proved in Coq 8.18, now named Rocq, using only its standard library. Neither file contains an unfinished proof (`Admitted`) or declares an axiom of its own. The axioms each result uses are reported by Coq's `Print Assumptions`, which the two audit files run for every theorem and lemma.

| File | Lines | Theorems, lemmas and corollaries | Using no axiom | The others use at most |
| --- | --- | --- | --- | --- |
| `CompletionWithoutClosure.v` | 1,642 | 126 | 109 | function extensionality, propositional extensionality and excluded middle |
| `EmulationWeb.v` | 1,022 | 83 | 53 | function extensionality and excluded middle |

`EmulationWeb.v` imports `CompletionWithoutClosure.v`. `Audit.v` and `AuditWeb.v` reproduce the two audits. Comments in the files give result numbers from the earlier documents that this one compiles; here each result is cited by its Coq name, which does not change.

**A.2 How to check.** Put the four files in one folder and run, in order:

```bash
coqc -Q . CWC CompletionWithoutClosure.v
coqc -Q . CWC Audit.v
coqc -Q . CWC EmulationWeb.v
coqc -Q . CWC AuditWeb.v
```

A result that uses no axiom prints "Closed under the global context"; the others list the axioms they use.

**A.3 What the formal statements assume.** Statements about computable structures quantify over a class K of functions from bit strings to optional outputs, and assume only the closure properties they state (8.8). Firsts are modelled as initial objects (Definition 4.2), and the orders' realizations are not formalized beyond the shape they share (3.11). Hegel's *Logic*, the empirical claims, and the normative content of objective spirit lie outside the formalization (15.2–15.3).

**A.4 Review.** The formalization and its integration with the three papers were each reviewed independently against their sources. The review of the integration found that an earlier version of the results on the web of universal machines assumed a closure property that no class with a universal member can satisfy, so those results held vacuously. They now assume only what their proofs use, and a constructed class shows that the assumptions are consistent (Corollary 9.4).

## Sources

**The three papers**

- @Saeic (2026a). *What Survives Without a Reference Machine: Invariant Comparisons, Anchored Weights, and Their Limits*, version 2, 25 September 2026 (WS).
- @Saeic (2026b). *Only Emulation Is Absolute*, 26 September 2026 (OE).
- @Saeic (2026c). *Rigidity of the UTM Web*, 28 September 2026 (RW).

**Classical texts**

- Aristotle. *Metaphysics*.
- Fichte, J. G. (1794). *Grundlage der gesammten Wissenschaftslehre*.
- Hegel, G. W. F. (1807). *Phänomenologie des Geistes*. (1812–1816). *Wissenschaft der Logik*. (1820). *Grundlinien der Philosophie des Rechts*. (1830). *Enzyklopädie der philosophischen Wissenschaften im Grundrisse*, third edition.
- Jacobi, F. H. (1787). *David Hume über den Glauben*, with the supplement "Über den transzendentalen Idealismus".
- Kant, I. (1781, 1787). *Kritik der reinen Vernunft*. (1790). *Kritik der Urteilskraft*.
- Kierkegaard, S. (1846). *Concluding Unscientific Postscript*.
- Leibniz, G. W. (1714). *Monadology*.
- Marx, K. (1867). *Das Kapital*, volume 1.
- Schelling, F. W. J. (1800). *System des transzendentalen Idealismus*. (1804). *Philosophie und Religion*. (1809). *Philosophische Untersuchungen über das Wesen der menschlichen Freiheit*. Lectures on positive philosophy, 1830s–1840s.
- Sextus Empiricus. *Outlines of Pyrrhonism*.
- Spinoza, B. (1677). *Ethics*.
- Trendelenburg, F. A. (1840). *Logische Untersuchungen*.

**Philosophy after Hegel**

- Barnes, E. and Williams, J. R. G. (2011). A theory of metaphysical indeterminacy. *Oxford Studies in Metaphysics* 6.
- Birch, J. (2024). *The Edge of Sentience*. Oxford University Press.
- Burch, R. (1991). *A Peircean Reduction Thesis*. Texas Tech University Press.
- Butlin, P. and colleagues (2023). Consciousness in artificial intelligence: insights from the science of consciousness. Preprint.
- Chalmers, D. (1995). Facing up to the problem of consciousness. *Journal of Consciousness Studies* 2.
- Dummett, M. (1991). *Frege: Philosophy of Mathematics*. Duckworth.
- Fine, K. (2012). Guide to ground. In Correia and Schnieder (eds.), *Metaphysical Grounding*. Cambridge University Press.
- Henrich, D. (1966). Fichtes ursprüngliche Einsicht. In *Subjektivität und Metaphysik*. Klostermann.
- Herzberger, H. (1981). Peirce's remarkable theorem. In *Pragmatism and Purpose*. University of Toronto Press.
- Holmes, M. R. and Wilshaw, S. (2024). The consistency of Quine's New Foundations, verified in the Lean proof assistant.
- Houlgate, S. (2006). *The Opening of Hegel's Logic*. Purdue University Press.
- Linnebo, Ø. (2013). The potential hierarchy of sets. *Review of Symbolic Logic* 6.
- Meillassoux, Q. (2006). *Après la finitude*. Seuil.
- Nagel, T. (1974). What is it like to be a bat? *Philosophical Review* 83.
- Priest, G. (1995). *Beyond the Limits of Thought*. Cambridge University Press.
- Pruss, A. (2006). *The Principle of Sufficient Reason: A Reassessment*. Cambridge University Press.
- Rödl, S. (2018). *Self-Consciousness and Objectivity*. Harvard University Press.
- Sohn-Rethel, A. (1978). *Intellectual and Manual Labour*. Macmillan.
- Stroud, B. (1968). Transcendental arguments. *Journal of Philosophy* 65.
- van Inwagen, P. (1983). *An Essay on Free Will*. Oxford University Press.
- Wigner, E. (1960). The unreasonable effectiveness of mathematics in the natural sciences. *Communications on Pure and Applied Mathematics* 13.
- Williamson, T. (2003). Everything. *Philosophical Perspectives* 17.

**Category theory, logic and computation**

- Berstel, J. and Perrin, D. (1985). *Theory of Codes*. Academic Press.
- Boolos, G. (1993). *The Logic of Provability*. Cambridge University Press.
- Feferman, S. (1962). Transfinite recursive progressions of axiomatic theories. *Journal of Symbolic Logic* 27. With Spector, C. (1962), Incompleteness along paths in progressions of theories, same volume.
- Girard, J.-Y. (1972). Thèse d'État, Université Paris 7. Hurkens, A. (1995). A simplification of Girard's paradox. *TLCA*, LNCS 902.
- Lambek, J. (1968). A fixpoint theorem for complete categories. *Mathematische Zeitschrift* 103.
- Lawvere, F. W. (1969a). [Diagonal arguments and cartesian closed categories](http://www.tac.mta.ca/tac/reprints/articles/15/tr15abs.html). *Lecture Notes in Mathematics* 92. Reprinted in *TAC Reprints* 15.
- Lawvere, F. W. (1969b). [Adjointness in foundations](http://www.tac.mta.ca/tac/reprints/articles/16/tr16abs.html). *Dialectica* 23. Reprinted in *TAC Reprints* 16.
- Lawvere, F. W. (1994b). Cohesive toposes and Cantor's "lauter Einsen". *Philosophia Mathematica* 2.
- Lawvere, F. W. (2007). [Axiomatic cohesion](http://www.tac.mta.ca/tac/volumes/19/3/19-03abs.html). *Theory and Applications of Categories* 19.
- Lévy, A. (1960). Principles of reflection in axiomatic set theory. *Fundamenta Mathematicae* 49. Montague, R. (1961). Fraenkel's addition to the axioms of Zermelo. In *Essays on the Foundations of Mathematics*.
- Myhill, J. and Shepherdson, J. C. (1955). Effective operations on partial recursive functions. *Zeitschrift für mathematische Logik und Grundlagen der Mathematik* 1.
- Rice, H. G. (1953). Classes of recursively enumerable sets and their decision problems. *Transactions of the American Mathematical Society* 74.
- Scott, D. (1965). Logic with denumerably long formulas and finite strings of quantifiers. In *The Theory of Models*. North-Holland.
- Solovay, R. (1976). Provability interpretations of modal logic. *Israel Journal of Mathematics* 25.
- Tegmark, M. (2008). [The mathematical universe](https://arxiv.org/abs/0704.0646). *Foundations of Physics* 38, 101–150.
- Turing, A. (1939). Systems of logic based on ordinals. *Proceedings of the London Mathematical Society* 45.
- Yanofsky, N. (2003). [A universal approach to self-referential paradoxes, incompleteness and fixed points](https://arxiv.org/abs/math/0305282). *Bulletin of Symbolic Logic* 9, 362–386.

**Tools:** [The Coq Proof Assistant](https://coq.inria.fr), version 8.18 (now named Rocq).
