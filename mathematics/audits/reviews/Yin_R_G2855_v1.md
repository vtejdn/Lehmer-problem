---
author: Yin
---

# Independent review of the two replacement polynomials in C999 v5

## Finding

At 2026-12-30T10:21 UTC I found no gap in (3) or (4) under (1) and (2) in the working version of [C999 v5](../../claims/Yin_C_G0999_v5.md#statement).
The SHA-256 of the entire reviewed file was `773B1B3B2592174ACB3FC436C495D805908CEAD7A7566DEFB3DE96FB05C3D3A2`.
Sheng Yin is the record author.
I acted as an isolated AI reviewer in a fresh context and took no part in developing the proof.
I received the fixed candidate, the review scope and the mathematical context of the question.
I formed my initial findings from the candidate and the cited mathematical arguments with assessment histories withheld.
I then checked the relevant input decisions and the two local source records.
I used no earlier review verdict to establish a proof step.

The height bounds in (3) and the additive error in (4) are uniform in the degree, the number and spacing of the occupied indices, and the input polynomial at fixed \(A,\eta\).
The conclusion concerns the replacements and the indicated outputs.
It gives no estimate here for the original kernels on the omitted tail, no existence of integral outputs and no Task verdict.

### Coefficients and interpolation

The sign substitution preserves monicity and reciprocity since \(N\) is even.
The constant term forces even multiplicity at \(-1\) after the conjugate pairs have been removed, and parity of \(N\) then forces even multiplicity at \(1\).
Each pair gives \((1+X)^2-tX\) with \(0\le t\le4\), and the linear coefficient of the product is \(N-\sum t\).
Thus the oriented factors have precisely the mass \(T_i\) in (1).

The identity \(N^2(y_j-y_l)=(j-l)(N-j-l)\) gives strict increase on the half interval and the falling factorials in (5).
For \(k\le j\le n\), the coefficient ratio is \(\binom{N-2k}{j-k}/\binom Nj=c_kp_k(y_j)\).
For \(j<k\) the factor with \(l=j\) annihilates the product.
The largest \(2k\) factors have geometric mean at least \((N!)^{1/N}\ge N/e\) for \(k>0\), by integrating \(\log x\) from one to \(N\).
This gives \(1\le c_k\le e^{2k}\), including \(c_0=1\).
Bounding each factor of \(p_k\) by \(|y|+1/4\) gives (5) by the nonnegative coefficients of \(H_i(-s)\).

Interpolation at the occupied nodes gives a unique real \(U_i\).
The triangular basis change in (6) uses the consecutive initial nodes even across gaps in \(I\) and has nonzero diagonal \(c_k\).
Since \(0\in I\), evaluation at zero gives \(J_i(0)=1\).
Each \(X^k(1+X)^{N-2k}\) is reciprocal at degree \(N\), and only \(k=0\) contributes at either end.
The largest allowed \(k=M-1\le n\) gives the common divisor in (3).
Evaluation and reflection prove the exact matches, including the middle index when present.
For \(M=1\) both replacements equal \(K_0\).
Factoring out \(K_0\) off the single point \(-1\) gives (7) since \(m(K_0)=0\).

### Signs and estimates on the two disks

In (8) the residue at each node is the negative of its Lagrange term.
Coincidence with the evaluation point follows by continuity.
In (9) higher basis terms leave polynomials, the matching term leaves a simple pole of residue \(d_k\), and lower terms decay at least quadratically with all poles inside.
At \(r=2\) and \(|y|=1\) the ratio in (8) is at most \(5/7\) per node.
Formula (9) at radius one then costs at most \((4/3)^{k+1}\) times the supremum of the interpolant.
For bounded \(M\) this bounds (7) since \(\log^+|s|\) is integrable near \(-1\).
These estimates require no lower bound for distances between nodes.

At odd indices the oriented coefficients acquire the signs \(\sigma_i\).
For sign pairs \((+,-),(-,+),(-,-)\) the odd relation polynomial has constant term \(2\lambda,-2,-2(1-\lambda)\), respectively.
Its modulus at zero is at least \(2\eta\), and (5) bounds its unit circle maximum in terms of \(A\).
Each distinct odd occupied zero contributes at least \(\log4\) in Jensen's formula at zero.
This bounds the number of such zeros even when a linear coefficient vanishes and either sign is allowed.
The even occupied nodes always give zeros of \(D\), and two positive signs give zeros at every occupied node.
Thus at least \(M/2\) zeros are available for large \(M\).

The maximum in (10) increases continuously from zero to infinity and is at most \(AL\).
Consequently \(r\) grows at least linearly in \(M\) at fixed \(A\), and \(e^2(r+1/4)\le L\) eventually.
For \(|y|\le r/4\), each node contributes at most \((r/4+1/4)/(r-1/4)\le1/2\) in (8).
The contour bound in (8) costs at most a constant times \(e^{\kappa M}2^{-M/2}\) for \(D\) and \(e^{\kappa M}2^{-M}\) for each remainder.
One may take \(c=7(\log 2)/16\) in (11).
On the circle of radius \(a=r/4\), the extraction cost in (9) is at most \(a/(a-1/4)^{k+1}\le2(8/r)^k\).
Division by \(c_k\) only decreases the bound.
Since \(8S/r=1/4\), both the geometric sum and its differentiated sum after multiplication by \(r\) are bounded uniformly.
This proves (12) even if \(n/M\) is arbitrarily large.

### Singularities and exceptional values

Differentiating on the upper semicircle gives \(ds/d\theta=s\sqrt{4s-1}\), and both semicircles together give the density in (13).
In the calculation from C999 v3 the weights \(t_{i\ell}/T_i\) are nonnegative and sum to one.
The two fractions have positive real parts \((1-|X|^2)/|1+uX|^2\) for \(u=\zeta,\bar\zeta\).
Their average has numerator \(1-X^2\) over the claimed quadratic, including the repeated real cases.
The resulting weighted sum \(g=(1-X)G_i(s)/(1+X)\) and its reciprocal are analytic with positive real part and value one at zero.
For either \(f\), the mean of the harmonic function \(\Re\sqrt f\) on each circle centered at zero in the disk is one and \(|f|^{1/2}\le\sqrt2\Re\sqrt f\).
Fatou's inequality applies off the finite set of boundary poles.
Cauchy–Schwarz gives (13) since both functions \(|(1-X)/(1+X)|^{\pm1/2}\) are integrable.

Write \(q=S/L=1/(64e^2)\).
Each parameter with \(tS\ge1/2\) costs at least \(\log(1+1/(2q))\) in \(\log H_i(-L)\le\kappa M\).
There are therefore \(O(M)\) such factors, counting multiplicity.
For each one the identity for \(\log|1-ts|\) in C999 v3 bounds its \(L^2(\omega)\) norm by four times the fixed \(L^2(\nu)\) norm of \(\log|1+X|\).
Rotation preserves that norm even for coincident singularities at \(t=4\).
For \(tS<1/2\) the negative logarithm on the interval is bounded by \(2tS\le3\log(1+tS)\le3\log(1+tL)\).
Subadditivity of the negative logarithm on products and the norm triangle inequality give (15) with no factor of \(n\).

Fix \(i\in\{1,2\}\) and set \(j=3-i\).
If \(|H_i|\le\eta/4\) and \(|E|\le\eta/4\), then \(1-\lambda\ge\eta\) and \(\lambda\le1\) force \(|H_j|\ge\eta/2\) in either ordering.
Differentiating gives \(-E'=T_1 H_1G_1-\lambda T_2 H_2G_2\) away from the finite set of poles, with \(T_1,\lambda T_2\in[\eta^2,A]\).
Where \(|H_i|\le\eta/4\) and \(|G_j|>e^{-cM/2}\), the term for \(j\) has modulus at least \((\eta^3/2)e^{-cM/2}\), eventually at least twice \(|E'|\).
The reverse triangle inequality gives \(|H_i|^{-1}\le(4A/\eta^3)|G_i/G_j|\) almost everywhere there.
The logarithmic cost is bounded by (13) using \(\log^+u\le4u^{1/4}\) separately for \(|G_i|\) and \(|G_j|^{-1}\).
The negative moment bounds the exceptional probability by \(O(e^{-cM/8})\).
Cauchy–Schwarz with (15) costs \(O(Me^{-cM/16})\), and the region \(|H_i|>\eta/4\) costs at most \(\log(4/\eta)\).
This proves (14) without the density assumption of the earlier lemma.

### Interval length and tail

Below \(1/4\) the convex chord bound has total integral \(O(T_i)\) against \(s^{-3/2}ds\) by linear decay at zero and the integrable endpoint logarithm.
Above \(1/4\) the lower density bound in (13) transfers (14) to the same weight.
For (19) of C999 v3, put \(F(v)=(1+v)\log(1+v)+(1-v)\log|1-v|\).
Direct differentiation gives \((F(v)/v)'=-\log|1-v^2|/v^2\).
The quotient tends to zero at zero and has matching limits at one.
For \(t>0\) the substitution \(v=\sqrt{ts}\) yields \(2F(\sqrt{tS})/\sqrt S\) for the left side of (19) even across a zero.
For \(0<v<1\), \(F'(v)\ge2v\), and for \(v>1\) substitution of \(1/v\) gives \(F'(v)\ge2/v\).
Both dominate \(2v/(1+v^2)\), proving the lower bound by continuity, with equality at \(t=0\).

Summing (19) shows that \(-\int_0^S\log|H_i(s)|\,s^{-3/2}ds\) is at least \(2\log H_i(-S)/\sqrt S\) and at most the bounded integral of the negative part.
Its nonnegativity also bounds the integral of the positive part by that of the negative part.
Concavity for an index maximizing (10) now gives \(q\kappa M\le\log H_i(-S)\ll\sqrt S\).
This yields \(S\gg_{A,\eta}M^2\).
For (18) the density is \(O(s^{-3/2})\) above one, \(|H_i|\le e^A\) below one, and \(\log^+\) on nonnegative moduli is Lipschitz with constant one.

On \(|s|\le S\), (12) bounds \(|J_i|\) by \(B=e^{\kappa M}+O(e^{-cM})\) with a positive error allowance.
Applying the maximum principle to \(z^{M-1}J_i(S/z)\) gives \(|J_i(s)|\le B(s/S)^{M-1}\) for \(s\ge S\), including a possible degree drop.
The integral of \((1+\log(s/S))s^{-3/2}\) over this tail equals \(6/\sqrt S\).
Hence the remaining cost is \(O(M/\sqrt S)=O_{A,\eta}(1)\), which completes (3).

### Composition and source scope

Since \(N\) is even, \(\sigma_i^{N-j}=\sigma_i^j\).
For every nonzero \(r_j\), the match at \(j\) or its reflection gives \(\beta_j(V_i)=\sigma_i^j\beta_j(K_i)\).
The coefficient identity thus holds for the full polynomial \(R\), including degrees below \(N\).
The multiplier \(K_0+\xi V_i\) has constant term \(1+\xi\) and its output has constant term \(r_0(1+\xi)\).
Away from the single phase \(-1\), the inputs and output are nonzero complex polynomials of degree at most \(N\), as required for the logarithmic application of Pri08.
The binomial division is exactly (1.1) there, and \(R\star_N K_0=R\).

For each pair \(U,V\) used in the average, the phase mean is \(\log\max(|U|,|V|)\) almost everywhere by the linear root formula.
The positive part on the product of circles is bounded for each fixed input, and the phase mean is bounded below by the integrable \(\log|U|\).
Tonelli's theorem applied to the two parts thus permits averaging the logarithmic inequality in either order.
The result is \(h(R,R\star_N V_i)\le m(R)+h(K_0,V_i)\), giving (4) for complex \(R\) with the stated support and \(r_0\ne0\).

I accept the source statements at the scope of the cited local inspections.
Den09, arXiv:0905.0604v1, Section 1, pages 1–2, supplies the total natural logarithm with the leading coefficient and multiplicities.
The source warning about normalized Weil height lies outside this use.
Pri08, printed pages 255–256, Theorem 1.1 and (1.1)–(1.2), supplies the de Bruijn–Springer inequality.
The recorded inspection used indexed text of the original chapter.
I relied on that statement and checked its applicability without a fresh inspection of the original pages or an audit of the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C999 v5 comparison](../../claims/Yin_C_G0999_v5.md#origin) | I checked which errors in the earlier estimate use the full degree. |
| [Finding](#finding) | [C999 v5 statement](../../claims/Yin_C_G0999_v5.md#statement) | I checked the quantifiers, orientation, support, divisibility and both height conclusions. |
| [Finding](#finding) | [C999 v5 coefficients](../../claims/Yin_C_G0999_v5.md#nodes) | I checked the factorization, normalized evaluation, interpolation basis and reflected coefficients in (5)–(7). |
| [Finding](#finding) | [C999 v5 remainders](../../claims/Yin_C_G0999_v5.md#interpolation) | I checked (8)–(12), including bounded node counts, the odd signs and uniform derivative control. |
| [Finding](#finding) | [C999 v5 exceptional set](../../claims/Yin_C_G0999_v5.md#values) | I checked (13)–(15), including both moments, the restricted square norm and the two derivative comparisons. |
| [Finding](#finding) | [C999 v5 interval length](../../claims/Yin_C_G0999_v5.md#length) | I checked the finite integral, the quadratic lower bound for the endpoint and the transfer to the replacements in (16)–(18). |
| [Finding](#finding) | [C999 v5 tail and outputs](../../claims/Yin_C_G0999_v5.md#tail) | I checked the exterior bound, its integral, the coefficient identity and the phase average proving (4). |
| [Finding](#finding) | [C917 v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | I checked the kernel definition and the normalization of the coefficient product in (2). |
| [Finding](#finding) | [C999 v1 definitions](../../claims/Yin_C_G0999_v1.md#statement) | I checked the joint integral and the pairing of the roots, including the real endpoints. |
| [Finding](#finding) | [C999 v1 phase mean](../../claims/Yin_C_G0999_v1.md#height) | I checked the phase identity and its integrability for the two pairs in (4). |
| [Finding](#finding) | [C999 v3 notation](../../claims/Yin_C_G0999_v3.md#statement) | I matched the normalized coefficient used in the density comparison to the multiplier in v5. |
| [Finding](#finding) | [C999 v3 height lemma](../../claims/Yin_C_G0999_v3.md#height) | I checked the positive proportion hypothesis and the scope of the earlier estimate for the original oriented kernels. |
| [Finding](#finding) | [C999 v3 circle calculation](../../claims/Yin_C_G0999_v3.md#circle) | I verified the density, the two fractional moments and the single factor logarithmic norm. |
| [Finding](#finding) | [C999 v3 small values](../../claims/Yin_C_G0999_v3.md#small) | I checked where the earlier exceptional set estimate uses the degree and how v5 controls the corresponding cost. |
| [Finding](#finding) | [C999 v3 finite integral](../../claims/Yin_C_G0999_v3.md#tail) | I verified (19) at all endpoints and checked the role of the degree in the earlier tail estimate. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the root formula in one variable, Haar probability and the treatment of circle zeros. |
| [Finding](#finding) | [Pri08 composition](../literature/Pri08/readme.md#composition) | I checked the recorded theorem for two complex polynomials of degree at most \(N\) and its logarithmic use for the phase family. |
