---
author: Yin
---

# Independent review of the reflected moments and the first occupied coefficient in C345 v958

## Finding

At `2026-12-26T12:40` UTC I completed an independent review for Sheng Yin of the entire [working candidate](../../claims/Yin_C_G0345_v958.md#statement), including all four argument sections, at SHA-256 `59871F098A24860A2C76DA4DEB8D182794679320BE808125D02B4D36566125A5`.
I was the separately assigned Codex reviewer in a fresh context and had no role in developing the proof.
I formed my initial findings from the candidate and the mathematical inputs before consulting the selected decisions, source inspection records and earlier reviews for the interfaces listed below.
I received no proof-development discussion or author defense.

**I found no mathematical gap in (1)–(6) or the joint height conclusions with the hypotheses of (2) carried through (3) and (4).**
Among (1)–(4), only (1) is asserted for general monic complex inputs, even \(P=X^d\), where \(q\) is a test index and there is no occupied positive depth.
The arithmetic conclusions concern minimal polynomials of nontorsion algebraic integer units as the total natural logarithmic measure tends to zero from above.
The gap implication assumes a fixed positive lower bound on the ratio of the first occupied depth to the degree.
This review makes no Task determination.

### Recovering one coefficient

Since \(|u_i|\le1\), the geometric series converge in the open disk, including for repeated, zero and unit-circle roots.
The positive real part of \(1+2U\) gives \(|1+U|^2-|U|^2>0\), so \(W\) is analytic, vanishes at zero and has modulus less than one throughout the disk.
For \(D=U-W=W^2/(1-W)\) the negative part of \(\Re D\) is bounded by \(2|W|^2\) when \(|W|\le1/2\) and by \(3/2\le6|W|^2\) otherwise.
Since \(D(0)=0\), the mean of \(\Re D\) vanishes on each circle, giving \(\int|\Re D|\,d\omega\le12\int |W|^2\,d\omega\) at that radius.
At frequency \(q>0\) the conjugate series contributes nothing, so the coefficient of \(\Re D\) is \(r^q(v_q-w'_q)/2\).
Integrating \(|W|^2\) by orthogonality and increasing the radius to one gives \(\sum_{j\ge1}|w'_j|^2\le1\).
With \(\xi^2=\sum_{1\le j<q}|w'_j|^2\), the terms of degree at least \(q\) in the squared norm at radius \(r\) contribute at most \(r^{2q}\), giving
\[
  |v_q-w'_q|\le24\bigl(\xi^2 r^{-q}+r^q\bigr),\qquad 0<r<1.
\]
Taking \(r^q=\xi\) proves (5) for \(0<\xi<1\).
For \(\xi=0\), including \(q=1\), sending \(r\) to zero gives equality of the coefficients.
For \(\xi=1\) their moduli are at most one.
No boundary integral of \(U\) is required.

### Signs and degree normalization in (6)

For each exterior occurrence,
\[
 |\beta|^2|1-z/\bar\beta|^2-|1-\beta z|^2
       =(|\beta|^2-1)(1-|z|^2).
\]
The poles are outside the closed disk, so the product has supremum and constant boundary modulus \(e^\mu\).
Removing \(f_0=1\) from the squared coefficient sum gives \(s^2=e^{2\mu}-1\), also for the empty product.
Expanding at zero gives
\[
 -zF'/F=\sum_{j\ge1}\sum_{|\beta_i|>1}(\beta_i^j-u_i^j)z^j=d(T-U).
\]
Hence \(F(1-W)T=FW-(zF'/d)(1-W)\), which verifies the positive derivative term on the right in (6).
In particular \(w'_1=t_1+f_1/d=v_1\).

For each truncation one may multiply just the input polynomial through the truncation degree, integrate squared moduli at radius \(r<1\) and let \(r\) increase to one.
Discarding higher output coefficients gives the asserted multiplier bound even when \(T\) exists only as a germ on a smaller disk.
Multiplication by \(W\) costs at most one and by \(1-W\) at most two.
Thus the terms involving \(1-F\) and \(zF'/d\) cost at most \(s\) and \(2Bs\) since \(j/d\le B\) through degree \(q\).
The multiplier \(F(1-W)\) has constant term one and norm at most \(2e\).
Thus the degree-\(q\) contribution of \(t_qz^q\) is exactly \(t_q\), and both \(\xi\) and \(|w'_q-t_q|\) are bounded by \(2e\|T\|_{<q}+(1+2B)s\).
Multiplying this bound by \(49\) and using \(s^2\le(e^2-1)\mu\) proves (1), including \(\mu=0\) and admissible \(q>d\).

### Moving powers and the first occupied depth

For a root \(\alpha\) of the minimal polynomial in (2), put \(\gamma=\alpha^q\) and \(n=[\mathbb Q(\gamma):\mathbb Q]\).
The power \(\gamma\) remains a nontorsion algebraic integer unit.
Each embedding of the smaller field has \(d/n\) extensions, so the height of \(\gamma\) is \(h=q\mu/d\le\mu\) and its total logarithmic measure is \(nh\).
Since reflection commutes with positive powers, \(v_q=n^{-1}\sum_{\xi\sim\gamma}\xi/\max(1,|\xi|)^2\), with one term per distinct conjugate even when reflected values coincide.

I checked (3) of v108 on this separable minimal polynomial.
For two points on the same side of the circle, removing the exterior moduli reduces the pair bound to \(|v-w|\le |1-\bar v w|\) in the disk, with equality in the original bound for a mixed pair.
For \(\rho=\exp(-1/n)\), the smoothing inequality follows from
\[
  |1-\rho^2 z|^2-\rho^2|1-z|^2=(1-\rho^2)(1-\rho^2|z|^2)\ge0
  \qquad (|z|\le1).
\]
Before reflection the ordered off-diagonal log distances sum to the log absolute discriminant, which is nonnegative.
Each exterior log modulus occurs \(2(n-1)\) times.
Including the diagonal and retaining the first term of the absolutely convergent logarithmic expansion gives
\[
 \rho^2 n^2 |v_q|^2
 \le 2(n-1)nh+n(n-1)\log(1/\rho)+n\log\frac1{1-\rho^2}.
\]
Thus \(|v_q|^2\ll h+\log(2n)/n\) with no smallness requirement on \(nh\).

I accept the established Dobrowolski bound used in v149 at the scope reported by Smy08, Section 4, for nonzero nontorsion algebraic integers of sufficiently large degree.
For large \(n\), \(nh\gg(\log\log n/\log n)^3\) implies \(nh\gg(\log(2n))^{-3}\).
The latter extends to bounded degrees by finiteness of integer coefficient vectors at bounded measure and positivity for nontorsion units.
For \(n<1/\mu\) this implies \(1/n\ll\mu\log^3(2/\mu)\).
For \(n\ge1/\mu\), monotonicity of \(\log(2x)/x\) for \(x\ge2\) gives \(\log(2n)/n\le\mu\log(2/\mu)\) for small \(\mu\).
Both ranges give \(|v_q|\ll E(\mu)\).
The survey's separate resultant assertion flagged in Smy08-U001 is unused.

Depth \(j\) counts down from \(X^d\), so \(q\) is the least positive index with \(a_q\ne0\).
The unit constant term \(a_d=\pm1\) ensures existence, and \(q=d\) would give \(X^d\pm1\), excluded by nontorsion.
The identity \(z^dP(1/z)=1+\sum_{j=1}^d a_jz^j\) needs no reciprocal symmetry.
Its negative logarithmic derivative times \(z\) equals \(dT\), yielding zero earlier moments and \(dt_q=-qa_q\).
Equation (1) at \(B=1\) now gives (2) since \(\sqrt\mu\ll E(\mu)\).
As \(|a_q|\ge1\), a sequence with \(q/d\ge\delta>0\) cannot have \(\mu\to0^+\).
For the opposite end one would apply (2) separately to \(X^dP(1/X)/a_d\), the minimal polynomial of the inverse unit with the same measure, using its own first occupied depth.
Indeed \(\sum_i\log|\beta_i|=0\) equates the sums of positive log moduli for the two polynomials, but their depths can differ without symmetry.

### Exact integral changes and arbitrary mixtures

The leading coefficient in (3) forces \(\lambda\in\mathbb Z\setminus\{0\}\) even if complex scalars are allowed.
The two integers \(\lambda a_q w_q\) and \(\lambda a_q\) differ, so \(1\le|\lambda|Lq|a_q|/d\).
This gives (3) uniformly for varying multipliers, scalar and \(L\).

For (4) reciprocity gives \(q\le g\), since the two-endpoint case is excluded.
The coefficient weights \(b_j=2\int\cosh((g-j)h)\,d\pi(h)\) satisfy \(b_0\ge2\) and \(b_q<b_0\) because the integrand inequality is strict for every \(h>0\).
The derivative of \(\cosh\) on \([-B_0,B_0]\) has modulus at most \(\sinh B_0\), so
\[
  0<1-b_q/b_0\le q H_0\sinh B_0=2B_0\sinh(B_0)q/d .
\]
Strictness needs only \(\pi((0,H_0])>0\), with no uniform lower bound on this mass or on the positive radii.
With \(w_j=b_j/b_0\) and \(\lambda=cb_0=\operatorname{lc}(cA_\pi)\), (3) proves (4) for every exact realization that exists.

Each radial factor contributes \(e^{(t+\lambda_i)/2}\) times the square root in the candidate.
The product of these exponentials cancels \(e^{-gt}\) because \(d=2g\) and \(\sum_i\lambda_i=0\).
The majorant holds simultaneously for both signs of every allowed radius, so integration against any such probability measure costs only the factor two.
For \(a=H_0+|\lambda_i|>0\), the linear factor \(1-e^{-a-i\phi_i}z\) is zero-free on the closed disk and has center value one.
The centered Jensen formula gives the corresponding mean \(a/2\) after including \(e^{a/2}\).
Summing yields \(dH_0/2+\sum_i|\lambda_i|/2=B_0+\mu\), so the factor two gives the upper bound \(\mu+B_0+\log2\).
The joint logarithm is integrable even at common zeros because it lies above \(\log|P|\) and below the continuous log majorant.
For the lower bound apply the same formula to \(z^d(cA_\pi)(1/z)\) with nonzero center value \(cb_0\).
Reversing the angle preserves Haar measure, and boundary zeros have integrable logarithms.
Thus the joint log mean for \(P,cA_\pi\) is at least \(\log|cb_0|\), which tends to infinity for fixed \(B_0\) along shrinking sequences of exact realizations.

The arithmetic scope matters.
For example \(P=X^2-2\cosh(s)X+1\) has roots \(e^{\pm s}\) and \(\mu=s\) for \(0<s\le\min(1,B_0)\).
Taking \(g=1\), \(\pi=\delta_s\) and \(c=1/(2\cosh s)\) gives \(cA_\pi=(X-1)^2\).
Here \(w_1=1/\cosh s\) satisfies the change condition with \(L=1\) for small \(s\), yet \(\lambda=1\).
This rules out extending (3) or (4) to the complex setting of (1) by reciprocity alone.
The proof also gives no obstruction when \(w_q=1\) or when coefficients may be corrected after multiplication.

I used the recorded source evidence for Smy08, arXiv:math/0701397v2, Sections 1–4, and Hay59, TIFR electronic edition, Part I, Section 1.2, printed pp. 1–4, centered formula (1.2).
The latter uses the real log modulus as clarified by the source unit.
I checked the statements and their applications at these interfaces without re-auditing the original external proofs.
The earlier findings below concern the inputs only.
The ellipse motivation supplies no premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v958 statement](../../claims/Yin_C_G0345_v958.md#statement) | All quantifiers, (1)–(4), unscaled mean, exact realization and divergence. |
| [Finding](#finding) | [Bounded transform](../../claims/Yin_C_G0345_v958.md#bounded) | Positivity, inverse coefficient (5), Fourier factor and both endpoint cases. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v958.md#comparison) | Product, degree normalization, signs in (6), both truncations and uniformity in (1). |
| [Finding](#finding) | [First occupied coefficient](../../claims/Yin_C_G0345_v958.md#first) | Leading depth, reversed series, moving exponent, gap and integer difference in (3). |
| [Finding](#finding) | [Mixtures](../../claims/Yin_C_G0345_v958.md#radii) | Common majorant, circle means, strict change, arbitrary probability measures and scalars. |
| [Finding](#finding) | [C345 v151 statement](../../claims/Yin_C_G0345_v151.md#statement) | Original unit setting and depth convention for comparison only. |
| [Finding](#finding) | [C345 v151 filter](../../claims/Yin_C_G0345_v151.md#filter) | Product normalization, squared coefficients and signed logarithmic derivative, rechecked for all exterior occurrences. |
| [Finding](#finding) | [C345 v149 statement](../../claims/Yin_C_G0345_v149.md#statement) | Formula (1) at the moving exponent through the original degree, with the full exterior excess removed. |
| [Finding](#finding) | [C345 v149 powers](../../claims/Yin_C_G0345_v149.md#powers) | Extension multiplicities, height, reflected mean and the two degree ranges. |
| [Finding](#finding) | [C345 v108 phases](../../claims/Yin_C_G0345_v108.md#phases) | Inequality (3) through its first Fourier term at the degree of the power. |
| [Finding](#finding) | [Hay59-U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula (1.2), log modulus, zero-free factors, reversed polynomial and boundary zeros. |
| [Finding](#finding) | [Smy08-U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Survey edition, inspected range and external proof limits of the degree estimate used by v149. |
| [Finding](#finding) | [Smy08 height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, absolute height, fixed-degree finiteness and positivity for nontorsion units. |
| [Finding](#finding) | [Smy08 Section 4](../literature/Smy08/Yin_U001.md#section-4-checked-mechanisms-and-external-theorems) | Large-degree Dobrowolski bound weakened at the actual degree of the power. |
| [Finding](#finding) | [Smy08 multiplicity issue](../literature/Smy08/Yin_U001.md#smy08-resultant-multiplicity) | Checked that the objection to the minimal-polynomial resultant does not enter the trace estimate. |
| [Finding](#finding) | [C345 v151 decision](../../claims/Yin_C_G0345_v151.md#decision-blaschke-prefix-gap-reviewed) | Selected filter and matching review only. |
| [Finding](#finding) | [C345 v149 decision](../../claims/Yin_C_G0345_v149.md#decision-moving-trace-central-width-reviewed) | Selected power estimate, reflected energy, degree input and review. |
| [Finding](#finding) | [C345 v108 decision](../../claims/Yin_C_G0345_v108.md#decision-cyclotomic-parent-exclusion-reviewed) | Selected argument and review for the reflected discriminant estimate. |
| [Finding](#finding) | [R562 v151](Yin_R_G0562_v151.md#blaschke-prefix-gap) | Compared the earlier finding and bindings on the filter identity and normalization. |
| [Finding](#finding) | [R562 v149](Yin_R_G0562_v149.md#moving-powers-central-width) | Compared the earlier finding and bindings on collisions, normalized means and the degree split. |
| [Finding](#finding) | [R562 v108](Yin_R_G0562_v108.md#cyclotomic-parent-exclusion) | Compared the earlier finding and bindings on reflection, smoothing, the diagonal and ordered pairs. |
