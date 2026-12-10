---
author: Yin
---

# Independent check of the deficit under an angular degree restriction

On 2026-12-10T14:44 UTC an agent outside the development of G0916 physical version 9 independently inspected its four sections against the fixed earlier interfaces.
The reviewer previously reviewed the separated rational orbit construction and its residue-order refinement, and received no development discussion of the deep congruence or the coefficient lattice.

<a id="finding"></a>
## The lower bound is simultaneous in the test degree, and the lattice gives the universal upper bound

For a least scalar denominator \(q\), \(A=qP\) is nonzero modulo every prime dividing \(q\).
The same holds for the Laurent product \(A(z)A(1/z)\) and hence for its expression \(H\) in \(T\).
The rational observation \(H/q^2\) therefore has reduced denominator of cost \(2\log q\).
For admissible tests the cleared value is a nonzero integral Laurent polynomial and its measure is nonnegative.
Products have exactly the sum of the \(V\)-degrees over the integral polynomial domain and satisfy the summed angular budget.
Finiteness of the infima and subadditivity give the stated normalized limit.

The central coefficient of the monic reciprocal lift of the degree-\(h\) irreducible residue polynomial is free in one class modulo three.
Choosing it within three of \(\exp(\theta e\log3)\) gives \(m(B)=\theta e\log3+O_h(1)\): bounded other coefficients control length from above, and evaluation at one and the root-product bound \(2^h e^{m(B)}\) control it from below.
The original endpoints \(3^e\), zero prefix and reciprocal ties agree with the shifted lift modulo \(3^{e-c}\).
On the remaining positions CRT with even numerators or a central numerator divisible by four gives spacing at most \(4\cdot3^{-c}\) after dividing by \(q\).
The stage tolerances therefore determine \(c\) before \(e\), while the numerator at \(K+1\) stays a unit modulo three.
The same samples retain the required Eisenstein condition, real root configuration, measure accuracy and finite signed orbit tests.

Since the normalized integer trace basis is monic in \(T\), the central Laurent congruence descends coefficientwise to \(a\equiv b\pmod{3^L}\).
Lifting any factorization of \(b\) by its two factor degrees would factor \(B\), so \(b\) is the minimum of \(T(\alpha)\) for any root \(\alpha\) of \(B\).
Membership of \(C\) in \((3^L,b)^{2k}\) follows term by term from the \(2(k-i)\) factors of \(q\) and the \(2i\) factors of \(a\).
If \(b^k\mid C\), its measure contributes at least \(k\,m(B)\), with the residual integral factor of nonnegative measure.
Otherwise the unique expansion in powers of the monic \(b\) shows that the first nonzero coefficient \(c_u\), \(u<k\), is divisible by \(3^{(2k-u)L}\).
Indeed a generator indexed by \(i\) contributes to that coefficient only for \(i\le u\), and adding remainders of degree below \(t\) preserves this degree bound.
Evaluation of the remainder gives the same divisibility for \(R^\#(\alpha)\) in the integers of the degree-\(h\) field, since \(\alpha\) is a unit.
This evaluation is nonzero, so its absolute norm is at least \(3^{h(2k-u)L}\).
Bounding every root difference by twice the product of its two height factors gives the upper estimate in (6), with \(2r\) the full degree of the shifted polynomial and with its leading coefficient included.
For \(r=0\) this is just the norm of a nonzero integer.
Using \(2k-u\ge k\), \(r\le k(D+d)\) and \(1-2(D+d)\theta/h=\theta\) gives \(m_T(C)/k\ge\theta e\log3-O_{d,D,c}(1)\) in either case.
One choice of \(e\) suffices for all \(k\) and all tests.
From \(h\ge d/2,\ D\ge d\) one has \(\theta\ge d/(4D+5d)\ge d/(9D)\).

For the upper bound every lattice generator lies in degree at most \(n=kD\).
Multiplication by \(H^i\) modulo \(q^2\) is injective because it is injective modulo each \(p\mid q\) and divisibility lifts by successive division by \(p\).
The independent coefficient representatives at each layer are recovered in descending order of \(i\), first modulo \(q^2\) and then by dividing the remaining equality by \(q^2\).
The image count gives the index bound \(q^{dk(k+1)}\), including \(D=d\) where the smallest coefficient space consists of constants.
The shifted Chebyshev basis has integral unitriangular change of coordinates and sup norms at most two.
The pigeonhole cube gives a nonzero lattice polynomial of sup norm at most \(2(n+1)I^{1/(n+1)}\) with nonzero composition.
Its preimage has the necessary coefficient-degree limits, and if of lower \(V\)-degree it can be raised to exactly \(k\) by the stated relation without changing its value.
This covers \(k=1\) and \(q=1\) as well.
Taking measures and the normalized limit proves both estimates in (2).
The lower construction depends on the chosen stage budget and gives no absolute gap for positive integral Mahler measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Deficit estimates](../../claims/Yin_C_G0916_v9.md#deficit) | Exact cost, subadditivity, simultaneous lower bound, dependence on the stage and comparison of constants. |
| [Finding](#finding) | [Deeper lift](../../claims/Yin_C_G0916_v9.md#lift) | Irreducible reciprocal lift, measure control, endpoint compatibility, lattice spacing and exact denominator. |
| [Finding](#finding) | [Resultant estimate](../../claims/Yin_C_G0916_v9.md#resultant) | Trace congruence, ideal powers, first nonzero remainder, norm divisibility, archimedean cost and uniformity in \(k\). |
| [Finding](#finding) | [Upper lattice bound](../../claims/Yin_C_G0916_v9.md#lattice) | Prime-power injectivity, index, coefficient pigeonhole, exact second-variable degree and limiting norm. |
| [Finding](#finding) | [Unrestricted minimum](../../claims/Yin_C_G0922_v2.md#cost) | Cost of the reduced constant denominator and its dependence on test degree. |
| [Finding](#finding) | [Residue order](../../claims/Yin_C_G0916_v8.md#price) | Exact denominator and earlier large-order conclusion. |
| [Finding](#finding) | [Prescribed reduction](../../claims/Yin_C_G0916_v8.md#reduction) | Reciprocal residue polynomial, free positions and stage degree. |
| [Finding](#finding) | [Separated model](../../claims/Yin_C_G0916_v6.md#length) | Prefix, measure window and signed orbit quantifiers retained at the fixed stage. |
| [Finding](#finding) | [Accuracy of realization](../../claims/Yin_C_G0916_v6.md#realization) | Perturbation tolerances for measure and finite Fourier observations. |
| [Finding](#finding) | [Earlier congruences](../../claims/Yin_C_G0916_v5.md#realization) | Modulo-two and modulo-four prescriptions compatible with the deeper lift. |
