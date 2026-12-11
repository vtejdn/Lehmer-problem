---
author: Yin
---

# Review of the bounded cyclotomic cofactor in Pisot-to-Salem transfer

<a id="finding"></a>
## Avoiding the large orders and transferring every initial trace

At 2026-12-11 05:52 UTC an agent for Yin independently checked the full statement and argument of G0147 v141.
The reviewer did not participate in proof development and received the fixed candidates, source note and review assignment without development discussion, author explanations or prior findings.
Both the progression assertion and its trace consequences follow with their stated quantifiers.

For each fixed seed, the torsion calculation gives finitely many possible orders because the rational identities cover every order and each has a pole on only one side at the exterior seed root.
At an occurring order a primitive root fixes exactly one congruence for the delay, and rationality gives the same divisibility test for the full cyclotomic factor.
Hough's definition on printed p. 361 and Theorem 1 on p. 362 cover finite systems with distinct integer moduli and give the inclusive upper bound \(10^{16}\) for the least modulus.
Thus the residues of orders strictly above the cutoff omit an integer, even when those orders share prime divisors.
Passing to its class modulo the lcm of all occurring orders fixes the presence of every lower-order factor as well.
The empty system also allows a progression of positive delays.
This use accepts Hough's published theorem at statement level and does not audit its proof or numerical calculations.

For large delays the winding number forces at least \(n+\deg G-2\) distinct circle roots, while signs on either side of \(\theta\) give an exterior root in each prescribed sufficiently small neighborhood for all sufficiently large delays.
Reciprocity supplies its inverse, exhausting the degree and establishing simplicity.
Unit constant terms place the exterior root and its inverse in the same irreducible factor by their moduli, and Kronecker's theorem accounts for the remaining factors.
Consequently the fixed squarefree cofactor divides the displayed universal product and the residual degree tends to infinity on the progression.
Galois transitivity and uniqueness of the exterior conjugate prevent a power from identifying any two conjugates, for both the Pisot seed and the Salem output.

Newton's identities compare the parent with \(X^nG\) through every index strictly below \(n\).
The cofactor correction is a periodic integral sum of unit-modulus terms of absolute value at most its degree.
Every root of the universal product has order at most \(10^{16}\), so the two-part of its order divides the single chosen power \(A\).
The resulting odd-order multiset is Galois invariant with multiplicities, so squaring permutes it and the corrections at \(Aj\) and \(2Aj\) agree.
Different measures before and after squaring ensure a finite first discrepancy for the powered seed.
Taking \(n>2Ag\) copies every difference up to and including that first index, with the indicated sign and divisor \(g\).

For the index-one implication the two separate trace errors total at most \(2\deg U\).
In the first-trace alternative negation fixes the second trace and changes the sign of the first, so at least one absolute difference is at least the absolute first trace.
Choosing delays separately for each seed keeps the Salem measures in a compact positive interval, also after the fixed power since it multiplies logarithmic measure by \(A\).
A finite dyadic cover then contains a single window on which the indicated quantity is unbounded.
Each implication assumes the relevant unbounded seed data and selects its window from this cover.
The argument gives neither a prescribed short-delay interval nor a sequence of measures tending to zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Progression and factorization](../../claims/Yin_C_G0147_v141.md#progression) | Whole statement and proof, including cofactor multiplicities, eventual degree, convergence and preservation under powers. |
| [Finding](#finding) | [Trace transfer](../../claims/Yin_C_G0147_v141.md#traces) | Whole trace statement and proof, including the universal power, signed first coefficient and conditional dyadic-window implications. |
| [Finding](#finding) | [Finite torsion orders](../../claims/Yin_C_G0147_v140.md#torsion) | Finite seed-dependent set over all delays and the single congruence for each occurring order. |
| [Finding](#finding) | [Circle roots and signs](../../claims/Yin_C_G0147_v140.md#roots) | Distinct circle roots from winding, signs near the seed, root allocation by norm and unchanged power degrees. |
| [Finding](#finding) | [Initial traces](../../claims/Yin_C_G0147_v140.md#comparison) | Newton-sum identity at indices strictly below the delay. |
| [Finding](#finding) | [Fixed-seed completion](../../claims/Yin_C_G0147_v26.md#seed) | Fixed-seed torsion argument and reciprocal root-pair allocation underlying the v140 interfaces. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Characterization of the monic unit factors all of whose roots are on the circle. |
| [Finding](#finding) | [Hough's covering theorem](../literature/Hou15/Yin_U001.md#hou15-u001) | Definition and Theorem 1 compared with the printed source, and applicability to the finite high-order classes. |
| [Finding](#finding) | [Measure window](../../claims/Yin_C_G0147_v118.md#coefficient) | Scope of the cited criterion and negation identity used for the index-one consequence. |
