---
author: Yin
---

# Review of the Boyd width spectrum on either side of an integer seed parameter

<a id="finding"></a>
## Every width survives simultaneous localization of the pole and its Taylor prefix

At 2026-12-11T08:52 an agent for Yin independently checked the full statement and argument of G0147 v162 and the interfaces it uses from the fixed v160.
The reviewer took no part in the development of the proof and received the two fixed texts and the review assignment without development discussion, author explanations or an earlier finding on v162.
For each prescribed width the proof works at every individual norm above its stated threshold, on both sides of the center and with arbitrarily long common prefixes.

By the fixed-norm spectrum, a width witnessed at any norm has an integral symmetric nonnegative Laurent density \(D\) with that Mahler measure and with positive integral mean \(S\).
In \(E_\epsilon\) the dilation by three separates the Fourier modes \(0,1,-1\) used by the prefactor.
Only the constant coefficient of \(D\) can contribute to degrees zero and one, giving \(2S\) and \(\epsilon S\), respectively.
The prefactor is \(|1+\epsilon z|^2\) on the circle and dilation preserves the logarithmic integral, including in the presence of finitely many zeros.
Thus \(M(E_\epsilon)=M(D)\) for either sign.

At every \(q\ge\max(1,S-1)\) the remaining mass \(b=2(q+1)-2S\) is a nonnegative integer.
The uniform probability on the \(2n\)-th roots has moments \(\mathbf1_{2n\mid j}\), while the continuous density \(E_\epsilon(z^n)\) has integral moments supported on multiples of \(n\).
The combined measure has the required conjugation symmetry, positive continuous mass and total mass \(2(q+1)\), including when \(b=0\).
The inverse construction consequently gives a derived quotient with positive numerator constant \(q\), a unique simple positive disk pole, and width \(M(E_\epsilon(z^n))=w\).
In that construction cancellation at one preserves the multiplicative measure of the defect, and the reduced \(Q\) has no circle zero.
For each such quotient the two-signed completions in v160 give actual minima of absolute constant \(q\) with cyclotomic matched first return.
The nonvanishing of \(A(x)\) there makes the displacements of the two completed seed radii from their own limit \(x\) have opposite signs.
These two approaches to each derived function are available separately on either specified side of the integer center.

The Herglotz transform of half the combined measure has constant \(q+1\), and the root-of-unity term contributes nothing at index \(n\).
The bound \(2(q+1)\) for every moment gives the claimed geometric tail starting at \(2n\).
In subtracting the two rational inverses the cross terms leave exactly \((1-z)^2(K_n-K_c)\) in the numerator.
Both denominators have constant one, giving the first discrepancy \(\epsilon S\) at degree \(n\) in \(F_n\) itself.

Put \(X=q+2,\ r_0=X^{-1}\), and \(g_n(z)=1-z-zK_n(z)\).
Compact convergence, together with the simple zero of \(1-Xz\) and uniqueness of the disk pole, gives \(r_n\to r_0\).
Derivative convergence holds on a fixed neighborhood of \(r_0\) by analyticity on a larger compact disk.
Since \(g_n(r_0)=-\epsilon S r_0^{n+1}+O_q(r_0^{2n+1})\), the real mean value theorem gives \(r_n-r_0\sim-\epsilon S r_0^{n+2}\).
Passing to reciprocals yields \(x_n-X\sim\epsilon S X^{-n}\), with \(q\) fixed before this limit.
Choosing \(n\) sufficiently large enforces the side, an arbitrary positive radius and an arbitrary finite prefix simultaneously.

The norm threshold may depend on the chosen representing density, hence on the width, and the prefix and radius may vary with \(q\).
Applying the construction separately at each sufficiently large member of any unbounded norm set realizes every original width under the prescribed restrictions.
Conversely every restricted witness is already in the defining set of widths.
The constant Herglotz germ at the center comes from density \(2(q+1)\), whose width is \(2(q+1)\).
The choice \(D=1\) supplies width one on either side, and a chosen polynomial \(P\ne0\) supplies \(M(P)^2\) through a density of mean \(\sum_j|[z^j]P|^2\).
Thus an arbitrary sequence of positive logarithmic Mahler measures tending to zero can use successively larger allowed norms meeting the corresponding individual thresholds and any prescribed proximity and prefix requirements.
The derived widths have the full-spectrum gap equivalence with Lehmer's problem, while each approximating actual matched return has measure one.
The source width formula was used at the statement and applicability depth recorded for the fixed dependencies.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Localized width spectrum](../../claims/Yin_C_G0147_v162.md#spectrum) | Full statement and quantifiers, each fixed norm above a width-dependent threshold, simultaneous side, punctured radius and prefix, and two levels of approximation. |
| [Finding](#finding) | [Width-preserving construction](../../claims/Yin_C_G0147_v162.md#construction) | Mean and first moment, cyclotomic factor, added torsion mass, inverse quotient, Taylor discrepancy, simple pole and signed first-order displacement. |
| [Finding](#finding) | [Center and near-one widths](../../claims/Yin_C_G0147_v162.md#near-one) | Width at the center, strict drop when applicable, polynomial-square realization, norm subsets, arbitrary rates and actual return measures. |
| [Finding](#finding) | [Width spectrum at fixed norm](../../claims/Yin_C_G0147_v160.md#spectrum) | Representation by nonzero symmetric nonnegative integral Laurent densities and fixed-norm mass condition. |
| [Finding](#finding) | [Measure parametrization](../../claims/Yin_C_G0147_v160.md#parametrization) | Normalization for half the measure, fixed-point equation, simple positive disk pole, cancellation and exact width. |
| [Finding](#finding) | [Two-sided completions](../../claims/Yin_C_G0147_v160.md#completions) | Distinct actual minima of the prescribed norm, signed deviations about the derived pole parameter, cyclotomic matched returns and meromorphic convergence. |
| [Finding](#finding) | [Unrestricted gap equivalence](../../claims/Yin_C_G0147_v160.md#consequences) | Laurent shifts and polynomial squares give the two infimum inequalities for positive logarithmic measures and widths. |
| [Finding](#finding) | [Exact width of a derived quotient](../../ledger/Yin_L_G0462_v116.md#width) | Jensen normalization and invariance under common cyclotomic factors in the inversion formula. |
| [Finding](#finding) | [Boyd width formula](../literature/Boy78/Yin_U001.md#narrow-branches) | Width of a meromorphic limit of distinct associated functions with strict boundary modulus loss. |
