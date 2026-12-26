---
author: Yin
---

# Independent review of the square-root bound for nonreal level intersections

## Finding

At 2026-12-26T12:16 UTC I found no mathematical gap in the [C345 v955 theorem and its arithmetic consequences](../../claims/Yin_C_G0345_v955.md#statement) under the stated hypotheses.
I reviewed the entire working candidate through its final scope paragraph, SHA-256 `3137E52C0B56D493081CBFC0D5BAC96B66EDBD76E908D687FAA58A605C093841`.
The local bounds (2), the global bound (1), the uncorrected estimate (3), the qualitative result after correction and both uniform counts for Salem powers follow.
This is an intermediate proof review and makes no Claim adoption or Task decision.

Sheng Yin is the human author of this record.
I was the separate Codex reviewer in a fresh context and had no role in developing or repairing the proof.
I received the fixed input, scope, human requirements and startup facts without development dialogue, defenses or prior verdicts on the candidate.
I formed my initial findings from the candidate and the mathematical passages of its inputs before checking their decisions, source inspection evidence and earlier reviews.

The introductory sentence about a uniform Mahler gap needs the integer hypothesis specified under arithmetic consequences.
Read for all real monic traces it would be false, even at level one.
For \(\eta>0\), \(Q(t)=t-2\cosh\eta\) gives \(s=0\) and \(P=(X-e^\eta)(X-e^{-\eta})\), hence \(\mu=\eta\to0^+\).
This qualification leaves (1)–(2) for real coefficients and the stated integer gap intact.

### Factorization and uniform derivatives

The two branches of \(2\cos\theta\) push circle probability to \(dt/(\pi\sqrt{4-t^2})\).
The monomial in \(P\) has modulus one there.
For integer reciprocal inputs the recurrence starting with \(2,t\) for \(X^j+X^{-j}\) gives the claimed monic integral trace.
For every monic real \(Q\), both \(P\) and \(P_c\) are monic of degree \(2g\) with constant term one.
Their log moduli are integrable even at multiple circle zeros, and their means are nonnegative.

When \(T\) meets the closed trace interval, every gap has a real root at one or both ends, including the case of just an endpoint root.
Each occurrence in \(B\) costs at least \(32^{-2}\) in \(M\).
Conjugate pairs give \(B,J>0\) on the real line, so the common exponential cancels in \(G/F=|T|/|c|\).
For a root \(u\) of \(J\), the Taylor parameter on the disk of radius \(10h\) has modulus at most \(10/32\).
The real part of the linear sum is \(\Re(a(z-\tau))\), with the opposite sign in the exponential.
The remaining bound is \(O(\sum_{u} h^2/|\tau-u|^2)=O(M)\).
Each nearby factor divided by \(h\) is bounded by \(10+1/2+32<43\).
This gives (4), and the circle of radius \(8h\) about any \(t\in I\) stays in that disk, giving (5) for every order.
For (6) the integral of \(\min(1,2e^{-u}/y)\) on the positive half-line is \(1+\log(2/y)\).
Adding these bounds to the loss from \(D\) works also for \(M=0\), when \(G=1\).

Differentiation gives
\[
 (\log F)'=-a-\sum_\lambda(t-\lambda)^{-1},\qquad
 (\log F)''=\sum_\lambda(t-\lambda)^{-2}>0 .
\]
Thus \(F\) has at most two monotone parts.
On a real neighborhood of the point in question the sign of \(R\) is fixed.
The factor for each real root occurrence in \(F(t+hz)/F(t)\) is \((1-hz/(\lambda-t))^{-1}\), and the exponential gives the shift \(-ah\) in \(Z\).
A neighborhood of zero for the moment generating function exists at each fixed \(t\), which suffices for \(h^rF^{(r)}(t)/F(t)=\mathbb E Z^r\).
Conditioning on all but one occurrence with \(|u|=|h/(\lambda-t)|\ge1\) leaves \(Z=v+uY\).
For a conditionally independent copy \(Z'=v+uY'\), the difference \(Y-Y'\) has density \(e^{-|x|}/2\).
Consequently, in this conditioning,
\[
 r!\le |u|^r r!=\mathbb E|Z-Z'|^r\le 2^r\mathbb E|Z|^r .
\]
For even \(r\) this gives (7) after averaging, for either sign of \(u\), without dependence on \(a\), root separation or multiplicities.

### Interpolation and the arcsine weight

For \(u\ge\log2\), the reverse triangle inequality on \(E\) gives \(1/2\le G/F\le3/2\).
In particular \(2G/3\le F\le2G\) and \(|F-G|\le 2e^{CM-u}\).
For \(y>0\), write \(L=\log(\mathrm e/y)\), \(V=(1+M)L\).
By (6) and Markov's inequality, \(\log^-G\le C_1 V\) on a subset of \(E\) of length at least \(yh/2\).
One monotone part retains length at least \(yh/4\), and the lower bound \(F\ge e^{-C_2V}\) holds between any two retained points.
The ratio of the derivative bounds is at most \(e^{CM+C_2V}4^{-r}\).
Since \(V\ge1+M\), one absolute choice of \(C_3\) makes this at most \(1/2\) for the indicated even \(r\), proving (9) on the entire span.

For spacing \(d=yh/(16r)\), at most \(r\) exclusions cover length at most \(2rd=yh/8\).
The \(r+1\) nodes therefore exist even for disconnected \(E\).
At ordered node \(j\) the denominator is at least \(d^r j!(r-j)!\) in modulus.
Subtracting the interpolation polynomial and applying Rolle \(r\) times inside \(I\) bounds the normalized derivative at some intermediate point by
\[
 2e^{CM-u}d^{-r}\frac{2^r}{r!}\le 2e^{CM-u}(32\mathrm e/(yh))^r .
\]
Comparison with (9) gives \(u\le \log4+CM+C_2V+r\log(64\mathrm e/y)\ll(1+M)L^2\).

The arcsine density is comparable with the sum of the two inverse square root endpoint weights.
For either weight on an interval of length \(h\) starting at distance \(b\ge0\) from its singular endpoint, the first \(yh\) units maximize the mass at this length.
The fraction is at most \(\sqrt y\) by rationalizing \((\sqrt{b+yh}-\sqrt b)/(\sqrt{b+h}-\sqrt b)\).
Thus the relative arcsine tail is \(O(\exp(-c_1\sqrt{u/(1+M)}/2))\), including the null case.
The bounded initial range and the substitution \(u=(1+M)v^2\) in the remaining nonnegative integral cost \(O(1+M)\), giving the first part of (2).

### Summing the local costs and measuring the largest gap

In the coordinate \(t=2\cos\theta\), \(0<\theta<\pi\), arcsine probability becomes \(d\theta/\pi\) with the limits reversed.
The variation of \(2\cos\theta\) over an interval of width at most \(W=\pi w\) gives \(h\le2W(\sin\theta+W)\) by the unit Lipschitz bound for sine.
Projection of \(\Re z\) to \(2\cos\phi\in[-2,2]\) can only decrease its distance from \(t\).
With \(v=|\theta-\phi|\), the product formula for the cosine difference gives
\[
 |t-z|\ge4\sin((\theta+\phi)/2)\sin(v/2)
 \gg v(\sin\theta+v).
\]
Concavity bounds the first sine below by \((\sin\theta)/2\).
Its argument lies in \([v/2,\pi-v/2]\), so it is also at least \(\sin(v/2)\ge v/\pi\).
Writing \(d_z=\operatorname{dist}(z,I)\), one has \(|t-z|\le h+d_z\).
Splitting at \(d_z=h\) gives the factor four in the comparison with \(\min(1,h^2/|t-z|^2)\).
For \(v\ge W\) the resulting bound is \(O(W^2/v^2)\), and for \(v<W\) the cost is at most one.
The integral of the majorant over the semicircle is at most an absolute constant times \(4W/\pi\), also for endpoint projections.
Thus each occurrence costs \(O(w)\) over all intervals together.
Summation and \(H=\mu+\int\log^-|Q|\,d\nu\) give the second part of (2).

The triangle inequality gives \(H_c\le H+\log^+|c|+\log2\).
Use Fourier coefficients with multiplier \(e^{-ik\theta}\).
For \(\beta=\rho e^{i\theta_\beta}\), factoring out \(\max(1,\rho)\) from the distance on the circle leaves the modulus of \(1-r_\beta e^{i(\theta-\theta_\beta)}\), where \(r_\beta=\min(\rho,1/\rho)\).
The logarithm has coefficient \(-r_\beta^k e^{ik\theta_\beta}/(2k)\) at \(-k\) for \(k>0\).
At radius one the square summability of \(1/k\) gives the radial \(L^2\) limit, identified by pointwise convergence off the zero.
Hence \(2k\|\log|P_c|\|_1=2k(2H_c-m(P_c))\le4kH_c\) bounds the weighted sum.
Removing the weights costs at most \(k\sum_\beta|\log|\beta||=2k m(P_c)\) by monicity and constant term one, proving (10).

Each real root \(t\) of \(T\) in the interior lifts to the angles \(\pm\arccos(t/2)\) modulo \(2\pi\), and every real root of \(T\) on or beyond the endpoints lifts at zero or \(\pi\).
In particular the double lift at an endpoint contributes nothing inside an open gap.
At most \(2s\) occurrences remain there.
The test function is between zero and one and supported strictly inside the chosen interval, with mean \(w\int_{-1}^1(1-v^2)^4\,dv/8\).
The vanishing at the support boundaries permits three integrations by parts.
The third derivative has integral norm \(O(w^{-2})\), giving the asserted Fourier decay together with the trivial \(O(w)\) bound.
Absolute convergence and the displayed positive kernels of mass one identify the series with the function by uniform continuity.
The two ranges separated at \(1/w\) contribute \(O(w\sum_{k\le1/w}k)\) and \(O(w^{-2}\sum_{k>1/w} k^{-2})\), each \(O(1/w)\).
Using (10) at both signs gives \(gw^2\ll sw+H_c\), whence (11).
If a real intersection occurs in the trace interval, (2) now has a mixed term bounded by
\[
 C(s/\sqrt g)\sqrt{H+\log^+|c|+\log2}
 \le (H+\log^+|c|+\log2)/2+C^2s^2/(2g).
\]
Absorbing \(H/2\) proves (1).

### No real intersection on the trace interval

The open semicircle itself is available for the test with \(w=1\).
Thus \(s\gg g\) or \(H_c\gg g\).
The pointwise root product bound \(|P|\le 2^{2g}e^\mu\) on the circle gives \(H\le\mu+2g\log2\), enough in the first case since \(g\ll s^2/g\).

For the second case, if \(T\) has a real root in \([-12,12]\), every point of \((-2,2)\) is within \(14\) of that root.
The geometric requirements through (9) are \(|I|\le h\), this distance bound and the absence of zeros of \(T\) inside \(I\).
Use \(h=14\) throughout the factor split and weights, with \(M\le s\).
Then \(y=|E|/14\le2/7\) and the relative arcsine bound costs just the additional factor \(\sqrt{7/2}\).
This gives \(H\le\mu+\log^-|c|+O(1+s)\).

Otherwise a nonempty exterior ray containing \(n\) real occurrences at \(d\) points supplies \(n-d\) inherited and \(d-1\) intervening zeros of \(T'=Q'\).
Thus at least \(g-s-2\) derivative zeros have modulus greater than \(12\).
For a root \(\lambda_i\) of \(Q\), choose a lift \(\beta_i\) of maximal modulus among the roots of \(X^2-\lambda_i X+1\).
Then \(|\lambda_i|\le2|\beta_i|\), \(|\beta_i|\ge1\) and \(\prod_i|\beta_i|=e^\mu\).
The product rule on the circle gives \(\sup|Q'|\le g3^{g-1}e^\mu\).
Even if \(Q'(0)=0\), the reversed derivative \(X^{g-1}Q'(1/X)\) has center value \(g\), the same logarithmic mean and interior zeros corresponding to exterior derivative zeros.
Consequently
\[
 (g-s-2)\log12\le m(Q')-\log g\le(g-1)\log3+\mu,
\]
also for \(g=1\).
This gives \(g\ll1+s+\mu\) without an integer hypothesis.

In both subcases \(H_c\ll K+s\) for \(K=1+\mu+\big|\log|c|\big|\).
Hence \(H_c\gg g\) implies \(g\le C(K+s)\).
Using \(Cs\le g/2+C^2s^2/(2g)\) gives \(g\ll K+s^2/g\).
The root product bound finishes (1) without using a nonexistent endpoint root.

### Level sign, integer inputs and powers

For real-rooted \(Q\), away from its roots,
\[
 (\log|Q|)'=\sum_\lambda(t-\lambda)^{-1},\qquad
 (\log|Q|)''=-\sum_\lambda(t-\lambda)^{-2}<0
\]
with each multiplicity included.
On a bounded gap the first derivative goes from \(+\infty\) to \(-\infty\).
At its zero, \(Q''=Q(\log|Q|)''\), so the critical point is a strict positive maximum or a strict negative minimum with nonzero second derivative.
For the matching sign the real count is two until the level passes the extremal magnitude, with a double root at equality.
The other sign contributes zero.
On either outer interval the first derivative of the logarithm has constant strict sign.
A repeated zero of \(Q\) never solves a nonzero level equation.
This proves monotonicity of \(s\) separately for each sign, even with only one distinct root.
For \(|c|>1\) the count at \(c/|c|\) is therefore at most \(s(c)\), giving the stated replacement.

A sequence of reciprocal integer polynomials with \(\mu\to0^+\) under the gap hypotheses would have \(H\) bounded by (1), with constants depending only on the fixed level and count bounds.
The pair \((P,1)\) has constant coefficients one, total measure \(\mu\) and logarithmic norm \(2H-\mu\).
Fix a common norm bound first and then apply C147 v198 (1) once \(\mu\) is below its threshold.
Bounded absolute sum of integer exponents implies finite support.
Every binomial logarithm has mean zero, so the signed sum contradicts \(\mu>0\).

For multiplicities \(n_j\ge0\) in the nonempty product, symmetric polynomials in the full root lists give integral coefficients, and inversion symmetry and product one persist.
All occurrences enter the numerator, even when powers coincide.
In C147 v206 the base measure is \(\mu_0\), the least active index is \(a=\min\{j:n_j>0\}\), the reduced pair is \((P,1)\), and
\[
 m(P)=\mu_0\sum_j j n_j,\qquad h(P,1)=H .
\]
Thus (1) bounds the innermost exponent \(C(1+H)\) in v206 (1) by an absolute multiple of \(K+s^2/g\), yielding exactly three exponentials in (3).
For a permitted correction \(D\), the uncorrected pair is coprime and has no zero or torsion roots.
The constant member is allowed in C147 v200.
A bounded subsequence of \(h(PD,1)\) would bound \(\|\log|P|\|_1\) there, hence \(H\) and then \(1/\mu_0\).
Thus the corrected height diverges when \(\mu_0\to0^+\).
Since \(m(PD)=\mu\), (1) forces \(s/\sqrt g\to\infty\) with the actual final degree and intersections under the stated bounds.
Only the lower level bound is needed for a real-rooted final trace.
The quantitative tower applies to the uncorrected pair.

For a Salem minimum, transitivity on conjugates and equivariance of powering make all fibers of the power map on its root list equal in size.
The unique exterior occurrence forces size one for every \(j\ge1\).
No root powers to \(1\) or \(-1\), and equal traces identify only equal or inverse values.
Thus the trace has \(g\) distinct real roots.
At a sufficiently small level of either sign for this fixed polynomial, each simple zero supplies a crossing.
Increasing the magnitude loses exactly two real solutions per extremum of the matching sign strictly below the threshold in modulus.
The counts on the real line are therefore \(s(\delta)/2\) and \(s(-\delta)/2\).
Failure of uniform divergence after division by \(\sqrt g\) would give a subsequence, a fixed sign and chosen indices with bounded normalized count.
Every such choice satisfies \(j\mu_0\le A\), contradicting the preceding result for that level.

### Comparison and evidence limits

C917 v140 assumes simple real roots and \(|Q(\pm2)|\ge1\), and controls both signs through sublevel components and critical losses.
C917 v141 treats monic irreducible reciprocal integer inputs of degree \(2n\) with bounded positive total measure and all exterior roots real.
Write \(\gamma\) for its largest exterior log modulus.
As \(\gamma\to0\), v141 gives \(\gg\sqrt{n\log(1/\gamma)}\) nonreal roots at either sign for levels of magnitude at least \(\gamma^\tau\) at the original degree.
Its square-root criterion counts extrema of one sign in \((-2,2)\), and its finer power bound uses a selected member of an odd prime power pair in the specified range.
These are scope comparisons only.
The single-level estimate here allows repeated and nonreal trace roots with no endpoint lower bound.
The Salem conclusion covers every integer power in the indicated range at fixed thresholds and counts extrema on the whole real line.
It supplies no upper bound \(s=O(\sqrt g)\) for unrestricted shrinking inputs and settles neither alternative of the original question.

I found adequate source support at the invoked interfaces.
I accept Hay59, TIFR electronic edition, Part I §1.2, printed pp. 1–4, centered formula (1.2), using the recorded sign, center hypothesis and treatment of boundary zeros.
The source unit distinguishes the malformed electronic theorem display from the centered formula.
Den09, arXiv:0905.0604v1, §1, pp. 1–2, confirms the natural logarithm and probability convention for the comparison.
I used these local inspections without a new audit of the originals.

I checked the fixed selections for [C345 v954](../../claims/Yin_C_G0345_v954.md#decision-trace-level-intersections), [C917 v5](../../claims/Yin_C_G0917_v5.md#decision-linear-first-coefficient), [C147 v198](../../claims/Yin_C_G0147_v198.md#decision-small-comparisons), [v199](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height), [v200](../../claims/Yin_C_G0147_v200.md#decision-remove-corrections) and [v206](../../claims/Yin_C_G0147_v206.md#decision-all-signed-powers) and the corresponding findings at the scopes below.
The bodies before assessment with one terminal newline match the reviewed digests for v954, v198 and v200.
For v206 the match to R1486 follows on excluding the added MP10 attribution sentence, whose congruence and substitution are covered there.

For v199 the pre-assessment body digest begins `4F66D256A5C10EE6`, differing from `6167A2777FE2D512` in R1473.
I verified the current pair estimate through its exact relation directly and compared the corresponding reasoning in R1473.
The maximum identity gives (1), and division by the common analytic denominator bounds the combined squared coefficient sum by two and separates a first nonzero integer coefficient by at least \(c=e^{-H}\).
For v199 (2), the second and fourth moment bounds give entropy costs \(\log M+O_q(1)\) for \(v\le2\) and \(O_{q,M}(v)\) for all \(v\ge0\) when rounding at \(q=c/4\).
Choosing \(M\) before the energy allowance makes the total strictly smaller than the input entropy since the enlarged shift set has size at most \(3|S|/2\).
The shift bound follows from polynomial growth of iterated sums at each fixed support size.
The disjoint energy bands permit choosing each next cutoff after that bound, so restoring discarded terms costs at most \(4M|S|t_{j+1}<c/2\) per coefficient.
Together with rounding error at most \(q\), this forces the exact relation with both differences nonzero and lengths bounded solely in terms of \(H\).
This suffices for the use in v200.
I claim no whole-file byte identity for v199 and rely on the fixed reviews only within their inspected mathematical scopes, without repeating the full transitive audits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C345 v955 statement](../../claims/Yin_C_G0345_v955.md#statement) | All level, degree, measure and multiplicity hypotheses, (1)–(3), both signs, correction scope and introductory qualification. |
| [Finding](#finding) | [Local factors](../../claims/Yin_C_G0345_v955.md#local) | Real endpoints, conjugate factors, normalization, disk radii, all derivatives in (5) and the subset average (6). |
| [Finding](#finding) | [Even derivatives](../../claims/Yin_C_G0345_v955.md#moments) | Logarithmic derivatives, scaling, conditioning by occurrence, both coefficient signs and the factorial in (7). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0345_v955.md#sublevel) | Both sides of the comparison on the small set, monotone span, absolute choice of order, separation, divided differences and arcsine integration. |
| [Finding](#finding) | [Cost per root](../../claims/Yin_C_G0345_v955.md#charges) | Trace pushforward, projection, endpoint geometry, summation across all gaps and the second inequality in (2). |
| [Finding](#finding) | [Angular gap](../../claims/Yin_C_G0345_v955.md#angles) | Both Fourier bounds, all types of lifts, smooth test, (11), absorption and both cases without a real intersection on the trace interval. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0345_v955.md#consequences) | Level monotonicity with repetitions, integer gap, power tower, arbitrary allowed corrections, uniform Salem counts and remaining scope. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered (1.2), multiplicities, integrable circle zeros, reversal for the derivative and binomial means. |
| [Finding](#finding) | [C345 v954 conventions](../../claims/Yin_C_G0345_v954.md#statement) | Reciprocal trace recurrence, root counts, earlier local cost, nontorsion input and nonempty products of full powers. |
| [Finding](#finding) | [C345 v954 interpolation](../../claims/Yin_C_G0345_v954.md#sublevel) | Separated nodes, repeated Rolle and the relative arcsine measure bound at either endpoint. |
| [Finding](#finding) | [C345 v954 distant roots](../../claims/Yin_C_G0345_v954.md#comparison) | Real rays with multiplicities, lift product, derivative supremum and exterior-root estimate for real monic traces. |
| [Finding](#finding) | [C345 v954 integer pairs](../../claims/Yin_C_G0345_v954.md#gap) | Substitution of the uncorrected product and one, least exponent and scope after correction. |
| [Finding](#finding) | [C345 v954 extrema](../../claims/Yin_C_G0345_v954.md#extrema) | Uniform fiber size, simple real traces, strict loss thresholds and the two counts. |
| [Finding](#finding) | [C917 v5 reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Single-factor Fourier coefficient and radial boundary identity only. |
| [Finding](#finding) | [C147 v198 comparison](../../claims/Yin_C_G0147_v198.md#gap) | Equation (1) at fixed norm bound for the constant-one pair, with finite signed exponents. |
| [Finding](#finding) | [C147 v198 normalization](../../claims/Yin_C_G0147_v198.md#pair) | Integral pair and common constant with the assumed norm and total measure. |
| [Finding](#finding) | [C147 v198 scale](../../claims/Yin_C_G0147_v198.md#block) | Fixed ranks and scales in (3) impose no degree constraint on the comparison theorem. |
| [Finding](#finding) | [C147 v198 tail](../../claims/Yin_C_G0147_v198.md#damping) | Scope of the finite-support contradiction proving (1). |
| [Finding](#finding) | [C147 v206 obstruction](../../claims/Yin_C_G0147_v206.md#powers) | Equation (1), nonnegative integer multiplicities, base measure, reduced height and least exponent. |
| [Finding](#finding) | [C147 v206 minimal height](../../claims/Yin_C_G0147_v206.md#least) | Complete occurrences in the reduced pair and allowance for a constant member. |
| [Finding](#finding) | [C147 v206 prime powers](../../claims/Yin_C_G0147_v206.md#backwards) | Scope of the bound for all prime powers dividing the least index and the attribution sentence. |
| [Finding](#finding) | [C147 v206 count](../../claims/Yin_C_G0147_v206.md#counts) | Uniformity in the input, factorial bound and the three exponentials in (1). |
| [Finding](#finding) | [C147 v206 corrected height](../../claims/Yin_C_G0147_v206.md#corrections) | Qualitative implication for a numerator correction and constant denominator. |
| [Finding](#finding) | [C147 v199 pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1), normalization with one, and (2) as used for removal. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common denominator, energy and first surviving integer coefficient. |
| [Finding](#finding) | [C147 v199 rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Moment bounds, entropy estimates in (4) and order of choices in (5). |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Degree-free growth bound, thresholds and disjoint bands. |
| [Finding](#finding) | [C147 v199 presentation](../../claims/Yin_C_G0147_v199.md#collision) | Strict entropy deficit, restored tail and exact relation in (2). |
| [Finding](#finding) | [C147 v200 removal](../../claims/Yin_C_G0147_v200.md#removal) | Hypotheses and separate logarithmic norm bound for coprime nontorsion parts, including one. |
| [Finding](#finding) | [C917 v140 comparison](../../claims/Yin_C_G0917_v140.md#statement) | Simple real trace roots, endpoint restrictions and local losses, for comparison only. |
| [Finding](#finding) | [C917 v141 inputs](../../claims/Yin_C_G0917_v141.md#statement) | Real exterior roots, degree convention, small levels and selected powers, for comparison only. |
| [Finding](#finding) | [C917 v141 levels](../../claims/Yin_C_G0917_v141.md#gap) | Square-root criterion and lower bounds on nonreal intersections, for comparison only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability and total logarithmic measure in the comparison only. |
| [Finding](#finding) | [R2160](Yin_R_G2160_v1.md#finding) | C345 v954 coverage of interpolation, arcsine weights, distant roots, integer pairs and Salem powers. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | C917 v5 reflection and the boundary series at unit modulus. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | C147 v198 comparison, quantifiers, finite support and normalization. |
| [Finding](#finding) | [R1486](Yin_R_G1486_v1.md#finding) | C147 v206 tower constants, scope of cancellation, congruence attribution and corrected pair height. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Compared the pair identity and bounded presentation reasoning through the integer relation, subject to the digest qualification above. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | C147 v200 removal with arbitrary corrections, multiplicities and a constant member. |
