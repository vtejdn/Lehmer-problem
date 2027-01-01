---
author: Yin
---

# Independent review of two prescribed integer blocks in a polynomial multiple

## Finding

I found no mathematical gap in the full statement, proof or examples of [C1025 v3](../../claims/Yin_C_G1025_v3.md#statement) under the stated hypotheses.
The feasibility criterion and (3) hold for every allowed polynomial and prescription.
Squarefreeness and total logarithmic Mahler measure at most one suffice for both estimates in (4), with an absolute constant independent of the width of the free interval.
This finding concerns the intermediate claim only and makes no Task assessment.

I performed this review at 2027-01-01T10:16 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1025_v3.md` with SHA-256 `1FC4EC276946DC9F19C39389F81D29367797F18D39B849B99AAC45F108376F90`.
I formed my initial findings from the candidate and the relevant mathematical arguments and formulas with assessment histories withheld.
I then checked the applicable input decision, review passages and source evidence listed below.
I used no development discussion, author defense or prior verdict to establish the estimates.

### Feasibility and the two ends of the product

Write \(Q=\sum_{i=0}^{n-1}q_iX^i\) with \(n=W-d+1\ge1\) and extend its coefficient list by zero.
If \(P=\sum_{r=0}^d p_rX^r\), the low equation at \(i\) has new term \(p_0q_i\) and all remaining terms involve smaller indices.
The equation at \(W-j\) has new term \(p_d q_{n-1-j}\) and all remaining terms involve larger indices.
Indeed \(X^WF(1/X)=P^*(X)X^{n-1}Q(1/X)\) holds with these nominal degrees even if the actual top coefficients vanish.
The two pivots are units in \(\mathbb Z\), so the truncations in (2) give the same forced integers over either coefficient ring.

Every feasible quotient has \(q_i=U_i\) and \(q_{n-1-j}=V_j\) throughout the prescribed ranges, including zero values forced beyond the list.
Conversely, agreement at common indices and all exterior zeros gives both truncated product identities for any filling of the remaining entries.
This covers \(n=1\) and blocks longer than \(n\).
The identity \(n-a-b=m-d\) gives unrestricted feasibility for \(m\ge d\) and uniqueness when feasible for \(m\le d\), with both conclusions at equality.
A nonempty feasible set meets the closed norm ball of some feasible point in a compact set, since divisibility is a linear subspace condition and the integer lattice is closed.
Monic division of any feasible integer polynomial gives an integer quotient.
The prescribed nonzero integer forces both real minima to be at least one, and invertibility of each truncated division gives \(T\ge1\).

Rounding free quotient entries changes each product coefficient by at most \(\sum_r|p_r|/2\), which gives (3) at a real minimizer.
The zero filling counts each common entry once in \(\|Q_0\|_1\) and twice in \(T\), so \(\|F_0\|_1\le\|P\|_1T\) by convolution.
Its product support in \([a,W-b]\) lies at indices at most \(a+d-1\) or at least \(n-b=W-b+1-d\).
This gives at most \(\min(m,2d)\) additional positions, including when the two ranges intersect or the middle is empty.

### The circle and the logarithmic series

Put \(M=4dJ\) and \(x=\log(2dJ)\) for \(J\ge d\).
The excluded intervals for \(t\) have combined length at most \(2d/M=1/(2J)\), leaving a point in \([-1/J,0]\).
At that point \(|w_i|=\exp(-|\ell_i-t|)\le e^{-1/M}\) and \(\sum_i\log A_i'\le\sum_i\max(0,\ell_i)-dt\le2\).
In particular no root lies on the chosen circle.

For two interior points the disk identity gives \(|1-u\bar v|^2-|u-v|^2=(1-|u|^2)(1-|v|^2)\).
For two exterior points the reflected distance equals the original distance divided by the product of their moduli.
For \(|u|\le1<|v|\) the kernel modulus is \(|1-u/v|=|u-v|/|v|\).
Thus the pair inequality holds after scaling even if two reflected points coincide.

The squared Vandermonde product is symmetric over \(\mathbb Z\), so its value is an integer by the elementary symmetric functions of the roots of a monic integer polynomial.
Squarefreeness makes it nonzero.
The ordered product of the distances is its absolute value, hence at least one.
Taking negative logarithms of the pair inequality and summing off the diagonal therefore gives at most
\[
 d(d-1)t+2(d-1)\sum_i\log A_i'\le4d.
\]
On the diagonal \(1-|w_i|^2\ge1-e^{-2/M}\ge1/M\).
The finite pair sum of the absolutely convergent real logarithm expansions gives exactly \(\sum_{k\ge1}|\sum_i w_i^k|^2/k\), including those diagonal terms.
This verifies (7) without any assumption about irreducibility or root orbits.

For an exterior point the factor \(|e^{i\theta}-y_i|\) equals \(|y_i|\,|1-e^{-i\theta}/\bar y_i|\) by conjugation.
The interior factor equals \(|1-e^{-i\theta}y_i|\).
This checks the sign and phase of the series for \(\log|P|\), whose constant term has magnitude at most three.
Cauchy–Schwarz through \(K=M^2\) costs at most \(\sqrt{d(4+\log M)(1+2\log M)}\).
The remaining absolute sum is at most \(dM e^{-K/M}/K<1\) by integrating the decreasing exponential from \(K\).
Both factors \(4+\log M\) and \(1+2\log M\) are at most \(4x\) since \(x\ge\log8\).
As \(4\le2\sqrt d\,x\), (6) holds in both directions with \(C_1=6\).
The reverse polynomial has leading coefficient \(\pm1\), and \(\sum_i\ell_i=0\) gives \(\sum_i\max(0,-\ell_i)=\mu\).
Changing the overall sign preserves the modulus, and reciprocal roots preserve distinctness.

### Costs and constants

The integral of \(e^{i(k-j)\theta}\) against \(d\theta/(2\pi)\) over the full circle is the Kronecker delta.
Thus the coefficient formula divides by \(R^j\), with \(R^{-j}\le e\) whenever \(0\le j\le J\).
At \(J=d\) this gives
\[
 \log\|P\|_1\le 1+\log(d+1)+6\sqrt d\log(2d^2)
       \le14\sqrt d\log(2d).
\]
Since \(\|P\|_1\ge2\), (3) bounds the ratio of the two maximum norms by \(1+\|P\|_1/2\le\|P\|_1\).
The same logarithmic bound applies to the factor multiplying \(T\) in (5).

For \(J=L\), the polynomial quotient on its chosen circle satisfies \(|Q|\le\|F\|_1\exp(6\sqrt d\log(2dL))\).
Only the circle needs to avoid the zeros of \(P\), since \(Q\) is already a polynomial.
For the reversed quotient use its own circle and the unchanged coefficient sum of the nominal reversal of \(F\).
All requested indices on their respective sides are below \(L\), including any zero extensions.
Adding the two coefficient bounds counts the overlap exactly as in \(T\) and gives
\[
 T\le(a+b)\exp(1+6\sqrt d\log(2dL))\|F\|_1.
\]
Minimizing over real completions and using \(a+b\le2L\) gives the lower bound in (4).
Inclusion of the integer feasible set and feasibility of \(F_0\) give the two intervening inequalities.
Consequently \(C=14\) suffices throughout (4), with no factor depending separately on \(W\) or \(m\).

### Examples and quantitative limits

The four specified terms retain their values and signs because the two prescribed blocks are disjoint in \(F\).
Choosing two positions per block presupposes \(\lceil\delta W\rceil\ge2\), which holds eventually for fixed positive \(\delta\) as \(d\to\infty\).
For \(m\ge d\) the construction always exists and its other terms occupy at most \(2d\) positions.
Since \(L\le W\), the error in either direction of the sum norm comparison is \(O(Y)\) on the displayed scale.
All three logarithms are nonnegative, and (4) transfers an \(O(Y)\) bound from \(\log M_{1,\mathbb R}\) to \(\log T\), then to \(\log M_{1,\mathbb Z}\) and back to \(\log M_{1,\mathbb R}\).
The substitution \(Y=Wh\) uses the same hypotheses on \(P\), including the bound on total measure, and the same domination of the error.
The comparison supplies neither a bound on arbitrary prescribed data from \(\mu\) alone nor a uniform estimate of the required precision below that scale.

For \(P=X^2-1\) and \(W=4a\), the two truncations for \(X^W-1\) each have \(a/2\) ones in even positions for even \(a\).
The two endpoint values force sum norm at least two, attained by that multiple, while \(T=a\) grows unboundedly at fixed degree and measure zero.
At \(W=4\) and \(a=b=2\) the two lists force \((q_0,q_1,q_2)=(-1,0,1)\), giving \(1-2X^2+X^4\).
Changing \(f_3\) to one conflicts at \(q_1\), equivalently violating \(F(1)-F(-1)=0\).
These estimates leave the uniform positive Mahler measure question open.

### Source evidence

I found adequate local evidence for the inputs at the scopes below.
Den09 supplies the natural logarithm and Haar probability convention.
The root sum is the deduction in the Den09 unit from Hay59, Part I, §1.2, (1.2), with the centered formula and boundary argument addressing the electronic display issue.
Here \(P(0)\ne0\), and adding the interior corrections to \(\log|P(0)|\) gives the logarithm of the absolute leading coefficient plus the positive root logarithms with multiplicity.
Boundary zeros have integrable logarithms and contribute zero.
I used Smy08 only for the discriminant convention and accepted Mil22, Theorem 5.36, over \(\mathbb Z\) for integrality.
The full-circle definition on Sha23 p. 97 agrees with the direct coefficient calculation above.
The two shortened integration ranges below (8.1) would already fail on a constant.
I checked the reflection calculation directly and used the C904 decision and R2177 only to identify the previous scope.
I relied on the cited local source inspections for edition and passage evidence and did not re-audit the original source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1025 v3 statement](../../claims/Yin_C_G1025_v3.md#statement) | I checked feasibility and both norm comparisons for arbitrary admissible prescribed integer blocks. |
| [Finding](#finding) | [C1025 v3 division](../../claims/Yin_C_G1025_v3.md#division) | I checked the forced lists, nominal reversal, overlap, exterior zeros, minima, rounding and support in (5). |
| [Finding](#finding) | [C1025 v3 circle](../../claims/Yin_C_G1025_v3.md#circle) | I checked radial avoidance, reflection, the discriminant, the full series and both sides of (6) for either orientation. |
| [Finding](#finding) | [C1025 v3 cost](../../claims/Yin_C_G1025_v3.md#cost) | I checked Fourier extraction, (8), the separate quotient estimates and the uniform constants in (4). |
| [Finding](#finding) | [C1025 v3 scale](../../claims/Yin_C_G1025_v3.md#scale) | I checked the four terms, scale equivalences, length example, overlap example and limits of the application. |
| [Finding](#finding) | [C1025 v3 motivation](../../claims/Yin_C_G1025_v3.md#origin) | I checked the interpretation of the width of the unspecified interval in the cost estimate. |
| [Finding](#finding) | [C904 v271 reflection](../../claims/Yin_C_G0904_v271.md#phases) | I checked the reflected distance inequality for complex pairs and the squared moment expansion after rescaling. |
| [Finding](#finding) | [C904 v271 decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I checked which phase argument and review the decision selects. |
| [Finding](#finding) | [R2177 v1](Yin_R_G2177_v1.md#finding) | I compared the prior reflection and convergence checks for the phase argument after my initial findings. |
| [Finding](#finding) | [Den09 U001 convention](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded convention for the natural logarithm and normalized integral in preprint version 1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction including the leading coefficient and unit circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula, multiplicities and boundary interpretation recorded for the TIFR electronic edition, pp. 3–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the recorded discriminant normalization from preprint version 2, §9, for the ordered pair product. |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the integer coefficient ring in the recorded Kea Books edition, Theorem 5.36, p. 100. |
| [Finding](#finding) | [Sha23 Fourier convention](../literature/Sha23/readme.md#fourier-scope) | I checked the recorded full-circle definition from the May 2023 notes, p. 97. |
| [Finding](#finding) | [R1835 v1 source evidence](Yin_R_G1835_v1.md#source-completeness-and-prior-evidence) | I checked the sign and the warning about the integration limits below (8.1) in Sha23. |
