---
author: Yin
---

# Review of the Farey distribution estimates for polynomial logarithms

On 2026-12-10 at 21:17 UTC I independently checked the completed five-section G0147 version 42 candidate.
At 21:18 UTC I checked both subsequently added paragraphs on the joint comparison bits in the final candidate.
I did not develop its lattice estimate, transfer to the other two weights, threshold construction or rational first-moment example.
I had reviewed the separate mixed norm array used for an application and had worked with rational trace realizations in related problems.
The review assignment identified the conclusions to check and supplied no derivation, exploration notes or previous review verdict for this candidate.

<a id="finding"></a>
## The three sampling laws have the claimed subcritical distribution bound and the two examples have the stated scopes

Writing \(Q=M/T\), the triangle inequalities for a lattice point are \(1\le q\le M\) and \(0\le a/q-t<1/Q^2\).
Thus an integer translate of the numerator gives the required cyclic interval exactly, including the case of a half-open interval of length one.
The coordinate change has determinant one and preserves the primitive-vector condition \((a,q)=1\).
A shortest vector of length less than \(b<1\) has nonzero first lattice index, which after sign change lies among the fewer than \(bQ\) positive integers \(q<bQ\).
For each \(q\), multiplication by \(q\) preserves Haar measure, giving the upper bound \(2b/Q\) for the second condition and consequently \(2b^2\) for the union.
This yields the integrability of \((1+\log^+(1/\lambda))/\lambda\) by dyadic summation.
The pigeonhole bound for the other end uses \(q\le\lfloor Q\rfloor\) and \(Q\|qt\|\le Q/\lfloor Q\rfloor\le2\), so \(\lambda\le3\) also when \(Q\) is close to one.

For a lattice of covolume one and shortest vector of length \(\lambda\), primitive extendibility of this vector gives the row and point spacings \(1/\lambda\) and \(\lambda\).
There are \(O(1+R\lambda)\) rows meeting the triangle of scale \(R\), each having a bounded endpoint counting error.
The chord length, extended by zero beyond the triangle, has variation \(O(R)\), also if a boundary row is omitted.
Comparison of its row sum with its integral thus costs \(O(R/\lambda)\) after division by the point spacing.
Using \(\lambda\le3\) gives the claimed error \(O(1+R/\lambda)\) for the nonzero lattice count.
At \(H=\max(1,\lfloor\sqrt2 T/\lambda\rfloor)\) the Möbius truncation includes every possible integral divisor.
The errors sum to \(O((T/\lambda)\log(2+T/\lambda))\), since \(T/\lambda\ge2/3\), and the area-series tail is \(O(T^2/H)=O(T\lambda)\).
The latter is absorbed because \(\lambda\le3\).
Integrating and using the classical totient summatory estimate, which also follows from the stated integer-lattice calculation, gives (1) with the stated absolute constants.

Spreading a sample mass around the preceding interval can enlarge a \(J\)-component set by Haar mass at most \(2Jh\).
The complement has at most \(2J+1\) components even with singleton or half-open components, so the same spreading calculation bounds both directions.
Substituting \(T=(\delta^{-1}\log(2/\delta))^{1/3}\) balances the two errors.
For sufficiently small \(\delta\) this exceeds two, and for \(J\ge1\) it is at most \(M\) for all sufficiently large \(M\).
Trivial bounds cover the other cases, giving the uniform \(J=o(M^2)\) conclusion.

When the original denominator must be divisible by \(s\), removal of a common divisor \(k\) leaves the condition \(s/(s,k)\mid q'\) on the divided point.
This changes the covolume to \(l=s/(s,k)\), and the shortest length \(\lambda'\) is between \(\lambda\) and \(l\lambda\), since the sublattice contains \(l\) times the original lattice.
The row spacings become \(l/\lambda'\) and \(\lambda'\), giving the same error with constants depending only on \(s\).
The multiplier of the area main term is \(\zeta(2)s^{-1}\sum_k\mu(k)(s,k)/k^2=s^{-1}\prod_{p\mid s}p/(p+1)\).
It is positive, including for nonsquarefree \(s\).
Above \(\eta M\) the discrepancy is uniform in the cutoff because \(J/x^2=o_\eta(1)\) throughout the range.
Partial summation by \(1/q\) turns the \(o_{s,\eta}(M^2)\) uniform error there into \(o_{s,\eta}(M)\), while below that cutoff each of the two measures has mass at most \(\eta M\).
The divisor expansion for \(q/\varphi(q)\) gives the natural conductor law and an absolutely summable dominating tail \(\sum_{s>R}\mu^2(s)/(s\varphi(s))\).
Fixed further divisibility is handled by the least common multiple in each retained term.
Inclusion-exclusion gives the positive retained fraction \(\prod_{p\mid b} p/(p+1)\) for the ordinary and harmonic totient laws, and \(\varphi(b)/b\) for the natural law.
These arguments yield a uniform little-oh for the additional laws and fixed coprimality filters.

For the logarithmic test, on the regular set the identity for the conjugate of \(zP'/P\) follows by taking the logarithmic derivative of the reciprocal-conjugate polynomial on the circle.
Consequently the angular derivative of the real combination, multiplied by \(\prod_jP_jP_j^*\), is a polynomial of degree at most \(2n\) up to a constant factor.
Unit-circle roots of the inputs account for at most \(n\) exceptional points even when zero-weight terms are ignored in the derivative.
Between these and the regular critical points the function is monotone, or constant on each regular arc if the numerator vanishes identically.
Arbitrary individual assignments at the exceptional points cost at most \(O(n+1)\) extra arcs.
This proves the threshold comparison uniformly over real weights and all choices of assignments.
The stated quantile inequalities follow by inclusions of the defining upper level sets of the distribution functions, including in the presence of atoms.
For the mixed array, summing the degree bounds uses \(J_0^r dD=o(M^2)\), implied by the stronger parameter bound in version 39.
When its fixed number of primes all diverge, removing their multiples costs \(o(1)\) for each law by the uniform \(O(1/M)\) upper bound on each conductor's mass.
For \(W=(2B+1)^{J_0^r}\) possible arrays and a fixed maximum number of thresholds per array, the union of boundary points has size \(O(W J_0^r dD)\).
Every Boolean event of the full bit vector is constant on the complement arcs of that single boundary set, and possible assignments at individual endpoints add at most the same order of components.
The uniform discrepancy bound therefore gives total variation for the joint laws without a factor counting Boolean events.
The stronger interval hypothesis in version 39 includes \(W B J_0^rD=o(\log(2d))\), so the original boundary count is \(o(M^2)\) there.
For fixed prime support the divisibility filter uses its fixed radical even as depths grow, and the vanishing-mass deletion just checked handles the growing-prime case.
I previously checked the separate version 39 radical identity after being told that identity and its interpretation.
For its application here the common power \(D/\operatorname{rad}(D)\) permutes each retained orbit and preserves Haar measure simultaneously across all coordinates and all bits.
The compressed inputs have degrees \(d\varphi(\operatorname{rad}(D))\), so the claimed smaller sufficient boundary budget follows under the same two prime regimes.

There is a single anti-reciprocal factor \(X-1\) in the product defining \(F_m\), so \(F_m^*=-F_m\).
On the circle this gives \(z^{-n_m}F_m(z)^2=-|F_m(z)|^2\).
The polynomial \(F_m^2-X^{n_m}\) is therefore monic reciprocal of degree \(2Z_m\), with constant term one and circle modulus \(1+|F_m|^2\).
At threshold zero its log sublevel set is precisely the smaller Farey grid, with sample probability \(Z_m/Z_M\) and Haar mass zero.
This establishes failure of a uniform conclusion at degrees of order \(M^2\) within the indicated integral class.

For the separate moment example, scaling the prescribed real trace coefficients by a common denominator prime to three permits all nonleading integers to be chosen divisible by three and the constant numerator congruent to three modulo nine.
The rounding errors are bounded before dividing by the denominator, which can be taken sufficiently large for the disjoint trace intervals at each degree.
After clearing denominators the leading coefficient is a three-adic unit and Eisenstein applies.
All trace roots are real and at least one lies strictly between \(-2\) and \(2\), so the quadratic discriminant is negative in a real embedding and cannot be a square in the trace field.
The reciprocal lift is therefore irreducible of degree \(2n\), and its unique simple largest root gives a singleton fiber at every positive power.
Transitivity then gives singleton fibers throughout the conjugate list.
This also excludes torsion at the sample points.

The quotient from each neutral pair is the ratio of the two stated cosine differences, and the real reciprocal pair contributes the positive bounded radial term uniformly on the prescribed compact radial range.
On the arc \([\delta/4,\delta/2]\) each neutral log exceeds \(\log2\) for all sufficiently large \(M\), by uniform Taylor expansion with \(\theta/\delta\in(1,1.1)\).
The resulting lower bound has size \(d\delta\asymp_L d^{1/4}/(\log(2d))^{3/4}\to\infty\).
Jensen's root formula gives signed mean \(\log\lambda\) for the log quotient, so its negative part also has divergent Haar mean.
At the sampled zero turn each neutral log is bounded, while elsewhere its absolute value is \(O(\delta^2/\|t\|^2)\), since the nonzero Farey distances from zero are at least \(1/M\).
The elementary \(1/M^2\) separation bound places \(O(2^jM)\) points in the \(j\)-th stated shell.
After division by \(Z_M\asymp M^2\), summing the reciprocal-square bounds over shells gives \(O(M)\).
Thus the sample absolute difference from the positive radial term is \(O(d/M^2)=o(1)\), proving the asserted two different sample behaviors.
Finally \(|AQ(1)|\ge1\) since it is a nonzero integer, whereas each neutral pair contributes \(O(\delta^2)\) to \(|Q(1)|\).
This gives the stated denominator lower bound and hence divergent measure for the primitive integral normalizations.
The rational example controls the archimedean measure of the monic rational inputs and establishes the claimed limitation on first-moment inference.
I found no gap in the five sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Short-interval count](../../claims/Yin_C_G0147_v42.md#local) | Moving triangle, short-vector distribution, lattice row error, Möbius cutoff and normalizing constants. |
| [Finding](#finding) | [Uniform interval discrepancy](../../claims/Yin_C_G0147_v42.md#arcs) | One-sided spreading, complements, endpoint conventions and balancing parameters. |
| [Finding](#finding) | [Additional conductor laws](../../claims/Yin_C_G0147_v42.md#weights) | Fixed divisibility, sublattice error, all three normalizations, divisor tails and coprimality. |
| [Finding](#finding) | [Quantiles and degree sharpness](../../claims/Yin_C_G0147_v42.md#quantiles) | Critical points, degree budgets, exceptional assignments, quantile conventions, joint bit laws, radical compression and integer counterexample. |
| [Finding](#finding) | [Rational moment boundary](../../claims/Yin_C_G0147_v42.md#moments) | Rational irreducibility, power degree, radial window, separate signs on Haar and Farey measures, denominator divergence. |
| [Finding](#finding) | [Mixed relative norm grid](../../claims/Yin_C_G0147_v39.md#grid) | Original degrees, common radical reindexing and compressed degrees in the joint bit bound. |
| [Finding](#finding) | [Growing-prime construction](../../claims/Yin_C_G0147_v39.md#interval) | Total degree condition and negligible removed coprimality fraction. |
| [Finding](#finding) | [Rational reciprocal realization](../../claims/Yin_C_G0921_v1.md#realization) | Approximation preserving reciprocal root locations and equality of all power degrees. |
