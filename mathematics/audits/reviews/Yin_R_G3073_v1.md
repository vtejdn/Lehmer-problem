---
author: Yin
---

# Independent review of the lower bound on disjoint annuli

## Finding

I find the proof of (4) complete, including the factor $e$ and the uniformity in all arrays satisfying (3).
I also find (17) proved for every real list satisfying the hypotheses of (16) and the common equation and repetition assumptions.
Lines 70–73 of the statement omit a qualification needed for the uniform gap.
The argument proves a positive gap depending only on $C_0$ at $e\le p^2$ for integer lists, as specified in the final section.
For general admissible real lists the proved lower bound still contains $\sum c_s^2/\sum |c_s|$.
I leave the unqualified assertion for those lists unresolved.

Sheng Yin is the human author of this record.
At 2026-12-31T07:51 UTC I reviewed the entire working [candidate](../../claims/Yin_C_G1013_v2.md#statement) with SHA-256 `7E01375A256A16B998AF30F5031850723E1367860098A2B3216F36FB5D9EA640`.
I was a separate agent in a fresh isolated context with no role in developing the proof.
The delegation supplied project context including earlier adoption metadata.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories excluded, then checked the source inspection scope.
I used no earlier review verdict or author defense to establish a step.
This review covers the local implication and its specialization only.

### The equation and the count

For $\sigma=b/m$ in lowest terms the rows $(-b,m)$ and $(r,s)$ have determinant $-1$ since $mr+bs=1$.
Thus the transformation is bijective on the complex torus, preserves Haar probability on the unit torus and preserves integral Laurent coefficients in the inverse substitution.
Clearing monomials leaves $m(P)$ unchanged.
Write $q_0,q_D$ for the two nonzero extreme coefficient polynomials after removing the common power of the second variable.
Outside their finite sets of exceptional phases, both the slice and its reversal have nonzero center value.
The two root sums give the exact identity

$$
\int_0^{2\pi}\sum_{Q(e^{i\phi},z)=0}|\log |z||\,d\phi
=2\pi\bigl(2m(P)-m(q_0)-m(q_D)\bigr).
$$

Reciprocal roots supply the negative part of the logarithm with the same multiplicities.
Each coefficient measure is nonnegative by the one-variable formula for integer polynomials.
This also covers $D=0$, repeated factors, vertical components and nonprimitive equations.
No degree or coefficient restriction enters (5).

On a strip with $F_a$ bounded away from zero, a regular radial crossing gives a local graph over the angle by strict radial monotonicity and the two opposite boundary signs.
For $L_0=\log|Z|$ and a local phase $\psi$, the coordinate $-y/p+i\theta$ gives $\psi_\theta=-p(L_0)_y$ and $\psi_y=(L_0)_\theta/p$.
Along the graph $y'=-(L_0)_\theta/(L_0)_y$, so the two terms in the phase derivative have the same weak sign.
At the crossing $(L_0)_y=mF_a(R_a)_y$ and $\log|W|=F_a/m$.
Consequently $|\log|W||\,|d\psi/d\theta|\ge pF_a^2|(R_a)_y|$ with exact cancellation of $m$.

A countable cover by short graphs suffices because the parameter cylinder has a countable base.
The angle and the short phase are both coordinates on each graph, so subtracting earlier graphs gives Borel pieces with Borel projections in either coordinate.
Using one period counts each source point once.
The nonzero phase derivative permits substitution on each piece and makes the finitely many exceptional phases negligible.
At a remaining phase each distinct root gives at most $e$ points across all copies by invertibility, and its root multiplicity is at least one.
A constant first chart coordinate yields no regular crossing.
Summing nonnegative contributions therefore costs exactly the single repetition allowance in (7).

### Real levels and clipping

Every finite selection of interior regular crossings persists in disjoint neighborhoods with continuous weights as both level and angle vary.
Taking the supremum over finite selections proves joint lower semicontinuity of the sum, including at infinite values.
Compact exhaustion of its open strict subgraph at positive heights gives lower semicontinuity after angular integration.
Thus $L(\sigma)\le\liminf_i L(\sigma_i)$ along rational approximants, which gives the required upper bound also at irrational levels.

At fixed angle, substitution on the countably many monotonicity intervals with nonzero radial derivative contributes a second factor $|(R_a)_y|$.
The complement has zero squared derivative and the interval of levels has length $2M$, giving (8).
On a compact radial interval the analytic endpoint equations have finitely many zeros unless the ratio is constant.
Hence clipping is continuous and piecewise differentiable there, including the constant case.
With the angular and label normalization of the candidate, radial Cauchy–Schwarz and $|F_a|\ge\delta y/2$ give

$$
\|T_M(R(y))-T_M(R(z))\|^2
\le \frac{16 M e\,m(P)}{\delta^2 p^2}|1/y-1/z|.
$$

### Uniformity and both tails

The expansion (1) is locally absolutely convergent by geometric summation.
For fixed $\ell$ each label contributes two progressions with denominator $1-e^{-\ell y}$.
On $y\ge1$ this gives the logarithmic cutoff bound, and for $v$ both initial exponents are at least $\delta p$.
The resulting exponential decay yields one $Y_0$ depending only on $\delta,C$ with both claimed bounds on $|F_a|$.

For fixed $\ell$ the frequencies $d\ell$ are distinct and $a\mapsto d/a$ permutes the labels unless $p\mid d$, when the entry vanishes.
The squared complex norm is at most $\|x\|_2^2/(p\ell^2(e^{2\ell y/p}-1))\le\|x\|_2^2/(2y\ell^3)$.
Taking real parts and summing norms over $\ell$ proves both mean square estimates in (9) even when different blocks share frequencies.
Restriction to $\mathcal A$ keeps the divisor $p$ in the squared norm.

Write $W=\|w\|_2>0$ as in (10).
For fixed $K$, the approximating quotient lies in the clipping interval with $M=C_1H\log(2K)$.
Distance to the interval costs at most the omitted series norm divided by the lower bound for $|F_a|$, hence $O_{\delta,C}(W/\sqrt K)$.
The clipped difference is $o(W)$ at each fixed pair of radii by (10).
Taking the sequence upper limit after division by $W$ and then sending $K$ to infinity proves (11) even for unbounded $H/W$.

For (13) the coefficient at a combined divisor $h$ is $h^{-1}\sum_{\ell\mid h}\mu(\ell)$.
Only $h=1$ survives.
For $v$ the support condition kills all $D_{a,j}$ with $j<\delta p$, so up to $n$ only inverse divisors $\ell\le1/\delta$ contribute.
Restriction to multiples is a contraction on these coefficient arrays.
Since $j/a$ runs through $G$, the norm of the first $n$ coefficients is at least $\delta/\sum_{\ell\le1/\delta}\ell^{-1}$ for every selected label.
Cosine orthogonality contributes the factor $1/2$ in the squared norm, the weights are at least $e^{-y/2}$ and $|F_a|\le2Cy$.
These give (14) separately for each label.

At fixed $y=Y_0+1$ and sufficiently large fixed $z$ the angular norm of the difference of the two $U_a(v)/F_a$ terms is at least half the lower bound in (14) for every label.
Multiplying by the angle-independent $\lambda_a=b_a/A_a$ and using (11), (12) and (9) gives $\|\lambda\|\ll_{\delta,C}W$.
Thus the error at $z$ divided by $W$ is $O_{\delta,C}(z^{-3/2}+e^{-\delta z}/z)$.
Taking the sequence limit superior first and then $z\to\infty$ recovers $R(y)-\lambda=o(W)$ in norm.
The upper bound on $|F_a(y)|$ and the same lower Fourier weights give (15).

For fixed $K>1/\delta$ the first $K$ inverse divisors cost $o(W)$ by (15).
In the tail only $w$ contributes.
For $h\le n$ every $h/r$ with $r\mid h$ is invertible modulo $p$, so the full label norm of $D_{a,h}(w)$ is at most $W\sigma_{-1}(h)$.
Counting simultaneous multiples gives $\sum_{h\le X}\sigma_{-1}(h)^2\le X(\sum_{r\ge1}r^{-3/2})^2$ since $\operatorname{lcm}(r,s)\ge\sqrt{rs}$.
Each discarded divisor therefore costs $O(W\sqrt{n/(p\ell^3)})$, including its inverse coefficient.
The second tail is $O(W/\sqrt K)$ uniformly.
Taking the limits in that order forces $p^{-1}\sum_{a\in\mathcal A}\|w-\lambda_a v\|_2^2=o(W^2)$ since $j/a$ visits every label once.
By (3) each squared distance is at least $\delta^2 W^2$ and the label mass is at least $\delta$.
This contradicts (10) even with repeated primes and arbitrary variation in the arrays, slopes, equation and repetition bound.

### Product specialization and the scope issue

The action of $k$ on $G$ is a fixed-point-free involution.
Since $1\le u\le n$ and $2u<p$, the positive exponents in the two theta products visit the classes $\pm u$ and $\pm 2u$ respectively, once each.
The logarithmic series converge normally on compact subdisks for these factors.
The fourth inverse power gives $4x_s$ and the numerator gives $-x_{s/2}$ in (1).
The monomial $t^u$ gives exactly the two slopes in the candidate.

For $r=1,2$ the permutation property gives $3\|x\|_r\le\|Jx\|_r\le5\|x\|_r$.
Disjoint support before applying $J$ gives separation by at least $3\|w\|_2/5$.
Also $\|v\|_1\le10$, $\|v\|_2\ge3\sqrt2$ and $|b_a|\le\|x\|_1/2$.
The four possible support labels remove at most $4\delta p+4$ copies.
Choosing signs of the least representatives shows that a small slope forces $d((k-1)a)$ or $d((k+1)a)$ below $\delta p$.
These two permutations remove at most $2\delta p+2$ further copies.
For $\delta=1/100$ at least $\delta p$ remain for large $p$.
Restricting to those disks with a fixed $C>C_0+10$ preserves the equation and the bound on repetitions.
With $H=5\|x\|_1$, the two copies of each absolute exponent in $x$ give (17).

At $e\le p^2$ the factor $\sum c_s^2/\sum |c_s|$ is at least one for nonzero integer lists.
The maximum bound gives $\sum |c_s|=O(p^2)$, so $\sum c_s^2\gg p^3$ implies $m(P)\gg p$ under the same repetition bound.
For real entries the factor is homogeneous of degree one under positive scaling.
By (2) the angular mean of $\log|g|$ is $p b_a\log|t|$.
Its derivative in $\log|t|$ equals the mean angular derivative of the phase by the Cauchy–Riemann equations, so single-valuedness requires the winding numbers $p b_a$ to be integers.
The proof gives no uniform positive lower bound for the factor from the admissibility conditions and no separate estimate yielding the unscaled gap for all real lists.
Scaling alone need not preserve admissibility, so this observation supplies no counterexample to that stronger assertion.
The integer qualification in the final section is essential to the deduction given in the text.

### Source scope

I accept the stated external inputs at the scope of the cited local source inspections.
Den09 supplies normalized Haar measure and integrability of the logarithm of a nonzero Laurent polynomial.
The one-variable sum follows from the centered Hay59 formula after removing zero roots, with integrable boundary zeros contributing zero correction.
Tao11, Theorem 1.7.15 applies to the nonnegative Borel functions on the finite slices and to both parts of each integrable signed logarithm.
This avoids reliance on the duplicated order in the preliminary display of Theorem 1.7.21.
I found the source evidence adequate for these uses and did not independently audit the original source proofs.
The cited passages of C1012 v4 provide a comparison for the phase calculation and choice of projections.
The local proof establishes the required graph estimate directly.
It assumes a common integral equation and a repetition bound and uses no modular curve theorem.
The argument gives no association of such data to arbitrary small-measure polynomials and this review gives no Task verdict.

<a id="integer-lists"></a>
### Scope of the uniform gap for integer exponents

At 2026-12-31T07:54 UTC I independently rechecked the [revised statement](../../claims/Yin_C_G1013_v2.md#statement) in the working file with SHA-256 `609D6861B932FF967CF25A7C96F86A559F8D3605811D3EA9CE8FCA3C58D8106D`.
I took no part in the revision.
Reversing only the three sentences in lines 71–73 in memory recovered the exact SHA-256 of the [originally reviewed file](#finding), and all four cited input files retained their original hashes.
The [product estimate](../../claims/Yin_C_G1013_v2.md#products) retains $\sum c_s^2/\sum |c_s|$ for every admissible nonzero real list with $c_1=0$, including lists depending on $p$.
For integer entries $c_s^2\ge |c_s|$ term by term, so the quotient is at least one and (17) gives $m(P)\gg_{C_0}1$ when $e\le p^2$, exactly as in the [final section](../../claims/Yin_C_G1013_v2.md#limits).
This resolves my scope objection.
My original independent review of the unchanged argument and inputs together with this recheck covers the entire revised candidate under the stated hypotheses.

<a id="display-layout"></a>
### Layout of the integral in (5)

At 2026-12-31T08:00 UTC I verified that the bytes of C1013 v2 preceding the LF immediately before `## Assessment history` have SHA-256 `EB5F659A7D1C72CF82D307E19B48B7212827F9D1E0B9E98C869897B062E7CA88`.
Restoring only the line break and indentation before the sum in (5) in memory recovered SHA-256 `609D6861B932FF967CF25A7C96F86A559F8D3605811D3EA9CE8FCA3C58D8106D`.
The joined line preserves the explicit TeX space, the mathematical meaning of (5) and the scope of the existing review.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1013_v2.md#origin) | I distinguished the proposed application from the assumed integral equation and local hypotheses. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1013_v2.md#statement) | I checked (1) through (4) and identified the missing qualification on the unscaled product gap. |
| [Finding](#finding) | [Monomial chart](../../claims/Yin_C_G1013_v2.md#chart) | I checked both extreme coefficients, graph substitution, exceptional phases and the single factor of repetition in (5) through (7). |
| [Finding](#finding) | [Clipping](../../claims/Yin_C_G1013_v2.md#clip) | I checked real levels, radial substitution and the clipped derivative in (8). |
| [Finding](#finding) | [Series](../../claims/Yin_C_G1013_v2.md#series) | I checked (9), the first tail and the common lower bound for the denominator. |
| [Finding](#finding) | [Slopes](../../claims/Yin_C_G1013_v2.md#slope) | I checked (10) through (12) with variable clipping height and fixed radii. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G1013_v2.md#invert) | I checked (13) through (15), the mean square slope bound, the inverse tail and the contradiction. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1013_v2.md#products) | I checked the conditional real-list specialization from (16) to (17), including support counts and norm separation. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1013_v2.md#limits) | I checked the integer gap and the linear growth consequence under their respective hypotheses. |
| [Finding](#finding) | [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar normalization and logarithmic integrability in the preprint, Section 1, pages 1–2, through the cited inspection. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction of the root sum with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 centered formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the audited formula (1.2) in Part I, Section 1.2, pages 3–4, for the two slice polynomials and their boundary zeros. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | I checked the two orders from preliminary Theorem 1.7.15, pages 200–201, for the slices and crossing sums. |
| [Finding](#finding) | [Projection comparison](../../claims/Yin_C_G1012_v4.md#angle) | I checked the role of unimodular projections as motivation only. |
| [Finding](#finding) | [Phase comparison](../../claims/Yin_C_G1012_v4.md#arcs) | I compared the local phase derivative and checked that the present proof uses its own graph count. |
