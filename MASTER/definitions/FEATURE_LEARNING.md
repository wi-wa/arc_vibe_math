# Feature learning in a hidden sign environment

Fix the depth $d\ge1$, number of steps $n\ge1$, dyadic reveal probability $0<p<1$ and coefficient $c>0$, all independent of width. Use the [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|sign experiment]] with one hidden $Y_0$ for all $n$ training examples. They are fresh given $Y_0$. The target label is one. Use **all four tests** on the same trained weights, with the short weights-only decoder.

## Model and training

Initialize independent $N\times N$ matrices $A_1,\ldots,A_d$ and a length-$N$ vector $a$ with independent standard Gaussians. Put $B_l=A_l/\sqrt N$. Write
$$
 h_0=x,\qquad z_l=B_lh_{l-1},\qquad h_l=(z_l)_+,\qquad
 S_w(x)=\operatorname{mean}(a\odot h_d)=a^\top h_d/N.
$$
At each step use the new example $T$ to update all **unscaled** parameters simultaneously by
$$
 w\gets w-cN\nabla_w\!\left(\tfrac12(S_w(T)-1)^2\right).
$$
Train on the raw score. Apply the [[LOOP_PROGRAM|final clamp]] only at inference. Use [[GRADIENT_ARCHITECTURE|gradient arithmetic]] with $\max(t,0)$ and derivative zero at ties. The displayed real model allows every fixed $c>0$. The printed family requires $cN$ to be an allowed rate expression, as it is for any fixed positive rational $c$. The vector readout makes the mean a legal instruction. The squared loss reads the scalar score, so the scalar-free critical-rate rule does not apply.

## Scale of the update

In real arithmetic put $r=S_w(T)-1$, $b_d=a\odot\mathbf1_{z_d>0}$ and $b_l=(B_{l+1}^{\top}b_{l+1})\odot\mathbf1_{z_l>0}$ on the example before the step. Differentiation gives
$$
 \Delta a=-crh_d,\qquad \Delta B_l=-cr\, b_l h_{l-1}^{\top}/N,\qquad
 \Delta z_1(X)=-cr\,b_1\,T^\top X/N .
$$
Each matrix increment has rank at most one. Its operator norm is $c|r|(\|b_l\|/\sqrt N)(\|h_{l-1}\|/\sqrt N)$. The normalized vectors can have order-one size. The factor $N$ in the learning rate lets an aligned example move the hidden response by order one.

At depth one on the first step, $r\to-1$ and $\|b_1\|^2/N\to1/2$ by conditioning on $T$ and averaging independent rows. If $T^\top X/N\to t$, the root mean square change per coordinate tends to $c|t|/\sqrt2$. The training example gives $t=1$, a fresh matched example $2p/\pi$, a reference or independent example zero and the fourth test $2p\Lambda/\pi$. On the matched test the ReLU features themselves change on a positive fraction of sites since the joint normal pair of initial preactivations has correlation strictly below one.

## Regularity and noise

Call this family $\mathcal F$. Its **regular subclass** $\mathcal F_{\rm reg}$ requires [[REGULAR|ordinary regularity]] with independent training examples, the moment bounds under the actual joint law and an inverse-polynomial floor on each $V_e$ at every width. The independent-training check and the reference test after shared training use different training laws. The fourth test uses one noise averaged over its two branches.

The [proposed regularity calculation](../proposals/feature-learning-noise.md) gives a criterion using the limiting raw score for each law. In the interior of the clamp $V_e=\Theta(1/N)$ on a single branch. The same scale holds at an endpoint. Strict saturation makes the noise smaller than every inverse power. For a finite mixture average the branch noises. Thus order zero on the regular family calls for $\widetilde O(N^{-2})$ squared error, order one for $\widetilde O(N^{-3})$.

For example $d=n=c=1$ is regular for every allowed $p$. At $d=n=1$ the reference score tends to $c/(2\pi)$, so $c>4\pi$ fails the reference noise condition. Keep saturated cases in $\mathcal F$ and specify the accuracy benchmark when treating them. A tiny positive noise still defines relative error.

# RELATION TO MOTIVATION

[[FIXED_DEPTH_TRANSFER|Theorem 51]] uses a readout divided by $\sqrt N$ and unit steps. Its estimator and constant limiting noise belong to that scaling. Here even the leading mean can depend on overlap with training. The question is how accurately the trained ports can predict it once a new description is known.
