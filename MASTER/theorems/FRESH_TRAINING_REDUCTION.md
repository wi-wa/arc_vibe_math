# STATEMENT

**Theorem 57.** Consider a fixed number of training passes over the reals with fresh independent Gaussian inputs $X$ at each pass. The initial square matrices, rows and vector parameters are independent standard Gaussian arrays. Write $N$ for width. At a site $i$ let $V_i$ consist of the trainable vector coordinates, and $R_i$ of the unscaled readout entries. A pass uses the following local functions and matrix queries.

$$
 \begin{split}
      B_i&=A(V_i)X_i+a(V_i),\qquad
                      A(v)A(v)^\top\succeq c_0 I\quad(c_0>0),\\
      H_{j,i}&=h_j(B_i,T_{1,i},\ldots,T_{j-1,i}),\qquad
                    T_j=D_{o_j}H_j,\qquad 1\le j\le d.              \tag{1}
 \end{split}
$$
Here $D_o$ is a current or fresh square with Gaussian initialization divided by $\sqrt N$ in orientation $o$, and $\bar o$ denotes the opposite orientation of that name. Include all fresh data used at the site in $X$, with $A,a$ fixed polynomials. All vector parameter dependence is through the input $B$. Use the following effective site loss with the unscaled trained row tuple $R_i$.
$$
             L(B,T,R)=\Phi(B,T)+\sum_{l} R_l g_l(B,T).               \tag{2}
$$

The functions $h_j,\Phi,g_l$ use fixed rational sums, products and maxima. Forward calls may reuse matrices and their transposes in any order. Fresh matrices have a new name at each pass. Allow a fixed finite menu of losses of this form, with the chosen coefficients held fixed when differentiating. Assume, as identities or limits on the **free** arguments before imposing matrix equations,
$$
 h_j(0,0)=0,\qquad
 \Phi(0,T)-\Phi(0,0)=o(\|T\|),\qquad
 g_l(0,T)-g_l(0,0)=o(\|T\|)\quad(T\to0).                         \tag{3}
$$
For instance a product of two rectified replies qualifies, as does a reply multiplied by a fresh label in $B$.

There is a finite reduction preserving the summed loss $\sum_i L(B_i,T_i,R_i)$ for every assignment. It introduces no queries on constants. For each matrix in each orientation the reduced forward and reverse inputs are linearly independent modulo constants as functions of the formal local variables.

Run the reduced queries for the simultaneous gradient updates (8) below, with bounded deterministic effective rates $c$, one per pass. For every fixed menu sequence their centered empirical input Gram matrices, pooled over the passes separately for each matrix and orientation, have smallest eigenvalue bounded below by a positive constant with probability tending to one. Empty lists are exempt. On an event of probability tending to one the gradients of the summed original and reduced losses agree at each reached point. These assertions hold simultaneously for the finitely many menu sequences, hence also under a selection among them at the given rates.

This is a statement about real training. It gives one ingredient for the finite estimator problem with maxima in the loss.

# PROOF

## 1. Elimination

Work first with any one fixed label. Our reduction preserves $\sum_i L(B_i,T_i,R_i)$ for every value of the data and every value of all matrices and parameters. When testing local identities use open cells off all nonzero branch difference polynomials in $B,T$. These have full measure in the raw space. All local partials in these variables exist on the cells. Set
$$
       \delta_j=\partial_j L+
                     \sum_{l>j}(\partial_j h_l)z_l,\qquad
                         z_j=D_{\bar o_j}\delta_j .                  \tag{4}
$$
In formal tests $z$ are independent free variables as are the row entries $R$. Here $\partial_j$ differentiates in $T_j$. For each orientation $o$ the reduced list will have
$$
           1,\quad h_m\ (o_m=o),\quad
                  \delta_j\ (\bar o_j=o)                             \tag{5}
$$
linearly independent almost everywhere on the full formal space $(B,T,z,R)$.

First remove any forward input linearly dependent on preceding ones in its orientation and the constant function. By continuity the identity holds everywhere. Its constant term is zero by (3). Replace the reply by the same fixed linear combination of earlier replies throughout. This preserves the form and (3) by linear substitution. Repeat as necessary.

Any remaining dependence in (5) has a nonzero reverse coefficient. Let $j$ be the smallest forward index carrying one. Normalize that coefficient to one. For the resulting vector $d$ supported on calls with $o_l=o_j$, let $\partial_d=\sum d_l\partial_l$. The relation reads
$$
     \partial_d L+\sum_l(\partial_d h_l)z_l
                  =b_0+\sum_{m:o_m=\bar o_j}e_m h_m.                \tag{6}
$$
Since $R,z$ are free, $\partial_d g_l=0$ and $\partial_d h_l=0$ for every applicable index. These functions are invariant under all translations of $T$ in direction $d$. Indeed integrate the derivative on almost every line parallel to this direction by local Lipschitz continuity, and extend the identity by continuity to the full space. Equation (6) then gives that $\Phi$ is affine along those lines with slope the right side of (6), by the same argument. At $B=T=0$ this forces $b_0=0$ by (3).

Put $T'_l=T_l-d_l T_j$ and set $T'_j=0$, omitting this call. The other inputs become $h_l(B,T')-d_lh_j(B,T')$. The nonzero subtractions are only at later calls with the same orientation, so these formulas are chronological. They give precisely the replies $T'_l$ by the invariance and linearity. Keep $g_l(B,T')$ and replace $\Phi$ by
$$
        \Phi(B,T')+h_j(B,T')\sum_{m:o_m=\bar o_j} e_m T'_m.          \tag{7}
$$
Indeed the omitted term was $T_j\sum_m e_m h_m$, whose sum over sites is the sum of the added term by transposition, since $T'_m=T_m$ for the opposite orientation. This is an equality of the sums, without claiming a pointwise equality of the local loss. The new functions still satisfy (3). In particular $h_j(0,T')=O(|T'|)$ by local Lipschitz continuity, so (7) adds only a term of order $O(|T'|^2)$ at $B=0$.

Each removal decreases the number of calls. All coefficients can be fixed rationally by matching polynomial coefficients on the nonempty open cells in the indicated formal variables, with the normalizations specified above. These tests are fixed-dimensional, independent of width. Thus the reduced program has (3), (5), no state of constant replies, and (2) with the row functions still independent of all rows. The reduction can be stored separately for each fixed label. When the final loss is zero or independent of all replies it may be empty.

## 2. Simultaneous training

Use the reduced program at every fixed list of pass labels, taking all the reverse replies (4), even if the last of them is formally unused. With formal differentiation on the indicated open cells, use the simultaneous changes
$$
 \begin{split}
 D^+&=D-\frac{c}{N}\sum_j \delta_j H_j^\top
                         \quad\text{in the corresponding orientation},\\
 R_l^+&=R_l-cg_l,\qquad
 V_i^+=V_i-c \big(\partial_v(A(v)X_i+a(v))|_{v=V_i}\big)^\top w_i,\\
 w&=\partial_B L+\sum_j (\partial_B h_j) z_j .                       \tag{8}
 \end{split}
$$
The first line means sum at the stored square name, transposing each occurrence back to storage orientation, only for trained matrices. These are the derivatives of the summed loss in the unscaled parameters with multiplier $c$. A stored square receives one factor $1/\sqrt N$ from the chain rule and another when its change is normalized. Keep fresh parameters fixed during differentiation of the trainable ones.

## 3. Population Gram matrices

We spell out the Gaussian recursion. For a query $x$ in one orientation of the initial normalized matrix $D^0$, let $U$ and $V$ be the lists of preceding inputs in that orientation and the opposite one. Denote the corresponding known replies by $Y=D^0 U$ and $Z=(D^0)^\top V$. Subtract known update terms when recording the replies. Use $[F,G]=F^\top G/N$ and write
$$
 \alpha=[U,U]^{-1}[U,x],\qquad x_\perp=x-U\alpha,\qquad
 \beta=[V,V]^{-1}[Z,x_\perp].
$$
Empty terms vanish. With $P_V$ the projection onto the columns of $V$, the conditional law is
$$
 D^0 x=Y\alpha+V\beta+\sqrt{[x_\perp,x_\perp]}\,(I-P_V)g,
 \qquad g\sim\mathcal N(0,I_N)\text{ fresh}.                       \tag{9}
$$
Indeed the unobserved block is a fresh normalized Gaussian matrix projected off $V$ on the left and $U$ on the right. Each next query direction is known before its answer. Conditioning on the new projection leaves the same description with the enlarged spans, proving (9) also for adaptive lists. Corrections from (8) are known outer products applied using the same empirical brackets.

For the corresponding one-site population recursion replace every bracket by expectation of the product, omit $P_Vg$, and take independent standard normals as successive innovations. A positive residual norm makes the new reply conditionally Gaussian with positive variance. We prove by induction that the population Gram in each orientation stays positive definite after adjoining the constant. We also retain linear independence of the constant and the row coordinates $R_l$ at each pass entrance.

The assertions start at independent initialization. Conditional on the site history through the preceding pass, $B$ has a positive Gaussian density by (1). Every new response with a positive pivot has an independent Gaussian innovation with positive deterministic coefficient. Thus conditional on that history the earlier raw coordinates of the present pass, including preceding reverse replies when relevant, have joint density equivalent to Lebesgue measure. A dependence of the next input on earlier inputs of the same orientation and a constant would therefore give, at almost every past,
$$
          \sum_{m:o_m=o} a_m h_m+\sum_{j:\bar o_j=o}d_j\delta_j
                        = C(\text{past})
                \quad\text{a.e. in } (B,T,z).                       \tag{10}
$$
Use zero coefficients for later calls and extend by their unused free arguments. The left side depends on the past only through $R$. It is affine in $R$. Since $1,R_l$ are linearly independent as random variables, each coefficient of this affine expression is constant almost everywhere in $(B,T,z)$. To see this, subtract the values at two independent full-support raw tuples using Fubini in (10), and compare separately the rows and the constant.

For row $l$ this coefficient is $\partial_d g_l$. A constant value of this directional derivative is zero, by integrating on lines as in §1 and using (3) at $B=T=0$. Hence (10) would be a formal dependence in (5), impossible. This proves the induction for the new input. To pass to the next step use (8). If a nonzero combination of new rows were constant, then the corresponding combination of their changes, a function of $B,T$ alone, would have to be constant on the full raw space given almost every past. The value is the same for every past by continuity and common full support, contradicting independence modulo constants of the old rows. The case $c=0$ is immediate.

## 4. Finite real arrays

For clarity, couple the arrays to $N$ independent copies of the population construction, using the same site seeds and the fresh vectors $g$ of (9). At each fixed step the discrepancy tends to zero in probability in every fixed empirical $L^p$ norm, $1\le p<\infty$. Indeed the initial fields coincide. The law of large numbers for population copies and Hölder's inequality transfer each bracket once its factors have this property. All previous Gram matrices are invertible with probability tending to one, with bounded inverses on that event. In (9) the removed term is $V[V,V]^{-1}[V,g]$. Its coefficients converge to zero by conditional Gaussian variance $O(1/N)$ on bounded Gram sets. Thus the coupling extends through each product, including the finite list of rank corrections. It extends through polynomially bounded local expressions continuous except on a population null set by truncation and higher empirical moments. More explicitly, on a compact set separated from the finitely many nonidentity branch boundaries the branch polynomials are uniformly continuous. The fraction of population sites within distance $\epsilon$ of those boundaries tends to a quantity vanishing with $\epsilon$ by the conditional densities. Outside the compact set, or on the exceptional fraction, use higher empirical powers and Hölder. Identically tied branches have identical derivatives as functions of the raw variables on their common open cell. This proves the induction for the local partials as well as the forward functions.

All the finitely many limiting Gram gaps are positive by §3. If the rates depend on width in a bounded set, pass to a convergent subsequence of rates and couple to the limiting population recursion. The same induction holds because rates enter (8) continuously. A compactness argument gives a uniform positive lower bound for the Gram gaps. Apply the result to each menu sequence separately before making a selection.

## 5. Comparing derivatives

At the prefix before any pass, append the original forward calculation with only its redundant forward calls eliminated as in §1. Test this continuation and the reduced continuation separately from the same prefix. The argument of §3 for forward inputs alone gives the same Gram gaps in the appended calculation. Keep every original comparison after substitution of the redundant replies.

Before any reply, the empirical Gram bounds and bounded empirical fourth moments imply $\max_i(P_V)_{ii}=o(1)$ in probability. Indeed each column has maximum $O(N^{1/4})$ on a bounded fourth-moment event and the number of columns is fixed. Thus on good prefixes the residual coefficient in (9) is bounded below and each new coordinate has a conditional density. Stop before a query if these past-measurable conditions fail. Conditional on the earlier passes $B_i$ already has a density by (1). Iterating the conditional density statement gives absolute continuity of each site's raw forward arguments on the surviving paths. A nonzero polynomial comparison therefore ties with probability zero there. This remains true after the finite unions over sites, continuations, passes and candidate sequences.

Off these null sets each comparison is strict or an identity of its current branch polynomials. By induction the latter operands coincide in a neighborhood in the actual parameters after the exact substitutions. Either derivative choice gives the same total derivative there. The two summed losses agree everywhere by §1, so their gradients agree at the reached point, irrespective of internal adjoint representations. Applying this at successive prefixes proves the claimed agreement. This proof gives no quantitative word-scale margin bound or general guarantee for a loss with fresh-data-independent queries.
