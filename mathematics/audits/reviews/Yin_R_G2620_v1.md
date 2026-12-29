---
author: Yin
---
# Counting odd orders in the third fiber

<a id="finding"></a>
## Independent review of the coefficient bound and its arithmetic applications

At 2026-12-29T08:54 UTC I found the full argument of [C967 v1](../../claims/Yin_C_G0967_v1.md#bound) valid at SHA-256 `48AF358C12467019BF843452510CA2B2B0D94C678F06B32BF421BFB3C9F4BFF4`.
Sheng Yin is the human record author.
I worked in a separate agent context and took no part in developing the proof.
I checked the fixed text and necessary mathematical passages and reported my initial finding before consulting earlier assessments, reviews or source inspection conclusions.
I received no development discussion or author defense.

### Uniformity in the order

For each positive integer substitution exponent, a nonzero interior point splits into distinct preimages with the same multiplicity and the same total weight.
This permits \(b\to\infty\) without changing \(c\), even on a sequence of bounded original orders.
The further squaring doubles the order at zero, and all preimages of zero under the covering are unramified.
Every remaining zero of \(1-F\circ p\) has even order, so the winding test gives a single-valued holomorphic square root omitting both signs of one.
The lift has order \(b\) because the target covering is unramified at zero.
The map \(w\mapsto(w-1)/(w+1)\) has derivative two at zero, so \(|t'(0)|=2L_0\) gives \(\pi'(0)=L_0\).
The estimate on \(g/u^b\) includes a constant of modulus one, whose derivative vanishes.
Both \(t\) and \(1-t\) omit zero and one.
Along a finite radial segment the logarithm of \(L_0+|\log|T||\) is absolutely continuous, with hyperbolic derivative bounded by one almost everywhere.
This justifies integration through crossings of \(|T|=1\) and gives (4) by taking the logarithmic differential of \(H\).

The slit product and the embedded disk comparison use only the puncture set.
With \(\tau=1-r\) and \(d=1-|a|\), the far and near contributions per point are bounded respectively by the radial integral of \(C\tau d^2/(\tau+d)^3\) and the area integral of \(C/|z-a|\) on a disk of radius \(O(d)\), both \(O(d)\).
One Blaschke factor cancels the simple logarithmic pole regardless of multiplicity.
The resulting \(J\) is analytic at zero with \(J(0)=c e^{-\sigma(F)}\ne0\).
The empty puncture set gives the same formulas with \(\Delta_\theta=0\).

At fixed \(L\), (5) gives \(1-s^b\ge 1-\exp(-b(1-r)e^{-\Delta_\theta})\gg_L e^{-\Delta_\theta}\) eventually.
The remaining factor in (6) is bounded at this fixed \(L\).
Thus the integral of the positive logarithm on the exceptional rays is \(O_L(\sigma(F)/\eta+\sigma(F))\).
Elsewhere \(0\le b(s-r)\le b(1-r)(1-e^{-\eta})=o(1)\), uniformly.
In the local estimate the factor \(2L_0^2\) is divided by two in \(J\), the metric quotient contributes at most one, and the derivative loss tends to \(1+1/(2L)\).
The error \(O(e^{-L})\) comes from a fixed neighborhood of zero in the target disk.
The mean inequality from Jensen's formula applies also at radii containing zeros of \(J\).
Taking the sequence upper limit before sending \(L\) to infinity gives (1) without a restriction on \(b\sigma(F)\).
I checked the beta series tail \(7/48\) and \(4.45^2<(9/2)(1.41)(3.14)\), giving \(L_0^2<81/4<21\).

### Dyadic levels and the local obstruction

For shrinking strict records the norm of a root to a proper power subfield would have smaller degree and positive total logarithmic measure at most the record value.
This contradicts strict decrease, including at equality of measures.
The reciprocal full powers therefore form distinct irreducible orbits of measures \(2^t\mu\).
In the transition \(U_t(z)U_t(-z)\), cross terms have an even coefficient and squares gain a digit on congruent inputs modulo \(2^s\) for \(s\ge1\).
The first differing coefficient of the two products survives division by a constant-one denominator and has modulus at least \(32\) for \(t\ge4\), also for the stated congruent cyclotomic corrections.
Distinct nontorsion orbits prevent equality in that example.

The bare ratio costs at most \(3\cdot2^t\mu\) at its zeros and poles.
A sequence with this tending to zero and vanishing total odd-order weight for the nonzero interior difference roots would contradict (1), giving the asserted absolute lower bound by subsequence selection.
For arbitrary admissible \(X,Y\), cancellation can change the parity test only at already charged roots.
Off those roots (7) charges at most the distinct interior weight of \(D\) away from zero.
Producing such a subsequence with \(|c|\ge21\) for every shrinking record sequence would thus rule out failure of the unrestricted gap.

I checked primality by trial division through 29 and recomputed the four polynomial products, the trace expansion and the six factors in (8) by integer arithmetic.
The coefficients of \(U_4\) through degree five are \(1,-17,56,-121,181,-209\), with the rest given by reciprocity.
The four discriminants reduce to \(7,556,501,146\), each with 431st power \(-1\).
At \(503,611\) I obtained the pairs \((Q/p,Q')=(375,100),(103,425)\) modulo \(p\), giving lifts \(183459,186156\) modulo \(p^2\).
Iterating \((a,b)\mapsto(-b,a+T_i b)\) from \((1,0)\) reproduces both columns of the power table.
The ninth powers differ from one modulo \(p\), and the two linear corrections to the 27th powers are nonzero in the quadratic residue field.
As a separate check, direct reduction of the next product gives \(U_5(x_1)\equiv p(818+469x_1)\pmod{p^2}\) and \(U_5(x_2)\equiv145+127x_2\pmod p\).

The coordinate construction gives a complete valuation ring with the specified residue field, so the simple lifts are distinct.
The binomial step in (9) gains exactly one at exponent \(p\) since \(p\) is odd.
Cyclotomic factorization then yields equal finite valuations for every allowed correction, including rational scalars and monomials.
The two linear residues have order dividing \(862\), and neither \(41\) nor \(421\) is \(1\) or \(-1\), excluding the other two norm classes after any dyadic power.
Among the norm-one pairs the trace transitions are \(611\mapsto503\mapsto148\).
The residual match is unique since powering by \(h\) permutes the 27th roots.
I obtained \(598p\) for the trace difference modulo \(p^2\).
The second factor in the difference is a unit since the matched residue has order 27, and \(p\nmid h\) preserves the valuation one.
Thus (10) holds for every \(t\ge4\), and parity excludes the identity even with any positive odd exponent on \(U_{t+1}\).

### Scope of the trace tests

The trace of a root of \(D_0\) is \(503/864\) in \((-2,2)\).
I found \(864T_1-503\equiv715p\bmod p^2\) and \(864T_2-503\equiv108\bmod p\).
This removes the discrepancy for those two evaluations alone.
For the stated Salem class the two exterior signs are positive.
On each interval with \(AB<0\), both endpoint prescriptions agree with the interior sign of \(A\).
All required sign changes can therefore be placed where \(AB>0\), with room below 2 for the first change and above \(-2\) for extra roots to the left.
Sufficiently close rational approximation followed by the linear correction of degree below \(2g\) preserves the degree and one real zero in each disjoint neighborhood avoiding the nodes, hence simplicity and all required nonzero residues.
For \(n=\deg D_1\) of the stated parity, the lifted square representatives are \(z^{(n-g)/2}H(z+z^{-1})\) and \(z^{(n-g)/2}K(z+z^{-1})\) modulo the respective powers, where \(z\) is invertible.
After common cancellation, simultaneous vanishing of the first two coordinates at a root of \(D_1\) would force the third to vanish there too.
Consequently \(AB=(AU/V)^2\bmod D_1\) is necessary, and the interpolation supplies only its real sign condition.
Finally the even and odd decomposition follows by multiplying \(P(z)P(-z)\).
In the last example the two powers have disjoint zeros, their difference divided by their sum starts with \(2nz\), and all poles are even.
This gives unbounded \(|c|=4n^2\) at zero cost under the proposed relaxation.

### Sources and limits

I checked the indicated passages of the earlier claims and the corresponding scopes of [R1532](Yin_R_G1532_v1.md#finding), [R2577](Yin_R_G2577_v1.md#finding), [R1890](Yin_R_G1890_v1.md#finding), [R1822](Yin_R_G1822_v1.md#finding), [R1497](Yin_R_G1497_v1.md#finding) and [R1861](Yin_R_G1861_v1.md#finding).
The triple gap and square remainder enter only as comparisons of costs, with the statement scopes checked against [R2614](Yin_R_G2614_v1.md#finding) and [R2592](Yin_R_G2592_v1.md#finding).
I checked the rendered KRS11 arXiv v1 pages 3, 5 and 6 for the omitted values, covering and Hempel equality, [Leh33 p. 477](../../literature/pdf/Leh33.pdf#page=17) for the example and [Hun74 III.2.25, p. 131](../../literature/pdf/Hun74.pdf#page=157) for simultaneous reduction.
Here the two principal ideals are comaximal over both coefficient fields, with intersection generated by \(AB\).
The reduction map on polynomials of degree below \(2g\) is injective by that intersection and bijective by dimension.
I accept the classical inputs at the cited statement scopes, including the covering and Schwarz facts in [R1505](Yin_R_G1505_v1.md#finding), the beta identity in [R1504](Yin_R_G1504_v1.md#source-completeness-and-reliance) and the recorded source inspections below.
I found no outstanding source issue for these uses.
I did not re-audit external proofs, unrelated portions of the earlier claims or the development history.
This finding establishes neither a construction for shrinking records nor a completion of the unrestricted problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0967_v1.md#question) | Single-scale aim, distinct counting rules and open construction. |
| [Finding](#finding) | [Coefficient](../../claims/Yin_C_G0967_v1.md#bound) | All rational functions and sequences in (1), substitutions, punctures, covering lifts and (2)–(4). |
| [Finding](#finding) | [Mean](../../claims/Yin_C_G0967_v1.md#mean) | Holomorphy, (5)–(6), exceptional rays, sharp central estimate and order of limits. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0967_v1.md#powers) | Strict records, arbitrary varying admissible levels, corrections, odd-order weight and conditional implication (7). |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0967_v1.md#obstruction) | All finite arithmetic and every dyadic level from four onward, unrestricted corrections of the specified form and odd exponents. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0967_v1.md#test) | Local correction, both congruences (11), sign construction, remaining necessary condition and even-pole counterexample. |
| [Finding](#finding) | [Unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and normalization for the sufficient condition only. |
| [Finding](#finding) | [Triple comparison](../../claims/Yin_C_G0345_v1031.md#statement) | Coprimality, cancellation and three total measures only. |
| [Finding](#finding) | [Punctures](../../claims/Yin_C_G0345_v915.md#metric) | Disk normalization, covering inputs, slit estimate and integrated excess for arbitrary finite puncture sets of vanishing cost. |
| [Finding](#finding) | [Embedded disk](../../claims/Yin_C_G0345_v915.md#derivatives) | Blaschke compensation of the density ratio only. |
| [Finding](#finding) | [Cover](../literature/KRS11/Yin_U001.md#cover) | Ideal triangle for three omitted values. |
| [Finding](#finding) | [Hempel](../literature/KRS11/Yin_U001.md#hempel) | Derivative, absolute logarithm and equality at minus one. |
| [Finding](#finding) | [KRS11 scope](../literature/KRS11/Yin_U001.md#inspection) | Edition and limits of the recorded statement check. |
| [Finding](#finding) | [Constant](../../claims/Yin_C_G0965_v4.md#three) | Beta integral, series and strict rational bound on the covering constant. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including boundary zeros for the logarithmic mean and polynomial costs. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Strict minima, all-power preservation and equivalence of shrinking records to failure of the unrestricted gap. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on monic irreducible minimizers. |
| [Finding](#finding) | [Smyth inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded coverage of the primary proof and its endpoint qualification. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0933_v8.md#powers) | Reciprocal reversal, trace convention, irreducibility, degree and measure scaling. |
| [Finding](#finding) | [Dyadic congruence](../../claims/Yin_C_G0858_v4.md#construction) | Digit gain, initial congruence and distinct orbits. |
| [Finding](#finding) | [Remainder comparison](../../claims/Yin_C_G0966_v1.md#statement) | Multiplier measure and multiplicity convention only. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0933_v16.md#arithmetic) | Polynomial, reciprocity, exterior root, positivity and preservation of degree. |
| [Finding](#finding) | [Cyclotomic factors](../literature/Bel17/Yin_U001.md#bel17-u001) | Factorization over divisors for every positive exponent. |
| [Finding](#finding) | [Simple lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Unit derivative case of Theorem 9.1 for comparison with the coordinate recursion. |
| [Finding](#finding) | [Residue field](../literature/Hun74/Yin_U006.md#hun74-u006) | Quadratic splitting, Frobenius and norm over the prime field. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25 for the two principal ideals in a polynomial ring with identity. |
| [Finding](#finding) | [Lehmer example](../../literature/pdf/Leh33.pdf#page=17) | Printed p. 477, identification of the polynomial only. |
