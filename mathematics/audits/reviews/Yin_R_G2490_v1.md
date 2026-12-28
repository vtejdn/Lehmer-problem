---
author: Yin
---

# Independent review of paired sign changes and omitted boundary poles

<a id="finding"></a>
## The signed multiplier and its positive factor

At 2026-12-28T11:15 UTC I completed an isolated independent review for Sheng Yin of C961 v8 (1)–(6) and v9 (1)–(5), including both seed applications.
I had no role in developing either proof.
I formed and reported my initial findings from the two texts and necessary mathematical inputs before consulting prior assessments or reviews, without access to the development discussion.
I then checked the exact seed construction, the selected input decisions and the evidence for the two arithmetic estimates.
I verified that the only changes to the first v8 text clarified that a paired point can lie on the circle and that the common-sign observation concerns remaining simple poles.
The SHA-256 digests before assessment are `789FD16887E184E9F8A9210777233F15D8676A31AB060BAD91DE1BCCB666E576` for this clarified v8 and `FA20E6B7147A6D8167334E69F579A83CC36F0A064E9CB3E66AFF1B51AF802AD7` for v9.
I find both arguments valid throughout their stated ranges.

### Pairing and cancellation

In the angular coordinate \(u\), the leading coefficient of \(F\) is \(\gamma_\xi/i\), since the real part stays bounded.
The multiplier must supply at least \(m_\xi-1\) zeros there to reduce the order to one.
The prescribed ratio of side signs is \((-1)^{m_\xi-1}\), and the gap insertions account for the remaining changes.
The product of all sign ratios is one, including for the gap returning to a single pole.
With no retained poles the sign is free.
For simple retained poles the list has precisely one entry per cyclic change, including zero changes for a constant sign.

Either consecutive pairing in a common traversal gives \(\sum h\le\pi\).
Writing \(t=\Re(z\bar w)\), the two inequalities for \(|\cos h-t|\le\cosh h-t\) follow from \(\cos h\le\cosh h\) and \(2t\le2\le\cosh h+\cos h\).
Both logarithmic means vanish by applying the centered circle formula to the linear factors with constant term one, including boundary zeros.
When \(h=0\) the denominator already has the required double circle zero.
When \(h=\pi\) the two endpoints also coincide and the numerator has a double zero at the antipode of \(w\).

The v6 prediction estimate permits arbitrary nonzero closed-disk nodes with repetitions, because separating radii keeps the projections fixed and monic divisibility passes to the limit.
Adding the paired nodes raises the total logarithmic radius by at most \(\pi\).
If \(a>0\), the reserved length \(\lfloor(L-M)/2\rfloor\) exceeds \(a\) and is comparable to \(L-M\), so the individual factors restore every deleted order at cost \(O(a^2/(L-M))\).
With \(a=0\) the whole length is available.
In both cases the prediction length is greater than \(M\) and at most \(2M\), and the retained list must have size less than \(M\).
Reality pairs each interior zero with its reciprocal conjugate, and each required boundary order was doubled.
Consequently division by all \(B_\alpha\) leaves the required actual pole orders even at coincidences and gives a nonnegative quotient on the circle by continuity.
Replacing the factors preserves both extreme Laurent exponents and increases \(\Gamma\) by at most \(\sum h\).
The quotient cannot reverse a sign.
If the coefficient of \(u^{m_\xi-1}\) in \(W\) is \(d\), then \(1-e^{iu}\sim-iu\) gives \(c_\xi=d\gamma_\xi\ge0\) at each retained pole, with zero allowed.

### Sampling and transfer

For any positive measure of mass at most \(v/L\) per arc of length \(1/L\), convolution with \(2K_{2L}-K_L\) bounds the integral of \(|W|\) against that measure by \(O(v)\int|W|\,d\sigma\).
Indeed the kernel has Fourier coefficient one at every frequency \(|k|<L\), and the two intervals at distances between \(j/L\) and \((j+1)/L\) cost \(O(v/(1+j^2))\) together.
This proves v8 (3) without separation.

The lower exponent of \(W\) is at least \(1-L\), so terms of \(F\) from degree \(L\) onward contribute only positive powers.
Thus \(|V(0)|\le A_L\) when \(\int|W|\,d\sigma\le1\), and the transform of \(\overline T\,d\sigma\) with its constant removed gives precisely \(U^\dagger\).
The correction \(-U+U^\dagger\) has zero real part on the circle.
The polynomial term of the centered transform has real part \(W/2\) by Fourier expansion, and its atoms give the required principal parts.
The residual real part vanishes by the maximum principle and the imaginary constant is fixed at zero.
Evaluating at zero and adding twice the negative mass bounds \(\sum|c_\xi|\) by \(1+2A_L+2\sum_{\xi\in O}|c_\xi|\).
The complex measure estimate follows on each smaller circle by splitting into four positive measures and taking the principal square root of each nonzero transform with positive real part.
Fatou's lemma applies off finitely many singularities, and \(|U|=|U^\dagger|\) there.
Concavity gives the normalized logarithmic bound, while \(\int\log^+|W|\le\log 2\) controls the cost of division.
The additive constants are absorbed by \(L/(L-M)\) in v8 (1).

### Arbitrary omitted masses

In v9, \(q=1+\lfloor(L-M)/4\rfloor\ge\delta L/4\) and \(2(q-1)\le s\).
The sine bound near zero and geometric sum bound elsewhere give \(\int K_q^2\asymp q\).
Scaling the resulting fourth-power decay gives the claimed second moment since \(L/q\le4/\delta\), also for \(q=1\).
Convolution with this probability kernel preserves strict positivity of \(1/D\) and Jensen's inequality charges at most \(J_B\) once.
The triangle inequality gives \(1/D(y)\le(1+L\|x-y\|)^2/D(x)\), so the moment estimate yields the pointwise upper bound for \(W_1\).
On an arc \(I\) of length \(1/L\) the resulting mass is at most \(C_\delta\rho(I)/(1+L\rho(I)/(4B))\).

The shorter length \(L'=L-s\) satisfies \(L'/2\le M<L'\) and \(4a\le L'-M\).
The v8 construction at that length uses no omitted mass bound.
Multiplication by \(W_1\) keeps the degree below \(L\), the signs unchanged and the absolute mean at most one.
Sampling \(W_0\) against \(W_1\rho\) at length \(L\) now costs \(O_\delta(B)\).
The transfer therefore works with the original \(A_L\le B-1\), and the two logarithmic costs add, giving v9 (1) with coefficient one on \(J_B\).
Integration of \(L/(1+L\|x\|)^2\) gives at most two, proving the total mass bound by Jensen's inequality.

### Integral series and the two seeds

Factoring the rational function gives radial convergence of \(\log|bF|\) in \(L^1\).
For each boundary factor one may rotate and use \(|1-re^{iu}|^2\ge r|1-e^{iu}|^2\), while each factor with a root off the circle has a continuous log modulus near the circle.
Taking the positive part is Lipschitz.
For either normalization \(B\), along radii sufficiently close to one the characteristic of \(bF\) is thus bounded by \(1+g+\log(bB)+\int\log^+(|F|/B)\,d\sigma\).
Its poles have unchanged multiplicities.
For positive small \(g\), C147 v288 (5) with this bound gives both versions of (4) after taking two logarithms and using \(L-M\ge\delta L\).

For the reciprocal output the two summands have equal modulus on the circle, giving the required real part wherever the quotient is regular by continuity.
The delay leaves exactly the stated prefix, and the original integral denominator with constant term \(\pm1\) gives integrality before cancellation.
A surviving disk pole gives \(0<g\le\mu\) by the root formula.
With bounded \(b,A_L,V_L\), the divergent double logarithm absorbs the bounded terms for \(|Z|<M\).
For \(|Z|\ge M\) the full circle gives \(M^2\), accounting for the minimum in v8 (5).

Both standard seeds have constant term \(\pm1\), degree \(n+1<2n\) and output \((z+1)P\) for the monic irreducible reciprocal integer polynomial \(P\) of positive measure.
No conjugate of a root of \(P\) cancels, even when the extra factor cancels, so \(g=\mu\), \(A_{n+1}=1\) and all surviving boundary poles are simple.
Each root of \(P\) is a nontorsion unit and the whole orbit consists of poles of \(1/P\).
The reduced degree and orbit size are both \(2n\), and at most \(2n+2\) terms suffice.
C147 v158 (1) gives \(\mu\gg n^{-3}\), hence \(\log\log(1/\mu)\ll\log(2n)\) as \(\mu\to0^+\).
With no deletions the occupancy sum is bounded by the square of the list size by disjointness.
That size is \(r\) plus half the number of cyclic changes, giving v8 (6) for bounded \(V_L\).
In v9 take \(B=2\), \(M=\lceil L/2\rceil\) and \(\delta=1/4\).
For the allowed total mass, \(J_B\le\log 2+c\log\log(1/\mu)\), so choosing \(c>0\) below half the reciprocal of the fixed implied constant in (4) suffices uniformly over the omissions.
If the list has size at least \(M\), the degree bound already implies v9 (5).
There are at most \(2n+1\) boundary poles, which justifies the individual cutoff.

### Evidence and limits

I found no unresolved source issue in these arguments.
I used the recorded edition and passage checks for the centered circle formula, the measure convention and the names and normalizations of the kernels.
The sampling and smoothing estimates follow directly from the displayed formulas.
I used the established arithmetic inputs within the scopes checked in R1412 and R2488, without repeating the underlying width and subtorus proofs or reviewing original literature proofs anew.
This review covers the two intermediate claims and their direct interfaces.
It supplies necessary conditions on a shrinking sequence and does not establish a uniform gap or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v8 motivation](../../claims/Yin_C_G0961_v8.md#origin) | Comparisons with the two multiplier tests and the closed-disk qualification. |
| [Finding](#finding) | [v8 list](../../claims/Yin_C_G0961_v8.md#list) | All rational inputs, simple omissions, multiplicities, gap choices, pairings and cyclic counts. |
| [Finding](#finding) | [v8 estimate](../../claims/Yin_C_G0961_v8.md#bound) | All admissible lengths, deletions and occupancy hypotheses in (1). |
| [Finding](#finding) | [v8 replacement](../../claims/Yin_C_G0961_v8.md#replacement) | Both endpoints in (2), radial cost, Laurent divisibility, signs and orders. |
| [Finding](#finding) | [v8 transfer](../../claims/Yin_C_G0961_v8.md#transfer) | Weighted sampling (3), prefix, transforms and normalization in (1). |
| [Finding](#finding) | [v8 arithmetic](../../claims/Yin_C_G0961_v8.md#arithmetic) | Integral series, visibility, (4)–(6), both seeds and the Salem specialization. |
| [Finding](#finding) | [v9 motivation](../../claims/Yin_C_G0961_v9.md#origin) | Local versus averaged cost. |
| [Finding](#finding) | [v9 result](../../claims/Yin_C_G0961_v9.md#result) | Unrestricted simple omissions, ranges in (1) and the total mass bound. |
| [Finding](#finding) | [v9 factor](../../claims/Yin_C_G0961_v9.md#mask) | Degree and moment bounds, convolution, (2) and (3). |
| [Finding](#finding) | [v9 assembly](../../claims/Yin_C_G0961_v9.md#assembly) | Shortened length, original sampling scale, absolute mean and full proof of (1). |
| [Finding](#finding) | [v9 consequence](../../claims/Yin_C_G0961_v9.md#consequence) | (4) and (5), uniform choice of the exponent and individual cutoff. |
| [Finding](#finding) | [v6 arcs](../../claims/Yin_C_G0961_v6.md#statement) | Negative crossings and exact half-open occupancy convention. |
| [Finding](#finding) | [v6 prediction](../../claims/Yin_C_G0961_v6.md#prediction) | Arbitrary nonzero closed-disk nodes, length and logarithmic loss. |
| [Finding](#finding) | [v6 runs](../../claims/Yin_C_G0961_v6.md#runs) | Projected grid, radial charge and occupancy control. |
| [Finding](#finding) | [v6 upper determinant](../../claims/Yin_C_G0961_v6.md#upper) | Within-run cancellation and limiting multiplicities. |
| [Finding](#finding) | [v6 assembly](../../claims/Yin_C_G0961_v6.md#assembly) | Combining the retained and deleted occurrences at a fixed degree. |
| [Finding](#finding) | [v6 logarithmic estimate](../../claims/Yin_C_G0961_v6.md#logarithmic) | Nonpositive coefficients and correction by reflected negative powers. |
| [Finding](#finding) | [v7 signed test](../../claims/Yin_C_G0961_v7.md#signed) | Comparison with the sign freedom on the grid. |
| [Finding](#finding) | [v4 reciprocal output](../../claims/Yin_C_G0961_v4.md#statement) | Reversal, circle cancellation, delay and prefix. |
| [Finding](#finding) | [v4 separate factors](../../claims/Yin_C_G0961_v4.md#universal) | Orders, cost and degree for deleted nodes. |
| [Finding](#finding) | [v4 arithmetic](../../claims/Yin_C_G0961_v4.md#arithmetic) | Original integrality, surviving disk poles and radial convergence. |
| [Finding](#finding) | [C345 seeds](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Both choices in (9)–(10), degree, constant and possible extra common factor. |
| [Finding](#finding) | [C147 transforms](../../claims/Yin_C_G0147_v201.md#transform) | Positive pieces, square root mean and radial uniformity. |
| [Finding](#finding) | [C147 pole bound](../../claims/Yin_C_G0147_v288.md#poles) | (5) for integral Taylor germs with positive total pole mass. |
| [Finding](#finding) | [C147 term bound](../../claims/Yin_C_G0147_v158.md#bounds) | Full orbit, degree and term count for (1) on the reciprocal of the core. |
| [Finding](#finding) | [C147 compression](../../claims/Yin_C_G0147_v158.md#linear) | Span and support exponents in the term estimate. |
| [Finding](#finding) | [C345 width](../../claims/Yin_C_G0345_v186.md#statement) | Full-orbit interface of (2) in the compression proof. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Prior coverage of the term bound and its width input. |
| [Finding](#finding) | [R2488](Yin_R_G2488_v1.md#finding) | Prior coverage of the double exponential bound, including multiple poles. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula including logarithmic singularities on the circle. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and one-variable root formula. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | Fejér and de la Vallée Poussin kernel conventions in turns and reproduction. |
