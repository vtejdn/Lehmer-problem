---
author: Yin
---

# Independent review of multiplicity for sums with cyclotomic poles

<a id="finding"></a>
## Finding on C963 v1

At 2026-12-29T00:27 UTC I found the full mathematical argument of [C963 v1](../../claims/Yin_C_G0963_v1.md#origin) valid, including the sufficient condition, the restrictions on possible zeros and the two constructions on the same prime intervals.
The inspected candidate had SHA-256 A4E179DA43546D588080A6BE543F7B45C0699B5A6BE001CC731C85D9750AF9F1.
I was the separate reviewing agent for Sheng Yin and had no role in developing the proof.
I formed and reported my first findings from the candidate and the necessary mathematical passages before consulting prior assessments or review conclusions.
I then checked the cited evidence and the scope of the earlier reviews.
The draft, discussions, strategy and attribution of the development were outside this inspection.

### Measure and examples

For any nonempty finite support the last frequency has an uncancelled simple pole, also for the singleton index one.
At a nonzero nontorsion zero the clearing factor is a unit locally.
Separability gives rational divisibility by the indicated power of the minimal polynomial, and the product of that primitive power and a primitive cofactor is primitive, so the scalar left by clearing denominators is integral.
The root formula retains the leading coefficient, and the measure-one characterization gives strict positivity for the logarithmic measure of the minimal polynomial.
The logarithms of the numerator and clearing polynomial are integrable even at circle zeros.
In the half moment the averaged integrand is \((1+u^2)/(1+u^4)\), whose integral on the positive half-line is \(\pi/\sqrt2\) by \(y=u-1/u\).
Thus the normalized moment is \(\sqrt2\), and concavity, square-root subadditivity and \(\sqrt{|b_n|}\le |b_n|\) give all of (1).
The sufficient condition would give positive total logarithmic measures tending to zero even with varying degrees.

Differentiating the trace identity gives the four reduced fractions used to prove (2).
I obtained \(2t^4-4t^3-10t^2+12t+18\) over \(D_0\) after removing \(z-z^{-1}\).
At \(t_0>2\) the denominator and both local derivative factors are nonzero, giving exactly two copies, unchanged at every preimage under a positive power.
For (3) the respective logarithmic counts divided by \(r^2\log r\) have lower bound tending to \(8\log 2\) for the subsets and upper bound tending to \(2\) for their images.
Subtracting distinct subsets cancels every required odd moment, forces even cardinality by parity and leaves disjoint odd and doubled indices with cost \(3|S|\).
The odd Taylor series in the unramified coordinate \(x\) gives the claimed order.

### Primitive points and signed orders

For odd cardinality the reduction of \(E_S\) is the squarefree divisor \(D_S\) of \(z^L+1\) modulo two, and a monic factor retains its degree there.
The leading coefficient bound for logarithmic measure below \(\log 2\) follows directly from the root formula.
For even cardinality the surviving term at a primitive \(2n\)-th root contributes exactly \(-c_n D_S/(z^n+1)\) after halving and polynomial cancellation.
For each other \(m\), removing the common factor at \(g=\gcd(m,n)\) leaves the indicated quotient with an integral inverse since \(m/g\) and its inverse modulo \(2n/g\) are odd and \(n/g>1\).
The product covers the remaining simple factors, proving the unit assertion and its inheritance by primitive divisors.
If every indicated value of \(P\) had modulus one, the reciprocal product minus \(z^d\) would have more than \(2d\) distinct zeros by (5), despite its nonzero leading term.
For distinct odd primes the shared factor is just \(z+1\), and \(k\ge3\) suffices since the sum of the \(n-1\) exceeds two.

The logarithmic derivative gives (6) with residue \(2\lambda\xi w(\xi)\).
Between regular endpoints the change of the boundary imaginary part is minus \(\pi\) times the signed discrepancy, and its mean is zero, so its essential supremum in absolute value is at most \(\pi A\).
For each fixed list the argument bound inside the disk gives \((\operatorname{Im}J)^2\le(\pi\sum_n |a_n|/2)^2\).
The radial means of \((\operatorname{Re}J)^2\) and \((\operatorname{Im}J)^2\) agree since \(J^2\) has zero constant coefficient.
The two limiting steps also follow by uniform convergence off arbitrarily short arcs around the finitely many singularities, bounding the omitted integral of \((\operatorname{Im}J)^2\) by a constant times their length and dropping the nonnegative contribution of \((\operatorname{Re}J)^2\) there.
Thus the joint height is at most \(\pi A/2\) even if the two products share factors.

I checked the translation and rounding argument for the presentation in [C147 v203](../../claims/Yin_C_G0147_v203.md#estimate) and its separation and digit estimates against [R1480](Yin_R_G1480_v1.md#finding).
This use has precisely the normalized arclength required there.
Integer length bounds term count, and squaring the resulting double exponential only enlarges the absolute constant in (7).
Even at a common zero of the presentation, multiplying by its two polynomials cannot lower the order of a zero of \(H\).
The resulting polynomial is nonzero and the Euler derivatives of orders zero through one less than its term count give an invertible Vandermonde matrix at every nonzero point after scaling the columns.
Divisibility inversion forces a common nonzero order magnitude to divide every \(a_n\), hence to equal one.
Alternating such orders give \(A\le2\), while the separate tests for alternating coefficients use opposite monotonicities at \(x\) and \(-x\) for odd indices and \(x>1\).

### Resultants, cost and substitution

At any maximal occupied index the geometric sums with inverse exponents give units modulo \(\Phi_n\), so the image of multiplication by \(P^k\) contains the full scalar lattice for \(2b_n\).
The case \(n=1\) has no other occupied index.
The complementary coordinate columns in the minor argument supply exactly \(j\) scalar factors, including the empty-minor case, proving (10).
For \(\ell\nmid n\) squarefreeness gives \(j\le d\), since primitive \(P\) has nonzero reduction, proving (8).
For \(n=\ell^a u\) the reduction \(\Phi_u^{e_\ell}\) bounds \(j\) by \(e_\ell j_1\), and eliminating columns for multiplication by \(P\) shows \(v_\ell(R_n)\ge j_1\).
For \(\ell\mid R_n\) this nullity is positive, giving (9) independently of the degree.
A prime divisor of \(R_n\) outside \(n\) would force \(2|b_n|\ge2^k\), and any remaining prime divisor must divide both \(n\) and \(2b_n\).

For the specified quadratic, \(P(1)=-1\) excludes \(p\) from \(R_p\), and the reciprocal geometric sums give \(R_p\ge\alpha^{p-1}\).
Thus (8) and \(p-1\ge N\) give the lower bound for every allowed support.
For the upper bound the translated trace polynomials start with lengths \(4,14\) in degrees one and two, and the recurrence gives the bound \(5^p\) for positive indices.
The truncated geometric inverse shows that the first \(k\) coefficients of \(q_p C'_p(3+X)/(p(C_p(3+X)-2))\) are integers bounded in absolute value by \(kp5^{pk}\le L\).
Since \((M+1)^2>4kLM+1\), the collision gives a nonzero vector, and scaling by the \(q_p\) preserves nontriviality with \(\log(2B)\le\log(4kLM)=O(kN)\).
The trace map is unramified at \(\alpha\).

The finite Euler products dominate the harmonic sums, so a summable dyadic bound on prime reciprocals is impossible.
Along the resulting arbitrarily large intervals, \(r=\lfloor N^{1/6}\rfloor\) gives \((r+1)(r+2)\log(2N)=o(\sqrt N)\).
The even moments including degree zero cancel the regularized series \(xH(e^x)\) through degree \(2r+1\).
One can take the same \(k=2r+1\) at both points since \(2k\le\sqrt N\) eventually.
The cost per copy then tends to zero at one and diverges at the fixed nontorsion point.

At each finite point over one, coprimality makes the substituted denominator nonzero and the residual quotient a local unit.
The exact order is therefore \(ke\) for local degree \(e\), giving the asserted primitive divisibility and measure comparison even with ramification.
Power lifts preserve torsion and are unramified at nonzero finite points.
The cited fixed-point maps recover \(\alpha\) from its power and have no boundary zeros or poles by reflection and reduction.
The other two constructions prescribe factors before choosing coefficients.
These comparisons supply no existence assertion for varying nontorsion zeros with \(\log B=o(k)\).

### Source scope

I accept the circle formula and the measure-one characterization at the recorded Smy08 scope, including the product and multiplicity convention, and the content lemma over \(\mathbb Z\) at the recorded Hun74 scope.
I found no missing substantive source input for this argument.
I used those source inspections without rereading the original books or papers.
I did not recheck the separate second-moment theorem in C147 v203 or the full results cited only for comparison.
This finding covers the intermediate claim and leaves the Lehmer question open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0963_v1.md#origin) | Mathematical scope of the two costs and the remaining existence question. |
| [Finding](#finding) | [One zero](../../claims/Yin_C_G0963_v1.md#criterion) | All finite nonempty integral supports, nonzero nontorsion zeros, clearing, integrability and (1). |
| [Finding](#finding) | [Double zero](../../claims/Yin_C_G0963_v1.md#double) | Trace fractions, (2), exact order and positive power lifts. |
| [Finding](#finding) | [Torsion](../../claims/Yin_C_G0963_v1.md#torsion) | All sufficiently large orders, subset count, signs, parity, cost and (3). |
| [Finding](#finding) | [Units](../../claims/Yin_C_G0963_v1.md#units) | Odd indices incomparable under divisibility, both parities, (4), (5) and the prime case. |
| [Finding](#finding) | [Alternation](../../claims/Yin_C_G0963_v1.md#alternation) | Normalization, radial limits, height, multiplicity at all nonzero finite points and both sign tests. |
| [Finding](#finding) | [Resultants](../../claims/Yin_C_G0963_v1.md#resultants) | Every maximal index, primitive factors without torsion roots, (8)–(10) and the small-cost consequences. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G0963_v1.md#band) | Both bounds for all admissible integer pairs and the common sequence of intervals and orders. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0963_v1.md#substitution) | Local orders, primitive fiber and measure, trace lifts and comparisons. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and the sufficient refutation direction only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Normalized circle integral, integer leading coefficient, multiplicativity and the precise measure-one criterion. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, printed pp. 162–163, applied to primitive products and integral divisibility. |
| [Finding](#finding) | [Positive factors](../../ledger/Yin_L_G0450_v1.md#positive-factor-counterexample-bridge) | Comparison of multiplicity counting with the single-factor division in (1). |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v203.md#estimate) | Integer length bound for arbitrary nonzero integral pairs with normalized arclength. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Box growth, disjoint masses and size bound. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Rounded entropy, separation and the length conclusion. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Energy and first nonzero coefficient for integral pairs. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Second and fourth moments and Gaussian comparison. |
| [Finding](#finding) | [Prior review](Yin_R_G1480_v1.md#finding) | Applicability of the independent presentation finding at Haar probability. |
| [Finding](#finding) | [Fixed points](../../claims/Yin_C_G0345_v418.md#circle) | Comparison of reflection, field recovery and measure scaling. |
| [Finding](#finding) | [Squarefree form](../../claims/Yin_C_G0345_v441.md#radical) | Comparison of the same powered-node and boundary properties. |
| [Finding](#finding) | [Simultaneous rows](../../claims/Yin_C_G0345_v419.md#seeds) | Prior selection of the seed factors. |
| [Finding](#finding) | [Fixed width](../../claims/Yin_C_G0901_v1.md#width) | Factor fixed before minimization. |
