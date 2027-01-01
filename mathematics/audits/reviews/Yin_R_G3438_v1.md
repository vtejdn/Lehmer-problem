---
author: Yin
---

# Consecutive central determinants and the depth of a scalar congruence

## Finding

I found no mathematical gap in (1)–(7), the sharp lengths, the assertions about roots and their powers, or the conditional measure estimate in [C933 v252](../../claims/Yin_C_G0933_v252.md#statement).
This finding covers the entire working candidate with SHA-256 `148E97B1CCB9590FB57C545306F3120BE6813529322E8413E4D4C33298080DB1` at 2027-01-01T19:51 UTC.
Sheng Yin is the human record author.
I reviewed the proof as a separate agent in a fresh context and took no part in its development.
I formed my initial findings from the candidate and the mathematical inputs with assessment histories withheld.
The introductory text of the indirect input C855 v2 itself mentioned its earlier adoption and review.
I consulted the actual input decisions, review findings, the passage of C251 following its history and the source inspections only after forming those findings.
I received no proposer dialogue, defense or earlier verdict on this candidate.
This is an intermediate proof review and gives no Task verdict.

### Determinants and finite intervals

Reciprocity identifies $p_j$ with $(-1)^j e_j$ on the whole root list, counting repetitions.
The sum of the coefficient indices in a permutation term is $bn$, giving the sign relative to C933 v65.
Moving the $b$ coordinate columns past $n$ columns costs $(-1)^{bn}$.
The inverse convolution matrix has determinant one and leaves the minor with entries $h_{n+i-j}$.
Reversing its $b$ columns costs $(-1)^{b(b-1)/2}$ and gives exactly the indices in (8), also for the empty original minor.
For (9) the initial top coefficients are zero up to the single one at $j=0$.
Multiplication of $P(x)=0$ by $x^{j-1}$ gives the convolution by $p_0,\ldots,p_d$ in reverse order, which equals the original order.
Reciprocity, monic division and the unit constant term give the same identities over the stated residue rings.

In (10) the two principal deletions have centers $n-1,n+1$ and both cross deletions have center $n$.
The two off-diagonal border signs $(-1)^{r-1}$ cancel in their product.
Perturbation proves the identity for the minors of the perturbed square before specialization restores the Hankel translates, even over a finite field.
For $r=1$ the middle determinant is one.
At minimal order $r+1>1$, a nonzero $H_r(n)$ forces both neighbors to be nonzero since their product is its square.
Propagation uses the vanishing assumption only at centers in the interval and reaches both exterior neighbors, including center zero when $N=1$.
The first and last $r$ rows on the first $r$ columns have determinants $H_r(n-1)$ and $H_r(n)$.
Thus the last-column relation extends to the last row and agrees on every overlap.

The row starts fill $[N-r,N+M-1]$, giving exactly $M+r$ tests, all within the domain of (9).
For $r=0$ they are the $M$ given zeros of $h_n$.
In the full quotient $x$ is invertible and the monic $A$ has degree below $d$, so $B$ cannot vanish.
The test at $v=d-1-\deg B$ reads its leading coefficient without reduction.
It must lie beyond the tests, giving $M+r\le d-1-\deg B$.
This excludes $M=d$ and implies $r<L$ when $M=d-L$.

Conversely, $\deg B+v\le d-2$ throughout the required range.
The proposed first column $j_0$ satisfies $0\le j_0\le b-1-r$.
The row exponents range from $\max(0,u+1-b+r)$ through $\max(b-1,u+r)\le M+r-1$ since $M\ge b$.
The last coefficient is one, so the determinant vanishes even at $L=b$ and at both end sizes.
At $L=1$ only a nonzero constant remains, also covering $b=1$.
For $X^d+1$ the first $d-1$ determinants vanish and the size $d$ matrix interchanges two blocks of size $b$, giving $(-1)^b$.
In characteristic two this example has repeated factors.
All tests retain multiplicities because they use polynomial remainders throughout.

### Primitive reduction and scalar depth

For every prime, primitivity leaves a surviving coefficient.
The outer surviving pair gives entries $cQ_{h+i-j}$ after shifting by $b-h$, hence determinant $c^nD_n(Q)$, with the single central term giving $c^n$ when $h=0$.
The length $2h$ in the positive case suffices even for inseparable $Q$.
This excludes both a common prime and an all-zero list in (3).
If an integer greater than one divided every coefficient of $aP$, it would divide $a$ and reduce the least denominator.
At $p\mid a$ the two missing ends give $2h\le d-2$, so a size with unit determinant of $aP$ occurs within $w$.
Scaling subtracts $n v_p(a)$ from its valuation to give that of $D_n(P)$.
At $p\nmid a$ every valuation is nonnegative, and a zero determinant contributes $-\infty$ inside the maximum in (4).
The example with coefficient $1/p$ has a row of radius $\lfloor n/2\rfloor\le b-2$ through size $2b-3$, so $w-1$ can fail.
For $b=1$ the free middle coefficient requires one reading.
The C1038 congruence reduces every scaled matrix to the identity, giving $-nJ$ at each size.

The free power basis commutes with reduction modulo $p^k$ and makes a scalar value of the unit $x^t$ a scalar unit.
Taking $r=0$ in the converse gives a zero column of each Hankel matrix modulo $p^k$ when $e_p\ge k$.
Thus $g_p\ge e_p$, including zero and infinite depth.
Applying (1) over $\mathbb F_p$ detects positivity and applying it over $\mathbb Q$ detects simultaneous exact zeros.
Neither reverse implication requires propagation over a ring with zero divisors.

### The two exact families

For (6) the only nonzero coefficients of positive degree in the remainder are both $q$, and a middle row vanishes through size $2b-3$.
Swapping the two block halves gives $D_{2b-2}=(-1)^{b-1}q^{2b-2}$.
Modulo $2b-1$ the step $b-1$ generates one cycle, including the triangle for $b=2$.
Transpositions alone cannot cover all $2b-1$ vertices, and every longer cycle must traverse the whole graph.
Each full orientation has positive sign, $b$ edges at distance $b-1$ and $b-1$ at distance $b$.
Thus $D_{2b-1}=2(-q)^b$ and the gcd is $q^b$ since $\gcd(q^{b-2},2)=1$.

For (7) the exponent left after division by $q^j$ on the low side is $2\max(i-j,0)$ for each available multiplier index.
Reflection leaves at least $d-2j$ on the other side and duplicates the low contribution at $j=b$.
This proves integrality and the claimed reductions as polynomial identities in the unknowns.
Odd $s$ gives the two degree $s$ factors of $1-Y^{2s}$, with leading coefficients $1,-1$ and $c_1=2$ initially.
The last equation fixes the product of the leading coefficients and the doubled middle coordinate is invertible modulo $p$.
Since $p\nmid 2s$, the factors are coprime.
A kernel vector gives $C_0\mid B$, and the degree bound and zero constant term force $B=0$ and then $W=0$.
The square linear map therefore corrects every error at precision $p^k$, as $2k\ge k+1$.
Lifting to $p^{a_0J}$ and reflecting gives (11), leaving both end coefficients of the list nonzero modulo $p$ and permitting arbitrary representatives.

For $2s+1\le n\le d-1$ the support ends at $2s$ if $h=0$ and at $n-b+s\le n-1$ otherwise.
The bounds $n-b-s\le h\le b-s-1$ put the tested coefficient indices of $PV$ in $[1,d-1]$, with both endpoints attained at $n=d-1$.
The coefficient one at $h+s$ gives determinant divisibility without cancellation of a nonunit.
For $n<2s-2$ a middle row is zero.
For the three intervening sizes the sum of absolute displacements is bounded by $2k(n-k)\le2\lfloor n^2/4\rfloor$ by comparing the $k$ largest and smallest indices.
Subtracting this last bound from $nb$ gives $J,J+1,J$ respectively.
In particular the bound includes distance $b$ at size $2s$.
The block swap at $2s-2$ gives $(-1)^{s-1}(q^sc_s)^{2s-2}$ exactly.
The units $c_s,c_1$ modulo $p$ give respectively $g_p=a_0J$ and $e_p=a_0$.
Consequently $g_p/(be_p)=(b^2-1)/(2b)$ diverges even with $p$ fixed along $s=2pk+1$.

### Roots and powers

The extra odd prime in (7) permits the prescribed classes and divisibility by $\ell$ simultaneously.
Varying $c_1$ by multiples of $\ell q^J$ leaves $G$ fixed and achieves both strict inequalities.
In (6), $q\ge3$ gives $P(2)\le-2^{d-1}-5$.
The real normalized circle values have dominant term $-2T\cos((b-1)\theta)$ at the listed endpoints.
The $b-1$ sign changes, their conjugate roots and the two positive reciprocal real roots exhaust the degree with distinct roots.

For a torsion zero every conjugate of $\zeta+\zeta^{d-1}$ has modulus at most $\sum_i |G_i|/T<1$, so its integral norm forces the sum to vanish.
Thus $\zeta^{d-2}=-1$.
Substitution into $P$ gives $\zeta^d=-1$ in $\mathbb Z[\zeta]$ for (6) and in $\mathbb Z[\zeta]/\ell\mathbb Z[\zeta]$ for (7).
Division by a unit gives $\zeta^2=1$, so $\zeta^{d-2}=1$ since $d$ is even.
The quotient is nonzero since $1/\ell$ is not integral, and its odd characteristic excludes $1=-1$ even with nilpotents.
Every monic rational factor has integral coefficients and constant term of modulus one, forcing the exterior and interior roots into the same irreducible factor.
A remaining factor would have only unit circle roots, whose power lists give finitely many monic integer polynomials by the binomial coefficient bounds.
Each such root would be torsion.
Finally $\prod_{P(z)=0}(X-z^j)$ has rational coefficients and only one possible monic irreducible factor by conjugacy.
Its exterior root occurs once, forcing the exponent of that factor to be one.
This proves degree $d$ for every positive power of every root.

### Measure and scope of the inputs

I checked the source identifications and applicability against the cited local inspections, without a new audit of the original source proofs.
Den09 supplies the Haar probability convention.
The root sum follows from the centered Hay59 formula at radius one since $aP(0)=a\ne0$.
The interior corrections cancel the negative logarithms in $\log|aP(0)|$ and circle zeros give integrable singularities with zero correction.
This leaves the full $\log a=\sum_p v_p(a)\log p$ and the exterior root sum with multiplicities.
The Smy08 citation concerns Kronecker's criterion for a monic irreducible factor with nonzero constant term, also proved locally.
I found no unresolved source issue affecting these uses.

C910 supplies a comparison with a prefix test under additional hypotheses.
C933 v65 supplies the minor convention and the ordered deletion identity traced there to BDZ13, equation (30), with source evidence in R2005.
C931 v9 and HL04 concern the consecutive determinant method.
The finite propagation and overlap are established directly here without the earlier tail or fixed-record hypotheses.
The C251 comparison uses $L=\mathbb Z[\alpha]$ in its lattice notation at depth one, where testing on the element $1$ detects a scalar congruence in that order.
The present proof covers arbitrary monic reciprocal reductions and all depths.

For the application of [C904 v49](../../claims/Yin_C_G0904_v49.md#blocks), the root is a nontorsion algebraic unit and $t-r>L-1-r$ separates the two blocks.
The monic term at $t$ survives and the whole degree $d$ reduction divides the test, so the gcd fraction is one even at repeated factors.
The two widths are at most $L-1$ and the ambient length is at most $(C+1)d$.
I checked the box and coefficient argument against its [fixed review](Yin_R_G0562_v1676.md#finding).
The two intervals use at most two active steps and $2L$ positions.
The unit triangular minor controls the index, and full overlap makes the value of the monic lift divisible by $p$ in the power basis.
A nonvanishing fiber difference therefore has norm divisible by $p^{rd}$ for the lifting exponent $r$ of that argument.
In the vanishing case the affine dimension of the fiber is at least $3N/4$ for $N$ coordinates.
The projection estimate then gives Fourier quotient $O(\sqrt N)$ and the simultaneous annihilator bound applies.
These estimates give the stated cubic logarithmic factor uniformly in $p$, including $L=1$ when the width coordinate disappears.

For the [strict record reduction](../../claims/Yin_C_G0933_v35.md#records) I checked the relevant part of its [review](Yin_R_G1890_v1.md#finding) and the recorded strict Smyth threshold.
Below $\log 2$ the leading coefficient has modulus one, a zero root would lower the degree at equal measure, and the nonzero constant coefficient has modulus at most $\exp m(P)<2$.
Additivity rules out a proper factorization since some factor would be a lower-degree positive competitor.
Below $\log\theta_0$ the multiplicative measure is strictly less than $\theta_0$, giving reciprocity and hence even degree since positive measure excludes the fixed roots of inversion.
When $e_p>0$, (5) permits $L=1$, and $1+\log_p 2\le2$ rules out any bounded subsequence of $N/d$ as the measures shrink.
The determinant test supplies no general existence assertion for such primes.
Both constructed families have measure $\log\lambda>\log 2$, leaving the ratio on shrinking records and a general quadratic upper bound undecided.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v252 origin](../../claims/Yin_C_G0933_v252.md#origin) | I checked the mathematical comparison and the question about linear loss. |
| [Finding](#finding) | [C933 v252 statement](../../claims/Yin_C_G0933_v252.md#statement) | I checked all hypotheses, (1)–(7), sharpness, normalization, root claims and the unbounded ratio. |
| [Finding](#finding) | [C933 v252 moments](../../claims/Yin_C_G0933_v252.md#moments) | I checked both signs, the inverse matrix, the initial indices and monic division in (8)–(9). |
| [Finding](#finding) | [C933 v252 interval](../../claims/Yin_C_G0933_v252.md#interval) | I checked (10), both directions of (2), endpoint lengths, the scalar case and repeated factors. |
| [Finding](#finding) | [C933 v252 denominator](../../claims/Yin_C_G0933_v252.md#denominator) | I checked the surviving center, scaling, zero determinants, the rational example and optimality. |
| [Finding](#finding) | [C933 v252 depth](../../claims/Yin_C_G0933_v252.md#depth) | I checked (5) at all depths and the two signed determinants giving the exact gcd in (6). |
| [Finding](#finding) | [C933 v252 lift](../../claims/Yin_C_G0933_v252.md#lift) | I checked the integral equations, reflection, derivative, precision and freedom of representatives in (11). |
| [Finding](#finding) | [C933 v252 loss](../../claims/Yin_C_G0933_v252.md#loss) | I checked every size below the degree and both exact valuations in (7). |
| [Finding](#finding) | [C933 v252 roots](../../claims/Yin_C_G0933_v252.md#roots) | I checked simultaneous choices, root location, torsion exclusion, irreducibility and all powered degrees. |
| [Finding](#finding) | [C933 v252 limits](../../claims/Yin_C_G0933_v252.md#limits) | I checked the two blocks, uniformity in the prime, the record limit and the restrictions on both examples. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the normalization and the scope of the intermediate result with the unrestricted question. |
| [Finding](#finding) | [C910 v18](../../claims/Yin_C_G0910_v18.md#statement) | I checked the comparison with (1) through half the degree under the measure and discriminant hypotheses. |
| [Finding](#finding) | [C933 v65 minors](../../claims/Yin_C_G0933_v65.md#statement) | I checked (2) at rank $b$ on the whole root list and the distinction from the fixed-record estimates. |
| [Finding](#finding) | [C933 v65 condensation](../../claims/Yin_C_G0933_v65.md#condensation) | I checked (21), the reversal sign and the BDZ13 arXiv v2 Section 4 reference to (30) on page 8. |
| [Finding](#finding) | [Deletion evidence](Yin_R_G2005_v1.md#finding) | I checked the recorded BDZ13 scope, the cross terms and the relative sign under column reversal. |
| [Finding](#finding) | [C931 v9](../../claims/Yin_C_G0931_v9.md#recurrence) | I checked (6) and uniqueness on overlapping rows in the tail argument. |
| [Finding](#finding) | [HL04](../literature/HL04/readme.md#recurrence) | I checked the method attribution to arXiv v4 Theorem 1.8 and (2.8) on pages 4 and 6–7. |
| [Finding](#finding) | [C1038 v3](../../claims/Yin_C_G1038_v3.md#statement) | I checked exactly the central reduction in (1) used for the rational example. |
| [Finding](#finding) | [C251 v1](../../claims/Yin_C_G0251_v1.md#scalar-period-multiplier-order) | I checked (2) at the original order of a nontorsion algebraic unit for comparison modulo $p$. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability in arXiv v1 Section 1 on pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local Jensen deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the irreducible nonzero-root case of Kronecker's criterion at arXiv v2 printed page 322. |
| [Finding](#finding) | [C904 v49 hypotheses](../../claims/Yin_C_G0904_v49.md#statement) | I checked the nontorsion unit, height, monomial shift and multiplicity convention in (1). |
| [Finding](#finding) | [C904 v49 subspace](../../claims/Yin_C_G0904_v49.md#subspace) | I checked the projection bound (3) for the vanishing fiber. |
| [Finding](#finding) | [C904 v49 box](../../claims/Yin_C_G0904_v49.md#box) | I checked the doubling and scale bounds at full overlap for at most two steps. |
| [Finding](#finding) | [C904 v49 fiber](../../claims/Yin_C_G0904_v49.md#fiber) | I checked the two norm and dimension alternatives leading to (1). |
| [Finding](#finding) | [C904 v49 blocks](../../claims/Yin_C_G0904_v49.md#blocks) | I checked (6) with two intervals, width $L-1$, ambient ratio at most $C+1$ and overlap one. |
| [Finding](#finding) | [C904 v49 review](Yin_R_G0562_v1676.md#finding) | I checked the supporting review at the modular estimate and its moving block specialization. |
| [Finding](#finding) | [C345 v186](../../claims/Yin_C_G0345_v186.md#statement) | I checked (2) for the simultaneous annihilators in the projection argument of C904 v49. |
| [Finding](#finding) | [C904 v47 shifts](../../claims/Yin_C_G0904_v47.md#auxiliary) | I checked the unit triangular minor underlying the index estimate in C904 v49. |
| [Finding](#finding) | [C904 v47 norm](../../claims/Yin_C_G0904_v47.md#depth) | I checked (3) at full overlap, where divisibility already holds on the power basis. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minima in (9) and eventual irreducibility, unit constant term and reciprocity. |
| [Finding](#finding) | [C933 v35 review](Yin_R_G1890_v1.md#finding) | I checked the supporting review at the reduction to even reciprocal records. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the inspection scope on published pages 169–175 and the inapplicable constant endpoint. |
| [Finding](#finding) | [Smy71 theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169 for the nonzero irreducible record. |
