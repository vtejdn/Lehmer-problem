---
author: Yin
---

# Independent review of quotient sampling on a rotated grid

<a id="finding"></a>
## Weighted estimates, primitive heights and deletion of sample points

At 2026-12-15T21:17 UTC I found the full [C0147 v221 argument](../../claims/Yin_C_G0147_v221.md#statement) mathematically supported, including (1)–(14), sharpness in the stated class and both restricted converses.
The uniform primitive comparison in (7) assumes a fixed relative margin in the totient and a uniform bound on \(A_n\).
The result supplies no bounded-cost numerator on arbitrary shrinking records and makes no completion finding for G0001.

I was a separate Codex reviewer for Yin, the human record author, with no role in proof development or repair.
I received the fixed input, scope and instructions without collaborator dialogue, a development summary, an author defense or a prior verdict.
Before inspecting it I verified SHA-256 `08D66176E774BE597B0EEFF2D2DA7DF0B1E25AE4128E3FE5DCAB5F4509D99EEB` for the working file through the final scope paragraph, before any assessment append.
I checked the statement, proof, necessary mathematical inputs and source evidence under the selected Task and joint contract, formed my first findings, then consulted the applicable dependency decisions and review findings at their bound scopes.
There was no local `mathematics/erratum.md` at inspection.

### Degree, reflection and averaging

The shift of \(Q\) preserves the local moduli at torsion points and contributes a factor of absolute value one to the product over the roots of \(P\), since \(P(0)=1\).
It gives \(Q(0)\ne0\) and degree equal to the original width, including width zero.
In the degree-\((D,D)\) determinant each of the \(2D\) rows must supply its linear term to contribute to the highest power.
The monic divisor \(P^\#=X^{D-d}P\) gives a unit triangular elimination of its shifted rows.
Multiplication by \(bQ\) on the remainder space has determinant of modulus \(b^D |Q(0)|^{D-d}R\), counting repeated roots via the companion matrix.
This works also when the first row polynomial has degree below \(D\).
The leading coefficient is therefore nonzero, and the circle mean of the log modulus is at least \(L_b\) by Jensen, equivalently applied to the reversed resultant with that nonzero center value.
Only finitely many phases can annul the resultant or the leading or constant coefficient of \(K\).
Elsewhere a circle zero would be common to the reversed pair.

Outside the exceptional set the leading factors contribute \(|c|^{2D}\), since \(|t|=1\).
The normalization is \(|c|^{2D}\prod_{i,j}a_i a_j=\exp(2D\,m(K))\).
The normalized mixed factor is \(|w_i-w_j|\), bounded by \(|1-w_i\bar w_j|\) by the disk identity.
On the same side there is equality with the latter modulus.
Damping costs \(1/(2n)\) on each of \(D(D-1)\) off-diagonal terms.
Writing \(F_i=(1-\rho_i^2)/(1-r\rho_i^2)\), the diagonal correction is \(\sum_i\log F_i\le0\).
The absolutely convergent series for the damped product gives \(-E_K(r)\), including repetitions.
For distinct sample points the undamped off-diagonal product is exactly \(\Delta_S\), and the damped diagonal is \((1-r)^W\).
This gives (2) for the sample including \(W=1\), since \(1-r\ge1/(2n)\).

Coprimality makes \(u\) bounded for each pair and each \(b>0\).
At a fixed \(z\), subtracting \(u(z)\) from the pencil logarithm leaves a function of mean zero and absolute integral at most \(2\log2\), including equal moduli and either zero coordinate.
Thus the two averages can be interchanged and every finite sample can be averaged separately.
The exceptional phases have measure zero, and the symmetric reflected sums are measurable and have modulus at most \(D\).
From (9)–(10) one obtains \(0\le\int E_K(r)\,d\nu(t)\le B_b\) with no sign assumption on \(L_b\).

### Rotations and subsets

The full reflected product for one root has modulus \(|1-\bar\lambda w_i^n|\).
For \(x=n(1-\rho_i)\), one has \(1-\rho_i^n\ge x/(1+x)\) and \(F_i\le\min(1,4x)\).
This gives the lower factor \(F_i/8\) even at \(n=1\).
Summing and using (10) in the direction
\[
 \sum_i\log F_i\ \ge\ \log|\mathscr R(t)|-2D\,m(K)-D(D-1)/(2n)+E_K(r)
\]
proves the lower bound in (4) after averaging.
The upper factor is at most two on the full product and at each single point.
Removing \(k\) single-point upper errors gives (5).

For the ratio of actual to damped factors the full product is at least \(F_i/16\), since the damped product is at most two.
Each ratio is at most \(r^{-1/2}\), so removing \(n-W\) of them costs at most \((n-W)/(2n)\) in the logarithm per root.
The retained damped sum has absolute value at most \(\sqrt{E_K(r)E_S}\) by the series with weights \(r^j/j\).
In the lower estimate the remaining energy satisfies
\[
 E_K(r)-\sqrt{E_K(r)E_S}=(\sqrt{E_K(r)}-\sqrt{E_S}/2)^2-E_S/4.
\]
In the upper estimate the quotient cost is \(DW/(2n)\) and \(\int\sqrt{E_K(r)}\,d\nu(t)\le\sqrt{B_b}\).
This verifies both signs and constants in (3).

### The primitive orbit and sharpness

The power basis identifies the absolute cyclotomic discriminant with \(\Delta_S\), giving \(W(\log n-A_n)\) for its logarithm, also zero at \(n=1,2\).
Consequently \(E_S\le WJ_n\).
The cokernel of multiplication by the shifted \(Q\) modulo the monic \(P\) has order \(R\).
Imposing \(\Phi_n=0\) gives the common ideal quotient, so \(N_n\mid R\) without monicity or primitivity of \(Q\).
The \(W\) embeddings count both members of every nonreal conjugate pair.
Each finite prime contributes minus the smaller coordinate valuation times the log norm to \(W h_n\), hence the total is \(-\log N_n\).
If one coordinate vanishes this cancels the entire archimedean sum.
In (3) the lower bound thus retains \(L_1-\log N_n\ge0\), while the upper bound can drop both subtractions.
This proves (6).
After division by \(W\), all additive lower losses are uniformly bounded in (7) and the coefficient of \(H\) is at least \(\delta/(2+\delta)\).
The squared upper error from the energy is bounded by \(J_n(2DH/W+D(D-1)/(2nW))\).
The examples of products of primes with bounded \(A_n\) follow from decay of \(\log p/(p-1)\) and summability for the displayed sparse choice.

In C0920 v1 the determinant at the real trace of order \(4m-1\) fixes the quotient independently of the integer parameter.
The trace minimum has degree \(2m-1>m\), excluding common roots.
In the notation of that construction the quotient is represented by \([D(y_l):A(y_l)]\).
Multiplying these coordinates by \(\zeta_l-\zeta_l^{-1}\) gives algebraic integers with conjugate moduli at most six.
For each fixed prime, sign alternation leaves one trace root in each polynomial tending to \(+\infty\) by the sum of roots.
Only finitely many parameters allow a torsion trace, since the possible orders have bounded totient and the two linear pencils have no fixed zero.
Kronecker then excludes extra factors missing the unique exterior root.
Both individual measures grow, and the parameter can be chosen separately at each prime to make \(H\) unbounded along increasing primes \(3\bmod4\).
Here \(A_n\le\log2\) and \(W/D=2-2/D\), excluding any replacement \(c<2\) with fixed margin chosen below \(2-c\).
This does not decide the endpoint or sharpness with bounded individual measures.

### Omitted points and the gap implication

On retained points \(u\le\log|P|+\log(1+|Q/P|)\).
For the complete grid, factoring \(P\) and using (4) leaves coefficient \(n-2D\) on \(H\), with total upper cost \(O_{M,K}(n)\).
For omissions, the singleton estimate uses a new grid of order \(D\), so its energy is at most \(\log(2D)\) and the bound on \(B_1\) there is \(2DH+(D-1)/2\).
This proves (13) for every omitted point, even a zero of \(P\).

Positive measure and irreducibility exclude torsion roots and imply \(d\ge2\) here.
In the smoothed energy of \(P\) the ordered distances give the full log absolute discriminant with a minus sign, and the reflection denominators cost \(2(d-1)\mu\).
Separability and integrality therefore give \(O_M(d\log(2d))\) at \(s=e^{-1/d}\).
The second squared norm in Cauchy–Schwarz is \(-\log(1-s)\le\log(2d)\).
This gives the asserted supremum of \(g-\mu\) on the entire circle.
Damping costs at most \(1/(2d)\) per root in the pointwise upper bound for \(\log|P|\).
Each damped full product is at most two at any rotation.
Subtracting the missing values of \(g\) from its complete sum gives (14), without taking the logarithm of a missing denominator value.

Subtracting \(k\) times (13) from the full lower bound leaves coefficient \(1-2D/n-k/n\) after normalization by \(n\).
The two variable costs after division are bounded using
\[
 \frac{k}{n}\sqrt d\log(2d)\le C,\qquad
 \frac{k}{n}\sqrt{\log(2D)(2DH+D/2)}
 \le C\sqrt{\frac{2H+1/2}{\log(2D)}}.
\]
Thus for large \(D\) a fixed positive multiple of \(H\) is bounded by a constant times \(1+\sqrt H\).
For bounded \(D\) the coefficient box gives only finitely many \(P\).
Even if the omission budget leaves no sample, \(Q=1\) suffices for a bounded pair on that finite set.
No bound on the originally selected pair in this last case is needed.

For C0147 v199 the shifted numerator gives a nonzero second member with \(P\nmid Q\).
I checked the analytic normalization, integer separation and the entropy collision giving a short presentation of \(P/Q\).
The discarded coefficients cost less than half the separation, and the rounded collision costs at most a quarter.
The primitive monic reduced numerator is \(P\), even for nonprimitive \(Q\).
In v154 a common nontorsion zero of specialized coprime residuals yields an untwisted point on a component of codimension at least two.
The bounded character gives an exact relation on the exponents.
Restricting both original forms preserves the ratio and decreases rank with finite branching.
At termination the common factors away from zero are cyclotomic, giving a bounded-length multiple \(CP\).
In v126 the minimal signed blocks give finitely many translated root groups at fixed support, and Euler derivatives through the Vandermonde multiplicity bound recover the whole torsion divisor \(C\).
The signed binomials have uniformly integrable log moduli by rotation and power invariance, so \(J(P)\) is bounded.
The nonzero integer polynomial \(CP\) has bounded support and \(m(CP)=m(P)>0\), exactly the fixed-support gap hypothesis.
The same reasoning applies after (6) on a primitive orbit.

Conversely \(Q=1\) gives \(H=J(P)\).
At \(\lambda=1\) the nonzero integral resultant gives \(\sum\log|P|\ge0\), so (4) bounds (8) by \(\log2+H+(d/n)\log2\).
The primitive converse follows from (6) under (7).
Neither argument deduces bounded \(J(P)\) merely from a gap.

### Source evidence and scope

I found the source evidence sufficient for the uses above.
I reused the recorded edition and passage checks at statement and applicability depth, without a new audit of the external proofs.
Hay59, Part I, §1.2, (1.2) covers boundary zeros, and Tao11, Theorem 1.7.15 applied to the two nonnegative parts supplies both orders despite the repeated order in the preliminary Theorem 1.7.21(iii).
For Bel17, p. 7, I used the corrected integer-ring attribution in U001 and the absolute discriminant in U002.
BMZ07, Theorem 4.1 and DS17, Theorem 2 apply at the scopes above.
The rational relation bound is proved locally by cyclotomic degree grouping, including repetitions and the prime two.
Its identification with Mann's Theorem 1 is through Eve99, p. 3, as recorded in C0345 v204.

The older equal-degree pencil and finite-ideal reviews cover their original hypotheses.
I checked the arbitrary numerator, energy term, rotations and deletions directly in v221.
The comparisons with C0919 v2 and C0147 v202 retain the earlier restrictions, including nonvanishing on the latter's grid and bounded degree-to-order ratio for its bounded-error consequence.
The proof uses the actual integer coefficients, resultant, conjugate values and common ideal.
In (7) the exact primitive value of \(P\) alone distinguishes integer polynomials of degree at most \(d\) since \(\varphi(n)>d\).
There is no assertion of coefficient recovery from a scalar height or cost.
On any hypothetical sequence in the admission class with \(m(P)\to0^+\), even a subsequence of admissible choices with bounded cost would contradict the proved implication.
The negation of uniform selection on a given family means that for every finite cost bound some input admits no permitted choice within it.
That negation alone supplies no sequence of positive measures tending to zero and does not refute G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Weighted sampling](../../claims/Yin_C_G0147_v221.md#statement) | Full hypotheses, Laurent shift, definitions, constants and all assertions (1)–(5). |
| [Finding](#finding) | [Primitive height](../../claims/Yin_C_G0147_v221.md#primitive) | Both bounds in (6), the family quantifiers in (7), prime factors and sharpness. |
| [Finding](#finding) | [One chosen numerator](../../claims/Yin_C_G0147_v221.md#admission) | All implications of (8), selection order, arbitrary omissions, normalization and both converses. |
| [Finding](#finding) | [Weighted pencil](../../claims/Yin_C_G0147_v221.md#pencil) | Degree padding, determinant, exceptional phases, (9)–(11), energy, sample discriminant and absolute integrability. |
| [Finding](#finding) | [Subset bounds](../../claims/Yin_C_G0147_v221.md#rotation) | Reflected products, full-grid error, missing quotients, (12), correlation and averaging. |
| [Finding](#finding) | [Primitive arithmetic](../../claims/Yin_C_G0147_v221.md#arithmetic) | Discriminant, finite losses, zero coordinates, family bounds and sharpness sequence. |
| [Finding](#finding) | [Missing points](../../claims/Yin_C_G0147_v221.md#deletions) | Complete grid, (13)–(14), uniform absorption, finite degrees, irreducible criterion, gap and converses. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v221.md#origin) | Comparisons, arithmetic observation and outstanding existence question. |
| [Finding](#finding) | [C0911 v11 pencil](../../claims/Yin_C_G0911_v11.md#pencil) | Reflected product (4), damping, one-eighth bound and integrability at the original hypotheses. |
| [Finding](#finding) | [C0919 v1 quotient](../../claims/Yin_C_G0919_v1.md#finite-quotient) | Height convention, determinant cokernel and finite valuation formula, with the extension checked in v221. |
| [Finding](#finding) | [C0920 v1 degree scale](../../claims/Yin_C_G0920_v1.md#statement) | Independent Salem minima, uniform projective height and unbounded pair integral. |
| [Finding](#finding) | [C0920 v1 determinant](../../claims/Yin_C_G0920_v1.md#trace) | Real trace degree, monic lifts, coprimality and bounded integral coordinates. |
| [Finding](#finding) | [C0920 v1 roots](../../claims/Yin_C_G0920_v1.md#salem) | Alternation, divergence of both exterior roots, torsion exclusion, irreducibility and prime sequence. |
| [Finding](#finding) | [C0147 v214 conventions](../../claims/Yin_C_G0147_v214.md#statement) | Original monic polynomial, reflected roots and grid convention. |
| [Finding](#finding) | [C0147 v214 smoothing](../../claims/Yin_C_G0147_v214.md#outliers) | Squarefreeness, unpowered discriminant energy and circle supremum only. |
| [Finding](#finding) | [C0147 v45 energy](../../claims/Yin_C_G0147_v45.md#energy) | General radius in (2), conjugate convention and ordered discriminant. |
| [Finding](#finding) | [C0345 v151 normalization](../../claims/Yin_C_G0345_v151.md#energy) | Earlier ordered-pair normalization at the squared radius only. |
| [Finding](#finding) | [C0147 v199 pair](../../claims/Yin_C_G0147_v199.md#height) | Pair convention (1) and forward uniform short presentation (2). |
| [Finding](#finding) | [C0147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | Common analytic denominator, square sums and first nonzero integer coefficient. |
| [Finding](#finding) | [C0147 v199 rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Both moment bounds, entropy costs and order of choices. |
| [Finding](#finding) | [C0147 v199 shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform finite sumsets, thresholds and intermediate band. |
| [Finding](#finding) | [C0147 v199 relation](../../claims/Yin_C_G0147_v199.md#collision) | Finite rounded lists, collision, tail restoration and exact length bound. |
| [Finding](#finding) | [C0147 v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | Monic irreducible family, short multiple, positive logarithm and fixed-support gap. |
| [Finding](#finding) | [C0147 v154 descent](../../claims/Yin_C_G0147_v154.md#descent) | Specialization, primitive reduced numerator, common multiplicities and uniform length. |
| [Finding](#finding) | [C0345 v236 source](../../claims/Yin_C_G0345_v236.md#source) | BMZ07, Theorem 4.1, pp. 20–21 with trivial twists and ALS15 as comparison. |
| [Finding](#finding) | [C0345 v236 restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, primitive quotient lattice and finite descent. |
| [Finding](#finding) | [C0147 v126 divisor](../../claims/Yin_C_G0147_v126.md#torsion) | Minor expansion, exact translated groups and all multiplicity layers. |
| [Finding](#finding) | [C0262 v2 relation](../../claims/Yin_C_G0262_v2.md#statement) | Minimal rational relation clause only. |
| [Finding](#finding) | [C0262 v2 proof](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Cyclotomic degrees and grouping for signed blocks with repetitions. |
| [Finding](#finding) | [C0345 v204 attribution](../../claims/Yin_C_G0345_v204.md#orders) | Mann attribution via Evertse and the matching rational order bound only. |
| [Finding](#finding) | [C0345 v330 cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Rational pattern count and exact power fibers. |
| [Finding](#finding) | [C0345 v330 layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Euler derivatives, inclusion–exclusion and binomial integrals. |
| [Finding](#finding) | [C0911 v11 comparison](../../claims/Yin_C_G0911_v11.md#comparison) | Earlier equal-degree reciprocal hypotheses and prime cutoff only. |
| [Finding](#finding) | [C0919 v2 comparison](../../claims/Yin_C_G0919_v2.md#union) | Equal-degree hypotheses and complementary polynomial in (1). |
| [Finding](#finding) | [C0919 v2 single order](../../claims/Yin_C_G0919_v2.md#individual) | Earlier restriction on the complementary supremum. |
| [Finding](#finding) | [C0147 v202 grid](../../claims/Yin_C_G0147_v202.md#grid) | Two bounded measures, nonvanishing and bounded degree-to-order ratio in the comparison. |
| [Finding](#finding) | [C0147 v202 interpolation](../../claims/Yin_C_G0147_v202.md#interpolation) | One-sided error leading to the comparison only. |
| [Finding](#finding) | [C0910 v16 scope](../../claims/Yin_C_G0910_v16.md#statement) | Center and deficient-rank restriction for comparison only. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data versus the final scalar. |
| [Finding](#finding) | [C0910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Primitive value rank with no derivatives or prefix. |
| [Finding](#finding) | [C0910 v16 limits](../../claims/Yin_C_G0910_v16.md#filters) | Dependence on exact data and extra arithmetic information. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Probability integral, total logarithm, roots with multiplicity and leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula including boundary zeros and the corrected display. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Both integration orders via Theorem 1.7.15 on the preliminary text. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Minimal polynomial, degree, integer ring and power basis, pp. 6–7. |
| [Finding](#finding) | [Bel17 U002](../literature/Bel17/Yin_U002.md#bel17-u002) | Absolute discriminant on p. 7 for the primitive orbit. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Local weights, field extension, total measure and nonzero torsion case. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Section 3 closed-disk criterion for monic factors with nonzero constant term. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2, p. 2 of the retained preprint, for the complete bounded-support integer multiple. |
| [Finding](#finding) | [Eve99 U001](../literature/Eve99/Yin_U001.md#eve99-u001) | Complex nondegenerate counts as comparison only. |
| [Finding](#finding) | [R1152](Yin_R_G1152_v1.md#finding) | Reflected factors, damping and averaging in C0911 v11 only. |
| [Finding](#finding) | [R1150](Yin_R_G1150_v1.md#finding) | Common ideal and projective normalization in C0919 v1. |
| [Finding](#finding) | [R1157](Yin_R_G1157_v1.md#finding) | C0920 v1 trace construction, height, irreducibility and cutoff range. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | C0147 v214 unpowered energy and smoothed norm, independent of the power congruence. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | C0147 v45 ordered discriminant and diagonal term. |
| [Finding](#finding) | [R0562 v151](Yin_R_G0562_v151.md#blaschke-prefix-gap) | Original discriminant sign and ordered-pair cost. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | C0147 v199 pair theorem, irreducible criterion and its external inputs. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | C0147 v154 common-factor descent for a monic reduced member. |
| [Finding](#finding) | [R0562 v236](Yin_R_G0562_v236.md#finding) | Bounded-character statement and lattice restriction in C0345 v236. |
| [Finding](#finding) | [R1379](Yin_R_G1379_v1.md#finding) | Full torsion divisor and rational block input of C0147 v126. |
| [Finding](#finding) | [R0532](Yin_R_G0532_v1.md#current-complete-unit-root-block-finding) | Self-review of C0262 v2 restricted here to its rational grouping proof. |
| [Finding](#finding) | [R0562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | Torsion cosets, rational grouping and multiplicities. |
| [Finding](#finding) | [R1156](Yin_R_G1156_v1.md#finding) | Earlier union and individual bounds, for comparison. |
| [Finding](#finding) | [R1478](Yin_R_G1478_v1.md#finding) | Earlier interpolation and integer bounded-error conditions, for comparison. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Deficient observations and limits on nonlinear processing, for comparison. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total positive measure and limits of a partial implication. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives and scope comparison only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 arithmetic observation requirement only. |
| [Finding](#finding) | [Periodic quotients](../../strategies/Yin_S_G0004.md#periodic-lifts) | Route context only. |
