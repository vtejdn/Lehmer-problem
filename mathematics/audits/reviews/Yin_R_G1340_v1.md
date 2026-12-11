---
author: Yin
---

# Review of the short-interval lower bounds for signed power comparisons

On 11 December 2026 at 00:57–00:58 UTC a reviewing agent for Yin independently examined the three mathematical sections prepared for G0147 v87.
The agent took no part in developing this argument and received the fixed text and direct inputs without development discussions, author explanations or prior review conclusions.

<a id="finding"></a>
## The full divisor congruence, common good indices and finite prediction determinants

### Arithmetic of the signed product

For each base \(\alpha\), multiplying \(1-\alpha^e z\) over the \(h\) solutions of \(z^h=e^{2\pi it}\) gives \(1-\alpha^{eh}e^{2\pi it}\).
Each boundary logarithm is integrable, including at circle roots, so the identity adds with signed multiplicities and \(hT_h f\) is the correctly centered powered logarithm.
The transfer operator is a contraction by the triangle inequality followed by the change of variables on the \(h\) disjoint arcs.

For \(p\mid s\) and \(p\nmid b\mid\operatorname{rad}(s)\), the integer \(ek/(pb)\) has valuation \(v_p(e)+v_p(s)-1\).
The full-power congruence therefore identifies the two reversed polynomials modulo \(p^{v_p(e)+v_p(s)}\), including when powered roots coalesce.
The cyclotomic inputs satisfy the same congruence with \(e=1\), allowing the sign required by normalization to constant one.
All these polynomials are units in the integral formal power series ring.
Their opposite Möbius exponents cancel the paired powers in its reduction modulo \(p^{v_p(s)}\), for either sign of the original multiplicity.
Combining the coprime moduli gives \(V\equiv1\bmod s\) coefficientwise.

Write \(H_*>1\) for the maximum root modulus of \(P\), which exists since \(P\) is monic with positive measure.
At the greatest occupied \(E\), only the combination \(e=E,b=1\) can produce a base of modulus \(H_*^{Ek}\).
Their multiplicities all have the sign of \(c_E\), so the quotient differs from one despite possible equal powered roots or shared factors.
Before cancellation its numerator and denominator have constant one and equal degree because full powering preserves the signed degree and \(s>1\).
Their combined logarithmic measure is \(k\mu W\sum_{b\mid\operatorname{rad}(s)}1/b=k\mu W A(s)\).
Multiplication by the formal unit \(D\) gives \(N-D\equiv0\bmod s\), making the first nonzero coefficient of \(N-D\) at least \(s\) in modulus.
In the cited coefficient bound, \(4\int\log\max(|N|,|D|)-2(m(N)+m(D))\) equals \(2\|\log|N|-\log|D|\|_1\).
That logarithmic difference has mean \(kM\prod_{p\mid s}(1-1/p)\).
After centering, division by \(k\) gives the left side of (1), and the coefficient term becomes \(s e^{-k\mu W A(s)}/(2k)=e^{-k\mu W A(s)}/(2r)\).
Subtracting the proper-divisor summands costs at most \(B(A(s)-1)\) and \(|M|\le W\mu\), proving (2) independently of the sign of \(M\).

### Uniformity on moving short intervals

For fixed cutoffs, emptiness in a prime interval is a periodic divisibility test.
The event \(r_{j-1}>\sqrt{Y_j}\) is periodic as well, because each valuation can be truncated when its prime power first exceeds the threshold.
Thus normalized counts on any interval of \(H\) integers converge to their residue-class probabilities with an error tending to zero uniformly in the starting integer.
The Chinese remainder theorem supplies independence for disjoint prime sets.
The expectation of \(\log r_{j-1}\) in the independent valuation model is \(\sum_{p\le Y_{j-1}}\log p/(p-1)\) by summing the geometric tails.
The prime-count estimate at modulus one gives \(O(\log(2Y_{j-1}))\) for this expectation by partial summation.
It also gives \(\sum_{p\le Y}1/p=\log\log Y+C_0+o(1)\), so the logarithm of the probability of an empty interval is \(-\log D+o(1)\) as its lower cutoff grows with \(D\) fixed.
The error from replacing \(\log(1-1/p)\) by \(-1/p\) is bounded by a constant times the tail of \(\sum_p p^{-2}\).

Markov's inequality at \((\log Y_j)/2=(D/2)\log Y_{j-1}\) gives probability \(O(1/D)\) for an excessive smooth part.
Intersecting this event with emptiness in the next interval costs \(O(1/D^2)\) by independence.
The probability of no empty interval is at most \((1-1/(2D))^J\).
For the moving large-prime tail the number of multiples of \(p\) in the actual interval is at most \(H/p+1\).
Summing with weight \(1/p\) bounds its average above cutoff \(Y\) by \(O(Y^{-1})+O(\log\log(3vX)/H)\).
The second error vanishes by the stated length assumption before taking the finite union over the chosen \(Y_j\).
No asymptotic for prime counts inside the short interval is needed.

Taking \(J=\lceil2D\log(8/\eta)\rceil\) leaves the first exception at most \(\eta/8\).
Increasing \(D\) controls \(J/D^2\), and increasing \(Y_0\) last controls the finitely many tail exceptions and the empty-interval probabilities.
All cutoffs then remain fixed as \(X\) grows.
For a surviving \(k\), the selected \(r\) contains all lower-prime powers, no intermediate prime divides \(k\), and the cofactor \(s\) is coprime to \(r\) and exceeds one since \(k\ge uX\).
Here \(A(s)\le2\) and \(B(A(s)-1)\le b_0/(8r)\) from the tail threshold and \(r\le\sqrt{Y_j}\).
The principal term of (2) is at least \(b_0/r\), and the remaining \(1/(2k)+W/X\) is eventually at most \(b_0/(4\sqrt{Y_J})\).
This leaves at least \(b_0/(2\sqrt{Y_J})\) on a fraction at least \(1-\eta\).
The good-index tests use the interval and caps alone, so the same indices work for all permitted \(P\), signed comparisons and cyclotomic corrections, with \(X=1/\mu\).
The lower endpoint \(u>0\) affects the eventual size requirement and need not enter this positive constant.

### Dyadic logarithms and every finite predictor degree

For \(P_2/P_1\) the weight cap is \(W=3\), the mean is \(\mu\), and \(g_k-k\mu=kT_k(g_1-\mu)\).
The almost-everywhere identity \((|P_k|^2+|P_{2k}|^2)/2=|P_kP_{2k}|\cosh g_k\) gives \(2L_k=3k\mu+\int\log\cosh g_k\), retaining multiplicities.
Using \(|x|\le\log\cosh x+\log2\) and the triangle inequality gives \(\|g_1-\mu\|_1\le2L_1-2\mu+\log2\).
At each good index \(\|g_k\|_1\ge ck-k\mu\), which inserted in the same identity proves (4).

The polynomial weight is positive almost everywhere and its logarithm is integrable, even when the two polynomials share circle zeros.
The finite Gram ratio is the minimum weighted squared norm under \(V(0)=1\), including degree \(N=0\) with denominator determinant one.
Jensen bounds each squared norm below by \(\exp(\int\log w_k^2+2m(V))\ge2e^{2L_k}\).
The logarithm cancels the \(-\log2\) in (4), proving (5) for every \(N\) at the same good index and hence for \(N=(\deg P)^2\).
Real integral coefficients give integer Gram entries by coefficient autocorrelation.
The full lists need no degree condition for these inequalities, and degree preservation gives the minimal-polynomial interpretation in the indicated descent.
For fixed \(t>0\), an interval centered at \(t/\mu\) of length \(\lceil(\log\log(3/\mu))^2\rceil\) lies eventually in a fixed positive window and satisfies the length hypothesis.
Its measure-coordinate error has the size stated in the claim.
This gives the asserted alternatives on any hypothetical shrinking-measure sequence, with the density estimates applying on every subsequence with a common cap on \(L_1\).
The review supports (1)–(5) at the displayed scales and quantifiers, with boundedness of \(L_1\) an explicit hypothesis of the dyadic density estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Short intervals and dyadic rates](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed Möbius comparison](../../claims/Yin_C_G0147_v87.md#row) | Nonconstant quotient, complete divisibility by \(s\), equal uncancelled degrees, centered logarithms and both constants in (1)–(2). |
| [Finding](#finding) | [Short intervals](../../claims/Yin_C_G0147_v87.md#density) | Finite-prime tests and independence, weighted tail on the moving interval, cutoff order, common good indices and cap dependence. |
| [Finding](#finding) | [Prediction determinants](../../claims/Yin_C_G0147_v87.md#determinants) | Dyadic centered rate, every finite degree, determinant normalization, centered windows and degree-preserving application. |
| [Finding](#finding) | [Full-list transfer](../../claims/Yin_C_G0917_v7.md#transfer) | Averaging over powers with signed rational factors and integrable boundary logarithms. |
| [Finding](#finding) | [Full-list congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise \(p^{1+v_p(a)}\) modulus and reversal at each Möbius pair. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Same-degree constant-one polynomials, first discrepancy and the logarithmic \(L^1\) bound. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Fixed modulus one and partial summation for the two prime-weight estimates. |
| [Finding](#finding) | [Shrinking-window comparison](../../claims/Yin_C_G0917_v7.md#density) | Earlier density statement for comparison at \(k\mu\to0\). |
| [Finding](#finding) | [Dyadic logarithmic identity](../../claims/Yin_C_G0147_v58.md#limit) | Pointwise identity with \(\cosh\), averaged with full multiplicities. |
| [Finding](#finding) | [Finite prediction identity](../../claims/Yin_C_G0147_v77.md#determinant) | Positive Gram matrices, constant-one minimum and ratio of successive determinants. |
| [Finding](#finding) | [Power-preserving reduction](../../claims/Yin_C_G0911_v1.md#window) | Selection of reciprocal units preserving degree on hypothetical shrinking-measure sequences. |
