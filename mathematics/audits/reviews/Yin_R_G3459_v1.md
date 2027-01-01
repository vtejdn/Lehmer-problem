---
author: Yin
---

# Independent review of rigidity for algebraically integral moments

## Finding

At 2027-01-01T21:04 UTC I found no mathematical gap in the [statement and complete argument of C1039 v4](../../claims/Yin_C_G1039_v4.md#statement) under the stated hypotheses.
The conclusion for probability measures is uniform over the number field and the distributions at its embeddings.
The matrix and polynomial conclusions retain their visibility, connectivity and integrality hypotheses as detailed below.
This is an intermediate proof review and makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1039_v4.md` at SHA-256 `741710B8D4E21A04E6F7315EC7C945CEB9D13C13FD11F13C388F665240A09930`.
I received the fixed input, objective, review questions, startup facts and instructions for this review.
I formed my initial findings from the candidate and the relevant mathematical arguments with assessment histories and selectors withheld.
The body of C917 v221 mentions a review of a precursor, which I did not consult.
I then compared the applicable input decisions, review bindings, findings and local source records.
I received no proof-development dialogue or author defense.

### Quantifiers and arithmetic finiteness

A failure for every positive width gives a sequence with widths tending to zero, retaining all moments and all embeddings at each stage.
If the variance vanishes at one embedding, injectivity gives \(c_2=c_1^2\) and integration of the squared deviation forces the point law at every embedding.
Thus the coordinate function has positive variance at every embedding in each counterexample.
The recurrence gives \(Q_k(z+z^{-1})=z^k+z^{-k}\) by induction, including \(Q_0=2\).
For \(k\ge1\) each level of \(Q_k\) or \(Q_k^2\) attained above two in the variable \(x\) has a single preimage there and none in the interval \([-2,2]\).
Consequently positive exterior mass and failure of concentration give positive variances for both polynomials at that embedding.
All their moments are images of algebraic integers, so each nonzero variance is positive at every embedding.

For \(k\le g^{-1/2}\), the bound \(ku(x)\le\sqrt g\) gives \(0\le Q_k^2\le4+\eta\) with \(\eta\to0\) uniformly.
Write \(x=b_k^2\), \(y=\operatorname{Var}(Q_k)\) and \(h=4-x-y\) in the field.
If \(h=0\), integrating \(Q_k^4\le(4+\eta)Q_k^2\) bounds every image of the nonzero variance of \(Q_k^2\) by \(4\eta\).
If \(b_k=\pm2\), every image of \(y\) is at most \(\eta\).
Each case contradicts the integer norm on the tail.

I checked (4) of C1039 v1 for both uses here.
Let \(t\) run through algebraic integers of degree tending to infinity with real conjugates in \([-2-o(1),2+o(1)]\).
The equation \(z^2-tz+1=0\) gives integral units \(z,z^{-1}\) with \(\sup_\sigma\big|\log|\sigma z|\big|\to0\).
For \(j=\pm1,\pm2\) the degree of \(z^j\) is at least \(\deg(t)/|j|\) and its absolute logarithmic height tends to zero.
In C904 v271 (3) the base is \(\mathbb Q\).
For the units in this application, differences of distinct conjugates have nonzero integer norm in a splitting field.
Summing the logarithms over ordered pairs and subtracting the two positive logarithmic parts gives the lower bound \(-2d(d-1)h(z^j)\) for degree \(d\).
Reflection outside the disk gives the stated kernel bound, with equality for a mixed pair.
At \(s=1-1/d\) the absolutely convergent logarithm series costs at most \((2\log d+1)/d+2h(z^j)\) for the squared reflected mean after division by \(s\), for \(d\ge2\).
Restoring phases costs at most \(4h(z^j)\) since inversion preserves height.
Replacing phases by the uniformly close conjugates gives means tending to zero.
Expansion of \(t\) and \(t^2\) now gives limits zero and two.

Unbounded degrees among the short indices would give a subsequence with \(\deg(x-2)\ge\deg(b_k)/2\to\infty\), and every conjugate of \(x-2\) lies in \([-2,2+\eta]\).
The means of \(\sigma y\) and \(|\sigma h|\) are individually at least one and sum to at most \(4-\mathbb E\sigma x+2\eta\to2\).
On \((0,5]\) the second derivative of \(v-1-\log v\) is at least \(1/25\).
The nonnegative mean logarithms therefore force both quantities to approach one in mean square.
Since \(|\sigma h|-\sigma h\le2\eta\), this gives \(\mathbb E(\sigma x-2)^2\to0\), contradicting the limit two.
Each stage has finitely many short indices, so the resulting degree bound and bounded conjugate moduli give a single finite set by the coefficient bounds on monic minimal polynomials.

### Limits, atoms and simultaneous choices

The short range tends to infinity, so diagonal selection fixes each positive index eventually in the same finite set.
After choosing algebraic realizations in \(\mathbb C\), adjoining the field \(F\) of this set preserves all embedding averages.
Every embedding of either constituent extends to the compositum with constant multiplicity by separable adjunction.
Only pairs arising by restriction from the compositum enter the argument.
For each fixed \(k\), the exterior error in (5) lies between zero and \(2(\cosh(kg)-1)\), even if all mass is exterior.
The circle lift has unit mass also when the two lifts coincide.
The quantile construction has the stated distribution by right continuity of the distribution function.
Rational bracketing gives convergence off the countable set of jumps, so bounded convergence supplies a subsequential limit.
The normalized squared geometric sum has integral one and is \(O(1/N)\) away from any fixed neighborhood of one.
Uniform approximation by convolution and conjugacy of negative moments give uniqueness for each restriction \(\tau\).
Any failure of uniform convergence for a fixed continuous test would survive on a subsequence with the same \(\tau\) and contradict this uniqueness.

In (7) the starting index contributes a factor of modulus one to the geometric sum.
Splitting at distance \(h\) gives the displayed bound including the diagonal.
For an atomless finite measure a sequence of shrinking balls of uniformly positive mass would give an atom at a subsequential limit of their centers.
This proves decay of the mean square uniformly in the initial index.
For any finite list of atoms, the closure of the powers of their tuple is compact.
A cover by balls centered at these powers has a finite subcover with maximum center exponent \(B\).
For each \(m>B\), some difference \(m-b\) with \(0\le b\le B\) is a positive return within tolerance.
Such returns have bounded gaps and survive deletion of finitely many sets of density zero for the shifted continuous moments.
Exhausting the countable lists gives one increasing sequence for all restrictions and all fixed shifts.

Truncation by atomic mass justifies every shifted limit.
For each fixed \(k\) the vector of conjugates of \(b_{n_j+k}^*\) converges in a finite set of vectors, giving one \(a_k\) simultaneously.
Either \(a_0=1\) or the norm of \(a_0-1\) forces every real image to be an endpoint of \([-1,1]\) for the difference.
An image equal to a rational endpoint determines the element itself.
Excluding two leaves the common mass zero or one half.
In the latter case the already defined sequence \(a_k\) can be evaluated at the return indices.
Its images converge to one by atomic return alone, so finiteness gives a common positive \(l\) with all images equal to one.
The nonnegative integral of \(1-\Re z^l\) then vanishes for each atomic part, placing every atom in the same finite fiber.

### Moving intervals and the contradiction

The finite fibers preserve atomlessness of the remaining limit under powering.
The boundaries of small fixed closed symmetric arcs carry zero limiting mass.
Successive choices of such arcs work uniformly since there are finitely many restrictions and the continuous test estimates are uniform within each.
Their shrinking diameters and masses \(w+o(1)\) give weak convergence of the restricted measures to \(w\delta_1\).
For the complements, (7) with \(h=M^{-1/2}\) proves (9) for any \(M\to\infty\).
Indeed a violating subsequence with fixed restriction and converging ball centers would charge every neighborhood of the limit center by a fixed positive amount, contradicting atomlessness.

The increment of \(A_\sigma\) is bounded by twice the maximum of \(|z-1|\) on the arc.
Bounded rates justify differentiation on compact time intervals, and \(\sinh y\le\cosh y\) for \(y\ge0\) gives \(F_\sigma'\le lg(F_\sigma+2)\).
At each stage some set \(u\ge a>0\) has positive mass by countable exhaustion.
Thus the crossing is finite even when this mass and \(a\) both tend to zero.
The bound at each fixed time tends uniformly to zero, so \(N\to\infty\).
Growth of \(F_\sigma+2\) by at most \(e^{lg}\) per step bounds the overshoot by \(o(1)\).
Symmetry makes the coefficients real, and \(|A_\sigma|\le 2w+o(1)\) puts \(f_\sigma\) in \([-1-o(1),11/10+o(1)]\) through \(N\).
If \(d\) bounds all one-step changes of \(f_\sigma\) through \(N\) and tends to zero, one can take \(M=\lfloor\min(\sqrt N,(d+1/N)^{-1/2})\rfloor\).
This gives \(Md\to0\) and permits intervals containing either endpoint.

For each chosen \((\sigma_0,n)\), averaging the sum of its squared Fourier error and the embedding mean of squared errors over that interval gives \(o(1)\) by (9).
A common index \(k\) for those two bounds suffices, and it can depend on the pair.
Equation (5) gives \(|\sigma b_{lk}|\le2+F_\sigma(k)<3\) for all embeddings eventually.
On \([-1,11/10]\) the maximum modulus of \(D\) is \(2/(3\sqrt3)<1/2\).
The derivative bound on \([-3,3]\) and Cauchy–Schwarz therefore give mean modulus below one for \(D(b_{lk})\).
The norm forces a root in \(\{-1,0,1\}\).
The individual error and interval oscillation transfer proximity to this set back to \(f_{\sigma_0}(n)\) uniformly.
Small successive steps cannot switch between its separated neighborhoods, so the initial value proves (12) throughout.

At the maximizing embedding, zero atomic mass would give \(A(N)=o(1)\) and \(f(N)=1/10+o(1)\), contrary to (12).
For half mass put \(k=\lfloor N/2\rfloor\).
The possible one-step difference gives \(F(2k)=1/10+o(1)\), and doubling the hyperbolic argument gives \(F(k)\le1/40+o(1)\).
Thus \(A(2k)=720/800+o(1)\) and \(A(k)\ge39/40-o(1)\).
For the normalized arc law, \(A(k)/A(0)\) is the mean of \(\Re z^k\).
Its nonnegative variance gives \(A(2k)\ge2A(k)^2/A(0)-A(0)\ge721/800-o(1)\), since \(A(0)\to1\).
The strict margin survives the limit.

### Matrices and complete norm polynomials

Choosing \(4\delta'+(\delta')^2\le\delta\) makes \(x^2-2\) take the symmetric interval into the one-sided interval and both exterior pieces above two.
Its integer coefficients preserve all moment identities.
The conclusion fixes \(x^2\), allowing both signs of \(x\).
Realification of a Hermitian matrix preserves the norm and its eigenspaces are stable under multiplication by \(i\), so real orthogonality to each space implies complex orthogonality.
The squared projection lengths of \(e_i\) sum to one and give the embedded diagonal moments.
Concentration of the square is exactly (3) by orthogonal decomposition.
For integral full and single-deletion polynomials, the principal cofactor divided by the determinant has an integral expansion at infinity because the reversed denominator has constant term one.
Comparison with the formal resolvent series gives the required moments.

At an expanding embedding some coordinate sees an extremal eigenvalue.
Once \(e_i\) belongs to the eigenspace of \((\sigma A)^2\) for \(\sigma r>4\), commutation places \((\sigma A)e_i\) there too.
Its nonzero neighbor component forces \(e_j\) to see at least one sign of \(\sqrt{\sigma r}\).
Equation (3) at \(j\) and this overlap force the same square, and injectivity transfers the equality to the entry field.
Every embedding preserves the graph, so connectedness propagates \(A^2=rI\) and every squared row norm is positive.
The second moment gives integrality of \(r\).

If splittings persisted as \(R(A)\downarrow2\), bounded degree along a subsequence would leave only finitely many \(r\) with bounded conjugates, impossible since the maxima approach four strictly from above.
The first limit for \(r-2\) makes the sum of the two means tend to two, and each summand has mean at least one by the norm.
Both are bounded by five eventually, so the same logarithmic inequality forces their sum to converge to two in mean square, contradicting the second limit.
A nonzero diagonal would supply such a splitting by its integral square and the positive remainder in its row.
Zero trace now forces equal multiplicities for the two signs and even order.

For connected order at least three, the multiplicities exclude simplicity and every edge has an endpoint with another neighbor.
An integral squared edge modulus \(a_{ij}a_{ji}\) would split the corresponding row norm at all embeddings.
The inclusion-exclusion formula for \(i,j\) in the sums of order-two principal minors leaves just \(a_{ii}a_{jj}-a_{ij}a_{ji}\), including the zero coefficient convention in smaller sizes.
The extra adjacent deletion therefore suffices under the full and single-deletion hypotheses.
The order restriction matters here since the two-vertex block in C1039 v1 has an integral squared edge and no second neighbor.

I read the gap for the complete norm under the connected, all-coordinate hypotheses of (4), with integral \(\chi_A\) and the displayed exceptional structure excluded.
Restriction from the compositum is surjective onto the embeddings of each of the two fields separately, so the real spectra in the product attain exactly \(R(A)\) in maximum modulus.
The product is monic reciprocal with constant term one and has integral coefficients fixed by the Galois group of a normal closure.
Each \(z^2-\lambda z+1\) contributes zero for \(|\lambda|\le2\), including double boundary roots, and \(\operatorname{arcosh}(|\lambda|/2)\) otherwise.
The root formula includes the logarithm of the absolute leading coefficient, here zero, and counts all multiplicities without division by degree.
Thus \(R(A)>2\) forces \(R(A)>2+\delta_0\) in this class and gives the stated total lower bound.
In the block example of order \(2q\), the symmetric reflection squares to the identity and has no zero entries for \(q\ge5\).
The diagonal resolvent is \(X/(X^2-r)\), and \((1+z^2)^2-rz^2=z^4-tz^2+1\) gives the full norm \(P_t(z^2)^q\) over \(\mathbb Q(t)\).
The cost is \(q\,m(P_t)\) by invariance of probability arclength under squaring.
Expansion approaching two in this example remains conditional.
The proof gives neither a bound on a chosen factor nor a representation of arbitrary integer polynomials by these measures.

### Input evidence and attribution

I compared the selected decisions and relevant bindings of [R3442](Yin_R_G3442_v1.md#finding), [R3443](Yin_R_G3443_v1.md#finding), [R2177](Yin_R_G2177_v1.md#finding) and [R1927](Yin_R_G1927_v1.md#finding) after the initial mathematical check.
The corresponding bodies of C1039 v1, C904 v271 and C917 v221 before their assessment sections match the pre-assessment digests in those findings.
The earlier bound for a vector with rational integer moments uses squared length \([F:\mathbb Q]\) in the direct sum for a field trace.
The current proof uses the polynomial recurrence directly and needs no uniform bound from that trace.
I used the local source records at the editions and passages bound below and accepted their established statements at that scope.
I did not re-audit the original source proofs or perform formal verification.

The uniform convolution approximation in the limit argument and the atomless mean-square conclusion of (7) are instances of Fejér approximation and Wiener's lemma on Fourier coefficients of measures.
The candidate proves the needed estimates directly, including uniformity in the starting index.
I found no checked attribution for those two identifications in the supplied passages and leave their bibliographic verification to the responsible author.
This attribution limit leaves the mathematical derivations intact.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Positive measures and their consequences](../../claims/Yin_C_G1039_v4.md#statement) | I checked all quantifiers, both intervals, the coordinate and graph hypotheses, the exclusions and the total measure dichotomy. |
| [Finding](#finding) | [Context for the alternative](../../claims/Yin_C_G1039_v4.md#origin) | I checked the field degree in the earlier bound and the role of the exceptional family. |
| [Finding](#finding) | [Short indices](../../claims/Yin_C_G1039_v4.md#short) | I checked both variances, the two norm obstructions, the growing-degree contradiction and uniform finiteness. |
| [Finding](#finding) | [Circle limits](../../claims/Yin_C_G1039_v4.md#limit) | I checked diagonal selection, extension multiplicities, the exterior error and uniform convergence within each restriction. |
| [Finding](#finding) | [Atomic masses](../../claims/Yin_C_G1039_v4.md#atoms) | I checked (7), simultaneous returns with shifted errors, the common algebraic integer and the common exponent. |
| [Finding](#finding) | [Moving intervals](../../claims/Yin_C_G1039_v4.md#windows) | I checked the shrinking arcs, atomless limits, uniform small-ball estimate and the growth bounds in (10)–(11). |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G1039_v4.md#crossing) | I checked the common index for two errors, the norm step, discrete persistence and the strict double-angle contradiction. |
| [Finding](#finding) | [Visibility and propagation](../../claims/Yin_C_G1039_v4.md#coordinate) | I checked the squared substitution, spectral weights, cofactor expansion and propagation in the same embedding. |
| [Finding](#finding) | [Integral splittings](../../claims/Yin_C_G1039_v4.md#split) | I checked degree growth, concentration of summands, equal multiplicities, edges and adjacent deletion. |
| [Finding](#finding) | [Complete norm and exception](../../claims/Yin_C_G1039_v4.md#limits) | I checked the field choices, exterior contribution, conditional family and limits on the polynomial conclusion. |
| [Finding](#finding) | [C1039 v1 norm definition](../../claims/Yin_C_G1039_v1.md#statement) | I checked the reciprocal determinant, product over every embedding, zero criterion and total logarithmic normalization. |
| [Finding](#finding) | [C1039 v1 embeddings and spectra](../../claims/Yin_C_G1039_v1.md#norm) | I checked the extension counts, realification, invariant coefficients and individual quadratic contributions. |
| [Finding](#finding) | [C1039 v1 equation (4)](../../claims/Yin_C_G1039_v1.md#means) | I checked both moments for the shifted square of a short moment and for the shifted squared row norm. |
| [Finding](#finding) | [C1039 v1 row estimate](../../claims/Yin_C_G1039_v1.md#rows) | I checked the logarithmic inequality and the small negative part in the mean-square argument. |
| [Finding](#finding) | [C1039 v1 field trace](../../claims/Yin_C_G1039_v1.md#field) | I checked the direct sum and degree cost as context for the uniform assertion. |
| [Finding](#finding) | [C1039 v1 deletion examples](../../claims/Yin_C_G1039_v1.md#deletions) | I checked the cofactor identity, the two-vertex boundary and the repeated trace substitution for the connected block family. |
| [Finding](#finding) | [C1039 v1 selection](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I matched the selected moment, row, norm and example arguments to the relevant earlier evidence. |
| [Finding](#finding) | [C917 v221 trace polynomials](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the integral recurrence, its initial values and the Laurent identity for both lifts. |
| [Finding](#finding) | [C917 v221 equation (2)](../../claims/Yin_C_G0917_v221.md#operator) | I checked the visible eigenspace and the squared vector length in the rational integer comparison. |
| [Finding](#finding) | [C917 v221 rate bound](../../claims/Yin_C_G0917_v221.md#curvature) | I checked how the distribution bound used in the comparison depends on total mass and variation. |
| [Finding](#finding) | [C917 v221 selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | I verified the selection of the operator and spectral arguments for this comparison. |
| [Finding](#finding) | [Earlier recurrence](../../claims/Yin_C_G0917_v209.md#moments) | I compared the initial values and induction identity cited in C917 v221. |
| [Finding](#finding) | [C904 v271 equation (3)](../../claims/Yin_C_G0904_v271.md#phases) | I checked the rational base, unit differences, ordered pairs, disk kernel and error in returning to phases. |
| [Finding](#finding) | [C904 v271 selection](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked the selected phase estimate and its height input at the scope needed for the lifted units. |
| [Finding](#finding) | [C933 v4 height conventions](../../claims/Yin_C_G0933_v4.md#weights) | I checked the normalized embedding weights and inversion for units only. |
| [Finding](#finding) | [Bin22 finite spectra](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked the recorded decomposition in the 27 October 2022 lecture, §§1–2, pp. 1 and 3–4, and its application by realification. |
| [Finding](#finding) | [Mil22 finite extensions](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, conjugacy and the fixed field in the 2022 book, pp. 37, 42 and 44–46. |
| [Finding](#finding) | [Smy08 absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the division by degree for height in arXiv v2, §§1–4, pp. 322–327. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and natural logarithms in the record for arXiv v1, §1, pp. 1–2. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local root sum from the centered formula with the leading scalar and multiplicities. |
| [Finding](#finding) | [Hay59 boundary terms](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula and boundary zeros in the TIFR electronic edition, Part I, §1.2, pp. 3–4, (1.2). |
