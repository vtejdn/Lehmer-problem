---
author: Yin
---

# Independent review of the minimum joint height over number fields

## Finding

At 2026-12-26T19:27 UTC I found **no mathematical gap** in the [full working candidate C904 v282](../../claims/Yin_C_G0904_v282.md#statement), SHA-256 `903AAAFF0272CAC2AEAE4CD5B02004A0AAC054EAB52CEE2872BCFC885527E7F4`.
The bound, both directions at equality and in the limit, the absolute separation from functions outside the displayed family, and the relative evaluation consequences hold with the stated exclusions.
The separation is qualitative.
It gives no positive separation from all functions of strictly larger height.

Sheng Yin is the human author of this record.
I reviewed the statement and all five argument sections as a Codex agent in a separate context with no role in development or repair.
I received the fixed object, scope, review questions, startup facts and original objective.
I formed my first findings from the candidate and the relevant mathematical bodies with assessment histories withheld, then checked the fixed input decisions, earlier findings and source evidence at the uses below.
I received no development discussion or author defense.
This intermediate review makes no Task decision.
Neither alternative for unrestricted total logarithmic Mahler measure follows from this theorem.

### Normalization and the first coefficient

Coprime Laurent presentations differ by a common unit, a scalar times a monomial.
Coprimality survives field extension, since a common irreducible divisor over a finite normal closure would give a common divisor over the base by multiplying its distinct conjugates normalized to have least term one.
The product formula cancels a scalar.
For a prime over \(p\), the \(ef\) local embeddings each give log modulus \(-\operatorname{ord}_{\mathfrak p}(a)\log p/e\).
Taking the maximum over the list and summing gives exactly the signed \(\log C_{\mathfrak p}\) in (1), including for fractional coefficients.
Under extension the orders and log norms scale by the relative \(e\) and \(f\), and the sum of their products is the extension degree.
The archimedean sum has the same multiplier, counting both embeddings of a complex pair.
This gives \(T(cX^u)=h(c)\) and explains why the exclusion must include all such scalars.

Separate monomial shifts preserve both local maxima on the torus and the finite coefficient lists.
After shifting, \(f_0G-g_0F\ne0\) precisely in the case under review.
The first exponent \(v\) and the polynomial \(Q\) are determined before choosing \(w\).
For each nonzero difference of relevant exponents, the leading term of its dot product with \((N^{r-1},\ldots,1)\) has the lexicographic sign for large \(N\).
This handles negative coordinates and makes the least specialized term unique for every embedding and phase.

The translation argument of v276 retains a chosen coefficient and eliminates another, at cost \(8t/\delta\) on an intersection of measure at least \(\delta^2/2\).
After scaling, its power bound gives integrable negative logarithms for the multivariate polynomials and the nonzero slices, also with complex coefficients.
Only individual integrability is needed as supports grow.
Haar translation for each circle point therefore permits the Fubini step.
For an interior root \(\gamma\), the difference \(|1-\bar\gamma z|^2-|z-\gamma|^2=(1-|\gamma|^2)(1-|z|^2)\) has the required sign.
Exterior factors have harmonic logarithms, and for circle roots the radial logarithm series converges in \(L^2\) by square summability of \(1/n\).
Thus the zero-free \(O\) dominates both moduli inside, even with common boundary zeros.
No reality or symmetry of the slices is needed.

In \(A_0 B-B_0 A\) the coefficients below \(j\) cancel, so only \(O(0)^{-1}\) from the inverse series enters the coefficient at \(j\).
This gives both factors \(e^{-L}\) in (5).
Averaging a bounded disk function \(H\) retains exactly its multiples of \(j\), with no loss of the disk bound since every \(Z\) in the disk has a \(j\)-th root there.
For \(|H_0|<1\), the disk automorphism followed by division by \(Z\) has value \(H_j/(1-|H_0|^2)\) at zero.
The maximum principle gives the coefficient estimate and forces (6) at equality, with \(|H_0|=1\) handled separately by constancy.
The slack in the last step of (7) is \((1-ae)(1-a)(1-e)\).
As \(d_j\ne0\) and \(ae>0\), both \(s\) and \(t\) are strictly positive.

For \(u_0=f_0g_0\) and \(u_0=\Delta\), respectively, the two variables are \(2L-\log|\sigma u_0|\).
The ultrametric inequality bounds each \(|u_0|_{\mathfrak p}\) by \(C_{\mathfrak p}^2\), giving exactly the nonnegative deficits in (8).
Since \(q'(s)=-2/(e^{2s}-1)\) is negative and strictly increasing, \(t\ge q(s)\) gives \(2T\ge q(2T)\) with the stated direction.
The fixed point equation for \(x=e^{-s}\) is \(x=1-x^2\), proving (2).

### Varying slices and descent to the field

Squeezing \(q(\mathbb E s)\) first and inverting gives \(\mathbb E s\to s_*\).
Both remaining intermediate means also tend to \(s_*\).
The difference from the tangent is bounded below by a positive constant outside each neighborhood of \(s_*\), so its vanishing mean forces concentration.
The further error \(t-q(s)\) tends to zero in mean.
The bounded negative parts of \(s-s_*,t-s_*\) then give (9) on the varying probability spaces.
At infinity \(\log|\sigma c|=s-t\), and each finite log modulus of \(c\) is the difference of the corresponding two nonnegative local deficits.
This controls the full height in (10), even if small exceptional sets carry large logarithms.

Along any sequence of slices with \(s,t\to s_*\) the slack in (7) tends to zero while \(ae\to r_0<1\).
After extraction the two constant terms have limiting moduli \(1,r_0\) in some order.
For the first function in that order, the squared norm off the constant term is bounded by one minus its squared initial modulus.
In the determinant this forces the other function's \(j\)-th coefficient to have limiting modulus \(r_0=1-r_0^2\).
A diagonal limit in the variable \(Z\) of the averaged functions is bounded by one and extremal at order one.
For its automorphism (6) the energy is
\[
 |H_*(0)|^2+(1-|H_*(0)|^2)^2\sum_{k\ge0}|H_*(0)|^{2k}=1.
\]
For any fixed \(m\), deleting the indices \(0,j,\ldots,mj\) leaves squared norm at most one minus the mass at those indices.
Its limit superior is at most the tail energy of \(H_*\) beyond \(m\).
This gives convergence to \(H_*(z^j)\) in coefficient norm, including the indices between successive multiples.
All products pass to this limit by the uniform disk bounds and the isometry of substitution.

Writing \(U_*=\alpha B_*\), \(V_*=\beta A_*\), I obtain
\[
 \frac{U_*}{V_*}=
 \begin{cases}
 (1+(1+r_0)c_0Z)/(1+r_0c_0 Z),& A_*=\alpha,\quad c_0=r_0\eta/\beta,\\
 (1-r_0c_0 Z)/(1-(1+r_0)c_0Z),& B_*=\beta,\quad c_0=-r_0\eta/\alpha .
 \end{cases}
\]
The second denominator can vanish in the disk.
Cross multiplication gives the analytic identity \((1+\lambda c_0Z)U_*=(1+(\lambda+1)c_0Z)V_*\) in both cases.
Thus one limiting factor vanishes, with \(\lambda=r_0\) or \(-\varphi\) respectively.
Every subsequence permits this extraction, which proves (11) for the product without choosing a common branch across slices.

Set \(E=f_0G-g_0F\), \(P=f_0g_0 E-\Delta X^v g_0F\) and \(W=\Delta X^v E\).
Then \(Q_\lambda=P+\lambda W\) and \(Q=P^2-PW-W^2\).
This checks descent of the product and the eighth power at finite primes, independently of support size.
On specialization each factor contributes the divisor \(e^{3L}O\), since \(U,V\) each contain \(e^{-L}/O\) and \(d_j\) contains \(e^{-2L}\).
For nonzero \(Q\), the same least coefficient \(q_0\) works across the whole probability space for that pair.
The monomial phase has modulus one and \(O(0)^2=e^{2L}\), hence the initial coefficient modulus is \(Y=|\sigma q_0|e^{-8L}\).

The norm in (11) is measurable by radial integration or its Taylor sums.
Each factor is bounded by \(2+r_0+\varphi\).
If the product norm exceeded a fixed positive threshold with nonvanishing probability along a subsequence, (9) would let us select slices there with \(s,t\to s_*\), contradicting (11).
Consequently its mean tends to zero and so does \(\mathbb E Y\).
But
\[
 \log\mathbb E Y\ \ge\ \mathbb E\log Y
 =-8T+D^{-1}\sum_{\mathfrak p}\log(C_{\mathfrak p}^8/|q_0|_{\mathfrak p})\ \ge\ -8T .
\]
This excludes any infinite subsequence with \(Q\ne0\).
The argument takes no limit of the logarithms of small coefficients.

The Laurent ring over \(K(\sqrt5)\) is a domain, and \(W\ne0\).
A vanishing factor therefore gives a unique root for the fixed shifts and \(v\), in \(K\) by a coefficient ratio.
Solving gives (12) since \(\lambda(\lambda+1)=1\).
Restoring shifts costs only \(X^u\).
Failure of an absolute separation would produce exceptions with \(T<c_*+1/n\), contradicting eventual membership, and either root generates \(\mathbb Q(\sqrt5)\).

### Parameters, equality and limits

For \(t=cX^v\), subtraction of \(\lambda(\lambda+t)\) from \(1+\lambda t\) gives the unit \(\lambda\).
This proves coprimality even for nonprimitive \(v\), and the two linear expressions are nonproportional.
Reversing \(v\) replaces \((\lambda,b,c)\) by \((-1/\lambda,-b,-1/c)\) without changing \(R\).
This checks the other root explicitly and preserves both heights.
With \(v\) lexicographically positive, the first discrepancy of the displayed pair recovers \(c\) because \(\Delta=bc(1-\lambda^2)=b\lambda c\) after the shifts.

The four coefficient moduli at a finite prime give exactly the product of maxima in the proof.
At infinity a nonzero character has Haar distribution even if its exponent is divisible.
Jensen on the two linear factors, including a possible boundary zero of either, gives the two separate means.
Each decreases by at most \(|\log q|\) from its value at \(q=|c'|=1\).
At radius one the two unscaled moduli agree pointwise since \(\lambda'\) is real, and their common minimum is at least \(1-r_0\).
The triangle inequality changes either modulus by at most \(\varphi|q-1|\) before scaling.
This gives the upper estimate for the log maximum uniformly in \(b'\), using \(1+C(q-1)\le q^C\) for \(q\ge1,\ C\ge1\).
The two conjugates of the unit \(\lambda\) occur equally often, and \(D^{-1}\sum_\sigma |\log|\sigma c||\le 2h(c)\).
Including the finite terms yields (13).

Necessity in (4) uses (10) for the actual \(c\) in (12), then \(h(b)\le T-c_*+2h(c)\).
Sufficiency follows by squeezing in (13).
For a constant sequence the shifts, discrepancy and root can be fixed, hence both heights vanish.
The product formula then forces integrality and unit modulus at all embeddings, and the bounded integral coefficients of the powers' minimal polynomials give torsion by repetition.
Conversely torsion gives equality in (13).
For a check on the separation claim, take \(\lambda=r_0,\ c=1,\ b=2^{1/n}\) over the field they generate.
Then \(T=c_*+\log(2)/n\), so the small-height conclusion cannot be strengthened to eventual torsion.

### Projection to relative evaluations

I checked the pair case of v279 directly.
With nonzero algebraic coordinates the enlarged box over \(K\) contains each polynomial and every product in the evaluation equations, through exponent \(n_i-1+la_i\).
This gives nonzero values and lifts the equations to identities.
Coprimality makes the common multiplier polynomial, and degree additivity cuts out exactly \(M\) shifts.
The embedding matrix on a relative basis is invertible by separability and the Vandermonde argument.
Thus the conjugate equations have rank \(2N-M\) and span the bilinear annihilator.
Complementary minors give the same exterior height on both sides.
Dividing by a maximal coefficient leaves an injective multiplication map after reduction since one polynomial survives.
This yields the exact finite factor \(C_{\mathfrak p}^{lM}\) in the column norm.
At infinity orthogonalization gives multiples with a monic leading shift, whose log integral is nonnegative by successive reversal and Jensen.
Orthogonality and the geometric mean bound give at least \(lM\) times the joint integral in the log volume.
For a pair we can select a basis from the generating rows, each a tensor of the two powered values with a signed interchange and the box vector.
Each selected row costs at most \(S+\tfrac12\log N+l h(R(x))+\tfrac12\log 2\) in height.
The product bound for volumes and finite minors therefore gives
\[
 l M T(R)\le(2N-M)\big(lh(R(x))+S+\tfrac12\log(2N)\big).
\]
Here the polynomial gcd condition implies Laurent coprimality and the projective ratio height is unchanged by inversion.

Dividing gives (14).
Under the two asymptotic box conditions the multiplier of \(T\) tends to one and the additive error vanishes.
If the output tends to \(c_*\), solving the inequality for \(T\) gives \(\limsup T\le c_*\), so (2) forces (4).
An infinite subsequence of nonmonomials rules out output tending to zero.
Independence cannot simply be dropped, as \(x=1,\ R=1+X-X^2,\ n=l^2\) has zero output height and both asymptotic size conditions while the powers coincide.

For \(d=[K(x):K]\to\infty\) and \(B_d=\log(2d)+2dh(x)\), taking \(n=d-la>la\) gives the power basis and \(2N-M=d\).
When \(aB_d=o(d)\), rounding \(\sqrt{dB_d/a}\) gives \(B_d=o(l)\) and \(la=o(d)\).
For (15), along a violating subsequence \(aB_d/d\le c_*/4-\epsilon\), so \(1\le a=o(d)\).
Taking \(l=\lfloor d/(4a)\rfloor\) retains at least half the threshold and loses at most \(B_d/(2l)=(2+o(1))aB_d/d\).
This leaves at least \(2\epsilon-o(1)\), contradicting convergence to zero.

I checked the phase estimate in v271 first with \(s\ge2\) relative conjugates of a nonzero number \(z\).
For distinct conjugates \(u,w\), each finite order satisfies \(\nu(u-w)\ge\min(0,\nu(u))+\min(0,\nu(w))\).
By the product formula the mean of \(\log(|u-w|/(\max(1,|u|)\max(1,|w|)))\) over distinct ordered pairs and base embeddings is therefore at least \(-2h(z)\).
Reflection preserves the phases, and the logarithm series at \(t=1-1/s\) for \(s\ge2\) costs \(\log s/(s-1)\) on the diagonal and \(-\tfrac12\log t+2h(z)\) off it after division by \(t\).
Passing from the reflected means to phase means costs at most \(2(h(z)+h(1/z))\) in averaged squared modulus.
This yields the bound \(6h(z)+3\log(2s)/s\), also trivial at \(s=1\).

For the sharp example Eisenstein at two gives absolute degree \(m\), so \(m/2\le d\le m\) and \(aB_d/d\to0\).
The integral pair generates the unit ideal by the same subtraction as above.
For each fixed \(k\ge1\), the relative degree of \(x^k\) is at least \(d/k\) and its height is \(k\log(2)/m\).
Every image of \(x^k\) above either embedding has the same number of lifts to \(K(x)\) by separability.
Thus the phase mean in v271 is exactly the \(k\)-th Fourier mean of the original phases.
Its squared modulus averaged over the two embeddings tends to zero by v271 (3), hence so does each term.
Conjugation supplies negative frequencies.
Uniform trigonometric approximation and uniform convergence of the radii to one give the claimed limit for the continuous log maximum, namely \(c_*\).

### Evidence and limits

I found the source evidence adequate for these uses.
I accept the statements and conventions at the passages identified below on the evidence of the local inspections.
I did not reopen the originals or audit their proofs.
For Hay59 I used the centered real log-modulus formula (1.2) with nonzero center, including its boundary-zero convention.
The real coefficient estimate in Smy71 illustrates the comparison in C345 v274.
The complex disk estimate and its equality case are derived directly in v282.
No field restriction or relative measure theorem from Sch73 enters this argument.
The rational cubic threshold in v276 is a comparison only.

I checked the proved decisions and the corresponding finding passages and bindings for the five direct local Claim inputs.
For v279 and v271 the bodies through the final prose newline reproduce the earlier review hashes.
For v276 omitting the two specialization citation sentences at lines 337–338 in the byte comparison reproduces the R2209 and R2210 hash.
Their addition leaves the sublevel proof unchanged.
The current C147 v199 body through its final prose newline does not reproduce the R1473 hash.
I claim no whole-file match there and checked the analytic denominator directly as above.
The earlier findings apply here only to the matching interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C904 v282 statement](../../claims/Yin_C_G0904_v282.md#statement) | Full working hash, Laurent normalization, exceptions, minimum, equality, uniform separation and the equivalence (4). |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G0904_v282.md#slice) | Integrability, specialization, Poisson denominator, determinants, finite deficits and convexity in (5)–(8). |
| [Finding](#finding) | [Near equality](../../claims/Yin_C_G0904_v282.md#near) | Mean convergence, full height of the discrepancy, varying orders, both roots and the product norm in (9)–(11). |
| [Finding](#finding) | [Field identity](../../claims/Yin_C_G0904_v282.md#rigidity) | Separated coefficient, degree eight, convergence in probability, product formula, descent in (12) and absolute separation. |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G0904_v282.md#parameters) | Coprimality, reversed exponents, both local estimates, (13), sharpness and both directions of equality and (4). |
| [Finding](#finding) | [Relative evaluation](../../claims/Yin_C_G0904_v282.md#evaluation) | Independent boxes, (14), implications at the threshold and at zero, relative degrees, (15) and the limiting example. |
| [Finding](#finding) | [C904 v279 statement](../../claims/Yin_C_G0904_v279.md#statement) | Joint height (1), enlarged box (2), and pair inequalities (3) and (4) with the full coefficient field. |
| [Finding](#finding) | [C904 v279 kernel](../../claims/Yin_C_G0904_v279.md#linear) | Lifting the evaluation equations, gcd, dimension and rank after embedding. |
| [Finding](#finding) | [C904 v279 volume](../../claims/Yin_C_G0904_v279.md#volume) | Complementary minors, finite reduction and torus lower bound for the shifts. |
| [Finding](#finding) | [C904 v279 rows](../../claims/Yin_C_G0904_v279.md#rows) | Pair row costs, dimension and the two equal factors in (3). |
| [Finding](#finding) | [C904 v279 one variable](../../claims/Yin_C_G0904_v279.md#one) | Power basis, degree substitution and optimization with the new constant. |
| [Finding](#finding) | [C904 v276 sublevel estimate](../../claims/Yin_C_G0904_v276.md#sublevel) | Translation induction and logarithm integrability after scaling complex coefficients. |
| [Finding](#finding) | [C904 v276 cubic comparison](../../claims/Yin_C_G0904_v276.md#threshold) | Primitive rational case only and location of the two specialization citations. |
| [Finding](#finding) | [C904 v276 content](../../claims/Yin_C_G0904_v276.md#calibration) | Unique factorization and Laurent localization used in checking the multiplier argument. |
| [Finding](#finding) | [C904 v276 embeddings](../../claims/Yin_C_G0904_v276.md#coefficients) | Vandermonde basis argument used over the infinite field \(K\) in v279. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | Poisson extension, reflected factors and the circle logarithm series. |
| [Finding](#finding) | [C345 v274 coefficient argument](../../claims/Yin_C_G0345_v274.md#gap) | Averaging at the first discrepancy and the disk bound, independently of the orientation hypotheses. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | Relative phase estimate (3), finite terms in (4), reflection, averaging and application to fixed powers. |
| [Finding](#finding) | [C904 v275 local count](../../claims/Yin_C_G0904_v275.md#layers) | Local embedding multiplicity and signed prime weights behind v279 (1). |
| [Finding](#finding) | [C933 v4 place formulas](../../claims/Yin_C_G0933_v4.md#weights) | Extension of orders and log norms and the product formula used in v271. |
| [Finding](#finding) | [Smy08 U001 heights](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height with finite places, the radical example and the nonzero case of Kronecker on p. 322. |
| [Finding](#finding) | [Smy08 U001 edition](../literature/Smy08/Yin_U001.md#smy08-u001) | Retained arXiv v2 and inspection scope for the height conventions. |
| [Finding](#finding) | [Hay59 U001 Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic edition, Part I §1.2, pp. 1–4, centered (1.2) and boundary zeros. |
| [Finding](#finding) | [Hun74 Eisenstein](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15, pp. 164–165, for the primitive polynomial \(X^m-2\) over the integers. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11, pp. 162–163, in the content argument of v276. |
| [Finding](#finding) | [BGH21 U001 orders](../literature/BGH21/Yin_U001.md#normalization) | Integer orders, ramification and absolute norm in the convention of v279. |
| [Finding](#finding) | [Kni14 minors](../literature/Kni14/readme.md#edition) | Version 3, (1) and Corollary 8, with conjugation in the Gram product in v279. |
| [Finding](#finding) | [Mil22 separability](../literature/Mil22/readme.md#finite-splitting-field) | Characteristic-zero splitting and embedding counts for the phase argument. |
| [Finding](#finding) | [Smy71 U001 coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | Real first coefficient inequality L1 on pp. 170–171 and constant endpoint, for comparison. |
| [Finding](#finding) | [Smy71 U001 disk products](../literature/Smy71/Yin_U001.md#smy71-inner-products) | First discrepancy of normalized products in the comparison behind C345 v274. |
| [Finding](#finding) | [Sch73 U001 Theorem 2](../literature/Sch73/Yin_U001.md#theorem-2) | Field restrictions of the comparison in C345 v274, unused in v282. |
| [Finding](#finding) | [C904 v279 decision](../../claims/Yin_C_G0904_v279.md#decision-height-from-conjugate-equations) | Proved selection for the independent box and relative one-variable formulas. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | Proved selection including the phase means. |
| [Finding](#finding) | [C904 v276 decision](../../claims/Yin_C_G0904_v276.md#decision-sparse-valuation-and-height-limits) | Proved selection including the sublevel argument and rational comparison. |
| [Finding](#finding) | [C345 v274 decision](../../claims/Yin_C_G0345_v274.md#decision-signed-orientations-relative-gap-reviewed) | Reviewed selection containing the disk estimate. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Proved selection containing the Poisson construction. |
| [Finding](#finding) | [R2213 finding](Yin_R_G2213_v1.md#finding) | Normalization, evaluation kernel, volume, row costs and relative degree choice in v279. |
| [Finding](#finding) | [R2214 finding](Yin_R_G2214_v1.md#finding) | Enlarged box, pair constants and the one-variable optimization in v279. |
| [Finding](#finding) | [R2177 finding](Yin_R_G2177_v1.md#finding) | Finite-place signs, extension multiplicities, reflected means and the phase bound in v271. |
| [Finding](#finding) | [R2209 finding](Yin_R_G2209_v1.md#finding) | Difference induction and the scope of the rational comparison in v276. |
| [Finding](#finding) | [R2210 finding](Yin_R_G2210_v1.md#finding) | Complex coefficient tails in v276 and the unrelated specialization attribution observation. |
| [Finding](#finding) | [R562 finding](Yin_R_G0562_v274.md#finding) | Root averaging and the coefficient bound in C345 v274. |
| [Finding](#finding) | [R1473 finding](Yin_R_G1473_v1.md#finding) | Interior and circle factors of the common denominator in C147 v199 at the matching analytic use. |
