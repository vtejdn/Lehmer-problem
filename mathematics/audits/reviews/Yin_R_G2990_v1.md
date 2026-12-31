---
author: Yin
---

# Independent review of the Mahler gap at fixed differential order and coefficient degree

## Finding

I found no unresolved mathematical gap in (2), its ordinary derivative form or the rational sum assertion (3) of [C1004 v13](../../claims/Yin_C_G1004_v13.md#statement).
I reviewed the entire working candidate for Sheng Yin at 2026-12-30T23:52 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
The candidate had SHA-256 `B0C9F82378C0E0BCFCE5497B338EA73552E221850F01EAA2D6A5E08AF3797A74`.
The assignment included earlier adoption notices and specific questions to test.
I formed my first findings from the candidate and the necessary mathematical bodies with assessment histories withheld.
I then compared the relevant input decisions, earlier findings and local source checks.
I used no development dialogue, author defense or concurrent review of v13.

### The two bounds and the reduction of multiplicities

Failure gives a sequence of positive measures tending to zero since the leading coefficient of a nonzero integer polynomial has modulus at least one.
The minimum in v13 ranges over orders admitting such a sequence for some fixed coefficient degree bound.
A smaller order on an infinite subsequence with any new fixed degree bound contradicts this minimum.
A nonzero multiplication cannot annihilate a nonzero polynomial.

Removing $z^v$ shifts $\theta$ by the scalar $v$ and preserves the top coefficient.
The endpoint moduli are eventually one since each is bounded by $e^{m(P)}$ and the constant term is now nonzero.
At a root $x$ of multiplicity $a\ge r$ the coefficient of $(z-x)^{a-r}$ in $\theta^rP$ is $x^r a!/(a-r)!$ times the first nonzero local coefficient of $P$.
Hence every such root is a zero of the nonzero $A_r$, including when $a=r$.
Multiplicity is constant on a conjugacy class, so all removed irreducibles have degree at most $h$.
Gauss's lemma and the unit endpoints give integral factors with unit endpoints.
Additivity and nonnegativity bound each factor's measure by $m(P)$, and (4) leaves only finitely many choices of bounded degree.
Eventually each removed factor has measure zero, regardless of its exponent.

The radical $D_0$ of the removed part has degree at most $h$.
In differentiating a coefficient with denominator $D_0^i$, the numerator degree increases by at most $\deg D_0$ when the denominator becomes $D_0^{i+1}$.
The same bound holds for multiplication by the logarithmic derivative, including arbitrary residues.
Clearing by $D_0^r$ leaves top coefficient $D_0^r A_r$ and degree bound $(r+1)h$.
The remaining degrees tend to infinity by (4), ruling out $r=1$ since no roots would remain.
The argument allows $h=0$, and removing the initial monomial already excludes a sequence of monomials.

### Uniform estimates and the initial relations

I checked v5 (5) with the remaining multiplicity bound $l=r-1$.
For a squarefree layer of $n$ reciprocal roots the ordered off-diagonal distances multiply to the modulus of a nonzero integral discriminant.
At $\rho=1-1/N$ reflection and smoothing cost at most $2(n-1)m(P)+n(n-1)|\log\rho|/2$ off the diagonal and $n\log N$ on it.
Cauchy–Schwarz across the layers bounds the weighted square sum of the reflected moments by $O_l(N\log N)$.
The circle expansion bounds the logarithm of the maximum by $O_l(\sqrt{N\log N}\sqrt{\log N})$, so Fourier extraction gives $\log\|P\|_1\le\log(N+1)+O_l(\sqrt N\log N)=o(N)$.
This uses no condition on the linear operator coefficient in v5.
Restoring exterior powers costs at most $2j m(P)e^{j m(P)}$ at index $j$, giving the fixed-index estimate for $\theta P/P$ even at $m(P)\le1/4$.

For v10 the two averages of disk fractions have real part at least $1/2$ and value one at zero when nonempty.
Taking principal square roots, circle means and boundary limits gives a half moment at most $1+2\sqrt2$ for the normalized logarithmic derivative, with repeated and zero roots counted.
Thus the positive logarithmic integral for $Y/P$ costs $O(\log N)$ for each bounded operator applied to the original $P$.
Removing $z^q$ preserves the boundary modulus.
In the Poisson formula the numerator correction is subtracted and the interior zeros of $P$ have total depth $m(P)$ and distance at least $e^{-1/4}-1/2$ from the half disk.
The reflected Fourier formula includes boundary roots by square summability.
Cauchy's estimate gives $2^jN^A$ at every shifted index $j$ with one exponent independent of $q$.
The centered recurrence adds at most a factor $J+O_{J,l}(\sqrt{N\log N})$ per derivative on the coefficient sum through each fixed $J$.
Division by $P$ preserves integrality, so v11 (1) holds with the same $A$ for all fixed windows and derivative counts for this product.

In the elimination in v10 every nonzero multiplier at the least occupied index is the first nonzero coefficient of its row output.
The estimate can be applied again to the updated integer operators with a larger fixed exponent.
At most $(r+1)(h+1)$ pivots occur for the equation with coefficient degree bound $h$.
Each update is invertible over the rationals and the retained outputs have distinct initial indices.
Thus a complex dependence supplies a polynomially bounded integer one even after arbitrarily long initial cancellations.

In v11 a fixed excess in an exponent permits a slope strictly above $1/2$ with a unique dominant index $j$ below the order.
The centered product rule differentiates the coefficient by $N^{-\sigma}\theta$, so each surviving term at index at least $j$ gains a factor $O(N^{-\delta})$ per substitution for some fixed $0<\delta<\sigma$.
The number $p$ of substitutions is fixed before the window grows.
The unchanged lower columns eliminate the possibly large lower components from the determinant of the change of columns.
The shifts of the normalized polynomial power are independent even on degree drop, so the best coordinate completion has a uniform positive determinant bound by compactness.
With the notation of v11 the full minor exponent is at most $b(A+r-p\delta/(2(j+1)))+o(1)<0$.
This covers $j=0$ and $h=0$.
For each fixed cutoff the integer minors vanish eventually.
Successively taking later positions also enforces the common entry bound $N^{A+r+1}$ on that cutoff.
The fixed column count bounds every required cofactor by $b!N^{b(A+r+1)}$, with a coordinate vector sufficient at rank zero.
This yields one admissible lower order competitor on a subsequence without any estimate uniform in a growing window.

### Two ends and the cost of the row operations

In v12 the minimum $t$ concerns exact annihilators and each $t_i$ concerns increasing excess order on the current input.
Both minima allow further subsequences and any fixed bounds on degrees and polynomial growth.
Each $Y_i$ comes from a bounded product on the original polynomial, so $q_i\le N+O(1)$ and the change to centered powers preserves admissibility.
In right division, multiplying the quotient and remainder by one common denominator on the left gives $(HR_i)Y_i=-(HF_i)B_iY_i$.
The right side has at least the required vanishing because polynomial Euler operators preserve lower support bounds.
A nonzero remainder infinitely often contradicts $t_i$.
Each nonterminal step costs at least one order, and the final product has order exactly $t$ by exact minimality.

Reversal sends $\theta$ to $N-\theta$ and preserves the exact minimum after a bounded Laurent shift.
Eliminating the top coefficient of the two order $t$ products would give a smaller admissible annihilator unless their rows are eventually proportional over $\mathbb Q(z)$.
The normalized factors have bounded Laurent ranges and convergent coefficient vectors by v11.
Each positive differentiation of a coefficient in their composition contributes an inverse power of $N$ against bounded derivatives.
Every two by two minor of the symbol rows vanishes before taking limits and hence also in the limit.
The two leading coefficients are nonzero products in the Laurent polynomial ring.
Division in the rational function field cancels them, including the reflected sign $(-1)^t$, without requiring convergence of the proportionality factors or evaluation at their poles.
Thus (5) of v12 equates the sums of the orders at coincident indices.
The two initial indices give roots at zero and one after reflection, each of positive multiplicity, so every $s_j<t$.

The strict cutoffs before the first occurrence of a center give orders $a,b$ with $a+b=t-s_j$.
Distinct row orders give dimensions $t-a,t-b$ even for empty products, so the intersection has dimension at least $s_j$.
Solving for both expressions at once controls all multipliers.
For example, rational presentations with degrees at most $H$ and integer coefficient lengths at most $N^C$ admit sums, products, defined quotients and Euler derivatives with degrees at most $2H$ and lengths at most $2(H+1)N^{2C}$.
Only boundedly many such operations are needed in right division, minors, changes of basis and differentiation.
A single left multiplier per row clears both expressions and any Laurent shifts.
This step matters because a rational function of bounded degree can have an infinite series at zero.
After clearing, the forward lower support bound persists and the reflected upper bound grows by $O(1)$.

If the chosen $t$ rows are dependent, minors give at least one nonzero relation with bounded presentations.
Separated supports then force the output of each participating group to vanish separately.
Within that group independence gives a nonzero row of order below $t$, impossible infinitely often.
Expanding the identity gives $D$ of bounded degree and polynomial height, and the extreme exponents of $DP$ force both endpoint groups to occur.
Reducing $\theta T$ by a left multiple of the annihilator and expanding in the full basis gives the same exclusion of every other group after clearing, including groups unused by the identity.
The $s_j+1$ derivative rows of $Z_j$ in $s_j$ coordinates now give a nonzero equation by bounded minors even if some derivative vanishes.

### Common division and all places

Let $G$ be the common divisor removed in v13, including content.
Its degree is bounded by the original multiplier degree.
Both extreme exponents of each product add, so division moves the ends by bounded amounts and keeps distinct bands disjoint.
A common coefficient prime of the reduced $D$, or a factor $z$, would divide every block separately and contradict maximality of $G$.
Removing an initial monomial from the original multiplier if necessary, the circle mean bounds its measure by the logarithm of its length.
Additivity and (4) therefore preserve the polynomial length bound for the reduced $D$ and also give it for $G$.
For a block equation of order $u$ and degree bound $H$, conjugation by $G$ and clearing by $G^u$ give degree at most $H+u\deg G$ with nonzero top coefficient $G^u A_u$.
The resulting degree bound is independent of the block position and width.
No height bound in terms of the possibly much smaller degree of the first block is needed for the minimum in v13.

Disjointness gives (7) for the reduced blocks.
At a root $\xi$ of the reduced multiplier, simultaneous vanishing of every block would give a common primitive minimal polynomial by Gauss's lemma.
The last nonvanishing block therefore exists and at least one earlier block also has nonzero value since $\xi\ne0$.
This choice works at every place.
For $|\xi|_v>1$ every earlier term after division loses at least $cN$ powers against a cost of at most $w$.
For $|\xi|_v\le1$ direct evaluation suffices.
Integrality and the ultrametric inequality give unit cost at finite places and the archimedean weights sum to one.

For $a=B_{j_*}(\xi)\ne0$, subtracting the height formulas for $a$ and $a^{-1}$ gives the product formula used here.
Their primitive polynomials are reversals up to sign with equal measure, and field invariance permits both formulas in $\mathbb Q(\xi)$ even for a proper subfield value.
Thus (8) bounds every root height by the same $o(1)$ since $cN-w$ is eventually at least $cN/2$.
The degree bound converts this to uniformly vanishing total minimal polynomial measures, which are eventually zero by (4).
Primitivity excludes a residual scalar contribution even for constant $D$, so repetitions cause no loss in $m(D)=0$.
The test $2z-1$ illustrates the need for the finite places since its root has height $\log 2$ entirely from the place above two.
In the identity $(2z-1)\sum_{j=0}^{n-1}(2z)^j=2^nz^n-1$ the separated blocks pay $n\log 2$ in logarithmic length, violating (7).

### Extraction and multiplicities at both ends

I checked the extraction in C345 v335 for $DP$, allowing reducible inputs.
The local certificate of v334 applies to the primitive quotient of the occupied rows after removing their common Laurent factor.
The finite cover fixes the gap and width allowance independently of the centers and coefficients.
The two endpoint rows are distinct and the first row uses at most $k-1$ original intervals.
The quotient width cannot increase and its diagonal measure is no larger than the original measure.
Each torsion factor has a unique lowest fast term with a unit Laurent coefficient since $|v\cdot q|>Jd$.
Thus the entire removed gcd occurs in the first row up to a unit.
With $J=2L+4$ and $|c|\le2d$, the specialized step exceeds $L$ times the first row degree.
Orienting the steps positively leaves zero overall shift by the nonzero constant terms.
Fast coordinate widths add with multiplicities, so their sum bounds the total totient cost since every fast vector is nonzero and integral.
Induction on the remaining intervals gives (1) with a fixed cost.
The choice $W=\max(1,w)$ suffices throughout this use.

For $L=1$ the degree of $Q$ is $o(N)$ and the number of factors and their individual totients are bounded.
After extraction of the finitely many step ratios, the factors of vanishing ratio add only $o(N)$ degree to $Q_0$ in total.
All remaining steps exceed a common positive multiple of $N$.
This leaves a gap after the constant term and before the leading term of their product, with unit coefficients at both extremes.
An empty remaining product would force $\deg(DP)=o(N)$ despite $\deg(DP)=N+O(1)$.
Taking the cutoff as a fraction of $N$ smaller than both $\lambda_2$ and $1-\lambda_{k-1}$ identifies $Z_1=\pm Q_0$ and $Z_k=\pm z^{\deg(DP)-\deg Q_0}Q_0$ for large indices.
Each end therefore contains every noncyclotomic factor with its full multiplicity.
Cyclotomic multiplicities can increase in the complete product.
In particular $m(Z_1)=m(P)>0$ along the shrinking sequence, contradicting minimality by the lower order equation already obtained.

As a test, $(1+z^a)^2(1+z^{2a^2})$ for integers $a\to\infty$ has six exponents separated by gaps tending to infinity.
For any fixed coefficient degree bound the translates are eventually disjoint, so each polynomial in the exponent belonging to a coefficient shift must vanish at all six exponents.
The least possible order is six, attained by the product of the six linear Euler factors.
Three exponents coalesce at each normalized endpoint, and the two blocks contain the same squared factor after shifting.
Its zero measure is consistent with the assertion and tests the need to retain sublinear steps in $Q_0$.

### Corollaries and scope of evidence

Multiplication by $z^r$ turns the $i$-th ordinary derivative term into its falling factorial in $\theta$ with coefficient $z^{r-i}A_i$.
The highest present term survives and the degree is at most $h+r$.
For rational summands the order at zero contributes a constant to the Euler logarithmic derivative.
The recursion in v13 then gives column degree at most $sj$.
The column of ones ensures positive rank, and the extra column gives a nonzero signed minor vector valid on every row even for dependent summands.
Restoring $V^j$ adds the missing index to the degree sum, giving at most $sr(r+1)/2$ including $s=0$.
The resulting common equation passes to the nonzero integral sum through all cancellations.

I found the local source evidence sufficient for the uses below.
Den09 v1 supplies the total measure convention and Hay59 supplies the centered circle formula with boundary zeros through the proof and corollary (1.2) despite the defective electronic theorem display.
I used Hun74, Lemma III.6.11, for contents and Smy08 v2 for the normalized height with finite places and field extension.
The questioned height sentence in Den09 and the resultant assertion in Smy08 play no role.
I did not inspect the original publications anew.
For C1004 v3, v5, v7, v10, v11 and v12 I verified that the bytes ending at the last mathematical line match the hashes in their respective reviews.
I relied on the reviewed local certificate of C345 v334 at its stated scope without repeating its underlying analytic and partial-degree proofs.
The excess of unknowns over coefficient positions in v3 is $r(h+1)-N$, so that count supplies no fixed pair for all degrees.
This intermediate review gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v13](../../claims/Yin_C_G1004_v13.md#statement) | I checked the quantifiers for nonzero integer polynomials and both corollaries. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v13.md#origin) | I distinguished the earlier reciprocal result from the present proof. |
| [Finding](#finding) | [Order and multiplicities](../../claims/Yin_C_G1004_v13.md#reduction) | I checked minimization, endpoint normalization, removal of whole factors and (5). |
| [Finding](#finding) | [Common division](../../claims/Yin_C_G1004_v13.md#division) | I checked the application of v12, content and support after division, the smaller equations and (7). |
| [Finding](#finding) | [Height](../../claims/Yin_C_G1004_v13.md#places) | I checked every valuation, the common nonzero block value, the uniform estimate (8) and primitivity. |
| [Finding](#finding) | [First interval](../../claims/Yin_C_G1004_v13.md#first) | I checked (9), all step scales, endpoint multiplicities and the contradiction at lower order. |
| [Finding](#finding) | [Other representations](../../claims/Yin_C_G1004_v13.md#ordinary) | I checked the falling factorials, the rational matrix at all ranks and both degree bounds. |
| [Finding](#finding) | [C1004 v5](../../claims/Yin_C_G1004_v5.md#statement) | I checked the hypotheses for (5) alone after a possible sign change. |
| [Finding](#finding) | [Layer estimates](../../claims/Yin_C_G1004_v5.md#moments) | I checked the discriminants, smoothing and fixed-index estimate used also in v10. |
| [Finding](#finding) | [C1004 v10](../../claims/Yin_C_G1004_v10.md#statement) | I checked (2) on successive products and (3) for the supplied complex equation. |
| [Finding](#finding) | [Moving index](../../claims/Yin_C_G1004_v10.md#height) | I checked the logarithmic integral, Poisson signs and uniform coefficient extraction. |
| [Finding](#finding) | [Centered derivatives](../../claims/Yin_C_G1004_v10.md#centered) | I checked the recurrence and the common exponent at fixed windows. |
| [Finding](#finding) | [Integer basis](../../claims/Yin_C_G1004_v10.md#elimination) | I checked each pivot cost and the bounded number of updates. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment calculation with multiplicities for v10. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected logarithm and the boundary Fourier limit for v10. |
| [Finding](#finding) | [C1004 v11](../../claims/Yin_C_G1004_v11.md#statement) | I checked the subsequence hypothesis and normalized limit (4). |
| [Finding](#finding) | [Dominant index](../../claims/Yin_C_G1004_v11.md#scale) | I checked strict separation above slope one half. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G1004_v11.md#iteration) | I checked the centered product rule and decay at the high indices. |
| [Finding](#finding) | [Determinants](../../claims/Yin_C_G1004_v11.md#minors) | I checked the compact completion bound and negative exponent for each fixed cutoff. |
| [Finding](#finding) | [Growing windows](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the common polynomial bound on a lower order competitor. |
| [Finding](#finding) | [C1004 v12](../../claims/Yin_C_G1004_v12.md#statement) | I checked the hypotheses and the support, multiplier and order conclusions of (2). |
| [Finding](#finding) | [Exact minimum](../../claims/Yin_C_G1004_v12.md#operators) | I checked admissible presentations, proportionality and reversal. |
| [Finding](#finding) | [Right division](../../claims/Yin_C_G1004_v12.md#factor) | I checked the initial minima, vanishing of the remainders and order sum. |
| [Finding](#finding) | [Limiting roots](../../claims/Yin_C_G1004_v12.md#symbols) | I checked the Laurent minors and multiplicities in (5). |
| [Finding](#finding) | [Intersection rows](../../claims/Yin_C_G1004_v12.md#spaces) | I checked strict cutoffs, dimensions and simultaneous clearing of both expressions. |
| [Finding](#finding) | [Derivative equations](../../claims/Yin_C_G1004_v12.md#basis) | I checked independence, endpoint survival, separation after clearing and bounded smaller orders. |
| [Finding](#finding) | [C345 v335](../../claims/Yin_C_G0345_v335.md#statement) | I checked the fixed threshold for reducible inputs at positive width and the cost in (1). |
| [Finding](#finding) | [Interval assignment](../../claims/Yin_C_G0345_v335.md#input) | I checked that the first occupied row uses fewer original intervals. |
| [Finding](#finding) | [Extreme term](../../claims/Yin_C_G0345_v335.md#torsion) | I checked recovery of the entire common factor, widths and signs. |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G0345_v335.md#induction) | I checked the cumulative totient bound and convolution at both extremes. |
| [Finding](#finding) | [C345 v334](../../claims/Yin_C_G0345_v334.md#statement) | I checked the scope of the certificate for moving primitive rows. |
| [Finding](#finding) | [Finite tests](../../claims/Yin_C_G0345_v334.md#clipped) | I checked the character box in (9) and the use of (11) in (17). |
| [Finding](#finding) | [Local alternative](../../claims/Yin_C_G0345_v334.md#certificate) | I checked the primitive quotient hypotheses and the prescribed separation margin. |
| [Finding](#finding) | [Finite cover](../../claims/Yin_C_G0345_v334.md#cover) | I checked the order of the finite choices and uniformity over centers. |
| [Finding](#finding) | [Support assignment](../../claims/Yin_C_G0345_v334.md#application) | I checked endpoint representatives, rounding and separation of the occupied rows. |
| [Finding](#finding) | [C1004 v7](../../claims/Yin_C_G1004_v7.md#statement) | I checked the extent of the order three comparison only. |
| [Finding](#finding) | [Three summands](../../claims/Yin_C_G1004_v7.md#sums) | I checked the minor construction extended directly in v13. |
| [Finding](#finding) | [C1004 v3](../../claims/Yin_C_G1004_v3.md#width) | I checked the strict dimension inequality used to explain the limitation. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, leading coefficient and multiplicities in Section 1 of v1. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked content multiplicativity over the integers in Lemma III.6.11 for factors and divisibility. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula in Part I, Section 1.2 after removing any initial power of the variable. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, local degrees, finite absolute values and field invariance. |
| [Finding](#finding) | [Smy08 scope](../literature/Smy08/Yin_U001.md#smy08-u001) | I checked the inspection limits and the zero-width convention in v335, which v13 avoids. |
| [Finding](#finding) | [R562 v334](Yin_R_G0562_v334.md#effective-interval-mahler-gap-review) | I checked the coverage of the finite comparison and arithmetic certificate reused here. |
| [Finding](#finding) | [R562 v335](Yin_R_G0562_v335.md#short-interval-factorization-review) | I compared the certificate application, induction and endpoint multiplicity checks. |
| [Finding](#finding) | [R2972](Yin_R_G2972_v1.md#finding) | I compared the layer estimate and the polynomial hypotheses sufficient for v5 (5). |
| [Finding](#finding) | [R2973](Yin_R_G2973_v1.md#finding) | I compared the coefficient count in v3. |
| [Finding](#finding) | [R2977](Yin_R_G2977_v1.md#finding) | I compared the ranks and degrees in the v7 minor construction. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I compared the moving coefficient and elimination checks in v10. |
| [Finding](#finding) | [R2986](Yin_R_G2986_v1.md#finding) | I compared the minor and diagonal arguments in v11. |
| [Finding](#finding) | [R2987](Yin_R_G2987_v1.md#finding) | I compared the two minima, multiplicities and derivative closure in v12. |
