---
author: Yin
---

# Volume, segment length and finite signing for Mahler measure

## Finding

At 2026-12-26T03:47 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G0936_v1.md#statement) or any of the five argument sections of `Yin_C_G0936_v1`.
This finding covers the entire working candidate with SHA-256 `CD1DA5A13B58A3296B5DC254829C57B1D2A8BC35E203963F688100DEDFF296F2`.
Both volume bounds, the covering asymptotic, the sharp segment inequality, the column lower bound and the stated limitation of the signing estimate hold under their respective hypotheses.
This is an intermediate proof review.
It gives no decision on the unrestricted Lehmer problem.

Sheng Yin is the human record author.
I was the independent reviewing agent in a fresh context and took no part in developing the proof.
I received the fixed candidate, the review assignment and the original objective without development dialogue, author defenses or prior verdicts on the candidate.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs.
The source statement excerpts included some of the units' own inspection and acceptance language.
I then checked the selected decisions and earlier review findings for the cited local results and the scope and limitations of the source evidence.
I relied on the local units' primary-source inspections at the passages identified below and did not independently audit the original external proofs.

### Normalization and the choice of nodes

For a nonzero root \(\alpha\), the centered Jensen formula at radius one applied to \(z-\alpha\) adds \(\log^+(1/|\alpha|)\) to \(\log|\alpha|\).
A circle zero has integrable logarithm and a zero root gives unit boundary modulus.
Thus the total includes the leading coefficient and all multiplicities, with no division by degree.
The maximum defining \(h\) has integrable logarithm even for common zeros or \(B=0\), by the lower bound \(\log|P|\) and a finite upper bound.
The nonnegative logarithmic excess over \(\log|P|\), set to zero on the fixed finite zero set, is jointly Borel, so \(E_H\) is measurable.

For each nonzero maximal minor with decreasing indices \(m_i\), the rows with index at least \(m_i\) have rank at least \(i\).
The descending selection spans exactly that space at that stage, so \(n_i\ge m_i\) for every \(i\).
Equality of sums forces the same set, excluding cancellation at the highest power of \(t\).
The retained integer minor has absolute value at least one.
The \(r!\) distinct exponent vectors in its alternant give squared norm \(r!\) under product Haar probability.
Consequently one choice of nodes gives a leading coefficient of modulus at least \(\sqrt{r!}\), and the root formula bounds the logarithmic mean from below even if the determinant vanishes at zero.
This works for \(r=1\) as well.
Using \(Q_j\) gives \(\gamma=0\) in (4).
Using the independent integer \(T_j\) first, then multiplying the rows by \(P(tz_i)\), adds exactly \(r\mu\) to the mean and gives \(\gamma=\mu\).
Each choice precedes the choice of \(b\).

### Integrals and covering

For fixed \(b\), the logarithm of \(W\) is integrable off a common null set by the polynomial and maximum estimates above.
Each rotated node has Haar law, so averaging the sum of the logarithms needs no independence between nodes.
Exponentiation and Jensen give (5) with exponent \(r(\gamma+(p-1)\mu-pH)\), also when the integral of \(W\) is infinite.

For a fixed admissible rotation, the \(2^r\) real row choices in the determinant expansion have coefficients of unit modulus.
One choice therefore has absolute determinant at least \(2^{-r}|D(t)|\).
The real affine map to \(y\) has invertible linear part \(\operatorname{diag}(a_i^{-1})L_t\), regardless of the complex shift \(R\).
Each weight is at most \(a_i^{-1}\max(1,|y_i|)^{-p}\), so all the \(a_i\) cancel against the inverse Jacobian.
The real integral per coordinate is \(2p/(p-1)\) for every \(p>1\), giving (6) including the factor \(2^r\).
Tonelli applies to the original nonnegative Borel weight on the two \(\sigma\)-finite spaces, without any measurable selection of rows.
Integrating (5) over \(E_H\), using (6) on the full coefficient space and dividing by the positive lower bound in (5) gives the exponent \(pH-(p-1)\mu-\gamma\) per coordinate.
Thus the ratio of the right side of (2) to that of (1) is \(e^{-r\mu}\).
The improvement for \(\mu>0\) reverses when \(\mu<0\), a case compatible with both integrality assumptions as \(P=1/2,\ T_j=2z^{j-1}\) shows.

The half-open cubes partition \(\mathbb R^r\), and translating their intersections with \(E_H\) back to one cube can only decrease the measure of their union.
At \(p=2\) the logarithm of the resulting probability bound is at most
\[
 r(\log 8+2H-\mu)-\tfrac12(r\log r-r+1),
\]
uniformly in all remaining data.
For the monomials, any covering height must give volume at least one.
The lower bound passes to the infimum without assuming attainment.
With \(p=1+1/\log r\), division by \(p\log r\) in the lower estimate gives limit inferior at least \(1/2\), since the cost \(\log(4(1+\log r))\) is \(o(\log r)\).
Nearest-integer rounding gives squared coefficient norm at most \(r/4\).
Orthogonality and concavity of the logarithm give the upper bound \(\tfrac12\log(1+r/4)\), hence the matching limit superior.
A prescribed translate can still meet the set, as the zero vector does for these monomials at height zero.
Integral multiples of \(P\) preserve the class of \(R\), and the volume estimate does not decide existence in that class.

### The segment and its sharpness

For \(0<\rho<L\) and \(Q(z)\ne0\), the quadratic in \(w\) has leading coefficient \(\rho Q(z)/2\) and boundary modulus \(|A(z)+s(w)Q(z)|\).
Its root contributions are nonnegative, giving (7) for arbitrary complex \(A(z)\).
If \(g\) is the joint logarithm and \(C\ge0\) a constant upper bound, the inner mean of \(C-g\) is at most \(C-\log(\rho/2)-\log|Q(z)|\) off finitely many \(z\).
This bound is integrable, so Tonelli gives \(C-g\in L^1\) and hence \(g\in L^1\).
The possible identically zero member occurs at a single parameter at most, with at most two circle preimages.
The opposite order of integration now gives \(\log(\rho/2)+m(Q)\le M\).
Only the scalar bound passes to the limit \(\rho\uparrow L\), with no endpoint hypothesis.
For \(A=z^{2n}+1,\ Q=z^n\), the stated recurrence gives \(z^n+z^{-n}\) after trace substitution.
Both roots in \(u=z^n\) have modulus one for \(|s|\le2\), including the double roots at the endpoints.
The lift is monic and \(m(Q)=0\), so \(M=0,\ L=2\) attains (3).

### Alternation and the finite comparison

The distinct nodes and \(\deg q<n\) give \(c=\|v(q)\|_\infty>0\).
For \(|s|<1/c\) the strict inequalities persist and the leading term of \(H\) is unchanged.
The \(n\) disjoint intervals supply all \(n\) roots, exactly one above two, also when \(n=1\).
The lifted \(Q\) has no negative powers and has nonzero integer leading coefficient at degree \(n+\deg q\), so \(m(Q)\ge0\).
The monic quadratic factors for the interior trace roots contribute zero.
The exterior factor contributes \(\operatorname{arcosh}(\xi/2)<\eta\) by its reciprocal roots.
Thus (3) gives \(c\ge e^{m(Q)-\eta}/2\ge e^{-\eta}/2\), and the Euclidean norm dominates \(c\).

For \(N\ge1\) directions the matrix has \(n+1\) real rows and \(N\) columns.
The common maximum \(D>0\) makes every column of the normalized matrix have Euclidean norm at most one.
The strict discrepancy inequality in Guo, Fang and Lu therefore gives error strictly below \(KD\), or \(KD/2\) after halving.
The unperturbed normalized entries have absolute value one, explaining why equality in either sufficient threshold would be allowed.
In fact \(KD/2\ge Ke^{-\eta}/4>1\) once \(\eta<\log(K/4)\), a uniform small-\(\varepsilon\) range since \(K=3\sqrt{2\pi}>4\).
Both sufficient tests then fail.
No positive lower bound on the norm of the signed sum follows for general lists, as two opposite directions with equal signs illustrate.

### Scope of the cited inputs

I accept the centered Hayman formula, Tao's nonnegative product theorem and the finite signing statement at the recorded statement and applicability depth.
The malformed general display in Hayman leaves the centered formula (1.2) supported by the cited passages.
Tao's Theorem 1.7.15 supplies both orders directly, avoiding the repeated order in the preliminary display of 1.7.21.
The normalized Weil-height issue in Den09 does not affect the total measure convention.
The signing theorem enters only the upper estimate for one finite signing.
The column lower bound follows independently from (3).

At a strict decrease of the degree-bounded minimum below \(\log 2\), the leading coefficient has absolute value one.
Removing a zero root or taking a proper factor of positive measure would contradict the strict decrease.
Positive measure excludes torsion.
For such a monic irreducible \(P\), coprimality over \(\mathbb Q\) implies \(B_P\ne0\) and \(P\nmid B_P\).
The cited pair criterion would give bounded integer length of a cyclotomic multiple along the same subsequence, hence bounded support and the fixed-support gap since the measure is unchanged.
The specialization comparison retains the entire nonzero image of the reduced denominator under the stated uniform hypotheses.
The earlier interval average uses the same circle parametrization, with the length specialized here to \(2\rho\).
The earlier rounding result uses translates of the convolution tail \(T=A-1\), whose coefficient at zero vanishes.
These comparisons supply no missing lift or signing and are unnecessary for the new inequalities.
I checked the cited interfaces without re-auditing the complete earlier proofs.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C936 v1 statement](../../claims/Yin_C_G0936_v1.md#statement) | Total measure, joint height, hypotheses and quantifiers of (1)–(3), both covering assertions, equality and the column estimate. |
| [Finding](#finding) | [Choice of nodes](../../claims/Yin_C_G0936_v1.md#rotation) | Unique highest exponent, integer minor, orthogonal characters and the two logarithmic means in (4). |
| [Finding](#finding) | [Real coefficient integral](../../claims/Yin_C_G0936_v1.md#volume) | Measurability, zeros, Jensen, real projections and Jacobian, Tonelli and both constants in (5)–(6). |
| [Finding](#finding) | [All translates](../../claims/Yin_C_G0936_v1.md#covering) | Quotient probability, uniform decay, residue class limitation and both bounds for the monomial infimum. |
| [Finding](#finding) | [Segment average](../../claims/Yin_C_G0936_v1.md#segment) | Quadratic in the phase, integrability in (7), zero polynomial exception, open interval limit and sharp example. |
| [Finding](#finding) | [Alternating signs](../../claims/Yin_C_G0936_v1.md#signs) | Root count, lift and (8), normalization of every finite list, strict signing bound and both sufficient tests. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1, normalized Haar integral, natural logarithm, total root formula and circle zeros. |
| [Finding](#finding) | [Den09 normalization finding](../literature/Den09/Yin_U001.md#height-normalization-finding) | Degree factor in absolute Weil height, excluded from the total measure. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR electronic text, Part I, Section 1.2, pp. 1–4, centered (1.2) with boundary zeros and the center condition. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Preliminary edition, Theorem 1.7.15, pp. 200–201, both orders for nonnegative Borel functions on sigma-finite products. |
| [Finding](#finding) | [GFL26 U001](../literature/GFL26/Yin_U001.md#signing) | First arXiv version, p. 1, Theorem 1.1, strict constant for any finite real matrix with column two-norms at most one. |
| [Finding](#finding) | [DS17 U001](../literature/DS17/Yin_U001.md#ds17-u001) | Theorem 2 on p. 2 of arXiv v2, fixed-support isolation for the nonzero cyclotomic multiple in the introductory comparison. |
| [Finding](#finding) | [G0001 objective](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure objective for context only. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | Strict decreases in (9) and the polynomial hypotheses in the introduction. |
| [Finding](#finding) | [C147 v199 height](../../claims/Yin_C_G0147_v199.md#height) | Integral definition (1) for nonzero integer pairs and the scope of its extension. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | First surviving integer coefficient divided by the common denominator at zero in (3). |
| [Finding](#finding) | [C147 v199 criterion](../../claims/Yin_C_G0147_v199.md#criterion) | One coprime partner per polynomial, uniform bound on the subsequence and the gap via cyclotomic multiples. |
| [Finding](#finding) | [C934 v12 specialization](../../claims/Yin_C_G0934_v12.md#statement) | Uniform finite quadratic minima and bounded support in (3) for the whole surviving denominator image. |
| [Finding](#finding) | [C345 v952 interval](../../claims/Yin_C_G0345_v952.md#interval) | Arcsine average, quadratic scaling and comparison with (7). |
| [Finding](#finding) | [C475 v2 notation](../../claims/Yin_C_G0475_v2.md#statement) | Convolution convention and zero constant coefficient of the tail. |
| [Finding](#finding) | [C475 v2 rounding](../../claims/Yin_C_G0475_v2.md#rounding) | Truncated columns of shifts of the tail in (6), distinct from the evaluation columns in (8). |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selected records argument and scope of its review. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of strict decreases, leading coefficient, zero roots and irreducibility in C933 v35. |
| [Finding](#finding) | [C147 v199 decision](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selected pair definition, separation, equivalence and associated review. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Coverage of the height, first coefficient, irreducible criterion and fixed-support input in C147 v199. |
| [Finding](#finding) | [C934 v12 decision](../../claims/Yin_C_G0934_v12.md#decision-specialized-denominators) | Selected denominator theorem and review of its specialization scope. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Entire nonzero image, surviving factors, support and retained content in C934 v12. |
| [Finding](#finding) | [C345 v952 decision](../../claims/Yin_C_G0345_v952.md#decision-monic-trace-rigidity) | Selection and review of the interval calculation. |
| [Finding](#finding) | [R2109](Yin_R_G2109_v1.md#finding) | Coverage of the arcsine potential and interchange in C345 v952. |
| [Finding](#finding) | [C475 v2 decision](../../claims/Yin_C_G0475_v2.md#decision-tail-rounding-and-orbit-entropy) | Selection of the rounding argument and its review. |
| [Finding](#finding) | [R2111](Yin_R_G2111_v1.md#finding) | Coverage of the finite column normalization and scope of GFL26 in C475 v2. |
