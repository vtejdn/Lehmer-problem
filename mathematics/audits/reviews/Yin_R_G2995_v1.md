---
author: Yin
---

# Independent review of almost linear separation for rational functions

## Finding

I found no mathematical gap in the full statement and argument of [C1007 v3](../../claims/Yin_C_G1007_v3.md#statement) at the input scopes below.
The estimate for $M$ in (3) and the boundedness of $M$ in (5) follow before using the bounded length divisor gap.
That gap enters the exclusion of positive measure factors from $D$ in (3) and the positive lower bounds and multiplicity consequences for the reduced denominators.
This intermediate review makes no Task assessment.

I completed the review at 2026-12-31T00:51 UTC as a delegated Codex reviewer for Sheng Yin, the human author of this record.
I worked in a fresh isolated context and took no part in proof development or repair.
The assignment supplied the fixed target, the mathematical questions, the Task context and earlier adoption identifiers.
I formed my first findings from the candidate and the cited mathematical sections with assessment histories and selectors withheld.
I then checked the relevant decisions, source evidence and the indicated portions of earlier findings.
I used no development dialogue or author defense.
The SHA-256 of the entire working candidate was `13D7B211CD885EC2F5915234455864DB290295CBF170FCD0477EDF7EA80D6D80`.

### Uniformity of the integral estimate

For one row the integral equals the measure of the shifted row.
If (6) fails for fixed $k>1$, taking both the required separation constant and the proposed bound to tend to infinity gives the sequence used in the proof.
After sorting and translating the shifts, $g/N\to0$ and the limits of the extreme positions divided by $N$ are zero and one.
Consequently every group has fewer than $k$ terms, every subtotal is nonzero by disjointness and every nonsingleton group inherits the diverging minimum separation divided by $g$.
The rational basis construction gives fixed distinct integer vectors and a rationally independent direction.
Rounding changes each group center by $O(1)$, so the shifted subtotals have radii $o(N)$.
Removing their Laurent gcd with content preserves this bound since its least exponent is zero and its greatest exponent is nonnegative.
The quotient rows are primitive as a list, and $0\le m(G)\le m(Z)$ by integrality of both factors.

At clipping level $1/2$ the clipped means in C345 v333 differ by $o(1)$ on this subsequence.
The comparison uses bounded variation of the normalized rows and only finitely many fast frequencies for each fixed approximation accuracy.
The loss on the diagonal is at most $O(1)+O(d_N/N)(1+I)$, where $I$ is the independent mean of the primitive rows.
The independent mean can only increase on clipping after the same normalization.
Thus $I\le\mu+O(1)+O(d_N/N)I$ holds for varying $\mu=m(Z)-m(G)$, giving $I\le2\mu+O(1)$ eventually.
The coefficient bound in the fixed fast variables costs the sum of their widths times $\log 2$ in logarithms.
Restoring $G$ gives an upper bound $2m(Z)+O(1)$ for the integral of the log maximum of the subtotals and hence for each $m(Z_j)$.

For group $j$ the logarithm of the maximum row modulus divided by $|Z_j|$ has integral bounded above by induction after subtracting $m(Z_j)\ge0$.
Its pointwise lower bound $-\log k$ controls the integral of its negative part.
The sum of the positive parts therefore costs $O(1+m(Z))$ on the subsequence.
This contradicts the diverging ratio even if the constants for the extracted directions are large.
It yields constants depending only on $k$ in (6) without any upper bound on the ratio of the largest shift to the minimum spacing.

### Descent and independent random polynomials

The original product of denominators and the cleared numerators all have degree at most $sb=g$.
For $q>2g$ cross products occupy disjoint intervals of width $2g$, and a solution with zero denominator has all rows zero.
Rational row reduction therefore recovers all the specified ratios.
After common cancellation and primitive normalization of $D$, the disjoint intervals of width $g$ in $DP$ give integral $B_i$.
No polynomial prime of the common gcd $J$ divides $D$, and primitivity of $D$ excludes every integer prime from its content.
Gauss's lemma thus gives $J\mid P$ in $\mathbb Z[z]$ including the full content.
A common complex zero of the $C_i$ would supply its minimal polynomial as a common factor over $\mathbb Q$.
The shifted sum of these rows has measure $M+m(P)-m(J)\le M+H$.

Integration in the phase of a largest value gives the lower bound for the expected logarithm by the linear circle formula, including a zero constant term by removing the monomial.
The positive parts are uniformly bounded on the circle for the fixed list, and the continuous maximum has positive minimum there.
These two bounds control the integrated negative parts and justify Fubini.
Keeping any one integral row gives $I\ge0$, and applying (6) to the divided rows gives (7).

The leading coefficient of $Q_u$ is a nonzero polynomial in the phases.
For $e>0$, avoiding its zero hyperplane and the finitely many evaluation hyperplanes of one full degree member proves nonvanishing of the resultant polynomial in the two parameter lists.
Successive circle integration bounds its logarithmic mean below by the logarithm of the modulus of a nonzero integer coefficient.
The bounded positive part and this iterated bound give integrability, with exceptional slices null by polynomial slicing.
The same reasoning applies to the leading coefficients.
The root power sums are measurable by continuity of the unordered multiset on the full degree locus.
Repeated roots within one member count in every cross pair with their multiplicities.

For folded points on the same side of the circle the squared distance comparison follows from $(1-|w|^2)(1-|w'|^2)\ge0$, and opposite sides give equality before smoothing.
Smoothing adds $(1-\tau)(1-\tau|w\overline{w'}|^2)$ to $\tau|1-w\overline{w'}|^2$.
The factor $|c_uc_{u'}|^e$ in the absolute resultant supplies exactly the leading coefficient terms in $e(m(Q_u)+m(Q_{u'}))$.
The $e^2$ pairs cost $-(e^2/2)\log\tau$.
Absolute convergence at fixed $\tau$ and independence give the squared expected moments, so monotone convergence proves (8).
For $e=0$ the energy vanishes.

### Places and multiplicities

For each primitive irreducible $f$ in $D^\circ$, the last surviving index works for every conjugate and every place.
The root $\alpha$ is nonzero and the vanishing shifted sum forces an earlier surviving term.
Above modulus one the earlier powers gain at least $q$ at infinity, while integrality bounds each finite place evaluation by $|\alpha|_v^g$ before that gain.
At modulus at most one direct evaluation suffices.
Using the phase lower bound at infinity thus costs at most $\log s$ per embedding in addition to the expected logarithm.

With each complex embedding counted separately and finite degrees as weights, the sum of positive logarithms is $m(f)$, including the logarithm of the leading coefficient at finite places.
The signed sum for $C_i(\alpha)\ne0$ vanishes by the product formula, also obtained by subtracting the height formulas for that value and its inverse in the same field.
The two heights agree since reversing the primitive minimal polynomial preserves the circle mean, and the difference of the local positive logarithms is the signed logarithm.
The archimedean gain exceeds the common gain $q-g$ by $g$, giving exactly the subtraction in (9).
Repeating this inequality with the exponent of $f$ requires no derivative condition at a repeated root.

For $\tau=\rho^2$ the root comparison costs $-e\log\rho=e/g\le1$ and leaves $(e-g)\log^+|\alpha|\le0$.
Cauchy–Schwarz bounds the mixed series by the square root of the product of (8) and the denominator energy with weights $\rho^{4j}/j$.
These weights are at most $\rho^{2j}/j$.
The primitive polynomial $D^\circ$ has nonzero constant term and degree $n\le g$.
In C345 v987 the layer degrees sum to $n$ and their measures sum to $M$.
Weighting by the layer degrees in Cauchy–Schwarz and using the nonzero integral discriminants gives the cost $n(2M+n/g+l\log(2g))$, including the leading coefficients of the layers.
The empty product has $n=l=M=0$.
Dividing (10) by $g$ and using $n/g\le1$ and (7) gives (11), since the square root involving $2M+n/g$ alone is $O_s(1+H+M)$.

### The two thresholds and the use of the divisor theorem

Write $A=1+H$, and take $B=B(s)\ge1$ bounding the constant in (11).
Under (5) taking $y\ge2B$ as well as $y>\max(2,K_s)$ gives
\[
 M\le 2BA/y+(2B/a)\sqrt{A+M}.
\]
This bounds $M$ in terms of $s,H,a$ by a quadratic inequality in $\sqrt{A+M}$.
For bounded $l$ the required spacing at fixed parameters is of order at most $b\sqrt{\log(2b)}$.

The coefficient length bound makes the search through degree $g$ and measure at most $\log 2$ finite, and the constant polynomial $2$ makes its positive part nonempty.
Thus $0<m_g\le\log 2$, $R_g\ge1$ and $l\le M/m_g$ by retaining all copies of a most frequent positive measure factor.
The square root in (11) is at most $\sqrt{AMR_g}+M\sqrt{R_g}$.
For $y\ge4B\sqrt{R_g}$ the two linear terms consume at most $yM/2$.
Using $2B\sqrt{AMR_g}/y\le M/2+2B^2AR_g/y^2$ then gives
\[
 M\le 4BA/y+4B^2AR_g/y^2.
\]
The bound at $y\ge C\sqrt{R_g}$ tends uniformly to zero as $C$ increases.
Both estimates for $M$ use no bounded length gap.

For (4), a positive measure irreducible factor of a minimizer below $\log 2$ has the same measure by minimality.
It is nonconstant, has nonzero constant term and has both endpoints of modulus one by the measure bounds on the endpoints.
After choosing its sign it is a monic squarefree polynomial of nontorsion units of degree $r\le g$.
The ordered discriminant is at least one, so C933 v245 gives $c_*m_g^{-1/3}\log(1/m_g)\le\log r+4$ in its allowed range.
For $u=m_g^{-1/3}$ and $L=\log(3g)$ this gives $u\log u\ll L$.
Above $\sqrt L$ one has $\log u\ge(\log L)/2$, and below that threshold $\sqrt L\ll L/\log L$.
The same upper bound for $u$ covers $m_g=\log 2$.
Consequently $\sqrt{R_g}\ll L^2/(\log L)^{3/2}$.
Since $g=sb$, $L\ll_s\log(3b)$ and $\log L\ge\log\log(3b)>0$ even for $b=1$, the spacing in (4) suffices.

Applying (6) to the original rows gives (12) by the upper bound $s\max_j|B_j|$ for the pair maximum.
The integral on the left of (12) is at least $m(B_i)\ge0$.
The finite coefficient maxima of the integral pair are at most one.
C904 v309 (1)–(2) therefore applies over $\mathbb Q$ with one variable, one identity embedding and the primitive reduced denominator itself.
A sufficiently large monomial shift clears negative powers in the integral quotient and restores any required power of $z$ without increasing length.
Every integer divisor divides the same multiple.

Removing powers of $z$ and all cyclotomic multiplicities from a primitive divisor leaves a divisor of the nontorsion part of that multiple over $\mathbb Q$.
The removed factors have measure zero.
C345 v1004 (2) now gives a gap for positive measure, and taking the minimum with $\log 2$ also covers nonunit content.
First take $C$ large enough to have $M\le1$ in (3).
This fixes a length bound and hence a positive gap depending only on $s,H$, independently of further increases in $C$.
Then force $M$ below this gap.
Each positive measure prime of $D$ survives in some denominator by joint primitivity and would have measure at most $M$.
This excludes all such primes, and Kronecker's characterization with multiplicities gives the stated form of $D$.

Under either hypothesis, a missing copy of a positive measure prime of $P$ in some $B_i$ would leave that prime in the reduced denominator with measure at most $m(P)$.
This proves the full multiplicity assertion when $0<m(P)<\eta$.
For irreducible nonconstant $P$ the last disjoint interval gives $\deg P=n_s+\deg B_s-\deg D\ge q-g>g$, precluding divisibility of a nonzero row by $P$.
An irreducible integer constant already has measure at least $\log 2$.

### Evidence and limits

I checked the cited local source passages for the probability integral, the boundary zeros in Jensen's formula, content, absolute height and the zero measure characterization.
The pre-assessment mathematical bodies of C904 v309, C345 v1004 and C933 v245 with a single terminal line feed match the candidate digests in R2861, R2347 and R2921 respectively.
I used the proved inputs at the interfaces below and checked the applications here.
The divisor gap retains the scope of C345 v1004 for the first assertion of Nguyen-Dang's Theorem A over $\mathbb Q$ in Hexagon 2612.05226v1.
Its two-step formal input relies on the reported external checks and the correspondence of the checked export with the pinned Ser26 source.
The local reference traversal supplies no kernel verification.
I did not re-audit the original source proofs, compile formal inputs or repeat their kernel checks.
The argument supplies no bound at every fixed $q/g>2$ and no existence theorem for these representations on unrestricted shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1007_v3.md#origin) | I checked the comparison with evaluation using coefficient length in v2. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1007_v3.md#statement) | I checked all hypotheses, both thresholds, constant dependencies and the conclusions for denominators and factors. |
| [Finding](#finding) | [Integral estimate](../../claims/Yin_C_G1007_v3.md#rows) | I checked the induction, compactness, varying diagonal measure and uniformity in all shift ratios. |
| [Finding](#finding) | [Numerator averages](../../claims/Yin_C_G1007_v3.md#energy) | I checked descent, integrability, generic coprimality, the resultant and the limit in (8). |
| [Finding](#finding) | [All places](../../claims/Yin_C_G1007_v3.md#places) | I checked (9)–(11) with finite places, leading coefficients, smoothing and repeated roots. |
| [Finding](#finding) | [Thresholds](../../claims/Yin_C_G1007_v3.md#thresholds) | I checked the absorptions, the discriminant estimate, (12), cancellation and the order of the gap choices. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1007_v3.md#scope) | I checked the bounded multiplicity scale and the limitations on fixed ratios and unrestricted inputs. |
| [Finding](#finding) | [C1007 v2 descent](../../claims/Yin_C_G1007_v2.md#descent) | I verified the use of separation greater than twice the degree bound to recover primitive integral data. |
| [Finding](#finding) | [C1007 v2 evaluation](../../claims/Yin_C_G1007_v2.md#places) | I compared the last surviving index and the finite place allowance in the earlier estimate. |
| [Finding](#finding) | [C1004 v14 rows](../../claims/Yin_C_G1004_v14.md#rows) | I checked the rounding, gcd normalization and coefficient extraction used again here. |
| [Finding](#finding) | [C345 v333 model](../../claims/Yin_C_G0345_v333.md#model) | I matched the direction, distinct integer vectors, primitive Laurent rows and sublinear widths. |
| [Finding](#finding) | [C345 v333 clipped means](../../claims/Yin_C_G0345_v333.md#clipped) | I checked that the fixed clipping comparison is uniform in coefficient size along the chosen subsequence. |
| [Finding](#finding) | [C345 v333 diagonal](../../claims/Yin_C_G0345_v333.md#diagonal) | I checked the loss before imposing bounded diagonal measure and the fixed width coefficient bound. |
| [Finding](#finding) | [C345 v331 energy](../../claims/Yin_C_G0345_v331.md#energy) | I checked the reflected distance, leading coefficients and independent pairs for two vectors of phases. |
| [Finding](#finding) | [C345 v987 layers](../../claims/Yin_C_G0345_v987.md#layers) | I checked the squarefree layer estimate with the smoothing degree set to the common degree bound. |
| [Finding](#finding) | [C904 v309 multiple](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height and the single rational denominator in (1)–(2). |
| [Finding](#finding) | [C345 v1004 gap](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (2) for the primitive remainder of each divisor of the bounded length multiple. |
| [Finding](#finding) | [C345 v1004 source](../../claims/Yin_C_G0345_v1004.md#source) | I checked the stated scope of Theorem A and the limits of the supporting verification. |
| [Finding](#finding) | [C933 v245 deficit](../../claims/Yin_C_G0933_v245.md#statement) | I checked (1) at a monic irreducible minimizer below the content threshold. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, Haar probability, leading coefficient and invariance under Laurent shifts. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula with boundary zeros and the treatment of a zero at the center. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked the content formula over the integers for division by the common gcd. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked local degrees, primitive minimal polynomials, finite contributions and the full zero measure characterization. |
| [Finding](#finding) | [R562 v333](Yin_R_G0562_v333.md#arbitrary-interval-mahler-gap-review) | I checked the recorded coverage of the clipping estimate before absorption. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the separation of the integer multiple conclusion from the divisor gap. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I checked the recorded coverage of the divisor theorem and its external input limits. |
| [Finding](#finding) | [R2921](Yin_R_G2921_v1.md#finding) | I checked the degree uniformity and the discriminant and measure ranges of the reviewed input. |
