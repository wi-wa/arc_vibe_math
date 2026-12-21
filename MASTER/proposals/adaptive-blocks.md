# Total size of adaptive blocks at arbitrary depth

**Status.** This proposed bound tests a restricted approach to [[APPROXIMATE_PRODUCTS_SUFFICE|Theorem 43]]. Its setup charges the dimension of each adaptive contraction and restricts which bits can determine it. Theorem 43 permits general preprocessing and a Boolean implementation of the resulting map. The proposed bound leaves that hypothesis open.

A single scalar phase at a time can give a very deep circuit with small total dimension. To control such circuits, damp each adaptive block using one complex parameter. At a parameter just inside the unit disk the relevant suffixes involve only short subsequences of adaptive steps. Approaching the boundary costs the total adaptive dimension times the remaining distance.

## 1. Result

Take $n\ge2$, $h=nB$ polynomial in $n$ and write
$$
 T(g)=\frac1{\sqrt n}D\otimes I_B,\qquad D_{su}=(-1)^{g_{su}},
                     \qquad g\in\mathbb F_2^{n^2}
$$
with $g$ uniform. Let $S(g)$ of order $h$ be any product of fixed complex linear contractions and the steps
$$
               E_j(g)=I\oplus F_j(g),\qquad
            j=1,\ldots,d,\qquad M=\sum_{j=1}^d m_j ,               \tag{1}
$$
where $F_j$ is a pointwise contraction of order $m_j\ge1$. The identity can be on any other fixed subspace. Fixed contractions may be rectangular, cost nothing in the statement and can use arbitrary bases. All decompositions and fixed factors are independent of $g$. Suppose $F_j$ is a function of any fixed list of up to $r$ linear forms over $\mathbb F_2$ on $g$, which may differ from step to step. Assume $M$ is polynomial in $n$.

**Theorem.** With $\langle T,S\rangle=\operatorname{tr}(T^*S)$,
$$
     \left(E|\langle T,S\rangle|^2\right)^{1/2}
             \le \widetilde O\left((M+h)
                       \left(\frac{1+r}{n}\right)^{1/3}\right).       \tag{2}
$$
Thus for $r=\operatorname{polylog} n$, approximating in the sense of Theorem 43 needs $M\ge n^{1/3} h/\operatorname{polylog} n$. Every fixed power improvement on this size would give a power loss in correlation. The statement has no depth penalty, and excludes $\widetilde O(h)$ total dimension even for $r\le n^{1-\eta}$ at any fixed $\eta>0$. Polylogarithmically weighted sums and arbitrary independent coins are permitted by the triangle inequality, including scalar weights chosen using all the signs.

A second version allows arbitrary $F_j$ with pointwise norm at most one and
$$
                  W=\sum_{j=1}^d\sum_{\mu}\|\widehat F_j(\mu)\|_1
$$
polynomial in $n$, where subscript one denotes trace norm and the hat denotes Walsh coefficients. It gives
$$
     \left(E|\langle T,S\rangle|^2\right)^{1/2}
           \le \widetilde O\left(
          \frac{(h+W)^{2/3}(h+M)^{1/3}}{n^{1/3}}\right).            \tag{3}
$$
Here also the dependence is only on the total over **active** blocks. We give both bounds below.

These are restrictions on particular linear circuits, not on general online computation or even arbitrary adaptive phases. For example in (2) a two-dimensional switch may use an arbitrary decision on the given parities. An unrestricted decision on the input signs is not covered by that rule.

## 2. Damping and the significant suffix labels

Fix a large constant $C$ depending on the polynomial bounds on $h,M,W$ as needed, and choose $n^{-1}\le\epsilon\le1/2$. Replace $F_j$ by $z F_j$ with the same $z$ throughout, writing $S_z$ for the new product. Every factor remains a contraction on $|z|\le1$. We work at $z=1-\epsilon$. The trace norm of $S-S_z$ is at most $\epsilon M$ by telescoping, using $\|F_j\|_1\le m_j$. Thus the change in the left sides of (2)–(3) costs $O(\epsilon M)$, since $E\|T\|_{\rm op}^2=O(1)$. For the latter bound take $1/4$-nets of size at most $9^n$ on the two real unit spheres before tensoring with $I_B$, and use the bounded-sign tail $2e^{-nt^2/2}$ for the bilinear form on each net pair. This gives a constant bound except on probability $e^{-\Omega(n)}$, where $\|T\|_{\rm op}\le\sqrt n$ suffices.

At any cut let $B_z$ be the suffix, with $h$ input columns. It is an operator-valued polynomial of norm at most one on the unit circle pointwise in $g$. Each coefficient in $z$ has operator norm at most one by circle integration. Hence degrees above
$$
                            K=\lceil C(1+\ln n)/\epsilon\rceil
$$
have summed Frobenius norm after evaluation at most
$\sqrt h\,(1-\epsilon)^{K+1}/\epsilon$. Increasing $C$ as necessary gives any fixed inverse power as bound.

Consequently there is one set $\Gamma$ of right labels containing zero, with
$$
     \ln(2|\Gamma|)\le
       \begin{cases}
        O(K(r+\ln n)) &\text{in (2)},\\
        O(K\ln n) &\text{in (3)},
       \end{cases}                                                 \tag{4}
$$
such that simultaneously at all cuts
$$
                       \sum_{q\notin\Gamma}\|\widehat B_z(q)\|_F^2
                                      \le n^{-C_0},                \tag{5}
$$
where $C_0$ can be any desired fixed constant chosen before $C$. Consecutive constant factors may always be merged, so there are $O(1+M)$ cuts. In (2) use all sums from at most $K$ active steps and their respective query spans, at most $(1+d2^r)^{K}$ labels. Indeed expanding the polynomial in $z$ uses the constant component $I\oplus0$ at all other steps.

For (3) the sum of Frobenius norms of the Walsh coefficients of the truncated polynomial evaluated at this $z$ is at most $\sqrt h(1+W)^K$ at each cut. In any fixed term of the expansion use the submultiplicative operator norm at fixed Fourier labels, then the factor $\sqrt h$ for the $h$ columns. The sum of the products of the selected operator norms is bounded by $(1+W)^K$ by expansion. Retain coefficients down to threshold $n^{-2C_0-10}/(\sqrt h(1+W)^K)$ and take the union of the lists over the cuts. The tail sum of squares is bounded by the threshold times the sum of norms, and the list size by their ratio. This proves (4)–(5) in the second case as well.

## 3. Orientations and motion of a cut

We first orient a finite bipartite graph. For a finite set of right labels $\Gamma'$ put vertices $(q,u)$ for $q\in\Gamma'$, $u\in[n]$ on the right and all their neighbors $(p,s)$ on the left, with
$$
                             p+q=e_{su}
$$
for an edge, where $e_{su}$ is the coordinate vector of bit $(s,u)$. There is an orientation of maximum outdegree $O(\sqrt{\ln(2n|\Gamma'|)})$. For clarity, if any subgraph has minimum degree $l$ large, construct walks from a fixed vertex of length $k=\lfloor l^2/10000\rfloor$ without repetitions of the **index pairs** $(s,u)$. Keep the incidence count at every base index on either side at most $\lfloor l/10\rfloor$. At each step avoid previously used index pairs and neighbors of incidence count at least $\lfloor l/10\rfloor-1$. For a given base index on the opposite side there is at most one neighbor, so these exclusions cost at most $\lfloor l/10\rfloor+2k/(\lfloor l/10\rfloor-1)$ choices. On arrival the incidence count of the current index permits another departure. There are at least $(l/2)^k$ walks. The final label and starting label determine the set of index pairs by addition. Given that set, there are at most $\lfloor l/10\rfloor^k$ possible walks, by the incidence constraint. So the number of vertices is at least $5^k$. Since the original graph has at most $(n+n^2)|\Gamma'|$ vertices, the degree bound follows by minimum-degree deletion.

Let $b(p,q)$ be one on edges pointing out of the left vertex and zero on the others. For a right support $\Gamma'$ use zero for all $q\notin\Gamma'$. We may also use fractional values in $[0,1]$ where a bound $l_0$ on outdegree means
$$
    \sum_{q,u:\ p+q=e_{su}} b(p,q)\le l_0\quad(p,s\text{ fixed}),
    \qquad
    \sum_{p,s:\ p+q=e_{su}} (1-b(p,q))\le l_0
                             \quad(q\in\Gamma',u\text{ fixed}).    \tag{6}
$$
Use the common orientation with $\Gamma'=\Gamma$, modified so $b(p,0)=1$ on every edge there. This adds at most one to any given left outdegree.

Let $c(g)$ be any scalar with $E|c|^2\le1$. At a cut $S_z=AB$ use prefixes with the extra factor $c$ and suffixes without it. Write
$$
     Z_b(A,B)=\sum_{p+q=e_{su}}
                  b(p,q)\langle T_{su},
                                \widehat{cA}(p)\widehat B(q)\rangle,
      \qquad
                 T_{su}= (E_{su}\otimes I_B)/\sqrt n .            \tag{7}
$$
In this formula $B$ as a matrix denotes the suffix, while $I_B$ uses the batch length in §1. Fixed factors can pass across the cut without changing (7). At the terminal cut (7) equals $E[c\langle T,S_z\rangle]$ by the common rule at zero.

At the initial cut $A=I$ we have
$$
              |Z_b(I,S_z)|\le h\sqrt{l_0/n}.                       \tag{8}
$$
In fact the sum of $b(p,q)|\widehat c(p)|^2$ over the edges is bounded by $n l_0$ by (6), and the sum of $|\langle T_{su},\widehat S_z(q)\rangle|^2$ is at most $h^2/n^2$ by orthogonality of the $T_{su}$, their squared norms $h/n^2$, and Parseval. This proves (8).

Suppose we change the orientation just on a fixed $m$-dimensional subspace of the cut space. This means inserting the orthogonal projection $P$ inside the product of Fourier coefficients in (7) to obtain the part on that subspace, with the old rule retained on $I-P$. Use two rules satisfying (6) for labels $q\in\Gamma$, with values in $[0,1]$ everywhere. The change costs at most
$$
                      2 m l_0/\sqrt n + n^{-C_1} .                 \tag{9}
$$
Here and below $C_1$ can be any fixed constant by choosing $C_0$ large. Indeed the positive part of the change from $b$ to $b'$ on an edge is at most $\sqrt{b'(1-b)}$. Each inner product has magnitude at most
$$
        \frac1{\sqrt n}
       \|[\widehat{cA}(p)P]_{s,:}\|_F\,
       \|[P\widehat B(q)]_{:,u}\|_F ,
$$
where brackets restrict to the corresponding block of rows or columns. Cauchy–Schwarz on $q\in\Gamma$ uses (6) on the two sides. The unrestricted sums of the squared norms over $(p,s)$ and $(q,u)$ respectively are at most $m$ by Parseval and pointwise contraction before multiplying by $c$. Reverse the roles for the negative part. Terms with $q\notin\Gamma$ are bounded by the same Cauchy–Schwarz estimate with multiplicity $n$ and the squared second sum bounded by (5). This proves (9).

## 4. Passing the adaptive steps

First suppose (2) is at issue. Write $H_j$ for the span of the query labels at this step, a subspace of dimension at most $r$. Take a new orientation on $\Gamma+H_j$ as in §3 without the zero requirement. Average this orientation under simultaneous translation of $p,q$ by elements of $H_j$. This operation preserves (6) on the enlarged set with the same bound. It gives an orientation $b_j$ satisfying
$$
             b_j(p+u,q)=b_j(p,q+u)\qquad (u\in H_j)                \tag{10}
$$
on all edges, including off the enlarged support. By (4) both the common and local orientations admit the bound
$$
                         l_0=O\big(\sqrt{K(r+\ln n)}\big).
$$

At step $j$, switch to this rule on the active subspace alone, pass $I\oplus z F_j$ across the cut, and switch back. Passing the step does not change (7) with these rules. On the inactive subspace this follows from the identity there. On the active subspace expand $F_j$ in Walsh characters. A term of frequency $u$ between a prefix of frequency $p$ and suffix of frequency $q$ uses the two markers of (10), equal since $u\in H_j$. This applies to same-subspace mixing within the block as well. Both orientation changes cost (9) with $m=m_j$. Summing and applying (8), then dualizing over $c$, gives
$$
  \left(E|\langle T,S\rangle|^2\right)^{1/2}
   \lesssim \epsilon M+(M+h)
                \sqrt{K(r+\ln n)/n}+n^{-10}.                      \tag{11}
$$
Take $\epsilon=((1+r)/n)^{1/3}$, using the trivial bound $h$ if this exceeds $1/2$. This proves (2).

For (3) we use one common orientation throughout. For each $j$ call a coefficient $\widehat F_j(u)$ significant if its trace norm is at least $n^{-C_2}$. Over all steps there are at most $n^{C_2}W$ such pairs $(j,u)$. Choose the orientation in §3 on the union of $\Gamma$ and all its translates by significant $u$, again requiring left marks at $q=0$. This gives $l_0=O(\sqrt{K\ln n})$. Here all constants can be fixed first by taking $C_2$ and $C_0$ large compared with the polynomial bounds.

Consider the change in (7) passing one step, with outside prefix $A$ and suffix $B$. The inactive subspace cancels. In this change alone we can discard the insignificant coefficients of $F_j$ at inverse-polynomial cost as small as needed. In fact if $R$ is their sum in Walsh expansion,
$$
                  E\|R\|_F^2\le n^{-C_2}W.
$$
At the cut with $R$ in the suffix, the suffix $R B$ therefore has squared average Frobenius norm at most $n^{-C_2}W$. At the other cut the prefix without $c$ is $A R$ and has the same bound. For the prefix **with** $c$ we take $|c|\le n^{C_3}$ for a fixed $C_3$ below. Thus these two errors in (7) are negligible at any prescribed polynomial tolerance by Cauchy–Schwarz with edge multiplicity at most $n$, taking $C_2$ sufficiently large. The unrestricted factors use the bounds on their respective active subspaces as in (9).

For each significant $u$ split $\widehat F_j(u)=XY^*$ with
$\|X\|_F^2=\|Y\|_F^2=\|\widehat F_j(u)\|_1$ by the singular value decomposition, padding by zero off the active subspace. Its terms, with $p+u+q=e_{sv}$, are bounded in total by summing
$$
       \frac{|b(p+u,q)-b(p,q+u)|}{\sqrt n}
       \|[\widehat{cA}(p)X]_{s,:}\|_F\,
       \|[Y^*\widehat B(q)]_{:,v}\|_F .
$$
For the positive difference apply the left count at $(p+u,s)$ and the right count at $(q+u,v)$, and for the negative use $(p,s)$ and $(q,v)$. This works for all $q\in\Gamma$ by the translated sets. Parseval and Cauchy–Schwarz as in (9) give $2l_0\|\widehat F_j(u)\|_1/\sqrt n$. The remaining $q$ cost at most $\sqrt n\, n^{-C_0/2}\|\widehat F_j(u)\|_1$ by (5).

In duality one may take $|c|\le h n^{12}$, since $|\langle T,S_z\rangle|\le h$ pointwise. If its root mean square is at least $n^{-12}$, take the conjugate divided by that norm. Otherwise the bound needed for the damped product holds already. This justifies the polynomial bound used above. Together with (8) the estimates give
$$
       \left(E|\langle T,S\rangle|^2\right)^{1/2}
            \lesssim \epsilon M+(W+h)\sqrt{K\ln n/n}+ n^{-10}.
$$
Take $\epsilon=((W+h)/(M+h))^{2/3}n^{-1/3}$ when in range. If larger than $1/2$, (3) follows from the trivial bound $h$. If below $n^{-1}$, the proposed bound in (3) also exceeds $h$. This proves (3).
