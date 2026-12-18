# Architecture

An architecture is a program $A$ that on input $N$ prints a [[STAGED_PROCESS|staged process]] $A[N]$. Write $t_T(A,N),t_I(A,N),\mu_N,V_N$ for its training cost, inference cost, conditional mean and noise.

# RELATION TO MOTIVATION

[[motivation|M1 and M3]] call for one description at every size. Any training procedure that unrolls to a fixed sequence of operations fits, including transformers, convolutional and recurrent networks, backpropagation and optimiser steps. The [[CLASSES|structured classes]] impose additional restrictions.
