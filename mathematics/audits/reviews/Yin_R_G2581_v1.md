---
author: Yin
---

# Independent review of the gap for proportional parity changes

<a id="finding"></a>
## Finding on the full argument

At 2026-12-29T04:40 UTC I completed the review of [C965 v8](../../claims/Yin_C_G0965_v8.md#statement) and found the full statement and argument valid.
One positive constant works for all the indicated degrees, positive real weights and monic integral pairs, including common factors, repeated roots and one vanishing part.
Both absolute bounds in (2) hold for arbitrary integral pairs with the specified constant terms and \(B_0\ne0\).
The argument gives existence of a gap without a numerical value for it.

I worked for Sheng Yin as an isolated Codex reviewer outside proof development.
The SHA-256 of the assigned text before assessment was `4C76BEF71223FC36991946CAAD14FFEEF87B42F75775FB8F1BFDA46D95689D97`.
I formed and reported my first findings from that text and its necessary mathematical inputs before consulting prior assessments, reviews or inspection conclusions.
I received no development discussion, draft or author defense.

### Uniformity in the pencil

All linear factors have constant term one, so even a constant factor or a circle zero respects nonnegativity and additivity of the logarithmic means.
The two signs in \(M(j,-c)\) give precisely the four parameters \(\pm\gamma,\pm\delta\), where \(\gamma-\delta=j\) and \(\gamma\delta=c\).
For the triple \(-\gamma,\gamma,\delta\) the distances are \(2\gamma,\gamma+\delta,j\), in descending order.
The common divisor normalized at zero is integral by reversing the factorization of \(A_0\) into polynomials with constant term one and applying the monic factor property.
Its primitive integral normalization also divides \(B_0\) integrally by reduction modulo each prime after clearing denominators.
Removing it leaves every mean between zero and the old mean and preserves the order and initial coefficient of \(B_0\).

I checked that C345 v991 (9) uses only the three fibers.
The determinant starts in degree \(b\) with coefficient of modulus \(2\gamma b|v|\), where \(v\) is the initial coefficient of \(B_0\).
The annular Jensen estimate cancels the order term before the height iteration, and the coefficient bound uses \(|v|\ge1\).
Neither growth in the number of source roots nor exclusion of the exceptional maps in the main theorem of v991 enters (9).
Thus \(j\ge1\) bounds the separation loss and all three means tending to zero bound \(\gamma\) absolutely.
This bounds the positive integers \(j,c\) and also \(h<j\) in the second assertion.
Passing to fixed parameters before using C965 v5 is essential.

The distinct parameter set then has at least four members, regardless of repetitions from \(x^2-hx+c\).
Each required linear mean tends to zero, so C965 v5 gives \(R\ge\limsup |v|\ge1\), even for unbounded orders.
The normalized cover itself attains \(R\) and omits the reciprocals.
The three omissions in C965 v4 give \(9/(2j)<1\) for \(j\ge5\) independently of the other form.
For \(j<5\) in the second assertion, \(2\le h<j\) leaves only \(j=3,h=2,c=1\) and \(j=4\) with \((h,c)=(2,1),(3,1),(3,2)\).
The middle pair for \(j=4\) has discriminant five and falls under C965 v4 directly.

For \(j=3\) the reciprocal set is exactly the six points of C965 v7.
I checked that argument on the mathematical text before assessment with SHA-256 `FDFE01D3D40B139E075B5B954E94BAD88DF680AA2C2909FE0CE03152E84D91DE`.
The squared transformation omits \(a^2\) as both preimages are excluded.
The equality at the covering value \(-1\) gives \(g'(0)=1/(2L)\), and reflection at the interval midpoint gives \(g''(0)=0\).
The cusp logarithms give the three double pole coefficients \(1/2\), determining the Schwarzian by its behavior at infinity.
Composition with \(x(u)\) gives \(-x(1-x)/2\), hence the stated differential equation for \(Y\).
The tangent lower bound and hyperbolic cosine upper bound control the omitted lift and inverse derivative in the required directions.
I checked the series tails and rational estimates, including \(p<0.155\) and \(1.657\cdot0.594<0.99\).

### The two additional cases at four

In the order \((2,1),(3,2)\), the extra omission \(-1/\alpha\) uses \(\alpha=1,2\).
The bounds for \(\rho,\gamma\) in v8 give \(1/5<y<3/5\) by monotonicity of the displayed expression in both variables.
The lift with initial value \(i\) stays on the imaginary side along the whole positive ray of the right half-plane.
For \(y>1/2\) its height decreases below one, and Schwarz's lemma with absolute values gives \(s\ge\sqrt{(1-y)/y}\).
For \(y\le1/2\) the reversed height comparison gives \(1\le s\le\sqrt{(1-y)/y}\).
Thus \(4/5<s<2\), while \(\rho>0.81\) gives \(1\le t<6/5\).
In increasing order of \(s\), then \(t\), the four corner values of \(3+3s^2+3t^2-10st\) are \(-2/25,-9/25,-2,-117/25\).
Separate convexity yields \(|p|\le1/2\), and the distinct vertical sides give \(|p|>0\).
The decreasing function \(x/\sinh x\) at \(x\ge\log2\) is bounded by \(4\log2/3\).
Applying Hempel's estimate to the based covering and multiplying by this lift bound gives respective strict rational upper bounds \(1267/1269\) and \(217/222\) for \(|f'(0)|\).
Both contradict \(R\ge1\), completing the two uniform assertions by contradiction.

### Algebraic reduction and scope

After interchange the larger part \(O'\) is nonzero and \(O=kO'\) with \(|k|<1\), including \(k=0\).
The scalar in (3) is positive and rational by any nonzero coefficient of \(O'^2\).
The monic gcd \(K\) is integral and \(K^2\mid E'^2\) by (3), giving the full multiplicities in \(E'\).
Monic division and reflection preserve integrality and the parity relative to the reduced degree.
Both traces lose the same nonnegative \(m(K^\sharp)\) by multiplicativity of lifting.
The remaining degree is positive since \(O'\) is nonzero of smaller degree.

Any real root of \(E\) or common complex root of \(E+E'\) and \(E-E'\) would contradict coprimality with \(O'\).
The degree is therefore even and each factor is a scalar times a square over \(\mathbb Q\).
The leading coefficient of \(E+E'\) is two and the product has positive leading coefficient, giving \(c>0\).
Reduction modulo each prime makes products of primitive polynomials primitive.
This forces the squared denominator of \(A\) to divide two, then \(c\) and both multipliers of \(AB\) to be integral.
The even squares force definite parities, opposite since \(AB\) is proportional to the odd \(O'\).

For negative discriminant the two or three retained squares in C965 v2 have nonzero integral bases by the degree difference.
Their logarithms are integrable with nonnegative means, so the geometric mean bounds give at least \(\log(3/2)\), including the two-square case \(h=0\).
Otherwise \(B_0\) has order \(n-\deg B>0\) with initial coefficient \(\operatorname{lc}(B)\), and \(A_0(0)=1\).
Reflection of \(z\) fixes \(A_0\) and negates \(B_0\), so each maximum in (2) equals the corresponding lifted measure.
Restoring \(K\) and taking the smaller of the two lower bounds proves (1).

Every family in C965 v2 (4) has nontrivial proportional parts.
The reverse direction can indeed include isolated changes with zero or square discriminant on the output side.
For instance, taking \(A=t,B=1\) and \((h,c,j)=(2,1,3),(3,2,4)\) gives reversed inputs \(t^2+jt-c\) whose leading parity part has real zeros and is coprime to \(jt\).
The classification excludes an infinite family for those inputs.
For a shrinking record sequence the output eventually costs at least \(\epsilon\), whereas \(k=o(1/\mu)\) gives \(k\mu\to0\).
Hence a bounded number of positive factors counted with multiplicity cannot contradict the strict record comparison.
This leaves unbounded counts outside that range and linearly independent changes undecided.

### Source scope and limits

I found the source evidence adequate for these uses.
I accepted the recorded statements for total logarithmic measure in Den09 §1, centered Jensen in Hay59 (1.2) with boundary zeros, and monic factor integrality in Conrad's Theorem 2.1.
I checked the ideal triangle and Hempel normalization against the KRS11 preprint inspection, including equality at \(-1\) for universal covers.
I used the recorded lifting, Schwarz lemma and beta integral checks for the simply connected domains and positive beta parameters here.
I checked the applicable earlier findings and bindings at the scopes below without reauditing the original publications or unrelated parts of the cited Claims.
I did not verify development history, assess other changes or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0965_v8.md#origin) | Mathematical motivation, directions of exchange and scope of the earlier classification. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0965_v8.md#statement) | All quantifiers of (1), zero parts, common factors and the family consequence. |
| [Finding](#finding) | [Pencils](../../claims/Yin_C_G0965_v8.md#pencils) | Both bounds in (2), uniformity, fixed parameters and all omission cases. |
| [Finding](#finding) | [Coefficient four](../../claims/Yin_C_G0965_v8.md#four) | Both new triples, side branches, heights, lift and exact numerical margins. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0965_v8.md#reduction) | Interchange, gcd, integrality, parity, discriminants and lifted measures. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0965_v8.md#scope) | Asymptotic obstruction, strict records and remaining comparisons. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0965_v2.md#statement) | Scope and forms (3)–(4) in both directions. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0965_v2.md#forms) | Positive scalar times the square of the larger part after division. |
| [Finding](#finding) | [Squares](../../claims/Yin_C_G0965_v2.md#records) | Negative discriminant estimates without irreducibility, extended to zero multiplier. |
| [Finding](#finding) | [Triple](../../claims/Yin_C_G0345_v991.md#triple) | Absolute (9) for just three complex parameters, with separation \(j\). |
| [Finding](#finding) | [Generators](../../claims/Yin_C_G0345_v991.md#statement) | Normalization, signs and distinction from the full pullback theorem. |
| [Finding](#finding) | [Coefficient estimate](../../claims/Yin_C_G0345_v991.md#coefficients) | First discrepancy in (6) at the radius used for (9). |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G0345_v991.md#annulus) | Uniformity and normalization of (8) for the three pairs. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0965_v5.md#statement) | Fixed distinct finite parameters, arbitrary order, integral coefficient and attained extremum. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0965_v5.md#cost) | Reduction to large order and height bounds for the transfer. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0965_v5.md#limit) | Exceptional angles, omissions and decay for the fixed set. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0965_v5.md#transfer) | Truncation, uniformity and order of limits. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0965_v4.md#question) | Positive nonsquare discriminant at \((3,1,4)\). |
| [Finding](#finding) | [Three omissions](../../claims/Yin_C_G0965_v4.md#three) | Bound for \(j\ge5\) independent of \(h\) and base derivative estimate at four. |
| [Finding](#finding) | [Fourth omission](../../claims/Yin_C_G0965_v4.md#four) | Two half-plane lifts, side orientation and punctured disk estimate. |
| [Finding](#finding) | [Six values](../../claims/Yin_C_G0965_v7.md#question) | Exact set at \(j=3\) and derivative conclusion. |
| [Finding](#finding) | [Transformation](../../claims/Yin_C_G0965_v7.md#square) | Squared map, omitted preimages and derivative factor. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0965_v7.md#inverse) | Normalization, punctures, Schwarzian and (2). |
| [Finding](#finding) | [Lift bounds](../../claims/Yin_C_G0965_v7.md#bounds) | Comparison functions, omitted lift and final derivative. |
| [Finding](#finding) | [Numbers](../../claims/Yin_C_G0965_v7.md#numbers) | Rational and series checks, including \(L<4.4\) used at four. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) and smaller positive competitors only. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0965_v1.md#comparison) | Positive factor count, multiplicity and strictness for reducible outputs. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, additivity and roots on the circle. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Nonnegative means for fibers with constant term one. |
| [Finding](#finding) | [Gauss's lemma](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 on monic rational divisors, also after reversal. |
| [Finding](#finding) | [Triangle](../literature/KRS11/Yin_U001.md#cover) | Ideal case, orientation and inverse branches on open sides. |
| [Finding](#finding) | [Hempel](../literature/KRS11/Yin_U001.md#hempel) | Derivative estimate at \(-\rho\) and equality at \(-1\) for the covering. |
| [Finding](#finding) | [Inspection](../literature/KRS11/Yin_U001.md#inspection) | Edition and actual coverage of the source inspection. |
| [Finding](#finding) | [Classical inputs](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Source statements for uniformization, Picard, lifting, Schwarz and the beta integral. |
| [Finding](#finding) | [R2318](Yin_R_G2318_v1.md#finding) | Independent coverage of (6), (8) and (9) for C345 v991. |
| [Finding](#finding) | [R2578](Yin_R_G2578_v1.md#finding) | Prior proof and source coverage for the first coefficient theorem. |
| [Finding](#finding) | [R2577](Yin_R_G2577_v1.md#finding) | Prior coverage of the three omissions, original fourth omission and lifts. |
| [Finding](#finding) | [R2580](Yin_R_G2580_v1.md#finding) | Independent coverage of the six omissions and series estimates on the same mathematical text. |
| [Finding](#finding) | [Source checks](Yin_R_G2577_v1.md#sources-and-limits) | Hat02 §1.3, ABR01 p. 123, Nat26 and the three omitted value normalization. |
| [Finding](#finding) | [R2575](Yin_R_G2575_v1.md#finding) | Prior coverage of the families, square factorization and logarithmic bounds. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Prior coverage of strict minimality in (9). |
| [Finding](#finding) | [R2574](Yin_R_G2574_v1.md#finding) | Prior coverage of the record comparison by positive factors. |
