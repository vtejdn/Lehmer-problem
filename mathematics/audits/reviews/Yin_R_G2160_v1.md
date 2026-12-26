---
author: Yin
---

# Horizontal levels of a trace polynomial and extrema of Salem powers

## Finding

At 2026-12-26T12:02 UTC I found no mathematical gap in the entire [C345 v954 candidate](../../claims/Yin_C_G0345_v954.md#statement) at its stated scope.
I checked the working file through the final paragraph, SHA-256 `EC11265242ADBDFB2CE97D3EFCAE2096C97D9C4667E7E8EBC6BE8287F35741DC`.
The global and local bounds, the restricted positive gap, the uncorrected power estimate, the qualitative corrected assertion and both uniform extrema counts follow.
The argument proves the sufficiency of a bounded local sum on suitable strict records and leaves the existence of that bound open.

Sheng Yin is the human author of this record.
I was the separate Codex reviewer in a fresh context and had no part in developing or repairing the proof.
I received the fixed input, scope, human requirements and startup facts, without proposer dialogue or defenses.
I formed my initial findings from the candidate and the mathematical inputs before consulting dependency decisions, source inspection evidence and earlier review findings.
This is an independent proof review of this intermediate result only.

### Derivative selection and the number of pieces

Reciprocity pairs the terms of the Laurent polynomial \(X^{-g}P(X)\), and the recurrence gives an integral trace polynomial with leading coefficient one.
For a real nonzero level the roots of \(T\) form a multiset invariant under conjugation.
First assume there is a real root in \([-12,12]\).
If a real root lies in \([-2,2]\), every gap has such an endpoint, including when the only root there is \(2\) or \(-2\).
Otherwise a real root in \([-12,12]\) lies within \(14\) of every point of the single gap of length four.
Thus a real root contributes at least one to every scaled even derivative sum in (5).

Count each copy of a nonreal root separately.
Each member of \(Z\) costs at least \(1/4\) in \(M\), including at distance exactly \(2h\).
For a remaining root put \(w_z=h^2/\operatorname{dist}(z,I)^2<1/4\).
Its absolute contribution is at most \(w_z^k\le 4^{1-k}w_z\), so the entire remainder costs at most \(M/(4(1+M))\) for \(k\ge k_0\).
The near sums are real by conjugation.
If the first \(b+1\) were strictly negative, the exponential in the formal identity would have positive coefficient in degree \(b+1\), since the term \(-p_{b+1}/(b+1)\) is positive and all products of lower coefficients contribute nonnegatively.
The product has degree at most \(b\), including repetitions.
A zero power sum suffices, and for \(b=0\) the first sum vanishes.

The common denominator for each sum has no real zero.
The number of cuts from all nonzero numerators is at most
\[
  \sum_{l=1}^{b+1}2k_0lb=k_0b(b+1)(b+2)\le K^3 .
\]
An identically zero sum works throughout.
Otherwise the signs on any one of the at most \(1+K^3\) open pieces are fixed, so the pointwise choice gives one order \(r=2k_0l\le2K\) on the whole piece.
Each factor contributes \(-(r-1)!\operatorname{Re}((t-z)^{-r})\) to \(f^{(r)}\).
All other real contributions to the negative derivative are positive, giving \(-f^{(r)}\ge 3(r-1)!/(4h^r)\) without a separation constant.

### Sublevels and the two singular endpoints

If the sublevel set in a piece has length \(s_0>0\), at most \(r\) intervals of radius \(s_0/(4r)\) cover at most \(s_0/2\) of it.
Thus one can choose \(r+1\) nodes successively with at least this separation.
The \(r+1\) ordered nodes therefore have interpolation denominators of modulus at least \((s_0/(4r))^r i!(r-i)!\).
Their closed span stays in the same piece even if the sublevel set is disconnected.
Rolle's theorem and \(\sum_i\binom ri=2^r\) give
\[
 \frac{3(r-1)!}{4h^r}\le v(8r/s_0)^r,\qquad
 s_0\le 8rh\left(\frac{4v}{3(r-1)!}\right)^{1/r}.
\]
For \(0<v\le1\) we have \(v^{1/r}\le v^{1/(2K)}\).
Summing and using \(h/|I|\le7/2\) gives (6).

In the comparison of the two one-sided weights with the arcsine density, the factor \(\sqrt{2-t}+\sqrt{2+t}\) lies between \(2\) and \(2\sqrt2\).
For a subset of length \(y\) of an interval of length \(w\) starting at distance \(a\) from a singular endpoint, the integral of the decreasing weight is maximized on the first \(y\) units.
For \(0<y\le w\) its mass ratio is at most
\[
 \frac{y}{w}\frac{\sqrt{a+w}+\sqrt a}{\sqrt{a+y}+\sqrt a}
 \le \sqrt{y/w},
\]
since \((a+w)y\le(a+y)w\).
This includes \(a=0\), and null sets stay null.
The square root acts on the full bound (6) in \(I\), giving the prefactor \(D=C(1+K)^2\) and exponent \(1/(4K)\).
With \(D\ge1\) and \(v=e^{-u}\), integration of the conditional probabilities gives the bound
\[
 \int_0^\infty \min(1,D e^{-u/(4K)})\,du=4K(1+\log D).
\]
Since \(b\le4M\) and \(k_0\ll\log(2+M)\), this is \(O(\Phi(M))\), also for \(M=0\).
The matching level is null by the sublevel estimate as \(v\downarrow0\).
Since \(1-e^{-y}\ge y/2\) for \(0<y\le1\) and \(1-e^{-y}\ge1-e^{-1}\) for \(y\ge1\), the logarithmic loss is bounded by an absolute constant plus \(\log^-|f|\).
Integrating the nonnegative tails of the latter and restoring the factor \(\nu(I)\) gives (7) even at tangencies.

### Comparison and distant intersections

On the circle the monomial has modulus one and the two branches of \(2\cos\theta\) give the specified arcsine probability.
The pointwise loss follows from \(\bigl\lvert |T|-|c|\bigr\rvert=\max(|T|,|c|)(1-e^{-|f|})\).
The comparison with v90 uses this pointwise inequality alone.
The earlier curvature estimate requires circle roots and is unnecessary here.
The negative part costs at most \(\log^-|c|\) plus the loss in (7).
The gap probabilities sum to one, and \(\Phi\) is increasing with \(M_I\le s\).
Thus the bound for \(H(P)=\mu+\int\log^-|Q|\,d\nu\) incurs no factor for the number of gaps and no cost for large \(|c|\).

Suppose now that all real roots of \(T\) lie outside \([-12,12]\).
On either exterior ray with \(n>0\) roots at \(d\) distinct points, \(n-d\) derivative zeros are inherited and Rolle gives \(d-1\) more strictly between points.
An empty side costs nothing.
This gives at least \(g-s-2\) exterior zeros of \(Q'\) beyond radius \(12\).
Each quadratic contributes \(\log|\beta_i|\) to \(\mu\), even for a repeated root at \(1\) or \(-1\).
The identity \(\lambda_i=\beta_i+\beta_i^{-1}\) gives \(|z-\lambda_i|\le(|z|+2)|\beta_i|\).
In each product-rule term the omitted \(|\beta_i|\) is at least one, proving the bound \(g3^{g-1}e^\mu\) on the circle.

I checked the nonzero-center hypothesis of Jensen's formula here.
For example \(Q=t^2-2,\ c=-3\) gives no real intersection and \(Q'(0)=0\).
The polynomial \(z^{g-1}Q'(1/z)\) has center value \(g\), the same circle mean of the log modulus by inversion, and one interior zero for each exterior derivative zero with the same multiplicity.
This gives the stated exterior-root form directly, including \(g=1\) and any zero roots of the derivative.
Consequently \(g\log4\le(s+2)\log12-\log3+\mu\).
The bound \(4^g e^\mu\) on the trace interval now gives (1) since \(\Phi(s)\ge(1+s)\log^2 2\).

### Integer pairs, powers and corrections

Along a hypothetical sequence with \(\mu\to0^+\) satisfying the cost and level hypotheses, eventually \(\mu\le1\).
Either cost bound and \(|c|\ge\delta\) give one fixed upper bound on \(\|\log|P|\|_1=2H(P)-\mu\) depending only on \(\delta,B\).
Both members of \((P,1)\) are integral with constant term one, and their combined measure is \(\mu\).
Thus the threshold in C147 v198 (1) is fixed before passing to sufficiently late indices.
The integral exponents of bounded absolute sum have finite support.
The resulting signed sum of integrable binomial logarithms has mean zero, contradicting positivity even with cyclotomic multiplicities.

Write \(n_j\) for the number of copies of the \(j\)-th full power.
Each full power preserves inversion symmetry and the product of the roots, which is one.
Its coefficients are integral symmetric polynomials in the original roots and hence integers.
All occurrences survive in the numerator, so
\[
  \mu=\mu_0\sum_j j n_j,\qquad
  h(P,1)=H(P),\qquad a=\min\{j:n_j>0\}.
\]
There are no zero or torsion roots and no denominator cancellation.
C147 v206 (1) takes base measure \(\mu_0\) on the left and \(1+H(P)\) in the innermost exponent.
Substitution gives (3) with one absolute change of constant, independently of collisions, multiplicities and levels.

For any monic reciprocal cyclotomic product \(F\) of even degree with constant term one, \(PF\) remains in the class of (1).
The corrected height is \(h(PF,1)=H(PF)\) and \(m(PF)=\mu\).
The removal assertion used by v206 applies to the coprime nontorsion parts \(P,1\) and corrections \(F,1\), allowing the constant member.
A bounded corrected height on any subsequence bounds the uncorrected logarithmic norm and hence \(H(P)\) there.
This contradicts v206 (1) when \(\mu_0\to0^+\).
With bounded \(\mu\) and \(|c|\ge\delta\), a bounded subsequence of the corrected nonreal counts would give exactly such a bounded height by (1) for \(PF\).
This reasoning gives qualitative divergence and uses the tower bound only before correction.

### Salem powers and the remaining implication

Galois transitivity gives all fibers of the power map on the Salem conjugates the same cardinality.
The unique exterior occurrence forces that cardinality to be one at every exponent.
A conjugate powering to \(1\) or \(-1\) would force torsion.
Equal traces identify only equal or inverse values, giving simple real trace roots, one above two.
The \(g-1\) intervening critical points exhaust the degree of the derivative and are simple.
Each outer interval contributes one crossing for any level of its sign, by strict monotonicity and growth at infinity.
Each bounded gap of the chosen sign loses two real solutions precisely when the level magnitude strictly exceeds its extremal magnitude.
At equality the critical root is double.
At a sufficiently small level of either sign each simple zero supplies a crossing, accounting for all \(g\) roots.
Hence \(s(\delta)\) equals twice the number of local maxima with values in \((0,\delta)\), and \(s(-\delta)\) equals twice the number of local minima with values in \((-\delta,0)\).
No common small starting level is needed.
If uniform divergence failed, a subsequence would have one fixed sign and a bounded count for some choices \(1\le j\le A/\mu_0\).
Then \(j\mu_0\le A\), fixed \(\delta>0\) and bounded \(\Phi(s)\) would bound \(1/\mu_0\) in (3).

The strict-record implication uses only attainment at bounded degree and the reduction to even reciprocal minima.
Under failure of the unrestricted gap, finiteness at each bounded degree below multiplicative measure two forces infinitely many strict decreases to zero.
Removal of any zero root or selection of a positive-measure proper factor contradicts strict decrease.
After a sign change the minimizers are monic, and eventually Smyth's strict threshold gives reciprocity.
There are no inversion fixed points, so the degrees are even.
An applicable bounded local sum at levels bounded away from zero on a subsequence would contradict the restricted gap.
Concentration alone gives no such estimate, since \(N\) nonreal roots within \(h_I\) of one gap already cost at least \(\nu(I)\Phi(N)\).
The candidate establishes neither such an upper bound nor the existence of a shrinking sequence.

### Evidence and limits

I accept the centered formula (1.2) in Hay59, TIFR electronic edition, Part I §1.2, printed pp. 1–4, using the recorded real log modulus, integrable boundary zeros and sign of the interior sum.
I used the centered corollary as documented in the source unit, which flags a defective electronic theorem display.
For the record reduction I accept Smy71, published edition, p. 169, with \(e^{m(P)}<\theta_0\) for the monic irreducible minimum and the exclusions of zero and one.
The coefficient lemma endpoint noted in the source inspection does not enter this use.
I reused both source inspections without a new audit of the originals.

I checked the fixed selections and relevant reasoning and bindings of the earlier reviews at the interfaces below.
The mathematical texts before assessment in C147 v198, C147 v200 and C933 v35 match the respective candidate digests in R1472, R1474 and R1890.
For C147 v206 the corresponding digest agrees with R1486 after omitting only the added MP10 attribution sentence at line 83, whose congruence and parameters R1486 itself identifies.
The statements and arguments used here are unchanged.
I found no missing source support at these interfaces.
This review relies on those fixed results within their checked scopes and does not repeat the full transitive audits or make an adoption decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v954 theorem](../../claims/Yin_C_G0345_v954.md#statement) | All hypotheses, trace normalization, (1)–(3), both gap criteria, full products, corrected divergence and simultaneous Salem assertions. |
| [Finding](#finding) | [Selecting a derivative](../../claims/Yin_C_G0345_v954.md#derivatives) | Gap scales, the near multiset, (4), power sums, all cuts and the uniform signed bound (5). |
| [Finding](#finding) | [Arcsine sublevels](../../claims/Yin_C_G0345_v954.md#sublevel) | Separated nodes, Rolle on one piece, (6), both endpoint weights and integration in (7). |
| [Finding](#finding) | [Comparison and distant roots](../../claims/Yin_C_G0345_v954.md#comparison) | Pushforward, cancellation loss, both costs, quadratic factors, multiplicities on both rays and Jensen for the derivative. |
| [Finding](#finding) | [Arithmetic consequences](../../claims/Yin_C_G0345_v954.md#gap) | Norm bound, comparison threshold, uncorrected tower and subsequence argument after correction. |
| [Finding](#finding) | [Extrema for every power](../../claims/Yin_C_G0345_v954.md#extrema) | Uniform fiber size, simple real traces, tangencies, outer intervals, both signs and the entire exponent range. |
| [Finding](#finding) | [Remaining question](../../claims/Yin_C_G0345_v954.md#scope) | Sufficiency of a bounded applicable sum along record subsequences and the missing upper estimate. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2, (1.2), center condition, signs and integrability for the polynomial, reversed derivative and binomials. |
| [Finding](#finding) | [C345 v90 hypotheses](../../claims/Yin_C_G0345_v90.md#statement) | Circle-root hypothesis of the comparison result only. |
| [Finding](#finding) | [C345 v90 curvature](../../claims/Yin_C_G0345_v90.md#curvature) | Scope of the earlier angular argument for comparison only. |
| [Finding](#finding) | [C345 v90 cancellation](../../claims/Yin_C_G0345_v90.md#integral) | Reverse triangle inequality at fixed modulus, without importing the earlier occupation estimate. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Equation (1) with a fixed circle norm bound and the constant-one pair, including finite signed exponents. |
| [Finding](#finding) | [C147 v198 pair](../../claims/Yin_C_G0147_v198.md#pair) | Checked the input normalization and constant-one hypotheses in the comparison proof. |
| [Finding](#finding) | [C147 v198 initial segment](../../claims/Yin_C_G0147_v198.md#block) | Fixed rank and scale in the proof of (1), with no such restriction on its conclusion. |
| [Finding](#finding) | [C147 v198 finite support](../../claims/Yin_C_G0147_v198.md#damping) | Scope of the contradiction excluding infinite expansion in (1). |
| [Finding](#finding) | [C147 v206 power bound](../../claims/Yin_C_G0147_v206.md#powers) | Equation (1), positive multiplicities, complete root lists, reduced height, least exponent and base measure. |
| [Finding](#finding) | [C147 v206 surviving factor](../../claims/Yin_C_G0147_v206.md#least) | Monic units, repetitions and the reduced pair including a constant denominator. |
| [Finding](#finding) | [C147 v206 prime powers](../../claims/Yin_C_G0147_v206.md#backwards) | Scope of the least-index bound and the added congruence attribution in the reviewed text. |
| [Finding](#finding) | [C147 v206 degree count](../../claims/Yin_C_G0147_v206.md#counts) | Dependence of the three exponentials on the uncorrected height alone. |
| [Finding](#finding) | [C147 v206 corrections](../../claims/Yin_C_G0147_v206.md#corrections) | Qualitative control from corrected pair height with a numerator correction only. |
| [Finding](#finding) | [C147 v200 removal](../../claims/Yin_C_G0147_v200.md#removal) | Hypotheses and separate logarithmic norm bound used in v206 for the pair with denominator one. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment and extraction of a shrinking sequence of even reciprocal minima under gap failure. |
| [Finding](#finding) | [Smy71 strict threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, multiplicative normalization and positive reciprocity for the record reduction. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Recorded inspection of pp. 169–175 and the qualification of the auxiliary lemma. |
| [Finding](#finding) | [Smy71 scope](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Exclusion of the endpoint and the reduction to an irreducible nonzero unit. |
| [Finding](#finding) | [C345 v90 decision](../../claims/Yin_C_G0345_v90.md#decision-circle-shift-integral-reviewed) | Fixed scope distinguishing the comparison from the current proof. |
| [Finding](#finding) | [C147 v198 decision](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons) | Selection of (1) and R1472. |
| [Finding](#finding) | [C147 v206 decision](../../claims/Yin_C_G0147_v206.md#decision-all-signed-powers) | Selection of (1), torsion corrections and R1486. |
| [Finding](#finding) | [C147 v200 decision](../../claims/Yin_C_G0147_v200.md#decision-remove-corrections) | Selection of separate removal and R1474. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record reduction and R1890 only. |
| [Finding](#finding) | [R562 v90](Yin_R_G0562_v90.md#circle-shift-loss) | Earlier finding and bindings on arc curvature and the pointwise cancellation comparison. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Fixed comparison theorem, multiplicities, normalization and finite support conclusion. |
| [Finding](#finding) | [R1486](Yin_R_G1486_v1.md#finding) | Full multisets, absolute constants in (1), congruence attribution and the qualitative correction interface. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | Separate removal with unrestricted corrections and the constant member allowed. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Attainment, strict decrease, reciprocity threshold and even degree in the record argument. |
