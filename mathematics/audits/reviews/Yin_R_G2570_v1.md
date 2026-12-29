---
author: Yin
---

# Exceptional local orders of Walsh sums in C933 v217

<a id="finding"></a>
## Independent review of the full argument

At 2026-12-29T03:41 UTC I found [C933 v217](../../claims/Yin_C_G0933_v217.md#statement) mathematically supported throughout, including (1)–(8) and the application to distinct ternary outputs.
For each fixed admissible \(P\) with \(0<\mu\le1\), fixed \(0<\eta<1/4\) and prescribed \(\log L_D=o(D)\), the bound holds on a common dyadic tail for all the indicated integer sets.
The exponential rate has an absolute constant.
The onset can depend on all three inputs, and the conclusion allows an exceptional individual array.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair.
I received the fixed candidate, assignment and startup facts and verified the 17,556 bytes through line 298 before assessment, SHA-256 `236E10BAF0AC62CDCA8911DA4DBEBD5526B056158617B3E0725DE0B3382FA151`.
I read the candidate and the necessary mathematical passages of v37, v38, v120 and the Kni14 edition note, then formed and reported my first findings before consulting prior assessments or reviews.
I subsequently checked the input decisions, review bindings and supporting source evidence.
I used no development discussions, strategy text, drafts or defenses.
The provenance links were checked for their destinations only.
This review makes no Claim or Task decision.

### Orders at many places

Each member of a set of size \(q\) belongs to \(q-1\) pairs, so the two-stage draw gives it probability \(1/q\).
The fixed offsets in the resulting binary box contribute only a phase in the character average and disappear from differences.
The zero array may be counted in (4), while (1) and the construction of the integer profile exclude it.

The \(D\) powers of \(t_N\) are independent over \(\mathbb Q_2\) by their distinct valuation fractions.
They exhaust the local degree, and a negative integral valuation on any coefficient would put the least term below zero.
Thus the local integer ring is free in this basis over \(\mathbb Z_2\), giving the cyclic coordinates used for character orthogonality.
The sign action on the completely split places realizes exactly the indicated Walsh rows with unit column factors.

On any \(l\) rows the full subset matrix has rank \(l\) over \(\mathbb F_2\).
Removing the columns above \(d\) costs at most \(n/(t^2D)\) by the binomial variance, uniformly in the row set.
In the remaining nonsingular minor the determinant is odd and hence a local unit.
Products of the factors \(1-\chi_\epsilon(\mathbf1_{\{i\}})\) supply the monomials multiplied by \(2^{|J|}\), so the Walsh columns on the selected rows span at least \(2^d\mathcal O^{l'}\).
Replacing any column of a minimum-valuation basis by another column cannot lower the determinant valuation.
The determinant ratios therefore give integral coordinates.
Translation multiplies each row by a sign and each shifted column by a unit relative to the original column.
It preserves the containment, and uniqueness of coordinates after scaling by \(2^{h-d}\) proves (3).

Averaging over the \(n\) translates counts each vertex \(l'\) times, including repetitions of a translate.
The geometric mean with exponent \(n/l'\) recovers the full product, and \(2m\le 1/\kappa\le n/l'\).
Since \(h-d\ge tD/2-1\) and \(m\) is fixed, each integer \(d_z(j_z-j'_z)\) has magnitude less than \(2^{h-d}\) eventually.
By (3) a surviving term has identical counts at every vertex, even for negative or even differences \(d_z\).
This gives the central binomial factor, bounded by \((m+1)^{-1/2}\le\rho/16\) using \(m+1>512/\rho^2\).
When at least \(\rho n\) places qualify, each sampling step retains conditional success probability at least \(\rho/2\) since \(l\le\rho n/2\).
The floor in \(h\) weakens the required congruence.
Taking the worst rank loss, the base-two logarithm in (4) is at most \(-3l+(l-l')\log_2(16/\rho)=-3\kappa n+o(n)\).

### Complementary columns and unrestricted individual orders

The Walsh inverse is \(W/n\), so adjoining the complementary coordinate columns introduces \(n^{-s}\) when the radical diagonal and \(W\) are factored out.
Every term in \(J^2\) pairs the inverse monomials for each complementary column.
One copy of every \(B_a\) per pair leaves factors \(B_a,B_a/U_a,A_a\), all integral since the middle square is \(A_aB_a\).
The resulting nonzero integer norm bounds the dyadic contribution even with possible odd denominators in \(J\).
Its normalized dyadic exponent is \(sD\lambda+2\mathbb E_\epsilon v_\epsilon(J)\) because each place has degree \(D\).

Row scaling has determinant one by balance of each bit.
The squared modulus of a scaled inverse entry is \(\exp(-\sum_i w_{ba_i})\), also for imaginary radicals.
After keeping the Gram volume of the first \(k\) columns, projection bounds the remaining squared volume by \(n^s\exp(-s\sum_i w_{ba_i})\).
The \(B_a\) product contributes \(sD\ell_8\) in logarithms, leaving \(sD(\ell_4+\ell_8)/2\) before the dyadic subtraction.
The prefactor contributes \((n-2s)D\log2\) to the logarithmic estimate, so adding \(s\log n\) gives \(kD\log2\) in (5).
For \(s=0\) the comparison reduces to the nonzero integer determinant of \(C\).

In a minor of size \(j\), a repeated monomial index in the column expansion makes the term vanish.
The other terms have integral local coefficients after extracting the indicated powers of two.
The total possible deficit from \(jD/2\) is bounded by \(n\mathbb E|X-D/2|\le n\sqrt D/2\) for \(X\) binomial with parameters \(D,1/2\).
Expansion on all rows carrying positive translated profile entries charges this deficit only once, including when there are no such rows or the complementary minor is empty.
Each translated profile entry has mean one.
This gives (7) for any support and maximum, even if a single place carries mass \(n\).

### Counting the sparse profiles

Before flooring, the normalized excesses sum to at least \(4n\), so after flooring there is mass at least \(3n\) available to reduce to \(n\).
Outside the event bounded in (4), fewer than \(\rho n\) entries are positive.
The support and composition counts each sum to at most \(2^{h_2(\rho)n}\), using \(\binom{n-1}{j-1}\le\binom nj\).
For example, \(c_1=2^{-14}\) works uniformly since \(y=\log(2/\eta)>2\) gives \(\log(e/\rho)=1+13\log2+y+\log y\le8y\).
Then \(2h_2(\rho)\le16c_1\eta/\log2<\delta/4\).
The omitted vertices specify only \(o_P(n)\) further bits.

Differences within a group vanish off \(B_N\), and the common lower orders pass to every integral combination by the valuation inequality.
A coordinate projection with nonzero basis minor is injective on the real span and on its translate, with at most \(2^k\) projected arrays.
For a group of the proposed large size this gives \(k\ge(1-\delta)n\).
Each sum of \(D\) weighted differences recovers every bit after the fixed offset is restored and the coordinate difference divided out.
Projection preserves all \(|\mathcal F|^D\) distinct sums.
The projected generators have coordinates bounded by \(L_D\), so the cells in each coset are disjoint inside the cube of side \(4nL_D\).
Multiplying the per-coset volume bound by the index cancels the determinant of the smaller lattice \(\Gamma\).
The largest minor and the real squared-minor identity then give
\[
 \log_2\det\Lambda
 \le D(k-\log_2|\mathcal F|)+k\log_2(4L_D)+n/2 .
\]
This proves (8) uniformly, with no bound on the offsets.

In the weighted squared-minor sum each nonzero term uses \(k\) retained vertices and acquires a factor at most \(e^{k\eta_ND}\).
Combining (5), (7) and (8) leaves
\[
 t\le \frac{\log_2\det\Lambda}{kD}
       +\frac{\eta_N}{2\log2}+\frac{sT_N}{2k\log2}
       +\frac{n}{2k\sqrt D}.
\]
With \(T_N\le6+o_P(1)\), the limiting upper bound divided by \(\eta\) is at most \((1+3/\log2)/(64(1-1/256))<1/4\).
This contradicts \(t=\eta/4\).
Summing over groups and adding (4) gives the claimed rate since \(\kappa<\delta/2\) and the factor two can be absorbed on the tail.
Restriction to relative size \(2^{-o(n)}\) costs only \(o(n)\) bits.

### Application and source scope

In v37 the single subtracted vector fixes the binary choices before modulation.
Allowing a second choice off \(B_N\) gives an enclosing box of size \(2^n\).
Even an input-dependent sign translation preserves the exceptional event, so each exceptional distinct output requires a distinct exceptional input.
The construction has at most \(n\) preimages per output and supplies \(2^{n-o_P(n)}\) distinct arrays.
Their degree gives the pointwise lower order \(r_D\) by v38 (13).
Outside the exceptional set in (1), their mean is below \(D/2+\eta D\), and \(D/2-r_D=o(D)\).
This proves convergence in probability also on every stated subfamily.

For fixed \(0<\mu<(\log2)/12\), the strict mask range gives \((1/2-2\gamma)\log2>6\mu\), so v37 forces the trace and face identities throughout the constructed family.
For any fixed \(a>0\), choosing \(\eta<a\mu\) in the allowed range absorbs the rounding and \(D^{2/3}\) losses eventually at that \(P\).
The individual norm inequality requires energy at least \(2r_D\log2+(2a\log2-6)\mu D-g\log2\) for the stated gain.
This verifies both strict thresholds and leaves the selection question open, with no uniform level threshold along shrinking records.

I found adequate source identification and applicability for the uses above.
The reviewed prefixes for v37 and v120 match R1896 and R2136, and removing only the added `ODo14` key in memory reproduces the R1902 digest for v38.
I reused the independent arithmetic and truncation checks at their recorded scopes.
The degree hypothesis applies to powers four, eight and sixteen, and the required conductor inequalities hold eventually at fixed \(P\).
The v37 independence and grid limit retain the accepted equal-field triple of Ope26u relative Theorem B, family 383 at `0a7d702ba75db81ba09de7600adeefcd637588c1`.
For the unit twist the relative charge vanishes, there is no exceptional polynomial restriction and each contributing prime is counted once with one degree normalization.
The strong lifting condition is strict since \(\theta-\lambda>2\).
Kni14 uses transpose, which suffices for both real squared-minor expansions here.
The v120 comparison uses only this identity.
I did not re-audit external proofs, replay formal verification or review completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v217 Question](../../claims/Yin_C_G0933_v217.md#origin) | Rarity versus selection of one array, with project links checked as provenance only. |
| [Finding](#finding) | [v217 Prescribed coefficients](../../claims/Yin_C_G0933_v217.md#statement) | All hypotheses, order conventions, uniform quantifiers, (1), the relative size consequence and the reduction to (2). |
| [Finding](#finding) | [v217 Many places](../../claims/Yin_C_G0933_v217.md#many) | Every row set, dyadic basis, translated spans, (3), finite character averaging, central coefficient, sampling and (4). |
| [Finding](#finding) | [v217 Complementary determinant](../../claims/Yin_C_G0933_v217.md#complement) | All lattice ranks, integral clearing, Gram and norm factors, common profiles and the minor lower bound in (5)–(7). |
| [Finding](#finding) | [v217 Few places](../../claims/Yin_C_G0933_v217.md#few) | Profiles, uniform entropy cost, retained vertices, projection, lattice cells, (8), constants and conclusion of (1). |
| [Finding](#finding) | [v217 Ternary application](../../claims/Yin_C_G0933_v217.md#scope) | Distinct outputs, convergence in probability, strict mask range, both energy comparisons and fixed-record limits. |
| [Finding](#finding) | [v37 Trace and cube data](../../claims/Yin_C_G0933_v37.md#statement) | Fixed polynomial, integral traces, all labels, energy and Fourier normalization. |
| [Finding](#finding) | [v37 Family size](../../claims/Yin_C_G0933_v37.md#abundance) | Equation (3), uniform energy, alphabet and exact degree. |
| [Finding](#finding) | [v37 Selection](../../claims/Yin_C_G0933_v37.md#criterion) | Quantifiers and energy allowance for a single array in (9). |
| [Finding](#finding) | [v37 Local arithmetic](../../claims/Yin_C_G0933_v37.md#orders) | Degree, independent square classes, distinct valuation fractions in the power basis, unit radicals and complete splitting. |
| [Finding](#finding) | [v37 Source limits](../../claims/Yin_C_G0933_v37.md#inputs) | Dependence of the grid limit and independence on the equal-field theorem. |
| [Finding](#finding) | [v37 Retained vertices](../../claims/Yin_C_G0933_v37.md#tails) | Truncation, clipped signs, union over labels and common vanishing error. |
| [Finding](#finding) | [v37 Binary origin](../../claims/Yin_C_G0933_v37.md#count) | Largest fiber, fixed subtraction, extending by zero and multiplicity after modulation. |
| [Finding](#finding) | [v37 Degree and divisibility](../../claims/Yin_C_G0933_v37.md#degree) | Integral interpolation and the order of every nonzero Walsh coefficient. |
| [Finding](#finding) | [v37 Trace identities](../../claims/Yin_C_G0933_v37.md#vanishing) | Equations (7)–(8) for the stated strict measure and mask ranges. |
| [Finding](#finding) | [v37 Face argument](../../claims/Yin_C_G0933_v37.md#faces) | Alternating cancellation, norm threshold and expansion of each face indicator. |
| [Finding](#finding) | [v38 Weights](../../claims/Yin_C_G0933_v38.md#statement) | Conventions for the trace cost, vertex weights and energy. |
| [Finding](#finding) | [v38 Trace cost](../../claims/Yin_C_G0933_v38.md#maximal) | Upper bound for the trace cost in (4). |
| [Finding](#finding) | [v38 Finite estimate](../../claims/Yin_C_G0933_v38.md#trace) | Trace congruence, common local order and paired root product at four and eight. |
| [Finding](#finding) | [v38 Signs and degree](../../claims/Yin_C_G0933_v38.md#places) | Place translation, nonvanishing, local degree and estimate (13). |
| [Finding](#finding) | [v38 Minor comparison](../../claims/Yin_C_G0933_v38.md#minor) | Matrix and row selection in (14)–(15), local norm multiplicity and comparison of the two clearings. |
| [Finding](#finding) | [v38 Gram comparison](../../claims/Yin_C_G0933_v38.md#gram) | Complex determinant estimate by projection and rank-one specialization of (14). |
| [Finding](#finding) | [v38 Individual bound](../../claims/Yin_C_G0933_v38.md#common) | Equation (11) for the actual orders and comparison with both energy allowances. |
| [Finding](#finding) | [v120 Real minors](../../claims/Yin_C_G0933_v120.md#rows) | Squared-minor expansion by multilinearity only. |
| [Finding](#finding) | [Cauchy–Binet](../literature/Kni14/readme.md#edition) | Knill arXiv v3, (1) on p. 1 and Theorem 7 and Corollary 8 on p. 16, real transpose convention. |
| [Finding](#finding) | [Relative theorem](../literature/Ope26u/readme.md#edition) | Family 383 revision and distinction between specification and solution. |
| [Finding](#finding) | [Equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Length three, identity extension, no exceptional restriction or ramification cost. |
| [Finding](#finding) | [Unit triple](../literature/Ope26u/Yin_U001.md#normalization) | Normalized height and once-per-prime radical for the twist. |
| [Finding](#finding) | [Evidence limits](../literature/Ope26u/Yin_U001.md#evidence) | Accepted external statement and extent of prior verification. |
| [Finding](#finding) | [Local lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on p. 18 in the complete dyadic field at one with derivative two. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure and integrable circle zeros in the truncation input. |
| [Finding](#finding) | [Tail input](../literature/Hoe63/Yin_U001.md#independent-sum) | Theorem 2, printed p. 16, (2.6) for the clipped signs and forbidden rows in v37. |
| [Finding](#finding) | [R1896](Yin_R_G1896_v1.md#finding) | Independent v37 coverage of arithmetic, grid tails, exact-degree construction, masks and selection limits. |
| [Finding](#finding) | [R1902](Yin_R_G1902_v1.md#finding) | Independent v38 coverage of the trace cost, splitting, Gram inequality and individual orders. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | Independent v120 coverage of the real minors and Kni14 convention only. |
