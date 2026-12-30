---
author: Yin
---

# Independent review of strict Mahler contraction under Szegő composition

## Finding

I found no gap in the equality classification, the two lower bounds for the loss or the stated record consequences of [C999 v6](../../claims/Yin_C_G0999_v6.md#statement).
I reviewed the entire working file for Sheng Yin at 2026-12-30T10:31 UTC, with SHA-256 `A76A591DF5E551A42F9E9DCB1F08E951AB1CC1831950046A237FDB5243D8CD8E`.
I was a separate agent in a fresh context and took no part in developing the proof.
I formed my initial findings from the candidate and the mathematical passages of its fixed inputs before consulting their decisions, source inspections or earlier review findings.
I then checked the source interfaces and compared the coverage of (10) in R2851 with my own check.
This finding concerns the intermediate claim alone.

### Normalization and the non-strict estimate

The homogeneous component of degree \(j\) in the polarization is \(\beta_j e_j\).
On the diagonal it gives \([X^j]K\) times the \(j\)-th power of the argument, and on the slots \(a_iX\) it gives \(\beta_j [X^j]R\) times \(X^j\).
A zero slot contributes a constant factor to \(R\), leaving the binomial normalization at \(N\).
The root formula gives \(m(1+aX)=\log^+|a|\) also for \(a=0\), and every composition here has constant one.

I checked the direct proof of C999 v2, (10), for complex coefficients and degrees at most \(N\).
For \(|z|<1\) the set \(|zt-1|\ge |t|\) is a closed disk containing zero and every reciprocal difference \(1/(z-\gamma)\) for \(|\gamma|\ge1\).
It excludes \(1/(z-u)\) for \(|u|<1\) and \(z\ne u\), while at \(z=u\) the new diagonal equals the old value.
Convexity, with the missing terms set to zero, therefore preserves nonvanishing through the last slot, including constant diagonals.
For inputs normalized to constant one this gives measure zero for unit parameters, and the affine averaging checked below charges precisely the positive logarithms of the parameter moduli.
Restoring both constant factors adds their log moduli on both sides of (10).
Thus \(m(K)=0\) gives (1) independently of the strictness argument.

### Boundary specialization

Equal partial derivatives on the diagonal give (3), whose terms of degree \(m\) cancel.
At a putative interior zero the reciprocal differences now lie on the boundary of the same disk.
Their mean is strictly interior as soon as two are distinct, even with repeated roots.
Writing \(q_j=[z^j]Q\) and \(r_j=[z^j]Q_u\), I obtain
\[
 m\overline{r_{m-1-j}}
 =\eta\big((j+1)q_{j+1}+\bar u(m-j)q_j\big)
 =m\bar u\eta r_j .
\]
Thus \(r_0\ne0\) forces degree \(m-1\), and reflection excludes exterior zeros.

If \(Q_u=c(z-v)^{m-1}\), evaluation at \(u\) gives \(u\ne v\).
The operator in (3) sends \((z-v)^m\) to \((u-v)(z-v)^{m-1}\) and has kernel spanned by \((z-u)^m\), by expansion about \(u\).
Both coefficients of the resulting two powers are nonzero and their sum is the nonzero leading coefficient of \(Q\).
Consequently \(t=(z-v)/(z-u)\) takes all \(m\) distinct solutions of \(t^m=-C(u-v)/c\) at finite roots, since \(t=1\) is excluded.
On the circle \(t=(v/u)\bar t\) confines these values to a line meeting their common circle in at most two points.
This rules out collapse for \(m\ge3\).

For each fixed list \(c_j\), every excluded evaluation is a polynomial in \(X\) of degree at most \(N\) with constant one, including when several slots coincide.
Off the finite union of these zero sets the induction ends with two distinct circle roots.
For \(N=2\) the original quadratic already has this property.
The normalized factors give (5), since \(B/A\) is their parameter mean and \(C/A\) their product.
In particular \(D=AC-B^2\) is a nonzero polynomial of degree at most \(2(N-2)\), since each coefficient uses at most \(N-2\) fixed slots.
The quadratic discriminant is \(-4D\), and (1) with two zero slots gives \(m(A)=0\), including constant \(A\).

### Loss for any selected pair

For \(|a|>1>|b|\), the mixed terms cancel by \(\bar A B=\bar B C\), giving \(|U|^2-|V|^2=|D|(1-|b|^2)>0\) at the regular points.
This includes \(b=0\) and allows \(V=0\).
With \(v=1/a\) and \(\omega=-V/U\), clearing the disk substitution in \(V+Uw'\) gives
\[
 U\big((v-\omega)+(1-\bar v\omega)Z\big).
\]
The squared modulus of the linear coefficient inside the parentheses exceeds that of the constant by \((1-|v|^2)(1-|\omega|^2)\).
The denominator has measure zero, so the boundary mean is \(\log|U|+\log|1-\bar v\omega|\).
Since \(U+Va=aU(v-\omega)\), the positive Green function in (6) is subtracted.
At \(v=\omega\) the cleared numerator is a nonzero multiple of \(Z\), and the original value vanishes only at finitely many \(X\) by its constant term one.

The inequality \(-\log(1-s)\ge s\) applied to the squared ratio supplies \(1/2\).
Bounding \(|1-\bar v\omega|^2\) by \(4\) and \(|U|^2\) by \(4|A|^2\) gives the factor \(1/32\) with both radial factors in (7).
For fixed \(w'\) the slots \(c_j,1/w',b\) give measure zero.
The ratio \(|D|/|A|^2\) lies in \((0,1]\) almost everywhere and its logarithm has integral \(m(D)-2m(A)=m(D)\).
Its mean therefore dominates \(\exp m(D)>0\), which dominates \(|D(0)|=|\beta_2-\beta_1^2|\) even when that value vanishes.
For \(K=1+X^N\) with \(N\ge3\), \(D=X^{N-2}\prod c_j\) exhibits this distinction directly.

### Averaging and consequences

For an affine slice \(f\), clearing the disk substitution preserves the center value \(f(u)\) and adds a factor of measure zero.
Reversing to \(Zf(1/Z)\) at \(1/u\) costs exactly \(\log|u|\) for an exterior slot, including a constant slice.
A vanishing center permits the extended upper bound, and unit slots stay fixed.
At each stage compactness bounds the positive parts uniformly, and constant one bounds the integral in \(X\) of each negative part by the corresponding positive integral.
This gives absolute integrability on the product spaces in (6) and throughout the iteration.
The normalized modulus may be set to zero on the exceptional set in each fiber to give a bounded measurable integrand.
Its integral in \(X\) is positive for every fixed list, so averaging over all remaining slots preserves strictness and the common bound (2) for the chosen pair.
The argument applies separately to every such pair, with an empty averaging list allowed.

The absence of an opposite pair gives exactly the two radial alternatives, where the constant or the leading coefficient realizes the upper bound.
Coincident kernel parameters rotate the input.
For monic reciprocal \(R\) of positive measure the product of root moduli is one, forcing a pair on opposite sides.
Reality of \(N\xi\) leaves only \(\xi=\pm1\) in the coincident case, and both give monic kernels at even \(N\).
For an unpadded record an integral output of degree at most \(N\) cannot have positive measure below the minimum through \(N\), so strict contraction forces measure zero.
Cyclotomic padding preserves the measure even with multiplicities, while the degree available to the output increases with nonconstant padding.
In the stated monic kernel class the output remains monic, so divisibility by the whole record would give a monic quotient of nonnegative measure, contradicting strict contraction.
For general circle kernels and monic padded input the leading coefficient of the output has modulus one, which suffices for the same exclusion.
The padded argument supplies neither a zero-measure conclusion from the original degree minimum nor a uniform positive gap for Lehmer's problem.

### Source scope

I found the source identifications adequate for the uses checked.
I used the retained inspections of Den09 v1, §1, and Smy08 for the total measure including the leading coefficient, and Hay59, TIFR electronic edition, Part I §1.2, printed pages 1–4, for centered Jensen with boundary zeros.
The cleared functions are polynomials, and the uses of the centered formula have nonzero center value after the exceptional cases described above.
Pri08, printed pages 255–256, (1.1) and Theorem 1.1, matches the unsigned complex multiplier and the attributed inequality at statement level.
I checked the local proof of the required inequality and used no additional pending claim.
I did not reinspect the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v6 question](../../claims/Yin_C_G0999_v6.md#origin) | I checked the scope of the proposed strict mean inequality. |
| [Finding](#finding) | [C999 v6 statement](../../claims/Yin_C_G0999_v6.md#statement) | I checked the quantifiers, equality alternatives, bounds and record consequences. |
| [Finding](#finding) | [C999 v6 polarization](../../claims/Yin_C_G0999_v6.md#polarization) | I checked homogeneity, reflection, degree and preservation of two distinct roots. |
| [Finding](#finding) | [C999 v6 quadratic](../../claims/Yin_C_G0999_v6.md#quadratic) | I checked the exceptional sets, discriminant, reversed affine mean and both inequalities in (7). |
| [Finding](#finding) | [C999 v6 averaging](../../claims/Yin_C_G0999_v6.md#averaging) | I checked the parameter costs, integrability, strictness, equality and padding. |
| [Finding](#finding) | [C999 v2 convention](../../claims/Yin_C_G0999_v2.md#statement) | I compared the coefficient formula and measure convention used in (10). |
| [Finding](#finding) | [C999 v2 composition](../../claims/Yin_C_G0999_v2.md#composition) | I checked the direct proof of (10) with nonzero constants and the boundary averaging procedure. |
| [Finding](#finding) | [C917 v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | I checked (2) and the monic real reciprocal kernel definition at even degree. |
| [Finding](#finding) | [C917 v203 polarization](../../claims/Yin_C_G0917_v203.md#polarization) | I checked the elementary symmetric formula and its diagonal substitution. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the minimum in (9) including same-degree integer competitors. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability normalization, the root formula and logarithmic singularities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered corollary (1.2), its sign and the center condition. |
| [Finding](#finding) | [Pri08 composition](../literature/Pri08/readme.md#composition) | I checked the recorded complex degree convention, multiplier and statement of Theorem 1.1. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I compared the normalization used by C999 v2, including constants. |
| [Finding](#finding) | [L461 v1](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | I compared the retained unsigned multiplier statement before its signed conversion. |
| [Finding](#finding) | [R2851 v1](Yin_R_G2851_v1.md#finding) | I compared its coverage of C999 v2, (10), after my own proof check. |
