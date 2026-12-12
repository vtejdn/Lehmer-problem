---
author: Yin
---

# Minimum support at prime-power precision

<a id="finding"></a>
## Independent review of the formula and its applications

2026-12-12T05:28 UTC, human record author Yin.
A separate agent outside proof development read the fixed claim and its cited inputs without exploration notes, proof-generation dialogue, author explanations or an earlier verdict on this claim.
The inspection covers all five sections of G0147 v195.

The unit constant term makes the bilateral shift invertible and gives a period modulo the specified prime power.
I checked the atomic criterion from the atomless mean-square estimate and uniform almost periods through the bilateral integral recurrence lift and rational Fourier inversion.
It gives necessity for arbitrary complex corrections and sufficiency for the chosen complete primitive orbits, including the empty selection.

Grouping residue roots by multiplicative order preserves Frobenius orbits and separates coprime factors even with multiplicities.
The coefficient correction map for the monic lifts is an isomorphism by reduction modulo each factor, so the resulting projections split the initial-block lattice.
In the component of order \(h\), \((E^h-I)^r\) vanishes modulo \(p\).
Raising to the next indicated power of \(p\) and, for two, squaring once more gives the congruence for the geometric sum.
Its quotient by \(p\) is a unit, and dividing out the other cyclotomic factors preserves this property and commutation with the shift.
Thus every high level contributes exactly one unit of divisibility up to the cap, including on a nonsemisimple component.
The low-level search size follows from \(2^{\lceil\log_p r\rceil}\le 2r\), including \(r=1\).

For a fixed low subset the cheapest sufficient high levels are consecutive, and costs on distinct components add.
The sum of the weights through level \(k\) is \(p^k\), which is at most any subsequent weight.
This proves that some minimum-cost choice has the smallest feasible maximum level even in a dyadic tie.
Each active component forces the corresponding order to divide every atomic period, and finite Fourier inversion gives equality for the constructed least common multiple.
For odd primes the strictly superincreasing weights distinguish all subset costs within a component.
Reversal of an integral lift gives reciprocal real weights for even residues after symmetrization at odd modulus.
At two the two lifts on the higher-precision support agree modulo \(2^{b+1}\), so their mean is integral and gives the required precision after division by \(2^b\).
Integral Ramanujan sums allow the weights to be made positive in both constructions.

I checked coefficient contraction and the logarithmic derivative giving bilateral integrality of the normalized trace difference, the degree-\(2d\) annihilator, and the precision needed before division.
For the quartic, the signs of the quadratic at \(0,1,2,29\) locate its two roots, giving one exterior reciprocal pair and two unit-circle roots.
I read Theorem 4.1 and its proof on printed pages 3–4 of Conrad's retained note and checked its monic Eisenstein hypotheses at five for the translate with constant term \(-45\).
Modulo five the quartic and both powered characteristic polynomials have root order one only.
I recomputed the example by binary powering the companion matrix modulo \(5^{4+e}\), tracing it at the required indices, and evaluating the three low cyclotomic operators on the resulting divided differences.
The 24 capped depths agree entry by entry, and minimizing the costs at each precision gives \((5,25,125,625)\), \((0,0,4,24)\), and \((0,0,0,4)\) for exponents one through three.
This verifies the finite support and period conclusions and the stated applications.
The bound counts subsets per residue order and supplies no estimate for Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Minimum support](../../claims/Yin_C_G0147_v195.md#minimum) | General bilateral recurrence, finite formula, least period and subset bound. |
| [Finding](#finding) | [Local action](../../claims/Yin_C_G0147_v195.md#local) | Coprime factor lifting and splitting, multiplicities, and odd and dyadic high-level estimates. |
| [Finding](#finding) | [Joint attainment](../../claims/Yin_C_G0147_v195.md#period) | Componentwise minimization, least period, odd-prime uniqueness and positive reciprocal correction. |
| [Finding](#finding) | [Trace applications](../../claims/Yin_C_G0147_v195.md#traces) | Bilateral integrality, recurrence and precision, ordinary traces, and dyadic positivity. |
| [Finding](#finding) | [Quartic](../../claims/Yin_C_G0147_v195.md#example) | Salem property, sole residue order, every depth entry and all twelve costs. |
| [Finding](#finding) | [Atomic criterion](../../claims/Yin_C_G0147_v190.md#atomic) | One-sided measures, bilateral periodic part, integral lifting, full primitive orbits and odd-modulus positivity. |
| [Finding](#finding) | [Trace identity](../../claims/Yin_C_G0147_v193.md#generating) | Coefficient contraction and integral logarithmic derivative for positive and negative indices. |
| [Finding](#finding) | [Monic Eisenstein criterion](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad's Theorem 4.1 and its application to the translated quartic. |
