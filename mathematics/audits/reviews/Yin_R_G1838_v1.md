---
author: Yin
---

# Independent review of the cubic tail for primitive fractions and its application to long gaps

<a id="finding"></a>
## The tail, endpoint moment and necessary condition hold

At 2026-12-15T09:41 UTC I found the full statement and proof of [G0345 v935](../../claims/Yin_C_G0345_v935.md#statement) supported, including (1)–(13), the lower example and the limits of the application to the whole signed difference.
The estimate in (1) is uniform for every finite nonempty order set, \(0<a\le1/2\), \(0<\varepsilon<1\) and real \(m\ge\max(2,3Na)\), with a constant depending only on \(\varepsilon\).
I found no blocking mathematical or source issue.
The third moment at \(a=1/N\) and control of the integral on the exceptional gaps remain open in this argument.

Yin is the human record author.
I was a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer defense or prior verdict on this candidate.
I received the fixed input, questions and Task context and verified the working file's SHA-256 before inspection, including again on resumption.
The 21,506 bytes reviewed, before any assessment append, had digest `162B9D2BE9DD31CC3487A4D9874915200F2009A2992D1460FF32EA7290CD2D4B`.
I read the governing rules and Task materials, then the candidate, the necessary mathematical arguments and the source statements and qualifications.
I formed my first findings before reading the dependency assessments and earlier project reviews.
I then compared the relevant findings and bindings, checked the primary passages specified below and followed the current separation argument through its use here.
There was no local `mathematics/erratum.md` or relevant pending objection in maintenance.
This finding makes no Claim or Task decision.

### Conditional projections and the parity argument

The summands of \(X_a\) have mean \(2a\) even at \(a=1/2\), with at most null endpoint exceptions.
The reduced denominators distinguish the orbits, including \(S_1=\{0\}\).
In a class \(q=p^b r\), \(p\nmid r\), translation by \(1/p^{b-1}\) for \(b>0\) adds \(pr\) to the numerator.
This preserves the unit condition modulo every prime dividing \(p^br\), including repeated prime factors.
For \(b=0\) the required measurability is automatic.

Conditional on \(p^hx\bmod1\), the \(p^h\) lifts have equal weight.
For \(h\ge b\), multiplication sends a numerator \(k\) to \(p^{h-b}k\bmod r\), a permutation on units after reduction to \(r\).
The units modulo \(p^b\) give exactly \(d_b\) choices for each reduced numerator by the Chinese remainder theorem, also for \(b=0\) or \(r=1\).
Distinct orders in this class have distinct reduced orders.
Counting the lifts with the strict distance inequality gives (5).
Beyond half a turn, each full period contributes the whole reduced list almost everywhere, leaving one translated interval of the residual length, possibly zero.
Thus the variance in (4) applies with parameter at most \(t_b/c\), where \(c=d_b/p^{b+j}\le p^{-j}\).
After multiplication by \(c^2\) it is at most \(2ct_b+C_\xi c^{1-\xi}t_b^{1+\xi}\), proving (6) also for empty classes.

For fixed \(j\), the differences used to prove (7) lie in the mutually orthogonal spaces
\(L^2(\mathcal F_{b+j})\ominus L^2(\mathcal F_{b+j+1})\).
The residual projections tend to zero in \(L^2\) by (6).
Summing squared norms over \(b\) uses \(\sum_b t_b=t\), and summing norms over \(j\ge1\) costs \(O_\xi(p^{-(1-\xi)/2})\) times \(\sqrt{t(1+t)^\xi}\).
The geometric constant is uniform even at \(p=2\).

The chord bound on \([0,1]\) makes each compensated exponential factor have conditional mean at most one given \(\mathcal F_{b+1}\).
Every factor with index at least \(b+2\) is measurable there, including its compensator.
Iteration in ascending order within each parity therefore works for the finite set of occupied classes.
On \(X_a\ge m\) with all \(X_b<L_0\), one parity contributes at least \(m/2\).
If \(\sum_b E_{b+1}X_b\le m/8\), subtracting at most \((e-1)m/8\) leaves more than \(m/4\).
Otherwise the conditional sum exceeds its mean by at least \(m/8-2t\ge m/16\) since \(m\ge32t\).
Markov's inequality for the two exponentials and the second moment in (7) give (8) without independence across valuations.

### Incidences and the two sources of the prime saving

The enlarged arc has diameter \(2A_0<1/2\), so the signed lift at \(L=[q,r]\) is unique and the diagonal is exactly the zero lift.
For a prime dividing the squarefree product \(M\) of the distinct primes of a tuple, unequal valuations force \(c_{qr}(Mj)=0\).
At equal positive valuation \(i\) the local counts are \(p^{i-1}(p-1)\) when \(p\) divides the difference numerator and \(p^{i-1}(p-2)\) otherwise.
Their ratio is at most two since \(M\) is odd.
Primes outside \(L\) impose no condition and the other factors are unchanged, including any zero at two.
This verifies (10) even for equal orders.

Opposite signed lifts contribute equally and \((2A_0-Mj/L)_+=M(2A_0/M-j/L)_+\).
Consequently the sum for one tuple is bounded by \(2^h M\) times the factorial moment at \(A_0/M\).
With exponent \(1-\xi/h\) in (4), this costs \(O_{h,\xi}(u^2 M^{-1+\xi/h})\) since \(u\ge1\), even if \(u/M<1\).
A partition of the tuple positions into \(k\) classes of equal primes costs \(O_{h,\xi}(Y^{k\xi/h})\) after summation.
Here \(k\le h\), proving (9) including repetitions.

For (11), \(pa\le A_0\) keeps the images in the enlarged arc and \(2pa<1/2\) gives injectivity on the original arc and prevents wrap of the signed difference.
At valuation zero each image has a unique preimage of that order.
At most one of the \(p\) possible centers can see this preimage since \(2a<1/p\), giving weight at most \(1/p\).

At common positive valuation \(b\), the new numerator \(k'\equiv pk+cr\pmod{p^br}\) of a point of order \(p^br\) is a unit modulo \(r\) and modulo \(p\).
Thus the order is unchanged, and the first image point determines both \(b\) and \(c\equiv k'r^{-1}\pmod p\).
For this one admissible \(c\), each of the \(p\) preimage centers contributes at most one copy of the ordered pair by local injectivity.
Their normalized sum is at most one, so averaging over \(c\) gives at most \(1/(p-1)\).
This remains valid if both denominators contain high powers of \(p\) and every preimage center contributes.
The common translation cancels, leaving the original signed numerator multiplied by \(p\) at the unchanged \(L\).
Reducing the difference could lose this divisor.

For each prime the image pair classes are disjoint in \(b\).
On each retained class event there are at least \(L_0(L_0-1)\ge L_0^2/2\) ordered pairs and the enlarged count is at least \(L_0\).
Summing the weights gives \(O(d(n)/Y)\) for each pair.
Division by the number of primes later gives the separate factor \(O((\log Y)/Y)\).

### Uniform exponents, the example and the endpoint weights

For \(m>N\) the event is empty.
For bounded \(m\), \(t\le m/3\) and \(m(m-1)\ge m^2/2\) give (1) from (4) with exponent \(1-\varepsilon/2\).
For \(t\le m^{-2/\varepsilon}\) the same calculation uses \(t^{\varepsilon/2}\le m^{-1}\).
In the remaining range set \(\xi=\varepsilon/40\) and fix \(h\) with \(1/h\le\xi\).
If \(Y=m^{1-3\xi}/t\) is bounded by the fixed cutoff, \(t\gg m^{1-3\xi}\) is large and \(m-2t\ge m/3\).
The variance bound costs \(O_\xi(t^2m^{-3+4\xi-3\xi^2})\).

Take the fixed cutoff at least 32 and large enough for the prime estimate.
Above it \(m\ge32t\), \(u=2m^{1-3\xi}\ge1\), \(A_0\le2m^{-3\xi}<1/4\) and \(L_0/u=m^{2\xi}/2\ge4\) for sufficiently large \(m\).
Ked07, Theorem 4, with modulus one and \(A=3\), gives at least \(Y/\log(2Y)-O(Y/\log^3Y)\) primes by subtraction.
Also \(t>m^{-2/\varepsilon}\) gives \(\log Y\ll_\varepsilon\log m\) and makes \(e^{-m^\xi/4}\) negligible against the claimed bound.
The first term in the average of (8) is bounded up to a constant by
\[
 t^2(1+1/t)^\xi m^{-3+4\xi-3\xi^2}.
\]
Thus for \(t<1\) only a factor \(O(t^{-\xi})\) is lost here.

On \(X_{A_0}\ge L_0\ge4u\), the count is at most twice its deviation above \(2u\).
The mass of ordered pairs there is bounded by the restricted second moment, hence by \(O_\xi(u^{1+\xi})\).
Hölder with (9) gives the exponent \((1+\xi)(1-1/h)+2/h=1+\xi+(1-\xi)/h\) on \(u\) and \(\xi/h\) on \(Y\).
Since \(Y^2 L_0^2=t^{-2}m^{4-8\xi}\), using \(u\le2m\), \(Y^{\xi/h}\le m^\xi t^{-\xi/h}\) and \(\log Y\ll_\varepsilon m^\xi\) gives \(O_\varepsilon(t^{2-\xi/h}m^{-3+12\xi})\).
Both \(\xi/h\) and \(\xi\) are less than \(\varepsilon\), and \(12\xi<\varepsilon\).
This gives the required \(t^{2-\varepsilon}\) for \(t<1\) and \(t^2\) otherwise.
The events in (8) and (11) cover the target separately for each prime.

At \(a=1/N\) with \(N\ge2\), fix \(0<p<3\) and choose \(0<\varepsilon<\min(1,3-p)\).
The range \(m<3\) contributes at most \(3^p\), and \(\int_3^\infty p m^{p-1}\Pr(X_{1/N}\ge m)\,dm\) is bounded uniformly in the order set for this \(p\).
For the \(m\) successive orders starting at \(Q=8m^2\), \(N\le2mQ\) gives \(2Nm/Q^2\le1/2\).
The fractions \(1/q\) therefore admit a common set of centers of length at least \(1/N\gg m^{-3}\).
This gives a moment of at least a positive constant times \(m^{p-3}\) for \(p>3\).
Pairing primitive roots with their inverses gives even degree and constant term one for each order here, so the example also has the indicated aligned realization.

For (2), a neighbor at distance exactly \(v_j\) is still strictly within \(2v_j\) of each center in the open \(v_j\)-neighborhood.
Those neighborhoods are disjoint for any permitted selection.
Division of the tail probability at \(k+1\) by \(2v_j\) gives the factor \(N(2Nv_j)^{1-\varepsilon}\), since \(2Nv_j=2^{-j}/4\).
The series in \(k\) is dominated by \(\sum k^{p-4+\varepsilon}\) for \(2<p<3\) and \(\varepsilon=(3-p)/2\).
The logarithmic weight is bounded by a constant times the number of dyadic levels containing the neighbor, including the outer boundary.
The resulting norm series is bounded by \(O_p(N^{1/p})\sum_{j\ge0}2^{-j(1-\varepsilon)/p}\).
All summands before the norm estimate are nonnegative and each fixed finite set has positive minimum spacing when it contains two or more points.

### Integration over selected gaps

I checked the reduction to disjoint signed primitive orbits in v934, including order one and \(Y=1\).
The translated one-root coefficient is \(-e^{-2\pi i n\theta}/(2|n|)\) for \(n\ne0\).
The zero-mean kernel removes the constant mode, and the series with multiplier \(|n|\) has size \(O(\min(v^{-2},\|x\|^{-2}))\) by the coefficient sum and second differences in (17).
At \(v=c/N\) the count of close pairs in each integral multiplicity level is \(O(\sqrt{2c}\,N_j)\) by (14).
Summing (18) leaves at least half the total variation for small fixed \(c\), so \(D\ll NH\) uniformly in multiplicities.
Since \(G\) is rational with \(G(0)=\ell>0\), \(\log|G|\) is integrable on the circle.
A gap of size at least \(1/2\) gives bounded \(N\) by (12) of v934, including the singleton separately.
Here \(K\le N\) suffices in v934 (1), also directly by Jensen at zero and the bound on the positive part in (20).

For shorter gaps the slit derivative at the chosen pole has modulus \(8A_0B_0/(A_0+B_0)\asymp d\) in the notation of v934.
The two boundary preimages give density (23), at least \(c s^{-1}\sqrt{d/s}\) between \(s/8\) and \(g\).
The center pole is removed, infinity is regular, and each other interior pole is simple with preimage modulus at least \(cv/d\) at backward distance \(v\).
Jensen subtracts these pole terms from the boundary mean relative to the center.
Boundary zeros and poles cost no radial term and their logarithms remain integrable even with the inverse square root density at a slit tip.
The two orientations cover the gap and incur the factor \(O(s\sqrt{s/d})\).

For any selected gaps the initial endpoints in either orientation are \(s\)-separated, since successive initial endpoints enclose at least one selected gap.
The near translates of the density have bounded overlap and individual \(16/15\)-power integral \(O(d^{-1/15})\).
The far sum has supremum \(O(1/s)\) and integral at most \(M_s\).
Together with the bounded \(L^{16}\) norm of the positive part this gives (12).
For (13), the disjoint neighborhoods in v934 (31) may likewise be restricted to the selected endpoints while the count and its moments still use all of \(S\).
The factorial moment for \(Nv\le1\) and variance above one give the term \(\sqrt{E_sT}(Nv)^{\eta/2}\), with the mean costing \(O(E_sNv)\).
Summing at \(v=2^{-j}s/8\) gives (13).

For \(T<1\) the two bounds cost \(O(T^{15/16}\log(2+H))\) and \(O_\eta(T^2+T^{1+\eta/2})\).
For \(T\ge1\) with both endpoint values at most \(T^{1/2-\kappa}\), \(d=1/(8N)\le s/8\) gives \(Dd\ll H\).
Each backward logarithm is bounded by a constant times \(1+\log(d/v)\), already counted in \(Z\).
With \(\eta=\kappa/2\) the pole cost is \(O_\kappa(T^{-\kappa/2})\), and (12) has exponent \((-6+15\eta)/16<0\) on \(T\).

For the upper range, choose \(2<p<3\) sufficiently close to three so that \(\beta=p(2/3+\kappa)-2>0\).
Applying (2) to each orientation and taking their union gives \(M_s\ll_\kappa NT^{-2-\beta}\).
Thus \(E_s\ll_\kappa T^{-1-\beta}\) and (13) costs \(O_\kappa(T^{-\beta}+T^{-(\beta-\eta)/2})\) for fixed \(0<\eta<\min(1,\beta)\).
At \(d=s/8\) the decay \(T^{-15(1+\beta)/16}\) in (12) absorbs the extra \(\log T\) from \(Dd\ll HT\).
The dyadic sums are uniform in \(N\).
The lower equality belongs to the small endpoint range, the upper equality to \(\mathcal B\) when the lower inequality is strict, and at \(T=1\) the exceptional interval is empty.

### The signed comparison and the separation input

For \(F=P/X=1-R_0\) with \(R_0=\sigma z^\ell Y/X\), the maximum in v934 (38) is \(|G|\max(1,|R_0|)/|F|\) almost everywhere.
The mean of \(\log|Y/X|\) vanishes, so the positive part integrates to \(H\).
The boundary estimate of v901 applies separately to \(P,X,Y\) of degrees at most \(D\), including constant \(Y\).
Its positive-real-part argument bounds the mean logarithm of the maximum by \(\log D+O(1)\), cancelling the degree term in \(m(G)\).
Dropping the nonnegative part gives \(m(P)\ge H-\int u_- -O(1)\), which yields (3) after the gap sum.

I checked the present G0147 v204 through (1) against its mathematical inputs.
The first 16,373 bytes of v204, through the last mathematical sentence with one trailing line feed, did not reproduce the earlier working digest in R1481.
I compared the mathematics and bindings in R1481 and the later checks of this application in R1831 and R1836.
The following checks concern the current text and do not assume historical byte identity.

In the notation of v204 the maximal substitution removes common powers from the nontorsion part with operator cost at most \(\prod_{p\in\Pi}(p+1)/(p-1)=O(1)\).
The torsion correction retains integral exponents.
A discrepant order moves inside the disk by applying Kronecker to the inverse algebraic integer.
The sparse presentation would give a centered norm \(O(N)\) by the measurable-set inequality.
The losses \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\) allow the prime blocks and simultaneous rotations.
The first possible Taylor coefficient is a nonempty character sum with fewer terms than the smallest prime divisor, so Meshulam's bound applies even to the prime powers.
For each proper row divisor a missing prime annihilates the higher powered fibers by invariance at larger interior radii, while the first power survives.
This avoids any hypothesis on quotients of roots.

Integral binomial cancellation and the divisibility of \(g l_g\) give \(k\mid l_g\) since \((g,k)=1\).
The unreduced rotated polynomials have equal degrees and total logarithmic measure sum at most \(2^s(1+2Y)^s e^{-L}<\log2\).
The reflected factors and Fejér mean in G0917 v5 allow shared circle zeros and give the row lower bound \(3/16-1/(2^{s+1}k)\ge1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\), so the sum of squared output norms is at most \(e^{2s/Y}\) times the squared input norm.
The \(2^s-1\) rows force \(N\gg 2^{s/2}\), contradicting the proposed support bound.
For the converse estimate on the size of an integral presentation, the common analytic denominator in v199 separates the first nonzero integer coefficient at scale \(e^{-h(P,X)}\).
The disjoint mass increments and entropy deficit in v203 give an exact relation by rounding at one quarter of this scale and lengths at most double exponential in \(1+h(P,X)\).
Here \(2h(P,X)=m(P)+\|\log|P/X|\|_1\) with normalized arclength.
Taking two logarithms of the support comparison gives the required separation.

Indeed \(P\) is monic with constant term one and \(0<m(P)\) forces an exterior root which \(X\) cannot cancel.
Taking \(P,1\), correcting products \(1,X\) and center zero gives
\[
 c\log\log(1/m(P))\le\|\log|F|\|_1
       =2\int\log^+|F|\,dx-m(P)\le2(H+\log 2)
\]
for sufficiently small positive measure.
Consequently \(H\to\infty\), and (3) forces \(\int_{\mathcal B}u_-\,dx\ge(1-o(1))H\) for each fixed allowed \(\kappa\).
The exact pair \(X,F\) recovers every coefficient of \(P=XF\).
The counts alone lose signs and multiplicities.
The exceptional range is necessary and its occurrence gives no converse.
The lower example refutes uniform moment bounds of order greater than three at \(t=1\).
Neither this obstruction nor the whole-polynomial estimate resolves the case of a factor with uncontrolled nontorsion complement or either alternative of the unrestricted Task.

### Source coverage and dependence

The first 49,554 bytes of v934 match the digest in R1836.
I checked the variance and factorial moment for the full range of radii, including the case of several numerators at a single denominator.
In the August 2024 author manuscript of KMY25, Theorem 2 gives the linear term \(\Psi=2t\) even at small mean.
When \(\Psi<1\), the remainder \(R'\) on p. 11 has \(D(q,r)\ge1\), so its defining sum is at most \(\Psi^2\le\Psi^{1+\eta}\) for \(0<\eta<1\).
For its use with disjoint numerator intervals, extension by \(1/2\) beyond the maximum order supplies divergence.
For larger radii Propositions 7.1–7.3 allow arbitrary nonnegative weights \(\psi(q)\), so \(\psi(q)=aq\) on the support gives pair weights \(a^2\varphi(q)\varphi(r)\) and parameter \(a[q,r]\).
The weighted sums use positive vertex support on both sides.
At zero weight strict improvement in Lemma 10.1 can fail, whereas for a failing vertex of relative mass \(0<x<1\) deletion retains strictly more than \(1-(1+\tau)x/(2+\tau)\) of the edge mass.
The fixed-data quality increases by concavity of the power \((1+\tau)/(2+\tau)\).
Restriction persists in subgraphs and discards no weighted contribution.
The source unit's link back to v934 supplies no separate proof.
I retain R1836's qualification that the valuation constraints apply to the retained vertices.

The triangular overlap in v934 counts all nonzero lifts and leaves exactly \(2t\) on the diagonal.
In a band \(Y_0/2<a[q,r]\le Y_0\) the ordinary excess after summation is \(O_\eta(t^{1+\eta}Y_0^{-\eta/2})\).
At \(b=4Y_0^2\) the exceptional sums gain \(b^{-2}\) or \(e^{-4Y_0}\), and for \(j\le L_b<j+1\), \(j\ge4\), moving to \(be^{j/4}\) leaves reciprocal sum at least one.
The resulting exponential decay absorbs \(e^{2(j+1)}\).
Thus the error is summable without a restriction on the spread of orders.
Subtracting the exact diagonal gives the factorial estimate used even at very small \(t\).

I accept the stated KMY25 estimates with those qualifications and the prime count in Ked07 at statement and applicability depth.
I checked the indicated original passages and used the cited source inspections and fixed reviews for the other established inputs.
I did not audit the entire graph iteration, the original analytic number theory proofs or a later edition.
Den09 supplies the Haar convention, Smy08 the explicit total root product, and Hay59 the centered Jensen signs.
I found no missing substantive attribution or circular dependence in the proof under review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v935](../../claims/Yin_C_G0345_v935.md#statement) | Entire statement, all sets and radii, real thresholds, (1)–(3), moments, example and limits. |
| [Finding](#finding) | [Endpoint weights and aligned products](../../claims/Yin_C_G0345_v935.md#endpoints) | Closed neighbor cutoff, arbitrary separated selections, both signs, reduced multiplicities, dyadic classes and both exceptional thresholds. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0345_v935.md#inputs) | Mean convention, full variance and factorial bound (4), weighted graph restriction and pair formula. |
| [Finding](#finding) | [Projections](../../claims/Yin_C_G0345_v935.md#conditional) | Translation invariance, prime powers, all lifts, extended radii, empty classes, orthogonal differences and (5)–(7). |
| [Finding](#finding) | [Small valuation classes](../../claims/Yin_C_G0345_v935.md#diffuse) | Compensated exponentials by parity, measurability and both alternatives of (8). |
| [Finding](#finding) | [Divisibility](../../claims/Yin_C_G0345_v935.md#pair-moments) | Unique signed lift, all valuation pairs, repeated primes, overlap rescaling and (9)–(10). |
| [Finding](#finding) | [Incidence weights](../../claims/Yin_C_G0345_v935.md#amplify) | Order preservation, both averaging arguments, common prime powers, local injectivity, pair multiplicity and (11). |
| [Finding](#finding) | [Choice of scale](../../claims/Yin_C_G0345_v935.md#upper) | All ranges of the mean and threshold, prime count, Hölder on ordered pairs and both exponent losses in (1). |
| [Finding](#finding) | [Unit scale](../../claims/Yin_C_G0345_v935.md#scale-example) | Integrated moments below three, lower example, failure above three and aligned realization. |
| [Finding](#finding) | [Separated points](../../claims/Yin_C_G0345_v935.md#local-moment) | Neighborhoods, inclusive distances, summation over counts and scales and (2). |
| [Finding](#finding) | [Selected gaps](../../claims/Yin_C_G0345_v935.md#gap-proof) | Uniformity of (12)–(13) on subsets, both orientations, all three summed ranges and both estimates in (3). |
| [Finding](#finding) | [Integer scope](../../claims/Yin_C_G0345_v935.md#limits) | Separation with the original input, asymptotic necessity, coefficient recovery and factor and Task limitations. |
| [Finding](#finding) | [G0345 v934](../../claims/Yin_C_G0345_v934.md#statement) | Reduced alignment, total measure, derivative estimate (1) for bounded pole count. |
| [Finding](#finding) | [Primitive orbits](../../claims/Yin_C_G0345_v934.md#orders) | Exact orders including one, complete orbits with signed multiplicities, pole count and largest-orbit ratio. |
| [Finding](#finding) | [Variance and factorial moment](../../claims/Yin_C_G0345_v934.md#variance) | Both estimates in (3) for arbitrary finite nonempty order sets, including small means. |
| [Finding](#finding) | [Finite weighted sums](../../claims/Yin_C_G0345_v934.md#kmy) | Divergent extension, disjoint numerator regime, unrestricted weights and exponent interpolation in (4). |
| [Finding](#finding) | [Positive support](../../claims/Yin_C_G0345_v934.md#positive-support) | Zero-weight issue, restriction on both sides and strict quality increase. |
| [Finding](#finding) | [All numerator pairs](../../claims/Yin_C_G0345_v934.md#large-radii) | Local factors and lifted overlap (5)–(6), including equal orders, and the divisor and error estimates (7)–(11). |
| [Finding](#finding) | [One interval](../../claims/Yin_C_G0345_v934.md#one-interval) | Comparison with the special range where the product of unmatched prime powers is controlled by the scaled overlap. |
| [Finding](#finding) | [Arbitrary orders](../../claims/Yin_C_G0345_v934.md#all-orders) | Four pair classes, movement of the reciprocal cutoff and summability independent of the order range. |
| [Finding](#finding) | [Gaps and pairs](../../claims/Yin_C_G0345_v934.md#gaps) | Middle-half variance estimate (12), singleton convention and close-pair estimate (14) for multiplicity levels. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0345_v934.md#degree) | Signed Fourier identity, zero mode, kernel norm and integer level bound (16)–(18). |
| [Finding](#finding) | [Derivative logarithm](../../claims/Yin_C_G0345_v934.md#derivative) | Simple residues, values at zero and infinity, integrability and positive part estimate (19)–(20). |
| [Finding](#finding) | [Slit map](../../claims/Yin_C_G0345_v934.md#slit) | Large-gap bound, conformal image, center and derivative in (21)–(22). |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0345_v934.md#harmonic-measure) | Both boundary preimages, density and lower bound (23)–(24). |
| [Finding](#finding) | [Other poles](../../claims/Yin_C_G0345_v934.md#poles) | Backward distances, Jensen signs, both orientations and cost (25)–(27). |
| [Finding](#finding) | [Sum of densities](../../claims/Yin_C_G0345_v934.md#density-sum) | Near and far bounds and (28)–(30) with exponent sixteen for selected endpoints. |
| [Finding](#finding) | [Pole sums](../../claims/Yin_C_G0345_v934.md#near-pairs) | Restriction of (31)–(32) to separated initial endpoints while keeping the full count. |
| [Finding](#finding) | [Dyadic summation](../../claims/Yin_C_G0345_v934.md#cutoffs) | Logarithmic factor and short-gap summation at equal radii. |
| [Finding](#finding) | [Signed difference](../../claims/Yin_C_G0345_v934.md#cancellation) | Identity (38), integrability, degree cancellation and lower bound for the whole polynomial. |
| [Finding](#finding) | [Separation substitution](../../claims/Yin_C_G0345_v934.md#gap) | Divergence of the logarithmic integral for small positive whole measure only. |
| [Finding](#finding) | [Full observation](../../claims/Yin_C_G0345_v934.md#limits) | Exact recovery from the quotient and denominator, factor limitation and open general case. |
| [Finding](#finding) | [Selected v934 evidence](../../claims/Yin_C_G0345_v934.md#decision-primitive-orders-and-slits) | Identity of the adopted argument, graph qualification and earlier finding at the used scope. |
| [Finding](#finding) | [Reduced alignment](../../claims/Yin_C_G0345_v932.md#statement) | Degree, common factors and constant terms only. |
| [Finding](#finding) | [Translated logarithms](../../claims/Yin_C_G0345_v932.md#fourier) | Single-root translation and finite signed sum in (4). |
| [Finding](#finding) | [Radial limit](../../claims/Yin_C_G0345_v91.md#fourier) | Nonconstant coefficients at one root and integrable domination, without a squarefree restriction on its order. |
| [Finding](#finding) | [Derivative identities](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one and the rational logarithms. |
| [Finding](#finding) | [Boundary cost](../../claims/Yin_C_G0345_v901.md#boundary) | Equation (10) for complex roots in both regions, including boundary roots and constant polynomials. |
| [Finding](#finding) | [Linear observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Even degree and hypotheses of the comparison only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Scope of the rational affine obstruction, compared with exact recovery of the original polynomial. |
| [Finding](#finding) | [G0147 v204](../../claims/Yin_C_G0147_v204.md#separation) | Equation (1) for the integral pair P and 1, correcting products 1 and X, center zero and normalized arclength. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Integral normalization, interior conjugate, prime-power discrepancy and bounded removal operators. |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0147_v204.md#blocks) | Centered logarithm estimate, deletion and simultaneous exponent partitions. |
| [Finding](#finding) | [Interior discrepancy](../../claims/Yin_C_G0147_v204.md#rotations) | Least possible Taylor order, character bound and mixed difference at maximal radius. |
| [Finding](#finding) | [Power fibers](../../claims/Yin_C_G0147_v204.md#powers) | Proper divisors, noncancellation of the first power, congruences and integral first coprime coefficient. |
| [Finding](#finding) | [Frequency rows](../../claims/Yin_C_G0147_v204.md#rows) | Reselection of rotations, measure budget, coefficient lower bound and simultaneous norm contradiction. |
| [Finding](#finding) | [Logarithmic separation](../../claims/Yin_C_G0147_v204.md#consequences) | Passage from (2) to (1) using the integer presentation and pair height only. |
| [Finding](#finding) | [Selected separation evidence](../../claims/Yin_C_G0147_v204.md#decision-quantitative-separation) | Adopted proof and dependencies for (1), excluding the separate doubling and sample applications. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) with the actual pair P and X. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real bounded series, combined energy and separation at the first nonzero integer coefficient. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison, centering, second and fourth moments. |
| [Finding](#finding) | [Integer length](../../claims/Yin_C_G0147_v203.md#estimate) | Double exponential length for the unreduced integral pair with Haar probability. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Covering, disjoint increments, termination and box size in (2). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Entropy deficit, finite rounded lists, separation and exact presentation. |
| [Finding](#finding) | [First unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | First bound in (1) for equal-degree complex pairs with constant term one and possible common circle zeros. |
| [Finding](#finding) | [Rotated quotients](../../claims/Yin_C_G0909_v4.md#mixed) | Congruences, normalization and boundary argument only, with existence supplied by v204. |
| [Finding](#finding) | [Joint norm](../../claims/Yin_C_G0909_v4.md#operators) | Frequency sets indexed by the gcd and triangle inequality for row-dependent rotations. |
| [Finding](#finding) | [Ked07](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Absolute prime count error in Theorem 4 at modulus one, also for the separation argument. |
| [Finding](#finding) | [KMY25](../literature/KMY25/Yin_U001.md#defect) | Zero weights in Lemma 10.1 and positive support, excluding the cross-reference as proof. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive factorization and integrality for orbits and the aligned example. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar integral and logarithmic singularities. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product on printed p. 322, with leading coefficient and multiplicities. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), applied separately to numerator and denominator with possible boundary zeros. |
| [Finding](#finding) | [Gauss lemma](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic reversals in the separation argument. |
| [Finding](#finding) | [Kronecker source](../literature/MV226/Yin_U001.md#mv226-u001) | Version 1.0 at 25cfec7, Section 3. |
| [Finding](#finding) | [Kronecker criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk and nonzero constant term for the minimal polynomial of the inverse. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1, imaginary frequencies and normalized measurable sublevel sets. |
| [Finding](#finding) | [Meshulam](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 on the dual group below the least prime divisor, including prime powers. |
| [Finding](#finding) | [Kedlaya edition](../literature/Ked07/readme.md#edition) | Spring 2007 lecture and page location. |
| [Finding](#finding) | [KMY25 edition](../literature/KMY25/readme.md#author-version) | August author manuscript and pagination. |
| [Finding](#finding) | [Ked07 p. 3](../../literature/pdf/Ked07.pdf#page=3) | Prime counting convention and Theorem 4 with error exponent three. |
| [Finding](#finding) | [KMY25 p. 1](../../literature/pdf/KMY25--author-2024.pdf#page=1) | Authors, title and date of 21 August 2024. |
| [Finding](#finding) | [KMY25 p. 2](../../literature/pdf/KMY25--author-2024.pdf#page=2) | Normalization of the mean in (1.3). |
| [Finding](#finding) | [KMY25 p. 3](../../literature/pdf/KMY25--author-2024.pdf#page=3) | Count and disjointness, (2.1)–(2.2), Theorem 2 and its small-mean remark. |
| [Finding](#finding) | [KMY25 p. 7](../../literature/pdf/KMY25--author-2024.pdf#page=7) | Parameters in (5.1)–(5.2) for the weighted sums. |
| [Finding](#finding) | [KMY25 p. 10](../../literature/pdf/KMY25--author-2024.pdf#page=10) | Propositions 7.1–7.3, permitted weights, ordered sums, exponents and exceptional thresholds. |
| [Finding](#finding) | [KMY25 p. 11](../../literature/pdf/KMY25--author-2024.pdf#page=11) | Generic remainder at mean below one and the lower cutoff of one in its tail. |
| [Finding](#finding) | [KMY25 p. 13](../../literature/pdf/KMY25--author-2024.pdf#page=13) | Definition 1, density and allowance for zero singleton mass. |
| [Finding](#finding) | [KMY25 p. 14](../../literature/pdf/KMY25--author-2024.pdf#page=14) | Quality at fixed prime data, subgraphs and maximality. |
| [Finding](#finding) | [KMY25 p. 16](../../literature/pdf/KMY25--author-2024.pdf#page=16) | Lemma 8.6 and conversion of (9.1) to an edge mass bound. |
| [Finding](#finding) | [KMY25 p. 22](../../literature/pdf/KMY25--author-2024.pdf#page=22) | Lemma 10.1, degree threshold and strict alternative. |
| [Finding](#finding) | [KMY25 p. 23](../../literature/pdf/KMY25--author-2024.pdf#page=23) | Deletion step and the use of maximality for Lemma 8.6. |
| [Finding](#finding) | [R1836](Yin_R_G1836_v1.md#finding) | Independent evidence for the unchanged parts of v934 used here, including its qualifications on the graph estimates. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Argument and bindings through v204 (1) compared with current text, without assuming matching historical bytes. |
| [Finding](#finding) | [R1831](Yin_R_G1831_v1.md#finding) | Alignment, Fourier normalization, root formula attribution and the same separation application. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Boundary and signed identities in v901 (3) and (10). |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Integer length and the restriction to normalized arclength. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Reflection and Fejér calculation for the first coefficient bound. |
| [Finding](#finding) | [R1171](Yin_R_G1171_v1.md#finding) | Congruences and joint frequency estimate, excluding the old noncancellation assumption. |
| [Finding](#finding) | [R0562 v91](Yin_R_G0562_v91.md#cyclotomic-monomial-growth) | Single-root boundary limit only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and completion criteria for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected Task and actual scope only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total logarithmic measure and both alternatives, for scope only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common question adopted by the individual Task. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope and full arithmetic observation requirement only. |
| [Finding](#finding) | [Aligned constructions](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | Whole differences and separate factor limitations for comparison only. |
