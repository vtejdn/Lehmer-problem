---
author: Yin
---

# Common numerators and the number of derivative zeros that must move in C917 v231

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T21:25 UTC I found [C917 v231](../../claims/Yin_C_G0917_v231.md#statement) supported in full at its stated scope.
This includes the attained dual, both height inequalities, the conditional implication and limit (7), the uniform bounds (11), the separate upper bound for \(p>n\) and the pairing comparison.
On the specified family four changes suffice for a bound \(e^{Kp}\) with absolute \(K\), whereas three changes at arbitrary locations cost at least \(c\,2000^p n^{4/5}\) for \(7\le p\le n\) and all sufficiently large \(n=5^m\).
The estimate (6) on strict records remains open.
This finding makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development notes, author defense or prior verdict on this candidate.
I received the assignment, fixed locator and digest and verified SHA-256 `25AEA1034172B7744BBE4E6B11CC74EC660357EBD6BE9A5F1D433A219DCC2C86` before inspecting the working file.
I inspected all 488 lines and 26,940 bytes before any assessment append.
I read the applicable local rules and Task boundaries and formed my first findings from the candidate and the necessary mathematical arguments before consulting earlier project findings.
The candidate itself identifies earlier reviews.
I then compared the actual dependency decisions, source evidence, findings, relationships and bindings with the uses below.
There was no local `mathematics/erratum.md`.

### Attainment and the complex dual

The \(d\) evaluations on \(X\) already give invertible interpolation.
The weights are positive, so each sublevel bounds all these evaluations and hence all coefficients.
Intersecting a nonempty sublevel with the closed monic constraint gives compactness.
For (8) each fixed \(B\) leaves a fixed monic divisor \(Q'/(dB)\) of the permitted numerators.
The remainder conditions are closed and there are finitely many \(B\), including multiplicities.
Putting selected zeros back allows fewer changes, and \(B=Q'/d\) at \(s=d-1\) leaves all monic numerators.

The \(2d\) distinct nodes give (4) because the leading coefficient of each cardinal polynomial is \(1/D'(t)\).
At \(x\in X\) one has \(D'(x)=P'(x)Q(x)\), with the roles reversed on \(Y\).
Thus the constraints on \(U\) bound the absolute sum for \(UR\) by (1), and \(P+Q\) attains leading coefficient two with equality in each nodal constraint.
The scaled coefficient functional is dominated by the weighted norm, also when the leading coefficient vanishes.
The real extension interval is nonempty by applying domination to \(a+b=(a-v)+(b+v)\).
Setting \(b=0\) bounds the supremum above by \(\|v\|\), and setting \(a=0\) bounds the infimum below by \(-\|v\|\).
The two signs of the new real coefficient give domination on the enlarged space.
Reconstruction by \(g(v)-i g(iv)\) agrees with the original functional, and rotation to a nonnegative real value proves the complex norm bound.

Testing coordinate vectors gives \(|c_t|\le w_t\).
The moments \(\sum_t c_t t^j\) vanish for \(0\le j<d-1\) and equal \(\mathcal C\) at \(d-1\).
Consequently \(D\sum_t c_t/(z-t)\) has degree exactly \(d\), leading coefficient \(\mathcal C\) and values \(c_tD'(t)\), proving attainment and equality in (2).
For \(d=1\) the vanishing range is empty, the only numerator is one and both residues are one.

### The logarithmic estimate

Matching principal parts and the zero limit at infinity gives (5) even with cancellations.
For each denominator the split at modulus one gives two parts and four possible signed real or imaginary pieces per part.
The interior phase has modulus one, the exterior factor has modulus below one, and splitting costs at most \(\sqrt2\) times each original absolute weight.
The two sums together thus cost at most \(\sqrt2\,\mathcal L\) across at most sixteen nonempty pieces.
Vanishing coefficients can be omitted.

Each normalized \(J\) has real part at least \(1/2\) away from boundary poles and value one at zero.
After reduction the two polynomial log means are their log moduli at zero and cancel.
Boundary singularities are integrable, so the positive log integral equals the negative part integral and is at most \(\log2\), also after reflection.
The product of all truncated moduli dominates every individual modulus.
The pair logarithm is bounded on the circle by continuity and coprimality, and the identity in the claim therefore gives integrability of the log maximum of the two fractions even with zeros of \(R\).
Integrating gives \(m(P)+m(Q)-m(R)\) plus at most \(16\log2+\log(\sqrt2\,\mathcal L)\).
Monicity gives \(m(R)\ge0\), and \(P\ne Q\) permits the additional \(\log2\) for the difference.
The argument uses the simple-pole calculation of v214 for arbitrary complex coefficients and does not require the arithmetic hypotheses of its separate theorem.

### Strict records and the order of the limits

For each fixed degree \(j\) and \(M\le2\) the coefficient bounds \(2\binom ji\) give finiteness, and the constant two is a competitor for every degree bound.
Failure of the full gap forces strict drops to zero.
Below \(\log\theta<\log2\) the leading coefficient has modulus one, zero roots are removable and the nonzero constant coefficient has modulus one.
A proper factorization would give a lower-degree positive competitor by additivity.
Smyth's strict threshold gives reciprocity, and inversion has no fixed points, giving even degree and product one.
If \(L=\mathbb Q(\alpha^a)\) is proper in \(K=\mathbb Q(\alpha)\), all extensions of an embedding of \(L\) agree on the modulus of \(\alpha\).
For \(\gamma=N_{K/L}\alpha\) this gives \(m(P)=[L:\mathbb Q(\gamma)]m(\gamma)\).
The lower-degree unit \(\gamma\) contradicts strict decrease even at equality.
This norm argument needs no dyadic code estimate from C933 v35.

Thus the full powered orbit consists of distinct conjugates of an integral unit and gives an irreducible monic \(Q\).
Its measure \(p\mu\) differs from \(\mu>0\), giving coprimality.
The input includes every original coefficient, hence all \(d/2\) independent reciprocal coordinates including the middle one.
No recovery from the scalar optimum or integrality of a minimizing complex numerator is assumed.

At modulus one the prime count from \(t\) to \((1+\epsilon)t\) for fixed \(\epsilon>0\) has main term asymptotic to \(\epsilon t/\log t\) and error \(O_\epsilon(t/\log^2 t)\).
Along any sequence of records with \(\mu\to0\), taking \(t=u/\mu\) gives \(p_0\mu\to u\).
Even the top of the window satisfies \((p+1)\mu\le2p_0\mu+\mu=2u+o(1)<4u=(\log2)/16\) eventually.
Every choice tends to infinity.
Inversion, even degree and product one identify \(F_1=P\) and \(F_p=Q\) exactly.

I checked the first divergence of v111 (2) with \(j=b=p\), both prime sets \(\{p\}\), \(h=1\), \(A_0=1\) and both corrections one.
The signed exterior list has unweighted depth \((p+1)\mu\), weights \(\pm1/p\) and a positive \(p\)-th power for every negative occurrence.
Signed depth \((p-1)\mu>0\) leaves a pole inside the disk in the series of \(nr_n\).
For Euler exponents \(f_i\) of \(F_1\) the trace difference divided by \(pn\) is \(\sum_{l\mid n,\,p\nmid l}f_{pn/l}/l\).
Hence \(a_i=f_{pi}\) is integral and the actual quotient exponents are \(pa-D_pa\).
Finite support of \(a\) would bound its harmonic sums and then \(r_n\) by reflection at this fixed input, contradicting the pole.

On a subsequence of bounded \(m(F_p-F_1)/p\), fix the occupied rank \(T\) before taking \(p\) large.
Through its index \(N\) there are at most \(2T\) occupied quotient exponents.
The radial cost from v24 after division has error \(O((1+2T)^2/p)\), so v26 supplies a common variation bound through \(2N\) eventually for each fixed \(T\).
For \(p>2\) the omitted columns through \(2N\) use only \(i<N\) and cost \(O(p^{-1/2}\sum_{i<N}|a_i|)\).
After removal of earlier columns, the multiplier in v95 (4) has constant one and all lower coefficients vanish, giving \(|a_N|\ll1+\sum_{i<N}|a_i|\) with the fixed reflected cost absorbed.
Induction bounds earlier mass at each fixed rank.
Only then is the omitted cost negligible.
The single-measure estimate v110 (2) now uses one variation bound independent of rank and reaches \(N\) from \(2N\) once \(\log p\ge2A\) in its notation.
Choosing \(T\) above the resulting uniform mass bound and then \(p\) large contradicts integrality.

By (3), \(\log\mathcal C/p\) is at least \(m(Q-P)/p-((p+1)\mu+17\log2+\tfrac12\log2)/p\).
The subtracted term tends to zero.
Taking an actual minimizing prime in each finite nonempty window proves (7) for every shrinking sequence and gives the claimed implication from (6).
The exact negation of (6) requires for each \(K>0\) one record with \(\mathcal L_{P,P_{[p]}}(R)>e^{Kp}\) for every window prime and every monic \(R\) of degree \(d-1\).
Attainment makes the strict inequalities equivalent to a dual witness above the threshold for each prime separately.
These quantifiers supply no sequence with measures tending to zero and do not refute G0001.

### The family and the range of division

In C926 v51 the unit-circle bounds follow from \(5\le|F_n|\le9\) and \(0\le G\le4\).
The translate \(P_n(1+z)\) is monic, reduces to \(z^{10n}\) modulo five and has constant \(-3445\) of valuation one, so monic Eisenstein applies.
Beyond \(\beta^{1/n}\) the real expression changes from negative to positive.
At and beyond its last zero the quadratic in \(\cos(n\theta)\) decreases, giving \(|F_n(z)|\ge F_n(|z|)\), and equality in \(|G(z)|\le G(|z|)\) forces the positive ray.
The largest modulus thus has a single root.
Galois transitivity makes every fiber of any power as small as this singleton, giving full degree and, by the different measures, coprimality for every prime.

For odd \(p\) the leading sign in (12) is positive.
Before degree \(5n-3\) only multiples of \(n\) can occur in the product.
For \(n\ge25\) in the family and \(7\le p\le n\), one has \(p<n\), \((p,n)=1\) and \(jp\le5n-5\) for \(1\le j\le5\).
None of these \(jp\) is a multiple of \(n\).
Thus \(z^5\mid Q'\), and \(B=z^s,\ A=(z+1)^s\) gives precisely (10), monic of degree \(d-1\).
At \(n=25,\ p=41\), degree \(123\) cannot be assembled from multiples of 25, two exceptional factors or degree 122 plus one.
One term of degree 123 gives \(-5\binom61\) in each of 41 factors with phase one, verifying the counterexample to extending divisibility.

### Uniform derivative estimates

The coefficient sum and gap give \(b=\max(|x|^n,|x|^{-n})\le L\) by applying the root equation also to the inverse.
The fixed annulus follows for all sufficiently large \(n\).
There \(5(25/6)^3<(7/2)^5\), so \(7/2<|x^n+x^{-n}|<21/2\).
Comparison with \(b\pm b^{-1}\) gives \(2<b<12\), hence \(r\ge1-2^{-1/n}\gg n^{-1}\).
Also \(|x^n-x^{-n}|\ge b-b^{-1}\), so \(|F_n'(x)|\asymp n\).
The exact factor \(G=(z+1)^2/z\) gives \(|F_n(x)|\asymp r^{6/5}\) and \(|G'(x)|\ll r\).
The derivative of the prefactor contributes zero at a root.
The second term in the remaining derivative has relative size \(O(r^{1/5}/n)=O(1/n)\), uniformly even at the smallest \(r\), proving (14).

For every \(v^p=x\), \(12^{1/7}<3/2\) bounds both \(n\)-th radial powers, yielding the two sums at most \(13/6\).
Writing \(a=29/6,\ b_1=55/6,\ g=25/6\), I checked
\[
 a^5-5g^3-2000=2146649/7776>0,\qquad b_1^5+5g^3<11^5,
 \qquad 5g^3/a^5<1/6,\qquad 15g^2(13/6)/a^5<1/4 .
\]
The product of the prefactors has modulus \(|x|^{5n}\) between \(12^{-5}\) and \(12^5\), independent of \(p\).
The logarithmic derivative bound is strictly below \(3n\) since \((65/29+1/4)/(1-1/6)=3-3/290\).
Differentiation of (12) gives an average over all \(p\) preimages, so the error about \(5n\) has modulus below \(3n\).
This gives both sides of (15) after division by \(10n|x|\), including \(p>n\), and excludes zeros of \(Q'\) on \(X\).

### Both bounds on the number of moves

At center \(-1\) the modulus is \(9^5\).
Jensen’s formula at radius \(2t\) charges at least \(\log2\) for every root at distance at most \(t\), and boundary zeros at \(2t\) give zero contribution.
The coefficient sum bounds the boundary modulus by \(L(1+2t)^{10n}\).
The resulting \(O(1+nt)\) count is \(O(nt)\) throughout by the empty range below \(c_0/n\).
The normalized sum in (16) thus costs \(O(t^{s-19/5})\) per dyadic interval.
For the six integers the exponents stay at least \(1/5\) away from zero, so the geometric sums are uniform up to radius \(5/2\).
For \(7\le p\le n\), both \(|y|\) and \(|y|^{-1}\) are at most 12 for every \(y\in Y\), and cancellation of \(Q'(y)\) gives the stated \(Y\) cost at most \(13^s\).
For \(p>n\), \(s=0\) gives exactly one on \(Y\), while \(\log(1+n^{19/5})=O(p)\) absorbs the degree loss on \(X\).
This last argument requires no division by a power of \(z\).

For arbitrary moves in the stated range, Gauss–Lucas encloses all zeros of \(B\) in the closed disk of radius 12.
Hence \(0<|B(x)|\le14^5\), giving (17) without any restriction on the zeros of \(A\).
Interpolation of the monic \(z^{d-1-s}A\) and \(|x|^{d-1-s}\le12^{10}\) give the constant lower bound, sufficient for \(s=4,5\).

On the four closed disks the first term \(F_n(-e^{w/n})\) equals \(-e^w-e^{-w}-7\) exactly and the \(G\) term tends uniformly to zero.
The simple zeros of this first term have real parts \(\pm\log\beta\) and imaginary parts odd multiples of \(\pi\).
The separation \(2\log\beta>2\) and the imaginary spacing give just one such zero per disk and a positive boundary minimum for its fifth power.
The compositions are entire, so strict Rouché comparison gives five zeros with multiplicity in each disk for all sufficiently large \(n\).
The uniform linear expansion with error \(O(n^{-2})\) transfers the positive disk separation to at least \(3a/n\) for a fixed \(a>0\), with each chosen root \(O(1/n)\) from \(-1\).
For \(s\le3\) at least one of the four disjoint neighborhoods of radius \(a/n\) misses every zero of \(A\).
Monicity there gives \(|A(x_j)|\ge(a/n)^s\), also for \(s=0\).
Together with \(|P_n'(x_j)|\ll n^{-19/5}\) this gives a contribution \(\gg 2000^p n^{19/5-s}\) in (17).
For \(s=3\) the exponent is \(4/5\), while for \(s=4\) the exponent in the dyadic sum is \(1/5\), giving a bounded sum.
All choices of disks and thresholds are independent of \(p,A,B\), and taking extrema over the six \(s\) gives common constants.

### Comparison and source limits

For the older pairing cost, each incident edge contributes its squared summand to a lower bound for the square of the sum.
Together with the remainder this gives \(\min(1,\delta_x)|Q(x)/P_n'(x)|\).
In v51 the separated simple zeros of the limiting quintic and the enclosing disk give \(\delta_x\asymp n^{-11/5}\) at a selected pole, where \(|P_n'(x)|\ll n^{-19/5}\) and each powered preimage contributes at least 399.
This gives the stated \(n^{8/5}399^p\) obstruction.
At \(n=5^{p^2}\) its logarithm divided by \(p\) diverges, hence so does the right side of v226 (2) divided by \(p\).
For (3) the \(s=4\) upper bound controls the unrestricted minimum and \(m(P_n)\) is uniformly bounded.
The height itself dominates \(p\,m(P_n)\).
The earlier positive-map bound also has order \(O(p)\) by (B), \(r\le p\) and (17) of v51.
The multiplier and positive-map comparisons supply no premise for the new cost bounds.
The family stays above the record threshold, and (11) gives no lower bound for unrestricted numerators beyond (2).

I found adequate source identification and applicability at the scopes below.
I checked the May 2025 edition of Keh25 directly, including the statements and extension arguments on printed and PDF pages 19–20.
Both theorem statements print \(f\) in their final bound on the enlarged space, and the real proof retains \(W\) in the one-direction inequalities.
The candidate uses the extended functional and the entire current real subspace at each finite step.
The notation in those notes leaves no gap in the local proof.
I used the other recorded source inspections at statement and application depth, including the boundary qualifications in Hay59 and Hou16.
The normalized-height issue in Den09, the constant-function endpoint in Smy71 and nonmonic Eisenstein do not enter.

The proof prefixes of C917 v214, v219 and v226, C933 v35, C910 v16 and C926 v51 reproduce the respective digests of R1923, R1926, R1966, R1890, R1668 and R1974.
R515 is self-review only.
R1693 concerns earlier v111 text and identifies the earlier-mass qualification now in line 53.
The current 283-line proof prefix matches R1751 and R1923 at the growing-prime specialization.
The v24 and v26 prefixes match R1543 and R1545.
Reversing only the two locator changes at v95 lines 84 and 340 in memory reproduces the R1648 digest.
The v110 prefix through line 211 matches the selected text checked in R1693, and the clarification after R1692 concerns the separate-measure branch.
I reused these results at their indicated interfaces without a recursive re-audit of all underlying proofs.
I did not repeat the novelty search, determine priority, perform proof-assistant verification or conduct a Task completion review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v231 statement](../../claims/Yin_C_G0917_v231.md#statement) | All conventions, hypotheses and conclusions of Theorem 1 and scope of the subsequent assertions. |
| [Finding](#finding) | [Common cost](../../claims/Yin_C_G0917_v231.md#cost) | Definition (1), cancellations, degree, complex domain and both attained extrema in (2). |
| [Finding](#finding) | [Duality proof](../../claims/Yin_C_G0917_v231.md#proof) | Coercivity, (4), coefficient signs, real and complex extension, moments and degree one. |
| [Finding](#finding) | [Proper fractions](../../claims/Yin_C_G0917_v231.md#height) | All of (3) and (5), sixteen groups, integrability, monicity and the difference estimate. |
| [Finding](#finding) | [Record criterion](../../claims/Yin_C_G0917_v231.md#criterion) | Full input, strict records, (6), moving minimum in (7), conditional implication and exact negation. |
| [Finding](#finding) | [Permitted moves](../../claims/Yin_C_G0917_v231.md#relocations) | Definition (8), multiplicity, closed constraints, attainment and both endpoint choices. |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0917_v231.md#family) | All hypotheses and conclusions, (9)–(11), absolute constants and the distinct range \(p>n\). |
| [Finding](#finding) | [Polynomial division](../../claims/Yin_C_G0917_v231.md#gap) | Product sign in (12), coefficient support in (13), feasibility and the example at 25 and 41. |
| [Finding](#finding) | [Original derivative](../../claims/Yin_C_G0917_v231.md#derivative) | Uniform annulus, radial separation, both derivative terms and all of (14). |
| [Finding](#finding) | [Powered derivative](../../claims/Yin_C_G0917_v231.md#powered) | All preimages, numerical inequalities, cancellation and both sides of (15) for every prime at least seven. |
| [Finding](#finding) | [Prescribed moves](../../claims/Yin_C_G0917_v231.md#upper) | Centered count, dyadic sum (16), both orbits and the unchanged numerator for \(p>n\). |
| [Finding](#finding) | [Arbitrary moves](../../claims/Yin_C_G0917_v231.md#lower) | Divisor confinement, (17), interpolation, four disks, multiplicities and uniform separation. |
| [Finding](#finding) | [Pairing comparison](../../claims/Yin_C_G0917_v231.md#comparison) | Previous obstruction, both normalized right sides, actual height and the limits of the example. |
| [Finding](#finding) | [Inputs and attribution](../../claims/Yin_C_G0917_v231.md#sources) | Source locators, roles, applicable earlier findings and limits of the literature comparison. |
| [Finding](#finding) | [Individual selection](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active question for this review only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial domain, primitive normalization and two completion alternatives for scope comparison. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the exact unrestricted conclusion of the conditional implication. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Common objective and individual participation boundary only. |
| [Finding](#finding) | [Research scope](../../strategies/Yin_S_G0001.md#adaptive-allocation) | December 15 allocation for the actual powered pair and full observation, as context only. |
| [Finding](#finding) | [C910 v16 setting](../../claims/Yin_C_G0910_v16.md#statement) | Even reciprocal degree and preservation under powering. |
| [Finding](#finding) | [Free coefficients](../../claims/Yin_C_G0910_v16.md#observations) | All reciprocal coordinates of the original polynomial, without a claim about rank of the cost. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the observation space used for comparison. |
| [Finding](#finding) | [C917 v214 domain](../../claims/Yin_C_G0917_v214.md#statement) | Original integral hypotheses distinguished from the complex kernel calculation. |
| [Finding](#finding) | [Simple poles](../../claims/Yin_C_G0917_v214.md#proof) | Sign splitting, reflected argument, positive real part, logarithmic means and weights. |
| [Finding](#finding) | [Simple-pole selection](../../claims/Yin_C_G0917_v214.md#decision-corrected-residues) | Only the argument on the circle. |
| [Finding](#finding) | [C917 v219 setting](../../claims/Yin_C_G0917_v219.md#statement) | Domain of the earlier multiplier estimate. |
| [Finding](#finding) | [Multiplier comparison](../../claims/Yin_C_G0917_v219.md#sum) | Residue weights and degree charge in (1), for context. |
| [Finding](#finding) | [Multiplier selection](../../claims/Yin_C_G0917_v219.md#decision-weighted-deletions) | Earlier estimate used only for comparison. |
| [Finding](#finding) | [C917 v226 height](../../claims/Yin_C_G0917_v226.md#statement) | Pair normalization and right side of the pairing bound (2). |
| [Finding](#finding) | [Pairing objective](../../claims/Yin_C_G0917_v226.md#cost) | Complex remainders, unordered edges, optimized square and constants. |
| [Finding](#finding) | [Pairing proof](../../claims/Yin_C_G0917_v226.md#proof) | Pole identity, product estimate and integrated costs leading to (2). |
| [Finding](#finding) | [Prime window](../../claims/Yin_C_G0917_v226.md#criterion) | Exact record class, choice of prime and normalized difference argument. |
| [Finding](#finding) | [Pairing selection](../../claims/Yin_C_G0917_v226.md#decision-local-pairing) | Selected finite bound and prime-window argument only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), all competitors, strict drops, reciprocity, units and power degrees. |
| [Finding](#finding) | [Record selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Only the record reduction, independent of the coding assertions. |
| [Finding](#finding) | [C231 v1 norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Equations (17)–(19), degree loss and positive measure allowing equality. |
| [Finding](#finding) | [Norm selection](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | Scope of the adopted norm argument and self-review. |
| [Finding](#finding) | [C917 v111 limit](../../claims/Yin_C_G0917_v111.md#statement) | First assertion of (2) under (1), varying minima, growing prime to exponent one and no corrections. |
| [Finding](#finding) | [Full products](../../claims/Yin_C_G0917_v111.md#data) | Singleton prime sets, full normalization, unsigned and signed depth and first limit of (5). |
| [Finding](#finding) | [Integral list](../../claims/Yin_C_G0917_v111.md#identity) | Equation (7), signed occurrences, surviving pole and infinite support at this specialization. |
| [Finding](#finding) | [Omitted harmonics](../../claims/Yin_C_G0917_v111.md#missing) | First estimate in (8) through twice the occupied index with one prime. |
| [Finding](#finding) | [Difference divergence](../../claims/Yin_C_G0917_v111.md#radial) | Quotient exponents, uniform radial cost, fixed-rank induction and single-measure contradiction. |
| [Finding](#finding) | [Prime specialization](../../claims/Yin_C_G0917_v111.md#prime) | Comparison with index one and division by the prime itself. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0917_v111.md#decision-full-prime-normalization) | Selected difference proof and the earlier-mass qualification. |
| [Finding](#finding) | [C917 v22 Euler factors](../../claims/Yin_C_G0917_v22.md#euler) | Integral recursion for constant-one series and sign of the exponents. |
| [Finding](#finding) | [Euler selection](../../claims/Yin_C_G0917_v22.md#decision-compatible-changes) | Only the recursion. |
| [Finding](#finding) | [C917 v24 radial bound](../../claims/Yin_C_G0917_v24.md#statement) | Integer version of (1) at the distinct constant-one pair, uniform in gaps and degrees. |
| [Finding](#finding) | [Radial uniformity](../../claims/Yin_C_G0917_v24.md#conclusion) | Elimination of the absolute multiplicities and quadratic cost in the occupied count. |
| [Finding](#finding) | [Radial selection](../../claims/Yin_C_G0917_v24.md#decision-radial-gaps) | Integer estimate only. |
| [Finding](#finding) | [C917 v26 reflection](../../claims/Yin_C_G0917_v26.md#reflection) | Equations (2)–(4), signed coefficients and real even interpolation through twice the endpoint. |
| [Finding](#finding) | [Reflection selection](../../claims/Yin_C_G0917_v26.md#decision-concentrated-powers) | General interpolation estimate, without a concentration hypothesis. |
| [Finding](#finding) | [C917 v29 endpoint](../../claims/Yin_C_G0917_v29.md#endpoint) | Equation (12) and the two modulations at the corrected v95 locator. |
| [Finding](#finding) | [C917 v95 lists](../../claims/Yin_C_G0917_v95.md#lists) | Signed weights, common power, depth sum and empty additional list. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0917_v95.md#cutoff) | Equations (3)–(5), shallow terms, removal of earlier columns and constant-one multiplier. |
| [Finding](#finding) | [Coefficient selection](../../claims/Yin_C_G0917_v95.md#decision-additional-exterior-list) | Selected coefficient argument and locator changes. |
| [Finding](#finding) | [C917 v110 signed list](../../claims/Yin_C_G0917_v110.md#statement) | Conjugation, weights and unweighted depth cap. |
| [Finding](#finding) | [Prime condition](../../claims/Yin_C_G0917_v110.md#powers) | Singleton prime with budget one in (1) and the uniform trimmed endpoint in (2). |
| [Finding](#finding) | [One measure](../../claims/Yin_C_G0917_v110.md#single) | First implication only, fixed variation bound and uniform mass conclusion. |
| [Finding](#finding) | [Separate measures](../../claims/Yin_C_G0917_v110.md#local) | Location of the later clarification only, outside the inference. |
| [Finding](#finding) | [Single-measure selection](../../claims/Yin_C_G0917_v110.md#decision-variable-prime-steps) | Selected proof and scope of the clarification. |
| [Finding](#finding) | [C926 v51 height](../../claims/Yin_C_G0926_v51.md#statement) | Positive-map bound (B) for the comparison only. |
| [Finding](#finding) | [Companion construction](../../claims/Yin_C_G0926_v51.md#companion) | Full characteristic polynomials and rank at most the prime in (5). |
| [Finding](#finding) | [Earlier height proof](../../claims/Yin_C_G0926_v51.md#proof) | Application of (8) and the slice estimate to (B) for context. |
| [Finding](#finding) | [Delay estimate](../../claims/Yin_C_G0926_v51.md#delay) | Gap and coefficient hypotheses for (11) in the earlier upper bound. |
| [Finding](#finding) | [Incident edges](../../claims/Yin_C_G0926_v51.md#cost) | Identification with the v226 minimum and the one-pole bound (13). |
| [Finding](#finding) | [Irreducible family](../../claims/Yin_C_G0926_v51.md#irreducible) | Theorem 3, (16)–(17), measure interval, power degrees and both comparison scales. |
| [Finding](#finding) | [Arithmetic proof](../../claims/Yin_C_G0926_v51.md#integrality) | Monic Eisenstein, extremal root, Galois fibers and coprimality. |
| [Finding](#finding) | [Five nearby poles](../../claims/Yin_C_G0926_v51.md#cluster) | Rescaling, disk counts, separation and derivative order in (18)–(19). |
| [Finding](#finding) | [Powered values](../../claims/Yin_C_G0926_v51.md#numerator) | Product (20), lower bound per preimage and resulting pairing exponent. |
| [Finding](#finding) | [Family selection](../../claims/Yin_C_G0926_v51.md#decision-mean-square-returns) | The adopted family and comparison at their stated ranges. |
| [Finding](#finding) | [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure, leading coefficient, probability normalization and integrable circle zeros. |
| [Finding](#finding) | [Nat26 DLMF 3.3.1–3.3.2](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Lagrange basis at distinct complex nodes on one list and on the union. |
| [Finding](#finding) | [Keh25 §2.2, p. 19](../../literature/pdf/Keh25.pdf#page=19) | Theorem 2.22, real domination and the two one-direction inequalities. |
| [Finding](#finding) | [Keh25 §2.2, p. 20](../../literature/pdf/Keh25.pdf#page=20) | Theorem 2.23, real-part reconstruction, phase and extension notation. |
| [Finding](#finding) | [Ked07 Theorem 4](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Modulus one and exponent two in the error for each fixed relative interval. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published edition, theorem coverage and endpoint qualification. |
| [Finding](#finding) | [Smy71 p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict reciprocal threshold for the irreducible unit with total measure. |
| [Finding](#finding) | [Con26d Theorem 4.1](../literature/Con26d/Yin_U001.md#con26d-u001) | Monic translate at five in the family proof. |
| [Finding](#finding) | [Hay59 Part I, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen with nonzero center and possible boundary roots. |
| [Finding](#finding) | [Hou16 slides 25–26](../literature/Hou16/Yin_U001.md#hou16-u001) | Closed convex hull for the critical points of the powered polynomial. |
| [Finding](#finding) | [Sha23 Corollary 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on each boundary and open-disk counts with multiplicity. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Full rank of the reciprocal coordinate list. |
| [Finding](#finding) | [R1923](Yin_R_G1923_v1.md#finding) | Simple-pole calculation and matching current growing-prime difference argument. |
| [Finding](#finding) | [R1926](Yin_R_G1926_v1.md#finding) | Complex multiplier comparison and scope of the earlier degree loss. |
| [Finding](#finding) | [R1966](Yin_R_G1966_v1.md#finding) | Pair height, pairing bound and exact moving-prime specialization. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict record reduction and direct check of the norm step only. |
| [Finding](#finding) | [R1693](Yin_R_G1693_v1.md#finding) | Earlier v111 proof, fixed-rank qualification and selected v110 single-measure input. |
| [Finding](#finding) | [R1751](Yin_R_G1751_v1.md#finding) | Matching v111 proof at growing primes with trivial corrections. |
| [Finding](#finding) | [R1543](Yin_R_G1543_v1.md#finding) | Integer radial estimate and uniformity in multiplicities. |
| [Finding](#finding) | [R1545](Yin_R_G1545_v1.md#finding) | General reflection and variation bound at the radial cutoff. |
| [Finding](#finding) | [R1648](Yin_R_G1648_v1.md#finding) | Coefficient induction and scope of the two v95 locator corrections. |
| [Finding](#finding) | [R1692](Yin_R_G1692_v1.md#finding) | Single-measure argument of v110 and earlier coefficient estimates. |
| [Finding](#finding) | [R1974](Yin_R_G1974_v1.md#finding) | Family arithmetic, power degrees, cluster, powered values, pairing obstruction and earlier height comparison. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm identity and degree descent only. |
