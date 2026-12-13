---
author: Yin
---

# Independent review of the factorization for bounded residue support at large primes

<a id="finding"></a>
## Finding on the entire argument

At 2026-12-12T19:13 UTC I found [G0345 v904](../../claims/Yin_C_G0345_v904.md#statement) mathematically valid and recommend acceptance at its stated scope, including the auxiliary assertions, (1), (26) and the two distinct three-class comparisons.
I reviewed the working file with SHA-256 `B91CF44F6A4589AE41B20103D0BF0F26F9C88F1B81B805B8460327550EC72C60`.
I was the separate reviewing agent for Sheng Yin and had no part in development or repair.
I received the fixed candidate, assignment and applicable rules without proposer discussion, explanations or defenses.
I checked the mathematical premises and formed my findings before comparing the prior project findings identified below.
I used no previous verdict on v904.
This is a proof review in ordinary mathematics, with no machine formalization, adoption or Task completion decision.

For each fixed row bound and all sufficiently large primes, all the measure below the positive cutoff comes from the common substituted factor.
The remaining polynomial has the asserted bounded signed product and coefficient sum even at zero measure.
I read the absence of bounds in the statement as absence of extra hypotheses on the input.
For example, the conclusion itself excludes off-circle zeros for primitive rows in the small range.
There is one minor page clarification for the second example below.
I found no unresolved mathematical dependency.

### Normalization and first discrepancy

The probability integral gives the total logarithm, with each linear factor contributing the log of the larger of one and the root modulus.
The leading coefficient contributes separately.
For the reversed polynomial the same integral bounds the log modulus of the nonzero constant coefficient.
Thus removing the lowest monomial and choosing the sign works below any cutoff less than \(\log 2\).
A shift permutes residues and changes their rows by Laurent units.
The normalized row of residue zero has constant one, so no common variable or content factor is possible.

A common nonzero root would give a common primitive integral factor by its minimal polynomial and Gauss's lemma.
Division by the signed gcd with constant one preserves the occupied residues and can only decrease the measure by additivity and power invariance.
The resulting vector \(f=(z^r U_r(z^p))_r\) is nowhere zero, including at the origin.
Every observed polynomial has constant one.
The single row gives \(T=1\), including the constant case, and degree less than \(p\) gives constant rows.
For \(1+c z^n\) with \(c\ne0\) integral and \(n>0\) the measure is \(\log|c|\).
A unit coefficient gives the indicated signed products when \(p\nmid n\) and \(p>2\), while \(p\mid n\) leaves only one row.

In the formal product each new coefficient fixes exactly one integer exponent, with sign reversed in the unmatched quotient.
Through degree \(J-1\), division by the earlier active product leaves only powers of \(z^p\), proving (3) after cross multiplication.
No bound on these inactive factors or analytic convergence of (2) is needed.
The length bound on \(T_0\) gives the supremum bound \(A\) in the disk, and its binomial numerator rules out zeros there.

### The grid and the local Riesz estimate

For \(k\ge2\) the \(B^{k-1}<p\) boxes in (4) produce a nonzero difference which is a unit modulo the prime.
The translated distinct frequencies have width \(h\le2p/B=o(p)\) at fixed \(k\).
The circle supremum is at least the coefficient Euclidean norm.
For a nonzero sum with \(m\) distinct purely imaginary frequencies, the exponential factor in Turán–Nazarov is one.
On a positive-measure sublevel set at fraction \(0<x<1\) of the supremum the inequality gives relative length at most \(C x^{1/(m-1)}\) if \(m\ge2\).
This is bounded by \(C x^{1/(k-1)}\) for \(m\le k\), and a single nonzero term has empty sublevel set.
Multiplying the squared-modulus difference by the degree-\(h\) monomial bounds the number of boundary points by \(2h\) unless the difference is identically zero, excluded at the given level.
Each interval and isolated point costs \(O(1/p)\) in grid discrepancy, uniformly even at shrinking levels.
For a fixed number of selections the union of thin neighborhoods of prior proper spans misses part of any half-grid by (4) applied to unit normals.
The resulting successive distances bound each determinant below, and the row norms bound the other singular values above.

In either contradiction for (A) or (5), the failed constants can tend to infinity.
For (5) let the prime thresholds also tend to infinity.
The exceptional indices then number more than \(p/4\), with zero counts uniformly \(o(m_*)\).
The admissible disk centered at the origin with radius \(1/4\) already covers the target of radius \(1/8\).
The near-maximal choice therefore gives \(M\ge m_*/2\), and all centers within \(2s_b\) have admissible radius at least \(s_b/2\).
A bounded cover there gives doubled mass \(O(M)\).
Rescaling preserves zero counts and transports the Riesz measure with no area multiplier left over.

The envelope is continuous by spanning, in the orbit case also by the mean square identity for the distinct characters.
The choice \(3/2<R<2\) avoids all scalar zeros on the circle and every charged circle.
The harmonic extensions of the scalar logs are bounded above by \(h\).
Subtracting the disk potential from its Poisson extension gives the nonnegative Green kernel in the candidate.
The boundary interchange is justified by the uniform absolute log integral, using the positive part bound \(\log4\) and mean \(\log\max(R,|a|)\).
The interior bound \(\log(4/|z-a|)\) has uniformly bounded area integral on the disk of radius \(4/3\).
Thus \(w\le0\) has bounded \(L^1\) norm there, and for each selected scalar the Poisson extension of the boundary values of \(v_j\) exceeds \(v_j\) by a nonnegative function of norm \(O(N_j/M)=o(1)\).
Here \(N_j\) can be taken on the original large disk.
The Poisson bounds force compact divergence to minus infinity if the central values do so, and otherwise a bounded subsequence at the center gives local compactness by the differentiated kernel.

For fixed forms the ratio of the full maximum to any \(k\)-subset maximum is at most \(\sqrt{k}K^2\).
After division of the logarithms by \(M\), no such subset can have all harmonic parts diverging negatively, by the integral bound on \(w\).
The maximum error in local \(L^1\) is bounded by the sum of the potential errors.
After simultaneous subsequence extraction, all subset maxima thus have the same continuous limit.
Among \(2k-1\) indices at least \(k\) attain it at each point, or a \(k\)-subset misses it.
Some fixed attaining subset has a set of coincidence with interior by the finite closed covering.
Harmonic uniqueness makes those \(k\) functions identical throughout, and the limit equals their maximum everywhere.

For the orbit the relative smallness threshold in (4) is at most \(\sqrt{k}e^{-\sqrt M}\) after normalizing \(f\).
Restricting to the exceptional indices costs at most four.
Area averaging gives a single index for each input with exceptional area \(o(1)\) and \(0\le w-v_\zeta\le M^{-1/2}\) elsewhere.
Divergence of its harmonic part would force the integral of \(-w\) on any fixed interior subdisk to diverge even after dropping that exceptional set.
With a finite harmonic limit the exceptional integral of \(w-v_\zeta\) is at most that of \(-v_\zeta\), hence tends to zero by local boundedness of the harmonic parts and the small potential norm.
Both arguments now give a harmonic limit in local \(L^1\).
Testing against the Laplacian of a smooth nonnegative cutoff equal to one on the unit disk contradicts normalized mass at least one.
This proves (A) and (5).
Averaging the latter over at least \(3p/4\) good indices loses at most \(4/3\) on the mean count in (A').

At most a quarter of the grid can exceed four times the average count, including the zero-average case.
This leaves at least half for the conditioned \(k+1\) choices with the full envelope, separately on each disk.
For general fixed forms the two annihilator choices exist by independence and avoidance of finitely many proper subspaces.
They are independent vectors, so their exponential combination never vanishes and each observed function is a nonzero exponential times a constant.
The derivative jump on the line gives mass \(N/\pi\) per unit length, with chord length tending to two.
This excludes even \(2k-2\) fixed forms in the indicated range \(k\ge3\).
It imposes no such obstruction on the selected orbit samples, and \(k+1=2k-1\) for \(k=2\).

### Absorption on the annuli

The centered means of the individual rotations lie in \([0,\mu]\), and those of the old product vanish.
For (6) the central value of either envelope is zero and continuity permits the lower radius to decrease to zero.
Open or closed disks give the same radial integral.
At \(\mu\le1/4\) the cost \(\log(4/3)>1/4\) excludes a zero through radius \(3/4\).
The finite cover and (A') bound the mass through \(1/2\).
Each nonnegative harmonic difference \(h_c-\log|P_\zeta|\) is at least \(H_c/3\) at \(1/4\), and their minimum is \(h_c-u\).
By (6) the mean difference from \(1/4\) to \(1/2\) costs at most this mass times \(\log2\).
This bounds \(H_c\) and also the central contribution at larger radii by adding at most another mass times \(\log2\).

The separated disks have count \(O(1/d)\) by packing in an annulus of area \(O(d)\).
Depths in their eightfold enlargements lie in \([0.92d,2.08d]\), giving bounded overlap across as well as within scales.
Thus \(d\) at a counted point is controlled by its Jensen weight, giving (7) for the mean count, the single count and the old envelope by monotone convergence.
On the original annulus the weight is at most \(4d\).

For \(R=e^{-1/J}>1/2\) the analytic multiplier of modulus \(e^{-h}\) preserves the vanishing order in (3).
The maximum principle applied after division by \(z^J\) gives (8) with \(2A\).
Scales \(d\le K/J\) meeting the target have \(d\ge1/(4J)\), hence cost \(O_k(1+\log K+\mu)\).
At larger depths the enlarged disks are inside \(R\).
On disks meeting a zero of \(P_1\) in the enlargement, (7) pays for both the constant and the average in (A').

On the remaining enlargements \(W\) is nonnegative harmonic, and its radial means in the full disk are at most \(\log A+H_0\) even on circles containing zeros of \(P_1\).
For a bad disk the lower Poisson ratio on \(D_b\) is \(7/9\).
It costs at least a constant times \(Jd^3\) in area integral, against total \(O(d(\log A+H_0))\) with overlap.
Thus the weighted count is \(O((\log A+H_0)/(Jd))\).
The sum of \(1/(Jd)\) here is at most \(2/K\).

On \(2D_b\) of a good disk the upper ratio \(5/3\) gives \(W\le Jd/8\).
The quotient error is at most \(2\exp(1-(0.98-1/8)Jd)\) by division in (8).
Each maximum contains the identity ratio, so the log difference costs no more.
The individual logs are harmonic there and the scaled cutoff has bounded integrated absolute Laplacian.
This gives the stated comparison of masses without differentiating a pointwise error estimate.
The exponential errors are summable after weighting by \(d\) and counting the disks.
The other cost is \(O(\log A)\) by (7).
Only the bad disks feed back \(H_0\), with coefficient at most \(C_k'/K\) independent of \(A,J,K\).
Taking \(K\ge\max(100,2C_k')\) closes the estimate.

For radius \(t\ge1/2\) below one only depths \(d\ge(1-t)/2\) enter outside the center.
Summing the counts and removing the weights in (7) gives \(O_k((1+\mu)/(1-t))\) for the enclosed mass.
Integrating with \(dt/t\) as in (6) accounts also for the old mass whose weight increases.
The ratio of the two boundary distances is at most \(2L\) by the stated exponential inequalities when the radius increases, starting at \(\max(R,1/2)\).
The central estimate covers smaller radii and \(J=1\).
This proves (B) with the required uniformity.

### Damping, Fourier cutoffs and ordered inversion

For \(N=LJ\) and \(r=e^{-1/N}\) both damped products have constant one and measure in \([0,\mu]\).
The pointwise absolute log difference equals twice the log maximum minus the two logs almost everywhere, giving (9).
The germ difference is exactly the difference of the dilated and rotated logarithms of \(P/T_0\).
Its \(n\)-th term carries \(r^n(1-\zeta^n)\).
All multiples of \(p\) disappear, and every divisor of an index prime to \(p\) is prime to \(p\), proving (10) with no earlier contribution.

For a reflected parameter \(\alpha\), the boundary quotient has modulus \(|\alpha|\) and its denominator has its zero outside the closed disk.
This proves the reflected identity also for complex coefficients and coincident products.
Parseval at constant term one gives (11), bounded by \(4e\mu\) for the squared error.
The positive Fourier coefficients of the real part of the outer logarithm are half the analytic coefficients.
Unit-modulus parameters are allowed by the square summability of \(1/n\) and radial convergence.
The logarithmic derivative in (12) is needed as a germ only, and the two reflected derivative terms have opposite signs in the indicated order.

For the symbols used in (13) the sum of absolute second differences is at most \(\operatorname{Var}(\psi')/M\) by integrating over one mesh step.
This includes the single corner of \(x_+\eta(x)\).
The bounds \(O(M)\) and \(O(1/(M|1-e^{i\theta}|^2))\) give uniform kernel integral.
Because frequencies are nonnegative, applying the smooth cutoff that equals one through \(2M\) to each analytic factor changes no needed coefficient.
The bounded factors cost at most \(e^{2\mu}\) before the uniform multipliers.
Using \(x_+\eta(x)\) on \(2G_\zeta\) controls the differentiated logarithm in \(L^1\), and \(\phi(x)/x\) on \(E/M\) gives precisely division by \(n\).
The dyadic sum is
\[
 \eta_0\big(n/(2^{\lceil\log_2 L\rceil}J)\big)-\eta_0(2n/J),
\]
equal to one from \(J\) through \(N\).
Lower coefficients vanish.
The final smooth multiplier undoes the damping on that prefix at bounded cost, giving the square of the logarithm in the norm bound.

Through \(n_h\), (10) charges each actual active coefficient at most \(2\sum_{d\le L}1/d\) times its magnitude.
In the convolution in (14) each shift costs at most \(\|D_0-1\|_2\) since \(j/n\le1\).
Undoing the damping costs at most \(e\).
Averaging and correcting only this prefix therefore costs \(O((1+\log L)\sqrt\mu\,S_h)\) in \(L^1\).
No bound on \(S_h\) was assumed.
The corrected coefficients vanish at multiples of \(p\), and dilation by \(b\le L<p\) preserves this vanishing through \(n_h\).
At \(n=dm\) with \(m\ge J\), every divisor of \(d\le L\) participates, leaving multiplier \(d^{-1}\sum_{b\mid d}\mu_{\rm M}(b)\).
This restores exactly the signed exponents, with no intervening nonzero terms.
Later coefficients cannot alter their ranks.

The ordered inequality applies to the whole finite polynomial with arbitrary complex tail.
Only after applying it can one drop the nonnegative tail on its lower-bound side.
The extra dilation cost is at most \(1+\log L\), giving the powers \(\log^3(2L)\) and \(\log^2(2L)\) in (15).
Writing \(X_0=C(k,A)\log^3(2L)\), one may take \(h_0=\lceil 2e^{2X_0}\rceil\) since the sum of \(1/(j+1)\) through that rank is at least \(\log((h_0+2)/2)>2X_0\).
After fixing \(L,h_0\), the error absorbs for all \(h\le h_0\) by \(S_h\le(h+1)\sum_{j\le h}|a_{n_j}|/(j+1)\).
Integrality excludes rank \(h_0\), and at the actual rank the absolute sum is at most \(2X_0(h_0+1)\).
This implies (C) with a constant independent of \(L\) and an onset allowed to depend on \(L\).

### The lift and the bound independent of earlier stages

The number of exponents of \(T_0\) is at most \(\ell(T_0)\) by integrality.
Together with the old and new active indices this gives bounded cardinality for fixed \(k,A,L\).
Pigeonholing with \(p>B^{|\mathcal I|}\) works even with repeated or zero residues, and every active index gets nonzero \(e_n\).
Clearing the old denominator uses at most \(A\) old indices and one polynomial exponent.
In (17) a term through \(LJ\) uses at most \(L\) new indices and one polynomial exponent, including repetitions from negative powers.
The two bounds on the sum of absolute representatives are \((A+1)p/B\) and \((L+1)p/B\), both strictly below \(p/2\).
Consequently all contributions to a given degree have exactly its centered representative, before any cancellations.
This proves (16) after division by a formal unit and proves the prefix assertion in (17).
Removing the inactive factors multiplies by a series in \(z^p\), so only residues from \(S\) can survive there.
No extension of this support bound to the full series is needed.

At \(t=1/D\) half damping gives the factor bounds in (18) by the binomial and geometric series.
The entire old product costs at most \(A\).
For \(jJ\le n<(j+1)J\), including the final singleton at \(LJ\), (C) through \(\min(j+1,L)J\) gives the displayed majorant since \(\log^3(2j+2)=o(j)\).
Only finitely many instances of (C) are imposed on the input.
Thus the majorant is independent of \(L\), and the other half of the damping gives (19) even for an infinite tail.

Every damped binomial has radius below one and nonzero second frequency, giving zero mean for its log modulus in \(y\) at each fixed \(z\).
Hence \(1\le M_z\le C(k,A,t)\).
The new logs are absolutely bounded in sum by (18).
For an old radius above \(1/2\) the squared distance in the proof is at least \(2\theta^2/\pi^2\) on \([-\pi,\pi]\).
This gives a uniform fourth moment per old log, also immediate at smaller radii.
The \(L^4\) triangle inequality with total old multiplicity at most \(A\) suffices even for dependent factors.
For \(v\le V\), \(\epsilon e^v\le\sqrt\epsilon<1/2\) and \(\sup|G_t|\ge M_z-\epsilon\).
Thus the factor three is sufficient and the prefix is never identically zero in \(y\).
The sublevel bound applies also to Laurent powers and fewer than \(k\) surviving terms.
Integration through \(V\) costs at most \(2c_k(k-1)^2\) after enlarging \(c_k\) for small levels.
The excess second moment is at most \(C'(k,A,t)/V^2\).
Choosing \(L\) large enough to reduce this to one, then taking inputs sufficiently late, removes all previous-stage dependence from (20), since the second moment of the log is the variance of \(Z_z\).

The full log series converges absolutely for each damped input.
Coincident harmonics add in the two actual frequency coordinates.
Positive first coordinates separate the series from its conjugate, giving the factor \(1/2\) in Parseval and \(R_k^2=2e^2C''_k\) in (21).
For \(n\le DJ\) all divisor arguments are distinct and still in the estimated range.
The inversion tail for \(h>H>4R_k^2\) costs at most \(R_k/\sqrt H<1/2\).
Thus a nonzero integer \(\alpha(\gamma)\) needs \(|b(\gamma/h)|\ge1/(2(1+\log H))\) for some divisor \(h\le H\).
There are at most \(4R_k^2(1+\log H)^2\) such coefficients, each giving at most \(H\) possible positions, and full inversion bounds each magnitude by \(\sqrt2 R_k\).
One can use
\[
 B_k=\max\{1,\lceil 4\sqrt2\, H R_k^3(1+\log H)^2\rceil\}
\]
with a fixed integer \(H>4R_k^2\) chosen from \(k\) alone.
This proves (D) including all old indices, without assuming that arbitrary harmonics retain centered representatives.

### Division and termination

In (22) the coefficient at \(h+d_j\) involves only indices \(i\le j\).
Substituting the earlier choices leaves precision \(N+1-(j-1)b\ge b+1\).
The right side has degree at most \(u_0+(j-1)(v_0-b)\) and vanishes through degree \(b-1\).
Division by the signed monomial therefore takes place over the integers and loses exactly the allowed \(b\) orders of precision.
This gives (24), with zero allowed when the degree bound is negative.
The length of the \(j\)-th choice is at most \(\ell(U)(1+\ell(V))^{j-1}\) by the stated recurrence.
The final residual has order at least \(N+1-sb\) and degree at most \(u_0+s(v_0-b)\le N-sb\), hence vanishes, also for \(b=0\) or constant denominator.

At a gap, every denominator binomial has a unique highest \(y\)-term with signed monomial coefficient since \(e_n\ne0\).
The empty product also qualifies.
Here \(u_0+s v_0\le k B_k DJ<LJ\), the two lengths are at most \(2^{B_k}\), and the prefix has constant one and at most \(k\) powers of \(y\).
Specializing the exact division at \(y=1\) leaves a denominator with constant one.
The quotient has only numerator zeros and its length is bounded by the sum in (25), without a factor for the number of earlier stages.

If the total exceeds \(B_k\), even infinitely, take only the first \(B_k+1\) entries with absolute multiplicities.
After subselection all adjacent ratios have extended limits.
Products of finitely many bounded ratios give one fixed \(D\) within each group.
At a diverging ratio no repetition straddles the boundary eventually.
Thus each nonfinal group ends with complete multiplicities and permits division after (D), restarting with \(A=\max(1,B_k,C_k)\).
The final (D) sees the entire list even if its last multiplicity was truncated, a contradiction.
There are only finitely many choices of ranges after fixing the groups, and the bound in (D) was obtained before choosing those groups.

To prove polynomiality after the count, the second subselection fixes the full count.
The empty list gives one and the last nonempty group has an unlimited gap, so division applies there too.
The germ of \(P/T\) belongs to \(\mathbb Z[[z^p]]\), hence the rational function is invariant under the grid.
A finite pole would be nonzero and require \(p\) distinct zeros of \(T\) on one orbit.
Each numerator binomial can cover at most one by invertibility of its exponent modulo \(p\).
For \(p>B_k\) there is no such pole.
The resulting polynomial has the form \(H(z^p)\) with integral coefficients by its germ, and comparison of rows forces \(H=1\) by primitivity and normalization.

Failure of a common prime threshold and positive cutoff for the fixed bounds would give failures with \(p>i\) and \(0\le\mu<1/i\).
This is precisely the excluded sequence.
Taking finite extrema over row counts, with \(B_1=0,C_1=1\), and restoring the gcd gives (1).
The signed product has measure zero by additivity after clearing denominators, proving the primitive-row gap and \(m(P)=m(G)\) for the original polynomial.

### Cofactors and endpoints

For \(p>\max(p_k,k)\), removing the monomial and sign from \(QV\) in the small case preserves \(\alpha\ne0\) as a root.
The torsion part cannot contain it, so \(S_p\) divides the common row factor by monic division.
Restoring the monomial preserves the asserted divisibility.
Every embedding of the smaller field has \(b_p\) extensions by separability, so \(b_p m(S_p)=p\,m(Q)\) with total measures.
Also \(b_p\le p\) by the power equation.
The integral quotient has nonnegative measure, so \(m(QV)\ge m(S_p)\) and \(m(V)\ge(p/b_p-1)m(Q)\) in the small case.
The complementary case supplies the other branch of the minimum in (26).

If the predicted cost equals the cutoff, the lower bound still holds even though the divisibility implication is strict in its hypothesis.
The witness \(S_p(z^p)(1+\cdots+z^{k-1})\) has the predicted cost because the geometric sum has measure zero.
The witness vanishes at \(\alpha\), so \(Q\) divides it by monic division, and the \(k\) classes are disjoint.
It works throughout the asserted range with no degree cap.
For one class the shifted multiple is already a polynomial in \(z^p\), so direct evaluation gives the minimum at every prime and every measure.
Whenever divisibility holds, the divisor has nonzero constant term and survives removal of the lowest monomial, giving the span bound.

For \(d<p-1\), the norm \(a\) satisfies \(a^p=\beta^{b_p}\) and \(\gcd(b_p,p)=1\).
The stated Bézout combination gives a \(p\)-th root \(t\) of \(\beta\) in the smaller field.
If \(b_p>1\), then \(\alpha/t\ne1\) is primitive of degree \(p-1>d\), impossible.
At equality in the degree comparison, \(\xi^2\) is primitive for \(p\ge5\), and translation gives the monic minimal polynomial with constant \(\Phi_p(-1)=1\).
The modulus \(2\cos(2\pi/p)\) is positive and differs from one.
Odd powering is injective on the real cosine values, so precisely the pairs \(j,p-j\) coincide and \(b_p=2\).
This tests only the degree hypothesis.
For cyclotomic padding with \(m(Q)<\delta_k\) and at most \(k\) occupied classes, the whole nontorsion multiset is exactly that of \(Q\).
Rotation preserves it by (1), and comparison at zero fixes the proportionality scalar of the rotated polynomial.
This forces every exponent into \(p\mathbb Z\), contradicting primitive support differences even for padding to a single class.

### Sharpness and the scope of the comparisons

The [two-class comparison](../../claims/Yin_C_G0345_v903.md#statement) uses the effective order \(n=d/\gcd(d,b)\), equal to \(p\) for two distinct classes at a prime.
Its lower estimate is \(\log\theta-O(\log(2n)/n)\) outside the signed-translate case.
That case has zero measure at unit row gcd.
For the sharp example \(f(X)=X^3-X-1\) and its reverse \(g\) are coprime by irreducibility and nonreciprocity.
The cubic has one real root \(\theta>1\) and a conjugate pair of modulus \(\theta^{-1/2}\).
Delay one gives effective order \(d\), and the \(Y\)-linear polynomial \(f(X)+Yg(X)\) has fiber measure \(\log|f(X)|\) almost everywhere because the two moduli coincide.
Specialization therefore gives the limit \(\log\theta\), including along primes.
This is sharpness of the lower limit for whole sums, with no assertion of a sharp finite-prime inequality or irreducibility of the attaining family.

For the first three-row example the rows are \(X^2-X+1,-X,-1\) and adjacent exponents force support gcd one.
In [v306](../../claims/Yin_C_G0345_v306.md#input) the trace polynomial reduces to \(X^p-X-1\).
The Frobenius iterates \(a+j\) first return at \(j=p\), proving degree \(p\).
At \((p-1)\pi/p\) and \(\pi\) the trace equation has opposite strict signs for every prime \(p\ge5\).
An interior trace has negative discriminant in that real embedding, so adjoining a root of the reciprocal quadratic doubles the degree.
The specialization of \(y+y^{-1}-1-x-x^{-1}\) at \((1,p)\) recovers the polynomial up to a monomial.
The fiber contributes only for \(1+2\cos s>2\), giving the stated positive integral \(I\) with factor \(1/\pi\).
Concavity gives \(3I\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))\).
Its argument is below \(27/20\), whereas \(\cosh(3\log\theta)>(23/10+10/23)/2>27/20\).
Thus the plastic lower limit fails even with irreducibility.

For \(P_{23}(z^p,z)\), the first two rows differ by \(X^2\) and the first has constant one.
All three residues are distinct already at \(p=3\).
The direction is \((p,1)\), distinct from [v311's signed specialization](../../claims/Yin_C_G0345_v311.md#specialization).
For both directions used in v904 the shortest perpendicular sup norm is \(p\).
The theorem for fixed Laurent polynomials allows torus zeros and the limiting multiplicative measures are positive, so taking logs is valid.

I checked [v311 (12)–(14)](../../claims/Yin_C_G0345_v311.md#integral) by expanding the degree-two Haar cover \((x,Y)\mapsto(x^2,-x^{-1}Y)\).
After removing \(xY\) the quadratic trace is \(t-1/t\) for \(t=2\cos\vartheta\ne0\), and the leading factor has zero log measure.
The density \(1/(\pi\sqrt{4-t^2})\) and symmetry give a positive contribution on \(0<t<\sqrt2-1\) with integrable log singularity.
Squaring the discriminant estimate leaves slack \(8t^4\).
The upper integrand \(-\log t-2t^2\) stays positive through \(b=5/12\) since \(1-b>2b^2\).
The degree-five exponential sum at \(219/250\) exceeds \(12/5\) by \(21863182783/39062500000000\).
With the displayed bounds on \(\pi\) and \(\sqrt{551}\), the rational upper bound is \(2376350/9948933\), below \(6/25\) by \(284848/248723325\).
Thus a whole-polynomial cutoff for three rows cannot exceed \(m(P_{23})\).
This gives no irreducibility for the switched specialization and no assertion of optimality or attainment of that cutoff.

A common substituted factor can retain the entire positive measure.
The argument gives no general supply of padded presentations with bounded row count and sufficiently small total measure.
A positive primitive-row gap uniform in \(k\) would cover the unrestricted problem by choosing the prime above both the degree and the threshold for that input's support size after normalization.
The proof gives only fixed-\(k\) constants and leaves the [individual](../../tasks/Yin_T_G0001_v1.md#contract) and [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer question open.

### Dependency and source findings

I checked the following passages directly and compared the applicable source units.
I accept the classical inputs at statement and application depth.
I did not audit the original papers in full.

- Deninger, arXiv:0905.0604v1, pp. 1 and 12, supplies the normalized log integral, integrability for nonzero Laurent polynomials and Theorem 14 in terms of \(M\).
  The normalized-height wording on p. 1 is unused.
  I checked Lawton's theorem as stated there, without auditing Lawton's original proof.
  For the fixed examples one can also check the limiting interface by truncating the logarithm below at \(-u\).
For each continuous truncation the specialized integrals converge to its torus integral by trigonometric approximation and eventual absence of any fixed nonzero perpendicular frequency.
  The specialized frequencies eventually separate, so the supremum is bounded below by the fixed coefficient norm.
  The pure-frequency sublevel estimate then bounds the discarded negative tail uniformly by integrating an exponentially decaying distribution.
- Hayman, TIFR 17, Part I, §1.2, printed p. 4, (1.2), gives the centered sign and multiplicity, including the zero weight of boundary zeros.
The polynomial rotations and old products in the centered counts have value one at zero.
  I used the centered corollary independently of the typesetting issue in the general display.
- [Cherry and Eremenko, math/0607743v2](https://arxiv.org/pdf/math/0607743v2#page=4), §3, pp. 4–5, define \(dd^c=\Delta/(4\pi)\) in area normalization.
  Their Theorems 3.1–3.2 use the log of the squared distance and half the difference of means respectively, so both give exactly \(\sigma=2dd^c\) with the candidate's kernel and (6).
  The functions extend subharmonically to neighborhoods of the smaller closed disks and have finite local mass.
  [Lemma 7.2 and Theorem 8.1](https://arxiv.org/pdf/math/0607743v2#page=12) explain the selection and majorant method.
  The omission hypothesis in Theorem 8.1 prevents importing it for the present zero counts.
- Theorem 2.1 of Bownik and Speegle, printed p. 556, gives the measurable-set estimate with an absolute constant and exponent \(m-1\).
  I checked the displayed formula in the journal layout, including the complex frequencies, and the hypotheses of [Nazarov, Theorem I, printed p. 5](https://www.mathnet.ru/eng/aa397).
  The latter scan's extracted display was unclear, so the precise formula check uses Bownik and Speegle.
  Their Proposition 2.2 alone would have the wrong uniformity.
- Theorem 1.1(i) of Jaming, Kellay and Saba, arXiv:2303.10919v2, with its specialization on pp. 3–4, gives \(1/26\) with denominator \(j+1\) starting at \(j=1\).
  Integer frequencies make the limiting time average the probability integral over a single period.
  Neither a size restriction on the tail nor a finite-time inequality enters.
- Bell, *Cyclotomic polynomials*, 12 April 2017, pp. 6–7, gives integrality and states irreducibility and the degree \(\varphi(p)=p-1\).
  Indeed \(\Phi_p(X+1)\) reduces to \(X^{p-1}\) modulo \(p\) and has constant term \(p\).
  A factorization into two nonconstant monic integral factors would give two constants divisible by \(p\), impossible.
- In [Boyd and Mossinghoff, §2](https://www.researchgate.net/publication/38338596_Small_Limit_Points_of_Mahler%27s_Measure), family (2–2) is on printed p. 405, while the value for \((2,3)\) is on p. 406.
  The precise locator for v904 line 931 is therefore pp. 405–406.
  The formula gives the displayed polynomial directly and its reported numerical value is unnecessary.
- Section 1 of [Eremenko, Xu and Zhang, arXiv:2609.23674v1](https://arxiv.org/pdf/2609.23674v1#page=1), pp. 1–2, discusses groups of zero-free functions in a zero-sum relation.
  This is background only.
  I found the precise citation in v904 but no entry for this comparison in the shared bibliography at inspection.
  The page clarification and bibliographic follow-up do not affect logical support.

I checked the individual reflection and germ identity in [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) with the source pair ordered as \(F=Y,G=X\).
Its first-unequal-coefficient conclusion is unnecessary, in particular when \(X=Y\).
The [earlier block proof](../../claims/Yin_C_G0147_v198.md#block) supplies a method.
The present error bound keeps \(S_h\) until absorption and does not import bounded stabilized coefficients.
Likewise [v343](../../claims/Yin_C_G0345_v343.md#lift) supplies the box argument without imposing reciprocity here.
The [spacing loss](../../claims/Yin_C_G0345_v902.md#comparison) is the minimum over the two lists of extreme exponents.
The [fixed-input rate](../../claims/Yin_C_G0345_v358.md#statement) fixes a reciprocal unit, two prescribed residues and a growing degree cap.
Neither comparison supplies a bound used in (1) or (26).

For the two-row threshold I checked the argument in v903 against [R1494](Yin_R_G1494_v1.md#finding) after my own inspection.
In particular the finite tests adapted from [Smyth, §§2–5](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma), printed pp. 170–175, use only output indices through twice the first discrepancy.
The strict contraction gives \(3/4<c<(\sqrt{17}-1)/4\).
The early branch forces \(40M^4-93M^2+40\ge0\), impossible by monotonicity on the stated interval and the endpoint \(\theta^2(40\theta-53)<0\).
The late branch forces \(1-c^2-c^3\ge0\), also impossible.
The common analytic denominator and diagonal dilation cost \(e^{H(s)+(b+2k)s}\) in that argument's notation.
The annular calculation charges both zeros and poles by their individual Jensen sums.
The centered coefficient test restores \(J|a_k|r^J\), and deleting only the nearest grid factor charges this derivative loss once.
The geometric remainder tends to zero for each input before setting \(s=1/(nJ)\).
These checks support the limiting comparison, which plays no role in the new factorization.

I compared the trace and integral checks with [R0562 v306](Yin_R_G0562_v306.md#prime-signature-obstruction-review) and [R0562 v311](Yin_R_G0562_v311.md#bm23-adjacent-review).
Only irreducibility and the first limit from v306, and the bivariate identity and integral from v311, enter the examples.
I also compared the relevant scopes of [R1162](Yin_R_G1162_v1.md#finding), [R1472](Yin_R_G1472_v1.md#finding), [R0562 v343](Yin_R_G0562_v343.md#prime-cyclic-row-gap-review), [R1493](Yin_R_G1493_v1.md#finding) and [R0562 v359](Yin_R_G0562_v359.md#exact-fixed-cost-review).
None of those earlier findings covers the new local estimates, scale absorption, modified inversion, lift or termination.
I checked these in v904 itself and found no circular dependence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0345_v904.md#statement) | All quantifiers and conclusions of (1), normalization, gcd, gap and degenerate cases. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v904.md#method) | Row primitivity, integral formal exponents, sequence setup, polynomial stage hypothesis and (2)–(3). |
| [Finding](#finding) | [Character sums](../../claims/Yin_C_G0345_v904.md#rotations) | Uniform small levels in (4), dilation, grid error and conditioning for every fixed sample count. |
| [Finding](#finding) | [Riesz mass](../../claims/Yin_C_G0345_v904.md#area) | Both local assertions (A), (5) and the average (A'), including the cited §3 normalization, kernel, compactness and contradiction. |
| [Finding](#finding) | [Selection and obstruction](../../claims/Yin_C_G0345_v904.md#samples) | Disk-dependent choices, full envelope, general fixed-form counterexamples and their exact range. |
| [Finding](#finding) | [Mean bound](../../claims/Yin_C_G0345_v904.md#height) | (6)–(8), central and annular estimates, feedback coefficient, change of radius and (B) for all real L at least one. |
| [Finding](#finding) | [First active range](../../claims/Yin_C_G0345_v904.md#prefix) | (9)–(15), analytic cutoffs, prefix correction, deletion, ordered inversion, absorption and uniform constant in (C). |
| [Finding](#finding) | [Lift](../../claims/Yin_C_G0345_v904.md#lift) | Separate no-wrap bounds for (16) and (17), signed denominators and sparse prefix only. |
| [Finding](#finding) | [Quadratic mean](../../claims/Yin_C_G0345_v904.md#quadratic) | (18)–(21), tails, moments, frequency collisions, integer count and the order of choices in (D). |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v904.md#gap) | General (22)–(24), highest coefficient, gap hypotheses, specialization and (25). |
| [Finding](#finding) | [Termination](../../claims/Yin_C_G0345_v904.md#termination) | Infinite expansions, repeated entries, both grouping arguments, invariant polynomial quotient and simultaneous thresholds. |
| [Finding](#finding) | [Cofactors](../../claims/Yin_C_G0345_v904.md#cofactors) | (26), arbitrary cofactors, exact minima, span, extension degrees, boundary example and cyclotomic padding. |
| [Finding](#finding) | [Three classes](../../claims/Yin_C_G0345_v904.md#examples) | Both families, row gcds, first irreducibility, strict inequalities, specialization directions and sharpness limits. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0345_v904.md#scope) | Dependence on k, role of integrality and common factors, source boundaries and unrestricted implication. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probabilities, integrability, total logarithm and root formula. |
| [Finding](#finding) | [Centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I §1.2 (1.2), multiplicities, boundary zeros and sign. |
| [Finding](#finding) | [Sublevel bound](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for nonzero pure-frequency sums with absolute constant, both grid and continuous uses. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i) and periodic specialization for arbitrary complex coefficients in increasing order. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | Minimal polynomial and degree at a prime for the degree criterion and endpoint. |
| [Finding](#finding) | [Fixed specialization](../literature/Den09/Yin_U002.md#den09-u002) | Theorem 14 on p. 12, sup-norm relation parameter and limits including zeros. |
| [Finding](#finding) | [Quadratic family](../literature/BM05/Yin_U001.md#source-quadratic-families) | Formula (2–2) and the pair (2,3) on pp. 405–406. |
| [Finding](#finding) | [Torus cover](../literature/BM05/Yin_U001.md#finite-cover-and-exact-control) | Determinant-two substitution and monomial at that pair. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v5.md#coefficient) | Individual factors, boundary log series and germ derivative identity (2). |
| [Finding](#finding) | [Block method](../../claims/Yin_C_G0147_v198.md#block) | Cutoffs, convolution and inversion as adapted, without a stabilization assumption. |
| [Finding](#finding) | [Short representatives](../../claims/Yin_C_G0345_v343.md#lift) | Only the simultaneous box construction and prime dilation. |
| [Finding](#finding) | [Spacing comparison](../../claims/Yin_C_G0345_v902.md#comparison) | Identification of the extreme-spacing loss only. |
| [Finding](#finding) | [Fixed cofactor comparison](../../claims/Yin_C_G0345_v358.md#statement) | Scope of the fixed-base, two-class degree constraint only. |
| [Finding](#finding) | [Two classes](../../claims/Yin_C_G0345_v903.md#statement) | Effective order, exception and lower limit used for comparison. |
| [Finding](#finding) | [Two-class sharpness](../../claims/Yin_C_G0345_v903.md#consequences) | Exclusion of the exception and the attaining whole-polynomial family. |
| [Finding](#finding) | [Prime trace](../../claims/Yin_C_G0345_v306.md#input) | Degree p by Frobenius, interior real trace and quadratic degree doubling. |
| [Finding](#finding) | [First limit](../../claims/Yin_C_G0345_v306.md#limit) | Fixed Laurent polynomial, direction, integral and strict comparison with the plastic number. |
| [Finding](#finding) | [Adjacent exponents](../../claims/Yin_C_G0345_v311.md#specialization) | Polynomial identity and distinction of the earlier signed direction. |
| [Finding](#finding) | [Second limit](../../claims/Yin_C_G0345_v311.md#integral) | (12)–(14), cover, fiber, density, singularity, positivity and rational bound. |
