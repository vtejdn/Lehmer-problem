---
author: Yin
---

# Independent review of the two-prime recurrence bound in C1009 v1

## Finding

At 2026-12-31T03:10 UTC I found no mathematical gap in the full working candidate [C1009 v1](../../claims/Yin_C_G1009_v1.md#statement), including the assertion for the extra squarefree factor.
The SHA-256 digest of the entire file reviewed is `2F6357F0E7FD13489364407474E8588AD38E1728378405A94B6F460D292FA574`.
I read $N$ as the positive integer observation length used in (3).
The constants are uniform in the sequence, its finite rank and both primes in the stated range.

I conducted this intermediate review for Sheng Yin as an isolated agent in a fresh context and took no part in developing the proof.
The delegation supplied the scope, input identifiers and adoption status of earlier results.
I formed my initial findings from the candidate and the relevant mathematical passages of C1004 v31 with assessment histories excluded.
I then checked the [selected decision](../../claims/Yin_C_G1004_v31.md#decision-arbitrary-period) and the corresponding coverage in [R3018](Yin_R_G3018_v1.md#finding).
I received no proof development dialogue or author defense.

### Rank and the uniform contradiction

Rank zero gives the vanishing alternative.
Negating the uniform assertion permits taking $\eta=1/n$ and $P_0=n$ with a fresh example for each $n$, including a nonzero term at some coprime integer of either sign.
The invertible bilateral shift makes the constant coefficient of a first dependence nonzero.
Solving at both ends spans all translates by the preceding independent ones, so the recurrence has degree exactly $r$.
Multiplication by the reversal of the monic recurrence polynomial kills the generating series coefficients from degree $r$ onward.
Any shorter denominator would give a relation on a tail whose residual sequence has finite rank and hence vanishes everywhere.

In $B_{ia}$ the substitution contributes $(\xi^i\lambda^a)^{j-1}$ to the coefficient of $z^{j-1}$ and the prefactor supplies the last power, giving $(\xi^i\lambda^a)^j U_j$.
For any two distinct rows and two distinct columns the resulting product of differences is nonzero exactly when $(j,pq)=1$, since each order is prime and the nine columns remain distinct modulo $q$.
The twisted sequence has rank at most $4r$, so its bilateral nonzero term forces a nonzero term at a positive index.
The denominator in (3) has constant term one and clearing it gives degree at most $4r-1$ before removal of $z^N$.
Thus $1\le 4r-N<r/n$, so $r\to\infty$ and the same bound $h=4r-1-N=o(r)$ holds for every $H$.

Any two distinct cells fit in a rectangle, even in a common row or column.
Their gcd divides every cleared summand and survives removal of $z^N$ because all cell polynomials are units at zero.
This bounds each pairwise gcd degree by $h$ with full multiplicities.
Subtracting the row differences for $(0,i)$ and $(1,i)$ leaves the difference for $(0,1)$, giving exactly the signs and factors in (4).

### Small coefficients and rational degree

The fixed row and column labels give countably many sequences and rational-coefficient polynomial tests.
A diagonal choice from nested infinite subsets settles each test on its own tail.
Two nonzero classes therefore have nonzero product, and each fraction has an eventually nonzero denominator.
Every fixed element of $k$ uses finitely many $H$ and has numerator and denominator of degree $o(r)$.
These bounds also apply to any fixed finite collection of coefficients obtained by solving linear equations over $k$.

For $U_{ab}$ and $R_a/R_b$ the unreduced degrees are $2r$ on both sides and cancellation costs at most four pairwise gcd degrees.
For $X=A/B$ in reduced form of degree $d=2r-o(r)$, a polynomial relation over $k$ with any common power of the indeterminate removed would force $A$ and $B$ to divide the cleared nonzero constant and leading coefficients respectively.
Those degrees are both $o(r)$, which excludes the relation.

For (5) the coprime homogeneous pair of degree $l$ has coprime dehomogenizations on both charts.
The two Euclidean identities homogenize to identities for the two coordinate powers of one fixed degree $s$.
Clearing the forms together and then the multipliers introduces a common nonzero scalar of degree $o(r)$.
At $(A,B)$ the output gcd divides that scalar by coprimality.
If $M$ is the larger output degree before reduction, the identity for the larger input gives $sd\le M+(s-l)d+o(r)$.
Direct substitution gives $M\le ld+o(r)$, so reduction leaves $2lr+o(r)$ even if leading terms cancel in one form.

### Evaluation and dimension

Use the unreduced common denominator $B'$ in (6).
Replacing the factors of each monomial one at a time gives differences containing $H_{0i}^{ab}F_1^{ab}-H_{1i}^{ab}F_0^{ab}$ after clearing the small denominators.
Each difference is divisible by $f_{ia}$ by (4).
For a relation the numerator $A$ vanishes eventually, so $f_{ia}/\gcd(f_{ia},B')$ divides the cleared value $D'v$.
The row-zero factors in $B'$ meet $f_{ia}$ in gcds of degree $o(r)$, so the divisor has degree $r-o(r)$.
Every nonzero cleared value $D'v$ has degree $o(r)$.
This proves that substitution descends to a $k$-algebra map even when $B'$ shares roots with the cell.

For a fixed list of $m$ distinct cells, the degree of the lcm is at least $mr-\binom m2 h$ by comparing root multiplicities.
All small clearing factors for that list can be multiplied together at cost $o(r)$.
Equality of two row values $c_i^{ab}$ would therefore force degree at least $4r-o(r)$ for the nonzero cleared difference $F_1^{ab}-c_i^{ab}F_0^{ab}$ of degree at most $2r+o(r)$.

Put $X=U_{ab}$.
If the span through degree one over $k(X)$ has dimension one, every generator lies in the base field.
If it has dimension two and stabilizes at degree two, it is closed under the generators and is a finite dimensional domain over the base field, hence a field.
Thus dimension at least three for $K_a$ supplies the claimed monomials $1,S,T$.
Their independence and transcendence of $X$ give $3\cdot41=123$ independent elements over $k$.
The 100 row conditions have a nontrivial kernel over that same field.
After clearing the coefficients, the resulting nonzero numerator has degree at most $2r(40+2+2)+o(r)=88r+o(r)$ using the common denominator in the proof.
Rows 2 through 101 coexist for all sufficiently large $p$ and (6) imposes degree at least $100r-o(r)$ on that one numerator.

By (5) membership of $U_{ac}$ in $k(X)$ would force a fractional linear relation.
After clearing coefficients, every term except the one with $\beta$ contains $f_{1a}$, and every term except the one with $\gamma$ contains $f_{0a}$.
The exceptional products have only $o(r)$ overlap with the respective factors, forcing both coefficients to vanish.
The remaining proportionality contradicts the degree of $R_c/R_b$.
This proves (7) and shows that $U_{ac}$ generates the quadratic extension.
The same test applies to $R_c/R_l$ and $R_c/R_m$ by their shared factors and quotient $R_m/R_l$.
Distinct quadratic fields $K_a,K_b$ over $k(X)$ would intersect exactly in the base field.
Taking three distinct columns $c,l,m$ outside the pair puts both quotients in this intersection, so (5) would make them fractional linear functions of each other.
This proves equality of all nine fields.

### The two sequence indices and the group bound

For nonzero $S$ in $\mathcal A_a$, clearing a minimal equation over $k(X)$ gives a multiple of $S$ in $\mathcal A_a$ equal to a nonzero polynomial in $X$ over $k$.
Its evaluations are nonzero outside finitely many rows by distinctness of the $c_i^{ab}$.
Thus the image of $S$ is a unit in the row sequence ring and the map extends injectively to the field.
Reversing the columns changes both signs in $c_i^{ab}$, so the embeddings agree on $k(X)$.

Write $W=U_{ac}=S/T$ over $\mathcal A_b$ with common denominator $B'$ for $S,T$ and numerators $A_S,A_T$.
The identity $A_T F_1^{ac}=A_S F_0^{ac}$ and (6) yield divisibility by $f_{ib}$ of
\[
  D B'\bigl(\pi_{ib}(T)F_1^{ac}-\pi_{ib}(S)F_0^{ac}\bigr)
\]
for a common small clearing factor $D$.
Replacing $B'$ by $\gcd(B',f_{ib})$ preserves divisibility.
For every fixed row with $\pi_{ib}(T)\ne0$, absorbing the cleared scalar and this gcd costs $o(r)$, giving (8).
If $\pi_{ib}(S)/\pi_{ib}(T)=c_i^{ac}$, multiplying the cleared difference in (8) by $H_{0i}^{ac}$ gives divisibility by $f_{ia}$ and $f_{ic}$ from (4) while retaining divisibility by $f_{ib}$.
Its degree would be at least $3r-o(r)$ and at most $2r+o(r)$, and transcendence excludes the zero polynomial.

The counterexample tail may depend on the fixed row.
The conclusion holds in $k$ for every row outside the finite exceptional set for $T$, so $\pi_b(W)-\pi_a(W)$ is a unit in $\mathcal B$.
Cancelling this factor in the quadratic equation is valid despite zero divisors.
It follows that $\pi_b(W)=\pi_a(\sigma_{ab}(W))$, which proves (9) on a generator and hence on the entire field.

Injectivity of $\pi_1$ gives $\tau_a^{-1}\tau_b=\sigma_{ab}$, and the nine maps are distinct.
In characteristic zero the other root of a quadratic generator is its trace minus the generator, so every $\sigma_{ab}$ interchanges two distinct roots and has order two.
Each $\tau_a$ is its own inverse, and the displayed relation for distinct indices makes $\tau_a\tau_b$ its own inverse as well.
Thus the $\tau_a$ commute.
Their group preserves the fixed field of $\tau_2$, which is exactly $k(U_{12})$ by quadraticity, and the restriction kernel has order at most two.
The restrictions fix $k$ pointwise and have degree one since composition of coprime homogeneous pairs preserves absence of common projective zeros and multiplies degrees.
Over an algebraic closure a nonidentity involution has two distinct eigenlines in characteristic zero.
The commuting image permutes this pair, and its pointwise stabilizer consists of scalings with square one in coordinates placing the pair at zero and infinity.
The image thus has size at most four, including the trivial case, and the full group has size at most eight.
This contradicts the nine distinct elements.

### Additional primes, sources and limits

The extra product has nonzero values exactly at integers coprime to $L$, including the empty product for $L=1$.
Expansion gives at most $2^{\omega(L)}$ twists of $U$ and hence rank at most $2^{\omega(L)}r$.
We may decrease $\eta$ to at most one before applying (1), which then gives the claimed coefficient or vanishing on the full coprime set for $pqL$.
Only one fixed saving follows.

I checked the bilateral rank facts directly.
The factor four in the comparison comes from one mask with two prime factors.
The translated expression (7) of C1004 v31 uses two masks and counts their exponential terms jointly.
The mathematical body of C1004 v31 through its final sentence with one terminal newline matches the clarified digest in [R3018](Yin_R_G3018_v1.md#coverage-after-the-wording-clarification).
I found no missing source input in the argument reviewed here.
No literature audit enters these rank facts or the subsequent elementary algebra.
This review establishes no implication from shrinking Mahler measures to the required observations and gives no Task verdict.

### Coverage after the integer clarification

At 2026-12-31T03:12 UTC I verified that the complete working file for C1009 v1 has SHA-256 `9B0CD7801E68DC5EE376B454A6D03782D29106F375F5F829CA3181A97693679B`.
Removing only the words `is an integer` and their preceding space from the hypothesis on $N$ in an in-memory copy reproduced the original SHA-256 `2F6357F0E7FD13489364407474E8588AD38E1728378405A94B6F460D292FA574`.
The explicit integer hypothesis agrees with the observation length used in (3) and throughout my initial review.
My independent finding covers the full clarified statement and proof, including the additional squarefree factor, with the same conclusion and limits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1009 v1 context](../../claims/Yin_C_G1009_v1.md#origin) | I checked the four terms in the motivating rank comparison. |
| [Finding](#finding) | [C1009 v1 statement](../../claims/Yin_C_G1009_v1.md#statement) | I checked the uniform alternatives, the prime ranges and the extra squarefree factor. |
| [Finding](#finding) | [Rotated rectangles](../../claims/Yin_C_G1009_v1.md#rectangles) | I checked the bilateral recurrence, nonvanishing, all cell gcd bounds and (2) through (4). |
| [Finding](#finding) | [Coefficient field](../../claims/Yin_C_G1009_v1.md#small) | I checked the diagonal subsequence, transcendence, clearing of coefficients and both degree bounds in (5). |
| [Finding](#finding) | [Cell evaluations](../../claims/Yin_C_G1009_v1.md#evaluation) | I checked (6), preservation of all relations, multiplicities and distinct row values. |
| [Finding](#finding) | [Quadratic fields](../../claims/Yin_C_G1009_v1.md#quadratic) | I checked both dimension bounds in (7), the simultaneous conditions and equality of the fields. |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_G1009_v1.md#embeddings) | I checked the extension to fractions, the three cells in (8) and unit cancellation in (9). |
| [Finding](#finding) | [Involutions](../../claims/Yin_C_G1009_v1.md#involutions) | I checked commutation, restriction to the fixed field and the bound of eight. |
| [Finding](#finding) | [Further primes](../../claims/Yin_C_G1009_v1.md#further) | I checked the mask, the rank cost and the scope of the saving. |
| [Finding](#finding) | [C1004 v31 convention](../../claims/Yin_C_G1004_v31.md#statement) | I matched the bilateral complex translate rank used in both statements. |
| [Finding](#finding) | [C1004 v31 rank](../../claims/Yin_C_G1004_v31.md#rank) | I checked zero propagation, recurrences, exponential twists and rank subadditivity. |
| [Finding](#finding) | [C1004 v31 translations](../../claims/Yin_C_G1004_v31.md#translations) | I checked the character product comparison at the scope used in the introduction. |
| [Finding](#finding) | [C1004 v31 decision](../../claims/Yin_C_G1004_v31.md#decision-arbitrary-period) | I verified the selected rank and translation passages and their review after my initial findings. |
| [Finding](#finding) | [R3018 finding](Yin_R_G3018_v1.md#finding) | I compared the prior coverage of bilateral rank and character multipliers with the input used here. |
| [Finding](#finding) | [R3018 clarification](Yin_R_G3018_v1.md#coverage-after-the-wording-clarification) | I matched the clarified body digest to the text preceding the assessment history. |
