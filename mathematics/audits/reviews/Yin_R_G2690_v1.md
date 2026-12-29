---
author: Yin
---

# Independent review of unit-circle intervals in a reciprocal polynomial pencil

<a id="finding"></a>
## The optimal ratio and its arithmetic restrictions

At 2026-12-29T15:33 UTC I completed an independent review for Sheng Yin of [the ninth version](../../claims/Yin_C_G0980_v9.md#interval), including all seven sections and (1)–(7).
The file before assessment had SHA-256 `097D47475A7F279BA6963339C21B08E1E7439040A5B7805017405EEDC03831A4`.
I worked as an isolated Codex agent outside proof development.
I reported my initial findings from the candidate and the mathematical inputs before reading prior assessments, reviews or contextual comparisons.
I received no proof discussion or author defense.
I found the full argument valid over the stated domains.
The equivalence with unbounded ratios leaves the existence of such a sequence open.

### The disk estimate and equality

Every member in (1) is real and monic with constant term one, so conjugation pairs its roots with their inverses, including multiplicities.
Subtracting \(P\) gives the asserted symmetry of \(V\).
For each finite value off the segment the two inverse images have reciprocal moduli and avoid the circle, giving one simple inverse in the disk.
The simple pole at zero gives the regular inverse there in the coordinate at infinity.
Thus poles of \(-P/V\) cause no singularity in \(U\), and (1) excludes a common interior zero.
The inverse is unramified at the value zero, so the disk automorphism defining \(S\) preserves the full zero orders of \(P\).

The product of the interior root moduli is \(M(P)^{-1}\), which gives the normalization of \(J\).
Continuity of the finite product up to the boundary gives \(\min_{|z|=r}|J(z)|\to1\) as \(r\uparrow1\).
Applying the maximum principle to the holomorphic quotient on these disks gives \(|W|\le1\).
The constant term of \(W\) is \(\rho e^\mu\), and integrating the expanded square in (4) gives at most \(2-2\rho e^\mu\).
Since \(b/a=((1+\rho)/(1-\rho))^2\) is strictly increasing in \(\rho\), equality requires \(W(0)=1\) and hence \(W\equiv1\).
The resulting \(U\) determines the product \(hV\) by the meromorphic identity in the text, and \(h>0\) fixes the orientation.

In the construction from version 2, the normalized interior factor has leading coefficient \(g\) with \(g+g^{-1}=-\sigma X\).
The stable transform has degree less than \(d\), so \(B^\sharp(0)=0\), and the circle factor retains every circle multiplicity.
Adding the two summands gives (5) with the indicated sign.
For \(|z|<1\) we have \(|u(z)|<1\), so \(u\) avoids both scalar roots even when they coincide at an endpoint.
Reciprocity then excludes exterior zeros as well.
The interval is positive because \(X>2\), and its ratio is \((X+2)/(X-2)=\coth^2(\mu/2)\).

### Rational approximation and the unrestricted infimum

When the circle roots are simple and at least one exists, version 2 allows each rational \(\lambda>\cosh\mu\) with both factors stable and the required strict degree bounds.
The two summands of \(V=\sigma(A R_d B+B R_{N-d}A)\) are interchanged by reversal and \(V(1)=2\sigma A(1)B(1)\ne0\).
For real \(|\eta|\le1\), the difference \(|1-\eta u|^2-|\eta-u|^2=(1-\eta^2)(1-|u|^2)\) is nonnegative.
Since \(1-\eta u\ne0\) and \(|v|<1\), the strict estimate holds also at \(\eta=\pm1\).
The limit of the ratios \((\lambda+1)/(\lambda-1)\) gives (2).

When \(P\) has no circle roots, the angular derivative of the argument of \(u\) is a sum of strictly positive terms, with each zero at the origin contributing one.
The two distinct scalar targets in the interior thus give only simple roots.
Under a small reciprocal perturbation a simple root and its inverse conjugate must stay in the same neighborhood of uniqueness, hence coincide.
Compactness gives one perturbation tolerance on each closed interior interval.
One can first take rational endpoints arbitrarily close to the two extremes from within and then approximate the symmetric coefficient pairs by rationals.
Clearing denominators with the inverse change of parameter preserves both positivity and the ratio.

Failure of the full gap supplies irreducible factors with arbitrarily small positive logarithmic measure below \(\log 2\).
The cutoff forces unit leading and constant coefficients up to sign, and adjoining a distinct reciprocal partner at most doubles the measure in logarithmic units.
The reciprocal case has simple roots by separability, and distinct partners cannot share a circle root.
Thus the reduction in version 2 gives the needed integral targets, and the approximation can exceed any fixed ratio by first choosing \(\mu\) small enough.
Conversely (2) forces \(\mu\to0\) along any sequence with ratios tending to infinity.

### The absolute scale

For each fixed \(w\) the monic polynomial in \(z\) has all roots on the circle, so its log modulus has mean zero even with multiple zeros.
The negative part therefore has the same integral as the uniformly bounded positive part on each such slice, justifying the exchange of integrals.
Off the finite common zero set the polynomial in \(w\) has coefficients \(hV,P+sV,hV\).
For degree two the root product bounds the constant coefficient by the measure and each of the two terms in the middle coefficient by the same measure.
When \(V(z)=0\) the modulus on the circle is simply \(|P(z)|\).
The bounds for \(s/h\) and \(b/h\) give \(\max(|P|,|V|)\le8e^L\max(1,1/b)\) almost everywhere.

The signed selector \(j\mapsto(-j)_+\) is admissible for the unreduced integral pair \(V,P\) in the joint height estimate.
Each exterior root is nontorsion and cannot cancel by (1), and there is at least one since \(\mu>0\).
The primitive selection divides the monic \(P\) and is monic, so its logarithmic measure is exactly \(\mu\).
Consequently \(\log(1/\mu)\le C_1+C_2\log^+(1/b)\) for small positive \(\mu\) with absolute positive constants.
This forces \(b<1\) eventually and gives the asserted power bound uniformly in both polynomials.

### Field of definition and the sharp threshold

The normalized greatest common divisor is unchanged by a nonzero scalar on \(V_0\) and by extending \(K\) to \(\mathbb C\).
After removing \(C\), the direction evaluates to \(\sigma B(1)^2\ne0\) at one, even if \(C(1)=0\).
Thus the unique member vanishing there is \(A=T^2\) over \(K\).
The recursion for the square root with constant term one in (7) divides by two at each step.
It places \(Z\) in \(K(X)[z]\), so every distinct conjugate over \(K\) yields a distinct nonzero parameter \(4/(2-\sigma X')\).

The degree of \(D\) is less than \(2d\) and its roots are disjoint from those of \(A\) because \(B,B^\sharp\) are coprime.
If \(A+tD=F^2\) then \(A'D-AD'=F(2F'D-FD')\).
The unequal degrees of \(A,D\) make this polynomial nonzero, of degree at most \(4d-2\).
Distinct parameters yield coprime degree-\(d\) divisors, so at most three squares occur, including \(A\) itself.
This proves the relative degree bound, also for \(d=1\).

All roots of \(P\) are algebraic units, and conjugation preserves the exterior multiset, so its product is \(\pm M(P)\).
Any conjugate product has modulus bounded below by the product of all interior moduli and above by the exterior product in absolute value.
For \(M(P)^{-1}\le r\le M(P)\) one has \(r+r^{-1}\le X\), giving the bound for all conjugates of \(X\).
Taking the absolute norm of \(X-2\) in \(\mathbb Q(X)\) gives (6) by the tower law.
Since \(X-2\sim\mu^2\) and \(X+2\to4\), the logarithmic lower bound on the degree follows.

Over \(\mathbb Q\) the range \(2<X<3\) forces degree two, with two real embeddings.
Both values of \(Z(1)^2\) are strictly positive since \(Z(1)=2B(1)\ne0\).
The resulting sign test and the nonzero integer norm of \(X-2\) exclude \(\sigma=1\) and force \(-2<X'<2\) for \(\sigma=-1\).
The norm of \(2+X\) is the square of \(4P_o(1)/\operatorname{Norm}(Z(1))\), hence an integer square.
The four possible traces give the intervals \((0,4),(5,8),(10,12),(15,16)\) for that square.
The only admissible square is \(1\), giving trace one, product \(-5\) and the stated threshold.
The range \(X\ge3\) already satisfies (3).

In the example \(0<q<1\), \(q+q^{-1}=5\) and \((2+X)q=1\) give the displayed quartic and direction.
The reversed first factor and the second factor are zero-free on the closed disk by the bound on \(B^\sharp/B\).
Their original factors therefore have measures \(L\) and one, respectively.
For the integral direction \(-z(1+5z+z^2)\) the endpoints become \(1-4q\) and one.
The first is irrational, consistent with attainment for real endpoints and the separate supremum statement for rational endpoints.

### Inputs and scope of the source check

I checked the selected decisions and applicable independent findings for the two project inputs below.
I used the existing source inspections of Deninger, Section 1, and Hayman, Part I, Section 1.2, (1.2), for normalized arclength, the total root product and integrable boundary logarithms.
The centered formula applies to the monic pencil with constant term one and to the parameter quadratic where its constant term is nonzero.
The degree drop in the latter was treated directly.
I found no unresolved source issue affecting these uses.
I did not re-audit the original publications, recursively verify all earlier project proofs or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Endpoint ratio](../../claims/Yin_C_G0980_v9.md#interval) | All real monic reciprocal targets of degree at least two with positive logarithmic measure, every interval in (1), multiplicities, uniqueness, rational supremum and (3). |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0980_v9.md#slit) | Poles, zero orders, disk estimate, (4) for every interior radius and rigidity up to positive scaling. |
| [Finding](#finding) | [Maximizer](../../claims/Yin_C_G0980_v9.md#direction) | Construction (5), both endpoints and attainment allowing repeated circle roots. |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G0980_v9.md#rational) | Both circle-root cases under the simplicity hypothesis, integral scaling and both implications for arbitrarily large ratios. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0980_v9.md#scale) | Integral pairs with \(b\ge2a\), joint integrability, degree drop, negative orders and absolute exponent. |
| [Finding](#finding) | [Field](../../claims/Yin_C_G0980_v9.md#field) | Arbitrary number field of a projective direction, square count, conjugate bounds, (6), (7) and degree growth. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0980_v9.md#threshold) | Rational direction, signs, norms, possible traces and quartic equality with real endpoints. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability measure, leading coefficient and circle roots. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula and boundary zeros for the two circle averages. |
| [Finding](#finding) | [Stable transform](../../claims/Yin_C_G0980_v2.md#bound) | Formula (2) for the normalized disk factor and strict degree bound. |
| [Finding](#finding) | [Minimizing summand](../../claims/Yin_C_G0980_v2.md#equality) | Full circle factor, sign and summand (4) at positive logarithmic measure. |
| [Finding](#finding) | [Prescribed factors](../../claims/Yin_C_G0980_v2.md#rational) | Formula (9) with rational target and rational parameter above the minimum for a nonempty simple circle set. |
| [Finding](#finding) | [Irreducible reduction](../../claims/Yin_C_G0980_v2.md#gap) | Passage from unrestricted small positive measure to monic reciprocal integral targets with simple circle roots. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v290.md#partners) | Bound (3) for all nonzero integral pairs with the negative-order selector, including common circle factors. |
| [Finding](#finding) | [Summand decision](../../claims/Yin_C_G0980_v2.md#decision-minimum) | Selected proof and evidence for the stable transform, prescribed factors and reduction. |
| [Finding](#finding) | [Height decision](../../claims/Yin_C_G0147_v290.md#decision-selected-sumsets) | Selected proof and evidence for the absolute unrestricted estimate. |
| [Finding](#finding) | [Summand review](Yin_R_G2683_v1.md#finding) | Independent coverage of the construction, rational realization and reduction in version 2. |
| [Finding](#finding) | [Height review](Yin_R_G2519_v1.md#finding) | Independent coverage of the signed selection for the unrestricted quotient in version 290. |
| [Finding](#finding) | [Full contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integral polynomials and the meaning of infimum one in the equivalence. |
| [Finding](#finding) | [Stable construction](../../strategies/Yin_S_G0058.md#stable) | Origin of the stable polynomial comparison only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named continuation only. |
