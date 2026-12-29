---
author: Yin
---

# Independent review of short substitutions preserving nontorsion multiplicity

<a id="finding"></a>
## Scope and conclusion

At 2026-12-29T01:21 UTC I completed an isolated independent review for Sheng Yin of [C147 v301](../../claims/Yin_C_G0147_v301.md#statement) before its assessment, at SHA-256 `FAC63A6179358D92961D2A7778F9C0B2F101D90C3A778D101828913896BBFA1B`.
I was a separate Codex reviewer with no role in developing the argument.
I formed and reported my first findings from the fixed text and its mathematical inputs before consulting dependency decisions, their review bindings or the source records.
I found no gap in (1) through (6) or the stated asymptotic consequence.
This finding covers the intermediate result and its direct uses of earlier mathematics.
It leaves the existence question for unrestricted sums and the Lehmer problem open.

### The strip and multiplicities

For \(p>m\), coprimality with \(a'\) forces any equal weights to have equal second indices and hence equal first indices.
A rank-one factor therefore specializes through a nonconstant monomial.
Its irreducible univariate polynomial cannot have any torsion root under the exclusion in the statement, including when \(m=0\).

In rank two the basis change preserves rational irreducibility because the monomial map retains every term of a nonunit.
After division by \(h\) at least one exponent is odd.
For \(z=t^h\) of multiplicative order divisible by four, odd, or twice an odd integer, the corresponding conjugate is \(-z,z^2,-z^2\), respectively.
Rationality preserves zero orders under conjugation, and the power maps preserve them at nonzero points.
In full lattice coordinates different signs give pairwise nonassociate polynomials since a character constant on the support is trivial on its differences.
A squared transform divisible by one translate would contain all four, of combined width \(4W>2W\) in a direction of positive width \(W\).
Keeping the terms of a putative quotient in the zero coset of the support lattice gives divisibility in those coordinates.
Gauss's lemma after removal of monomial factors and extension of the rational Bézout identity thus give coprimality over \(\mathbb C(X)\).

In the determinant the \(em\) columns for \(Q\) and \(m\) for the transform contribute weight ranges of at most \(emd\) each.
The sum of selected second indices is fixed, giving span at most \(2emd/p\) in \(X\).
Diagonalization followed by inversion of \(X\) removes exactly the powers at zero from the cokernel dimension.
A common zero of the coefficient polynomials of \(Q\) at a nonzero \(x\) would supply a rational factor in \(X\) alone, impossible in rank two.
Thus at \(t^p=x\) the common zeros have at most \(m\) distinct values of \(t^{a'}\), each identifying one \(t\).
The simple fiber and interpolation give surjectivity modulo every \(X-x\).
Any residual finite-dimensional quotient would have a nonzero eigenvalue of \(X\), contradicting that surjectivity.
This accounts for all common orders, even above coincident \(X\)-values.
Summing for \(e=1,2,2\) gives (3).
C345 v350 supplies the comparison and method only.
Its general area estimate is unnecessary here.

### The lift, projection and iteration

Dividing a nonzero vector by its gcd preserves orders by unramified powering on the nonzero points and preserves all zero relations.
For \(n=1\) or reduced size one the size bound already holds.
Otherwise the two points in one half-open cube give \(0<q<N\) even with signed coordinates.
The inverse defining \(a\) gives integral \(u\) and \(\gcd(a,g)=1\).
Vanishing of \(v\) would make \(g>1\) divide every entry of \(w\).
Under (4), \(M<g\), so reduction modulo \(g\) detects \(v\cdot b=0\) whenever \(w\cdot b=0\) in the entire doubled box.
The same reasoning works for \(pu+a'v\) modulo \(p>M\) when \(\gcd(p,a')=1\).
In particular the partition of the support into equal weights survives every replacement, including classes whose coefficients sum to zero.

For the projection use just the primitive minimal polynomial of the chosen point with its actual order.
Every conjugate has the same order and is nontorsion.
For any shared or repeated complex factor choose a variable on which it depends and work over the rational function field in the other variable.
The factor would contradict the Bézout identity for two distinct rational factors or for one factor and its derivative.
Thus failure of the stated multiplicity forces the complex bound at all conjugate points.
The cases of \(Y\)-degree zero and \(b_0=0\) follow directly from powering and existence of a factor through a zero, respectively.
Otherwise \(1\le b_0<k\), and the projection uses \(Y\)-degree at most \(M\), weight span at most \(2nRN\) and length \(e^H\).
In C963 v5 the weighted derivatives lose at most \(b_0\) orders, and interpolation in the saturated image retains all excess copies.
Powered roots contribute with their full repetitions, so total logarithmic measure scales by \(g\), including for nonmonic minimal polynomials.
Consequently \(g\eta k\mu\ll M(H+kx)\).
Using (5) and \(M<2nRg/L\) gives \(L\ll nR\eta^{-1}(1+H/k)x^4\), contradicting (4) with an absolute choice of \(C_0\).

The selected factor has nonzero original specialization with a nontorsion zero, excluding the cyclotomic case.
Its width is at most \(M\) by additivity.
The power of two and nearest odd integer are coprime, and (3) leaves a nontorsion zero carrying at least the factor's multiplicity.
The new last coordinate is positive and the norm bound follows from \(pu+a'v=(p/g)w+(a'-ap/g)v\).
Increasing the same absolute constant ensures halving.

The spacing by \(\log 2\) bounds the sum of the losses by \(\epsilon\), so every actual order stays at least half the prescribed \(k\).
At termination the floor costs at most one, and writing \(x_*=ny\) absorbs \(\log n\) into the main logarithm and then \(\log(1+y)\) into the left side for large \(y\).
This gives (1) for every \(0<\epsilon\le1/2\), allowing a different zero.
For \(k>H\) the new zero has degree at most \(2nRN_*\) with \(x_*\ll Z\) upon taking \(\epsilon=1/2\).
The circle bound and integral divisibility by the repeated primitive factor give (2) using (5).
For \(k\le H\), \(Z\ge\log 2\) suffices.

### Signed frequencies and source scope

The least frequency contributes a nonzero Taylor coefficient, so clearing denominators gives a nonzero polynomial in the indicated box.
For \(k>\log(2B)\), \(1+H/k\ll 1+s\), whose logarithm is absorbed by \(\log(2nsU)\).
The relations for \(b_i\) and \(b_i\pm b_j\) keep all frequencies nonzero and distinct up to sign.
Reversing a frequency negates its quotient, and all denominators have torsion zeros only.
The expansions in \(W_n\) have combined coefficient length at most \(3B\).
Each \(W_n\) has absolute moment of order \(1/2\) equal to \(\sqrt 2\), so the logarithmic measure is at most \(2\log(3\sqrt 2 B)\) for any such clearing.
Common powering preserves the circle integral, and the bound applies even if the retained order is one.
Combining with (5) gives (6), with the smaller orders covered since \(Z_1\ge\log 4\).
For polynomially bounded \(s,U,B\) and \(n<k\), (6) first gives \(\log(2+Z_1)\gg\log(2k)\).
Reinserting this and \(Z_1\ll n\log(2k)\) gives the claimed lower bound on \(n\), with dependence on the polynomial bounds.

The cited source records support the attributions and hypotheses used here.
I accept Voutier's Theorem for sufficiently large degrees and Corollary 2 for the remaining degrees at least two, including nonintegral algebraic numbers.
The function \(x/\log(2+x)\) increases for positive \(x\), and degree one has \(\mu\ge\log 2\).
I checked the recorded source passages and their applicability through the listed records without rereading the original editions or auditing their full proofs.
The review excludes unrelated parts of the earlier claims, strategy and authorization history, and Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v301.md#origin) | Roles of the excess multiplicity estimate and the three transformations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v301.md#statement) | All integral Laurent supports in the box, all prescribed orders and losses, the doubled box, length and (1)–(2). |
| [Finding](#finding) | [Strip](../../claims/Yin_C_G0147_v301.md#strip) | Both ranks, all coprime parameters in range, the determinant and all common multiplicities in (3). |
| [Finding](#finding) | [Step](../../claims/Yin_C_G0147_v301.md#step) | Primitive reduction, (4)–(5), all conjugates, transfer of one high power and size reduction. |
| [Finding](#finding) | [Iteration](../../claims/Yin_C_G0147_v301.md#iteration) | Summable losses, stopping estimate and both order regimes. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0147_v301.md#application) | Signed sums with distinct positive frequencies, (6) and the polynomial range. |
| [Finding](#finding) | [Earlier strip statement](../../claims/Yin_C_G0345_v350.md#statement) | Comparison with its second bound for a single irreducible factor. |
| [Finding](#finding) | [Three transformations](../../claims/Yin_C_G0345_v350.md#intersections) | Sign translates, squaring and conjugation on the primitive parameter. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0963_v5.md#projection) | General height estimate (2) with one factor and the conjugate multiplicity hypothesis. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0963_v5.md#minor) | Saturation, interpolation, repeated powered roots and the integral length bound. |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0963_v5.md#approximation) | Cube argument, integral parameters and the uniform degree estimate. |
| [Finding](#finding) | [Signed cost](../../claims/Yin_C_G0963_v4.md#cost) | Both signs in the expansion and reduction by a common frequency divisor. |
| [Finding](#finding) | [Half moment](../../claims/Yin_C_G0963_v1.md#criterion) | Integrability, integral coefficients and arbitrary cyclotomic clearing. |
| [Finding](#finding) | [Beukers and Smyth](../literature/BS02/Yin_U001.md#support-lattice) | Sections 3.4 and 3.7 on the support lattice and signs. |
| [Finding](#finding) | [Conjugates](../literature/BS02/Yin_U002.md#bs02-u002) | Lemma 1(ii) in all three order classes. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for polynomial coefficient domains and integral divisibility. |
| [Finding](#finding) | [Normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, heights and the circle formula. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Theorem and Corollary 2 in their respective degree ranges for (5). |
