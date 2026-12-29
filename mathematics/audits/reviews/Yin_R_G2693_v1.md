---
author: Yin
---

# Independent review of splitting the fixed roots of a circle pencil

<a id="finding"></a>
## Uniform splitting and simultaneous irreducibility

At 2026-12-29T15:49 UTC I completed the mathematical check for Sheng Yin of all four sections of [version 12](../../claims/Yin_C_G0980_v12.md#statement).
The file before assessment had SHA-256 `68B6CD3A6FB96794D69617F3DE34C5415F7356E96ECBDC203AB17C39D1F2DE22`.
I worked as an isolated Codex agent with no role in developing the proof.
I reported my initial findings from the candidate and the necessary mathematical inputs before consulting prior assessments, reviews and contextual comparisons.
I received no proof discussion or author defense.
I find the approximation, the unattained supremum and the extension of both simultaneous assertions valid with the stated quantifiers.

### A single perturbation for all parameters

Since \(\mu>0\), \(X-2>0\), so \(t\delta\) always has the chosen sign on \(I\).
At an interior collision \(t_0\) the leading term of \((x-c)H_{t_0}(x)\) at \(c\) is \(H'_{t_0}(c)(x-c)^2\).
The affine function \(H_t(c)\) has at most one zero unless it vanishes throughout \(I\), when continuity and simplicity make the derivative sign constant.
Thus one sign of \(\delta\) suffices even for a persistent collision.
At each collision choose two nearby points straddling \(c\) inside \((-2,2)\) and disjoint neighborhoods of the other roots.
The signs at the two points persist locally in \(t\) for all sufficiently small magnitudes of \(\delta\).
The opposite sign at \(c\) then yields two distinct roots, and the other roots persist in their own neighborhoods.
This exhausts the degree, so every root is simple.
Away from collisions all the unperturbed roots are already simple and interior.

For \(c=2\) the interior sign is opposite to that of \(H_t(2)\), and for \(c=-2\) it agrees with that of \(H_t(-2)\).
Neither endpoint value can vanish, so in each case the sign test moves exactly one root inside while preserving the previous roots.
In all cases a finite subcover of \(I\) gives a positive common bound on the magnitude for the chosen sign.
The argument includes collisions at either end of the parameter interval.

### Reconstructing the pencil

The normalized disk factor in version 2 has leading coefficient \(g\) with \(g+g^{-1}=-\sigma X\).
Its stable transform gives (5) of version 9 with the full circle factor \(C\).
Dividing out \(C\) leaves degree \(2d>0\), constant term one and two distinct scalar targets for each \(t\in I\), the roots of \(1-(X-t)u+u^2=0\).
The angular derivative for \(u=\sigma B^\sharp/B\) is a sum of \(d\) strictly positive terms, including any repetitions or zeros at the origin.
This proves simplicity for the quotient for arbitrary real \(P\).
The trace recurrence pairs the reflected coefficients and makes the trace polynomial monic of degree \(d\), with direction of degree at most \(d-1\).
The identity \(z+z^{-1}\mp2=(z\mp1)^2/z\) excludes both real circle roots from this simple quotient.

For odd \(N\) reciprocity forces a factor \(z+1\), and removing one such factor leaves the rest of \(C\) monic reciprocal of even degree.
Its trace roots in \([-2,2]\) count real circle roots in pairs and nonreal conjugate pairs once each, with multiplicities.
Each insertion increases the degree by one and preserves the strict degree bound on the direction.
It preserves the required member at \(t=0\) after multiplication by the new factor.
For traces \(c_1,\ldots,c_k\) the final error in the trace direction is \(\sum_{i=1}^k\delta_i\prod_{j>i}(x-c_j)\).
The multipliers are fixed, so the perturbations can be made successively small under any prescribed total tolerance, including when traces repeat.
An empty list requires no change.
Undoing the substitution is linear on the coefficients, preserves zero end coefficients of the direction and gives distinct nonreal pairs disjoint from the reserved root.

Simple circle roots persist by inverse conjugation and local uniqueness, uniformly on the compact interval.
The two test directions in version 12 avoid every nonzero root of \(P\) except the forced odd-degree root at \(-1\), where the odd test direction has a simple zero.
Thus in odd degree the extra condition \(V'(-1)=0\) also defines a proper subspace.
Avoiding the finite union leaves an open dense set, and the rational basis permits rational approximation there even for irrational \(P\).
This includes degrees two and three.
Clearing denominators with the inverse rescaling of rational endpoints preserves the ratio.
Taking these endpoints to \(X-2,X+2\) from inside gives the upper bound of version 9 as a supremum.
At equality the quotient \(S/J\) of version 9 has modulus at most one and value one at zero, fixing \(hV=V_0\) and \(s/h=X\).
The endpoint quotients are therefore the two squares of \(B\pm B^\sharp\), whose square roots have degree \(d>0\).
Neither endpoint can satisfy simplicity.

### The simultaneous assertions

Now use \(2d\) for the full degree of the integral target as in version 10.
For each \(1<R<\coth^2(\mu/2)\) one can first take a closed interior interval \([a,b]\) with rational endpoints and \(b/a>R\).
The construction gives simplicity for \(xP+W\) throughout \([A,B]=[1/b,1/a]\) before the choice of \(L\).
For each fixed multiple \(L\) of twelve the nonzero simple roots lift to simple roots under \(z\mapsto z^L\).
Each point of integral circle trace maps to one, excluded by even degree and simplicity.
Compactness preserves these exclusions and simplicity under the perturbations of version 10.
With \(n=dL\), the prescriptions through \(\ell<L\) divided by \(K\) tend to the required zeros.
Each remaining residue class gives \(2\varepsilon K/h+O(1)\) choices at fixed earlier parameters.

The first coefficients \(a',c\) for a reduced parameter \(a'/c\) imply primitivity and force coprime leading coefficients \(u,v\) in any integral factorization.
Conjugate pairs give reciprocal factors of even degrees \(2r,2s\), with \(r\le s\).
Since \(\ell<L\), the low coefficients through \(\ell\) remain \(cv_j\) regardless of the multiplicities in \(P\).
At each step the coprime leading coefficients therefore fix the next two coefficients modulo \(u,v\) from the earlier ones, leaving boundedly many choices by the circle root bounds.
With \(m=n-\ell\ge2\), summing first over \(v\) costs \(O(K^{\max(1,m-r+1)}\log(2K))=o(K^m)\) for \(r\ge2\).
For \(r=1\) the normalized tail is bounded by a fixed multiple of \(\sum_{u>Y}u^{-m}\).

For a reduced trace \(p/u=\beta+\beta^{-1}\) with \(u\ge2\), the denominator \(u^L\) of \(\beta^L+\beta^{-L}\) excludes equality of \(\beta^L\) with any root \(\alpha\) of the integral target, since every such root is an algebraic unit.
The nonzero logarithmic form for a circle root has at most three arguments in a field of degree at most \(4d\), after removing zero logarithms and combining equal arguments, including the cases \(\alpha=\pm1\).
Its coefficient height is \(O(\log(2L))\) and only the height of \(\beta\) varies, with absolute logarithmic height \((\log u)/2\).
The chord estimate and multiplication over all \(2d\) roots with multiplicity give \(|E|\ge u^{n-C_P\log(2L)}\ge u^{3n/4}\) for all sufficiently large \(L\), uniformly in \(p,u\).
Since \(E\) is coprime to \(u\), the progression in \(v_n\) costs at most \(ch/|E|\) in limiting proportion for each fixed trace and \(c\).
The sum for \(u\le Y\) and \(c\le D\) is \(O(2^{-n/4})\) under \(hD^2\le2^{n/2}\), independently of \(Y\).
Taking the upper limit in \(K\) first and then sending \(Y\) to infinity gives a proportion below one for large \(L\).
Thus for every sufficiently large \(K\) one direction gives simple circle roots for all real \(q\in[KA,KB]\) and simultaneous irreducibility for all rational \(q\) there of denominator at most \(D\).
The threshold for \(K\) may depend on all preceding choices.

The equivalence in version 10 survives the enlargement of the target class.
Substitution preserves total measure and inversion preserves the ratio, so the slit bound still forces arbitrarily small positive measures for unbounded ratios.
The converse already uses the unpadded reciprocal targets in version 2, which have even degree and simple circle roots.
The construction supplies no such sequence unconditionally.

### Source evidence and limits

I checked the selected decisions and independent findings for versions 2, 9 and 10 at the interfaces below.
I accept the recorded source evidence for Deninger, Section 1, on total measure, Hungerford, Lemma III.6.11, on primitive products over the integers, Smyth, (1)–(5), on absolute height, and Wüstholz, Section 5, pp. 5–6, on the complex logarithmic form.
The height conversion uses the primitive nonmonic quadratic and includes its leading coefficient.
I found no unresolved source issue affecting these uses.
I did not re-audit the original publications or the original proof of the Baker–Wüstholz theorem, review unrelated earlier claims or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0980_v12.md#statement) | All real monic reciprocal targets of positive logarithmic measure, every compact interior interval of positive length, arbitrary multiplicities, rational directions, common factors and unattained supremum. |
| [Finding](#finding) | [Insertion](../../claims/Yin_C_G0980_v12.md#insertion) | Uniform small perturbation at isolated or persistent collisions, noncollisions and both trace endpoints. |
| [Finding](#finding) | [Return to the circle](../../claims/Yin_C_G0980_v12.md#approximation) | Quotient, repeated traces, both parities, coefficient control, rational approximation, rescaling and exclusion of equality. |
| [Finding](#finding) | [Simultaneous extension](../../claims/Yin_C_G0980_v12.md#simultaneous) | All prescriptions and both conclusions of version 10 for integral targets of even degree with arbitrary circle multiplicities. |
| [Finding](#finding) | [Ratio](../../claims/Yin_C_G0980_v9.md#interval) | Parameter conventions and maximum with multiplicities. |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0980_v9.md#slit) | Upper bound and uniqueness of the normalized direction at equality. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0980_v9.md#direction) | Formula (5), the circle factor, the normalized interval and its endpoint squares. |
| [Finding](#finding) | [Interior roots](../../claims/Yin_C_G0980_v9.md#rational) | Positive angular derivative for the quotient, reciprocal perturbations, compactness and rescaling. |
| [Finding](#finding) | [Simultaneous theorem](../../claims/Yin_C_G0980_v10.md#statement) | Original quantifiers, simultaneous assertions and equivalence for unbounded ratios. |
| [Finding](#finding) | [Coefficient box](../../claims/Yin_C_G0980_v10.md#box) | Replacement of the initial direction, inversion, lifting, integral trace exclusions and fixed prescriptions. |
| [Finding](#finding) | [Factor count](../../claims/Yin_C_G0980_v10.md#count) | Primitivity, coefficient congruences, all splits and the quadratic tail. |
| [Finding](#finding) | [Quadratics](../../claims/Yin_C_G0980_v10.md#quadratic) | Trace recurrence, uniform power estimate with repetitions, divisibility, density and order of limits. |
| [Finding](#finding) | [Stable transform](../../claims/Yin_C_G0980_v2.md#bound) | Formula (2) for the normalized disk factor. |
| [Finding](#finding) | [Summand](../../claims/Yin_C_G0980_v2.md#equality) | Reversal and sign in (4) with the full circle factor. |
| [Finding](#finding) | [Small measures](../../claims/Yin_C_G0980_v2.md#gap) | Unpadded irreducible reduction used by the equivalence in version 10. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure, root product and multiplicities. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Primitive products after clearing denominators. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of a quadratic number with primitive leading coefficient \(u\). |
| [Finding](#finding) | [Wüstholz](../literature/Wus02/Yin_U001.md#logarithmic-form) | Nonzero complex form with integral coefficients, bounded field degree and one variable height. |
| [Finding](#finding) | [Summand decision](../../claims/Yin_C_G0980_v2.md#decision-minimum) | Selected construction and reduction. |
| [Finding](#finding) | [Summand review](Yin_R_G2683_v1.md#finding) | Independent coverage of the stable transform, circle multiplicities and reduction. |
| [Finding](#finding) | [Interval decision](../../claims/Yin_C_G0980_v9.md#decision-interval) | Selected optimal ratio and direction. |
| [Finding](#finding) | [Interval review](Yin_R_G2690_v1.md#finding) | Independent coverage of the map, direction and persistence. |
| [Finding](#finding) | [Simultaneous decision](../../claims/Yin_C_G0980_v10.md#decision-simultaneous) | Selected two assertions and equivalence. |
| [Finding](#finding) | [Simultaneous review](Yin_R_G2691_v1.md#finding) | Independent coverage at the original multiplicity restriction. |
| [Finding](#finding) | [Full contract](../../tasks/Yin_T_G0002_v1.md#contract) | Class of integral polynomials and meaning of the infimum in the equivalence. |
| [Finding](#finding) | [Stable construction](../../strategies/Yin_S_G0058.md#stable) | Context of the construction only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the individual continuation only. |
