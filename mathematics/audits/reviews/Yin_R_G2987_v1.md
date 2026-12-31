---
author: Yin
---

# Independent review of the support decomposition in C1004 v12

## Finding

I found no unresolved gap in the full proof of [C1004 v12](../../claims/Yin_C_G1004_v12.md#statement), including the smaller differential orders for all retained groups.
I conducted this review for Sheng Yin at 2026-12-30T23:44 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development.
I checked the entire working candidate with SHA-256 `A5289768DCF081765CF35B0971D7BCF3DF2A195071E287F48EE1B9DFB03EDA14`.
The assignment supplied earlier adoption notices and the points to test.
I formed my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld, then checked the relevant decisions, source evidence and the findings for v10 and v11.
I used no development dialogue or author defense.

### Exact equations and the two minima

For the fixed list of $(h+1)(r+1)$ operators $z^a\theta^i$, an equation in (1) gives a nonzero complex kernel vector.
In v10 each nonzero elimination multiplier is a first occupied coefficient of a current output because the pivot index is least among the remaining orders.
The estimate in v10 (1) thus controls every pivot and multiplier, even after earlier cancellations.
Each pivot operation is invertible over the rationals and updates the operators by integer combinations of polynomial size.
The number of pivots is bounded by the list length, so the zero outputs give a kernel basis containing a nonzero integer vector with the bounds of v10 (3).

The minimum $t$ ranges over infinite subsequences and over all fixed degree bounds and growth exponents.
After a realizing subsequence is chosen, a smaller competitor on any further infinite subsequence would have qualified for the same minimum, even with larger fixed bounds.
Varying smaller orders can be made constant by extraction.
The same reasoning applies separately to each $t_i$ once the sequence of inputs $Y_i$ has been chosen, using competitors whose excess order tends to infinity.
An order zero multiplier raises the order by at most its bounded degree.
At each stage the available exact annihilator supplies a candidate for the relevant minimum.
All subsequent selections preserve earlier exclusions.

A bounded number of field operations and differentiations preserves bounded degrees and polynomial coefficient growth in integer numerator and denominator presentations by the product and quotient rules.
For fixed matrix sizes the minors have the same bounds, and a nonzero pivot minor gives bounded coordinates for a kernel basis by solving for the pivot variables.
Rank zero permits the coordinate basis.
These bounds survive a change among finitely many pivot positions and clearing a common denominator on the left.
Consequently a rational competitor of this type also contradicts exact minimality, and eliminating the leading term of two order $t$ annihilators forces eventual proportionality over $\mathbb Q(z)$.

### Moving first coefficient

At each stage $Y_i$ is the result of applying the earlier product to the original $P$.
This product has bounded order and degree and integer coefficients of polynomial size.
Hence $0\le q_i\le N+O(1)$ and the binomial changes between $\theta$ and $\theta-q_i$ preserve the admissible bounds both ways.
Version 10 applies to this product without any measure or multiplicity hypothesis on its output.

I checked the uniformity behind v10 (1) and (2).
The half moment estimate counts every zero of $\theta^a P$ with multiplicity, including zeros at the origin, and the degree remains $N$.
Each nonempty group of disk fractions has normalized average with real part at least $1/2$ and value one at zero.
The principal square root estimate gives a boundary half moment at most $1+2\sqrt2$ for the normalized logarithmic derivative, allowing either group to be empty.
Thus the positive logarithmic integral of $Y_i/P$ is $O(\log N)$.
Removing $z^{q_i}$ preserves its boundary modulus.
In the Poisson estimate the numerator correction is subtracted, and the interior zeros of $P$ have total logarithmic depth $m(P)$ since $|P(0)|=1$.
Their distance from the half disk is at least $e^{-1/4}-1/2$, so the denominator correction is $O(m(P))$ by the squared distance identity in v10.
The reflected Fourier formula includes boundary roots by square summability.
Cauchy's bound on this disk gives $2^jN^A$ at every index $j$ with one exponent for the operator bounds.

The integral squarefree layers of the sign-normalized reversal each have absolute discriminant at least one.
The reflected distance inequality in v5 bounds the logarithmic loss per layer by $N\log N+N^2|\log(1-1/N)|+2Nm(P)$.
Cauchy–Schwarz across at most $l$ layers and the exterior power error $2jm(P)e^{jm(P)}$ give $O_{j,l}(\sqrt{N\log N})$ for each fixed coefficient of $\theta P/P$ at the stated fixed measure bound.
For $G_a=z^{-q_i}(\theta-q_i)^aY_i/P$, the identity $G_{a+1}=\theta G_a+(\theta P/P)G_a$ costs at most $J+O_{J,l}(\sqrt{N\log N})$ on the coefficient sum through each fixed $J$.
Division preserves integrality since $P(0)=\pm1$.
This gives v11 (1) with the same $A$ for every fixed $J,a$, absorbing logarithmic powers in $N^{o(1)}$.
The exponent may change between successive products.

I checked the subsequence argument in v11 for this use.
A fixed exponent violation yields a unique dominant index $j<t_i$ at some slope strictly between $1/2$ and one after extraction away from the finitely many ties.
The centered product rule differentiates coefficient polynomials by $N^{-\sigma}\theta$, so every surviving high term in v11 (6) gains a factor $O(N^{-\delta})$ per substitution.
With $p$ fixed before the window, the shifted powers of the norm-one coefficient admit a uniformly nonsingular coordinate completion by compactness, including degree bound zero.
The lower columns supply an identity block.
In the notation of v11 the full minor exponent is at most $b(A+t_i-p\delta/(2(j+1)))+o(1)<0$.
For each fixed cutoff the integer minors therefore vanish eventually.
Successively choosing later positions for increasing cutoffs also gives the entry bound $N^{A+t_i+1}$ everywhere on the chosen rows.
The bounded number of columns then gives one polynomial bound for a nonzero integer dependence by minors, also at rank zero.
This would contradict the minimum in (3) on a further subsequence.
Thus v11 (4) applies after extracting $q_i/N$ and the normalized leading vector, since every lower term loses a factor $N^{-(t_i-a)/2+o(1)}$ for $a<t_i$.

### Right factors and reflected symbols

In right division the leading term of $(f/g)\theta^{a-t_i} B_i$ has coefficient $f$ in order $a$.
Every term involving a positive derivative of a coefficient has lower order, so the number of division steps is bounded.
For one common left denominator $H$ we have $(HR_i)Y_i=-(HF_i)B_iY_i$, where $F_i$ denotes the quotient in v12.
The polynomial operator $HF_i$ cannot decrease order at zero, even when the input vanishes.
A nonzero remainder on infinitely many positions would give a lower order competitor for (3).
Thus division is exact eventually, and the cleared quotient kills the next output with order reduced by $t_i$.
A nonzero order zero operator cannot kill a nonzero polynomial, so the process stops in at most $t$ steps.
The final product has nonzero leading coefficient and order $\sum_i t_i\le t$, forcing equality by exact minimality.

Reversal preserves multiplicities and measure because the roots have product of modulus one and the endpoint coefficients are units.
Conjugation by $J_N$ sends $z$ to $z^{-1}$ and $\theta$ to $N-\theta$ and preserves composition order.
Clearing a bounded Laurent shift in either direction therefore gives the same exact minimum.
For the normalized factors all coefficient vectors converge with Laurent exponents in a fixed range.
Every product term differentiating a coefficient $d>0$ times carries $N^{-d}$ against a bounded derivative.
Thus the limiting symbols multiply, with the reverse factors evaluated at $(1/z,1-X)$.
Exact proportionality makes all two by two minors vanish identically, so their limits vanish even if the proportionality factors diverge.
Both limiting leading coefficients are nonzero Laurent polynomials, so division in $\mathbb R(z)$ gives the monic identity (5), after canceling the reverse leading sign $(-1)^t$.

The condition $q_{i+1}-q_i\to\infty$ alone allows equal consecutive limits after division by $N$.
The limits are nondecreasing, and at each point (5) equates the sum of all coincident forward orders to the corresponding sum of reflected orders.
Both initial indices are zero before reflection, so the common list contains zero and one and excludes $t=1$.

### Intersections, support and differentiation

At $\lambda_j$ the strict cutoffs take precisely the factors preceding the first occurrence on each side, of total orders $a$ and $b$ with $a+b=t-s_j$.
Both partial outputs are nonzero, including the empty product cases.
Their first exponents are $\lambda_jN+o(N)$ and $(1-\lambda_j)N+o(N)$ respectively.
The successive left derivatives have distinct operator orders on each side, giving dimensions $t-a$ and $t-b$ in the space of rows of order below $t$.
The kernel of the system equating the two lists maps bijectively to their intersection by independence within each list.
It supplies at least $s_j$ independent rows with bounded presentations for both expressions.
One common left multiplier per row clears both expressions and any Laurent shifts, preserving independence.
Polynomial coefficients preserve the forward lower bound and increase the reflected upper bound by at most a constant.
This proves (6), and exact minimality excludes zero outputs on any infinite subsequence.

Any dependence of the $t$ rows on infinitely many positions admits bounded polynomial coefficients by the minor argument.
After application to $P$, bounded shifts leave the finitely many $o(N)$ intervals disjoint because their distinct centers have positive fixed separation after division by $N$.
Each participating group must separately vanish on $P$.
Its combination is a nonzero row by independence within that group.
An infinite subsequence with a fixed participating group contradicts $t$.
This argument uses bounded presentations of row relations and requires no independence of polynomial outputs over the full rational function field.

Solving for the identity in this basis and clearing denominators gives a nonzero polynomial $D\in\mathbb Z[z]$ of bounded degree with coefficients of absolute value at most $N^{O(1)}$.
The first and last exponents of $DP$ are $\operatorname{ord}_0D$ and $N+\deg D$, forcing both endpoint groups to survive.
The polynomial combinations defining the $Z_j$ enlarge the intervals by only a bounded amount.
One subsequence fixes the surviving groups, whose multiplicities sum to at most $t$.

For $\theta T_{j,l}$ a left multiple of $L$ removes any order $t$ term without changing the output.
After expansion in the basis and clearing denominators, the left side is a polynomial multiple of $\theta Y_{j,l}$ supported in the same enlarged interval, possibly zero.
Each other participating group would vanish separately and give the same forbidden row on an infinite subsequence.
There are finitely many rows, so (7) holds simultaneously on a tail, including for the groups omitted from (2).
The product rule now keeps all iterates through $\theta^{s_j}Z_j$ in the same $s_j$ coordinates with bounded rational presentations.
A nonzero dependence of the $s_j+1$ coefficient rows yields the required polynomial equation after clearing denominators, even if an iterate is zero.
For a retained group $Z_j$ is nonzero, so its equation cannot consist solely of a nonzero multiplication.
Every retained $s_j$ is strictly less than $t\le r$.

### Evidence and limits

The v10 and v11 mathematical bodies through their final lines match the pre-assessment hashes recorded in R2985 and R2986.
I checked the local Den09, Hay59 and Hun74 evidence at the uses below and found no unresolved source issue for these steps.
I used the centered formula and proof passage identified in Hay59 for the boundary convention and the local reflected factor calculation for the off-center formula.
I did not re-audit the original publications.
The bounds are along the selected subsequence and the argument assumes the initial complex equation.
It gives no zero-measure conclusion for $D$ and no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1004 v12 statement](../../claims/Yin_C_G1004_v12.md#statement) | I checked all sequence hypotheses, the fixed and varying bounds, the support limit, the order budget and the case of order one. |
| [Finding](#finding) | [Operator choices](../../claims/Yin_C_G1004_v12.md#operators) | I checked bounded rational presentations, minimality on all further subsequences, proportionality and reversal. |
| [Finding](#finding) | [Right factors](../../claims/Yin_C_G1004_v12.md#factor) | I checked the moving input to (4), right division, left denominators, termination and the two total orders. |
| [Finding](#finding) | [Symbol limits](../../claims/Yin_C_G1004_v12.md#symbols) | I checked the normalized composition rule, reflection and equality in (5) with repeated indices. |
| [Finding](#finding) | [Intersections](../../claims/Yin_C_G1004_v12.md#spaces) | I checked both cutoffs, the row dimensions, simultaneous polynomial expressions and nonvanishing in (6). |
| [Finding](#finding) | [Basis and differentiation](../../claims/Yin_C_G1004_v12.md#basis) | I checked disjoint supports, independence, the multiplier, retention of endpoints, (7) and the smaller equations. |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1004_v12.md#origin) | I checked how the stated two-end comparison relates to the proof and its intermediate scope. |
| [Finding](#finding) | [C1004 v10 statement](../../claims/Yin_C_G1004_v10.md#statement) | I checked (2) for the earlier operator products on both sequences and (3) for the supplied complex equation. |
| [Finding](#finding) | [Initial estimate](../../claims/Yin_C_G1004_v10.md#height) | I checked the half moment, Poisson signs and uniform extraction of the first coefficient at moving order. |
| [Finding](#finding) | [Centered derivatives](../../claims/Yin_C_G1004_v10.md#centered) | I checked the fixed measure bound and the single exponent for any fixed window and derivative index. |
| [Finding](#finding) | [Integer equations](../../claims/Yin_C_G1004_v10.md#elimination) | I checked the bounded pivot count and the integer basis producing an exact equation. |
| [Finding](#finding) | [C1004 v11 statement](../../claims/Yin_C_G1004_v11.md#statement) | I checked (1), the order minimum in (2) and the hypotheses of the limit in (4) at each step. |
| [Finding](#finding) | [Choice of scale](../../claims/Yin_C_G1004_v11.md#scale) | I checked the strict dominant index below the top order under a fixed exponent violation. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1004_v11.md#iteration) | I checked the centered product rule, excess order and decay through a fixed number of substitutions. |
| [Finding](#finding) | [Column estimates](../../claims/Yin_C_G1004_v11.md#minors) | I checked the coefficient window, uniform determinant completion and exponent forcing the integer minors to vanish. |
| [Finding](#finding) | [Growing cutoffs](../../claims/Yin_C_G1004_v11.md#diagonal) | I checked the fixed bounds on the lower order competitor and the decay giving the symbol limit. |
| [Finding](#finding) | [C904 v337](../../claims/Yin_C_G0904_v337.md#derivative) | I checked the half moment calculation for the repeated roots allowed in v10. |
| [Finding](#finding) | [C904 v334](../../claims/Yin_C_G0904_v334.md#smoothing) | I checked the reflected linear factor identity and the Fourier limit at boundary zeros. |
| [Finding](#finding) | [C1004 v5 hypotheses](../../claims/Yin_C_G1004_v5.md#statement) | I checked which restrictions on the measure and growing length belong to the separate coefficient test. |
| [Finding](#finding) | [Layer estimate](../../claims/Yin_C_G1004_v5.md#moments) | I checked the discriminant inequality and restoration of the exterior powers for fixed indices in v10. |
| [Finding](#finding) | [Earlier column argument](../../claims/Yin_C_G1004_v5.md#minors) | I compared the shifted columns with the completion argument proved directly in v11. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm, probability measure, leading coefficient and multiplicities in the one-variable formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered integral, interior sign and treatment of boundary zeros in Part I, Section 1.2. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | I checked the content lemma over the integers used for the monic squarefree layers. |
| [Finding](#finding) | [V10 decision](../../claims/Yin_C_G1004_v10.md#decision-moving-initial-coefficients) | I checked the selection of the moving estimates and integer equation with their stated bounds. |
| [Finding](#finding) | [V11 decision](../../claims/Yin_C_G1004_v11.md#decision-minimal-initial-equation) | I checked the selection of the concentration estimate with its full subsequence quantifier. |
| [Finding](#finding) | [R2985](Yin_R_G2985_v1.md#finding) | I compared the reviewed body and the fixed measure, moving index and elimination checks. |
| [Finding](#finding) | [R2986](Yin_R_G2986_v1.md#finding) | I compared the reviewed body and the determinant and subsequence checks for the normalized limit. |
