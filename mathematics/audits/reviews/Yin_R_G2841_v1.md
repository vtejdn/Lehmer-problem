---
author: Yin
---

# Independent review of odd dilations in C996 v1

## Finding

At 2026-12-30T09:21 UTC I found no mathematical gap in the entire [C996 v1 candidate](../../claims/Yin_C_G0996_v1.md#statement) with working-file SHA-256 `F8A56ADD0A624A395105F45AEBAF7CFDE5985C36EAE1A10005C46B8A9A0BD4B9`.
The finite bound, the conditional order of the full integral, (2a), (2b), (3) and the specialization under (4) hold with the stated quantifiers.
In particular (2b) answers the question about the weighted sum in C979 v12 for unrestricted offsets.
The assertion about the specialized arithmetic mean on shrinking records retains (4).

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in an isolated context with no role in developing or repairing the proof.
I received the fixed candidate, the assignment and startup facts, with no separate development discussion, defense or earlier review conclusion.
I formed my initial findings from the candidate, the cited mathematical bodies with assessment history withheld and the relevant local natural-language originals.
I then compared the source audits, fixed decisions and earlier findings at the interfaces below.
This review concerns an intermediate Claim and makes no Task decision.

### The stopping estimate and the large values

I checked Als26, arXiv 2612.03970v2, pp. 4–7, including the constants in Propositions 2.7 and 2.8.
With negative exponents in coefficient extraction, the candidate's positive synthesis gives \(\widehat F(n)=a(n)\), including at negative indices.
The half-line ending at the largest occupied index has squared mass \(N\) and error zero.
For this trigonometric polynomial the smooth real function \(\log(1+|F|^2/s^2)\) has absolutely summable Fourier series.
Expanding the analytic kernel in Definition 2.6 gives only nonnegative frequencies in the exponential, constant \(c_s=\exp(-H_F(s)/(2s))\) and squared boundary modulus \((1+|F|^2/s^2)^{-1}\).
Thus \(\|u_s-c_s\|_2^2\le1-c_s^2\le H_F(s)/s\), and \(\|u_s F\|_2^2\le sH_F(s)\) follows from \(v/(1+v)\le\log(1+v)\) for \(v\ge0\).

If \(H_F(s)<1/64\) and \(64\le s\le N\), the nonconstant convolution through the first index reaching squared mass \(s\) uses only earlier entries of squared mass less than \(s\).
Cauchy–Schwarz bounds its modulus by \(1/8\), even at a crossing caused by a single large coefficient.
Since \(c_s>1/2\), each nonzero integer entry leaves modulus greater than \(|a(n)|/4\), giving squared mass greater than \(s/16\) against the upper bound \(s/64\).
This also covers \(s=N\).
Integration against \(ds/s\) from \(N^{3/4}\) to \(N\) now gives at least \((\log N)/256\).
On the complement of \(E\) the bound \(\log(1+v)\le v\) costs at most \(N^{-1/4}K\log N\).
On \(E\), Tonelli and integration by parts give the upper bound \(\pi\int_E|F|\), with the boundary term \(s\log(1+y^2/s^2)\) vanishing at both ends.
Thus \(c=1/(512\pi)\) works eventually in (5), and the threshold defining \(E\) gives its stated measure bound.

### The signed progression input

I checked Als26b, arXiv 2612.39753v1, §§1–2 on pp. 2–5, against Als26 and the two local U001 records.
At 2026-12-30T09:44 UTC I reinspected the definition of \(F\) in the proof of Theorem 2.1 on printed p. 2 at 540 dpi and confirmed that I had missed the conjugation bar above the hat.
The paper prints \(F=\overline{\widehat a}\), so that \(\widehat F=a\), in agreement with the corrected Als26b audit.
With the two negative exponential conventions on p. 4 of Als26 and real coefficients \(a(n)\), this gives \(F(x)=\widehat a(-x)=\sum_n a(n)e(nx)\).
Reflecting both the transform and the comparison function preserves the comparison error and every \(H\)-integral.
The outer multiplier constructed for \(F\) has only nonnegative frequencies.
Multiplication by \(1-e(hx)\) then gives \(a(n)-a(n-h)\).
Since \(a\) is real, \(\widehat a(x)=\overline{F(x)}\) under the original convention, so even the pointwise absolute values agree.

The inverse proof needs to allow arbitrary integer multiplicities and control the squared error.
In Theorem 2.1 the comparison contributes at most \(2\) to the integral of the error term \(2t_0/(\nu x)\) against \(dx/x\).
Packing disjoint scale intervals inside \([t_0/\sqrt\nu,\sqrt\nu t_0]\) gives the indicated \(r\le t/l^2\) and \(s\ge l^2t\) with bounded \(H_F\) for fixed large \(l\) and \(\nu\to\infty\).
Dividing \(u_s\) by \(c_s\) gives the constant one in Lemma 1.1.
For the truncated product \(Y\) on p. 3, integrating the distribution function between \(r\) and \(s\) gives \(L=\|Y\|_1\ll_B\log l\) and the bound on \(\min(|F|,s)^2\) gives \(\|Y\|_2^2\ll_B l^3t\).
Before a difference sequence first exceeds squared mass \(t\), its integer entries have total absolute value at most \(t\).
The positive frequencies of the normalized multiplier therefore cost \(O_B(t/\sqrt s)\) in two-norm on the stopping half-line, with cutoff error \(O_B(\sqrt r)\) for a bounded number of differences.
This gives (2.1) there.

For \(y=\widehat Y\), the conjugate phase in the rendered Hölder test on p. 3 makes the pairing equal to \(\sum_{n\in S}|y(n)|\).
Every remaining set of more than \(t/l^4\) large coefficients thus has energy \(\gg_{B,l}t^3\) and size \(O_{B,l}(t)\).
I verified the use of Tao08, arXiv math/0601431v3, Example 2.3, Lemma 3.2, Definitions 3.8 and 4.1 and Theorem 5.4(i) to (iv) on pp. 4–5, 7, 9 and 17–18.
Counting measure on \(\mathbb Z\) identifies the squared convolution norm with the required energy.
In the notation of Tao08, a translate of \(H\) covers \(\gg_{B,l}t\) points, with \(|H|\ll_{B,l}t\) and \(H+H\subset X+H\) for bounded \(X\).
Adjoining zero to both sets preserves this inclusion.
Adding the symmetric translate set \(\{0,x,-x\}\) to \(H\) then gives a symmetric covering set \(V\) with polynomial growth by \(nH\subset(n-1)X+H\).
If two enlarged sets overlap up to translation on a positive fraction of \(t\) along a subsequence, Ruzsa's inequality with that intersection in the middle gives \(|V_i+V_j|\ll_{B,l}t\).
The sum retains a bounded translate description since \(H_i+H_j\) has covering set \(X_i+X_j\).
This contradicts minimality of the cover and proves uniformity in the translate in (2.2).

The cutoff \(\chi_j\) is one on \(V_j\) and its Fourier norm is at most two by the doubling choice and Cauchy–Schwarz.
The squared cutoff error is at most \(2L\gamma t\), so choosing \(\gamma>0\) sufficiently small for fixed \(B,l\) leaves a coefficient of \(Z_j\) of modulus at least \(1/(2l)\).
By (2.2) each convolution for \(\psi_i\psi_j\) has \(o(t)\) summands for \(i\ne j\), giving squared two-norm \(o(1/t)\) since each phase multiplier has squared norm \(O_{B,l}(1/t)\).
The pointwise inequality for the sum of the moduli follows by squaring and using \(|\psi_j|^2\le2|\psi_j|\).
Pairing with \(Y\) gives \(\sum_j\|Z_j\|_1\ll_B\log l\), hence \(O_B(l\log l)\) sets and \(O_B(1)\) large indices in \(J\).

Sampling with density \(|Y|/L\) gives squared error at most \(L^2/M\) per coordinate for \(M\) samples when \(J\) is nonempty.
The pigeonhole step on \(3V_i'\) controls both translates in a difference, since \(V_i'-h\subset3V_i'\) for \(h\in G_i-G_i\).
Conditioning on the other shifts and using (2.2) gives probability \(o(1)\) of hitting a different enlarged set per frequency.
Summing with weights \(|y(n)|^2\) gives expected squared error \(o(t)\), sufficient simultaneously for every sign choice with \(B,l\) fixed.
Outside \(V_j\) in \(V_j'\), the exceptional \(O(t/l^4)+o(t)\) coefficients cost \(O_B(t/l^2)\) in squared norm eventually since \(|y|\le L\).
The remaining small coefficients are bounded by their distance to the integer comparison.
For \(j\notin J\) Lemma 1.2 therefore costs at most the factor \(l^{1/2}\) on \(O_B(1+t/l^2)\).
This lemma allows a general \(L^2\) input by polynomial approximation in the integrated bound of Proposition 2.8, since both the half-line error and the one-norm converge.
The sign reversal uses \(\tau_{-h}\delta_h=-\delta_{-h}\), so translating a subset of the differences translates the stopping half-line exactly.
Summing over the translated sets and their complement bounds the crossing mass by \(O_B(t/l^2+t\log l/\sqrt l)\), impossible for large \(l\).
An empty \(J\) gives \(\|a\|_2^2\le t\) directly.

I checked the proofs on pp. 10–13 of Als26 that supply Lemmas 1.3 and 1.4 of Als26b.
In Propositions 2.16–2.18 selection from a least step \(q\) gives bounded \(Q/q\) and omitted coverage at most \(\ell/4+k\) on a constant run of length \(\ell\).
Each nonzero run therefore has length at most \(4(n+k)/3\) for support size \(n\), and the number of runs is bounded in terms of \(k\).
In Lemma 2.19, \(b=\lfloor m/(4\Lambda t)\rfloor\) gives overlap at least \(m/2\) for shifts in \(b(S-S)\) when the support size \(m\) is large.
After dividing by the gcd and reducing modulo the diameter, each residue of \(j\) differences has at least \(b-j+1\) lifts.
The bound \(32\Lambda t\) on their number of residues contradicts the disjoint translates along even partial sums of any shortest representation longer than the chosen odd \(j>128\Lambda/c\).
For small support the sum of absolute autocorrelations is at most \(m\|v\|_2^2\), so more than \(2m\) shifts suffice.

In Lemma 2.20 the mesh \(1/(64(1+|\mathcal D|))\) for the set of steps \(\mathcal D\) gives total rounding error at most \(1/64\) and bounded expected changes by summing the endpoint variations.
The \(1/32\) error threshold and the omitted coverage \(\ell/8+O(1)\) leave a good point on every ordinary block.
Variation at most \(1/32\) across adjacent ordinary blocks fixes their common integer value.
Extension over boundedly many exceptional blocks costs bounded pointwise error relative to the smoothed sum by (2.4).
The inclusion–exclusion formula represents the rounded sum of omitted terms with bounded complexity, leaving squared error \(O(t)\).
In Lemma 2.21 the good first shifts have cardinality at least \(rt/(2L)\) on the stated positive fraction of draws.
In the large support case independent conditional copies give expected intersection mass at least \(r^2/4\).
An intersection of size \(\gg t\) forces the least common multiple divided by either step to be bounded, so one fixed step works with positive probability.
This permits induction with an additional deterministic difference, uniformly in the step sizes.

The resulting \(O_{B,l}(t)\) squared error is eventually at most \(\nu t_0\).
For \(N>t\), integrality bounds the support of the approximation by \(O_{B,l}(N)\), so compression and subdivision give boundedly many terms of lengths at most \(N\).
For \(N\le t\) the empty sum suffices.
Finally if \(N\ge\nu^{3/\eta}\), there are at least \(\eta\log N/(4\log\nu)\) disjoint interiors of intervals of ratio \(\nu^2\) in \([1,N^\eta]\).
The total integral \(\pi\|F\|_1\) supplies one admissible interval for \(B=1+10\pi K/\eta\).
For smaller \(N\) at most \(N\) signed singletons suffice.
I therefore accept Theorem 2.2 at \(\eta=1/8\), giving squared error \(N^{1/8}\) as an upper bound and a term count bounded solely in terms of \(K\).

### The loss, overlap and harmonic sum

Parseval gives \(\|F-G\|_2\le N^{1/16}\), and \(G=0\) would cost \(N>N^{1/8}\) for \(N>1\).
A progression of length one allows any positive step.
For all other lengths the sine quotient and \(|\sin\pi y|\ge2\|y\|\) bound the modulus by \(1/(2\|y\|)\) off the integers.
Using the trivial length bound at and near integers, the integral is at most
\[
  2\int_0^{1/(2l)}l\,dy+2\int_{1/(2l)}^{1/2}\frac{dy}{2y}=1+\log l.
\]
The bound includes \(l=1\) and translation only contributes a phase.

For every positive integer \(q\), multiplication by \(q\) preserves Haar probability, so \(E_q\) has the same measure and carries the same mass of \(|F(qx)|\) as in (5).
Replacing \(F\) on the discarded set costs \(O_K(N^{-3/16}\sqrt{\log N})\) by Cauchy–Schwarz.
The part with distance above \(\Delta\) costs \(O_K(N^{-1/4}\log N)\) per progression.
On the remaining discarded part the nearest integer is unique since \(\Delta<1/2\), and changing the lift of \(x\) changes that integer by a multiple of \(q\).
For step \(b_i\) the part of \(E_q\setminus U_q\) with \(\|qb_i x\|\le\Delta\) lies over the noncoprime cells in the coordinate \(y=b_i x\).
After dropping the other restrictions, this coordinate is uniform for every positive integer \(b_i\).
Each cell in that coordinate covers the circle once under \(y\mapsto qy\), giving exactly \(\|D_{l_i}\|_1/q\) there.
This argument needs no independence of \(E_q\) and the cells.
The case \(q=1\) discards no cell.
Thus \(m\epsilon<c/4\) absorbs the total cell loss for large \(N\), leaving (7).
Only the upper estimate on the discarded integral uses the triangle inequality across terms, so repetitions, sign cancellations, common divisors and arbitrarily large frequencies are all allowed.

For fixed \(i\), reduced fractions with distinct denominators remain distinct modulo one and have circular distance at least \(1/(qq')\).
Their two radii have sum \(\Delta(q+q')/(qq')<1/(qq')\) throughout the stated range for large \(N\).
At a point each step can therefore account for at most one denominator, whence the overlap is at most \(m\).
For the primorial \(\Pi\), summing \(1/(1+j\Pi)\) gives at least \(\Pi^{-1}\log(1+R)\) by integral comparison, also for real \(R\ge1\).
For each prime \(p>L\), writing \(q=pu\) preserves the coprimality condition on \(u\) and gives the exact contribution \(p^{-2}H_\Pi(R/p)\) to the prime upper bound, including higher powers of \(p\).
Consequently at most half the harmonic weight fails the totient condition.
Every retained denominator is odd.
The sum of the retained functions \(1_{U_q}|F(qx)|/q\) is bounded pointwise by \(m\) times the maximum.
Equation (7) now gives the claimed \(cH_\Pi(R)\log N/(4m)\), with all choices independent of \(N,R\) and of the support.

### Limits and the C979 interfaces

Under the small norm hypothesis, \(R=N^{1/8}\) gives the lower order \((\log N)^2\).
Summing the individual integrals through \(N\) costs at most \((1+\log N)\|F\|_1\) and the whole remaining supremum is bounded by \(\lambda/N\le1\).
The supremum is measurable as a countable supremum.
For (2a), any bounded subsequence of the quotient forces a fixed norm constant there by \(q=1\).
Applying (1) at \(\min(R,N^{1/8})\to\infty\) contradicts that boundedness.
Since \(\lambda\le N\le\lambda^2\), this gives the first limit in (2b) by monotonicity.
I checked the Haar convention in Den09, arXiv 0905.0604v1, §1, and centered Jensen in Hay59, Part I, (1.2), printed p. 4.
A monomial shift preserves the integral, and the leading coefficient contributes its full logarithm in addition to the nonnegative root terms, including zero contribution at unit roots.
Thus \(m(S)\ge0\), which gives the second limit even for signed lists.

In C979 v12 the multiplicities in \(S\) are positive, so \(S(1)=\lambda\) and the two suprema coincide.
The positive frequency \(q\) of the logarithm of \(|1-e(y)|\) has coefficient \(-1/(2q)\) by the radial series in \(L^2\).
Subtracting its half-period translate and then shifting by \(dx\) gives \(-e(qdx)/q\) for odd \(q\).
Taking the countable supremum of the coefficient bounds on each fiber therefore gives \(h_2-\beta\ge\mathcal B_\infty(F)/2\).
For the cancellation bound the five groups have nonnegative real parts and total value at zero at most two.
The root formulas include the zero root, and centered Jensen on each regularized rational factor gives \(K_0=5\log(1+2/\sqrt5)\) by concavity.
The cleared logarithmic derivative divided by \(Y\) has constant term \(-2S\), so its measure is at least \(\log 2+m(S)\).
This ensures nonvanishing for every phase and absorbs the factor two in the mean.
The two quotient derivatives cost at most \(\log\lambda+2K_0\) for the integral of the logarithm of their maximum modulus.
Subtracting the loss gives precisely the lower bound in C996, uniformly even as the low factors vary.
After division by \(\log\lambda\) the subtracted terms are bounded and the first limit in (2b) proves (3).

For \(H>W\) the substitution is injective on the joint support since any collision forces the difference of the first exponents to be divisible by \(H\).
After phase cancellation the actual width \(w\) and count \(k\) satisfy \(w\le W\) and \(1\le k\le s\).
Width zero gives equality by powering, and two surviving terms give equality by the quotient character.
Otherwise C345 v161 applies after swapping variables with exponents \(H,1\).
I checked the fiber product, the derivative bound for a folded root at distance parameter \(D<1/(4w)\), and the normalization by Parseval.
The true distance is at most \(2D\), so the normalized specialized value is \(O(w\sqrt k D)\).
BS13, Theorem 2.1, printed p. 556, applies to the \(k\) distinct imaginary frequencies with absolute constant and exponential factor one.
The sublevel exponent \(1/(k-1)\) and regularization scale \(H^{-(k-1)}/(C_0w\sqrt k)\) give total excess \(O(wk/H)\) and fiber error \(O(wk\log(2H)/H)\).
This proves uniformity in the phase and the support for the error used here.
Under (4) it costs only \(O(1)\) in the normalized lower bound.

In the rotation test the signed ratio raised to \(l_j\) is \(b_j^{c_j}\), and coincident offsets add their positive multiplicities in \(S\).
Clearing by \(T\) gives \(C_{1,H}=TC\), \(m(T)=0\) and \(\beta=\mu\).
For shrinking records the reduction in C933 v35 excludes a degree drop for a power by the relative norm, since extensions over that power have equal moduli and give a smaller-degree positive competitor.
The eventual reciprocity threshold is the strict multiplicative inequality in Smy71, printed p. 169.
Degree preservation excludes distinct roots with torsion quotient, so C979 v5 (2) at negation has reduced degree sum \(2d\) and measure sum \(2\mu\).
Writing \(N_0\) for the odd cutoff of C979 v10, its odd Euler entries strictly below \(N_0\) are unchanged by the endpoint correction.
Thus \(N_0(2+\lambda)\) bounds the left side from above, and division by \(N_0\) forces \(\lambda\to\infty\) by the divergent \(\Psi(\log(1/(2\mu)))\).
This gives the last assertion of C996 since \(\mu\ge0\).
The example in C979 v12 with two placements at \(M\) and one at \(M'\ge2M\) has \(W\ge 2|M-H|+|M'-H|\ge H\) for every \(H\).
The proof supplies no conclusion for general placements outside (4) and establishes no unrestricted Mahler gap.

### Evidence and limits

I found the source identifications and applicability sufficient at the scopes above.
I compared the Als26 and Als26b units with the originals, including rendered formulas for the transform signs, normalization, conjugate phase, thresholds and rounding.
I accept the established Tao08 energy implication, centered Jensen, Laurent logarithm integrability, the BS13 inequality and Smyth's theorem at their checked statement and application scopes.
I did not reprove their general source theorems or inspect companion code, Lean or the separate computer-assisted strong Littlewood comparison.
I used the fixed reviewed C979 v5 estimate at its stated scope and checked its deletion and order-two application without repeating its deeper proof chain.
The mathematical texts of C979 v12, v10, v5 and C933 v35 before assessment history, each ending in one LF, reproduce the digests recorded in R2837, R2828, R2681 and R1890 respectively.
The review covers the specified candidate bytes and the cited interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C996 v1](../../claims/Yin_C_G0996_v1.md#statement) | I checked (1) through (4), the full supremum, all quantifiers and the stated limits. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0996_v1.md#origin) | I matched the question and its provenance to the mathematical scope of the review. |
| [Finding](#finding) | [Large values](../../claims/Yin_C_G0996_v1.md#large) | I checked the crossing, constants, integration range and both conclusions of (5). |
| [Finding](#finding) | [Discarded cells](../../claims/Yin_C_G0996_v1.md#progressions) | I checked Parseval, signed terms, (6), the geometric sum, every loss and (7). |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0996_v1.md#separation) | I checked circular separation, harmonic weights, the endpoint one and the uniform maximum bound. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0996_v1.md#consequences) | I checked the tail, subsequences, both limits, the phase infimum and the specialization. |
| [Finding](#finding) | [Als26 conventions](../literature/Als26/Yin_U001.md#conventions) | I checked both signs, the initial half-line, translations, repeated progressions and singletons. |
| [Finding](#finding) | [Als26 one-sided bound](../literature/Als26/Yin_U001.md#outer) | I checked Propositions 2.3, 2.7 and 2.8 with zero error and the integrated bound with coefficient error. |
| [Finding](#finding) | [Als26 length bounds](../literature/Als26/Yin_U001.md#intervals) | I checked Propositions 2.16–2.18 and both support cases in Lemma 2.19. |
| [Finding](#finding) | [Als26 shifts](../literature/Als26/Yin_U001.md#random) | I checked Lemmas 2.20 and 2.21 including rounding, intersection mass and uniformity. |
| [Finding](#finding) | [Als26b inverse theorem](../literature/Als26b/Yin_U001.md#inverse) | I checked Theorem 2.2 for integers, reflected synthesis, term lengths and squared error at the stated exponent. |
| [Finding](#finding) | [Als26b scales](../literature/Als26b/Yin_U001.md#auxiliary) | I checked the preliminary inputs, scale packing and the first stopping estimate. |
| [Finding](#finding) | [Als26b covering](../literature/Als26b/Yin_U001.md#classes) | I checked the energy argument, minimal cover, translated intersections and multiplier estimates. |
| [Finding](#finding) | [Als26b differences](../literature/Als26b/Yin_U001.md#differences) | I checked sampling, simultaneous signs, stopping, empty cases and the final reduction. |
| [Finding](#finding) | [Tao08 energy](../literature/Tao08/Yin_U001.md#energy) | I checked the discrete energy implication and the precise approximate group convention. |
| [Finding](#finding) | [Tao08 triangle inequality](../literature/Tao08/readme.md#triangle) | I checked Lemma 3.2 with the translated intersection as middle set. |
| [Finding](#finding) | [Den09 measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure, Laurent integrability and the total logarithmic convention. |
| [Finding](#finding) | [C979 v12 notation](../../claims/Yin_C_G0979_v12.md#statement) | I checked the joint height, phase and absolute derivative constant. |
| [Finding](#finding) | [Independent variable](../../claims/Yin_C_G0979_v12.md#lift) | I matched (2) and (3) for all low factors, weights and phases. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0979_v12.md#comparison) | I checked the joint width, exponent pairs and the signed estimates in (4) and (5). |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G0979_v12.md#groups) | I checked the five groups, boundary singularities and (9). |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0979_v12.md#loss) | I checked the derivative constant term and the cost of the two quotients. |
| [Finding](#finding) | [Fiber coefficients](../../claims/Yin_C_G0979_v12.md#fourier) | I checked the sign and factor in (11) and the countable supremum. |
| [Finding](#finding) | [Surviving terms](../../claims/Yin_C_G0979_v12.md#transfer) | I checked noncollision, exceptional supports and the varying phase estimate. |
| [Finding](#finding) | [Rotation test](../../claims/Yin_C_G0979_v12.md#test) | I checked denominator clearing, the mean, multiplicities and the sufficient condition (12). |
| [Finding](#finding) | [Scope of the question](../../claims/Yin_C_G0979_v12.md#limits) | I checked the weighted question and the obstruction to an unrestricted width conclusion. |
| [Finding](#finding) | [C979 v10 placements](../../claims/Yin_C_G0979_v10.md#statement) | I matched (1)–(3) and the first limit in (6) to the construction. |
| [Finding](#finding) | [C979 v10 growth](../../claims/Yin_C_G0979_v10.md#growth) | I checked the odd-index bound and divergence of total multiplicity for every allowed cutoff. |
| [Finding](#finding) | [C147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | I checked the radial coefficient of the binomial logarithm. |
| [Finding](#finding) | [C345 v161](../../claims/Yin_C_G0345_v161.md#statement) | I checked the hypotheses and absolute constants of (1) with swapped variables. |
| [Finding](#finding) | [Fiber product](../../claims/Yin_C_G0345_v161.md#norm) | I checked the exact averaging over preimages and the binomial case. |
| [Finding](#finding) | [Small values](../../claims/Yin_C_G0345_v161.md#layers) | I checked the root distance, measurable set estimate and regularization cost. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked centered Jensen at a nonzero center value including unit-circle zeros and poles. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | I verified Theorem 2.1 for the distinct surviving frequencies and measurable sublevel sets. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum, reciprocity threshold and norm descent in (9). |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the multiplicative threshold and exclusion of zero and one. |
| [Finding](#finding) | [C979 v5](../../claims/Yin_C_G0979_v5.md#statement) | I used the reviewed bound (2) with trivial stabilizer and rotation order two. |
| [Finding](#finding) | [Euler deletion](../../claims/Yin_C_G0979_v5.md#sparse) | I checked the unchanged measure and the extra degree cost in deriving (2). |
| [Finding](#finding) | [R2837](Yin_R_G2837_v1.md#finding) | I checked the earlier coverage of the phase, specialization and placement interfaces. |
| [Finding](#finding) | [R2828](Yin_R_G2828_v1.md#finding) | I checked the earlier coverage of the strict-record hypotheses and growth of multiplicity. |
| [Finding](#finding) | [R562 v161](Yin_R_G0562_v161.md#residue-progression-measure) | I compared the prior fiber and sublevel checks for the uniform estimate. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | I compared the prior radial Fourier coefficient check. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the reviewed strict-record reduction at (9). |
| [Finding](#finding) | [R2681](Yin_R_G2681_v1.md#finding) | I verified coverage of the uniform estimate and Euler deletion in C979 v5. |
