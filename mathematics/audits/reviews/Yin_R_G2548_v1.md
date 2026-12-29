---
author: Yin
---

# Cyclic substitutions with free variables and a bound in terms of the image span

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T01:50 UTC I completed an independent mathematical review for Sheng Yin of [C147 v305](../../claims/Yin_C_G0147_v305.md#statement) at SHA-256 `E034269DBCF14E70872A87ED02505E300E638E7058CADBC4F411D61535A1F1C4`.
I was an isolated Codex reviewer with no role in developing the proof.
I reported my initial findings from the fixed text and the relevant project mathematics before consulting the assessments, earlier reviews or source records.
I then checked the cited interfaces, including the scope of the earlier reviews of the inputs.
No prior verdict is needed for the deductions below.

The proof establishes (1), its absolute consequence and (2) for every \(s\ge0\), every nonzero integral Laurent multiple of the stated length and every integral Laurent divisor, with absolute constants.
The two coprime pairs need only satisfy the respective strict width inequalities and may have separate twists in the free variables.

### Integrability and the order of averaging

Coordinate minima and maxima add under multiplication, since the extreme coefficients multiply in a domain.
Equality of two weights forces \(g\mid j-j'\), hence \(j=j'\) by the width bound and then \(i=i'\).
The remaining exponents distinguish the terms over this projected point, so the image is nonzero and has the asserted span.
Each twist translates the remaining exponents by \(i\alpha+j\beta\) and acts by a torus automorphism before substitution.
It preserves length, both relevant widths, the weight span and the original measures.
Powering preserves measure when \(p=0\), including \(V=0\) and the only possible case \(a=0\).

In the sublevel argument of C904 v276 the excluded translations contribute at most \(\delta^2/4\) to a mean intersection of \(\delta^2\).
The remaining difference polynomial loses a term at cost \(8t/\delta\) while retaining the designated coefficient.
Induction gives a positive exponent for each finite support size, hence an integrable negative logarithm by integrating the exponential tail.
No quantitative constant from that argument enters (1).
Successive Jensen inequalities down to a nonzero integer coefficient give nonnegativity and thus \(m(P)\le m(f)\le H\).

An irreducible shifted \(Q\) of positive \(Y\)-degree is primitive over \(\mathbb Z[X,Z]\), so clearing denominators by Gauss's lemma gives irreducibility over its fraction field.
Separability and the nonzero end coefficients give the required regular roots.
One nonzero coefficient in \(Z\) for each exceptional polynomial excludes only a null set of parameters, leaving finitely many exceptional base points on each remaining circle.
This includes the zeros of \(W\) because the \(t^a\) with \(t^g=X\) exhaust the \(g\) distinct roots of \(Y^g=X^a\).
Their distances from \(y\) have product \(|W|\).
Local analytic roots give measurable symmetric sums, and the grid average of the signed sum uses the integrable logarithms of \(Q_{g,a}\) and \(A\).
Subtracting this sum from twice the positive part bound gives (3) after integrating over all variables, with discarded terms \(-g m(A)-g m(Q_{g,a})\le0\).
Neither measure needs a sign on individual fibers.
The inequalities \(1/2\le\max(1,|T|)/|W|\le1+|W|^{-1}\) give both bounds following (3).

### Variation and repeated factors

The Sylvester rows give the \(X\)-degree bound \(d\), and the root product gives \(U\)-degree \(q\) and nonzero constant coefficient as a polynomial in \(X\).
Conjugating coefficients as well as replacing \(X\) by \(X^{-1}\) supplies the conjugate root at each circle point.
There \(\overline W=r^2/W\) or \(\overline W=e^{-2i\phi}W\) on the respective levels.
At the common test point \(X_0\) both root lists avoid zero and have full degree, so only finitely many products or quotients can defeat nonvanishing in either test.
The bound \(2qd\) for the resultant degree allows \(2q^2d\) pairs even when several roots have identical \(W\).
Splitting at critical points on cut arcs leaves countably many monotone intervals and constant pieces of zero variation.
Nonnegative integration sums their contributions with radial weight of integral \(\pi\) and angular translates of one period of length \(2\pi\).
The bound holds for each admissible \(z\) before averaging, so the exceptional levels may depend on \(z\).
After averaging over \(Z\), concavity with mass divided by \(q\), (3) and \(qd\le B^3\) yield (4) with a constant independent of \(s\).

For \(\Delta=gX\partial_X+aY\partial_Y\), divisibility of \(\Delta Q\) by \(Q\) would force a common weight, incompatible with positive \(Y\)-width.
In \(\Delta^e f\) precisely the terms differentiating each copy once survive modulo \(Q\), with coefficient \(e!\).
Thus \(R\) is nonzero and integral before specialization.
The signed root sum costs at most \(V m(A)\) by the resultant formula, even when \(\deg_Y G<V\).
This cancels the saving in the positive part estimate from \(\ell(G)\le\exp(H) B^{2e}\), giving the stated negative part bound.
Outside the null exceptional set, implicit differentiation gives \(\Delta Q/Q_Y=ig\dot y+ay=iy\dot T/T\), and the two derivatives of order \(e\) contribute equal factorials.
For \(|W|\le1/2\) the factors from \(|T|^{-e}\) and \(\max(1,|y|)^V\) cost at most \(2^e(3/2)\le4^e\) since \(V<g\).
Otherwise \(\log^-|W|\le\log 2\).
Equation (4) contributes a term \(eq\,m(Q)\le V m(Q)\).
With multiplicity \(r\le e\) in \(P\), weighting by \(r/e\) gives the desired sum because \(\sum rq=p\) and \(\sum (r/e)m(Q)\le m(P)\).

### Replacing the coordinate sizes by the span

For \(g\le2V\) nonnegativity of the image measure suffices for the upper estimate.
A projected point or line gives equality of the measures because the primitive direction of a nontrivial line retains nonzero weight and both characters have uniform distribution independently of \(Z\).
This also covers \(D=0\).
Otherwise a nonzero integral determinant grows by \(g\) under \((i,j)\mapsto(w,j)\), while the two differences in these coordinates are bounded by \(D,p\) respectively by image divisibility and width additivity.
Thus \(g\le2Dp\), and \(h\ge8D^2\) gives \(D/h\le p/(4g)\le V/(4g)\).

The determinants of the two integer changes are \(1-ua+ua=1\) and \(1-cb+cb=1\).
The odd choice of \(b\) admits an inverse modulo the power of two \(h\) and gives \(|b/h-u/g|\le1/h\).
The identity \(hi_*+cj_*=w\) preserves the entire specialized polynomial.
Both width ratios increase by at most \(D/h\), so \(V_*/h<5/8\) in the remaining case.
Since \(c<h\), \(l_*\le D/h+h\) and \(h<16D^2\), the logarithmic cost is \(O(\log(2+D))\).
Dividing the earlier estimate by \(h\) and using the two width ratios proves the upper bound without changing the original lower bound.
The absolute estimate follows from \(p\le V\) and \(m(P)\le H\).
Using the lower bound at the second pair adds only \(p\log 2/g'\) to the first upper error, and \(D\le gl+|a|V\le B^2\) recovers the version with \(\log B\).

### Sources and limits

The three source records below suffice for the stated uses.
I checked the normalization and Jensen formula recorded for Deninger's preprint v1, Section 1, and the content identity over a unique factorization domain recorded for Hungerford's Lemma III.6.11.
The record for Jha and Thangadurai, Section 2, makes the required resultant convention explicit.
I used those records without rereading the publications or auditing the original proofs.
The normalized height discussed separately in the Deninger record is unused.
The earlier two-variable estimates were checked at the indicated steps, and the order-class application supplies only the comparison in the introduction.
This review covers neither the draft history nor the other conclusions of those earlier works, and makes no finding on completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v305.md#origin) | Comparison with the two-variable setting and the role of the span. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v305.md#statement) | All divisors, dimensions, admissible pairs and independent twists, both versions of (1) and (2), and the absolute estimate. |
| [Finding](#finding) | [Averages](../../claims/Yin_C_G0147_v305.md#averages) | Noncollision, regular fibers, total logarithms, (3) and signs of the errors. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v305.md#variation) | Conjugate polynomials, both level counts, weighted variation and (4). |
| [Finding](#finding) | [Resultant](../../claims/Yin_C_G0147_v305.md#resultant) | Global integrality, nonvanishing, root sums, repeated components and multiplicity costs. |
| [Finding](#finding) | [Span](../../claims/Yin_C_G0147_v305.md#span) | Degenerate projections, (5), both lattice maps, admissibility and recovery of the original widths in (1). |
| [Finding](#finding) | [Order classes](../../claims/Yin_C_G0147_v303.md#classes) | Two substituted images of a single bivariate divisor as context only. |
| [Finding](#finding) | [Two-variable comparison](../../claims/Yin_C_G0147_v302.md#statement) | Widths, coprime substitutions, length and the original divisor estimates. |
| [Finding](#finding) | [Grid formula](../../claims/Yin_C_G0147_v302.md#fiber) | Simple roots, the grid product and the absolute logarithm estimate under total integration. |
| [Finding](#finding) | [Level counts](../../claims/Yin_C_G0147_v302.md#logder) | Degree bounds, exceptional values, monotone intervals and passage to complex coefficients. |
| [Finding](#finding) | [Directional differentiation](../../claims/Yin_C_G0147_v302.md#direction) | Product rule, branch identity, leading coefficient cost and summation over divisors. |
| [Finding](#finding) | [Sublevels](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction in (5) and integrability of each nonzero polynomial logarithm. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, Haar probability and the one-variable Jensen formula including circle zeros. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma for the coefficient ring with the extra indeterminates. |
| [Finding](#finding) | [Jha and Thangadurai](../literature/JT26/Yin_U001.md#polynomial-conventions) | Resultant product with the actual second degree and root multiplicities. |
