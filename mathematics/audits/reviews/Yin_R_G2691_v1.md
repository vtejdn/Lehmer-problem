---
author: Yin
---

# Independent review of simultaneous irreducibility on a reciprocal interval

<a id="finding"></a>
## One direction for the entire parameter set

At 2026-12-29T15:39 UTC I completed the mathematical review for Sheng Yin of [version 10](../../claims/Yin_C_G0980_v10.md#statement), including all four sections and (1)–(4).
The file before assessment had SHA-256 `A22AE3D97451A01C6534C6DDEDD04506FA3054A43C0330C8A1E62C1C4209BDB9`.
I worked as an isolated Codex agent with no role in the proof development.
I reported initial findings from the candidate and the requisite mathematical statements and arguments before reading earlier assessments, reviews or contextual comparisons.
I received no development discussion or author defense.
I find the assertions and the equivalence valid with the stated order of quantifiers.

### The interval and the coefficient restrictions

With no circle roots the two distinct interior target values in version 9 give simple roots by the positive angular derivative.
When the set of circle roots is nonempty and all are simple, one can first choose rational \(\lambda>\cosh\mu\) so close to the threshold that \((\lambda+1)/(\lambda-1)>R\).
The strict degree bounds and stability in version 2 make both quotients \(u,v\) nonconstant finite Blaschke products up to constants of modulus one.
For \(|\eta|<1\) neither \(u-\eta\) nor \(1-\eta u\) vanishes on the circle.
The angular derivative of the argument of \((\eta u-1)/(u-\eta)\) is the derivative of \(\arg u\) times \(-(1-\eta^2)/|u-\eta|^2\).
Thus the difference from \(v\) has nonzero derivative at each crossing.
Inverting the parameter and trimming both ends still allows rational \(A,B\) with the required strict ratio before \(L\) is chosen.

The trace identity forces even multiplicity at either real circle root, so simplicity excludes both.
Taking \(L\)-th roots preserves simplicity, and for \(12\mid L\) every point with one of the five integral circle traces satisfies \(z^L=1\).
The root neighborhoods can be taken invariant under inverse conjugation, and compactness supplies a single perturbation tolerance for the closed interval at each fixed \(L\).
The prescribed initial coefficients divided by \(K\) tend to the corresponding zeros because \(\ell<L\).
Each of the \(m=n-\ell\) remaining independent coordinates has \(2\varepsilon K/h+O(1)\) choices even for arbitrary fixed residues.
This gives a positive leading constant for the box count, with no uniformity in those earlier choices required.

### The union over rational parameters

The first two coefficients \(a,c\) are coprime.
Clearing a rational factorization and removing contents gives primitive integral factors whose product is primitive by Gauss's lemma.
The residual rational scalar is therefore \(\pm1\), and positive leading coefficients force the plus sign.
Conjugate pairs on the circle give even degrees and identical leading and constant coefficients for each factor.
Every common divisor of \(u,v\) divides both \(uv=a\) and \(vG_1+uH_1=c\).
The two residues at step \(j\le\ell\) consequently cost only boundedly many choices by the coefficient bounds, even if a coefficient already follows from reciprocity or the degree.
The count in (1) includes every bad direction because \(uv\) already determines the numerator and \(GH\) then fixes \(V\).

Set \(i=(r-\ell)_+\), \(j=(s-\ell)_+\) and \(X=DBK\).
Summation first in \(v\) costs at most a constant times \(X^{j+1}\sum_{u\le X}u^{i-j-1}\).
For \(r\ge2\), \(i\le j\) and \(j+1=\max(1,m-r+1)\le m-1\).
For \(r=1\), \(i=0\) and \(j=m-1\), so the normalized tail is bounded by a fixed multiple of \(\sum_{u>Y}u^{-m}\), converging even for \(m=2\).
These bounds allow all \(c\le D\) at fixed \(L\) and introduce no extra factor for the number of numerators.

### Quadratic factors and uniformity

The trace recurrence gives monic \(T\) of degree \(n\), and the coefficient \(v_1=1\) gives \(J\) degree \(n-1\) with \(v_n\) entering only its constant term.
For \(u\ge2\) the primitive quadratic with \(|p|<2u\) is irreducible by its negative discriminant.
Since \(\gcd(p,u)=1\), monicity gives \(E\equiv p^n\bmod u\) coprime to \(u\) and the reduced denominator \(u^L\) for \(D_L(p/u)\).
Every root of \(P\) is an algebraic unit, so this latter trace excludes \(\beta^L=\alpha\).

The two conjugates of \(\beta\) have modulus one, giving \(h_{\rm abs}(\beta)=(\log u)/2\) from the primitive polynomial.
For a circle root \(\alpha\) the adjusted logarithmic form exponentiates to \(\beta^L/\alpha\ne1\).
At most three arguments remain in a field of degree at most \(4d\), and the principal arguments permit \(|2j|\le L+2\).
Removing zero logarithms and combining equal arguments leaves a nonzero integer vector whose primitive height in the bound is \(O(\log(2L))\).
Among the logarithm arguments only the modified height of \(\beta\) can grow, and it is \(O(\log u)\) uniformly for \(u\ge2\).
The chord inequality on \([-\pi,\pi]\) and the fixed positive distances for off-circle roots thus give
\[
 |E|\ge u^{n-C_P\log(2L)}
\]
after increasing the constant to absorb fixed factors.
This proves (3) for all traces simultaneously since \(n=dL\).

For each fixed trace and \(c\), multiplying the trace equation by \(u^n\) gives the necessary divisibility without fixing \(a\).
In the progression for \(v_n\) the admissible indices are empty or one class modulo \(|E|/\gcd(|E|,ch)\).
Thus the upper density is at most \(ch/|E|\) with an error of at most one choice per progression.
For fixed \(Y\) the errors vanish in proportion as \(K\to\infty\).
Summing over \(c,p,u\) uses \(\sum_{c\le D}c\le D^2\), fewer than \(4u\) numerators and \(\sum_{u\ge2}u^{1-3n/4}=O(2^{-3n/4})\) by integral comparison.
The restriction \(hD^2\le2^{n/2}\) gives (4) independently of \(Y\).
Sending \(Y\) to infinity after taking the upper limit in \(K\) removes (2).
The bound below one gives a common \(V\) for every sufficiently large integer \(K\), with the threshold allowed to depend on the prescriptions.

### Equivalence and source coverage

Substitution preserves the total measure since the \(L\) roots over each original root contribute its original factor in the product.
The interval \([1/(KB),1/(KA)]\) has ratio \(B/A\), so the slit estimate forces \(\mu\to0\) for unbounded ratios.
Conversely, if the full infimum is one, the irreducible reduction gives arbitrarily small positive logarithmic measures with simple circle roots before padding.
The resulting \(P_1\) has no root at \(-1\) by irreducibility of its positive-measure factors, hence has even degree by reciprocity.
As \(\mu\) tends to zero, \(\coth^2(\mu/2)\) tends to infinity, allowing every prescribed ratio threshold.
The upper endpoint tends to zero as \(K\) grows, consistently with the scale comparison in version 9 when \(B/A\ge2\).
The construction leaves open the existence of the initial small measures.

I checked the selected decisions and independent findings for versions 2 and 9 at the uses below.
I found adequate source evidence in the recorded inspections of Deninger, Section 1, Smyth, equations (1)–(5), Hungerford, Lemma III.6.11, and Wüstholz, Section 5, pp. 5–6.
I accept the stated Baker–Wüstholz theorem at that scope.
I did not re-audit the original publications or the theorem's original proof, recursively review all earlier project proofs, verify draft history or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0980_v10.md#statement) | All stated targets, ratios, multiples of twelve, prescriptions and scales, both simultaneous conclusions and both implications for the infimum. |
| [Finding](#finding) | [Real interval](../../claims/Yin_C_G0980_v10.md#box) | Both circle-root cases, simplicity, trace exclusions, compactness and the entire coefficient box. |
| [Finding](#finding) | [Factor count](../../claims/Yin_C_G0980_v10.md#count) | Primitivity, all positive degree splits, the prescribed coefficients, (1) and the tail (2). |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G0980_v10.md#quadratic) | Trace representation, uniform power estimate (3), congruences, density (4) and order of limits. |
| [Finding](#finding) | [Endpoint ratio](../../claims/Yin_C_G0980_v9.md#interval) | Real reciprocal pencil, parameter conventions and optimal ratio. |
| [Finding](#finding) | [Slit estimate](../../claims/Yin_C_G0980_v9.md#slit) | Upper bound after substitution and inversion. |
| [Finding](#finding) | [Real direction](../../claims/Yin_C_G0980_v9.md#direction) | Formula (5) for targets without circle roots. |
| [Finding](#finding) | [Interior intervals](../../claims/Yin_C_G0980_v9.md#rational) | Both constructions, interior target values and angular derivative. |
| [Finding](#finding) | [Endpoint scale](../../claims/Yin_C_G0980_v9.md#scale) | Comparison for integral pairs with ratio at least two. |
| [Finding](#finding) | [Prescribed factors](../../claims/Yin_C_G0980_v2.md#rational) | Stability and strict degree bounds in (9) for simple nonempty circle sets. |
| [Finding](#finding) | [Small measures](../../claims/Yin_C_G0980_v2.md#gap) | Irreducible reduction through the unpadded reciprocal target. |
| [Finding](#finding) | [Root product](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with circle roots and multiplicities. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | Primitive products over the integers. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height of a primitive nonmonic quadratic root. |
| [Finding](#finding) | [Baker–Wüstholz](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero complex form with variable algebraic height, bounded degree and integral coefficients. |
| [Finding](#finding) | [Interval decision](../../claims/Yin_C_G0980_v9.md#decision-interval) | Selected interval proof and scale comparison. |
| [Finding](#finding) | [Interval review](Yin_R_G2690_v1.md#finding) | Independent coverage of the selected ratio and scale arguments. |
| [Finding](#finding) | [Summand decision](../../claims/Yin_C_G0980_v2.md#decision-minimum) | Selected stable factors and small-measure reduction. |
| [Finding](#finding) | [Summand review](Yin_R_G2683_v1.md#finding) | Independent coverage of the prescribed factors and reduction. |
| [Finding](#finding) | [Full contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted class of integral polynomials and meaning of infimum one. |
| [Finding](#finding) | [Stable construction](../../strategies/Yin_S_G0058.md#stable) | Context of the construction only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named continuation only. |
