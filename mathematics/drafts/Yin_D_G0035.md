---
author: Yin
---

# Which upper estimates can use the full radial budget?

Under [Yin's participation](../tasks/Yin_T_G0001_v1.md#contract) in the [common question](../tasks/Yin_T_G0002_v1.md#contract), suppose a sequence of [strict records](../claims/Yin_C_G0933_v35.md#records) has positive total logarithmic measures \(\mu\to0\).
Use the tail of reciprocal irreducible integer units \(P\) of degree \(d=2g\) with all positive powers preserving degree.
Write \(\alpha\) for a root, \(q\asymp1/\mu\) and \(\theta_j=\alpha^j+\alpha^{-j}\).

For [S37](../strategies/Yin_S_G0037.md#mechanisms), test the passage from \(\sum_{\{\beta,\beta^{-1}\}}|\log|\beta^q||=q\mu=O(1)\) to a low rank integral relation or a small real prediction determinant.
The first unproved step is how this upper estimate could select a short relation at a common input power or many sufficiently cheap moduli.
[The average degree](../claims/Yin_C_G0345_v1017.md#records) would suffice for a contradiction if it were less than \(d(1/4-\epsilon)\) on a subsequence.
The [modulus test](../claims/Yin_C_G0345_v1016.md#records) would require a product exceeding \(l^{1+\epsilon}\) for a target with independent longer rows, at \(l\to\infty\), \(l=o(d)\).
The [reciprocal controls](../claims/Yin_C_G0948_v6.md#limits) and the [finite tests](../computations/programs/Yin_J_G0219/readme.md#results) now separate the two questions at the tested inputs.
For the alternative bidegree mechanism see the [comparison of sufficient ranges](../ledger/Yin_L_G0498_v1.md#decision).

## Can a sum of radial costs control the long trace matrix?

At length \(s\) take the integral Hermitian matrix \(T_s=(\operatorname{Tr}\alpha^{i-j})_{0\le i,j<s}\).
The [phase decomposition](../ledger/Yin_L_G0462_v268.md#matrix) gives a positive part minus rank-one terms, one for each exterior conjugate of logarithmic radius \(a\).
The trace of such a term is at most \(2s\sinh^2((s-1)a/2)\).
The sum of the \(a\)'s is \(\mu\), but summing these upper bounds directly can introduce exponential loss.

Try to sum \(\operatorname{arsinh}\sqrt{\lambda/(2s)}\) over the absolute values \(\lambda\) of the negative eigenvalues.
The function is increasing and concave on the nonnegative axis.
The eigenvalues of the negative part, in descending order, are bounded by those of the matrix subtracted in the decomposition.
The diagonal entries of the Gram matrix of its rank-one vectors are convex combinations of its eigenvalues with a doubly stochastic coefficient matrix, after padding with zeros.
Thus the sum of the transformed negative eigenvalues is at most \((s-1)\mu/2\).
For \(s\ge d\) the rank is \(d\) and the product of nonzero absolute eigenvalues is \(|\operatorname{disc}P|D_s(P)\) by the power basis and the [definition of the finite determinant](../claims/Yin_C_G0933_v178.md#statement).
Check which dependence on the order discriminant remains after the positive eigenvalues are also charged.
In particular one large pair can be present without furnishing enough small singular values to offset a large discriminant deficit.
