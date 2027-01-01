---
author: Yin
---

# Independent review of coefficient extraction along growing arithmetic progressions

## Finding

I found no mathematical gap in (1)–(5) of C1025 v10 or in the stated scope of the example.
The factor counting occupied residues gives uniform control when that count stays bounded.
The two examples show that bounded joint height and coefficients of modulus one alone permit unbounded extracted height as the stride grows.

I performed this review for Sheng Yin at 2027-01-01T11:39 UTC as a separate agent in a fresh context with no role in developing the proof.
I checked the entire working file [C1025 v10](../../claims/Yin_C_G1025_v10.md#statement) with SHA-256 `864C75DF7B798136A22678DDA63E863D46A2D799C3DBB17D2D1A2A14C0C9C991`.
This digest covers the candidate bytes alone.
I formed my initial findings from the candidate and the relevant mathematical arguments in C904 v284, C1025 v6 and C147 v199 and v203 before consulting their decisions, earlier findings or source audits.
I received no proof-development discussion or author defense.
This finding concerns the intermediate claim and makes no Task assessment.

### Extraction and normalization

In C904 v284 (1), integrality bounds each finite coefficient maximum above by one and the constant member attains one.
With both embeddings of every complex pair counted separately, the infinite part divided by the field degree gives exactly the stated mean of $\log^+$.
For a zero member paired with one the formula extends directly with value zero.

Fix an embedding and a point on the circle.
Averaging over the $p$ rotations kills each cross term since two distinct residue indices differ by a nonzero integer of modulus less than $p$.
Thus $B$ is the sum of the squared section moduli at $z^p$.
Only the $R$ occupied classes can contribute to any rotated sum, so $B_\xi\le RB$ by the squared norm inequality.
For $B>0$ the chord of $\log(1+x)$ on $[0,RB]$ yields the lower bound $\log(1+RB)/R$ for the mean logarithm.
Each section satisfies $2\log^+|G_r^\sigma(z^p)|\le\log(1+RB)$, and $\log(1+x^2)\le\log 2+2\log^+x$ for $x\ge0$.
The case $B=0$ gives zero on both sides of the chord estimate for $R>0$.
Rotation and the power map preserve probability arclength, so integration gives (1) for each section before taking the maximum.
The zero polynomial gives $R=0$ directly, and $p=1$ gives the original polynomial.

### Blocks and measures

A root of unity would have all its conjugates on the circle, so the chosen weight has infinite order and admits the stated irrational angle with the orientation determined by the weight.
Since $p/\theta$ is irrational and exceeds $2p$, the nearest even integer is unique and $q=2h\ge2p$.
The two adjacent runs of $h$ opposite signs occupy exactly $q$ places.
Their $p$ translates by multiples of $q$ cover $0$ through $pq-1$ once each.
In particular $h\ge2$ makes the coefficient at index one positive and $p\ge2$ excludes that index from the sampled progression.
Changing its sign preserves both endpoint coefficients and every sampled coefficient.

I checked the integral convention in the Den09 unit for arXiv 0905.0604v1, Section 1, pages 1–2, and the deduction there from Hay59, TIFR electronic edition, Part I, Section 1.2, pages 3–4, formula (1.2).
Removing a power of $X$ leaves the boundary integral unchanged and gives a nonzero center value.
Adding the interior corrections $\log(1/|\alpha|)$ to the log modulus of that value cancels the interior root terms with multiplicity.
Boundary zeros have integrable logarithms and zero correction.
This gives the total natural logarithmic measure including $\log|a|$ for leading coefficient $a$.
The centered formula and boundary argument avoid the defective general display identified in the Hay59 unit.

Each binomial in the quotient for $F_p$ has measure zero, and the equality of logarithms off finitely many points suffices for integration.
The numerator bound eight and denominator bound four make the logarithmic majorant nonnegative, giving $T(F_p,1)\le3\log 2$.
The change by $-2X$ costs at most $\log 3$ since $|F_p|+2\le3\max(1,|F_p|)$ on the circle.
The modified polynomial takes values $1$ and $-2$ at zero and one.
Its interior real root and unit product of root moduli force an exterior root, proving strict positivity in (2).

### Lengths, jumps and weights

The last available sample has index $p(q-1)$ because $\lfloor(pq-1)/p\rfloor=q-1$.
Thus $q$ counts samples starting at zero, and the degree of the extracted polynomial is $q-1$.
Reduction of $pj$ modulo $q$ gives $s(jp/q)$, with the left endpoints of the two halves assigned signs $+1$ and $-1$ respectively.
This includes repeated visits when the stride and block length share a divisor.

Rounding gives $|q\theta-p|\le\theta$, so $a_p\to\theta$ and $0<|\delta_p|\le\theta/q$.
The sign in $\delta_p$ gives $e(j\delta_p)e(\varepsilon ja_p)=\beta^j$.
For either choice of $\eta_p$ in (6) and each fixed nonzero integer $k$, the geometric denominator tends to a nonzero number by irrationality.
The resulting bound tends to zero for every diverging length in (4), even when $M_p/q\to0$.
For a trigonometric polynomial only its constant mode survives up to an error tending to zero.
Uniform approximation with error $u$ changes the difference in (7) by at most $2u$.
I checked the qualitative Fejér input in the Tao10 unit for the proof of Proposition 9.
The kernel has mass one and its mass outside any fixed neighborhood of zero tends to zero by the displayed sine formula.
This suffices by uniform continuity and avoids the disputed Lipschitz rate.
I used the three cited source units at their recorded editions and passages without independently auditing the original publications.

For fixed $\rho<1/8$ with $\rho>0$, the interpolation across zero wraps around the circle and the two interpolations stay in the closed unit disk.
The majorant $b_\rho$ covers the jumps themselves and has support of length at most $8\rho$.
Applying (7) unweighted to this fixed majorant bounds the empirical change by $16\rho+o(1)$ even for the weighted sum.
The integral term changes by at most $16\rho$ since the mean weight has modulus at most one.
The resulting error has limit superior at most $32\rho$, which tends to zero as $\rho$ decreases to zero.

The first half integral of $e(\varepsilon x)$ is $\varepsilon i/\pi$ and the second is its negative.
The remaining mean weight has modulus $|\sin(\pi M\delta_p)|/(M|\sin(\pi\delta_p)|)$.
The chord lower bound in the numerator and the linear upper bound in the denominator give $2/\pi$ as a lower bound since $0<M|\delta_p|\le\theta<1/2$.
The product of these bounds gives $\liminf_{p\to\infty}|A_p(M_p)|\ge4/\pi^2$ for either orientation.
For arbitrary diverging $M$, the length $L=\min(M,q)$ diverges and $|A_p(L)|$ is eventually bounded away from zero and at most one.
The exact factor $L/M=\min(1,q/M)$ in the padded average therefore proves both directions of (5), including oscillating length ratios.
The rational coefficients and fixed complex weight give the same value at every embedding, so under (4) the probability that the modulus exceeds any fixed positive threshold below $4/\pi^2$ is eventually one on every nonempty selection.

### Sparse presentation and divergence

I checked the one-variable argument of C904 v284 (2) for the integral pair $(G_p,1)$ over $\mathbb Q$ under a common bound $H$ along a hypothetical subsequence.
The boundary log maximum is continuous here, and its Poisson extension majorizes both polynomial log moduli.
Division by the associated zero-free analytic function gives two series of modulus at most one in the disk, hence combined squared coefficient mass at most two by integration on circles of increasing radius.
In C147 v203 the doubled box is covered by at most $2^\ell$ translates for $\ell$ generators, so one of the $J$ successive growth ratios is at most $3/2$.
Each failure adds mass greater than $\epsilon$ disjoint from the previous box because $S+B_b\subseteq T_0$ before translation.
The enlarged box contains every captured set, so at most $\lceil2/\epsilon\rceil$ enlargements occur and the size of $S$ is bounded in terms of $H$ alone.

Write $n$ for the rank of the shifted columns and $T$ for the joint height.
On the first independent rows division acts by a triangular matrix with diagonal $e^{-T}$, since each earlier row lies in the span of earlier selected rows.
Thus every maximal minor on these rows is multiplied by $e^{-nT}$ and the transformed column norms are at most one.
The product of these norms bounds the modulus of each transformed minor by one.
Under full rank $n=2|S|$, at least $n/4$ selected rows have squared norm at most $\epsilon$ and all have squared norm at most two.
The log modulus of the determinant after division is at most $(n/8)\log\epsilon+(n/2)\log 2<-nH$ for $\epsilon=e^{-16(H+2)}$.
A nonzero original integer determinant gives the contradictory lower bound $-nT\ge-nH$.
The signed minors of a basis and one extra column consequently give a relation with bounded term count and coefficient moduli at most $e^{nH}$.
Both sides must occur because each single family of shifts is independent.
This verifies precisely the rational presentation used here.

In $G_pV_p=U_p$ the constant coefficient of $G_p$ is one, so the orders agree and a common shift makes both orders zero.
Joint primitive normalization leaves all finite maxima one and turns the projective bound into a fixed finite set of integer coefficients.
On a diagonal subsequence each fixed coefficient stabilizes.
Any excess of nonzero entries in a limiting list would already occur at finitely many indices of the approximants, so both limits are polynomials with $U(0)=V(0)\ne0$.
For every fixed $j>0$, $j\theta$ misses both jumps modulo one and $j<q$ eventually.
At $j=0$ the sign stays positive.
Each product coefficient involves only finitely many terms, giving the asserted formal identity.

As in C1025 v6, the nonzero constant coefficient of $V$ determines each sufficiently late sign from the preceding $\deg V$ signs.
A constant denominator would give a zero tail, and otherwise a repeated finite list forces an eventual period $b$.
Grouping the tail modulo $b$ bounds the weighted sums independently of length because $\beta^b\ne1$.
Every fixed initial segment eventually agrees with the sampled signs, so the longest matching lengths through $q$ diverge along this same subsequence.
Their means would tend to zero in contradiction with (4).
Since the heights are nonnegative, exclusion of every bounded subsequence proves divergence in (3).

After forming my findings, I checked the relevant proved decisions and compared the mathematical bodies through the last prose newline using LF.
C904 v284 matches R2221 and C1025 v6 matches R3283 and R3285.
The two C147 bodies match the later digests in R2221.
I checked the denominator and translate arguments directly in view of the earlier digest differences recorded there.

### Limits

For a fixed stride one has $R\le p$.
The constructed polynomials occupy every residue and depend on both stride and frequency.
Only unit modulus and infinite order enter the rotation argument.
For degree $d$ and coefficient bound $C$ at the chosen embedding, at most $\lfloor d/p\rfloor+1$ sampled terms can contribute, giving the stated upper bound after division by $M$.
This explains the need to specify length when testing cancellation.
The construction imposes no prescribed S91 remainder.
Strict positivity for the modification leaves convergence of its measures to zero and the existence of shrinking records among its factors unproved.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v10 motivation](../../claims/Yin_C_G1025_v10.md#origin) | I checked the extraction question and how the block example tests a prescribed frequency. |
| [Finding](#finding) | [C1025 v10 statement](../../claims/Yin_C_G1025_v10.md#statement) | I checked all hypotheses and conclusions (1)–(5), including the embedding and length quantifiers. |
| [Finding](#finding) | [Occupied classes](../../claims/Yin_C_G1025_v10.md#residues) | I checked rotation orthogonality, the chord estimate, invariance and both zero cases. |
| [Finding](#finding) | [Sign blocks](../../claims/Yin_C_G1025_v10.md#blocks) | I checked block endpoints, the sign change, total measures and both height estimates. |
| [Finding](#finding) | [Two half circles](../../claims/Yin_C_G1025_v10.md#rotation) | I checked the sampled degree, phase error, fixed modes and both discontinuities in (6)–(7). |
| [Finding](#finding) | [Prefixes and padding](../../claims/Yin_C_G1025_v10.md#prefix) | I checked the signed integral, sine bounds, exact padding equivalence and probability assertion. |
| [Finding](#finding) | [Sampled height](../../claims/Yin_C_G1025_v10.md#height) | I checked the rational presentation, stabilization, recurrence and contradiction on matching prefixes. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1025_v10.md#limits) | I checked the fixed stride and coefficient bounds and the limits of the example for the prescribed remainder and positive measures. |
| [Finding](#finding) | [C904 v284 statement](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height in (1) and the term count and projective height in (2) for the rational pair. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds for the integral pair. |
| [Finding](#finding) | [C904 v284 translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the row count, determinant contradiction and signed relation in one variable. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic denominator and energy bound for a polynomial paired with one. |
| [Finding](#finding) | [C147 v203 translates](../../claims/Yin_C_G0147_v203.md#shifts) | I checked the box cover, disjoint mass increments, termination and uniform size in (2). |
| [Finding](#finding) | [C1025 v6 periodicity](../../claims/Yin_C_G1025_v6.md#periodicity) | I checked the primitive normalization and finite recurrence argument used with the sampled polynomial. |
| [Finding](#finding) | [Den09 U001 integral](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the probability measure and natural logarithm in Section 1 of the preprint. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction including the leading coefficient and removal of roots at zero. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | I checked qualitative approximation on the fixed circle and the scope of the rate objection. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#finding) | I compared the C904 v284 and C147 body digests and checked the coverage of the denominator, minors and translates. |
| [Finding](#finding) | [R3283 v1](Yin_R_G3283_v1.md#finding) | I compared the C1025 v6 digest and checked coverage of primitive normalization and stabilization. |
| [Finding](#finding) | [R3285 v1](Yin_R_G3285_v1.md#finding) | I compared the C1025 v6 digest and checked coverage of the coefficientwise product limit. |
