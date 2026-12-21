# STATEMENT

**Theorem 53.** In [[FIXED_DEPTH_TRANSFER|Theorem 51]] fix $n\ge1$ updates, depth $d$ and dyadic $0<p<1$. The comparison constants below depend only on $d$. Put
$$
 r=\frac{2p}{\pi},\qquad q_n=\frac{p}{p+(1-p)2^{1-n}},\qquad
 a=\frac1{2\pi},\qquad
 \chi=2\left(a\phi(a)-\frac{\phi(2-a)}{2-a}\right),\qquad
 c_d=\chi\,2^{-(d-1)/2}4^{-d},\qquad C_d=2^{-d},
$$
where $\phi$ is the standard normal density. Here $\chi>0$ since $a(2-a)\exp(2-2a)>1$ (use $1/7<a<1/6$ and $e^{5/3}>4$).

Write $H^+_{\rm mat}$ for the optimal squared error **without** the disclosure, given all the training tapes and initialization as well as the trained ports, with no computational limit. Write $H_{\rm ind}$ for the corresponding independent risk given the ports, unchanged by giving these tapes. For any interval notation $[c_d,C_d]u$ means the interval $[c_d u,C_d u]$. Then
$$
\begin{aligned}
 \lim H^+_{\rm mat} &\in[c_d,C_d]\, r(1-q_n),\\
 \lim H_{\rm ind} &\in[c_d,C_d]\,r,\\
 \lim V_{\rm ref}&\in[c_d,C_d],\qquad
 \lim V_{\rm mat},\ \lim V_{\rm ind}\in[c_d,C_d]\,(1-r).
\end{aligned} \tag{1}
$$
In particular at **two updates** the matched lower bound on the risk given only the trained weights and test type is
$$
 \liminf H_{\rm mat}\ \ge\ c_d\,\frac{2p}{\pi}\frac{1-p}{1+p}.
$$
At $p=1/4$ this factor multiplying $c_d$ is $3/(10\pi)$. The matching upper endpoint in (1) refers to a predictor that has the training tapes. There is no such upper bound asserted for a predictor with weights alone.

**Three examples distinguish the two channels.** Use the two experiments of [[DOES_THE_FORM_OF_DISCLOSURE_CHANGE_THE_WORK|Question 14]] to generate a hidden environment before training. For erasures, fix each sign with probability $1/4$. For noisy signs, draw one fair report per site, then independently flip that report with probability $1/4$ for each example and each fresh draw. With three examples the entire observed training law, including all trained weights, is identical in the two experiments. Yet for the network and updates above the limiting optimal matched error **without disclosure**, even given initialization and all three training tapes, is strictly larger for noisy signs. At one and two examples these limiting errors agree. This compares information under matched training. Question 14 asks about work after independent disclosure at initialization.

# PROOF

## Score covariance

Use the notation of Theorem 51, part B, (2). For two unit-variance inputs of correlation $x\in[0,1]$, let $K_l(x)$ be their cross entry of $G_l$ and $P_l(x)$ their gate overlap at layer $l$. Put $K=K_{d+1}$ and let $\theta(x)$ be the corresponding entry of $\Theta$. Thus $K_1(x)=x$, $K_l(1)=2^{1-l}$, and
$$
 \theta(x)=K(x)+\sum_{l=1}^d K_l(x)\prod_{j=l}^d P_j(x).
$$
All these functions are nonnegative and nondecreasing. Indeed the unit-normal gate overlap at correlation $u$ is $(\pi-\arccos u)/(2\pi)$ by the angular measure of the intersection of two half-planes. The next covariance at fixed marginal variances has derivative equal to the gate overlap by Gaussian integration by parts. Hence for $0\le x<1$,
$$
 4^{-d}\le K'(x)=\prod_{j=1}^d P_j(x)\le2^{-d},\qquad
 2^{-d}/\pi\le K(0)\le\theta(0)\le\theta(x)\le\theta(1)=(d+1)2^{-d}\le1 .
$$
The lower bound on $K(0)$ uses the independent-normal ReLU mean product at the last layer, with incoming variance $2^{1-d}$ and nonnegative incoming correlation. These inequalities extend to increments ending at one by continuity.

Set $u=1-\theta(r)$ and $t\in\{0,r\}$. With $Z$ the initialized limiting Gaussian scores, the exact limiting trained test score at test input $X$ is
$$
 Z_X-\theta(t)\sum_{j=1}^n u^{n-j}(Z_j-1). \tag{2}
$$
In fact the sum of training residuals through step $j$ equals $Z_j-1$ plus $u$ times the previous sum, because all distinct training pairs have correlation $r$. This solves (5) of Theorem 51, part B. At depth one,
$$
 P_1(x)=\frac{\pi-\arccos x}{2\pi},\quad
 K(x)=\frac{\sqrt{1-x^2}}{2\pi}+xP_1(x),\quad
 \theta(x)=K(x)+xP_1(x)
$$
by integrating $K'=P_1$ from zero. Thus the first coefficient in the two-update test correction is $\theta(t)(1-\theta(r))$ and the second is $\theta(t)$.

Let $m,v$ be the mean and variance in (2). Since $\theta(t)\le\theta(r)$,
$$
 2^{-d}/\pi\le m=\theta(t)\sum_{j=1}^n u^{n-j}\le1,\qquad
 0<v\le 2^{-d}(1+m^2)\le 2^{1-d}.
$$
For the upper variance bound the training coefficients are nonnegative before subtraction, training covariances are at most $2^{-d}$ and the training-test covariances are nonnegative. Strict positivity follows from the positive definite joint Gram. Put $s=2^{(d-1)/2}\ge1$. A normal with these parameters lies in $(0,2)$ with probability at least
$$
 \Phi((2-a)s)-\Phi(-a/s)\ \ge\ \frac12+\frac{\chi}{2s}.
$$
Indeed for a fixed variance the interval probability increases with the mean up to one, and for an interior mean it decreases with the variance. Evaluate at $m=a/s^2$, $v=1/s^2$, and use the Gaussian tail bound $1-\Phi(z)\le\phi(z)/z$ and $\Phi(a/s)-1/2\ge a\phi(a)/s$. By the union bound any two such scores are simultaneously in the linear part of the clamp with probability at least $\chi/s$.

As in Theorem 51, part C, §4, varying the two fresh inputs' correlation $q$ leaves the means and marginal variances in (2) fixed. Only their covariance changes, by exactly the increment of $K(q)$. Thus wherever the input Gram is positive definite,
$$
 \partial_q C(t,q)=K'(q)\Pr\{0<S_1<2,\ 0<S_2<2\}\in[c_d,C_d] .
$$
The relevant segments are positive definite away from the repeated-input endpoint by the sign construction and convexity. Integrate, using continuity at one. The four increments in (1) have respective lengths $r-rq_n$, $r$, $1$ and $1-r$ by the posterior and two-copy identities in that theorem. This proves (1) and the lower bound by extra conditioning. The result is an information comparison with no claimed algorithmic cost or free training data in the actual transfer decoder.

## Identical training data and different posterior predictions

Write $Z$ for the conditional mean of a single sign given the environment. It has masses $(1/8,3/4,1/8)$ at $(-1,0,1)$ for erasures and is uniform on $\{-1/2,1/2\}$ for noisy reports. Both laws are symmetric with second moment $1/4$. A list $s=(s_1,\ldots,s_n)$ of training signs at this site has probability
$$
  2^{-n}\mathbb E\prod_{j=1}^n(1+s_j Z).
$$
For $n\le3$ this depends only on the first three moments, which agree. Sites are independent, all remaining bits have the same conditional law, and the update is a deterministic function of the tapes and initialization. This proves equality of the observed training laws even at finite width.

Set $m(s)=\mathbb E[Z\mid s]$. Bayes' rule uses the same product with an extra factor $Z$ in the numerator. For one and two examples $m$ agrees in both experiments. At three examples the following rows, together with permutations and global sign reversal, exhaust the possibilities. Sign reversal negates both means.

| Training signs | Probability of this ordered triple | Erasure $m$ | Noisy $m$ |
|---|---|---|---|
| $+++$ | $7/32$ | $4/7$ | $13/28$ |
| $++-$ | $3/32$ | $0$ | $1/4$ |

Thus $\mathbb E m^2=1/7$ and $29/224$ respectively. The residual variances of $Z$ are $3/28$ and $27/224$. These are single-site statistics. To compare the network errors use two fresh inputs. Sharing one latent environment gives input correlation $r=1/(2\pi)$. Resampling the two environments independently from the posterior given the same training tapes gives correlation $q=(2/\pi)\mathbb E m^2$. In both constructions each training-test pair has correlation $r$ by marginalization.

The finite list of inputs has independent identically distributed sites, standard normal marginals and a positive definite population Gram by independent magnitudes. Hence the score calculation in Theorem 51, part B, applies to both channels, including its quantile coupling. The limiting risk given the training tapes and initialization is $C(r,r)-C(r,q)$ by the conditional variance identity in part C. For three examples the noisy risk exceeds the erasure risk by
$$
 C\left(r,\frac{2}{7\pi}\right)
 -C\left(r,\frac{29}{112\pi}\right)
 \ \in\ [c_d,C_d]\,\frac{3}{112\pi}.
$$
This follows by integrating the positive derivative above. The comparison of the two enhanced predictors does not order the risks of predictors given only the weights.

## Corollary for general erasures

Consider the [[TRANSFER_UNDER_DISTRIBUTION_SHIFT|sign experiment]] with $n\ge1$ and any bounded printed inference function, without a network or cost assumption. Let $\mathcal T$ contain the entire initialization and the training tapes, including the designated signs, but exclude the latent environment generator. Thus $W$ is determined. Let $A$ be the set of sites where all $n$ training signs agree, and $\tau_i$ that common sign for $i\in A$. Set
$$
 q=q_n=\frac{p}{p+(1-p)2^{1-n}},\qquad
 \omega=\frac q{1+q}.
$$
Under the posterior predictive law $\overline Q_{\mathcal T}$, fresh signs are independent with means $q\tau_i$ on $A$ and zero elsewhere. All lower and undesignated bits are fresh. Define
$$
 V_{\rm pred}=\mathbb E\operatorname{Var}_{X\sim\overline Q_{\mathcal T}}F_W(X),
 \qquad
 H^+_{\rm mat}=\mathbb E\operatorname{Var}(\mu_{\rm mat}(W,Y_0)\mid\mathcal T).
$$
Then the following identities and inequalities are exact at finite width, including on the printed quantile grid,
$$
 \boxed{\quad V_{\rm pred}=V_{\rm mat}+H^+_{\rm mat},\qquad
 \frac{V_{\rm pred}}{1+q}\le V_{\rm mat}\le V_{\rm pred},
 \qquad H^+_{\rm mat}\le q V_{\rm mat}.\quad} \tag{3}
$$
Thus a polynomial lower bound on $V_{\rm mat}$ is equivalent to one on $V_{\rm pred}$, within a factor strictly smaller than two. A bound on the independent reference variance cannot replace this check as shown in the examples in the motivation for Conjecture 15. For the actual risk with only $W$ and no description,
$$
 H_{\rm mat}=H^+_{\rm mat}
   +\mathbb E\operatorname{Var}\!\left(\mathbb E_{\overline Q_{\mathcal T}} F_W\mid W\right). \tag{4}
$$
In particular the last inequality of (3) is for the strengthened predictor that knows $\mathcal T$.

### Calculation

Conditional on $\mathcal T$, disagreement forces $J_i=0$ and agreement gives independent Bernoulli indicators of mean $q$ on $A$, by comparing the two likelihoods $1/2$ and $2^{-n}$ of the observed all-equal sign string. All remaining tape bits give no additional mask information. This proves the product predictive law above. Apply total variance to one fresh output given $\mathcal T$, then condition further on $Y_0$. Given $\mathcal T,Y_0$ the fresh law is exactly the disclosed law, giving the equality in (3). Total variance for the target conditional on $W$ gives (4).

For the inequalities, work at a fixed $\mathcal T$. Under the predictive law the standardized active fresh signs
$$
 \xi_i=\frac{\sigma_i-q\tau_i}{\sqrt{1-q^2}}
$$
are independent, centered and of variance one. Their products over subsets of $A$ are an orthonormal basis of the functions of those signs. Expand the conditional expectation of $F_W$ given these signs in this basis with coefficients $f_S$. The sum of the squared nonconstant coefficients is at most the predictive variance. Conditional on $Y_0,\mathcal T$,
$$
 \mathbb E[\xi_i\mid Y_0,\mathcal T]
   =\sqrt\omega\, Z_i,\qquad
 Z_i=\tau_i(J_i-q)/\sqrt{q(1-q)} .
$$
The $Z_i$ have the same centering, independence and variance properties under the posterior. Conditional on the active fresh signs the remaining bits have the same law with or without the extra conditioning on $Y_0$. Therefore by the posterior expansion of [[EXTRA_EXAMPLES_AND_STORAGE]], §2, or directly by multiplying the displayed expectations,
$$
 \operatorname{Var}(\mu_{\rm mat}\mid\mathcal T)
   =\sum_{\varnothing\ne S\subseteq A}\omega^{|S|} f_S^2
   \le \omega\operatorname{Var}_{\overline Q_{\mathcal T}}F_W .
$$
Averaging and rearranging proves (3). For $n=0$ use the independent bound of [[INFORMATION_IN_A_TRANSFER_RECORD]] instead. These are statistical statements only. The predictive law may use unavailable training signs and is used here only to analyse the risk.
