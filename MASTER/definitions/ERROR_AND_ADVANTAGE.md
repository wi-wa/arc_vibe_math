# Error and advantage

For a [[EXPLAINER|pair]] for $A$ define

$$
a_{N,m}=\mathbb E\big(f_{B[N,m]}(W,\pi,R)-\mu_N(W)\big)^2,\qquad
G_{N,m}=\frac{V_N}{m a_{N,m}}.
$$

Set $G_{N,m}=\infty$ if $a_{N,m}=0$. Average over all inputs of $A[N]$ and all private random inputs.

# RELATION TO MOTIVATION

[[motivation|M4]] fixes the architecture and scale and averages over initialisation and data. Since $m$ independent samples have error $V_N/m$, the advantage counts the equivalent samples obtained per sample paid for.
