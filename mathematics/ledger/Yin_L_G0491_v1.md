---
author: Yin
---

# Why a calculation at one ramified prime does not separate torsion factors

<a id="question"></a>
## Torsion in the two orders

On 26 December 2026 UTC two strategy delegates for Sheng Yin examined prime power torsion in the [interpolation test](../strategies/Yin_S_G0028.md#test) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [common contract](../tasks/Yin_T_G0002_v1.md#contract).
One found the local obstruction below and the other examined the passage to higher powers.
I record the failed test and the distinction between the local and global questions.
This is unreviewed exploration.

Let \(R\) and \(S\) be orders in number fields.
If every torsion unit in \(R\otimes_{\mathbb Z}S\) is a product of torsion units from the two factors, then the array of values at pairs of embeddings has rank one.
The [integral estimate at small rank](../claims/Yin_C_G0904_v296.md#lattice) and the [dyadic argument](../claims/Yin_C_G0904_v300.md#odd) suffice for the powers of two in our application.
In a proof for odd \(p\) one might first try to show that on the product of two inertia orbits every multiplicative rectangle is trivial.
This already fails over \(\mathbb Z_3\).

<a id="local"></a>
## A tame example

Use
\[
 A=\mathbb Z_3[X,Y]/(X^8+3,Y^8+3).
\]
In the algebra over \(\mathbb Q_3\), set \(T=Y/X\).
Then \(T^8=1\).
In \(\mathbb Z_3[T]/(T^8-1)\) lift \(T+T^3\bmod 3\) to \(B\) with \(B^3=B\).
Indeed the cube is initially \(T^3+T^9=T^3+T\bmod 3\).
At step \(j\ge1\) adding \(3^j b\) to a solution \(B_j\) modulo \(3^j\) changes \(B_j^3-B_j\) by \(-3^j b\bmod 3^{j+1}\).
This recursively determines the lift since the ring is free of finite rank over \(\mathbb Z_3\).

In the rational algebra write
\[
                      U=1-\tfrac32 B^2+\tfrac12 X^4 B.
\]
We have \(U\in A\), since \(3T^j=-X^{8-j}Y^j\) for \(0\le j<8\) and \(X^4(T+T^3)=X^3Y+XY^3\).
At any pair of roots, \(B\) takes one of the values \(0,1,-1\), so \(U\) is a cube root of unity by \(X^8=-3\).
These evaluations separate the elements of the rational algebra and \(A\) is torsion-free, hence \(U^3=1\) in \(A\).

Let \(\pi^8=-3\) and \(\zeta=(-1+\pi^4)/2\).
On both axes take \(\pi,-\pi\), which are in a single inertia orbit since the polynomial is Eisenstein even after an unramified base extension.
The lift has \(B(1)=-1\), \(B(-1)=1\), giving the array
\[
            \begin{pmatrix}\zeta^{-1}&\zeta\\ \zeta&\zeta^{-1}\end{pmatrix}.
\]
The product of the diagonal entries divided by that of the other entries is \(\zeta^{-4}\ne1\).
There is no rational polynomial giving the same \(B\) on eighth roots of unity.
Indeed at a primitive eighth root \(\omega\) the residue of \(\omega+\omega^3\) has square \(-2\bmod3\), and the lift at \(-\omega\) has the opposite nonzero sign.
Yet \(\omega,-\omega\) are conjugate over \(\mathbb Q\).
Thus the prescription on the local tensor does not provide a global example.

<a id="global"></a>
## Comparing the coefficient conjugates

For the global question one may enlarge the second order to all algebraic integers.
Suppose \(w^p\) is in the first factor and the quotients \(g(w)/w\) for conjugations of the second factor are all products of \(p\)-th roots from the two factors.
If \(R\) has no primitive \(p\)-th root for odd \(p\), all these quotients are scalar, forcing rank one.
Otherwise, fixing a primitive \(\epsilon\in R\), write \(g(w)/w=\epsilon^{a_g}\otimes b_g\).
The exponents define a character to \(\mathbb F_p\) because the action fixes the first factor.
The delegate proposed excluding nontrivial characters by comparing the discriminant of the cyclic degree-\(p\) field cut out by the character with the determinant of the \(p\)-point Fourier matrix.
Such a step alone would still require the original assertion for all elements of order \(p\).
In particular, excluding invariant residual classes would leave the case of a nonzero space with no invariant vector.
The failure of the local test is one reason to retain the [field hypotheses for conjugation](../claims/Yin_C_G0904_v300.md#torsion).
Even a global separation result would leave the [centered cost after descent](../claims/Yin_C_G0933_v146.md#centered) to be controlled.
