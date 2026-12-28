---
author: Yin
---

# Independent review of integral seed separation and the distribution of residue signs

<a id="finding"></a>
## Separation, omissions and the number of occupied intervals

At 2026-12-28T11:27 UTC I found the full argument of [C961 v10](../../claims/Yin_C_G0961_v10.md#origin) valid, including (1)–(9) and the final assertion for each sign.
I reviewed the text with SHA-256 `EEB2ED6D571B8866FEA2F3F58AC0735B38CA94592155A667876960CA21A6591E` before assessment.
I was the isolated reviewing Codex agent for Sheng Yin and took no part in developing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical statements before consulting previous project assessments or reviews.
I had no development dialogue or author defenses.
I then checked the exact earlier seed formula, the selected input decisions, the coverage of the earlier reviews and the source records.

### Distances between integral numerators

After a shift, the first and last nonzero coefficients have modulus at most \(\exp(\mu)\) by the root formula in the two directions.
Below \(\log 2\) both are units, and positive measure forces a root off the unit circle.
Changing the sign to give constant term one, taking denominator one and center zero in C147 v211, and using \(2H+\mu=\int|\log|D||\,d\sigma\) gives (1) since \(\Phi(\mu)\to\infty\).
Repeated cyclotomic factors preserve the measure and leave the off-circle root in place.

All logarithmic estimates apply almost everywhere, since nonzero Laurent polynomials have finitely many circle zeros and integrable logarithms.
For \(T=A_1-A_2\ne0\), write \(1/D=(T/D)/T\) and bound \(|T/D|\le2\max_i|A_i/D|\) to account for the two costs and \(\log2\), including a zero numerator.
The negative logarithmic integral of \(T\) is at most \(\log\ell(T)-m(T)\) because \(|T|\le\ell(T)\) and \(\ell(T)\ge1\).
It vanishes for one term.
Otherwise orthogonality gives supremum at least one, and the \(s\) distinct purely imaginary frequencies give the exponent \(s-1\) and exponential factor one in the measurable-set inequality.
With \(C_0\ge1\) the integral of the sublevel bound is \((s-1)(1+\log C_0)\), uniformly even for negative or widely separated exponents.
This proves (2) with an absolute constant.
Both lower bounds on the difference follow by subtraction and \(m(T)\ge0\).
For fixed \(0<\varepsilon<1\) the support bound precludes two passing choices among \(o(H)\) free positions.
Monomial shifts preserve both costs, and the distance bound applies whenever the aligned difference is nonzero.

### Simultaneous estimates over all integers

The two middle coefficients of \(D\) are both \(e+(q_n-e)\), and \(q_0=1\) gives \(\deg Q_e=n+1\) even at \(e=0\).
On the circle \(\overline{D(z)}=z^{-(2n+1)}D(z)\), so \(\overline{F_e(z)}=z^{n+1}Q_e(1/z)/D(z)\) and \(F_e+\overline{F_e}=1\) wherever \(D\ne0\).
Continuity gives the same real part at any removable singularity.
Thus \(|F_e|\ge1/2\), so the negative logarithmic integral costs at most \(\log2\) in \(m(Q_e)-\mu\).

The difference \(Q_e-Q_{e'}=(e-e')(1-z)\) makes the strict exceptional sets disjoint away from \(1\), including when two values tie at the threshold.
On the complement the loss \(\log(2/|1-z|)\) is nonnegative with integral \(\log2\).
Consequently each positive deficit in (3) is bounded by the integral of \(\log^-|D|\) on its own exceptional set.
Countable additivity gives (3) without a restriction on \(e\).
Each qualifying deficit costs at least \(\varepsilon H\) for the stated count when \(H>0\).
Two strict failures of the first bound of (4) would cost more than \(H\), and the measure bound follows for the same choices.

### Robustness under removals

The degree inequality and irreducibility exclude cancellation at every root of \(P\).
Only the added factor at \(-1\) can cancel, so the actual circle poles are simple and reciprocity gives \(g=\mu\).
The residues are real and nonzero in the angular convention since the real part of \(F_e\) is bounded.
After omission each change contributes one gap point, with zero changes for a constant sign or an empty list.
The number is even and every allowed consecutive pairing gives exactly \(r+q/2\) entries including the disk poles.

The prefix through degree \(n-1\) vanishes since \(D(0)=1\), so v9 applies with \(L=n,\ B=1\) independently of the size of \(e\).
Its total mass bound gives \(J_1\le\log(1+2\exp(H/8))\le H/8+\log3\).
For the prescribed \(M,a\) and \(|Z|<M\), subtracting this from the cost lower bound leaves
\[
 C_\delta\frac{\mathcal P_M(Z)+a^2}{n}
 \ \ge\ 3H/8-\log6-C_\delta(1+\mu).
\]
This proves the first line of (6) even under the stated condition on \(J_1\) alone.
With \(\delta=1/4\), no deletions and \(M=\lceil n/2\rceil\le3n/4\), disjointness implies \(\sum k_I\le |Z_0|\) and hence \(\mathcal P_M(Z_0)\le |Z_0|^2\).
If \(|Z_0|\ge M\), the pointwise product bound on \(D\) gives \(H\le(2n+1)\log2\), enough for the same lower bound on \(|Z_0|\).
These choices are independent of the original deletions and work for every admissible omission.

With \(r=1\) the single disk pole is negligible and the individual cutoff costs at most the allowed mass since there are at most \(2n+1\) poles.
At least one of the two standard choices passes (4) before choosing the omissions.
For \(L_*=\log(1/\mu)\), the ratio \(\Phi(\mu)/\log L_*\) tends to infinity, so both the count and the permitted mass improve on v9 (5) for such a choice.
The earlier conclusion still holds for both choices with its own mass budget.

### From the discriminant to the two signs

The core is squarefree and torsion-free by irreducibility and positive measure.
At \(a=1\) in C147 v45, dropping the weights \(|k|\ge1\) on the nonconstant modes bounds the squared \(L^2\) deviation of the smoothed logarithm from \(\mu\) by \(O(d+\Delta)\).
The equal means and the lower bound \(-1\) on the smoothing difference give \(L^1\) error at most two.
The negative part is Lipschitz, the mean is positive, and the factor \(z+1\) has measure zero and positive logarithm at most \(\log2\).
Together with the nonzero integer discriminant and \(\mu\le1\), this proves (7).

For (8) the row changes on disjoint groups multiply the determinant by the reciprocal of the product of their Vandermonde determinants.
The coefficient at \((1-\xi_l t)^{-1}\) in the partial fraction expansion is \(1/\prod_{b\ne l}(\xi_l-\xi_b)\) over the first \(i+1\) roots.
The power series coefficient counts at most \(\binom hi\) unit monomials, giving the displayed row norm.
The chord bound cancels the powers of \(d\) since \(\sum_{i<k}i=\binom k2\).
For \(i\ge k/2\), the factorial contains at least \(\lfloor k/4\rfloor\) factors of size at least \(k/4\).
Their product absorbs \((2\pi)^{\binom k2}\) with a saving \(\exp(-c k^2\log(2+k))\) for all sufficiently large \(k\).
Squaring and taking logarithms charges those groups to \(\Delta\), while the smaller groups cost \(O(d)\) by disjointness.

On the stated sequences, \(r=o(\sqrt{dH})\) and (6) force \(q\gg\sqrt{dH}\), in particular for Salem inputs with \(r=1\).
The \(q/2\) transitions in one direction have distinct endpoints of each sign.
For the intervals with \(k_j>d^{1/8}\), (8) gives \(\sum k_j^2\ll(d+\Delta)/\log d\ll d\).
Cauchy–Schwarz on at most \(R\) intervals and the possible extra pole at \(-1\) give (9) in every half-open partition.
By (7), \(H d^{1/8}/\sqrt{dH}\ll d^{-1/8}(\log d)^{1/4}\to0\).
Thus for \(R\le H\) the square root term alone must account for order \(\sqrt{dH}\) endpoints, forcing \(R\gg H\), and \(R>H\) already suffices.
If the original mass of either sign outside any \(o(H)\) intervals were at most \(\exp(H/8)\), omitting precisely those poles would contradict this uniform bound.

### Evidence and limits

I found no unresolved source issue at the interfaces used here.
I checked the recorded Den09 v1 circle formula and the ordinary supremum and positive-measure hypotheses in Bownik and Speegle, Theorem 2.1, p. 556.
I used those source records at statement and applicability scope without reexamining the original literature proofs.
The mathematical texts of C147 v211 and C961 v6, v8 and v9 before assessment match the versions covered by R1527, R2489 and R2490 after normalizing line endings.
I used the prior independent coverage of the first moment and omission estimates, checked the smoothing steps against R1297 and verified the seed identity directly.
The review covers the intermediate claim and its direct uses, without a new audit of all earlier proofs, formal verification or a Task completion finding.
It gives no cost bound for the possible exceptional choice and no uniform positive lower bound for Mahler measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v10 question](../../claims/Yin_C_G0961_v10.md#origin) | Comparison to the previous two-seed obstruction and the extent of the improvement. |
| [Finding](#finding) | [v10 distance](../../claims/Yin_C_G0961_v10.md#distance) | (1)–(2), Laurent inputs, repeated factors, term and coefficient bounds, free positions and shifts. |
| [Finding](#finding) | [v10 central coefficients](../../claims/Yin_C_G0961_v10.md#central) | All integers in (3)–(4), the real part, disjoint exceptional sets and the two costs. |
| [Finding](#finding) | [v10 signs](../../claims/Yin_C_G0961_v10.md#signs) | (5)–(6), actual poles, all omissions, pairings and deletions, both size cases and standard choices. |
| [Finding](#finding) | [v10 crowding](../../claims/Yin_C_G0961_v10.md#crowding) | (7)–(8), smoothing, grouped row changes, determinant factors and small groups. |
| [Finding](#finding) | [v10 distribution](../../claims/Yin_C_G0961_v10.md#spread) | (9), endpoints of either sign, all partitions and original mass outside any allowed collection. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized total logarithm, integrability, monomial shifts and boundary zeros. |
| [Finding](#finding) | [BS13](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 for measurable sublevel sets on the unit interval with arbitrary distinct imaginary exponents. |
| [Finding](#finding) | [First moment](../../claims/Yin_C_G0147_v211.md#statement) | Center zero, unit denominator, small positive total measure and cyclotomic corrections. |
| [Finding](#finding) | [Single polynomial](../../claims/Yin_C_G0147_v211.md#conclusion) | Normalization and uniformity for a single polynomial. |
| [Finding](#finding) | [Standard seeds](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | (9)–(10) for both choices and the coefficient comparison extended in v10. |
| [Finding](#finding) | [Disjoint arcs](../../claims/Yin_C_G0961_v6.md#statement) | Half-open arcs, multiplicities and the list-size upper bound. |
| [Finding](#finding) | [Paired list](../../claims/Yin_C_G0961_v8.md#list) | Actual poles, angular residues, omission order, gap points and cyclic pairings. |
| [Finding](#finding) | [Standard parameters](../../claims/Yin_C_G0961_v8.md#arithmetic) | The two standard Taylor prefixes and the mass and count conventions used by v9. |
| [Finding](#finding) | [Omission estimate](../../claims/Yin_C_G0961_v9.md#result) | The coefficient of the logarithmic average, the mass bound and all length and deletion hypotheses. |
| [Finding](#finding) | [Positive factor](../../claims/Yin_C_G0961_v9.md#mask) | The single charge for the average and the weighted local bound underlying the estimate. |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0961_v9.md#assembly) | The shorter degree budget and retention of the original Taylor prefix. |
| [Finding](#finding) | [Previous conclusion](../../claims/Yin_C_G0961_v9.md#consequence) | Comparison of both standard seeds, omission budgets and sign counts. |
| [Finding](#finding) | [Smoothed logarithm](../../claims/Yin_C_G0147_v45.md#energy) | Original squarefree core, discriminant deficit and Fourier energy at the first power. |
| [Finding](#finding) | [Smoothing error](../../claims/Yin_C_G0147_v45.md#transport) | Haar error at the first power only. |
| [Finding](#finding) | [R1527](Yin_R_G1527_v1.md#finding) | Independent coverage of the first moment for the checked working variant. |
| [Finding](#finding) | [R2489](Yin_R_G2489_v1.md#finding) | Independent coverage of the v6 occupancy convention. |
| [Finding](#finding) | [R2490](Yin_R_G2490_v1.md#finding) | Independent coverage of the v8 list and v9 average and arithmetic comparison. |
| [Finding](#finding) | [R1297](Yin_R_G1297_v1.md#finding) | Independent coverage of the reflected energy and Haar error. |
| [Finding](#finding) | [R562](Yin_R_G0562_v1.md#current-varying-seed-encoding-finding) | Self-review scope for the original two choices only. |
