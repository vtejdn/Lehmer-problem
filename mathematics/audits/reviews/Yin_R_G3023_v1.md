---
author: Yin
---

# Independent review of the saving for two excluded primes

## Finding

At 2026-12-31T03:09 UTC I found no mathematical gap in the [statement of C1009 v1](../../claims/Yin_C_G1009_v1.md#statement) or its full argument, including the extension to additional primes.
I reviewed the entire working file with SHA-256 `2F6357F0E7FD13489364407474E8588AD38E1728378405A94B6F460D292FA574`.
I was the isolated reviewing agent for Sheng Yin in a fresh context and took no part in developing the proof.
The assignment supplied the fixed candidate, the questions to check, the Task context and earlier adoption metadata.
I formed my initial findings from the candidate and the relevant mathematical passages of C1004 v31 before reading any decision text or earlier review findings.
I then compared the input with its selected decision and the applicable passages of R3018.
This review concerns an intermediate recurrence estimate and leaves Task assessment to the responsible agent.

### Observation length and rotations

Rank zero gives the vanishing alternative.
For positive rank the first dependence of forward shifts has nonzero constant coefficient by invertibility of the shift.
It expresses all shifts in the span preceding the dependence, so its degree is exactly $r$.
Reversing the monic relation kills the coefficients of $z^j$ for $j\ge r$ in the product of $f$ with the series in (2).
Cancellation would give a shorter recurrence on a tail, hence everywhere by propagation for the finite rank residual.

Failure for all constants permits choosing $p\ge n$ and $N/r>4-1/n$ with a nonzero coprime term for each $n$.
The proof uses $N$ as an integer observation length in $z^N$.
Even for a real endpoint one can use $M=\lfloor N\rfloor$ there.
Indeed $M\ge 2r$ eventually, and if $p>M$ then $(1-\lambda^j)U_j$ has rank at most $2r$ and vanishes on the first $M$ indices, contradicting the nonzero coprime term.
Thus $p\le M$ eventually.

The prefactor in $B_{ia}$ gives the character at $j$ in the coefficient of $z^{j-1}$.
The product of the two character differences is nonzero precisely on the coprime set since the row indices are distinct modulo $p$ and the nine columns are distinct modulo every allowed $q$.
The product with $U$ has rank at most $4r$, so even a negative witness forces a positive witness.
The cleared numerator is nonzero of degree at most $4r-1$ and divisible by $z^M$, giving $M<4r$, $r\to\infty$ and $M/r\to4$.
Consequently all the residual numerators have degree $o(r)$ uniformly, with no growth requirement on $q$.
For any two different cells a rectangle contains both and each cleared summand retains at least one of their full factors.
The gcd therefore divides the residual numerator with all its multiplicities since the factors have constant term one.
Subtracting the difference of rows $1,i$ from that of rows $0,i$ gives exactly the signs and factors in (4).

### The two indices and the degree calculation

The first subsequence is in $n$.
There are countably many rational coefficient polynomial tests in the fixed cells and numerators.
Choosing increasing indices from nested infinite sets decides each test on a tail, including every equality after clearing denominators.
A nonzero class is eventually a nonzero polynomial, so products stay nonzero and fractions make sense in the sequence of fields $\mathbb C(z)$.
Every fixed element of $k$ uses finitely many operations on the small numerators and has degree $o(r)$.
For a finite set of cells the excess of the sum of root multiplicities over their maximum is bounded by the sum of the pairwise minima.
This gives the stated lcm estimate and bounds cancellation between two products by the sum of the cross gcd degrees.
In particular the two-column products $U_{ab}$ and the quotients $R_a/R_b$ have degree $2r-o(r)$ for distinct columns.

For a reduced $X=A/B$ of this degree, clearing a polynomial relation and removing powers of its variable gives $A$ dividing the nonzero constant coefficient and $B$ dividing the nonzero leading coefficient on a tail.
Both coefficients have degree $o(r)$, which is impossible.
In (5) coprime homogeneous forms of degree $l$ have coprime dehomogenizations on both charts.
The two Euclidean identities homogenize to powers of the respective coordinates with a common exponent $s$.
Clearing the forms first and the multipliers second introduces a common nonzero scalar of degree $o(r)$.
After substitution the output gcd divides this scalar by coprimality of $A,B$.
Writing $d=\max(\deg A,\deg B)$, the identity for the larger coordinate bounds the larger output degree below by $sd-(s-l)d-o(r)$, and direct substitution bounds it above by $ld+o(r)$.
Reduction thus gives (5) for every fixed positive $l$.

### Specialization and quadratic extensions

For fixed $i\ge2$ equation (4) gives $H_{0i}^{ab}F_1^{ab}-H_{1i}^{ab}F_0^{ab}=H_{01}^{ab}F_i^{ab}$.
In a common numerator one can replace each $F_1^{ab}$ by $c_i^{ab}F_0^{ab}$ modulo $f_{ia}$ after multiplying through by the requisite powers of $H_{0i}^{ab}$ and clearing small coefficient denominators.
This proves (6) term by term with no inversion modulo a cell.
If the original numerator is zero, a nonzero substituted value would force a degree $r$ divisor of a product whose gcd with that cell has degree $o(r)$.
Thus $\pi_{ia}$ respects all relations.
Equal values for two fixed rows would make the nonzero cleared $F_1^{ab}-c_i^{ab}F_0^{ab}$ account for four distinct cells up to small factors, requiring $4r-o(r)$ degrees where at most $2r+o(r)$ are available.

Over $k(X)$ with $X=U_{ab}$, a span of dimension one through degree one contains only generators in the base field.
A two-dimensional span unchanged at degree two is stable under every generator and is a finite-dimensional domain, hence a field by injectivity of nonzero multiplication.
Thus dimension at least three, including infinite dimension, supplies the asserted independent $1,S,T$.
Transcendence gives $3\cdot41=123$ independent elements over $k$, and rows $2$ through $101$ impose only $100$ linear conditions over that field.
A nonzero element in the kernel has numerator degree at most $88r+o(r)$ since the denominator for $X^{40}$ and those for $S,T$ together use at most $40+2+2$ products of degree $2r$.
Equation (6) and the lcm estimate require at least $100r-o(r)$ on a common tail for these finitely many rows.

If $U_{ac}$ lay in $k(X)$ for a third column $c$, its degree and (5) would force a fractional linear relation.
After clearing, every term except $\beta F_0^{ab}F_0^{ac}$ contains $f_{1a}$ up to sign, so the small gcd bound forces $\beta=0$.
Using $f_{0a}$ leaves only the term $\gamma F_1^{ab}F_1^{ac}$ and forces $\gamma=0$.
The resulting proportionality contradicts the degree of $R_c/R_b$, proving (7).
For distinct $c,l,m$ the identical test on $R_c/R_l,R_c/R_m$ uses $f_{1c},f_{0c}$ and the quotient $R_m/R_l$.
If $K_a$ and $K_b$ differed, their intersection would equal the common base by degree two.
Choosing $c,l,m$ outside $\{a,b\}$ puts both quotients in this intersection by cancelling $R_a$ or $R_b$.
Equation (5) would make each fractional linear in $U_{ab}$ and hence in the other, a contradiction.

### Embeddings and involutions

The new index in $\mathcal B$ is the row $i$, and each entry is already an element of $k$ defined using tails in $n$.
For nonzero $S\in\mathcal A_a$, clearing its minimal polynomial over $k(X)$ gives a nonzero polynomial in $X$ in the ideal generated by $S$.
It has only finitely many roots among the distinct $c_i^{ab}$, so the row sequence for $S$ is a unit.
This gives a unital embedding of the fraction field, fixing the constant copy of $k$.
Column reversal changes both signs in $c_i^{ab}$, giving agreement on $k(U_{ab})$.

For $W=U_{ac}=S/T$ over $\mathcal A_b$ take common denominator $B'$ and numerators $A_S,A_T$.
Then $A_T F_1^{ac}=A_S F_0^{ac}$.
At each fixed row with $\pi_{ib}(T)\ne0$, applying (6) to both numerators gives the comparison in (8) with an extra $B'$ after clearing the small scalar factors.
From $f_{ib}\mid B'Y$ one gets $f_{ib}\mid\gcd(f_{ib},B')Y$, so the removal costs only $o(r)$ degrees even with repeated roots.
Equality of the ratio in (8) with $c_i^{ac}$ would force three cells $ib,ia,ic$ into a nonzero cleared polynomial of degree at most $2r+o(r)$ up to small factors.
This is impossible for each such fixed row, with the tail in $n$ allowed to depend on the row.
The excluded rows are finite, so $\pi_b(W)-\pi_a(W)$ is a unit in the ring with zero divisors.
Since $W$ generates the separable quadratic extension, cancellation of this unit in the factored quadratic identifies the other root and proves (9) on the whole field.

Injectivity of $\pi_1$ gives $\tau_a\sigma_{ab}=\tau_b$ and the maps distinguish nine automorphisms.
Each pair of involutions has product of order dividing two, so they commute.
Their group preserves the fixed field of $\tau_2$, exactly $k(U_{12})$ by (7), with restriction kernel of size at most two.
The restricted automorphisms fix $k$ and act by fractional linear substitutions since coprime homogeneous pairs remain without common projective zeros under composition and inverse degrees multiply to one.
Over an algebraic closure a nonidentity projective involution has two distinct eigenlines in characteristic zero.
The commuting group permutes this pair and its pointwise stabilizer acts by $t\mapsto\pm t$ in coordinates placing the pair at zero and infinity.
The image therefore has size at most four, giving at most eight automorphisms in total.
This contradicts nine and proves the uniform existence assertion.

### Additional primes and source scope

For a squarefree $L$ coprime to $pq$, the multiplier is nonzero precisely at indices coprime to $L$, including the empty product for $L=1$.
Its expansion gives at most $2^{\omega(L)}$ exponential twists.
The product sequence satisfies the two-prime observation hypothesis and its global vanishing on that coprime set gives exactly the desired vanishing for $pqL$.
Taking $0<\eta<4$ by decreasing it if necessary gives the stated coefficient from the rank bound, with one saving independent of $L$.
No iteration of the saving or application to shrinking Mahler measures follows here.

I checked the elementary shift and multiplier arguments directly and compared their scope with the [C1004 v31 decision](../../claims/Yin_C_G1004_v31.md#decision-arbitrary-period), [R3018](Yin_R_G3018_v1.md#finding) and its [wording check](Yin_R_G3018_v1.md#coverage-after-the-wording-clarification).
The factor four in the motivation counts one product of two character differences.
The translated comparison in C1004 v31 uses two masks and bounds their combined term count by $4^{\omega(k)}$.
The Task and strategy links give provenance.
I found no external theorem or literature audit invoked by this proof or by the elementary input passages, and no unresolved source dependency in this scope.

### Coverage after the integer clarification

At 2026-12-31T03:12 UTC I verified that the clarified working file C1009 v1 has SHA-256 `9B0CD7801E68DC5EE376B454A6D03782D29106F375F5F829CA3181A97693679B`.
Reversing the single insertion of `is an integer` in the observation hypothesis in memory reproduced the original SHA-256 `2F6357F0E7FD13489364407474E8588AD38E1728378405A94B6F460D292FA574`.
The explicit positive integer convention for $N$ agrees with the exponent in (3) and gives $M=N$ in the observation length check above.
My independent finding covers the clarified statement, the full unchanged proof and the additional-prime estimate with the same source scope and limitations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1009 v1 motivation](../../claims/Yin_C_G1009_v1.md#origin) | I checked the factor for one product of character differences and distinguished the motivating references. |
| [Finding](#finding) | [C1009 v1 statement](../../claims/Yin_C_G1009_v1.md#statement) | I checked the absolute constants, prime ranges, arbitrary finite rank, bilateral conclusion and extra squarefree factor. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G1009_v1.md#rectangles) | I checked the counterexample sequence, recurrence, nonzero numerators, gcd multiplicities and three-row identity. |
| [Finding](#finding) | [Small coefficients](../../claims/Yin_C_G1009_v1.md#small) | I checked the diagonal choice, field operations, transcendence and the two homogeneous identities giving (5). |
| [Finding](#finding) | [Evaluations](../../claims/Yin_C_G1009_v1.md#evaluation) | I checked the cleared congruences, preservation of relations and separation of fixed rows. |
| [Finding](#finding) | [Quadratic fields](../../claims/Yin_C_G1009_v1.md#quadratic) | I checked both dimension bounds, the exclusions of fractional linear relations and equality of all nine fields. |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_G1009_v1.md#embeddings) | I checked extension to fractions, the removal of the common denominator in (8) and unit cancellation in (9). |
| [Finding](#finding) | [Involutions](../../claims/Yin_C_G1009_v1.md#involutions) | I checked the composition order, fixed field, restriction kernel and bound on commuting projective involutions. |
| [Finding](#finding) | [Additional primes](../../claims/Yin_C_G1009_v1.md#further) | I checked the zero set, exponential count, transfer of both alternatives and extent of the saving. |
| [Finding](#finding) | [C1004 v31 rank convention](../../claims/Yin_C_G1004_v31.md#statement) | I checked the meaning of bilateral rank used here. |
| [Finding](#finding) | [C1004 v31 shifts](../../claims/Yin_C_G1004_v31.md#rank) | I checked propagation in both directions, rank preservation under exponential twists and subadditivity. |
| [Finding](#finding) | [C1004 v31 translation comparison](../../claims/Yin_C_G1004_v31.md#translations) | I checked the expansion of a single mask and its role in the cited comparison with two masks. |
