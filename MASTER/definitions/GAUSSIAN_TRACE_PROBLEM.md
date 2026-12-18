# Gaussian trace problem

Let $1\le q(N)\le N$. Take $B$ of shape $N\times N$ and $X,Z$ of shape $N\times q(N)$ with jointly independent $\gamma_b$ entries as in [[motivation|the notation]], $b=\lceil\log_2(N+1)\rceil^2$. Compute the target exactly from these entries,

$$
R=\frac{\operatorname{tr}(BXZ^\top)}{N\sqrt{q(N)}}.
$$

An algorithm at dimension $q$ is a program that on input $N$ prints a circuit reading the bits of $B,X,Z$ and private randomness and returning a $b$-bit number $\widehat R$. Its cost is the larger of printing time and circuit cost. Its error is $\mathbb E(\widehat R-R)^2$.

# RELATION TO MOTIVATION

[[motivation|M2 and M6]] call for an explicit computational problem. The zero estimate has error $\mathbb ER^2\to1$. The input has about $N^2(\ln N)^2$ bits. Differentiating $\operatorname{tr}(BXZ^\top)$ with respect to $Z$ gives $BX$. By [[resources/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES/THE_COMPLEXITY_OF_PARTIAL_DERIVATIVES.pdf|Baur and Strassen]], computing all derivatives costs a constant multiple of the arithmetic circuit cost. Thus exact trace computation is as hard as the product in that model. [[ORDER_0_FOR_THE_SELECTION_IS_A_QUESTION_ABOUT_MATRIX_PRODUCTS|Theorem 13]] connects this problem to sharp selection.
