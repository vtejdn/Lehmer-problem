---
author: Yin
---

# Independent review of the cofactor cost of a long initial gap

## Finding

I find no mathematical gap in (1), the three alternatives including (2), or the consequences and calibrations of C345 v960.
The bounds are uniform in the auxiliary degrees.
They give necessary conditions on a multiple or an approximant and supply no construction on arbitrary shrinking records.
This is an intermediate proof review with no Task verdict.

Sheng Yin is the human record author.
At 2026-12-26T12:54 UTC I completed this review as a separate Codex agent with no role in developing or repairing the proof.
I checked the entire working candidate, 391 lines and 19,132 bytes, at SHA-256 `C3BE62C1C9510820800224B6CCED0AE84859AFF7219BF67ADF60B37069232254`.
The scope ends with the mathematical text at that digest.

I received the fixed locator, digest, human requirements and scope in a fresh review assignment.
I used the candidate and the mathematical passages of its inputs for my initial findings, without proposer dialogue or defenses.
One excerpt of the comparison in C904 v190 extended into its initial open submission through line 102.
It disclosed the submission status and purpose, with no review conclusion or adopted decision.
I did not rely on that row.
I formed my findings before consulting the selected input decisions, the cited project reviews or the source inspection assessments.
I then compared those records with the precise uses below.

### Signed moments and height

The leading coefficient of \(T\) has modulus \(\prod_\gamma|\gamma|\).
Combining it with the roots \(1/\gamma\) gives the stated total measure, including \(m(1)=0\).
Thus the count above \(a-t/2\ge a/2\) costs at least \(a/2\) per occurrence, with the same \(a\) for every polynomial.
The logarithms of the boundary moduli are integrable even at shared zeros, since each singularity is logarithmic.
The pointwise maximum identity off these finitely many points gives \(H\ge m(A),m(B)\) and \(\|\log|A/B|\|_1\le2H\).
Only the identity from C147 v199 is used for complex coefficients.

Both \(A\) and \(B\) are units at zero, so the two formulations of prefix agreement coincide.
Applying \(-z\,d/dz\) to \(\log(FB/A)\) preserves the order bound \(g\).
For \(1\le j<g\), (3) therefore gives
\[
 S_j(X)-S_j(W)
 = S_j(\mathcal R(A)\setminus E_A)-S_j(\mathcal R(B)\setminus E_B).
\]
In particular the large denominator parameters belong on the positive side.

For \(|\gamma|>1\), on the circle one has \(|1-\gamma z|=|\gamma||1-z/\bar\gamma|\).
The reflected parameter keeps the argument and the difference of the logarithms is the constant \(\lambda(\gamma)\).
With the test function \(e^{-ijx}\), taking real parts gives the coefficient \(-\widetilde\gamma^j/(2j)\).
At modulus one the radial series converges in \(L^2\) by square summability and has the asserted limit away from the zero.
The calculation also gives zero mean for each reflected logarithm, verifying the integral normalization.
The single-factor argument from C917 v5 applies to each list separately, so unequal degrees and repeated circle roots cause no problem.
The reflected difference costs at most \(4jH\), and deleting \(E_A,E_B\) after reflection costs at most \(4H/a\).
Undoing the other reflections, including equality at \(\lambda=a/2\), costs at most \(2j e^{ja/2}(m(A)+m(B))\).
Consequently (4) holds with upper bound \((8j+4/a)H e^{ja/2}\).
No count of the low parameters enters this bound.

### Normalization and the two exceptions

Assume both exceptions fail.
For \(b\le a+t\) the choice \(\xi=\gamma_*\) includes equality at the upper endpoint.
For \(b>a+t\) a maximizing occurrence must belong to \(Q\) or \(E_B\), since \(P\) stops at \(a\) and \(W\) at \(a+t/2\).
In both cases \(0\le b-\eta\le t\).
The common scale puts both lists in the closed disk and rotates the target to \(e^{\eta-b}\).
Since \(1\le ut\le2\) and \((L-1)t<1/8\), the smallest target monomial gives \(1\ge Y\ge e^{-v(b-\eta)}\ge e^{-17/8}\).

For \(\lambda\le\eta-t/2\) the ratio to \(Y\) is at most \(\exp(-ut/2+(L-1)(b-\eta))\le e^{-3/8}\).
At positive angular distance \(x\le\pi\), the minimum distance from \(1\) to the ray is \(\sin x\) up to \(\pi/2\) and one thereafter, hence at least \(x/\pi\).
The geometric sum gives \(2\pi/(Lx)\le16\pi t/x\).
Exceeding \(e^{-1/4}Y\) forces \(x<16\pi e^{19/8}t<600t\), where \(e^{19/8}<(11/4)^2(16/13)^2\).
For \(L=1\) the arc already contains the circle.

In the first case any such member of \(W\) would satisfy the second exception.
In the second case the required \(\lambda>b-t/2>a+t/2\) excludes both \(W\) and \(P\) regardless of angle.
This proves both bounds in (7), with the lower count coming from a maximizer on \(X\).
The target itself need not attain the maximum.
The strict cutoff places equality in the small remainder.

### Squared averages and powers

Integrality gives \(g\le(K+1)v\), sufficient for (8).
If \(L>g\) then \(gt<1/8\), and if \(K<4s\) then \(gt\le(17/2)s\).
These cases include \(g=1\) and \(K=0\).
Otherwise \(L\le g\) and \(K\ge4s\).

Multiplication by \(e^{-j(b+i\phi)}\) gives (9) with bound \((8j+4/a)H e^{-j(b-a/2)}\).
For \(1\le j<L\) we have \(j<1/(8t)\), and adding back the at most \(2H/a\) terms of \(W\) bounds \(\left|\sum_X z_\gamma^j\right|\) by \(7H/t\).
The boundary square of \(A_L\) has constant term \(1/L\) and coefficients \((1-j/L)/L\) at both signs of \(j\) for \(1\le j<L\).
Its Poisson extension dominates the interior square by Cauchy–Schwarz for the probability kernel.
The two sets of nonconstant weights sum to \((L-1)/L\).
Thus (10) is bounded by
\[
 (D+2H/a)/L+7H/t\le8Dt+9H/t,
\]
also for \(L=1\).

For \(1\le n\le K\) the coefficients of \(p^n\) have total mass one on \([un,vn]\subset[1,g-1]\).
Dividing by \(Y^n\) leaves a decay exponent per power of at least
\[
 u(b-a/2)-v(b-\eta)
 =u(\eta-a/2)-(L-1)(b-\eta)\ge3/8.
\]
The left side of (11) is therefore at most \((17n+4)(H/t)e^{-3n/8}\).
Since \(n e^{-n/8}\le8/e\), the signed error is bounded by \(55(H/t)e^{-n/4}\).
The \(W\) sum costs at most \(2(H/t)e^{-n/4}\).
On \(X\setminus I\) keep two powers and use the cutoff for the rest.
For \(n\ge2\) this costs at most \(e^{19/4}(8Dt+9H/t)e^{-n/4}\), using \(Y^{-2}\le e^{17/4}\).
This verifies (12) with an absolute constant.

### Turán's window and the gap case

Use MV25, Appendix K, (K.1) and Theorem K.3, printed pp. 345 and 350, with \(N=M=s\).
The nodes \((p(z_\gamma)/Y)^r\) on \(I\) have maximum modulus one.
In decreasing modulus order every nonempty coefficient prefix has sum equal to its length.
Repetitions, including coincidences after powering, are allowed as confirmed on printed p. 351.
The lower bound is \(2(s/(8e(2s)))^s=2(16e)^{-s}\) at some \(s<l\le2s\).
Here \(r=\lfloor K/(2s)\rfloor\ge2\) and \(r\ge K/(4s)\), giving \(K/4<rl\le K\) and \(rl\ge4\).
Thus (12) applies at \(n=rl\) and gives the decay \(e^{-K/16}\) in (13).

Writing \(C\) for the absolute constant in (12), we obtain
\[
 K/16\le s\log(16e)+\log(C/2)+\log(Dt+H/t).
\]
For \(x=gt\) the last argument is at most \((D/g)(1+x)(1+H/t)\) since \(D/g\ge1\).
Using \(x\le(17/8)(K+1)\), the resulting \(34\log(1+x)\) is at most \(x/2+O(1)\).
The remaining constant is absorbed by \(s\ge1\), proving (2) by (7).

For (1) take \(A=B=1\) and retain the same short-range cases.
Both exceptions disappear, \(W\) is empty and every positive moment on \(X=\mathcal R(F)\) below \(g\) vanishes exactly.
For \(L\le g,\ K\ge4s\), the square sum is at most \(D/L\) and the sum over \(I\) in (12) is bounded by \(e^{19/4}(D/L)e^{-n/4}\).
Since \(D/L\le8Dt\), the same window and absorption give (1) with \(s\le N_P+J_Q\).
This identifies the source of \(\log(2D/g)\) in place of the global \(\log(2D)\) comparison in C904 v190.
The finite completion in C923 v1 concerns reversed monic products and guarantees a prescribed vanishing prefix with a degree cost.
Neither comparison is a premise of the estimates.

### Examples and cofactor cost

For \(w=2,2i\) the coefficient \(-(w^2+c)\) is nonzero for both \(c=8,64\), and the leading coefficient is \(w^2c\).
Thus \(D=4,\ g=2\).
At \(t=\log2\), \(u=2,\ L=1,\ K=0\).
For \(c=8\) the rotated target is \(1/\sqrt2\), giving \(1/2<e^{-1/4}Y\) since the two largest parameters give \(Y=1\).
For \(c=64\) we have \(b=3a\), so the choice \(8\) gives \(z_8=1,\ z_w=w/8\).
At \(t=1/32\) both inputs give \(L=4>g\) and \(gt=1/16\).

For \(Q=1-z^n,\ A=P,\ B=1\), the difference is exactly \(-z^nP\), so \(g=n,\ D=n+1\).
The inequality \(|1-wz|\ge1\) on the circle gives \(H=m(P)=\log2\).
At \(t=a\) we have \(N_P=1,\ J_Q=J_B=0\), \(\log(2D/g)\le\log3\) and \(\log(1+H/t)=\log2\).
Only the second exception holds and \(gt\) is unbounded, so that exception cannot be dropped.
Conversely, zeros of \(A\) all on or outside the circle give only parameters with \(\lambda\le0\), ruling out both exceptions.

Suppose \(0<a\le1,\ g\ge\delta D\).
With \(C_1\) the constant in (1), multiplication at \(t=a\) by \(a\) gives
\[
 \delta Da^2\le C_1\big(a\log(2/\delta)+2m(P)+2m(Q)\big).
\]
Since \(a\le m(P)\) and the two lists concatenate, this proves (14).
Before multiplying, if \(Da\to\infty\) and \(N_P(\theta,a)=o(Da)\) at a chosen maximizing parameter, then eventually
\[
 J_Q(a)\ge\delta Da/(2C_1),\qquad m(Q)\ge aJ_Q(a)/2.
\]
This is (15), even if the maximizing choice varies with the input.
For cyclotomic \(Q\), \(J_Q(t)=0\), so exponentiating (1) gives \(D\ge(g/2)\exp(gt/C_1-N_P)\) without a proportional gap assumption.
Returning to \(g\ge\delta D\), as \(m(P)\to0\) bounded \(m(Q)\) forces bounded \(Da^2\) by (14).
In this regime \(m(Q)\to0\) is equivalent to \(m(F)\to0\) and forces \(Da^2\to0\).
All three degree comparisons use \(D=\deg F\).

### Salem polynomials

Keep \(0<a\le1\) and \(g\ge\delta D\) for fixed \(0<\delta\le1\), with \(d\to\infty\).
The simple reciprocal pair \(e^{\pm a}\) and the unit conjugates give \(m(P)=a\) and \(N_P(0,t)=1\) throughout the allowed range.
The Salem number is nonzero, nontorsion and of degree \(d\ge2\).
Vou96, Corollary 2 in the author manuscript, gives \(a=d\,h(e^a)>2/\log^3(3d)\).
Thus \(Da\to\infty\) and (15) forces \(m(Q)\gg_\delta D/\log^6(3d)\to\infty\) since \(D\ge d\).

For rational agreement let \(m(Q)+H\le M\) and \(t=C_0(a^{-1}+\log(2D))/D\) with fixed \(C_0\ge1\).
Then \(t\ge1/D\) and
\[
 \frac ta \le C_0\left(\frac{\log^6(3d)}{4d}
              +\frac{\log^3(3d)\log(2d)}{2d}\right)=o(1),
\]
since \(\log(2D)/D\) decreases for \(D\ge2\).
This is uniform in \(D\ge d\).
Now \(J_Q+J_B\le2M/a\) and \(\log(1+H/t)\le\log(1+MD)\).
Including the implied constant in (2), its right side is at most \(C'_{\delta,M}(a^{-1}+\log(2D))\) independently of \(C_0\).
Choose \(\delta C_0>C'_{\delta,M}\) first and then take \(d\) large enough for \(t\le a\).
Since \(gt\ge\delta Dt\), a numerator exception follows.
The bound \(\lambda\le a\) on the numerator parameters leaves only the stated angular exception.

### Records, calibration and source scope

For C933 v35, (9), the constant two gives a ceiling and the bounds \(2\binom ji\) on coefficients at degree \(j\) give attainment at each degree bound.
Failure of the full gap therefore forces infinitely many strict decreases to zero.
Below \(\log2\), the minimizer has unit leading coefficient up to sign, and removing a zero root or selecting a proper positive-measure factor would contradict the strict decrease.
Its nonzero constant coefficient has modulus at most \(M(P)<2\).
Choose the monic sign and take any root, an algebraic integer other than zero or one.
Eventually \(M(P)<\theta_0\) for the real root \(\theta_0>1\) of \(x^3-x-1\), so Smy71, printed p. 169, applies.
Thus \(P=P^*\), with constant coefficient one and \(0<a\le m(P)\to0\).
The first 27,255 bytes of v35 match the digest in R1890, whose finding covers this reduction.
For \(D\asymp d,\ a\asymp1/d\), one has \(Da^2=O(a)\), compatible with (14).

For the family in C345 v142 with \(n=3^j,\ j\ge1\), the reduction modulo two is \(\Phi_{3^{j+1}}\).
The identity \(v_3(4^k-1)=1+v_3(k)\) gives Frobenius order \(2\cdot3^j=2n\), proving irreducibility.
The polynomial is reciprocal with first nonconstant index \(n-1\).
For a root of modulus \(e^u>1\) the quadratic in the cosine of its argument has positive leading coefficient since \(\tanh(nu)>\tanh u\), and its larger endpoint value is at cosine one.
The ratio \((1+4\cosh u)/\cosh(nu)\) decreases from five to zero because \(4\sinh u/(1+4\cosh u)<\tanh u<n\tanh(nu)\).
Consequently the positive exterior root gives the house, \(2\cosh(na)=1+4\cosh a\), and \(a\to0,\ na\to\operatorname{arcosh}(5/2)\).

The coefficient square sum \(11\) bounds \(m(P)\le\tfrac12\log11\).
The hypotheses of v108, (3)–(4), hold by monicity, irreducibility and constant term one.
The nonzero integer discriminant bounds the reflected energy by \(O(d\log(2d))\) here.
Against the triangular weight at a fixed small half-width \(h\), Cauchy–Schwarz up to \(d=2n\) gives normalized error \(O(\sqrt{\log(2d)/d})\).
Replacing reflected powers by phases costs \(O_h(\log(2d)/d)\) since the power error is at most \(2\ell m(P)\) at frequency \(\ell\) and the weights are \(O_h(\ell^{-2})\).
The remaining phase tail costs \(O_h(1/d)\), leaving the positive limiting mean \(h/(2\pi)\).
In an arc with \(\cos\phi>3/4\) there are therefore \(\gg n\) roots, each satisfying \(2\cosh(n|u|)>4\) by the real part of the root equation.
The involution \(z\mapsto1/\bar z\) preserves the arc and pairs exterior with interior roots, giving a positive uniform lower bound for \(m(P)\).
This checks the use covered by R562 v142.
With \(Q=1\) we have \(D=2n,\ g=n-1\), illustrating the scale without a sequence of measures tending to zero.

I found the cited source evidence sufficient for these uses.
I accept the stated external results at their recorded editions and hypotheses using the local source inspections.
I checked the applications and constants without reexamining the original publications or independently auditing their proofs.
The endpoint qualification in the Smy71 inspection does not affect the strict theorem used here.
I used the two earlier independent findings only to check coverage of the record and family comparisons.
The estimates (1)–(15) were checked directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial question](../../claims/Yin_C_G0345_v960.md#origin) | Finite completion, global power comparison and scope of the cofactor question. |
| [Finding](#finding) | [Gap estimate](../../claims/Yin_C_G0345_v960.md#statement) | All normalized complex factors, inverse parameters, multiplicities and (1) at every allowed scale. |
| [Finding](#finding) | [Rational agreement](../../claims/Yin_C_G0345_v960.md#rational) | Height, range of agreement, both exceptions and the degree uniformity of (2). |
| [Finding](#finding) | [Signed moments](../../claims/Yin_C_G0345_v960.md#moments) | Signs in (3), boundary reflection and the degree-free error in (4). |
| [Finding](#finding) | [Target selection](../../claims/Yin_C_G0345_v960.md#normalization) | Both cases for the maximum, radial and angular constants and strict cutoffs in (5)–(7). |
| [Finding](#finding) | [Squared averages](../../claims/Yin_C_G0345_v960.md#average) | Short ranges, normalized moments and the Poisson estimate in (8)–(10). |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0345_v960.md#powers) | Scaled errors in (11)–(12), the window in (13), logarithmic absorption and the gap specialization. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0345_v960.md#checks) | Both phases, both choices of the larger radius, small ranges and numerator cancellation. |
| [Finding](#finding) | [Cofactor inequalities](../../claims/Yin_C_G0345_v960.md#cost) | Final degree in (14)–(15), cyclotomic cost and bounded or vanishing measure. |
| [Finding](#finding) | [Salem consequences](../../claims/Yin_C_G0345_v960.md#salem) | Total measure, diverging cofactor cost and choice of scale uniform over all final degrees. |
| [Finding](#finding) | [Unrestricted scope](../../claims/Yin_C_G0345_v960.md#limits) | Shrinking strict records, compatible house scale and the positive-measure calibration. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain and total measure for comparison only. |
| [Finding](#finding) | [C923 v1](../../claims/Yin_C_G0923_v1.md#completion) | Finite vanishing prefix for reversed monic products, as context. |
| [Finding](#finding) | [C904 v190 hypotheses](../../claims/Yin_C_G0904_v190.md#statement) | Reciprocal setting, logarithmic house range and degree term in (2). |
| [Finding](#finding) | [C904 v190 comparison](../../claims/Yin_C_G0904_v190.md#phases) | Global half-house count and logarithmic loss before localization. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#height) | Pair height identity only, checked here for normalized complex polynomials. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Linear-factor reflection and Fourier convention only, checked separately on unequal lists. |
| [Finding](#finding) | [MV25 U001](../literature/MV25/Yin_U001.md#mv25-u001) | Appendix K, (K.1), Theorem K.3 and repeated nodes on printed pp. 345, 350–351. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Author manuscript pp. 1, 3–4, Corollary 2 with the degree of the Salem number. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9) through eventual monic irreducible reciprocity, without the power descent. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | Independent coverage and original digest of the strict-record reduction. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold and positive reciprocity at the minimizer. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, printed pp. 169–175, and recorded inspection depth. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Endpoint qualification and applicability after removing zero roots. |
| [Finding](#finding) | [C345 v142 notation](../../claims/Yin_C_G0345_v142.md#statement) | Total logarithmic measure, logarithmic house and family assertion in (2). |
| [Finding](#finding) | [C345 v142 family](../../claims/Yin_C_G0345_v142.md#family) | Irreducibility, maximal root, limiting scale and positive total measure. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | Equations (3)–(4) for a fixed arc with bounded total measure. |
| [Finding](#finding) | [R562 v142](Yin_R_G0562_v142.md#prefix-house-perron-family) | Independent coverage of the Perron family and its short-arc input. |
