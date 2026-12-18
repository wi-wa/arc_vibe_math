# Staged process

A staged process is a [[PROCESS|process]] $C$ with a training set of nodes $T$, closed under taking parents and containing no output. The model $W$ consists of the nodes of $T$ with a child outside $T$. The remaining nodes form the inference part.

Each edge belongs to the part of its head. Write $t_T(C)$ and $t_I(C)$ for the two edge counts. When given to a program, the nodes of a part are numbered in order, starting with the model nodes for inference. The conditional mean and noise are

$$
\mu_C(W)=\mathbb E[f_C\mid W],\qquad V_C=\mathbb E\operatorname{Var}(f_C\mid W).
$$

# RELATION TO MOTIVATION

[[motivation|M1 and M4]] distinguish the entire training run, with random initialisation and data, from processing one fresh sample. $W$ represents trained weights, $\mu_C(W)$ is the target, $V_C$ the mean squared error of one sample, and $t_I$ the unit of budget.
