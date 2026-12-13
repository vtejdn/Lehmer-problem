---
author: Yin
---

# Independent review of the two projection degrees in C0858 v19

<a id="finding"></a>
## Whole proof and recommendation

At 2026-12-12T22:58 UTC I reached the following finding for Yin, the human record author, on [C0858 v19](../../claims/Yin_C_G0858_v19.md#statement), lines 1–375, SHA-256 `ABCC856524C8B08E851BC37648F70289CC1EF99242B88A16CDBBD482FD578242`.
I was the separately assigned Codex reviewer and took no part in development or repair.
I received the fixed candidate and the review questions without proposer discussion, defense or an earlier verdict.
I checked the argument, the relevant mathematical passages of its dependencies and the source statements before consulting the corresponding project review findings.
I used no earlier verdict to establish a step of this proof.

**I recommend a proved assessment of (1), (2) and their consequences under the stated hypotheses, including preservation of degree by every positive power.**
I found no mathematical gap or unresolved source premise at this scope.
For every fixed \(M>0\) and integer \(K\ge1\), once \(d\ge d_0(M,K)\) and \(0<\mu\le M\), both projection degrees of any component inducing a nonzero map exceed \(K\), with no bound on its field of definition in \(\overline{\mathbb Q}\).
For cycles defined over \(\mathbb Q\) inducing a nonzero map, (2) holds with an absolute constant without a measure cap.
Both conclusions are uniform in the positive integer \(e\).
This finding makes no adoption.

### Curves, projections and the sign changes

Irreducibility and \(\mu>0\) exclude \(1,-1\) as roots, and monicity with constant term one makes every root an algebraic unit.
Inversion pairs the roots without fixed points, so \(d\) is even and at least two.
Their product is one.
The powers at each index \(j\) form a single orbit of size \(d\), still closed under inversion, so the reversed product \(P_j\) is the monic integral minimum with logarithmic measure \(j\mu\).
Distinct indices give disjoint orbits by their measures.
Raising a putative torsion quotient to its order would violate this disjointness or distinctness within a powered orbit.
This separation is internal to each branch set and allows the shared \(4e\) orbit between the two sets.
Both squarefree radicands have \(2d\) simple finite zeros and pole order \(2d\) at infinity.
The degree-two maps and the involution argument apply also for \(d=2\).

Write \(N\) for the normalization of the selected component.
The two nonconstant projections are finite, and \(k(B)=k(x,T)\).
Irreducibility gives \(\deg_T F=[k(B):k(x)]=a\) and \(\deg_x F=[k(B):k(T)]=b\).
With \(r=[k(N):k(B)]\), computing the degrees from \(N\) to the lines through \(B^\nu\) and through \(X_e,X_{2e}\) gives \(ra=2n_1,\ rb=2n_2\) in (3).
The coordinates on the product generate \(k(N)\), so adjoining the two radicals accounts for the entire extension of \(k(B)\).

If exactly one square class is trivial, its radical already lies in the base and the other can be negated alone.
For distinct nontrivial classes the second radicand stays nonsquare after adjoining the first radical, since squaring \(u+v\sqrt{S_e(x)}\) into the base forces \(uv=0\).
Thus a single sign change exists in either unequal case.
Its automorphism \(\tau\) of \(N\) gives
\[
 g_*f^*=(g\circ\tau)_*(f\circ\tau)^*=-g_*f^* .
\]
Indeed \(\tau_*\tau^*\) is the identity, and precisely one projection acquires the involution \(\iota\).
It acts by negation on degree-zero classes since the divisors \(p+\iota(p)\) are fibres of the same pencil.
The connected image in finite two-torsion is zero.
This proves necessity of (4), with no converse and no exclusion of two trivial classes.
A constant projection kills the map by trivial pullback or degree-zero pushforward.
For any nonzero cycle map some component with nonzero coefficient acts nontrivially, and its two degrees are bounded separately by \(D_1,D_2\), even for signed cycles.

### Incidences and translates

Pullback of a nonzero restriction of bidegree \((i,j)\) to \(B^\nu\) has zero divisor of degree \(ia+jb\).
Every distinct intersection downstairs costs at least one zero, including at a singularity.
For the simple-root count the union of the selected fibres is finite, so one projective coordinate change keeps all their roots finite and the leading coefficient nonzero there.
Over \(k(T)\) the degree-\(b\) equation is separable.
The Sylvester determinant is nonzero of degree at most \((2b-1)a\) since its matrix has size \(2b-1\) and entry degrees at most \(a\).
In a selected fibre, dividing out the gcd leaves coprime polynomials whose bounded relations are multiples of the reversed pair with one sign changed.
The free multiplier has degree below the gcd degree \(h=\sum_i(m_i-1)\), giving nullity \(h\), also zero for \(b=1\).
Constant row operations make \(h\) rows divisible by the local parameter.
A root of multiplicity \(m_i\ge2\) costs \(m_i\le2(m_i-1)\) discarded copies.
The summed loss is at most \(2(2b-1)a\le4ab\).

At each simple root over \(\mathcal B\), the nonzero \(x\)-derivative makes \(T-T_0\) a parameter on the unique smooth branch.
The target radicand has order one there.
By (4) the other order is odd, ruling out poles in the original coordinate and forcing \(x\in\mathcal A\).
Counting by the opposite projection gives \(2db-4ab\le2da\), and exchanging coordinates gives the second inequality of (5).
For \(l=\min(a,b)\le d/8\) these give \((1-2l/d)\max(a,b)\le l\), hence \(\max(a,b)\le4l/3\le d/6\).
Restricting the count over \(x\) to its \(2e\) orbit yields \(da-4ab\ge da/3\) distinct pairs in (6).

For a monomial equation on the torus a zero exponent forces a constant projection.
For two nonzero exponents, factoring out their gcd separates the components over \(k\).
The primitive parametrization in the candidate has a Laurent inverse by coprimality, and both powers are unramified on the torus in characteristic zero.
Above a source branch value, parity forces all \(|j'|\) target values to be branch values.
They are distinct by coprimality and their ratios are torsion, so \(|j'|=1\).
The reverse test forces \(|i'|=1\).
Then \(T=\lambda x^{\pm1}\) takes one entire branch set onto the other.
Their products give \(\lambda^{2d}=1\), whereas their minimum absolute heights \(2e\mu/d\) and \(4e\mu/d\) differ.
This excludes every translate, including every component of a nonprimitive equation.

### Joint degree and the rational estimate

I checked [Smy08, pp. 322–323, (2)–(5)](../../literature/pdf/Smy08.pdf#page=1) and [AD99, pp. 146 and 148, Théorème 1.6](../../literature/pdf/AD99--published.pdf#page=4).
The height of each original conjugate is \(H=\mu/d\).
The product in (7) uses the individual absolute logarithmic heights and the joint rational degree \(D'\).
The printed exponent is \(s((s+1)((s+1)!)^s-s)\), giving \(2(3\cdot 6^2-2)=212\).
For \(s\) independent original conjugates, writing \(L=\log(3d)\), we have
\[
 D'\ge c_s(d/\mu)^s/(sL)^{A_s}
\]
by \(D'\le d^s\).
A torsion monomial relation gives an ordinary relation on taking a power.
For two conjugates, positive equal heights force any nontrivial relation to have both exponents nonzero and of equal absolute value.
Reciprocity and the absence of torsion quotients between distinct conjugates then give \(\beta=\alpha^{\pm1}\).

For \(D\le d/16\), (3) gives \(l\le2D\le d/8\) on the chosen component.
Dependent pairs lie on four curves of bidegrees \((2,1),(2,1),(4,1),(4,1)\) after clearing denominators.
Their total contribution is at most \(12a+4b\le52a/3<da/3\) for \(d>52\).
Choose an independent pair.
Fixing the coefficient used to normalize \(F\) makes the product over distinct conjugate equations Galois invariant.
Distinct images require distinct conjugate components, all present with absolute multiplicity at least one by rationality.
Even if some components have the same image, (3) bounds the product degrees in \(T,x\) respectively by \(2D_1,2D_2\).
A zero polynomial on specialization would give a vertical or horizontal factor, impossible for these images.
Each coordinate generates the original conjugate field by containment and equal degrees.
Adjoining the coordinates in both orders therefore gives \(D'=[\mathbb Q(\alpha,\beta):\mathbb Q]\le2dD\).
Using (8) on the original pair gives \(D\ge c_2 d/(2^{213}\mu^2 L^{212})\), with \(c_2\) from (7).
Together with \(D\ge1\) for \(d\le52\) and the separate range \(D>d/16\), this permits the absolute constant \(\min(1/52,1/16,c_2/2^{213})\) in (2).
No height of a powered coordinate enters this estimate.

### Uniform relations and roots of unity

If \(v^q=\zeta\prod u_\ell^{b_\ell}\), then for every automorphism fixing \(U\) the \(q\)-th power of \(\sigma(v)/v\) is \(\sigma(\zeta)/\zeta\).
Thus the quotient itself is torsion even before \(\zeta\) is known to lie in \(U\).
Separation fixes \(v\), hence \(v,\zeta\in U\).

The group generated by \(u_1,\ldots,u_s,v\) modulo torsion is finitely generated and torsion free of rank \(s\), with unit representatives in \(U\).
The place formula gives the triangle inequality and integral homogeneity in absolute value.
Bounded height bounds the minimal polynomial coefficients at fixed field degree, giving finiteness and, by taking powers, positivity away from the zero class.
Successive choices therefore exist, with nondecreasing minima at most \(H\) by independence of the original tuple.
Their own joint degree is at most \(d^s\), so (7) gives \(\prod\lambda_i\ge c_s d^{-s}(sL)^{-A_s}\).
The rational flag intersects the lattice in saturated subgroups, allowing a basis by lifting generators of the successive rank-one quotients.
For \(R\ge H\) the dyadic moduli satisfy \(2R/\lambda_i<N_i\le4R/\lambda_i\).
Suppose two distinct classes of height at most \(R\) have identical residues.
At their last unequal coordinate \(j\), \(N_j\) divides every earlier modulus, and later differences vanish.
Dividing their difference by \(N_j\) gives a lattice element outside the preceding span of height at most \(2R/N_j<\lambda_j\).
This contradiction bounds the count at \(R=(s+1)mH\) by
\[
 \frac{(4R)^s}{\prod\lambda_i}
 \le c_s^{-1}\big(4(s+1)mM\big)^s(sL)^{A_s}.
\]
All \((m+1)^{s+1}\) combinations with exponents in \(\{0,\ldots,m\}\) lie in this ball by the triangle inequality.
Choosing \(m=\lceil C_{s,M}L^{A_s}\rceil\) with sufficiently large constant makes the bound strictly smaller than their number.
A collision has nonzero \(v\)-coefficient by independence and gives (9) with every absolute coefficient at most \(m\).

I checked [Del09, pp. 981–984, in particular Théorème 1.6](../../literature/pdf/Del09--published.pdf#page=4).
Independence rules out the source's union of torsion translates of proper subtori.
The weak upper hypothesis on the product thus gives the strict lower bound (11) with \(B_s=3s\{2(s+1)^2(s+1)!\}^s\) and the positive constant in the denominator.
Since \(\delta\le d^s\), this yields
\[
 \delta>\frac{d^s}{c_2(s)M^s(sL)^{B_s}} .
\]
For a root of unity \(\zeta\in U\) of order \(w\), [Bel17, pp. 6–7](../../literature/pdf/Bel17--author-2017.pdf#page=6) gives an abelian cyclotomic subfield of degree \(\varphi(w)\).
Scalar extension preserves spanning, so \(\delta\le[U:\mathbb Q(\zeta)]\le d^s/\varphi(w)\) without a normality or disjointness assumption on \(U\).
The prime-power totient is at least the square root of the prime power except at \(2^1\), losing only \(1/\sqrt2\), and \(w=1\) is immediate.
Thus \(w\le2\varphi(w)^2\ll_{s,M} L^{2B_s}\).
Summing at most \(w\) roots per order gives \(O_{s,M}(L^{4B_s})\) possible roots over **all** such fields together.

### Recovery of the geometric equation and the last count

Suppose \(\min(n_1,n_2)\le K\).
Already \(d>16K\) ensures \(l\le2K\le d/8\), \(a,b\le8K/3\) and \(da/3>2ab\).
Thus a polynomial of bidegree at most \((b,a)\) vanishing on (6) vanishes on \(B\).
It is divisible by \(F\), and the degree bounds force a scalar multiple.
The evaluation matrix has rank \((b+1)(a+1)-1\).
A basis of rows uses at most twice this many original conjugates.
Over their field \(E\) the rank is unchanged by the criterion using minors, so the one-dimensional kernel gives a normalized equation over \(E\).
Only the image equation needs this descent.

In (12) and (13) the candidate reuses \(r\) for the multiplicative rank of this list modulo torsion, independently of the covering degree in (3).
It is positive since the list is nonempty and the conjugates have positive height.
Field closure identifies \(E\) with the field of a maximal independent sublist, so \([E:\mathbb Q]\le d^r\).
At any incidence adjoining \(\alpha\) costs at most \(d\), and specializing \(F\) then recovers \(\beta\) at cost at most \(a\), proving (12).
Independence of the enlarged tuple would require
\[
 c_{r+2}d\le a M^{r+2}\big((r+2)L\big)^{A_{r+2}},
\]
impossible eventually since \(r\le2((b+1)(a+1)-1)\) takes only finitely many values for fixed \(K\).

If \(\alpha\) lies in the span, (9) gives \(i=q,\ j=0\).
Otherwise it extends the basis, and (9) for \(\beta\) gives \(j=q\) and \(i\) the negative of the exponent of \(\alpha\) on the right.
The torsion factor is controlled also in \(E(\alpha)\) by the rank-\((r+1)\) estimate.
For fixed \(P,e,B\), let \(Q\) bound the absolute exponents in (13) and \(W\) bound the torsion orders over these two ranks.
Raising to \(8e\) gives precisely \(x^{4i}T^{2j}\) or \(x^{4i}T^j\) on the left.
With the same basis for all pairs there are at most
\[
 2(2Q+1)^{r+2}\sum_{w\le W}\varphi(w)
\]
equations.
Taking powers of the constants cannot increase this count.
Clearing negative exponents on the torus gives bidegree at most \((4|i|,2|j|)\), and exclusion of translates bounds each contribution by \(4a|i|+2b|j|\).
Even a reducible equation needs only this single intersection bound.
Both \(Q,W\) are bounded by fixed powers of \(L\) times constants depending only on \(K,M\).
The resulting total is \(o_{K,M}(d)\), contradicting \(da/3\ge d/3\) with a common threshold independent of \(e\), coefficients, field and signature.
This proves (1) and the component argument gives its cycle consequence.
A sequence with \(\mu\to0\) must have \(d\to\infty\) since the coefficient bound \(\binom{d}{j}\exp(\mu)\) leaves finitely many inputs in bounded degree and bounded measure.

### Source completeness, earlier findings and limits

I accept the external statements above at the indicated hypotheses and application depth.
For the geometric inputs I checked the following primary passages.

* [Stacks Project, §53.2](https://stacks.math.columbia.edu/tag/0BXX), Lemmas 53.2.2–4 and Theorem 53.2.6, give extension of rational maps, flatness over a normal target, finiteness for the nonconstant proper projections and the function-field correspondence.
  Lemmas 53.2.8–9 also identify the smooth models and normalizations here since \(k\) is algebraically closed of characteristic zero.
* [Stacks Project, Lemma 33.44.11](https://stacks.math.columbia.edu/tag/0AYZ) applies to both nonconstant maps of proper curves and \(\mathcal O(1)\).
  I also checked [§33.44](https://stacks.math.columbia.edu/tag/0AYQ), Lemmas 33.44.7, 9 and the proof of 12, for additivity on line bundles and the degree of the zero divisor.
* [Smith, §2, p. 181](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/EC0DB304E22434C0C7FBE267891EB602/S1461157010000410a.pdf/families-of-explicitly-isogenous-jacobians-of-variable-separated-curves.pdf#page=3) gives the pullback then pushforward convention, integer additivity and the zero contribution of fibres.
  The candidate takes both maps on the smooth normalization, so it requires no Jacobian of a singular image.
  [Milne, Abelian Varieties, 2 January 2022, Theorem 8.2, p. 13](https://www.jmilne.org/math/xnotes/AVs.pdf#page=13) gives the finite kernel of multiplication by two on the target Jacobian.

I found no missing substantive source input.
I checked the mathematical content and locators, without auditing the original external proofs or verifying the history of the delegate's work.
The Sylvester nullity and order estimates are proved locally and use no minimal-polynomial resultant identity from Smy08.

After the independent checks I compared [R1541](Yin_R_G1541_v1.md#finding) on powered curves, [R562 v1107](Yin_R_G0562_v1107.md#finding) on joint degrees, [R562 v116](Yin_R_G0562_v116.md#bounded-rank-descent) on field closure and lattice counting, and [R562 v134](Yin_R_G0562_v134.md#trace-commutator-orbits) on relative degree.
The [R330 finding](Yin_R_G0330_v1.md#c94-short-lcm-actual-extraction-finding) declares self-review and was compared only for the elementary totient inequality.
The candidate supplies its own deductions at the required radii and ranks.
It needs no canonical-height estimate, classification of trace correspondences, descent minimum, commutator growth theorem or assumption on a Salem signature.
In the contextual [D19, (CZ3)](../../drafts/Yin_D_G0019.md#characteristic-zero-power-interface), summing either sign over each product sign, or the product sign over either fixed sign, indeed gives zero.
The factor two on pullback by \(\rho\) comes from \(T=X^2\) at infinity.
This comparison supplies no premise for (4).

The cycle degrees count the given geometric components with absolute multiplicities.
The proof gives necessary conditions only and leaves open homomorphisms represented in unbounded degree.
It supplies neither an operator norm estimate nor an unconditional gap for \(\mu\).
This is a mathematical proof review without proof-assistant verification or a completion finding for [G0001](../../tasks/Yin_T_G0001_v1.md#contract) or the [common contract](../../tasks/Yin_T_G0002_v1.md#contract).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0858_v19.md#statement) | All hypotheses, degrees on normalizations, signed cycles, geometric and rational quantifiers, (1), (2) and the limiting consequence. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0858_v19.md#origin) | Mathematical comparison with (CZ3) and the stated roles of the earlier methods. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0858_v19.md#projection) | Branch sets, function fields, both towers, all square classes, Jacobian action and geometric sources in (3) and (4). |
| [Finding](#finding) | [Incidences](../../claims/Yin_C_G0858_v19.md#incidences) | Intersection degrees, specialization, nullities, multiplicity losses, parity, (5) and the count in (6). |
| [Finding](#finding) | [Monomials](../../claims/Yin_C_G0858_v19.md#monomials) | Zero and signed exponents, primitive components, torsion separation and the two height sets. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_G0858_v19.md#degrees) | Power fields, absolute height normalization, (7), (8), exact exponent and the inverse-pair test. |
| [Finding](#finding) | [Rational cycles](../../claims/Yin_C_G0858_v19.md#rational) | Both cutoffs, independent incidence, conjugate equations, signed charges and both degree bounds proving (2). |
| [Finding](#finding) | [Relations](../../claims/Yin_C_G0858_v19.md#relations) | Field closure, lattice minima, all radii, collision, relative degree and simultaneous torsion bounds in (9)–(11). |
| [Finding](#finding) | [Geometric components](../../claims/Yin_C_G0858_v19.md#geometric) | Row selection, descent of the equation, (12), (13), both rank cases, number and degrees of translates, uniform threshold in (1). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0858_v19.md#scope) | Meaning of the degrees, stated limitations and source applications. |
| [Finding](#finding) | [Powered models](../../claims/Yin_C_G0858_v16.md#statement) | Definitions of the powered polynomials and smooth projective curves only. |
| [Finding](#finding) | [Joint degree comparison](../../claims/Yin_C_G0901_v50.md#height) | Specialization in both orders and the rank-two height method, with powered fields checked directly here. |
| [Finding](#finding) | [Conjugate fields](../../claims/Yin_C_G0345_v116.md#fields) | Torsion separation, field closure, independence of distinct labels and fixed-rank joint degrees. |
| [Finding](#finding) | [Successive minima](../../claims/Yin_C_G0345_v116.md#multiplicity) | Saturated flag and dyadic residue argument as used for (9). |
| [Finding](#finding) | [Relative degree](../../claims/Yin_C_G0345_v134.md#relative) | Independent original coordinates over the maximal abelian field and the logarithmic exponent. |
| [Finding](#finding) | [Totient](../../claims/Yin_C_G0094_v1.md#oriented-row-bound-failure) | Equation (3) alone, including orders one and two. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute logarithmic height, place formula and coefficient bound. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Théorème 1.6 for coordinate heights, joint degree and fixed-rank exponents in (7), (8) and (10). |
| [Finding](#finding) | [Del09](../literature/Del09/Yin_U001.md#del09-u001) | Théorème 1.6, strict contrapositive, relative degree and exponent in (11). |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Cyclotomic degree and abelian Galois group only. |
