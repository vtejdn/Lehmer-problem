---
author: Yin
---

# Sharp Mahler bounds for integral binomial arrays and rational multipliers

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T19:32 UTC I found the full statement and argument of [C872 v2](../../claims/Yin_C_G0872_v2.md#statement) mathematically supported.
This includes the threshold and all equality cases for grade \(d\ge64\), both asymptotic alternatives and sharpness examples, and the optimal multiplier constant and universal denominator bound.
I found no missing mathematical hypothesis or unresolved premise.
There is an additional attribution for the second example below.

Sheng Yin is the human record author.
I worked in a separate Codex context outside development and repair, with no collaborator dialogue, development summary or proposer defense.
I received the assignment, fixed locator, digest and requested checks.
Before inspecting the claim I verified working-file SHA-256 `A8D51FDAEA2DCF9AF69090CDF462B42C19AF7AB972C1CF9D2768D4BB111ADD03` for the 324-line, 17,273-byte revision before any assessment append.
I read the governing rules and Task context, examined the claim and necessary mathematical inputs, and formed my first findings before consulting prior review conclusions.
I then compared the applicable decisions, findings and bindings and completed the source checks.
I found no local `mathematics/erratum.md` or relevant pending source objection.

### Normalization, concentration and all differences

The actual leading coefficient has modulus at least one, so \(H\ge1\).
For a window polynomial \(F\) of grade \(D>0\) and actual degree \(m>0\), one has \(M(F'/D)\le(m/D)M(F)\), and the binomial identity deletes the last slot exactly.
Constants differentiate to zero, and zero windows stay zero.
Grade reversal exchanges the ends, with the nonzero root moduli inverted and the new leading modulus multiplied by their product.
Extra powers of \(X\) have measure one.
Consequently every surviving window has its first and last nonzero ordinary coefficients bounded by \(H\), even with zero entries at both ends.
A single slot gives \(|b_i|\le H\).

In (5) the product of the root normalizers is \(H\) divided by the modulus of the actual leading coefficient.
Each missing degree contributes \(1\) to \(W\) and a factor \(Z\) to \(Z^dW(1/Z)\).
This also handles constants, zero roots and repeated roots.
Conjugation makes \(\sum u_\nu v_\nu\) real, so one sign bounds the cross term on every circle by \(2\rho|\sum u_\nu v_\nu|\), including a tie.
Expanding \(S\) gives the stated sum of squares bound.
The coefficient integral on that circle bounds \(\binom dj|b_j|\rho^j\) by the maximum modulus.
Using \(|b_j|\ge1\) and the geometric mean of the squared moduli gives (6) for arbitrary positive radius.
At \(\rho=j/(d-j)\) the successive ratios into and out of \(j\) are \((d-j+1)/(d-j)\) and \(j/(j+1)\), and decrease with the index.
The maximal normalized term is at least \(1/(d+1)\), yielding (7).

The array after sign substitution is \(c_i=\epsilon^i b_i\), with the prefactor \(\epsilon^d\).
For a fixed choice of \(t\) of the \(k\) middle slots the permutation average before applying the difference sign is \(c_{i+t}/(\eta H)\).
The weights \((-1)^{k-t}\binom kt\) give the entire difference.
After Cauchy–Schwarz, discarding the other factors leaves the normalized elementary symmetric mean of order \(k\) of the nonnegative squared distances.
The smoothing argument works also at \(k=1,d\) and \(S=0\), since the coefficient of the product of two varied entries is nonnegative, possibly zero.
This proves (8) uniformly in all starting positions without assuming independence of the sampled entries.

Integrality applies to the differences of \(c_i\) before division by \(\eta H\).
When the bound is strictly below one, the same \(k\) annihilates all \(d-k+1\) differences.
For the unique interpolant of degree at most \(d\) these zeros force \(\Delta^k p=0\), whence \(r<k\).
For \(r>0\), \(\Delta_h^r p(0)=h^r\Delta^r p(0)\) and \(\Delta^r p(0)\) is a nonzero integer.
The step \(h=\lfloor d/r\rfloor\) keeps every sample in range, giving (9) by the sum \(2^r\) of absolute weights.
In (10) the coefficient of the lowest power of \(X+1\) is \(p_r\binom dr\ne0\).
Thus the multiplicity at \(-\epsilon\) is exactly \(d-r\), also for \(r=0\), and the quotient degree is at most \(r\) even if the actual degree is below grade.

### The minimum and the endpoint \(64\)

Assume \(d\ge64\) and \(H\le\lceil d/2\rceil\).
For \(j=\lfloor d/2\rfloor-1\), the two window grades are \(\lceil d/2\rceil+1\) and \(d-1\).
At \(64\) these are \(33,63\) and \(j=31\).
If \(b_j=0\), the first window excludes a first nonzero interior entry, so \(b_{d-1}=0\).
The second excludes a last nonzero interior entry.
In each case the binomial factor alone would exceed \(H\), leaving only the endpoints.

For \(b_j\ne0\) the squared central induction comparison reduces to \((2n+1)^2-4n(n+1)=1\).
The odd central probability equals the next even one by Pascal's identity.
The one-step reciprocal losses are \((n+1)/n\) at \(2n\) and \((n+2)/n\) at \(2n+1\), as in (11).
At radius one, squaring (6) and using (11) gives \((1-S/(4d))^d\ge e^{-L(d)}\).
For \(x\ge64\) one has \(xL'=3x/(x+1)-8x/((x+3)(x-1))<3\) and \(L>9\).
Hence \(xg'/g<-2/3\).
By exact rational arithmetic I verified that
\[
 \frac{65^3}{2}\left(\frac{67}{63}\right)^2
 =\frac{1232791625}{7938}<(271/100)^{12},
 \qquad 271/100<163/60=\sum_{i=0}^5\frac1{i!}<e .
\]
Thus \(0<g(x)<3/16\), and the scaled logarithmic derivative in (12) is bounded above by \(1-10(2/3)(13/16)<0\).
At \(64\) the alternating cubic upper bound for \(4(1-e^{-3/16})\) is \(1401/2048<69/100\).
The final upper bound is \((65/2)(69/100)^{10}=31800522788511877413/40000000000000000000<1\).
Thus (8) bounds every difference of order \(20\) strictly below one in modulus throughout the range.

For \(2\le r\le19\), \(d/r\ge64/19>3\), so the floor estimate applies.
The log lower bound has second derivative \(-1/r\) in \(r\), and the ratio of the lower bound to \((d+1)/2\) has positive logarithmic derivative \(r/d-1/(d+1)\) in \(d\).
At the two endpoints for \(64\), \(144>65/2\) and \(2\cdot24^{19}-65\cdot19^{19}=206401782202129922849509813>0\).
This leaves \(r=0,1\).
The constant array is elementary.
For the affine array both \(a=c_0\) and \(l=c_1-c_0\) are integers.
The linear factor has measure \(\max(|a|,|a+ld|)\) even if an endpoint vanishes.
The two endpoint values differ by \(ld\), forcing \(|l|=1\) under the cap.
Taking \(l=-1\) leaves exactly \(d-\lceil d/2\rceil\le a\le\lceil d/2\rceil\).
Conversely these arrays \(a-i\) have a nonzero interior entry and nonconstant absolute values, excluding both elementary families, and attain the bound.
Both allowed signs preserve the measure and the class.

### Asymptotics and sharpness

A nonzero middle-third entry gives \(S/d\le9\log((d+1)H)/d=o(1)\).
The displayed \(k\) in the claim is positive and \(o(d)\), and \(H2^{-k/2}\le1/2\).
Thus the same integer argument applies eventually and gives \(r<k\).
In the other case either end may be empty.
Taking the furthest occupied distance from its nearer end and reversing if necessary puts that entry last in the window of grade \(l=\lfloor2d/3\rfloor\).
For \(r>0\) each factor \((l-i)/(r-i)\) is at least \(l/r\), which is at least two since \(3r<d\).
This forces \(r=o(d)\) by the bound on \(\log H\).
Both arguments give \(\log H\ge r\log(d/(4r))\) for positive \(r\) with the same absolute constant, even when the alternatives alternate.
On the eventual range \(r<d/(4e)\) the right side increases, and at \(\lfloor A\rfloor+1\) it exceeds \(A\log d\) by a quantity tending to infinity.
This checks the polynomial bound, including \(A=0\).

For every positive \(r=o(d)\), eventually \(r<d/2\).
The first example has the exact end distance \(r\) and factors as \(KX^{d-r}(X^r+1)\).
In the second, expanding according to the \(l\) negative choices gives the stated factorial identity with equal zero ranges on both sides.
The entries are integers, the choice \(\epsilon=1\) works since \(d-2r>0\), and the residual factor at \(-1\) is \(K(-2)^r\ne0\).
Thus the interpolation degree really is \(r\).
Both measures equal \(K\), and the product lower bound and the order-\(r\) binomial term give \(0\le\log K-r\log(d/r)\le r\).
Since \((r/d)\log(d/r)\to0\) and \(\log(d/r)\to\infty\), these measures are subexponential and the ratio in the sharpness assertion tends to one, even for bounded positive \(r\).

### Universal multipliers and the Task boundary

Testing one lower coefficient equal to one at a time forces every reduced denominator to divide a universal clearing integer, and their least common multiple suffices.
At ascending exponent \(j=d-i\) the Pri08 multiplier is \(\lambda_{d-j}\).
Symmetry of \(\binom dj\) therefore gives exactly the kernel \(T((X+1)^d)\).
It is monic, and the input \((X+1)^d\) has measure one.
The composition inequality and this test give equality for the optimal constant \(C\ge1\) on the specified monic integer domain.

Scaling the kernel by \(K\) gives the integral array \(K\lambda_i\) with initial entry \(K\) and measure \(KC\).
The elementary families give precisely zero interior multipliers or the arrays \(\epsilon^i\).
The endpoint kernel has measure \(\max(1,|\lambda_d|)\).
For \(a=\lceil d/2\rceil\) the multiplier \(\lambda_1\) is \((a-1)/a\), forcing denominator \(a\), and (3) gives \(C=1\).
Thus (13) is sharp even under contraction.
For polynomially bounded \(KC\), scaling back preserves the support and interpolation degree.
If \(q(i)=\epsilon^i\lambda_i\), the action on the polynomial branch is \(\epsilon^d[q(d-X\partial_X)P](\epsilon X)\), including the scalar for odd grade.

The example \(XP'/d\) has universal denominator \(d\), yet gives \(X(X+1)^{d-1}\) on the indicated input.
The leading coefficient of a primitive exterior factor in C934 v13 is a third quantity.
The argument inspects all binomial entries and all positions of the differences before the degree conclusion.
It assumes no recovery from lower-rank observations in C910 v16.
I read the final scope statement as a limit of the deduction.
There is no implication here that the original records satisfy the binomial restriction or admit a useful multiplier with bounded cost.
For example, the negation of C934 v13 (19) requires for every allowed \(\rho,K\) a single record defeating every allowed polar and stopped witness together.
Neither (13) nor a failure of that proposed transfer produces records with positive total log measures tending to zero.
This review makes no Claim or Task decision.

### Source checks and prior evidence

I used the Smy08 root-product convention only.
I checked the [Pri08 chapter, printed pp. 255–256](https://math.okstate.edu/people/igor/multineq.pdf#page=1) in the online PDF text against L461.
The polynomials may be complex of degree at most the specified grade.
I accept (1.1), Theorem 1.1 (1.2) and Corollary 1.2 at statement and applicability depth, without re-auditing the external proofs.
The scalar coefficient estimate is also the bound in [Pri08, Corollary 1.4, p. 257](https://math.okstate.edu/people/igor/multineq.pdf#page=3) for positive ascending exponents, with the constant term covered here by reversal.
I verified the [Tao23 v1 abstract](https://arxiv.org/abs/2310.05328v1) at lower index one and upper index \(k\) for the nonnegative list of length \(d\).
It identifies the classical Maclaurin inequality proved locally.

The second example merits an additional attribution to the binary Krawchouk polynomial and its reciprocity.
I checked Kirshner and Samorodnitsky, KS21, arXiv:1909.11929v1, [§1.1.2, p. 8](../../literature/pdf/KS21--arxiv-v1.pdf#page=8) and [§2.2, item 3, p. 19](../../literature/pdf/KS21--arxiv-v1.pdf#page=19).
With \(n=d,\ s=r\), the normalized entry is their \(K_r(i)\) and the ordinary coefficient is \(\binom dr K_i(r)=\binom di K_r(i)\) for every \(0\le i\le d\).
The candidate proves this identity term by term and gives the Mahler and multiplicity checks itself.
This attribution supplies no extra premise, and the source imposes no extra restriction for the identity.
All four source keys are registered.

R1100 covers the v1 windows and earlier monic conclusions at their own hypotheses.
I checked the window argument directly for the present grade convention.
The other prior findings below confirm only the indicated comparisons and normalizations for this review.
I relied on no earlier verdict for the new inequalities or classifications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C872 v2 statement](../../claims/Yin_C_G0872_v2.md#statement) | Grade, integrality, both elementary families, sharp minimum for grades at least 64 and full equality list. |
| [Finding](#finding) | [Asymptotic statement](../../claims/Yin_C_G0872_v2.md#asymptotic) | Both shapes, index-dependent choice, exact multiplicity, absolute error in (4), polynomial range and sharpness. |
| [Finding](#finding) | [Windows and factors](../../claims/Yin_C_G0872_v2.md#windows) | Zero and lower-degree windows, endpoint bounds, factorization (5), sign and reversal. |
| [Finding](#finding) | [Concentration](../../claims/Yin_C_G0872_v2.md#concentration) | Coefficient extraction, the common sign, arbitrary radius, maximal term and (6)–(7). |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0872_v2.md#differences) | Permutation averages, symmetric means, simultaneous integrality, interpolation, (8)–(10) and exact root order. |
| [Finding](#finding) | [Linear bound](../../claims/Yin_C_G0872_v2.md#linear) | Both central cases, parity, (11)–(12), endpoint arithmetic, degree exclusions, affine classification and converse. |
| [Finding](#finding) | [Shape proof](../../claims/Yin_C_G0872_v2.md#shapes) | Middle third and empty middle, both limits, one-sided support, zero loss and fixed polynomial growth. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0872_v2.md#sharp) | Both examples for every positive sublinear loss, integral coefficients, actual loss, exact measures and limiting constant. |
| [Finding](#finding) | [Multiplier statement and proof](../../claims/Yin_C_G0872_v2.md#multipliers) | Universal minimal denominator, optimal constant, exceptions, sharpness of (13), polynomial growth, sign action and individual costs. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0872_v2.md#origin) | Source roles, full arithmetic observation and limits on implications for records. |
| [Finding](#finding) | [Smy08 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | U001, root formula, multiplicities, leading coefficient, constants, scaling and multiplicativity only. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Chapter and page identification, (1.1), Theorem 1.1 and Corollary 1.2 on pp. 255–256, with the direct comparison to Corollary 1.4 on p. 257 above. |
| [Finding](#finding) | [L461 source account](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition, attribution and statement-level acceptance of both inequalities. |
| [Finding](#finding) | [Derivative](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Complex derivative bound at actual degree and rescaling to the window grade. |
| [Finding](#finding) | [Composition](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | General unsigned Szegő inequality before any signed conversion or measure-one restriction. |
| [Finding](#finding) | [Source registrations](../../literature/references.bib) | Smy08, Pri08, KS21 and [Tao23, v1 abstract](https://arxiv.org/abs/2310.05328v1) for the normalized Maclaurin inequality. |
| [Finding](#finding) | [KS21 formula](../../literature/pdf/KS21--arxiv-v1.pdf#page=8) | Section 1.1.2, binary Krawchouk normalization and degree, attribution only. |
| [Finding](#finding) | [KS21 reciprocity](../../literature/pdf/KS21--arxiv-v1.pdf#page=19) | Section 2.2, item 3, exact index exchange for the second example, attribution only. |
| [Finding](#finding) | [Earlier convention](../../claims/Yin_C_G0933_v15.md#count) | Existing indexing of the same character sum, used to identify KS21 only. |
| [Finding](#finding) | [Earlier binomial class](../../ledger/Yin_L_G0460_v1.md#binomial-coefficient-classes) | Comparison with the monic signed array in (1) only. |
| [Finding](#finding) | [C872 v1](../../claims/Yin_C_G0872_v1.md#statement) | Prior monic hypotheses and scope of the historical comparison. |
| [Finding](#finding) | [Window argument](../../claims/Yin_C_G0872_v1.md#windows) | Both deletions at a fixed grade, including endpoint zeros and zero windows. |
| [Finding](#finding) | [Prior selection](../../claims/Yin_C_G0872_v1.md#decision-binomial-gaps-and-multipliers) | Selection of the window argument and its v1 review. |
| [Finding](#finding) | [R1100](Yin_R_G1100_v1.md#binomial-gaps-and-multipliers) | Independent v1 coverage of grade reversal and deletion, compared after first findings. |
| [Finding](#finding) | [C917 v193](../../claims/Yin_C_G0917_v193.md#transfer) | Earlier unsigned kernel normalization only. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent check of that application with a measure-one kernel. |
| [Finding](#finding) | [C917 v208](../../claims/Yin_C_G0917_v208.md#operator) | Comparison with a polynomial in the ascending Euler operator only. |
| [Finding](#finding) | [R1916](Yin_R_G1916_v1.md#finding) | Independent coverage of that operator on monomials. |
| [Finding](#finding) | [C934 v13 factor](../../claims/Yin_C_G0934_v13.md#statement) | Convention for primitive factors and their leading coefficients. |
| [Finding](#finding) | [C934 v13 transfer](../../claims/Yin_C_G0934_v13.md#transfer) | Individual factor costs and the quantifiers in (19) and its negation, comparison only. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent coverage of the factor cost distinction, transfer quantifiers and Pri08 interfaces. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank convention for the observation comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the perturbation space and rank distinction. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and scope of completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, as scope comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 UTC arithmetic observation and single-factor questions, for context only. |
