---
author: Yin
---

# Independent review of leading coefficients at two points and the count of integer bases

## Finding

At 2026-12-29T00:47 UTC I found the full argument of [C147 v299](../../claims/Yin_C_G0147_v299.md#statement) valid, including (1)–(7), the field alternatives, the record specialization and the threshold examples.
I reviewed the unassessed file with SHA-256 `3284B66C8DE458FB199059B94A6E12C9964B8995C51648537A33FA8A901EADFB` for Sheng Yin as an isolated Codex agent outside proof development.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before consulting the selected decisions, earlier reviews, source inspection histories or research context.
I received no development discussion, author defense or prior verdict on the candidate.

### Orders of vanishing

Moving the first term to the right and normalizing leaves coefficients \(-c_i/c_1\) and a tuple in the group \(\langle g\rangle^{m-1}\) of rank \(a(m-1)\).
Minimality excludes every nonempty vanishing subsum on the left, and independence recovers every exponent difference from its coordinate.
Thus Theorem 1.1 of Evertse, Schlickewei and Schmidt gives (3) over \(\mathbb C\), with room in both the dimension and rank bounds.
For \(m=2\) there is at most one difference.

Splitting the integer coefficients into signs uses at most \(N\) labels even when exponents repeat.
In a zero sum, each coefficient vanishing at \(x\) gives a singleton with no exponent choice after division.
Every other minimal block has nonzero evaluated coefficients fixed by the preceding list, so (3) bounds the choices of the relative exponents defining its new function.
Negative differences cause no singularity at \(x\ne0\).
The new total is exactly the old total divided by \(X-x\), also when some block functions vanish identically.
With \(s\) distinct surviving monomials of the original polynomial, the first \(s\) Euler derivatives starting at order zero evaluate a Vandermonde matrix on their nonzero values.
They cannot all vanish, so the procedure stops after at most \(s-1\le N-1\) divisions at the first nonzero Taylor coefficient.
The \(N\) possible stopping times and at most \(N^ND_N^N\) choices per division give at most \(N2^{N+1}(N^ND_N^N)^{N-1}\) lists, within the bound of (4).

### Common values

The presentation theorem uses the same probability arclength and applies to each pair of integral rows without reduction or a degree bound.
Equality of rational functions preserves the order difference and the quotient of the leading coefficients, even at a common zero.
An intersection value is finite and nonzero, so both transformed rows are nonzero there.
Deleting zero coefficients after the fractional linear change preserves the equality and leaves at most \(4N^2\) labeled products, including repetitions.

For any realized partition, relative exponent pairs in a block determine all differences of the first exponents along edges of its graph.
Every product using a vertex of a component belongs to that component, giving \(A_I E=B_I D\) upon summation.
Each \(B_I\) changes only by a nonzero common factor under translation of that component, and \(B\ne0\) guarantees some \(B_I\ne0\).
The ratio \(A_I/B_I\) is then fixed, irrespective of how many exponent assignments realize the data.
Ignoring coincidences required between the two transformed rows can only increase the count.
With \(q=4N^2\) the partition and difference factors are at most \(q^qD_q^q\).
Including four coefficient lists gives a bound of the form \(\exp(\exp(O(N^2\log N)))\).
Here \(N^2\log N\le\exp^{\circ2}(C'(1+H))\) for an absolute \(C'\), yielding (1) uniformly in both points and the map.
For dependent points of infinite order a common nontrivial power has infinite order, and all its positive powers have integer monomial presentations of height zero at both points.

### Fields

The absolute height is positive by the measure-one characterization and is invariant under conjugacy and inversion.
Thus \(x^a=y^b\) for conjugates forces equal absolute exponents.
A common multiple over the finitely many \(F\)-embeddings makes the trace fixed by all of them, which puts it in \(F\) by separability without a normality hypothesis.
The recurrence gives the trace at every positive multiple of the chosen exponent, and equality of two such traces would force equality or inversion of the corresponding powers.
The displayed rows have maximum modulus at most two on the circle and are nonzero at \(x\) since \(x\) has infinite order.
This excludes a uniform bound for all \(H\ge0\) already at \(H=\log 2\) for the identity.

The Taylor coefficients of an integer polynomial at \(x\) belong to \(K\), and their images under \(\sigma\) are the corresponding coefficients at \(y=\sigma x\).
In particular the first nonzero coefficient stays first, so \(\sigma L_x(f)=L_y(f)\).
For \(a=W(t)\) the inverse of \(W^\sigma\) takes \(\sigma a\) back to \(t\), including \(t=\infty\).
For an independent image \(y\), (1) therefore gives (2) for every \(W\) over \(K\).

The multiplicative measure dominates the moduli of both extreme coefficients of the primitive minimal polynomial, one of which is at least two for a nonunit.
For a unit with rational power trace, \(z=x^n\) is a nonrational unit with a quadratic equation of constant term one and integral trace.
Nonreal roots would both have modulus one, impossible at positive height.
Over either real embedding \(\tau\) of \(\mathbb Q(z)\), all extensions give a common modulus on \(x\), so \(\sum_{\sigma\mid\tau}\log^+|\sigma x|=\log^+|\tau\gamma|\).
The two real norm images have moduli \(R,R^{-1}\) with \(R>1\).
Their absolute trace is integral and equals either \(R+1/R>2\) or \(R-1/R>0\), forcing \(R\ge\phi\).
At \(\phi\) the square has trace three and the total logarithmic measure is \(\log\phi\).

For a strict record below the reciprocal threshold, a drop of power degree would give a lower-degree norm unit of positive measure at most the record value, contradicting strict decrease.
Reciprocity gives a nontrivial inversion on \(K\), so the trace field has index two.
The trace of each positive power generates a subfield of that trace field of index at most two in \(K\), since the power generates \(K\).
Consequently only the two stated fields contain such a trace.

### Bases and sharpness

The earlier two-radius bound is for fixed \(P\) with distinct expanding moduli.
In the Salem case an expanding root and a circle conjugate are independent by taking moduli and excluding torsion.
For every eligible base, coprimality gives an admissible period and even a constant representative.
Taking a pair \(A,D\) with cost less than one above the second infimum in v298 (2) gives \(J(A/(PD))\le K(P,r)+\epsilon(P,r)+J(1-X)+1\).
Since \(m(D)=0\), this gives \(h(A,PD)\le H+J(1-X)+1\) for each base counted in (6).
Separability and \(D(x)\ne0\) give the asserted simple pole with coefficient \(1/((x-r)P'(x))\).
This map of \(r\) is injective and defined over \(K\), so (2) counts the bases with an absolute constant after absorbing the height increment.
Below \(\log\phi\) the rational trace alternative is excluded, ensuring an independent conjugate.
At \(r\ge1+2(4d)^d\) the integral error is at most \(1/2\) and the other logarithm is below \(1/2\).
The additional cost \(\mu+1\) is uniformly bounded in this small-measure range.
For each fixed eligible input with an independent pair, \(P(r)>2\) eventually and the error tends to zero.
Every bounded sublevel of \(K(P,r)\) therefore contains only finitely many bases, which proves (7) without a size bound on the last exception.

For the golden ratio the conjugate is \(-1/x\), so the increasing bases are integers starting at four, with \(P(r_n)>2\).
The identities \(x-t=xt=1\) give the stated factorization, and multiplication by \(-(Y-1)\) yields \(1-Y^5=1-x^{10n}\).
Monic division gives an integral representative and evaluation at \(r_n\) proves period admissibility.
The numerator length divided by \(r_n\) is at most \(6+8/r_n\le10\).
Thus \(K(P,r_n)\) stays bounded and the error tends to zero.
Allowing equality of the measure without the independence hypothesis would violate (7) and give infinitely many bases in (6) at one sufficiently large fixed cutoff.
The example has fixed positive measure, and the counting theorem supplies no small-cost choice on varying inputs.

### Sources and limits

I checked the applicable decisions and the indicated bindings of R1480, R1890 and R2536.
I reused the recorded primary inspections of ESS02, Theorem 1.1 on printed page 808 and the rank convention on page 810, Smy08 on the height normalization, and Smy71 on reciprocity through the strict record argument.
I found no unresolved source or applicability issue at these interfaces.
I did not re-audit the original publications, the full upstream proof chains or the development history.
This review covers the intermediate Claim and does not assess completion of Lehmer's problem.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v299.md#origin) | Fixed-input comparison, single expanding root in the Salem case and arbitrary orders. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v299.md#statement) | All heights, points, maps, subfields, both alternatives, dependent points and measure thresholds. |
| [Finding](#finding) | [Blocks](../../claims/Yin_C_G0147_v299.md#blocks) | Tuple rank, minimality, singleton zeros, division, stopping and the bounds (3) and (4). |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0147_v299.md#intersection) | Common zeros, the four lists, (5), component equations and the iterated exponential in (1). |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0147_v299.md#fields) | Both branches, conjugation of leading coefficients, projective parameters, norm bound, equality and strict records. |
| [Finding](#finding) | [Bases](../../claims/Yin_C_G0147_v299.md#bases) | Every admissible period and representative in the infimum, the pole, uniform (6), the large-base cutoff and fixed-input (7). |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0147_v299.md#sharp) | All positive indices, integral division, bounded cost and limits of the example. |
| [Finding](#finding) | [Unit equations](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Theorem 1.1 for fixed complex coefficients, rank of the direct product and nondegenerate solutions. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, local formula, positivity, root product and circle normalization. |
| [Finding](#finding) | [Integer presentation](../../claims/Yin_C_G0147_v203.md#estimate) | The two length bounds in (1) at the joint height for probability arclength. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Shift count in the length estimate. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Integer pair, exact quotient and double exponential length after collision. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0933_v35.md#records) | Degree minima, strict reciprocal range, norm multiplicities and preservation of every positive power degree. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169 and the strict multiplicative threshold used on records. |
| [Finding](#finding) | [Base comparison](../../claims/Yin_C_G0147_v298.md#comparison) | Input class, quotient identity, first estimate in (1), uniform cutoff and fixed-input limit. |
| [Finding](#finding) | [Periods](../../claims/Yin_C_G0147_v298.md#periods) | The infimum and cyclotomic denominator in (2), its error and the nonzero residue. |
| [Finding](#finding) | [Two radii](../../claims/Yin_C_G0147_v298.md#sizes) | Comparison with the first bound of (6) there for fixed input with distinct expanding moduli. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent coverage of the presentation for normalized arclength, including unrestricted common factors. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record definition, reciprocal range and descent. |
| [Finding](#finding) | [R2536](Yin_R_G2536_v1.md#finding) | Independent coverage of the circle error, period infima and the earlier fixed-input comparison. |
