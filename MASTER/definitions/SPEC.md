# Spec

A spec is a pair $s=(A,N)$ with $A$ [[ADMISSIBLE|admissible]]. Its length is

$$
\ell(s)=|A|+\lceil\log_2(N+1)\rceil.
$$

# RELATION TO MOTIVATION

[[motivation|M1 and M2]] require a finite description for an [[ANALYSER_AND_UNIVERSAL_PAIR|analyser]]. Admissibility gives $\ell(s)\le\log_2\operatorname{cost}(A[N])+O_A(1)$. Within one architecture the cost grows at least exponentially in the varying part of the spec.
