---
author: Yin
---

# Independent review of the largest atom for a wide range of shifts

<a id="finding"></a>
## Forward and fresh inverse sums

At 2026-12-29T23:40 UTC I found the full mathematical statement and proof of [C987 v19](../../claims/Yin_C_G0987_v19.md#statement) valid at SHA-256 `7D947194B6A753E05FC39B303412B8AEF06B271D3A17508FBB4412D088865659`.
I was an isolated reviewing agent for Yin and took no part in developing the argument.
I read the fixed text and reported my initial findings before inspecting the direct inputs, their assessments and earlier reviews.
I received no development discussion, author defense or prior verdict.

### The two conditional laws

The return series is absolutely majorized by \(e^a\), with each ordered signed word carrying the specified weight and the empty word having weight one before normalization.
The inverse shifts given \(W,B\) have a product law depending only on the observed length, and the sum then depends on the earlier choices only through \(Y\).
Thus the same formula computes the conditional law given \(Y\).
Each output probability has a Fourier integral with a target character of modulus one.
Discarding that character and taking absolute values bounds all targets at once, including a target selected from \(Y\).
The signs merely conjugate the factors, and even repeated occurrences have independent shifts.
The maximum can therefore be bounded before averaging the independent \(B_i\), giving exactly the product of the \(F^-_{j_i}\) in (3).
All supports at a fixed length are finite, and both maxima equal one for the empty word.
Requiring the final labels to lie in the window only removes successful outcomes, with no renormalization.

### Uniformity in the positions and the word

Representatives give a cover from (1), and assigning each translate to one covering ball of half the tolerance gives the converse.
The partition can be fixed before the word.
Translation and reflection preserve total variation, and the distance between two translates depends only on the absolute difference of their shifts.
Testing against a character costs at most twice this distance for either law and every common shift.
Rounding a phase costs at most \(\pi/L\le\eta\), and passing from a representative to a class member costs \(2\eta\) each in the modulus and in the real part.
The maximum over the \(L^m\) assignments is measurable and bounded by their sum after exponentiation.

For each fixed assignment, convexity averages the exponential over one common \(r\).
Every \((M^{b+r})^{\mathsf T}\) preserves Haar probability, including for negative exponents.
Expansion as a signed return series multiplies each surviving coefficient by factors of modulus at most one, proving the comparison with \(Z\) independently of the phases.
For \(F^-\) a second convexity bound uses a common \(b\) in each integral after the independent forward average.
Both averages have total weight one, so even arbitrarily large finite supports cause no further loss.

Increasing the fields on \(A\) from \(\mu\) to \(\mu e^u\) for \(u\ge0\) bounds \(\log\mathbb E_\mu e^{uN_A}\) by \(\mu |A|(e^u-1)\) since each cosine is at most one.
With \(u=\eta/2\) and \(e^u-1-u\le u^2\), the probability of exceeding \(\mu|A|+\eta a\) is at most \(e^{-\eta^2a/4}\).
This argument uses no smallness assumption on \(\mu\).
The union over at most \(2^m\) sets includes \(I\) and gives \(K\le2a\).
Every superlevel set of the class minima belongs to this family simultaneously for all \(x\) and both signs.
Integration in the level costs \(\eta a\), and restoring the factors costs at most \(2\eta K\).
The product bound \(y\le e^{y-1}\), valid also at zero, now gives the exponent \(-K+10\eta a+m\log L+\log Z\).
Fixing \(\eta<\min(1,\epsilon/20)\) before passing to the sequence absorbs the last two terms and retains exponential decay of the exception.
Conditional Markov at tolerance \(\epsilon/2\) adds at most \(e^{-\epsilon a/2}\) to the exceptional probability for the observed inverse maximum.

### Width and the limitation of the smoothness estimate

For positive \(\Delta\), groups of size \(s=\lfloor\eta/\Delta\rfloor+1\) have diameter at most \((s-1)\Delta\) and number at most \(h+n/s\).
For zero distance one class per occupied residue suffices.
For a uniform interval, the overlap formula gives distance \(\min(1,|j-l|/Q)\).
The diameter bound at \(1/2\) forces \(n\le m_{1/2}(1+Q/2)\le 3m_{1/2}Q/2\), hence \(1/(\mu Q)\to0\).
The converse takes \(h=1\).
When \(Q\mu\le C\) and \(\mu\to0\), the maximum of the tents has slope bound \(1/Q\), including at the endpoints of the window.
Each tent contributes at most \(\delta(2\delta Q+1)\) to the sum over labels, whereas every occurrence, even a repetition, contributes \(\delta\) to the word sum.
Since \(2\delta C+\mu\le1/2\) eventually, the discrepancy is at least \(\delta K/2\).
This excludes a uniform transfer from smoothness alone and supplies no counterexample for the Fourier factors themselves.

### Even lengths and the opposite inequality

In the shrinking record regime multiplication by the unit is unimodular in the power basis.
The accepted pressure estimate takes its length limits at each fixed polynomial and bounds every finite length by \(\log Z\le n p_P(\mu)=o(a)\).
For index one in v5 the auxiliary law may be uniform on \(0,1\), satisfying (1) there with \(H_*=0,\ B_*=1\) independently of the displacement law here.
Since \(f^0=1\), the first line of (2) there gives \(\log\mathbb P_\mu(K=k)=\log C_1(k)-\log Z=o(a)\) for every sequence of even \(k\) with \(k/a\to1\).
I also checked the lower bound directly at \(n\).
The first \(d\) columns make the ellipsoid in v1 inject into the torus, and the determinant bound with \(|\operatorname{disc}P|\ge1\) gives volume at least \(\exp(-a-o(a))\).
The cosine sum is at least \(n-O(1)\) there and its even power is nonnegative elsewhere.
The logarithm of \((\mu(n-O(1)))^k/k!\) is \(a+o(a)\) by integral comparison.
Conditioning thus preserves exponential decay for all three upper tails.

Translating the support interval multiplies the forward sum by a unit and translates the observation bijectively while canceling in the inverse output.
The shifted forward exponents run from zero to at most \(n+Q-2\), and multiplication by \(\alpha^{Q-1}\) places the inverse exponents in \([0,n+2Q-3]\).
For \(D=n+2Q-3\) the radius at each embedding is bounded by \(r_\tau=k\max(1,|\tau\alpha|)^D\).
Half-open cells of side one at real places and \(1/\sqrt2\) in both coordinates at complex places separate the algebraic integers by their nonzero integer difference norm.
The counts are at most \(2r_\tau+2\) and \((2\sqrt2 r_\tau+2)^2\), respectively.
Counting each complex place twice gives logarithmic cost \(D\mu+O(d\log(2k))=a+o(a)\), since \(Q=o(n)\) and \(k\sim a=o(n)\).
This support bound holds for every observation and therefore also bounds the conditional average of the inverse maxima from below.
Together the bounds give convergence in probability at rate one for each stated quantity, with no conclusion about a prescribed target.

### Inputs and scope

I verified the cited mathematical comparisons and found no unresolved source or applicability issue.
At the indicated even length the entropy cost in v3 is \(-\log\mathbb P_\mu(K=k)+\log Z=o(a)\), and \(kQ/n\to\infty\) when \(Q\mu\to\infty\).
For the three shifts of v16 at \(\kappa=1/6\), the lower bound on success rules out any exponential tail estimate of the indicated form at a rate above \(1/2+\log(3/2)<1\).
The comparison in v17 uses growing arithmetic progressions with \(d\log Q=o(a)\).
None of these comparisons supplies the upper tail in v19.

I checked the selected input decisions and relevant coverage in [R2748](Yin_R_G2748_v1.md#finding), [R2753](Yin_R_G2753_v1.md#finding), [R2766](Yin_R_G2766_v1.md#finding), [R2769](Yin_R_G2769_v1.md#finding), [R2775](Yin_R_G2775_v1.md#finding), [R2784](Yin_R_G2784_v1.md#finding), [R2785](Yin_R_G2785_v1.md#finding) and [R2786](Yin_R_G2786_v1.md#finding).
I checked the norm grid directly, with [R535](Yin_R_G0535_v1.md#current-effective-height-one-finding) recorded as self-review.
The [measure convention](../literature/Smy08/Yin_U001.md#smy08-height-normalization) uses the logarithm of the full product, so \(e^\mu\to1\) places the nonzero record root of positive measure below [Smyth's strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) eventually.
I used the accepted pressure theorem at the scope of [R2152](Yin_R_G2152_v1.md#finding) and [R2153](Yin_R_G2153_v1.md#finding), and checked the record and determinant interfaces against [R1890](Yin_R_G1890_v1.md#finding), [R2719](Yin_R_G2719_v1.md#finding) and [R2720](Yin_R_G2720_v1.md#finding).
I did not repeat the underlying full proofs or original literature inspections, assess the development history or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparisons](../../claims/Yin_C_G0987_v19.md#origin) | Mathematical scope of the earlier rates, fixed choices and width restrictions. |
| [Finding](#finding) | [Two maxima](../../claims/Yin_C_G0987_v19.md#statement) | All stated sequences, each finite law chosen in advance, every fixed tolerance, (1)–(2), both probability spaces and window restrictions. |
| [Finding](#finding) | [Fourier integrals](../../claims/Yin_C_G0987_v19.md#integrals) | Both products in (3), conditional independence, arbitrary targets, reflection and (4). |
| [Finding](#finding) | [Phase choices](../../claims/Yin_C_G0987_v19.md#phases) | Class approximation, number of choices, both common shifts, Haar invariance and (5). |
| [Finding](#finding) | [Return counts](../../claims/Yin_C_G0987_v19.md#counts) | Simultaneous level sets, linear error, product bound and exceptional exponent. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0987_v19.md#width) | Residue classes, rounding, zero distance and both directions for every uniform interval. |
| [Finding](#finding) | [Matching rate](../../claims/Yin_C_G0987_v19.md#sharpness) | All stated record sequences and even critical lengths, every eligible interval location and all three limits. |
| [Finding](#finding) | [Short shifts](../../claims/Yin_C_G0987_v19.md#narrow) | Every indicated word and bounded product, discrepancy and limits of the example. |
| [Finding](#finding) | [Ordered law](../../claims/Yin_C_G0987_v15.md#statement) | Critical pressure, word weights and repetitions only. |
| [Finding](#finding) | [Experiments](../../claims/Yin_C_G0987_v11.md#statement) | Forward choices and fresh inverse shifts without the dispersion theorem. |
| [Finding](#finding) | [Conditional Fourier bound](../../claims/Yin_C_G0987_v11.md#inverse) | Modulus and forward averaging before the square moment estimate. |
| [Finding](#finding) | [Phase comparison](../../claims/Yin_C_G0987_v7.md#upper) | Equation (5) for arbitrary integral columns and fixed coefficients of modulus at most one. |
| [Finding](#finding) | [Return expansion](../../claims/Yin_C_G0987_v1.md#statement) | Equation (1) at positive intensity. |
| [Finding](#finding) | [Fields](../../claims/Yin_C_G0987_v1.md#counts) | Equation (9) at critical intensity and fixed tolerance. |
| [Finding](#finding) | [Record regime](../../claims/Yin_C_G0987_v1.md#records) | Unit, power basis, degree and length conditions, pressure and ellipsoid. |
| [Finding](#finding) | [Length mass](../../claims/Yin_C_G0987_v5.md#statement) | Auxiliary law and first line of (2) at index one for every even critical length. |
| [Finding](#finding) | [Even powers](../../claims/Yin_C_G0987_v5.md#even) | Ellipsoid lower bound at full length and factorial normalization. |
| [Finding](#finding) | [Grid hypotheses](../../claims/Yin_C_G0281_v1.md#argument) | Nonzero algebraic integer and monic minimal polynomial. |
| [Finding](#finding) | [Norm grid](../../claims/Yin_C_G0281_v1.md#norm-grid-support-bound) | Cell separation and counts at the radii for signed sums. |
| [Finding](#finding) | [Interval entropy](../../claims/Yin_C_G0987_v3.md#statement) | Conditions for (4)–(5) and expected forward minimum entropy. |
| [Finding](#finding) | [Three masses](../../claims/Yin_C_G0987_v16.md#statement) | Spacing and success event in (1). |
| [Finding](#finding) | [Fixed margin](../../claims/Yin_C_G0987_v16.md#margin) | Three equally likely choices at one sixth. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0987_v17.md#statement) | Matrix and uniform interval hypotheses in (2). |
| [Finding](#finding) | [Progression rate](../../claims/Yin_C_G0987_v17.md#sharpness) | Critical lengths, growth conditions and grid comparison. |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease, monic irreducibility, units and eventual reciprocity. |
| [Finding](#finding) | [Critical pressure](../../claims/Yin_C_G0933_v136.md#statement) | Monic inputs, total measure, normalization and every finite length. |
| [Finding](#finding) | [Pressure limits](../../claims/Yin_C_G0933_v136.md#limits) | Order of the two length limits at fixed polynomial. |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0986_v1.md#count) | Polynomial hypotheses, degree root of the discriminant and power columns. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0986_v2.md#statement) | Definition of the logarithmic volume. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0986_v2.md#growth) | Upper bound of (1) for the ellipsoid estimate. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and complex multiplicities. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 in the record specialization. |
