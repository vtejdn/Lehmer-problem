---
author: Yin
---

# Bounded length multiples from differential equations at bounded total measure

## Finding

I found no mathematical gap in the full argument of [C1004 v14](../../claims/Yin_C_G1004_v14.md#statement) at the source scope specified below.
The bound in (2) retains all the nontorsion multiplicities.
The divisor gap uses the additional factorization input in C345 v1004.
The equivalence concerns families of primitive integer polynomials without zero or torsion roots and allows different multiples of unrestricted degree.

I completed this intermediate proof review for Sheng Yin (Yin) at 2026-12-30T23:57 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
The entire working file had SHA-256 `A96A0C9010D4D5C4DD53B7F571C8BC7585449796949DD882683C3BCE2ABAB6C9`.
The assignment supplied the fixed candidate, earlier adoption notices and the points to test.
I formed my initial findings from the mathematical bodies of v14 and its necessary inputs with assessment histories withheld.
I then checked the applicable fixed decisions, local source evidence and the relevant independent findings.
I used no proposer dialogue or defense and made no Task assessment.

### Bounded measure and the two ends

Write $c=P(0)\ne0$ and $N=\deg P$ after the reductions required for the decomposition.
Reversal preserves the circle mean and interchanges the endpoints, so both endpoint moduli lie in $[1,e^H]$.
In particular $\sum_{|x|<1}\log(1/|x|)=m(P)-\log|c|\le H$, counting multiplicities.
This is also the total exterior logarithmic mass of the reciprocal roots.

Each squarefree layer of the reversal consists of full conjugacy classes, since every primitive irreducible is separable and has constant multiplicity on its roots.
The primitive layer polynomial divides the reversal over the integers and has measure at most $H$ by additivity and nonnegativity.
For a layer of size $n$ and leading coefficient $a$, the product of distances over ordered pairs of distinct roots equals $|\operatorname{disc}|/|a|^{2n-2}$.
The discriminant is a nonzero integer, as also follows by dividing the signed resultant with the derivative by the leading coefficient in the universal coefficient ring.
Indeed the resultant determinant has a first column divisible by that coefficient.
A singleton has empty product one.
Thus the loss is at most $2(n-1)H$, and the two normalizing factors in the reflected distance inequality cost at most another $2(n-1)H$.

With $\rho=1-1/N$, smoothing costs at most $n(n-1)|\log\rho|/2$ and the diagonal costs at most $n\log N$.
The absolutely convergent logarithm series and Cauchy–Schwarz across at most $l$ layers give the displayed $l^2$ bound in v14.
At fixed $j$, restoring the exterior powers costs at most $2jH e^{jH}$ by summing the logarithmic depths.
On the circle the prefactor in the reflected product is $|c|\prod_\beta\max(1,|\beta|)=e^{m(P)}$.
The remaining logarithmic series costs $O_{H,l}(\sqrt{N\log N}\sqrt{-\log(1-\rho)})$.
Fourier extraction of $N+1$ coefficients gives the length bound in (3), and the fixed power sums give the quotient bound there.

Every $\theta^aP$ has degree $N$.
The half moment proof counts repeated roots, including at zero, and bounds the normalized integral by $1+2\sqrt2$ using the two disk averages and the exterior constant.
Telescoping almost everywhere therefore gives the positive logarithm estimate of v10 for every bounded operator product used in v12.
Put $R=e^{-H}/2$.
On $|w|\le R$ the Poisson density is at most three and each interior root has $|w-x|\ge R$.
Its correction in v10 (5) is at most $(1-|x|^2)/(2R^2)\le R^{-2}\log(1/|x|)$.
Boundary zeros contribute integrable logarithms and zero correction.
The numerator correction is subtracted and the denominator costs at most $H/R^2$.
Removing $z^q$ leaves the boundary modulus unchanged, so Cauchy's estimate for $z^{-q}Y/P$ gives $R^{-j}N^C$ with $C$ independent of the window.
The first occupied coefficient of $Y$ costs at most $|c|N^C$.

At each pivot the nonzero multipliers are first occupied coefficients of integral outputs.
The least order choice ensures this even after cancellations.
A fixed number of invertible rational row operations with these integer multipliers preserves polynomial bounds on the operators.
The zero outputs give the entire relation space since the retained outputs have distinct initial orders.
Thus a complex equation supplies an integer equation of polynomial size.
For $F_i=z^{-q}(\theta-q)^iY/P$, the identity $F_{i+1}=\theta F_i+(\theta P/P)F_i$ costs at most $J+O_{H,l,J}(\sqrt{N\log N})$ per step through any fixed index $J$.

### Integrality in v11 and transfer to v12

The series $P(cz)/c$ has constant term one and integral higher coefficients.
The coefficient of $z^{q+t}$ in $c^{-q}Y(cz)$ is $c^t[z^{q+t}]Y$ for $t\ge0$, with no earlier terms.
Since $\theta$ commutes with substitution, the transformed quotient for index $i$ is exactly $cF_i(cz)$.
Thus each fixed window costs at most $e^{(J+1)H}$, independently of $q$, and the transformed coefficients are integral.
The factor may depend on $J$ because v11 takes each cutoff fixed before extracting the subsequence of increasing cutoffs.
In particular its minor exponent remains negative with the same initial exponent $C$.

For an operator of coefficient degree at most $d$, changing $A_i(z)$ to $A_i(cz)$ changes each nonzero norm by a factor in $[1,e^{dH}]$.
The inverse substitution followed by multiplication by $c^d$ likewise preserves integral polynomial bounds.
In both directions the excess order is unchanged, also for zero output.
Hence minimality over all further subsequences transfers, including competitors with different fixed bounds.
Estimate (3) of v11 returns to the original operator, where normalization and selection of the original leading vector give (4) of v11.
All measure estimates, exact divisions and comparisons of the two ends use the original polynomials and their reversals.
No bound on the measure of $P(cz)/c$ enters.

In v12 the orders $q_i$ are at most $N+O(1)$, so centering preserves polynomial bounds in both directions.
In right division a common left denominator makes the remainder output a polynomial operator applied to the initial residual up to sign.
Its order cannot decrease, so a nonzero remainder recurring infinitely often would violate initial minimality.
Each step lowers the remaining order, and the final product has the global minimum order $t$.
Reversal sends $\theta$ to $N-\theta$ and preserves that minimum.
The two full products are eventually proportional since leading term elimination would otherwise lower $t$.
Every derivative of a coefficient in normalized composition carries a compensating inverse power of $N$.
The vanishing minors thus pass to the limits, whose leading coefficients are nonzero.
The common multiset counts coincident indices with their summed orders and contains both endpoints since both starting indices are zero.

At a distinct point of multiplicity $s_j$, the preceding orders $a,b$ from the two ends satisfy $a+b=t-s_j$.
The spaces of dimensions $t-a,t-b$ therefore have intersection dimension at least $s_j$.
Fixed size minors give bounded presentations for both expressions, so clearing denominators shifts the support bounds by at most a constant.
Any dependence among the chosen rows with these bounds would vanish separately on each separated group and contradict $t$ by independence within that group.
The same separation after reducing $\theta T$ by the exact operator keeps differentiation within each group.
This gives a basis expression for the identity and an equation of order at most $s_j<t$ from $s_j+1$ iterates in each retained group.
The extreme exponents of $DP$ force both endpoint groups to survive.
This proves (4) of v14 with the bounds needed for induction.

### Removing the multiplier

Disjointness makes each $Z_i$ divisible coefficientwise by the content of $D$.
Removing the common primitive polynomial divisor then preserves integrality by Gauss's lemma.
Additivity of degree and least exponent preserves the support intervals, and the bounded degree length estimate preserves polynomial size for the remaining $D$.
A power of $z$ dividing $D$ divides every group, so the new $D$ has no zero root.
Conjugation by the removed factor $V$ sends $\theta$ to $\theta+\theta V/V$ with leading coefficient one.
The product rule shows inductively that the $i$th iterate needs at most the $i$th power of a denominator for $\theta V/V$ and has bounded numerator degrees for bounded $i$ and bounded rational degrees.

For each root $x$ of the remaining $D$, a common zero of all $B_i$ would restore its primitive minimal polynomial to the gcd.
The largest index $j$ with $B_j(x)\ne0$ therefore exists and is the same at every place of $K=\mathbb Q(x)$.
At least one earlier term is nonzero by the identity at $x$.
If $|x|_v>1$, each earlier term divided by $x^{n_j}$ costs at most $|x|_v^{w-c_0N}$ times its coefficient length at infinity.
At a finite place integrality bounds every coefficient by one, and both sums take the ultrametric bound with no term count cost.
For $|x|_v\le1$ the direct estimate gives the same constants and zero growth term.
The archimedean weights $[K_v:\mathbb Q_v]/[K:\mathbb Q]$ sum to one.
The product formula for $B_j(x)$ therefore gives
$$
(c_0N-w)h_{\rm abs}(x)\le\log(k\max_i\ell(B_i))=o(N).
$$
Here the last equality follows from disjointness, (3) and the polynomial length of $D$.
This height includes the finite primes accounting for a nonmonic minimal polynomial.
The degrees are bounded, so the primitive factor measures tend uniformly to zero.
Finiteness at bounded degree and measure at most one forces eventual zero measure for every factor.
Primitivity excludes a residual content cost, also for constant $D$.

### Integral rows and bounded diagonal measure

Dividing a rational basis by a common denominator makes the new coordinates of the $\lambda_i$ integral while preserving rational independence of the basis elements.
Rounding changes each shift by $O(1)$.
After removal of the full Laurent gcd $g$, normalized to least exponent zero, each row retains its least exponent and loses $\deg g$ from its greatest exponent.
The quotient list is integral with unit gcd, hence has no common complex zero away from zero.
The diagonal $DP/g$ is nonzero and integral as a Laurent polynomial.
Its measure and $m(g)$ are both nonnegative and their sum is $m(P)\le H$.

I checked the model argument in C345 v333 through the end of its diagonal estimate.
For fixed clipping level $u$, the real coordinate maximum never vanishes.
The squared quotient has $O(d_N)$ monotonicity pieces at each fast phase, counting crossings of the active coordinate and the clipping level and ignoring identities.
Uniform Fejér approximation in the fast phases leaves finitely many nonconstant modes, each with $|h\cdot q_N|\gg_h N$.
The slow variation bound and integration by parts make their contributions tend to zero.
The independent clipping loss is $O(u^{1/(k-1)})$ by separation on a fixed integer line and the derivative sublevel estimate.

For the diagonal, the realified rows recover the original rows and have Gaussian integer coefficients.
After a common shift the phase sums have a nonzero cross-resultant since their coordinate forms have no common zero.
Its nonnegative logarithmic mean gives the energy bound of v332 with $O(d_N(1+I_N))$, where $I_N$ is the independent mean of the primitive list.
Indeed successive extraction in the fast variables costs at most $2^{\sum_j w_j}$ for the fixed coordinate widths $w_j$, so the mean log maximum of the real coordinates is at most $I_N+O(1)$.
Nonzero intermediate coefficient polynomials vanish only on null sets and the logarithms are integrable.

The v332 cover has $M_i=d_N r_i$ bounded below, $\sum_i M_i^2=O(d_N(1+I_N))$ and local zero mass $O(M_i)$.
Thus $Nr_i$ tends uniformly to infinity.
The common real normalization and threshold counts flag $O(M_i)$ grid intervals on each counting arc, since the lowest order at which a derivative violates its threshold forces monotone change of the preceding bounded quantity at speed at least a constant times $N$.
The normalized frequencies converge to distinct real numbers.
The inverse Vandermonde bound and freezing the ratios on the remaining intervals give the same sublevel exponent without any common period assumption.
The flagged blocks have total length $O(M_i/N)$ and enough good points for the second disk normalization.
On a block of length $l'$ the phase growth in logarithm is $O(Nl')=O(M_i)$ for either sign of frequency.
The disk estimate therefore costs $O(M_i l')$ per block.
Constant rows admit the fixed coefficient estimate directly.
At $u=1/2$ this gives
$$
 I_N\le m(DP/g)+O(1)+O(d_N/N)I_N .
$$
Absorption bounds $I_N$ on the subsequence before any arithmetic application of v333.
The only diagonal measure hypothesis here is boundedness.

The same fast coefficient estimate bounds the integral of the log maximum of the quotient rows by $I_N+O(1)$.
Restoring $g$ adds $m(g)$ and restoring the monomial shifts costs zero.
Each original row has nonnegative measure and its log modulus is bounded above by that log maximum.
This proves (5), and the triangle inequality gives (6) with the added $\log k$.

### Induction and the reduced denominator

The least failing order ranges over all fixed coefficient degree and measure bounds.
A sequence of diverging minimum lengths retains that divergence on every infinite subsequence.
Removal of content and $z^v$ preserves the nontorsion part, with $\theta+v$ after division.
A smaller actual order occurring infinitely often would contradict the choice of $r$, since order zero is impossible.
At a nonzero root $x$ of multiplicity $m\ge r$, the leading derivative has order $m-r$ with nonzero leading factor $x^r m!/(m-r)!$ multiplying the first local coefficient.
Every lower derivative has larger order, so $A_r$ vanishes there.
These points form complete conjugacy classes of total size at most $h$ even for complex $A_r$.

The corresponding primitive factors belong to a finite set by bounded degree and measure.
Each nontorsion factor $f$ in that set has positive measure by the integer measure-one criterion, so its exponent is at most $H/m(f)$.
The product of the removed nontorsion factors with their full multiplicities has bounded length, with the empty product allowed.
For all removed roots, including cyclotomic roots with unbounded multiplicities, $\theta V/V$ has a denominator dividing the product of the distinct linear factors.
The preceding conjugation calculation gives bounded degrees and retains the top order independently of the multiplicities.
By submultiplicativity the remaining minimum length still diverges, excluding $r=1$.
Finiteness in bounded degree gives $N\to\infty$ for the remaining sequence and its root multiplicities are at most $r-1$.

Use the uncancelled pair $(Z_1,DP)$ over $\mathbb Q$.
At each prime its log coefficient maximum is minus the minimum coefficient valuation times $\log p$, hence nonpositive and zero outside finitely many primes.
The archimedean contribution is bounded by (6).
In C904 v309 take one embedding and $b=1$ with any fixed nonnegative height bound on this subsequence.
The primitive product $T$ divides the reduced denominator over $\mathbb Q$.
This uses the divisor condition (1) directly and allows partial cancellation at a root.

I checked the one-variable presentation behind (2) there.
Division by the common analytic denominator acts triangularly on the first independent rows, multiplying each maximal minor by $e^{-pL}$ at rank $p$ and archimedean mean $L$.
At a finite prime the minor costs at most the $p$th power of the joint coefficient maximum.
The translate selection uses mass at most two and leaves at least a quarter of the rows small under full column rank, contradicting the product formula lower bound with the stated choice of $\epsilon$.
The signed minors therefore give a bounded term relation with bounded projective coefficient height.
Writing $Z_1/(DP)=U/V$ in that relation, the reduced denominator divides $V$ by coprimality.
Over $\mathbb Q$ scaling to a primitive integer vector makes every finite coefficient maximum one, so bounded projective height and term count bound the length.
Gauss's lemma gives integral Laurent divisibility, and a common shift clears negative powers without changing length.
For $T=1$ the unit suffices.

The smaller order equation and (5) let minimality apply to $Z_1$ with whatever fixed bounds are obtained on the subsequence.
Since $m(D)=0$, for each nontorsion prime $f$ of the remaining $P$ the exponent in $T$ is $(\operatorname{ord}_fP-\operatorname{ord}_fZ_1)_+$.
Adding $\operatorname{ord}_fZ_1^\circ$ gives at least $\operatorname{ord}_fP$, even for repeated or partly cancelled factors.
Multiplying the two nonzero bounded length multiples contradicts divergence.
This subsequence contradiction establishes a uniform existential bound for each original triple $(r,h,H)$.

### Divisors, source limits and families

For a nonzero integer divisor $Q$ of the original $P$, its primitive nontorsion part $Q^\circ$ divides $W^\circ$ over the rational Laurent ring, including multiplicities.
Take $L=\max(2,\lceil B\rceil)$ in C345 v1004.
Its (1) supplies binomials of measure zero with bounded product length after multiplication by $Q^\circ$.
For a nonunit $Q^\circ$, the resulting whole integer polynomial after a monomial shift has positive measure and bounded term count, as required in the use of Dob06 for (2).
The content contributes either zero or at least $\log 2$ and every discarded monomial or cyclotomic factor contributes zero.
Thus $\min(\delta_L,\log 2)$ works also for constant divisors.

I checked the selected decisions and compared the mathematical bodies of C1004 v10, v11, v12, C904 v309 and C345 v1004 with the respective pre-assessment digests in R2985, R2986, R2987, R2861 and R2347.
All five matched.
I checked the model coverage in R562 v333 separately.
I used the local source inspections for the stated conventions and established inputs, including the centered formula and proof passage of Hay59 despite its electronic display issue.

For the gap I accept the assembled evidence in R2347 at the scope of C345 v1004.
The first assertion of Nguyen-Dang's Theorem A on page 2 of Hexagon 2612.05226v1 applies over $\mathbb Q$ to each fixed irreducible Laurent parent free of torsion factors.
It allows nonprimitive columns of sufficiently large shortest relation length and removes torsion after evaluation.
The exceptional restrictions lower the number of source variables and the bounded integer length gives only finitely many initial coefficient lists.
No uniform source threshold for varying parents is assumed.
The section 7 inspection is conditional on the earlier estimates.
The combined evidence includes the closed-disc argument of C940 v1 for (3.11) and retains the reported external kernel checks and correspondence of the solution export with the pinned Ser26 declarations for the two-step Witt input.
The local reference traversal supplies no type checking.
I did not re-audit the original publications, compile the formal sources or repeat kernel checks.
Neither (2) of v14 nor the family equivalence uses the gap conclusion of C904 v309.

For a common length bound $B_0\ge1$, each integral multiple has at most $\lfloor B_0\rfloor$ occupied exponents.
The product of $\theta-j$ over those exponents kills it term by term, with coefficient degree zero and measure at most $\log B_0$ for the multiple.
Conversely a primitive member with no zero or torsion roots divides the nontorsion part of its supplied multiple by unique factorization and primitivity.
Equation (2) then gives the common length bound.
This includes primitive constants and allows varying equations and multiples.
Each premise requires one witness per member with bounds common to the family and leaves the degrees of the multiples unrestricted.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v14.md#origin) | I checked the proposed use of bounded measure for the entire multiple, including any extra factors. |
| [Finding](#finding) | [C1004 v14 statement](../../claims/Yin_C_G1004_v14.md#statement) | I checked (1), (2), the divisor gap and both quantifiers for families. |
| [Finding](#finding) | [Bounded measure](../../claims/Yin_C_G1004_v14.md#bounds) | I checked (3), the substitution in v11 only and the extension of v12 to (4). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G1004_v14.md#multiplier) | I checked division, differential order, all local costs and eventual zero measure. |
| [Finding](#finding) | [Rows](../../claims/Yin_C_G1004_v14.md#rows) | I checked the primitive list, bounded diagonal measure and (5)–(6). |
| [Finding](#finding) | [Induction](../../claims/Yin_C_G1004_v14.md#induction) | I checked high multiplicities, the least order and the full reduced denominator. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G1004_v14.md#consequences) | I checked content, the divisor theorem and the precise equivalence. |
| [Finding](#finding) | [C1004 v5 layers](../../claims/Yin_C_G1004_v5.md#moments) | I checked reflected distances, fixed powers and the circle maximum for the modified layers. |
| [Finding](#finding) | [C1004 v10 hypotheses](../../claims/Yin_C_G1004_v10.md#statement) | I identified the endpoint and measure restrictions that require new estimates. |
| [Finding](#finding) | [C1004 v10 logarithms](../../claims/Yin_C_G1004_v10.md#height) | I checked (4) and (5) on the smaller disk with the interior root cost. |
| [Finding](#finding) | [C1004 v10 elimination](../../claims/Yin_C_G1004_v10.md#elimination) | I checked polynomial size of all pivot multipliers in the original integral rows. |
| [Finding](#finding) | [C1004 v10 recurrence](../../claims/Yin_C_G1004_v10.md#centered) | I checked the common exponent before imposing integrality in v11. |
| [Finding](#finding) | [C904 v337 half moment](../../claims/Yin_C_G0904_v337.md#derivative) | I checked both disk averages with repeated roots. |
| [Finding](#finding) | [C904 v334 linear factors](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked Poisson averaging up to boundary zeros. |
| [Finding](#finding) | [C1004 v11 hypotheses and limits](../../claims/Yin_C_G1004_v11.md#statement) | I checked (1)–(4) under the reversible substitution for moving initial orders. |
| [Finding](#finding) | [C1004 v11 minors](../../claims/Yin_C_G1004_v11.md#minors) | I checked that each fixed window permits the new constant factor. |
| [Finding](#finding) | [C1004 v11 subsequence](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the uniform polynomial bound for a competing operator. |
| [Finding](#finding) | [C1004 v12 decomposition](../../claims/Yin_C_G1004_v12.md#statement) | I checked the subsequence conclusion and order budget with the changed hypotheses. |
| [Finding](#finding) | [C1004 v12 operators](../../claims/Yin_C_G1004_v12.md#operators) | I checked the minimum over subsequences and reversal. |
| [Finding](#finding) | [C1004 v12 division](../../claims/Yin_C_G1004_v12.md#factor) | I checked successive initial minima, right remainders and termination. |
| [Finding](#finding) | [C1004 v12 symbols](../../claims/Yin_C_G1004_v12.md#symbols) | I checked convergence of the two products and both endpoint indices. |
| [Finding](#finding) | [C1004 v12 intersections](../../claims/Yin_C_G1004_v12.md#spaces) | I checked the dimensions and bounded shifts after clearing denominators. |
| [Finding](#finding) | [C1004 v12 basis](../../claims/Yin_C_G1004_v12.md#basis) | I checked separation, retention of the extreme groups and differentiation within each group. |
| [Finding](#finding) | [C345 v333 model](../../claims/Yin_C_G0345_v333.md#model) | I checked distinct vectors, the rationally independent direction, primitive Laurent rows and bounded diagonal mean. |
| [Finding](#finding) | [C345 v333 clipped comparison](../../claims/Yin_C_G0345_v333.md#clipped) | I checked finite Fourier approximation, slow variation and the independent logarithmic loss. |
| [Finding](#finding) | [C345 v333 diagonal](../../claims/Yin_C_G0345_v333.md#diagonal) | I checked the coefficient bound, two disk estimates and absorption before the irreducible application. |
| [Finding](#finding) | [C345 v332 averaged zeros](../../claims/Yin_C_G0345_v332.md#curvature) | I checked realification and the cross-resultant estimate with the independent mean of v333. |
| [Finding](#finding) | [C345 v332 cover](../../claims/Yin_C_G0345_v332.md#packing) | I checked the local mass and the quadratic bound for the radii. |
| [Finding](#finding) | [C345 v332 normalization](../../claims/Yin_C_G0345_v332.md#green) | I checked the diameter estimate for the harmonic majorant on both disk scales. |
| [Finding](#finding) | [C345 v332 ratios](../../claims/Yin_C_G0345_v332.md#charts) | I checked the crossing count and the normalized derivatives on the grid. |
| [Finding](#finding) | [C345 v332 blocks](../../claims/Yin_C_G0345_v332.md#blocks) | I checked the logarithmic loss on the exceptional intervals. |
| [Finding](#finding) | [C904 v309 multiple](../../claims/Yin_C_G0904_v309.md#statement) | I checked the joint height and (1)–(2) for one rational denominator with multiplicities. |
| [Finding](#finding) | [C904 v309 presentation](../../claims/Yin_C_G0904_v309.md#sparse) | I checked divisibility after cancellation with the identity embedding. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked the integral length and divisibility through (2) over the rationals. |
| [Finding](#finding) | [C904 v284 height](../../claims/Yin_C_G0904_v284.md#statement) | I checked the height of the original pair and the term and coefficient bounds. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#rows) | I checked the triangular transformation and the finite prime estimates. |
| [Finding](#finding) | [C904 v284 relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the small rows and the rational relation from signed minors. |
| [Finding](#finding) | [C345 v1004 divisors](../../claims/Yin_C_G0345_v1004.md#statement) | I checked (1)–(2) for the primitive nontorsion subproduct of a bounded length parent. |
| [Finding](#finding) | [C345 v1004 source](../../claims/Yin_C_G0345_v1004.md#source) | I checked the first assertion of Theorem A and the limits inherited by the gap. |
| [Finding](#finding) | [C345 v1004 measure](../../claims/Yin_C_G0345_v1004.md#measure) | I checked transfer by zero measure binomials in one variable. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked total natural logarithms, Haar probability and the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered circle formula and the boundary zero convention in Part I, Section 1.2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked content multiplicativity and integral division via Lemma III.6.11. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the leading coefficient exponent for the discriminant of a squarefree layer. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the local degree weights, the nonmonic height identity and the measure-one criterion. |
| [Finding](#finding) | [Dob06 U001](../literature/Dob06/Yin_U001.md#sparse-measure) | I checked Theorem 1 for the whole integer polynomial after binomial multiplication. |
| [Finding](#finding) | [ND26 U005 statement](../literature/ND26/Yin_U005.md#nd26-u005-statement) | I checked the field, column quantifier and torsion removal after specialization in Theorem A. |
| [Finding](#finding) | [ND26 U005 inputs](../literature/ND26/Yin_U005.md#nd26-u005-dependencies) | I checked the conditional scope of the section 7 inspection against the assembled evidence. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the recorded scope of the asymmetric estimate and its Witt input. |
| [Finding](#finding) | [ND26 U002](../literature/ND26/Yin_U002.md#nd26-u002) | I checked the ramification estimate’s reliance on the closed-disc step. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003) | I checked the scope of the cyclic cover estimate used in section 7. |
| [Finding](#finding) | [ND26 U004](../literature/ND26/Yin_U004.md#nd26-u004-scope) | I checked the stated limitations of the simultaneous cover inspection. |
| [Finding](#finding) | [C940 v1](../../claims/Yin_C_G0940_v1.md#application) | I checked the scope of the closed-disc replacement for ND26 (3.11). |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the reported kernel and export evidence for the two-step input. |
| [Finding](#finding) | [R2347](Yin_R_G2347_v1.md#finding) | I used the assembled source evidence at its recorded scope for the divisor gap. |
| [Finding](#finding) | [R562 v333](Yin_R_G0562_v333.md#arbitrary-interval-mahler-gap-review) | I compared the prior coverage of the model before its arithmetic application. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the prior scope of the multiple assertion separately from the gap. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I matched the reviewed body and compared the original scope of the coefficient estimates. |
| [Finding](#finding) | [R2986](Yin_R_G2986_v1.md#finding) | I matched the reviewed body and compared the initial minimality hypotheses. |
| [Finding](#finding) | [R2987](Yin_R_G2987_v1.md#finding) | I matched the reviewed body and compared the scope of the original two-ended construction. |
