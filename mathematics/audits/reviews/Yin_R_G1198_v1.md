---
author: Yin
---

# A large residue order in a denominator certificate

On 2026-12-10T14:19 UTC a reviewer outside the development of G0916 physical version 8 independently inspected its three sections and the earlier interfaces on which the proof relies.
The reviewer used the fixed conductor-cost registration text and the registered exact-cost, degree-threshold and model results.
The reviewer previously reviewed physical versions 5 through 7 and received no substantive development discussion for this construction.

<a id="finding"></a>
## Each degree in the observation forces multiplicity at all primitive residues of the prescribed order

The degree cost is valid for every nonzero composition attaining the exact minimum with positive \(V\)-degree \(k\).
It applies to the squared modulus of the chosen seed in the separated orbit construction.
The proof also verifies the conditional implication for a sequence whose values approach their full minima with vanishing absolute error.

At every fixed stage \(K\), the finite frequency list and the approximating outer polynomial are chosen before the final phase degree.
The earlier construction permits an arbitrarily large resulting power-of-two total degree \(d\), so one can impose \(d\ge4(K+1)\).
Then \(t=d/2-K-1\ge d/4\) is a positive integer.
The integer \(N=3^t+1\) divides \(3^{2t}-1\) and exceeds \(3^j-1\) for every \(1\le j\le t\).
Every proper divisor of \(2t\) is at most \(t\), so the Frobenius orbit of a point of order \(N\) has length \(2t\).
The Frobenius power \(3^t\) maps every point on the orbit to its inverse, and there are no inversion-fixed points as \(N>2\).
Consequently the separable minimum \(\Psi\) has constant term one and is reciprocal.
The support of the prescribed shifted reduction is between indices \(K+1\) and \(d-K-1\), inclusive, so both zero segments and the reciprocal coefficient ties are respected.
The fixed nonzero endpoint numerators equal \(q=3^e\) and already reduce to zero.
The paired free coefficients can satisfy the specified class modulo three and the old evenness condition, and the central numerator can satisfy its class and divisibility by four.
These are congruences modulo six or twelve, with free coefficient spacing tending to zero upon division by \(3^e\).
The entry at \(K+1\) is one modulo three, so no common factor can be removed from the denominator.
This keeps the same shift-Eisenstein test, simple reciprocal real and circle root configuration, powered degrees, finite Fourier accuracies and the original accuracy in the actual exterior measure.

The Laurent product \(A(z)A(1/z)\) is nonzero modulo three, because both factors are nonzero in the Laurent domain.
It is a polynomial \(H\) in \(T\) of degree \(d\) over the integers, and it cannot have every coefficient divisible by three.
Thus \(H/q^2\) meets the joint-content and coprimality hypotheses of the exact-cost theorem, including when the permitted \(V\)-degree is \(k>1\).
Its minimum is \(-2k\log q\).
For a nonzero composition, clearing \(q^{2k}\) gives a nonzero integral \(C\) of degree \(D\le \deg_T G+kd\).
Both endpoint coefficients of \(z^D C(2+z+z^{-1})\) equal the leading coefficient of \(C\), and the degree is \(2D\), also when \(D=0\).
At measure zero this integer polynomial has leading coefficient \(\pm1\) and all roots on the circle by its nonzero integer constant term and Jensen's formula.
Kronecker therefore gives the asserted signed cyclotomic product, whose reduction stays nonzero, including the possible constant case before the multiplicity test.

Only the term \(G_k(T)H(T)^k\) remains in the cleared expression modulo three.
At the nonzero point \(w\), each of \(A(z),A(1/z)\) has a simple zero after reduction, the second because inversion has a nonzero derivative and \(w^{-1}\) is another simple root of \(\Psi\).
The factor \(z^D\) is a local unit there.
These observations give multiplicity at least \(2k\), including any further zero from the coefficient \(G_k\).
For any index \(3^j M\) with \(3\nmid M\) the reduced cyclotomic polynomial has exactly the primitive \(M\)-th roots as its zeros, each of multiplicity \(\varphi(3^j)\), using multiplicity one at \(j=0\).
This follows by reducing the cyclotomic quotient at successive powers of three and using separability of \(z^M-1\).
Only \(M=N\) can contribute at \(w\), and every factor contributing there supplies the same multiplicity to all \(\varphi(N)\) primitive points, even when those points occupy different Frobenius orbits.
It follows that \(2D\ge 2k\varphi(N)\), giving the stated angular degree after subtracting \(kd\).
The estimate \(\varphi(N)^2/N\ge1/2\) follows from the prime-power product, where only an exact factor of two can give a factor less than one.
With \(N>3^{d/4}\), this proves the exponential bound.

Below the degree threshold, Jensen still gives \(m(L)\ge0\) and the preceding argument excludes equality.
Thus a sequence of such tests would yield actual integer polynomials with positive logarithmic measures tending to zero precisely when the absolute defects \(m(G(T,Y))+2k\log q\) tend to zero.
Relative accuracy, exact attainment at unrestricted degrees, and the existence of the rational samples alone give no such sequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Proportional angular degree](../../claims/Yin_C_G0916_v8.md#price) | Every positive \(V\)-degree, reduced cost, degree bound, totient estimate and scope of attainment. |
| [Finding](#finding) | [Prescribed bad-prime reduction](../../claims/Yin_C_G0916_v8.md#reduction) | Exact residue order, reciprocal Frobenius orbit, fixed zeros, CRT on free coefficients and preservation of the real construction. |
| [Finding](#finding) | [Cleared certificate](../../claims/Yin_C_G0916_v8.md#certificate) | Exact degree, Kronecker, cyclotomic multiplicities in characteristic three and the absolute-error condition for a counterexample. |
| [Finding](#finding) | [Exact cost](../../claims/Yin_C_G0922_v2.md#cost) | Joint primitivity of the squared modulus and attainment without an angular degree bound. |
| [Finding](#finding) | [Earlier degree obstruction](../../claims/Yin_C_G0916_v7.md#budget) | Separate scope of a test with any negative value. |
| [Finding](#finding) | [Separated rational orbit family](../../claims/Yin_C_G0916_v6.md#length) | Sharp prefix, root and signed-sum conditions inherited by the modified samples. |
| [Finding](#finding) | [Stage parameters](../../claims/Yin_C_G0916_v6.md#realization) | Final degree flexibility and prescribed accuracy of the perturbed measure. |
| [Finding](#finding) | [Congruences and root approximation](../../claims/Yin_C_G0916_v5.md#realization) | Modulo-two and modulo-four conditions, reciprocal coefficient space and the open approximation requirements. |
