# Circuit

A circuit over a [[LANGUAGE|language]] $L$ is a finite nonempty directed acyclic graph with a fixed topological order. Each node of in-degree $k\ge1$ carries an arity-$k$ gate applied to its parents in order. A parent may occur more than once. Nodes of in-degree zero are inputs and every input has a child.

Nodes of out-degree zero are the outputs $o_1,\ldots,o_r$ in order. The circuit value is

$$
f_C=\sum_{j=1}^r o_j 2^{1-j}\in[0,2).
$$

The cost $\operatorname{cost}(C)$ is the number of edges.

# RELATION TO MOTIVATION

[[motivation|M6]] requires bounded quantities and finite precision. Counting edges charges for computation. Circuits printed by estimators can also read weights and advice.
