---
author: Yin
---

# Relative discriminants and Frobenius transport on one block or half

## Finding

At 2026-12-30T14:43 UTC I found **no mathematical gap** in the [statement of C933 v234](../../claims/Yin_C_G0933_v234.md#statement) or its complete argument, including (1)–(11) and the residue conclusion.
The necessary conditions hold for both indicated choices on the tail of any shrinking sequence of strict records.
The formal construction proves compatibility of the listed scalar inequalities separately at each size.
It gives no arithmetic realization and leaves divergence of the relative deficit for large coefficient fields open.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in an isolated context and took no part in developing or repairing the proof.
I received the fixed working file, the review requirements and the Task and delegation context.
The SHA-256 of the entire reviewed file was `F68C48C504C2EDCD59981FC07A618FF399E6AFEA47E6EBA16A723082F2CF8007`.
I formed my initial findings from the candidate and the cited mathematical sections with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings and literature units at the interfaces below.
I used no development dialogue or author defense.
The [continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) and [choice of poles](../../strategies/Yin_S_G0048.md#selected-poles) give context only.
This is an intermediate proof review with no Task verdict.

### Degrees and discriminants

The coefficient bound at fixed degree gives attainment and forces $d\to\infty$ as $\mu\to0$.
A drop to $L=\mathbb Q(\alpha^a)$ would make the norm to $L$ a lower degree unit $\gamma$ with $[L:\mathbb Q(\gamma)]m(\gamma)=\mu$, since the extensions of any embedding of $L$ give the same modulus on $\alpha$.
This contradicts strict minimality even at equality.
Consequently the inverse pairs have no identifications from torsion quotients of distinct roots.
The block results apply at measure ceiling one and auxiliary degree one, with $b=d/(2u)\ge d^{2/3}$ eventually.
In the oriented case the hypothesis is precisely selection of a whole canonical half.

The set stabilizer fixes the coefficient field pointwise and contains the root stabilizer because each root belongs to exactly one chosen part of the partition.
Its index is the number $s$ of parts, so $K\subseteq\mathbb Q(\alpha)$ and the relative degree is $n=d/s$.
The monic minimal polynomial gives a free power basis over $\mathcal O_K$ for the indicated order.
The embedding determinant uses $n$ copies of the integral basis determinant of $K$ and $s$ relative Vandermonde determinants.
The power basis of the smaller order multiplies the absolute determinant by $I$.
Thus division of the logarithm of its square by $d$ gives $\log\operatorname{rd}(K)+(\log\Delta_R)/n+2\log I/d$, with the positive index term in (1).
For $n=2b$ the expression normalized by $b$ is $2E_R-\log b-2\log2$.
The ordered cross differences count each unordered pair twice, giving the factor $1/s$ in (6) and identical row sums by transitivity.
For two opposite halves the two internal means coincide and the squared cross product costs exactly the mean log absolute resultant divided by $b$ in the deficit formula.
The unit $f(0)$ in the reversal has zero mean log modulus.

Full degree gives distinct roots at each power and total measure $a\mu$ separates different exponents.
Each quotient of differences under common powering is a nonzero algebraic integer, so taking norms over the internal and cross pairs gives both monotonicities.
Conjugacy gives the same $G_a$ for each label and mean measure $a\mu/s$.
On $2n$ roots the squared row bound leaves $(2n-1)(a+c)\mu/(ns)$ after division by $2n$.
Dropping the nonnegative gains gives (7).

### Ramified primes and powers

At a fixed prime of $N$, the stabilizer of label $j$ fixes all coefficients generating $K_j$.
Its intersection with inertia has index $e$ in inertia by the local tower formula.
In the coset $g\mathcal I$ the images $gh(j)$ are uniform on the translate of that orbit, giving probability $1/e$ at a hit.
Averaging permutation matrices preserves both row sums and column sums of one.
This uses every lift of the specified residue automorphism for each $k$.

For an integral coefficient $c$, the initial difference $c^q-g(c)$ has positive valuation.
Successive common $p$-th powers raise a positive depth $t$ to at least $\min(1+t,pt)$, with increments bounded below by the first positive increment.
After $fm$ steps both entries return modulo depth $1/e$ to their respective starting values by reduction in $K_j$ and transport by the valuation preserving $g$.
The intervening difference reaches that depth for sufficiently large $m$, proving (8) even when the two entries lie in different fields.
The power map on coefficients is polynomial over the integers and reduces to componentwise Frobenius for $p$ by symmetry in formal roots.
Its error from componentwise powering is $p$ times an integral polynomial, so the same depth estimate applies to vectors.
The factor $a_0$ coprime to $p$ preserves the lower bound and $p(l+1)\ge l+2$ gives depth $(1+\nu_p(a))/e$ after the remaining iterations, including at $p=2$.
The odd prime height theorem in C345 v731 is unnecessary here.

Evaluation on the $n$ integral roots multiplies the valuation bound by $n$.
With $v(p)=1$, the weight of each prime is its local degree divided by $[N:\mathbb Q]$, uniform above $p$ by normality.
The norm formula gives the complex embedding mean of the log modulus by summing these weighted valuations times $\log p$ over all rational primes, counting both embeddings of every complex pair.
All finite contributions are nonnegative by integrality, so the chosen prime alone gives a lower bound.
Dividing by $n$ gives (2) in the stated direction from $j$ to $i$.
For $q\le\sqrt Y$, the chosen $a=p^h$ gives $aq\le Y$ and $(h+1)\log p\ge(\log Y)/2$, so (7) gives (3) with numerator $2(C+\log2+4)$.

### All weights and the prime interval

After removing zeros, the finite support has strictly positive minimum depth.
The integral representation gives a Gram matrix for each frequency, and the damping gives absolute convergence even on the diagonal.
The inequality for $\lvert1-r\xi\rvert^2$ has the required upper bound direction for the negative logarithm.
With $\sum_z w_z=nV$ and $\sum_z w_z t_z=Q/V$, extending the depth cost to all pairs gives at most $Q$ after division by $n$.
The diagonal contributes at most $Q\log(2n)+\sum_A w_A^2\log(V/w_A)$.
The extension of the nonnegative bound $x_z^++x_y^+$ costs $2\mu VH/s$ in the same normalization.
The ordered distance sum subtracts exactly $Q(\log n-E_R)$ in addition to the gains and cross terms, giving (5) for arbitrary finite real nonnegative weights.

Each prime power in $(m,2m]$ contributes its $\log p$ to the binomial bound, and summation to the next power of two gives $4T\log2$ including the empty endpoint.
Thus $t\le24(\log2)Y^{1/3}$.
For $B_i\ge1$ the row weights have $Q=2$, $V\le18Y^{1/3}$ and $H\le2XV$.
Jensen with probabilities $w_A^2/Q$ gives $2\log(V^2/2)$ as an upper bound for the logarithmic sum, and $4XV^2/Y\le1296\log Y$.
The two orders joining the initial label to the primes supply at least $2\sqrt{B_i}\log X$ by (2).
Since $\log X\ge(\log Y)/3$, the bound is uniform in the row, with $B_i<1$ already covered.

### The scalar construction

For $u\nmid k$ the power of the cycle moves the starting block, and the stabilizer of the starting label acts transitively on all outside labels, including both signs in the paired action.
This gives the stated probabilities bounded by $2/s$.
For $u\mid k$ the power is the identity.
For distinct labels at the same exponent, the common value $\lambda$ is eventually positive and $(s-1)\lambda=\log s-128D$ gives (9).
A common power preserves exponent ratios and increases or preserves the valuation factor.
The growth assumption gives $x\le(\log u)^3$, $\log Y\sim\log s$ and $2^u>Y^2$ eventually.
The example $b=\lceil e^u\rceil$ satisfies $b\ge4u^2$ and $\mu^2(\log(8d))^{36}\ge u$ eventually.
For $c=ap^k$ the coefficient is at most $\log c$, giving $4\log Y/s$ after the probability bound for $c\le Y^2$ and at most $c/Y$ for larger $c$.
These estimates give (7), while (3) and (4) follow from $2/s$ and $2t/s=o(1)$ in their respective ranges.

In (10) the second derivative $2\log(1/r)-3$ is positive through $1/5$, so convexity including zero gives the required bound at the uniform vector when all entries are small.
A largest entry $r>1/5$ contributes at least $(1-r)/25$, sufficient since $1-\sum r_i^2\le2(1-r)$ and $\log s/(s-1)\le1/50$ eventually.
This includes a single supported label.
Rescaling each vector by $v_a$ gives the factor $Z-Q$.

For (11) a ratio determines at most one prime and exponent, so $c>x^2$ costs at most $\epsilon VH/(2x)$ for large $x$.
Below that cutoff the extra valuation coefficients have row and column sums at most $4(\log x)^2/\log2$, using $\sum_p\nu_p(a)\log p=\log a$ and $\sum_{p\mid c}\nu_p(c)^2\log p\le(\log c)^2/\log2$.
The quadratic cost is therefore at most $DZ$ eventually.
For the remaining coefficients the divisor sum equals $\log c$.
Since $1\le\min(W,x^{1/3})\le x^{1/3}$, we have $e<T\le x^2$ eventually for fixed $\epsilon$.
Above $T$ the bound $\sqrt Z H(\log T)/T\le\epsilon VH/(4x)$ uses $\min(W,x^{1/3})\le W$.
Below or at $T$ the cost is at most $2DZ$ for $W\le x^{1/3}$.
For larger $W$, Cauchy–Schwarz gives factors at most $4(\log2)TZ$ and $Z\log T$ in the squared estimate.
Substituting $T=8x^{2/3}\log x/\epsilon$ gives $8\sqrt{(\log2)/\epsilon}\,DZ$ before adding the valuation cost.
The constant $10/\sqrt\epsilon$ covers both cases uniformly over the support.

The two orders for $u\nmid k$ cost at most $4\mathcal B/s$.
For $u\mid k$, monotonicity of $(\log c)/c$ from $2^u$ onward gives the bound $VH/(2sx)$ including both orders.
At $\epsilon=1/8$ the total height cost is at most $VH/(sx)$.
Since $40\sqrt8<128$ and $Z\ge Q$, the deduction from (10) absorbs $40\sqrt8\,D(Z-Q)/s$ and leaves only $40\sqrt8\,DQ/s=o(Q)$.
All thresholds are independent of the weights.
This verifies even the reduced final term of (5).
The two scalar tests omit (1), the existence of the underlying arithmetic objects and any required compatibility between halves and their unions.

### Residues and scope of the inputs

For the precise reduced denominator $R$, the derivative product in absolute value is the absolute discriminant and the numerator product is the absolute resultant because $R$ is monic.
Coprimality and integrality make the latter a nonzero algebraic integer even for a nonmonic numerator over a larger number field.
Its mean log modulus is nonnegative, unchanged by a unit multiplier on $F$.
The geometric mean over individual residues is at least $e^{E_R}/n$, so the arithmetic and geometric mean inequality within each embedding gives the claimed $e^{E_R}$ bound for the geometric mean of the sums.
Additional denominator factors and cancellation among partial fractions lie outside this calculation.
By (1) any upper bound $E_R\le C$ forces $\log s\ge E(P)-C$ as well as the stated restriction on the order.
C933 v233 applies to every record on the tail, so $\log s=o(D)$ forces divergence and any subsequence bounded above would require $s\to\infty$.
The proposed exclusion for large $s$ remains an open implication.

I found the stated source conventions supported by the cited local inspections of Smy08 and JT26 at the editions and passages below.
I checked the uses of the fixed project inputs and the earlier evidence for the record reduction, block action, orientation and full deficit at their indicated scopes.
For C933 v35, C904 v314, C995 v1 and C933 v233 the text preceding the assessment history with a single final LF matches the respective earlier review hash.
For C345 v274 I compared the fixed sections and review bindings directly.
I did not re-audit the original literature proofs or the entire transitive proofs of those established inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question for a single factor](../../claims/Yin_C_G0933_v234.md#origin) | I distinguished the full denominator comparisons from the question for a block or half. |
| [Finding](#finding) | [C933 v234 statement](../../claims/Yin_C_G0933_v234.md#statement) | I checked all hypotheses, the two choices of degree, (1)–(5) and the scope of the formal and residue assertions. |
| [Finding](#finding) | [Coefficient field and index](../../claims/Yin_C_G0933_v234.md#index) | I checked stabilizers, the order basis, the index sign, (6) and the opposite halves. |
| [Finding](#finding) | [Powered resultants](../../claims/Yin_C_G0933_v234.md#powers) | I checked disjointness, integrality, both monotonicities and the factor in (7). |
| [Finding](#finding) | [Ramified transport](../../claims/Yin_C_G0933_v234.md#local) | I checked the lift distribution, (8), the amplified depth, the norm average and (2)–(3) for every prime. |
| [Finding](#finding) | [Simultaneous comparison](../../claims/Yin_C_G0933_v234.md#weights) | I checked the kernel, every diagonal and ordered cross term and (5) for arbitrary weights. |
| [Finding](#finding) | [Row sums of squares](../../claims/Yin_C_G0933_v234.md#interval) | I checked the dyadic bound, the row weights, all constants and (4). |
| [Finding](#finding) | [Numerical test](../../claims/Yin_C_G0933_v234.md#formal) | I checked the permutation laws, power ratios, parameter sizes, (9) and the separate ranges of (3), (4) and (7). |
| [Finding](#finding) | [Common exponent](../../claims/Yin_C_G0933_v234.md#entropy) | I checked (10) on both parts of the simplex and at zero weights. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0933_v234.md#sum) | I checked both cutoffs, the extra valuations, the two ranges of W and the uniform constant in (11). |
| [Finding](#finding) | [All weights in the test](../../claims/Yin_C_G0933_v234.md#comparison) | I checked both orders, the exceptional powers, the constant 128 and the reduced cost in (5). |
| [Finding](#finding) | [Absolute residues](../../claims/Yin_C_G0933_v234.md#residues) | I checked the exact denominator, norms, both averaging steps, the small field range and the unresolved exclusion. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the scope left open by the intermediate result. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum through the given degree, the reciprocal unit reduction and the norm argument for all powers. |
| [Finding](#finding) | [C904 v314 hypotheses](../../claims/Yin_C_G0904_v314.md#statement) | I matched the record tail and the measure ceiling without a further selection. |
| [Finding](#finding) | [C904 v314 block fields](../../claims/Yin_C_G0904_v314.md#fields) | I checked the identification of nodes with pairs, invariance of the partition and the stabilizer inclusion. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I checked the record assumptions with auxiliary degree one. |
| [Finding](#finding) | [C995 v1 block sizes](../../claims/Yin_C_G0995_v1.md#actions) | I checked the exponent 36 and the resulting lower bound for the block size. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | I checked the torsion hypothesis and the transitive partition in the oriented alternative. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the two indices, coefficient generation and the involution exchanging the halves. |
| [Finding](#finding) | [C904 v326 factor](../../claims/Yin_C_G0904_v326.md#factor) | I used the disjoint conjugate halves with unit constant term. |
| [Finding](#finding) | [C904 v326 determinant](../../claims/Yin_C_G0904_v326.md#places) | I checked the unit in the reversal and the doubled cross differences. |
| [Finding](#finding) | [C345 v728 cosets](../../claims/Yin_C_G0345_v728.md#weights) | I checked the inertia orbit count and uniform conditioning on a prime. |
| [Finding](#finding) | [C345 v731 lifts](../../claims/Yin_C_G0345_v731.md#powers) | I checked the full coset at each power and the scope of the odd prime restriction. |
| [Finding](#finding) | [C904 v244 coefficients](../../claims/Yin_C_G0904_v244.md#digits) | I checked the universal congruence modulo the prime before specializing the coefficient ring. |
| [Finding](#finding) | [C911 v1 iteration](../../claims/Yin_C_G0911_v1.md#digits) | I compared the integral exponent iteration with the fractional depths proved here. |
| [Finding](#finding) | [C904 v313 product formula](../../claims/Yin_C_G0904_v313.md#places) | I checked finite local degree weights, complex multiplicities and invariance under extension. |
| [Finding](#finding) | [C147 v272 kernel](../../claims/Yin_C_G0147_v272.md#proof) | I checked the positive kernel in (7) and the direction of the distance comparison at varying depths. |
| [Finding](#finding) | [C901 v618 binomial bound](../../claims/Yin_C_G0901_v618.md#sum) | I checked the factorial differences for every prime power in a dyadic interval. |
| [Finding](#finding) | [C933 v233 full deficit](../../claims/Yin_C_G0933_v233.md#statement) | I applied (1) at small positive total measure for a monic irreducible unit polynomial. |
| [Finding](#finding) | [C933 v230 comparison](../../claims/Yin_C_G0933_v230.md#records) | I checked that (4) contains the discriminant of the full record. |
| [Finding](#finding) | [C933 v231 comparison](../../claims/Yin_C_G0933_v231.md#statement) | I checked the absolute residue statistic and the original full denominator setting. |
| [Finding](#finding) | [C904 v325 comparison](../../claims/Yin_C_G0904_v325.md#statement) | I distinguished joint height and the record selections in the extra pole alternative. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I matched natural logarithms, multiplicities and the leading coefficient to the local audit of arXiv math/0701397v2, Sections 1–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I matched the squared root differences and Vandermonde bound (33) to the local audit of arXiv math/0701397v2, Section 9. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I matched monic evaluation and the absolute value under interchange to the local audit of arXiv 2610.33631v1, Section 2. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the earlier coverage of strict decreases, reciprocity and the degree descent in C933 v35. |
| [Finding](#finding) | [R2878](Yin_R_G2878_v1.md#finding) | I checked the earlier coverage of block stabilizers in C904 v314. |
| [Finding](#finding) | [R2840](Yin_R_G2840_v1.md#finding) | I checked the earlier coverage of the record inputs and the size estimate in C995 v1. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the earlier coverage of the intrinsic halves and their fields in C345 v274. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked the earlier coverage of the uniform estimate (1) in C933 v233. |
