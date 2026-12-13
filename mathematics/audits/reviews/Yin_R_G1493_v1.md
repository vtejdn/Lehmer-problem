---
author: Yin
---

# Independent review of the Wronskian estimate for residue classes

<a id="finding"></a>
## The grid loss and both applications hold

At 2026-12-12T18:09 UTC I found the full [G0345 v902 argument](../../claims/Yin_C_G0345_v902.md#comparison) valid for Yin, including (1)–(11) and both signs in the final application.
The fixed working file had SHA-256 `DFA02281FF3612C086C8CD1E5CB41B183E4F22FB6CA685D8240F69ED80562C83`.
I was the separate reviewing agent, outside proof development.
I received the candidate and the review questions without proposer discussion, defenses or prior conclusions on this candidate.
I formed my findings from the statements, proofs and necessary mathematical inputs before consulting the earlier project findings on those inputs.
This finding supports adoption at the stated scope and makes no Claim or Task decision.

### Parameters, integrals and the orbit

For every integer \(n\ge2\) and every integer \(b\) coprime to \(n\), the map \(e\mapsto c+be\bmod n\) is injective on the occupied indices.
Thus after the single shift each row is an ordinary nonzero integer polynomial of degree at most \(D\), the sum has nonzero constant term and \(D\ge k-1\).
Each list of extreme exponents has distinct entries in \([0,D]\).
This proves both bounds for \(L\), including \(D=1\), and separation by \(\delta D\) in just one list gives \(L\le\binom{k}{2}\log(1/\delta)\).
No size or sign condition on \(b\), primality, degree bound on the Laurent rows or restriction on their internal supports entered here.

Write \(R(z)=\max_j|f_j(z)|\) and \(S(z)=\sup_{|y|=1}|A_z(y)|\).
The coefficient integral and triangle inequality give \(R\le S\le kR\).
The logarithm of \(R\) is bounded above and majorizes the integrable logarithm of any one row, so \(U\ge m(f_j)\ge0\).
On regular fibers, BS13, Theorem 2.1, applies to \(A_z(e^{ix})/S\) on \([0,2\pi]\) with complex coefficients and frequencies \(i e_j\).
The exponential prefactor is one, so a sublevel set at \(e^{-u}\) of normalized mass \(p>0\) satisfies \(1\le(C_1/p)^{k-1}e^{-u}\).
The same tail bound is automatic at mass zero.
Integration gives \(0\le\log S-B\le C_1(k-1)\).
This also controls the negative part for Fubini, since the positive part is bounded on the torus.
Now \(A_z(y)=z^c F(z^n,z^b y)\), and averaging first in \(y\) then in \(z\) gives \(\int B=m(F)\) and both first-line bounds in (1).

For \(\omega^n=1\), \(A_{\omega z}(y)=\omega^c A_z(\omega^b y)\), and \(\omega^b\) visits the full grid.
Reflection of an exterior root \(\alpha\) takes out the factor \(|\alpha|\) on the circle and commutes with the rotation of the roots.
The leading modulus and all such factors give \(e^B\) by the root formula.
The logarithmic grid average is therefore \(B+n^{-1}\sum_\ell\log|1-v_\ell^n|\), giving the sign and constant \(-t\log 2\).
One can discard the finite orbits of zeros of the rows and \(P\).
The unordered roots vary continuously away from degree drops, and folding and truncating are continuous there even for multiple or circle roots.

For (2) one may take \(c_0=1/4\).
The inner case gives \(1-e^{-1}\).
In the other case \(r^{n-1}\ge r^n\ge1/4\), using the increase of \((1-1/n)^n\) from \(n=2\).
At the nearest grid point rotated to one,
\[
 |1-v^n|^2\ge n^2\big((1-r)^2/16+\theta^2/\pi^2\big)
             \ge n^2|1-v|^2/16 .
\]
Truncating this one distance gives the claimed product, including equality of the point and the root by continuity.

The mean logarithm of the factor on the small circle is \(\log\max(|y-v|,1/n)\), also when \(y=v\) by direct evaluation.
The reversed polynomial bounds the folded modulus outside by \(S|w|^h\), and inside the bound is \(S\).
Thus the extra logarithm in (3) is at most \(h\log(1+1/n)\le1\).
The grid spacing exceeds \(2/n\), so each folded root changes at most one sample, with repeats only decreasing the union size.
Consequently \(\nu(E)\le t\).
Averaging the truncated sum gives \(\int J_z(1)\,d\nu\ge m(F)-t\log4\).
Subtracting \(\log|P|\) only where the values differ proves (4) with \(C_2=\log4\).

### Derivatives, extreme coefficients and the exceptional integral

Let \(d_o,d_i\) count the roots of \(G\) on or outside the circle and strictly inside it, respectively, and \(d=d_o+d_i\).
In the [boundary identity](../../claims/Yin_C_G0345_v901.md#boundary), an exterior or boundary root contributes \(-(\alpha+z)/(\alpha-z)\) to \(2\mathcal D G/G-d\).
An interior root contributes the conjugate of \((1+\bar\alpha z)/(1-\bar\alpha z)\), including the value one for \(\alpha=0\).
Each nonempty unsigned sum has positive real part in the open disk.
The argument of its analytic square root lies between \(-\pi/4\) and \(\pi/4\).
The mean value property on smaller circles and Fatou's lemma away from finitely many poles give (5) with bound
\[
 \frac{\sqrt d+\sqrt{2d_o}+\sqrt{2d_i}}{\sqrt{2D}}\le 3/\sqrt2 .
\]
Empty sums vanish, so \(C_3=3\) suffices also for constants.

For \(x=|\mathcal D G/(DG)|\), use \(\log^+x\le2\log(1+\sqrt x)\) with normalized measure on \(E'\).
For nonconstant \(G\) every iterated Euler derivative remains nonzero of degree \(d\).
The maximum of the partial products of the successive ratios is bounded by the product of their maxima with one, off a finite set.
This gives
\[
 \int_{E'}\log L_G\,d\nu\le 2(k-1)a\log(1+3/a)
                       \le 4(k-1)a\log(2/a).
\]
Constants give \(L_G=1\) almost everywhere and the null-set convention follows by continuity.

At either extreme of \(W\) only the simultaneous choices of that extreme in every column can contribute.
They give the product of the row coefficients times \(\prod_{i<j}(a_j^\pm-a_i^\pm)\), nonzero even with a zero exponent.
The two choices coincide when all rows are monomials.
Removing the lowest monomial and using the root formula in both directions bounds \(m(W)\) below by the larger log modulus, hence by \(m_0\log D-L\).
This explains the minimum over two whole lists, with no choice of different ends for individual pairs.

The Euler derivatives retain the row characters.
Their product cancels in \(V\), whose logarithm is integrable as a difference of polynomial logarithms and a constant.
Dividing determinant row \(i\) by \(D^i\) accounts for exactly \(D^{m_0}\).
The permutation expansion and (6) on the full circle cost at most \(\log(k!)+4k(k-1)\log 2\le4k^2\) in the integral of the positive logarithm.
Subtracting the full mean and using \(\sum m(f_j)\le kU\) gives (7) with \(C_4=4\).

Replacing any maximizing column \(j\) by the sum of the columns leaves \(W\) unchanged by alternation.
It gives \(|V|R\le k!|P|L_P\prod_{i\ne j}L_{f_i}\), hence (8) even at ties wherever the ratios are defined.
For any nonnegative invariant \(g\), averaging the indicator of \(E\) over the orbit gives \(\int_E g\le t\int g\).
Applying this to \(\log^-|V|\) keeps the coefficients of both \(tL\) and \(tkU\) equal to one.
The remaining cost in (4), (7) and (8) is at most
\[
 6k^2t+4(k^2-1)t\log(2e/t),
\]
since \(\log4+1+\log k+\log(k!)\le2k^2\) and \(a\log(2e/a)\) increases on \([0,1]\).
Thus \(C=20\) suffices in the second line of (1), including \(t\) close to one.

### Consequences and the original degree

Combining the two bounds for \(U-m(F)\) and \(m(F)-m(P)\) leaves
\[
 (1-kt)U\le m(P)+C_1(k-1)+tL+20k^2t\log(2/t).
\]
This proves (9) through \(kt=1/2\).
At fixed \(k\) the last term is bounded, and \(h(P,f_j)\le U+\log k\) for every row.
The [pair estimate](Yin_R_G1473_v1.md#finding) applies to any two nonzero integral polynomials with no degree bound.
The height implication uses the shared analytic denominator with value \(e^{h(P,f_j)}\) at zero, so the first surviving integer coefficient gives uniform separation.
The low-energy band and the shift set in G0147 v199 make the entropy collision and restored tail bound independent of the positions of the coefficients.
There is no coprimality assumption in this implication.

For monic irreducible nontorsion \(P\), divisibility of \(f_j\) by \(P\) would make it a scalar multiple by degree, impossible by disjoint support and \(k\ge2\).
Also \(P(0)\ne0\).
The criterion gives the short cyclotomic multiple and the bound on \(\int\log^+|P|\), since the cyclotomic multiplier is the full torsion divisor and the [torsion estimate](Yin_R_G1379_v1.md#finding) counts all multiplicities.
The positive-logarithm sentence at line 171 belongs to this irreducible case.
For example (9) alone allows \(P=(2+z)(1-z^n)^n\) with \(n\ge4,\ b=h=1,\ k=2\).
Here \(m(P)=\log2\) and \(tL=\log(n^2+1)/n\), but \(|2+z|\ge1\) gives \(\int\log^+|P|\ge n\int\log^+|1-z|\).

In the unit-gcd case, the two extreme coefficients are units when \(0<m(P)<\log2\).
Normalize to monic and choose an irreducible factor with an exterior root.
Some \(f_j\) omits this factor, since a unit gcd rules out a common nonunit.
If the \(B_j\) have unit gcd, their rational Laurent Bézout identity survives substitution and multiplication of individual rows by units.
No common integer prime appears, since substitution and shifting preserve every coefficient.
This uses no integral Bézout assertion.

The [descent](Yin_R_G1408_v1.md#finding) uses the intermediate residual pair in G0147 v154, even if the reduced numerator contains torsion factors.
Before specialization the multivariate residuals are coprime, so a common geometric hypersurface would give a rational factor by conjugacy.
A common nontorsion root after specialization therefore yields a point on a component of codimension at least two.
BMZ07, Theorem 4.1, with trivial twists gives a bounded nonzero character, hence a relation orthogonal to the exponent vector.
Passing both original forms through its primitive quotient preserves the specialization and lowers the rank.
Bounded integer length gives finitely many starting patterns, finite branching gives bounded residual lengths, and rank at most one terminates the descent.
At a nontorsion point \(\alpha\) the resulting numerator has order \(\max(0,\operatorname{ord}_\alpha P-\operatorname{ord}_\alpha f_j)\), since the residuals have no common such zero.
This retains the chosen exterior root and never increases any nontorsion multiplicity.
After removing monomials, all numerator roots are algebraic integers in full conjugacy classes with multiplicities.
Dividing by the nonzero integer leading coefficient therefore gives a monic integral polynomial of no greater length and measure in \((0,m(P)]\).
Its term count is bounded by its length.
The [whole-polynomial consequence of G0909 v7](Yin_R_G1483_v1.md#finding) gives the uniform gap, with \(m(P)\ge\log2\) already separated.
The argument applies the support estimate to this entire numerator, without assuming that arbitrary factors of short polynomials are short.

At fixed \(k\), \(t\to0\) makes the absorption condition eventual.
Any bounded subsequence of \(tL\) would contradict the gap when \(m(P)\to0^+\).
For the [centered lift](Yin_R_G0562_v343.md#prime-cyclic-row-gap-review), eventual [reciprocity up to sign](Yin_R_G0562_v337.md#sharp-two-band-threshold-review) follows factorwise below \(\log\theta\), treating \(z-1\) separately.
The single center modulo the odd prime leaves \(r=\lfloor k/2\rfloor\) opposite pairs.
With \(B=\lfloor(n-1)^{1/r}\rfloor\), the \(n\) points in \(B^r<n\) boxes give a nonzero and hence invertible dilation and span at most \(2n/B\).
One pair may be sent to \(\pm1\).
Subtracting the smallest fast exponent shifts the common diagonal monomial and leaves the width unchanged.
Thus \(t\ll_k n^{-1/r}\), and \(tL\le\binom{k}{2}t\log D\) proves (10).

Write \(P_0\) for the irreducible minimum.
For both the given product and the [bounded witness](Yin_R_G0562_v354.md#bounded-witness-review), any nontorsion irreducible common row divisor \(g(X)\) would make \(g(z^n)\) a divisor with only nontorsion roots.
The only available nontorsion irreducible is \(P_0\), occurring once, so \(g(z^n)\) would be its Laurent associate.
All support differences would then be divisible by \(n\), excluded by hypothesis.
Monicity up to sign follows eventually from small measure and excludes scalar content.
Removing the common row gcd therefore removes only cyclotomic padding, keeps all \(k\) rows and the same measure, and cannot increase the normalized degree.

The width after this reduction satisfies \(20h\le n\) eventually.
In G0345 v353 this implies the strict [strip condition](Yin_R_G0562_v351.md#support-lattice-torsion-review) \(10h<n\) and bounds the [unique carrier](Yin_R_G0562_v347.md#padded-neutral-factor-review) span by \(2D_0\).
The polygon has at most \(2k\) vertices, so opposite exposed edges give at most \(k\) directions in dimension two.
For a segment all directions are parallel.
Preserving all equalities and inequalities of base exponents within each fast row preserves every cancellation.
For \(T\) the bound on the number of formal terms in v353, fixing free coordinates modulo the absolute pivot determinant gives integral pivots.
With at least one free coordinate, at most \(T^2\) proper hyperplanes cannot cover the free grid of side \(T^2+1\).
With no free variables consistency already suffices.
All changed steps have polynomial size at fixed \(k\), and their diagonal exponents \(nz_\nu+bv_\nu\) stay nonzero since \(0<v_\nu<n\).
This verifies the witness bound independently of the initial padding degree.
For the reduced witness \(D'\), (10) applies and
\[
 \log D'\le A_k\log(2+n+D_0)\le A_k\big(\log(n+3)+\log D_0\big).
\]
Since \(\log(n+3)=o(n^{1/r})\), the ratio in (10) diverges for \(D_0\) itself.
The existence of representations along arbitrary shrinking sequences remains open.

### Balanced partitions and both signs

Take \(l\ge1\).
Each raw degree is a sum of \(l\) odd integers, and the difference is nonzero modulo every chosen prime because only its own summand survives.
The common monic divisor is cyclotomic, so removing or restoring it preserves the even nonzero degree difference, both signed measures and \(H\).
In particular \(\ell>0\), and the higher degree and the constant term survive in each restored sum.

Let \(\sigma=\pm1\), and write \(T=(z^w-1)A(z^n)\) for the side containing the largest prime's factor and \(S=B(z^n)\) for the other.
If \(T\) is higher, use \(T+\sigma z^\ell S\).
If \(S\) is higher, multiplying \(S+\sigma z^\ell T\) by \(\sigma z^{-\ell}\) gives \(T+\sigma z^{-\ell}S\).
Thus \(2a=\deg T-\deg S\equiv w\bmod n\) in both cases.
As \(n\ge5\) and \(n\nmid w\), \(a\) is a unit modulo \(n\).
The three rows in order are \(-A(X),\sigma B(X),X^{(w-2a)/n}A(X)\) with \(b=a\), including negative \(a\).
Their maximum modulus on the diagonal is \(\max(|A|,|B|)\) evaluated at \(z^n\).
Changing the first log modulus by \(\log|1-z^w|\) changes the maximum of the two logs by at most its absolute value.
Power invariance gives \(|U-H|\le\|\log|1-z|\|_1\) and hence \(m(F)=H+O(1)\).

In the [balanced calculation](Yin_R_G0562_v330.md#bounded-energy-band-dips-review), the linear Jensen mean equals \(H\), half the \(L^1\) norm of the signed log difference.
Distinct Fourier cross terms have factor \(1/(pq)\), giving squared norm \(O(l)\) by Cauchy–Schwarz.
Conditionally on the fractional coordinate in \([1/4,3/4]\), the Chinese remainder theorem gives independent grids with uniformly bounded fourth moments.
Each cosine has variance \(1/2\) and the derivative of the log function of that cosine has modulus at least \(1/4\).
The resulting variance bound \(1/32\) per term gives second moment \(\gg l\) and fourth moment \(O(l^2)\) for the difference with a conditionally independent copy.
Interpolation and the triangle inequality give the lower bound without any assumption on the conditional mean.
Thus \(H\asymp\sqrt l\) uniformly.

The degree after translation is the larger raw degree, at most \(2lM\).
Ked07, Theorem 4, with modulus one and fixed \(A=2,\epsilon=1\) gives \(2l\le\pi(n)\ll n/\log n\), absorbing small \(n\) into the constant.
Here \(t=2/n,\ L\le3\log D,\ \log D\le\log(2l)+2l\log n\) and \(U\ll1+\sqrt l\).
Both sides of (1) consequently give an absolute additive error in (11), with no prime-ratio condition or use of \(kt\le1/2\).

For \(l\to\infty\) both whole measures diverge.
For bounded \(l\) the restored sum has at most \(2^{l+1}\) terms, so the same whole-polynomial support bound excludes positive measures tending to zero.
Exact zero remains possible.
For \(l=1\) and primes \(p<q\), the restored sum factors as \((z^{(q+p)/2}-\sigma)(z^{(q-p)/2}+\sigma)\).
The conclusion concerns the whole signed polynomial and supplies no lower bound for a chosen factor with uncontrolled complement.

### Source coverage and limits

I checked the retained editions of BS13, Theorem 2.1, p. 556, Hay59, pp. 3–4 including (1.2), Ked07, Theorem 4, p. 3, Smy71, p. 169, and BMZ07, Theorem 4.1, pp. 20–21.
I accept these inputs at statement and applicability depth without a new audit of the external proofs.
The cited project findings were used only for the unchanged inputs described above.
From the [earlier alignment argument](Yin_R_G1490_v1.md#finding) I used only the derivative identity and the construction conventions.
Its prime-range restriction does not enter (11).
The term-count estimate of G0345 v343 and the single-factor estimate of G0345 v352 serve only as comparisons.
I found no missing substantive source, unresolved dependency or circular use.
This is a mathematical proof review without proof-assistant verification or a completion finding for unrestricted Lehmer.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v902.md#comparison) | Full statement, both inequalities in (1), the examples and all quantifiers on the modulus, slope, rows, degree and spacings. |
| [Finding](#finding) | [Fibers](../../claims/Yin_C_G0345_v902.md#fiber) | Haar integrals, normalization, folded roots, grid averages, (2)–(4), null sets and multiplicities. |
| [Finding](#finding) | [Derivatives](../../claims/Yin_C_G0345_v902.md#derivatives) | (5)–(6) for arbitrary degree at most the common bound, all exceptional masses and constants. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0345_v902.md#wronskian) | Both extreme coefficients, invariance, (7)–(8), column replacement and all losses in (1). |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v902.md#consequences) | All statements and proofs in (9)–(10), positive logarithm, gcd, gap, divergence and transfer through arbitrary padding. |
| [Finding](#finding) | [Balanced partitions](../../claims/Yin_C_G0345_v902.md#balanced) | Statement and proof of (11), both signs and degree orders, unrestricted prime ranges and exclusion of shrinking positive whole measures. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 with complex coefficients, purely imaginary frequencies and normalized sublevel mass. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered means including boundary zeros, with a central linear zero evaluated directly. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithm, extreme coefficients, multiplicativity and monomial shifts. |
| [Finding](#finding) | [Sublevel calculation](../../claims/Yin_C_G0147_v203.md#moment) | Pure frequencies on the Haar circle, with supremum normalization supplied in v902. |
| [Finding](#finding) | [Boundary sums](../../claims/Yin_C_G0345_v901.md#boundary) | Root split, conjugation, signs and common degree normalization only. |
| [Finding](#finding) | [Positive transform](../../claims/Yin_C_G0147_v201.md#transform) | Square root and harmonic mean on smaller circles only. |
| [Finding](#finding) | [Euler determinant](../../claims/Yin_C_G0147_v158.md#implicit) | Extreme Vandermonde calculation only. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Uniform integer pair length without coprimality or degree restriction, including its proof through the collision. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Nondivisible comparison, short cyclotomic multiple and uncorrected positive logarithm for irreducibles. |
| [Finding](#finding) | [Torsion divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Bounded signed binomial count with full multiplicities in the criterion. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0147_v154.md#descent) | Simultaneous residual pair with bounded length and no common nontorsion zero. |
| [Finding](#finding) | [Character relation](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on codimension at least two with trivial twists. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk criterion for a monic polynomial with nonzero constant term. |
| [Finding](#finding) | [Term count](../../claims/Yin_C_G0909_v7.md#support) | Single integer polynomial of bounded support, applied to the surviving monic numerator and the bounded-size restored sums. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0345_v337.md#rigidity) | Whole-polynomial reduction below the strict plastic threshold. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Irreducible threshold, normalization and exceptions at zero and one. |
| [Finding](#finding) | [Centered lift](../../claims/Yin_C_G0345_v343.md#lift) | Opposite pairs, fixed row count, width, invertible slope and diagonal identity. |
| [Finding](#finding) | [Padded witness](../../claims/Yin_C_G0345_v353.md#statement) | First degree bound, exact hypotheses and preservation of occupied rows only. |
| [Finding](#finding) | [Directions](../../claims/Yin_C_G0345_v353.md#directions) | Carrier span and number of cyclotomic directions. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0345_v353.md#compression) | Equality classes, integral choices, bounded span and nonzero diagonal steps. |
| [Finding](#finding) | [Strip](../../claims/Yin_C_G0345_v350.md#strip) | Width threshold and factorwise cyclotomic degree bound in the witness proof. |
| [Finding](#finding) | [Carrier](../../claims/Yin_C_G0345_v347.md#factor) | Removal of common row content, unique carrier and remaining cyclotomic directions. |
| [Finding](#finding) | [Alignment](../../claims/Yin_C_G0345_v901.md#prime-partitions) | Prime construction, gcd, parity and degree ordering only. |
| [Finding](#finding) | [Balanced energy](../../claims/Yin_C_G0345_v330.md#statement) | Products (3) and uniform two-sided estimate (4). |
| [Finding](#finding) | [Energy proof](../../claims/Yin_C_G0345_v330.md#prime-energy) | Linear mean, Fourier estimate and conditional moment bounds. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the absolute upper bound on the number of primes. |
