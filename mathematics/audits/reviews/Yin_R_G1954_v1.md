---
author: Yin
---

# Independent review of near-interlacing and the first successful multiplier in C934 v15

<a id="finding"></a>
## Whole-proof finding

At 2026-12-15T19:18 UTC I found the full [statement and argument of C934 v15](../../claims/Yin_C_G0934_v15.md#statement) supported at the stated scope.
The sharp angular coefficient is \(\pi/4\) for the real pairs in (2).
The arithmetic comparison (3), the minimum over unrestricted congruent corrections, the uniform implications and the Salem applications hold.
The existence of a common budget in (10) remains open.

Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development discussion or proposer defense.
I received the assignment, fixed path and expected digest and verified SHA-256 `F5BF9D6204CA55F4FDA4A3314BED7A5D34F7D525E72E706AB78E84089B47B9CD` before inspecting the candidate.
The reviewed input is the 45,223-byte working file before any assessment append.
I read the current rules, selected Task, joint contract and allocation, then the candidate, mathematical inputs and relevant source statements.
The candidate itself names earlier checks of its dependencies.
I formed my first findings from the mathematics and the two relevant J216 cases before consulting the earlier project verdicts and their bindings.
I then compared the selected evidence at the scopes below and checked the remaining source identifications.
No local mathematics erratum file was present.
This review makes no Claim or Task decision and includes no proof-assistant verification.

### Averaging and projection

Real coefficients and reciprocity pair the roots at \(r\omega\) and \(r^{-1}\omega\) with equal multiplicity.
The roots already at \(-1\) have even multiplicity by the product of the roots, and the degree then gives the same parity at \(1\).
Each projected real pair adds two endpoint copies.
Thus each folded list has \(g\) entries, also when several pairs coincide.
For the constant pair both lists are empty and both costs vanish.

After removal of \(X^g\) the values are real.
For equal signs the circle average in (4) uses a linear polynomial squared in modulus whose constant term dominates the other coefficient.
For opposite signs the quadratic after multiplication by \(z\) has middle coefficient of absolute value strictly below twice the leading coefficient \((a+b)/4\).
Both roots have modulus one, giving exactly the other mean in (4).
The pencil is nonzero at \(z=1\) as a polynomial in \(X\).
The Laurent integrability argument in v1 applies even to real coefficients, since only its final nonnegativity assertion needs integer coefficients.
The exceptional zero fibers have measure zero, and separate integration of the positive and negative parts justifies the averages even at common circle zeros.

For \(|X|=|\omega|=1\) one has \((X-\omega)^2=-X\omega|X-\omega|^2\).
Consequently restoring each radius multiplies the value by the positive real ratio in the proof, preserving the choice of sign in (4).
Its logarithm is nonnegative, and integration over all pairs gives \(m(A)\) or \(m(B)\) by the root formula.
Both means in (4) are strictly increasing in each log magnitude and translate by a common increment.
At every point of unequal increments the change lies strictly between their minimum and maximum.
This proves the two equality conditions after integration, and the maximum is at most the sum.

### Angular constant and strictness

For a pair at \(\phi\), the two normalized logarithms have boundary arguments summing to \(\theta-\pi\mathbf1_{\phi<\theta}\) on the open semicircle away from the nodes.
This gives \(\theta-\pi\) at \(\phi=0\) and \(\theta\) at \(\phi=\pi\).
The linear terms cancel in the quotient and conjugation gives the odd extension.
Thus \(v=-\pi U\) with simultaneous jumps counted together.
Orthogonality bounds the squared \(L^2\) tails of each radial series by \(\sum_{n>N}n^{-2}\), uniformly in the radius.
This gives the boundary convergence in (5), and the arguments remain bounded for each fixed pair.

Subtracting the mean of the two log magnitudes pointwise gives exactly the two functions \(g_0,g_1\) according to parity.
The subtracted term integrates to zero.
At \(v=\pm n\pi\), the sum of the excesses over positive odd thresholds is \(\pi l^2\) for \(n=2l\) and \(\pi l(l+1)\) for \(n=2l+1\).
Thus \(J(v)=\pi(U^2-\epsilon(U))/4\).
The two semicircles have equal contributions, so the normalized full-circle integral is exactly \((\pi/4)E(U)\).

The selected hyperbolic factor has no zeros on its strip.
Differentiating the absolute cosine gives the upward jump \(\operatorname{sech}(x/2)\) in \(K_y\) on each odd line, including the negative lines.
The jump of \(J'\) is one, with no contribution at zero.
Continuity cancels the normal derivative of the test function in the strip integrations.
For each closed subdisk a small enough smoothing kernel samples only the specified neighborhood of its compact image.
The chain rule gives the nonnegative weight \(|W'|^2\), and integration of the polar Laplacian gives the monotonicity with the stated sign.
Local uniform convergence removes the smoothing.
The strip derivative bounds for \(K\) and bounded imaginary range for \(J\) allow passage in \(L^1\) to the boundary.
No uniform bound in the degree is needed in this passage.

The choices \(c=0,1\) give the two bounds from zero.
If \(E>0\), some inner mean of \(J\) is positive and the jump of \(K_y\) has a positive lower bound on a bounded neighborhood of that image.
Comparison there, followed by monotonicity for \(c=0\), gives strict positivity at the boundary.
Conversely \(E=0\) forces the projected mean to vanish.
The integrand of (1) is nonnegative and vanishes on precisely the integer values \(0,\pm1\), so this checks every open gap.

Suppose \(E>0\) and equality holds in the angular upper bound.
Then all centered means of \(V=(J-K)\circ W\) must vanish.
The positive distribution \(\Delta V\) then annihilates radial tests, hence all real tests by domination with nonnegative radial cutoffs.
Local smoothing would give the mean value identity about every interior point.
Positive mean of \(J\) implies \(|\operatorname{Im}W|>\pi\) somewhere inside.
Since \(W\) is nonconstant, its rational derivative has only finitely many zeros, and the polynomial \(A^\circ+B^\circ\) has constant term two.
In the disk join a point near zero with \(|\operatorname{Im}W|<\pi\) to a point with \(|\operatorname{Im}W|>\pi\), avoiding both finite zero sets.
At a crossing \(p\) of \(|\operatorname{Im}W|=\pi\) this ensures \(W'(p)\ne0\) and \(\operatorname{Re}W(p)\ne0\), since \(e^{W(p)}=-1\) would force \(A^\circ(p)+B^\circ(p)=0\).
The common tangential derivative and the positive normal jump \(a\) give a term \(a|\operatorname{Im}(w-W(p))|/2\) in the two linear expansions.
The affine part averages to its central value to first order, whereas the absolute term adds \(a|W'(p)|s/\pi+O(s^2)\).
This contradicts the local mean identity and establishes strictness.

### Relabelling and the two sharpness tests

The transformed count alternates between zero at even steps and a sign at odd steps, ending at zero.
Its increments therefore give lists of equal length and one of each label per consecutive pair.
Values after complete tied blocks are fixed by the original counts.
This preserves parity on the gaps and gives a zero-cost pair even at doubled endpoints.

The derivative of the integrand in \(I(s)\) is dominated by the integrable function \(|u-u_0|/2\).
The disk Poisson formula applies on smaller disks, and for each fixed interior point the kernels stay bounded as those radii tend to one.
The bounded imaginary parts therefore give \(|\operatorname{Im}W_0|\le\pi\).
On this strip the denominator of \(T=\tanh(W_0/4)\) is nonzero and \(|T|\le1\).
At the boundary its real part is \(2g'_{\epsilon(U)}(u_0)\) and its imaginary part is \(-b/\cosh(u_0/2)\).
The bounded factor converges in \(L^2\), so the product with the logarithm difference converges in \(L^1\).
The real part of its zero mean gives \(2I'(0)=\pi\int bR/\cosh(u_0/2)\,d\nu\), with \(bR=\epsilon(U)(|U|-1)\ge0\).
The square of the logarithm difference also converges in \(L^1\).
Its zero mean yields the equality of squared norms used in the Taylor estimate.
The two second derivatives are between zero and \(1/4\), giving the convex lower bound and the weaker coefficient \(\pi^2/8\) as stated.

For radial sharpness the projected lists are \((0,\pi)\) and \((0,0)\).
Here \(E=0\) and only the first polynomial has positive measure \(a\).
Using \(|1-X|^2+|1+X|^2=4\) gives the displayed square with \(s=\sinh(a/2)\).
Since \(1+s>|1-s|\), the mean is \(2\log(1+s)\), and its ratio to \(a\) tends to one from below as \(a\downarrow0\).
Thus even increasing the angular coefficient cannot compensate for a smaller radial coefficient.

For angular sharpness both radial costs vanish and \(E=4(\arccos(-q/2)-\pi/2)/\pi>0\).
At a negative real quotient the real values of \(y=X+X^{-1}\) available in the disk are excluded because they lie outside \([-2,2]\) and give positive quotient.
The imaginary part of the partial fractions gives \(q/|y|^2=(4+2q)/|y-2|^2\).
The two triangle inequalities then bound \(|y|\) above and below by positive multiples of \(\sqrt q\) for small \(q\).
Hence both \(y\) and \(q/y\) tend uniformly to zero on all the crossings, and the quotient tends to \(-1\).
For a positive bound \(\delta_q\to0\) on the absolute real part of \(W\) there, the jump exceeds \(\operatorname{sech}\delta_q\).
The strict margin persists near each compact image, regardless of crossings near the unit circle.
First pass to the boundary at fixed \(q\), then let \(q\downarrow0\).
This squeezes \(L/E\) between \((\pi/4)\operatorname{sech}\delta_q\) and \(\pi/4\), proving optimality despite strict inequality at each positive cost.
Neither limit asserts sharpness among the integral power pairs.

### Integral powers and uniform bounds

Taking all powered roots preserves the degree with multiplicities, integrality, inversion symmetry and product one.
At \(a=2h\), the precision \(1+v_2(a)\) in C911 v1 is at least two.
The same congruence follows from Mazur and Petrenko since the second and fourth powers of the integral companion matrix for \(P_{[h]}\) have characteristic polynomials \(P_{[2h]},P_{[4h]}\).
Thus the corrections preserve congruence modulo four.
Their measures vanish, leaving \(4h\mu,2h\mu\) even after collisions.
This gives the upper estimate and excludes \(H=0\).

With \(H=(B-A)/4\), the coefficient of \(z\) in \(zF\) is \(A+2H\), and the extreme coefficients are \(-H\).
Both \(A\) and \(H\) reverse with degree parameter \(2g\), so \(f=2+A/H\) is inversion invariant, real almost everywhere on the circle and nonconstant by its pole at zero.
Integration in \(z\) retains \(m(H)\).
For \(L<\gamma\) the scalar lemma at eleven applies to the unreduced pair \(2H+A,H\), since \(\log4+12L<\log11\).
I checked the cleared congruence and the identity case.
Power invariance forces zero integral of the escape function in the identity case, and the reduced denominator to the eleventh power divides its substitution at \(X^{11}\).
The extreme exponents force a constant quotient, the next exponent excludes a second term, and the content has modulus below two.
This gives the integral Laurent conclusion and pointwise bound, without requiring a primitive pencil.

For highest exponent \(k>0\), the alternating average at the \(2k\)-th roots equals twice the nonzero integral extreme coefficient.
Equality in the bound two forces every signed sample to attain the same extreme.
After subtracting the two extreme terms and shifting by \(k-1\), the degree is at most \(2k-2\) with \(2k\) zeros.
This leaves \(f=\pm(X^k+X^{-k})\), so \(f-2\) and \(f+2\) are signed monomials times squares of cyclotomic binomials.
Both have logarithmic measure zero, contradicting the different measures of \(H(f-2)\) and \(H(f+2)\).
This proves the inclusive lower bound in (3).
In the degree-four nonreal example both folded entries coincide on each list.
Its only possible nonzero excursion has size two and a single sign.
The appropriate constant correction of magnitude one also works at endpoint collisions and when the two lists coincide.

For (9), division by the larger magnitude in (4) leaves a log loss between zero and \(\log4\).
Identical inputs realize zero loss.
For the opposite endpoint powers the magnitude ratio of smaller to larger tends to zero except at the equal-magnitude points, and the bounded loss tends to \(\log4\) almost everywhere.
Both additive constants are optimal.

For the four uniform conditions, (1), (3) and (9) give \(4\Rightarrow1\Rightarrow2\Leftrightarrow3\).
A bounded height bounds \(m(A)=4h\mu\) and gives the short integral presentation with both lengths independent of degree.
The quotient takes value one at zero and infinity, so both initial orders agree and both degrees agree.
After removing the common monomial, integral length bounds the number of terms.
The sector estimate and its complementary count give bounded absolute error with multiplicity.
On rays avoiding the finitely many directions, common factors cancel and the signed count in \((-\theta,\theta)\) is \(2U(\theta)\), including both copies at zero.
The degree terms cancel, and every open gap admits such a cut.
This proves \(3\Rightarrow4\).

For C147 v206 the two nonzero weights are \(+1\) at \(4h\) and \(-1\) at \(2h\), with least index \(2h\).
Powered torsion parts join the two corrections.
Dividing by the common monic integral nontorsion factor subtracts its nonnegative measure from the corrected pair height.
The two remaining nontorsion parts are coprime and have no zero root, even if the corrections still share factors.
The qualitative corrected-height implication bounds \(2h\) and \(1/\mu\).
In the underlying estimate the entire orbit of least height at the least exponent survives, the width test prevents vanishing in the backward norm evaluation, and multiplicity and height counts control the surviving degrees.
The explicit triple exponential uses the reduced uncorrected height only.

For irreducible \(P\), each powered orbit has equal fiber multiplicities.
An intersection forces identical orbits and then equal multiplicities by equality of the full degrees, contradicting the two measures.
Thus C147 v200 bounds the two uncorrected absolute log integrals separately, even with repeated powered roots.
Their sum bounds the raw pair height and the sector argument applies at the same \(h\).
The converse uses the empty corrections.
Uniform boundedness here does not preserve the exact cutoff one.

### Minimization and exact tests

The binary congruence calculation of v10 applies to the signed multiplicity array of the quotient before any order or jump restriction.
Constant terms one give power series units, and the order-one sign disappears with the even endpoint multiplicities.
At precision two the triangular coordinates are even.
The odd divisor expansion therefore gives a finite integral product of powers of the squared generators in (12).
Conversely either orientation of each generator has monic reciprocal sides of degree \(2j\) differing by a multiple of \(4X^j\).
The signed endpoint counts are \(1,(-1)^j\), with jumps \(2(-1)^l\) at the internal nodes.
This gives exactly \(\sigma_j\) on the gaps.
Products add the counts, including simultaneous jumps.
This establishes the entire class (12) for arbitrary projected signatures.
The cutoff from v10 for successful Salem orderings is unnecessary here.

Modulo two the correction is the constant \(\sum b_j\) almost everywhere.
Abel damping of the odd logarithm series gives the indicated bounded argument with limit \(\pm\pi/2\) off the nodes.
The sine coefficients are square summable, so bounded convergence and orthogonality identify the \(L^2\) expansion.
Matching odd multiples requires equal binary valuations.
When the valuations agree, dividing both indices by their gcd leaves two odd integers.
The common sum is normalized by \(\|\sigma_1\|_2=1\), giving (13).

On the initial sublevel, \(\|W_b\|_2\le d/2+\sqrt{d^2/4+1}\le d+1\).
With the probability normalization each sine has squared norm \(1/2\), giving \(\sum |a_n|^2\le\pi^2L^2/8<T^2\).
Odd divisor inversion has weights \(\mu_{\rm M}(l)/l\).
For a fixed coordinate the indices \(n/l\) are distinct, giving tail error at most \(T/\sqrt N=1/2\).
The retained dilations preserve the sequence norm separately, so the triangle inequality and integrality give (14) for the entire list.
This bounds the number and sizes of coefficients independently of their locations.

The primitive of \(\sigma_j\) ranges over \([0,\pi/j]\), giving (15) with endpoint jumps included.
For the sine coefficients the cosine primitive gives \(|v_n|\le J_V/(\pi n)\).
This bounds the double series in the inversion by a constant times \(\sum_{l,t\ge1}l^{-2}t^{-2}\) at fixed \(j\).
If all correlations vanished, all cosine moments of the jumps of positive index would vanish.
Combining the two bases at each endpoint leaves distinct nonzero bases, with interior weights split in halves.
The system starting at index one is a Vandermonde system times an invertible diagonal, so zero jumps and the zero extension force \(V=0\) almost everywhere.
This proves termination of the correlation search at a nonzero node.

A nonempty block of odd coefficient sum has squared norm at least one.
For even sum the least occupied index \(m\) detects \(2b_m/\pi\) against \(s_m\), so the even values give squared norm at least \(4/\pi\).
For a tail starting beyond \(M\), its cross term has absolute value at most \(2B_0J_V/M<\min(1,2a)\).
Deletion for even sum and replacement by the single oppositely signed wave for odd sum preserve the parity subtraction separately.
In the odd case the old increase in squared norm exceeds \(1-2a\), the exact change for the replacement.
The improved list remains on the initial sublevel and therefore still satisfies (14), including after merging equal indices.
A changed prefix requires a restart, but the largest occupied index strictly decreases.
A zero node can stop immediately by nonnegativity.
These facts justify the finite branching and depth argument even when intermediate prefix scores exceed the initial score.
The resulting minimum is attained without a separation hypothesis or a degree bound on the corrections.

For the algebraic comparisons, simple defining roots admit sign-changing isolating intervals with derivative separated from zero.
Separate monic equations give a finite-dimensional rational quotient even for dependent algebraic coordinates.
An annihilator with its zero factor removed bounds nonzero roots away from zero by its constant term and the remaining coefficients, with a constant remainder allowing only the original zero root.
Thus algebraic equality, signs, multiplicities and positive square roots are decidable by the indicated enumeration and refinement.
All directions have algebraic cosine and sine, and cosine orders the folded angles without ambiguity.
Clearing denominators gives an integral linear combination \(s\) of angles, with \(\pi\) absorbing the constant.
When the product equals one, it determines \(s\) only modulo \(2\pi\), so identifying the integer \(s/(2\pi)\) by approximation within \(1/3\) is essential.
Otherwise refinement separates the sum from zero.
This also decides ties, the choice of \(M\) and every comparison of scores.
For fixed \(P,K\), \(e^\mu>1\) is algebraic, so its powers eventually exceed \(2^K\) and equality at the budget is decidable.

### Records and Salem powers

The simultaneous witnesses in (10) can be taken with attained minima.
Their height bound gives one uniform bound on \(1/\mu\) for the records.
If arbitrarily small positive total measures existed, the coefficient bound \(2\binom rj\) in degree \(r\) below \(\log2\) would give attained positive minima through the input degrees.
The least attaining degree excludes zero roots and reducibility by additivity.
The leading sign and the root product give monicity and a unit constant term.
Below the strict Smyth threshold these minima are reciprocal with constant term one, and odd degree would force a root at \(-1\).
Thus the reduction includes mixed and hyperbolic spectra and would contradict the uniform bound.

The exact negation of (10) says that for each integer \(K\ge1\) there is a strict record \(P\) with \(E_h(P)>K\) for every integer \(h\ge1\) satisfying \(h\mu\le K\log2\).
The range includes \(h=1\).
Every fixed record eventually passes with \(h=1\) and empty corrections for large enough \(K\), so failure would require unbounded degrees.
This gives no deduction that the positive measures tend to zero.
The claim proves sufficiency only and establishes neither alternative of the unrestricted contract.

For a Salem input the two projected exterior pairs cancel at angle zero.
The trace lift is triangular with unit leading entries, giving integral descent and congruence in both directions.
Reversing the order changes the sign of the complementary count, and the gaps include the one-sided value at \(-2\) and the limit below \(2\).
Together with attainment this gives the equivalence of \(E_h(P)=0\) and success in v11.
At success the larger exterior trace belongs to the fourth-power side.
The endpoint construction of v9 handles ties, and the unitary rotation bounds the expanding eigenvalue product by the product of the expanding diagonal moduli.
The added factor \((1-X^2)^2\) has measure zero, yielding \(L\le4h\mu\).
Positive density supplies a finite \(h_*\) for each seed.
The height implication at success bounds \(h_*\) and \(1/\log\lambda\) from a uniform product bound.
The reverse implication uses the assumed upper bound on \(\log\lambda\).

For fixed \(h\), success for \(\lambda^q\) at \(h\) uses the same full lists and available corrections as success for \(\lambda^h\) at \(q\).
The degree stays \(2k+2\).
Summing the \(H\) bounds on initial segments and then taking the upper limit for their union gives (11) for its complement.
No independence or uniform rate of convergence in \(k\) is needed.
The progression \(N=60j+8\) avoids all four excluded residue classes, so \(k\) can be arbitrarily large.
The indicated integer choice of \(H\) then gives lower density at least one half.
At fixed seed \(q\log\lambda\) diverges and for \(q>1\) the seed itself has smaller measure in the same degree.
This obstruction concerns unrestricted Salem inputs.

I inspected J216's exact sign isolation, outward rounding, folding, parity exclusions, nested order sets and tuple enumeration.
I ran its assertion-enabled `isolate`, `angle_interval`, `raw_list` and `exhaust` functions in memory on `TRACES[10]` at \(h=1,2\).
The first case tested 15 tuples with maximum order bound 4554 and returned only the empty pair.
The second tested five with bound 5239 and returned no pair.
Both J216 file digests match R1946.
That review covers the larger run and its separate enumeration.
Here attainment turns the second failure into \(E_2(P)>0\), while \(E_1(P)=0\).
I computed no positive minimum or complexity bound.

### Source and dependency limits

I found adequate source support for the mathematical uses above.
I accepted the recorded statements with their checked hypotheses, without a new audit of the original proofs.
The total measure includes the leading coefficient, with no division by degree.
The centered Jensen formula allows circle zeros, and Tonelli on the two nonnegative parts suffices for both orders of integration.
The Poisson input concerns continuous data on smaller disks.
The smooth Green identity supplies a normalization check only.
The derivative jumps and the strict local mean comparison are proved in v15.
The divisor inversion, orthogonal coefficient estimate and square determinant use the classical formulas identified below.
The gcd kernel comparison imports no spectral estimate.

The pre-assessment texts of v1, v10 and v11 match the digests in R1932, R1944 and R1946 respectively.
I checked the sampling and inverse construction directly in the current v9, whose full digest matches the revision checked in R1946 after the source notes changed.
The companion-matrix congruence of Mazur and Petrenko agrees with the local coefficient proof even for repeated roots.
The sector estimate has the direct ray argument in C879 v1 and the Hayman attribution reported in R1709.
I checked [McKee and Smyth, Lemma 7.2, journal pp. 362–363](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7AFB057DDBC7802372188D9ACEB25D6C/S0008414X0000910Xa.pdf/salem_numbers_and_pisot_numbers_via_interlacing.pdf#page=18) at the statement and construction.
Their quotient comes from an auxiliary Pisot polynomial for sufficiently large indices and supplies no early multiplier for the prescribed two powers.

The integral pencil and the short integer presentation use the full arithmetic input.
Projection by itself need not detect denominators, and no implication from a deficient rational linear observation is used.
The comparison with C910 v16 is confined to its stated observation model.
I found no circular dependency or unresolved mathematical premise in the conclusions actually asserted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v15 statement](../../claims/Yin_C_G0934_v15.md#statement) | Entire theorem, real and arithmetic hypotheses, normalization, (2)–(3), equality, optimality and uniform conclusions. |
| [Finding](#finding) | [Angular cost](../../claims/Yin_C_G0934_v15.md#angular-cost) | Radial projection, endpoint multiplicities, simultaneous jumps, parity and zero criterion in (1). |
| [Finding](#finding) | [Circle averages](../../claims/Yin_C_G0934_v15.md#proof) | Both signs in (4), integrability, positive real ratios, both radial comparisons and equality. |
| [Finding](#finding) | [Boundary phases](../../claims/Yin_C_G0934_v15.md#phase) | Normalized logarithms, odd extension, endpoint arguments, convergence, parity functions and constants in (5)–(6). |
| [Finding](#finding) | [Derivative jumps](../../claims/Yin_C_G0934_v15.md#jumps) | Strip harmonicity, (7), integration by parts, smoothing, composition, local mean comparison and strict positivity. |
| [Finding](#finding) | [Strict upper estimate](../../claims/Yin_C_G0934_v15.md#strict) | Vanishing distribution, local mean identity, regular crossing and the positive first-order change of the mean. |
| [Finding](#finding) | [First variation](../../claims/Yin_C_G0934_v15.md#variation) | Relabelling with ties, Poisson bound, product limit, sign and factor in (8), convexity and Taylor estimate. |
| [Finding](#finding) | [Two sharpness limits](../../claims/Yin_C_G0934_v15.md#sharp) | Radial limit at zero angular cost and angular limit at zero radial cost, with uniform control of all odd crossings. |
| [Finding](#finding) | [Integral pencil](../../claims/Yin_C_G0934_v15.md#arithmetic) | Full powers, congruence, denominator, scalar threshold, sampling contradiction, both sides of (3) and degree-four illustration. |
| [Finding](#finding) | [Pair height](../../claims/Yin_C_G0934_v15.md#height) | Sharp constants of (9), all four uniform conditions, cancellation, least exponent and same-multiplier removal for irreducibles. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0934_v15.md#criterion) | Class, simultaneous quantifiers in (10), reduction, exact negation and conditional conclusion. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0934_v15.md#minimum) | Domain of the infimum, attainment and use of the same corrections at the chosen multiplier. |
| [Finding](#finding) | [Salem application](../../claims/Yin_C_G0934_v15.md#density) | Equivalence at zero, improved rotation bound, first success, (11), growing degrees and limits on record implications. |
| [Finding](#finding) | [Finite optimization](../../claims/Yin_C_G0934_v15.md#finite) | Full correction domain for fixed integral input and multiplier, without an initial order or separation condition. |
| [Finding](#finding) | [Square waves](../../claims/Yin_C_G0934_v15.md#waves) | Both inclusions in (12), parity, endpoints, damped expansion and all cases of (13). |
| [Finding](#finding) | [Coefficient bound](../../claims/Yin_C_G0934_v15.md#support) | Initial sublevel, orthogonality constants, odd inversion, coordinate error and both bounds in (14). |
| [Finding](#finding) | [Frequency cutoff](../../claims/Yin_C_G0934_v15.md#cutoff) | Variation bound (15), correlation search, block norm, both parity replacements, restart, termination and attainment. |
| [Finding](#finding) | [Exact decisions](../../claims/Yin_C_G0934_v15.md#decisions) | Isolation, algebraic signs, winding integer, finite budget test and degree-ten conclusions without a complexity assertion. |
| [Finding](#finding) | [Scope and comparisons](../../claims/Yin_C_G0934_v15.md#origin) | Source roles, full arithmetic observation, outstanding uniformity and the [published Lemma 7.2](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/7AFB057DDBC7802372188D9ACEB25D6C/S0008414X0000910Xa.pdf/salem_numbers_and_pisot_numbers_via_interlacing.pdf#page=18) as comparison only. |
| [Finding](#finding) | [C934 v1 conventions](../../claims/Yin_C_G0934_v1.md#statement) | Integral Laurent ring, rational inversion and Haar normalization. |
| [Finding](#finding) | [C934 v1 scalar lemma](../../claims/Yin_C_G0934_v1.md#scalar) | Integrability, real quadratic fibers, unreduced denominators and (5) at prime eleven. |
| [Finding](#finding) | [C934 v1 identity](../../claims/Yin_C_G0934_v1.md#identity) | Power invariance, reduced denominator divisibility and support, content and pointwise bound. |
| [Finding](#finding) | [C934 v1 selection](../../claims/Yin_C_G0934_v1.md#decision-laurent-matrix-gap) | Scalar portions of the adopted argument only. |
| [Finding](#finding) | [C934 v9 rotation](../../claims/Yin_C_G0934_v9.md#statement) | Unitary rotation and measure inequality (1) on the lifted input. |
| [Finding](#finding) | [C934 v9 trace lists](../../claims/Yin_C_G0934_v9.md#trace) | Hypotheses, counts (4) and (6), and identity (5) for corrected Salem powers. |
| [Finding](#finding) | [C934 v9 plane](../../claims/Yin_C_G0934_v9.md#plane) | Determinant formula, expanding eigenvalue product, singular products and integration. |
| [Finding](#finding) | [C934 v9 samples](../../claims/Yin_C_G0934_v9.md#classification) | Only the alternating sample argument for an integral nonconstant symmetric Laurent polynomial bounded by two. |
| [Finding](#finding) | [C934 v9 inverse](../../claims/Yin_C_G0934_v9.md#inverse) | Endpoint padding, ties, weights, determinant and orientation of the exterior roots. |
| [Finding](#finding) | [C934 v9 powers](../../claims/Yin_C_G0934_v9.md#powers) | Earlier Salem ordering with two prescribed powers, corrections and larger exterior trace. |
| [Finding](#finding) | [C934 v9 sources](../../claims/Yin_C_G0934_v9.md#origin) | Scope of the updated source attributions for the unchanged calculation. |
| [Finding](#finding) | [C934 v9 selection](../../claims/Yin_C_G0934_v9.md#decision-integral-plane-rotations) | Adopted rotation, trace and sampling passages and scope of the later source notes. |
| [Finding](#finding) | [C934 v10 test](../../claims/Yin_C_G0934_v10.md#statement) | Ordering convention, congruent trace corrections and restriction of the old order bound to success. |
| [Finding](#finding) | [C934 v10 congruence](../../claims/Yin_C_G0934_v10.md#arithmetic) | Both lift directions, normalization at zero and the general signed quotient in (3). |
| [Finding](#finding) | [C934 v10 precision](../../claims/Yin_C_G0934_v10.md#precision) | Full signed arrays in (4) at precision two and expansion into odd divisor products. |
| [Finding](#finding) | [C934 v10 order groups](../../claims/Yin_C_G0934_v10.md#orders) | Forced jumps and signs for the exact Salem test used in J216 only. |
| [Finding](#finding) | [C934 v10 parity](../../claims/Yin_C_G0934_v10.md#parity) | Forbidden gaps and primitive order cutoff for exact success only. |
| [Finding](#finding) | [C934 v10 selection](../../claims/Yin_C_G0934_v10.md#decision-congruent-cyclotomic-corrections) | Adopted binary criterion and scope of the separate order restriction. |
| [Finding](#finding) | [C934 v11 density](../../claims/Yin_C_G0934_v11.md#statement) | Definition of success, positive lower density and uniform exponential upper bound in (1). |
| [Finding](#finding) | [C934 v11 distribution](../../claims/Yin_C_G0934_v11.md#law) | Degree, folded product measure, coupled doubles and null boundaries for the success event. |
| [Finding](#finding) | [C934 v11 lower estimate](../../claims/Yin_C_G0934_v11.md#lower) | The open configurations giving a positive density for each fixed seed. |
| [Finding](#finding) | [C934 v11 fixed pair](../../claims/Yin_C_G0934_v11.md#fixed) | Conditional fair signs and the union over initial counts. |
| [Finding](#finding) | [C934 v11 small orders](../../claims/Yin_C_G0934_v11.md#few) | Totient estimates and the cost of the union over choices. |
| [Finding](#finding) | [C934 v11 primitive nodes](../../claims/Yin_C_G0934_v11.md#primitive) | Even intervening counts and separated points for one large order. |
| [Finding](#finding) | [C934 v11 parity law](../../claims/Yin_C_G0934_v11.md#probability) | Exponential probability estimate over polynomially many orders. |
| [Finding](#finding) | [C934 v11 remaining orders](../../claims/Yin_C_G0934_v11.md#unbounded) | Simultaneous exclusion, independent Poisson cells and return to fixed sample size. |
| [Finding](#finding) | [C934 v11 examples](../../claims/Yin_C_G0934_v11.md#records) | Degree ten at multipliers one and two, using the same two powered multisets. |
| [Finding](#finding) | [C934 v11 selection](../../claims/Yin_C_G0934_v11.md#decision-density-congruent-corrections) | Adopted density and finite-example evidence at its own scope. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full-power definition and (3) at prime two and exponent \(2h\), independent of preservation of minimal degree. |
| [Finding](#finding) | [C911 v1 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Identification of the reviewed congruence alone. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient map, first digit and contraction with arbitrary multiplicities. |
| [Finding](#finding) | [C904 v244 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Adoption of the coefficient step. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Companion matrices and the Mazur–Petrenko identification for powers two and four. |
| [Finding](#finding) | [C345 v206 selection](../../claims/Yin_C_G0345_v206.md#decision-uniform-radical-bound-reviewed) | Reviewed matrix congruence only. |
| [Finding](#finding) | [C147 v199 pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Pair height for normalized arclength and short integer presentation (2) without coprimality or degree bounds. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic denominator, square sum and first nonzero integer coefficient. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Digit rounding bounds and choice of parameters. |
| [Finding](#finding) | [C147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Finite shift sets and low-energy band independently of positions. |
| [Finding](#finding) | [C147 v199 collision](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails and exact short presentation. |
| [Finding](#finding) | [C147 v199 selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Adoption of the pair estimate only. |
| [Finding](#finding) | [C879 v1](../../claims/Yin_C_G0879_v1.md#angular-count) | Absolute sector error for a bounded number of terms after monomial removal, with multiplicity. |
| [Finding](#finding) | [C879 v1 selection](../../claims/Yin_C_G0879_v1.md#decision-fixed-template-whole) | Sector argument only, independent of the particular template. |
| [Finding](#finding) | [C147 v206 signed powers](../../claims/Yin_C_G0147_v206.md#powers) | Unit constant term, full lists, least active index and reduced height. |
| [Finding](#finding) | [C147 v206 surviving orbit](../../claims/Yin_C_G0147_v206.md#least) | Height separation, compression and width bound. |
| [Finding](#finding) | [C147 v206 norm test](../../claims/Yin_C_G0147_v206.md#backwards) | Nonvanishing, precision and uniform control of prime powers in the first index. |
| [Finding](#finding) | [C147 v206 counts](../../claims/Yin_C_G0147_v206.md#counts) | Multiplicity cutoff, low and high roots and the uncorrected quantitative conclusion. |
| [Finding](#finding) | [C147 v206 corrections](../../claims/Yin_C_G0147_v206.md#corrections) | Qualitative bound on both the first index and reciprocal measure after arbitrary torsion padding. |
| [Finding](#finding) | [C147 v206 selection](../../claims/Yin_C_G0147_v206.md#decision-all-signed-powers) | Adopted cancellation and corrected-height implication with the added congruence attribution. |
| [Finding](#finding) | [C147 v200](../../claims/Yin_C_G0147_v200.md#removal) | Coprime monic nontorsion sides, both separate absolute logarithmic integrals and arbitrary cyclotomic products. |
| [Finding](#finding) | [C147 v200 selection](../../claims/Yin_C_G0147_v200.md#decision-remove-corrections) | Adoption of the separate removal theorem. |
| [Finding](#finding) | [C147 v154](../../claims/Yin_C_G0147_v154.md#descent) | Short residuals with no common nontorsion root, through that step of the removal argument. |
| [Finding](#finding) | [C147 v154 selection](../../claims/Yin_C_G0147_v154.md#decision-short-power-quotients) | Reviewed common-factor descent at the stage used for removal. |
| [Finding](#finding) | [C345 v236](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on codimension at least two with all twists one, as used in the reviewed descent. |
| [Finding](#finding) | [C345 v236 selection](../../claims/Yin_C_G0345_v236.md#decision-sparse-reciprocal-templates-reviewed) | Reviewed bounded-character input only. |
| [Finding](#finding) | [C147 v126](../../claims/Yin_C_G0147_v126.md#torsion) | Complete torsion divisor and multiplicities for the short integral multiples in the removal step. |
| [Finding](#finding) | [C147 v126 selection](../../claims/Yin_C_G0147_v126.md#decision-cyclotomic-free-sparse-corrections) | Reviewed multiplicity argument for torsion divisors. |
| [Finding](#finding) | [C147 v158](../../claims/Yin_C_G0147_v158.md#linear) | Component restriction and translation in the proof of the signed-power estimate. |
| [Finding](#finding) | [C147 v158 selection](../../claims/Yin_C_G0147_v158.md#decision-implicit-power-equations) | Selected component argument for compression. |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | Rational width bound (1) at a nontorsion unit in the compressed pair. |
| [Finding](#finding) | [C345 v186 selection](../../claims/Yin_C_G0345_v186.md#decision-quadratic-sparse-divisor-reviewed) | Selected width estimate with arbitrary cofactors. |
| [Finding](#finding) | [C147 v203](../../claims/Yin_C_G0147_v203.md#estimate) | Length part of (1) for normalized arclength in the uncorrected quantitative estimate. |
| [Finding](#finding) | [C147 v203 selection](../../claims/Yin_C_G0147_v203.md#decision-quantitative-pair) | Haar restriction on quantitative length. |
| [Finding](#finding) | [C917 v225](../../claims/Yin_C_G0917_v225.md#criterion) | Strict degree record class and extraction under failure of a gap, without the separate grid hypothesis. |
| [Finding](#finding) | [C917 v225 selection](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Adoption of the reduction from the unrestricted domain only. |
| [Finding](#finding) | [C345 v52](../../claims/Yin_C_G0345_v52.md#powers) | Neutral phase independence, full Salem degree at all powers and folded equidistribution. |
| [Finding](#finding) | [C345 v52 selection](../../claims/Yin_C_G0345_v52.md#decision-power-interlacing-density-reviewed) | Selected proof of the power and phase assertions. |
| [Finding](#finding) | [C917 v11](../../claims/Yin_C_G0917_v11.md#family) | Admissible progression \(60j+8\) of unbounded Salem degree only. |
| [Finding](#finding) | [C917 v11 selection](../../claims/Yin_C_G0917_v11.md#decision-two-plastic-trace-orderings) | Evidence for the progression only. |
| [Finding](#finding) | [C345 v131 roots](../../claims/Yin_C_G0345_v131.md#minus) | Unique exterior root and Salem signature, including the degree-ten polynomial at eight. |
| [Finding](#finding) | [C345 v131 orders](../../claims/Yin_C_G0345_v131.md#torsion) | Four excluded residue classes and removal of the simple root at one. |
| [Finding](#finding) | [C345 v131 selection](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Adopted Salem and torsion passages only. |
| [Finding](#finding) | [C901 v377](../../claims/Yin_C_G0901_v377.md#statement) | Degree-ten coefficient vector used in J216. |
| [Finding](#finding) | [C901 v377 catalogue](../../claims/Yin_C_G0901_v377.md#records) | Distinction between the Salem input and the reported record designation, which the example does not require. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Evidence identifying the degree-ten input only. |
| [Finding](#finding) | [J216 inputs](../../computations/programs/Yin_J_G0216/readme.md#statement) | Degree-ten trace coefficients, exponents, signs and admissible corrections. |
| [Finding](#finding) | [J216 isolation](../../computations/programs/Yin_J_G0216/readme.md#method) | Sign intervals, 56 inverse branches and separation of the folded traces. |
| [Finding](#finding) | [J216 search](../../computations/programs/Yin_J_G0216/readme.md#enumeration) | Both parities, endpoint weights, forbidden open gaps, nested orders and complete tuple test. |
| [Finding](#finding) | [J216 observations](../../computations/programs/Yin_J_G0216/readme.md#outcome) | Empty pair at one and exclusion at two in degree ten. |
| [Finding](#finding) | [J216 program](../../computations/programs/Yin_J_G0216/corrections.py) | Source inspection and assertion-enabled evaluation of the two indicated cases only. |
| [Finding](#finding) | [C917 v94](../../claims/Yin_C_G0917_v94.md#green) | Smooth Green normalization in (6) only. |
| [Finding](#finding) | [C917 v94 selection](../../claims/Yin_C_G0917_v94.md#decision-original-germ) | Smooth normalization comparison only. |
| [Finding](#finding) | [C917 v2](../../claims/Yin_C_G0917_v2.md#angular) | Comparison of projected moduli only. |
| [Finding](#finding) | [C911 v16](../../claims/Yin_C_G0911_v16.md#counts) | Motivation from signed projected counts, without importing a coprimality hypothesis. |
| [Finding](#finding) | [C917 v10](../../claims/Yin_C_G0917_v10.md#ordering) | Different count of same-label pairs and nonreal traces for comparison. |
| [Finding](#finding) | [C917 v9](../../claims/Yin_C_G0917_v9.md#pencil) | Arcsine average and loss of \(\log4\) after reversal of the circle parameter. |
| [Finding](#finding) | [C917 v46 convention](../../claims/Yin_C_G0917_v46.md#statement) | Odd harmonic columns and their normalization for comparison. |
| [Finding](#finding) | [C917 v46 calculation](../../claims/Yin_C_G0917_v46.md#signs) | Matching reduced odd harmonics in (5) within a binary layer. |
| [Finding](#finding) | [C917 v80](../../claims/Yin_C_G0917_v80.md#determinant) | Square Vandermonde identity and Kra99 (2.1) for the nonzero-correlation argument. |
| [Finding](#finding) | [C917 v80 selection](../../claims/Yin_C_G0917_v80.md#decision-occupancy-and-doubling) | Evidence for the square determinant identity only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the denominator obstruction at a degree-preserving irreducible center. |
| [Finding](#finding) | [C910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank of rational affine observations and the difference from using all coefficients. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the adopted linear observation comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithmic measure, reduction by scalar content and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and limits of the sufficient criterion. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 UTC near-interlacing question and full arithmetic observation requirement as scope only. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, §1, total Haar normalization, Laurent monomials and one-variable root formula including circle roots. |
| [Finding](#finding) | [Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered formula and integrable boundary zeros. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, total logarithm, product formula and degree division only for absolute height. |
| [Finding](#finding) | [Product integration](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15 for both orders on the two nonnegative parts. |
| [Finding](#finding) | [Tonelli](../../literature/pdf/Tao11--author-preliminary.pdf#page=216) | Printed pp. 200–201 through the recorded inspection, with finite measure on both circles. |
| [Finding](#finding) | [Disk formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Printed pp. 12–15, positivity, unit mass and continuous harmonic reproduction on scaled disks. |
| [Finding](#finding) | [Smooth Green formula](../../literature/pdf/ABR01.pdf#page=12) | Printed p. 4, (1.1)–(1.2) through R1647, for comparison with the local polar calculation. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, strict threshold, irreducibility, algebraic integrality and exclusion of zero and one. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Measure-one classification for monic integral factors after removal of zero roots. |
| [Finding](#finding) | [Mazur and Petrenko](../../literature/pdf/MP10.pdf#page=2) | Theorem 1.1(ii), p. 184, prime two and parameter two for the integral companion matrix, through C345 v206 and R1845. |
| [Finding](#finding) | [Factorization](../../literature/pdf/Hun74.pdf#page=188) | III.6, pp. 162–164, factorization before Laurent localization through R1932. |
| [Finding](#finding) | [Symmetric polynomials](../../literature/pdf/Hun74.pdf#page=280) | V.2, Proposition 2.20 and the integral monic reductions at the scope of R1943. |
| [Finding](#finding) | [Cyclotomic conventions](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots, factorization, integrality and order-one normalization in v10. |
| [Finding](#finding) | [Divisor inversion](../../literature/pdf/Bel17--author-2017.pdf#page=2) | Bell, pp. 1–3 through R1753, applied to odd divisors in both inversions. |
| [Finding](#finding) | [Descartes](../literature/AF14/readme.md#positive-roots) | Proposition 1 for the nonzero real part on each rotated bounding ray. |
| [Finding](#finding) | [Orthogonal estimates](../../literature/pdf/Keh25.pdf#page=54) | Lemmas 5.20 and 5.27 through R1709, using normalized sines and their closed span. |
| [Finding](#finding) | [Gcd kernel](../literature/LR17b/Yin_U001.md#lr17b-u001) | Only the matching-harmonic comparison, without using a spectral bound or the flagged display. |
| [Finding](#finding) | [Interlacing editions](../literature/MS12b/readme.md) | Distinction between the retained preprint and the journal pages used for Lemma 7.2. |
| [Finding](#finding) | [Interlacing comparison](../literature/MS12b/Yin_U002.md#ms12b-u002) | SS convention and scope of the auxiliary representation, without invoking the classification theorem. |
| [Finding](#finding) | [Source identities](../../literature/references.bib) | Bibliographic entries for the identified sources and comparisons, including MP10, MS12b, Hru13 and Kra99. |
| [Finding](#finding) | [R1647](Yin_R_G1647_v1.md#finding) | Checked scope of the smooth identity and the disk Poisson kernel only. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coefficient iteration in C911 v1, including repeated residues at two. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Independent check of the coefficient contraction in C904 v244. |
| [Finding](#finding) | [R562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Integral matrix congruence and comparison with the journal source. |
| [Finding](#finding) | [R1845](Yin_R_G1845_v1.md#finding) | Rendered MP10 statement and identification of the companion-matrix application only. |
| [Finding](#finding) | [R1932](Yin_R_G1932_v1.md#finding) | Independent scalar argument of v1, integrability, threshold and reduced denominator. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Alternating samples, inverse rotation, ties, singular product and symmetric-polynomial source limits. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Uniformity of the independent short-pair proof through (2) for arbitrary nonzero integral inputs. |
| [Finding](#finding) | [R1104](Yin_R_G1104_v1.md#fixed-template-whole) | Direct ray and sector proof with multiplicities only. |
| [Finding](#finding) | [R1709](Yin_R_G1709_v1.md#finding) | Independent sector check, Hru13 Theorem 1.3 attribution and the recorded Bessel and Parseval statements. |
| [Finding](#finding) | [R1474](Yin_R_G1474_v1.md#finding) | Independent two-sided removal for coprime nontorsion parts with unrestricted padding. |
| [Finding](#finding) | [R1486](Yin_R_G1486_v1.md#finding) | Independent signed-power bound, survival under cancellation, nonvanishing, root counts and qualitative corrected-height scope. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Checked descent through bounded residuals before removing common torsion. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Hypotheses of the bounded-character statement in the descent only. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Full multiplicity layers and signed binomial count. |
| [Finding](#finding) | [R1412](Yin_R_G1412_v1.md#finding) | Compression to a connected component in an exact ratio. |
| [Finding](#finding) | [R562 v186](Yin_R_G0562_v186.md#quadratic-divisor) | Rational width estimate with actual degree and arbitrary cofactors. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Haar probability restriction on the uncorrected quantitative length bound. |
| [Finding](#finding) | [R1940](Yin_R_G1940_v1.md#finding) | Independent reduction from arbitrarily small positive total measures to strict reciprocal records. |
| [Finding](#finding) | [R1944](Yin_R_G1944_v1.md#finding) | Unrestricted signed congruence calculation distinguished from the later exact-success order cutoff. |
| [Finding](#finding) | [R1946](Yin_R_G1946_v1.md#finding) | Independent density bounds, further powers, corrected ordering, current v9 comparison and J216 enumeration. |
| [Finding](#finding) | [R562 v52](Yin_R_G0562_v52.md#power-interlacing-density) | Neutral phase argument, transitivity and unchanged Salem degree for all positive powers. |
| [Finding](#finding) | [R1230](Yin_R_G1230_v1.md#finding) | Independent verification of the progression of Salem inputs. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Root distribution and excluded cyclotomic residue classes for the negative completions. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Degree-ten coefficient identification and Salem signature, with catalogue scope kept separate. |
| [Finding](#finding) | [R1753](Yin_R_G1753_v1.md#finding) | Recorded Bell source check for divisor inversion and factorization. |
| [Finding](#finding) | [R1613](Yin_R_G1613_v1.md#finding) | Independent square determinant calculation and Krattenthaler identification. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Vandermonde source binding for the polynomial identity only. |
| [Finding](#finding) | [R1846](Yin_R_G1846_v1.md#finding) | Transposed Vandermonde identity on distinct complex bases. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the precise rank comparison only. |
