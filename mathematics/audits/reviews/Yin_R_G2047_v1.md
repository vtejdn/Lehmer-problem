---
author: Yin
---

# Independent review of the two-sided dyadic resultant bound in C147 v230

<a id="finding"></a>
## Whole-proof finding

At 2026-12-20T17:55 UTC I found the full [statement of C147 v230](../../claims/Yin_C_G0147_v230.md#statement), the complete proof of the arithmetic assertions and bounds (2)–(5), and the conditional comparison on \(1\le m(F)<2\) mathematically supported.
The construction gives unbounded \(T(F)\) as \(b\) grows without a prescribed measure ceiling.
Existence in that interval for unbounded \(b\) remains open.

I reviewed for Yin as a separate Codex agent with no role in developing or repairing the proof.
I checked the working file through line 384 before any later decision, with SHA-256 `D1471D47A3E691E7AC8F049E31DF6DF8C77FD93BF7EC78EAC34E7B2FF5F9C3B9`.
I received the fixed assignment and read the applicable rules, Task requirements, candidate and relevant mathematical arguments before consulting earlier assessments or findings.
After forming my initial findings I checked the source records, selected decisions and review bindings for the specific uses below.
I received no proposer discussion or defense and used no strategy text as evidence.

### Residues, valuations and degrees

For each odd prime \(p\), \(p-1\ge\sqrt p\), so the prime-power estimate gives \(\varphi(N)\ge\sqrt N\) without a primality assumption on \(N\).
At fixed odd \(b\ge5\) this eventually exceeds \(4n^2b^2\) along powers of two.
The \(N\) simple roots form a group whose exponent is attained by combining elements of coprime prime-power orders.
Counting roots forces that exponent to be \(N\).
For every divisor \(M>1\) of \(N\), \(-1\ne1\bmod M\), so the order of two divides \(2n\) and fails to divide \(n\), forcing \(2n\).
This gives a simple inverse-closed orbit of length \(f\) and makes \(2^i(2^{k-i}-1)\) coprime to \(N\) for \(0\le i<k<f\).
Thus even the quotient of two distinct orbit elements has order \(N\).
The binary lift and central monomial are admissible, and symmetry at grade \(d\) with \(C(0)=0\) leaves both endpoint coefficients of \(A^b\) unchanged.

All roots are units and reduction of the full factorization gives \(b\) roots counted with multiplicity at each residue.
The two evaluations \(C(\alpha)\) and \(J(\alpha)\) are units because \(Q\nmid\overline C\) and \(Q\) occurs simply in the reduction of \(z^N-1\), respectively.
The defining equation and \(AJ+2E\) therefore give the exact initial depth \(s/b\).
Odd powers preserve positive finite depth, and the two terms in \(2+(w-1)\) have unequal valuations unless the depth is one.
Since \(1/2<s/b<1\), the first squaring gives \(2-4/b>1\) and each later one adds one.
The odd factor removed in \(N_u\) leaves the same number of squarings even for \(N\mid u\).
The denominators in (6) are \(b\) because \(b\) is odd, and finiteness excludes torsion.

For every dyadic preimage the residue still has order \(N\).
A depth at least one would remain at least one under squaring, so the final depth below one forces (7) at every \(r\), including zero.
The numerator \(s=b-2\) is coprime to \(2^rb\).
Within each group indexed by \(j\), scaling the coefficients of the powers below \(f\) to minimum valuation zero gives a nonvanishing reduction by the residue degree.
The nonzero groups consequently have distinct valuation classes modulo one, proving independence of all \(2^rbf\) elements over \(\mathbb Q_2\).
This exhausts the degree of the substituted polynomial and also proves rational irreducibility.
The same check for \(\alpha^{2^i}\) uses the unchanged residue degree and denominator \(b\), with the original field giving the upper bound.

For general \(u\) the proof does not assume unchanged residue degree.
If a torsion quotient reduces to one, its odd-order part is trivial by the geometric sum, contradicting distinctness of the dyadic powers of distinct conjugates.
Otherwise the order is a multiple of \(N\), so the compositum of the two degree-\(d\) fields contains a primitive \(N\)-th root.
Its degree at most \(d^2\) contradicts \(\varphi(N)>d^2\).
In the candidate's proof of the cyclotomic degree bound, distinct monic integral factors would remain coprime modulo \(p\nmid N\) by squarefreeness, contradicting the reduced divisibility by the \(p\)-th power.
Iteration over prime factors coprime to \(N\) reaches every primitive root.
Thus all \(d\) images stay distinct for each positive exponent.
Measure zero would bound the coefficients of every full monic integral power polynomial by the same binomial coefficients, forcing repetition among powers of a nonzero root.

### Cross-resultants and arbitrary cofactors

Positive measure separates the forward irreducibles by \(2^i m(F)\), and the backward degrees separate all other levels.
For \(i<j\) on the forward side the \(fb^2\) matching residue pairs each have valuation \(t_i\) for their difference, since \(t_i<t_j\) and the divided difference of \(z^N\) reduces to a unit.
All other pairs contribute zero.
Evaluation of \(P_{-r}\) on \(P_\ell\) uses precisely the \(d\) powered roots at level \(\ell+r\), each once.
The reversed forward pair then has valuation \(dbt_0=ds\), with no factor \(2^r\).

Dividing by the primitive polynomial gcd preserves integral rows even with nonunit leading coefficients and common content.
At every relevant root the derivative of squaring is nonzero, so the order after division is \(a_j-a_{j+1}\) regardless of additional factors in either input.
Coprimality separates the two signs.
Finite support and \(a_0\ge k\) give the two lower bounds in (10) by telescoping in opposite directions.
In particular both rows have positive degree.
Each retained cross-resultant occurs with the product of the two multiplicities, giving valuation at least \(dsk^2\) in total.
Monic division leaves integral complementary factors, and all their resultants are nonzero integers, including the scalar cases.
This yields (11).

### The determinant estimate

With \(M=\deg X+\deg Y\), the shifted \(X\) columns and the low monomials form a basis with absolute determinant \(|\operatorname{lc}X|^{\deg Y}\).
In the remaining block, evaluation at simple roots gives multiplication by \(Y\) modulo \(X\), yielding the stated root product with this leading factor.
Continuity at fixed degree covers repeated roots.
Strict positivity on the circle allows the exterior half of the reciprocal-conjugate pairs to be selected with full multiplicities, and the quotient of the Laurent products is a positive constant.
The constant case also gives a zero-free \(W\).

For each integer \(p\ge1\) the analytic root exists on a disk larger than the unit disk.
Truncated multiplication by its inverse contributes \(w(0)^{-M}\) to the determinant.
The squared norm of each transformed column is bounded by the full boundary mean square, which is at most one.
Hadamard's inequality and Jensen's formula for the zero-free factor give the claimed bound with error \(\log(2)/(2p)\).
Only this scalar error needs to tend to zero.
The original logarithms are integrable even at common circle zeros, and cancellation subtracts the nonnegative total measure of the integral gcd.
Arclength invariance under squaring and the two product degrees give \(h(X,Y)\le2kH\) and \(M\le3kdD\).
Comparing with (11) gives \(6DH\ge s\log 2\).
The integral quotient \(U/F^k\) gives \(H\ge m(F)>0\), so taking the infimum of the arithmetic-geometric mean bound proves (2) without an attainment assumption.

### Discriminant and excluded perturbations

The integral power-coordinate matrix has nonzero determinant by degree preservation, so each powered discriminant gains the square of a nonzero integer.
For the squarefree product of degree \(qd\), the Vandermonde bound gives \(qd\log(qd)+2(qd-1)m(G)\) after squaring.
Every cross-resultant enters twice in the logarithm.
Dividing by \(qd\), discarding the index gains and taking the positive part give the displayed lower bound for \(\Delta_F\).
The smallest level is at least one even when \(q=L\), and \(t_i\ge i\) there.
With \(h=L-i\) later levels the weighted sum is \(2\sum_{h=1}^{q-1}h(L-h)/q=(q-1)(L-(2q-1)/3)\), proving (3).

For the stated floors, \(q\ge2\) eventually and the last expression equals \(3L^2/8+O(L)\).
The error \(2m(G)\) is below \(8b\) under \(m(F)<2\).
Using \(L=\log b/\log 2+O(1)\) gives the coefficient \(3/(8\log 2)\) with error \(O(b\log b)\) uniform in the other choices.
The nonzero integral discriminant gives \(\Delta_F\le\log d\).

For \(C=B^b\), the degree is strictly below \(d\), so \(\deg B<f\).
Oddness gives the reciprocal identity at grade \(f\) for \(B\), making both centered values real.
For like signs the larger modulus bounds half the modulus of the sum, and for opposite signs the difference quotient contains the term \(|y|^{b-1}\).
Cancellation and zero entries satisfy the inequality as well.
The nonzero polynomial \(A+2^{s/b}B\) is monic, so its integrated logarithm is nonnegative, and integrality gives \(m(B)\ge0\).
The logarithmic singularities at the finitely many zeros are integrable.
This proves (5), with \((b-4+2/b)\log 2\ge(23/7)\log 2>2\) for \(b\ge7\), including the central monomial.

### Interval comparison and evidence limits

The enlarged class in v225 requires monicity, irreducibility, reciprocity, degree preservation for every positive power and the indicated half-open interval.
Only the interval remains to be imposed on this family.
I checked the upper direction of v225 (8) against its argument and the independent finding in R2033.
The two independent lists of multiplicities give the asymmetric tests, with extra copies of \(F\) allowed in the numerator.
Compactness of the moments and separation with a positive objective coefficient give the maximizing weight.
The direct energy argument gives \(E(w)\le2\widehat w(0)/d\) at fixed \(d,w\) using the unrestricted first test.
Smoothing loses at most \(5\deg(A)/d\) in each integral, hence at most five at \(F\).
Centering and dividing by eight gives a feasible polynomial for the finite maximum with exceptional integral at least \((T(F)-6-m(F)/2)/8\).
Thus (2) and \(m(F)<2\) give exactly the asserted lower bound on \(\mathcal B(F)\).
No converse to the conditional gap criterion is used.
The backward preimages preserve total measure because each root contributes \(2^r\) roots of modulus \(|\alpha|^{1/2^r}\).
Neither alternative of the unrestricted Task follows from these estimates.

I found no unresolved source issue for the inspected uses.
I reused the recorded primary inspections at the scopes below and checked their applicability without re-auditing the external originals.
The centered Jensen formula applies after removing powers of the variable, and strict positivity supplies the boundary condition in the scalar factorization.
The older C arguments provide definitions, methods and comparisons, with v225 (8) needed only for the final implication about \(\mathcal B(F)\).
The pre-decision texts of v225, v228 and v121 with LF endings matched the hashes recorded in R2033, R2042 and R1374 respectively.
This is an independent proof review of the specified candidate only, with no adoption or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0147_v230.md#origin) | Task setting and mathematical comparisons only, with the strategy references serving as motivation. |
| [Finding](#finding) | [Family and bounds](../../claims/Yin_C_G0147_v230.md#statement) | All choices in (1), every root and power, admissible triples, constants, quantifiers and conclusions (2)–(5). |
| [Finding](#finding) | [Complete argument](../../claims/Yin_C_G0147_v230.md#proof) | Entire proof from the residue construction to the exclusion of power perturbations, including (6)–(11). |
| [Finding](#finding) | [Binary orbit](../../claims/Yin_C_G0147_v230.md#orbit) | Existence for every allowed \(b\), all divisors of \(N\), inversion, lifts and orders of distinct residue quotients. |
| [Finding](#finding) | [Dyadic depths](../../claims/Yin_C_G0147_v230.md#depths) | Unit evaluations, the threshold at one, odd factors, both reduced denominators in (6)–(7) and nontorsion. |
| [Finding](#finding) | [Degrees](../../claims/Yin_C_G0147_v230.md#degrees) | Local independence including \(r=0\), dyadic lists, both torsion cases, the cyclotomic argument and positivity. |
| [Finding](#finding) | [Cross-resultants](../../claims/Yin_C_G0147_v230.md#products) | Pairwise separation, matching residue counts and exact valuations in (8)–(9) for every specified pair. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0147_v230.md#multiplicities) | Arbitrary common factors and contents, both signed sums in (10), complementary integrality and (11). |
| [Finding](#finding) | [Integral estimate](../../claims/Yin_C_G0147_v230.md#upper-bound) | Sylvester identity, spectral factor, truncated columns, limiting error, cancellation costs and both bounds in (2). |
| [Finding](#finding) | [Discriminant](../../claims/Yin_C_G0147_v230.md#deficit) | Power coordinates, squarefree product, pair weights, all \(2\le q\le L\), floors and uniformity in (3)–(4). |
| [Finding](#finding) | [Power perturbations](../../claims/Yin_C_G0147_v230.md#pure-powers) | Grade symmetry, real inequality, logarithmic integrability, monicity and the threshold in (5). |
| [Finding](#finding) | [Interval consequences](../../claims/Yin_C_G0147_v230.md#limits) | Growth of cost without a measure ceiling, conditional comparison, necessary restrictions and unchanged backward measure. |
| [Finding](#finding) | [Individual Task](../../tasks/Yin_T_G0001_v1.md#contract) | Original total logarithmic measure, unrestricted alternatives and separate key-step and completion reviews. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Extent of the polynomial question under the assigned active decision only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, leading coefficient, multiplicities and unnormalized gap or vanishing sequence, for scope only. |
| [Finding](#finding) | [C147 v225 cost](../../claims/Yin_C_G0147_v225.md#cost) | Definition (1) including nonexact numerator order and arbitrary extra factors in either row. |
| [Finding](#finding) | [C147 v225 determinant](../../claims/Yin_C_G0147_v225.md#proof) | Forward cancellation method and degree accounting only, with the second side established separately in v230. |
| [Finding](#finding) | [C147 v225 Theorem 3](../../claims/Yin_C_G0147_v225.md#finite) | Exact feasible class, existence of the maximum and upper direction of (8) at the same \(F,d,T\). |
| [Finding](#finding) | [C147 v225 class](../../claims/Yin_C_G0147_v225.md#criterion) | Half-open measure interval, reciprocal polynomial and all positive exponents, without assuming the proposed uniform bound. |
| [Finding](#finding) | [C147 v228](../../claims/Yin_C_G0147_v228.md#statement) | Only the positive polynomial discriminant difference divided by \(d\), independent of the annular hypotheses there. |
| [Finding](#finding) | [C857 v1](../../claims/Yin_C_G0857_v1.md#large-period-full-mask) | Binary orbit of order \(2^n+1\) and degree \(2n\) only, with existence checked directly. |
| [Finding](#finding) | [C901 v260](../../claims/Yin_C_G0901_v260.md#discriminant) | Residue degree and ramification comparison only, with fractional valuation classes checked directly here. |
| [Finding](#finding) | [C345 v366](../../claims/Yin_C_G0345_v366.md#statement) | Inequality (1) for nonzero coprime complex rows with positive degree sum. |
| [Finding](#finding) | [C345 v366 factor](../../claims/Yin_C_G0345_v366.md#factor) | Strictly positive Laurent polynomial, exterior roots and analytic root on a larger disk. |
| [Finding](#finding) | [C345 v366 columns](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncation, determinant exponent, column norms and the error tending to zero. |
| [Finding](#finding) | [C147 v121](../../claims/Yin_C_G0147_v121.md#tower) | Full chosen subset in (1), power indices and squared cross-resultants with the deficit normalized anew. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Integral coordinate determinant and discriminant ratio in (1)–(3) only at preserved degree. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total one-variable logarithm with multiplicities and leading coefficient, excluding the height convention. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, centered (1.2) with nonzero center and integrable boundary zeros, using the recorded correction to the theorem display. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 6–7, degree over the rationals for a primitive root, with the lower bound proved in v230. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Page 322, Kronecker criterion for a nonzero irreducible unit, with the finite-coefficient argument verified locally. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 convention as made explicit in U001, including leading factor and multiplicities, with no theorem from the paper used. |
| [Finding](#finding) | [DR10](../literature/DR10/Yin_U001.md#dr10-u001) | Author survey p. 2, scalar factor and root pairing for strict positivity, with no rationality requirement. |
| [Finding](#finding) | [Nay18](../literature/Nay18/readme.md#edition) | Version 2, Theorem 1.1 at singleton blocks of a positive definite Gram matrix, also verified by orthogonalization. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Printed pp. 416–417, Lemma 4 with each multiplicity one, excluding the asymptotic results. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9, polynomial discriminant and (33) at degree \(qd\), excluding the separation claims. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent v225 coverage of the cost, direct energy proof, smoothing, finite maximum and upper comparison, without relying on the alternative external product test. |
| [Finding](#finding) | [R2042](Yin_R_G2042_v1.md#finding) | Independent v228 normalization check and recorded primary Nay18 inspection at the Gram matrix specialization. |
| [Finding](#finding) | [R1074](Yin_R_G1074_v1.md#binary-masks-whole) | Independent check of the binary orbit only within the first finding. |
| [Finding](#finding) | [R562 v1373](Yin_R_G0562_v1373.md#finding) | Independent check of the individual residue and valuation comparison, without importing an exact depth from that estimate. |
| [Finding](#finding) | [R562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent verification through the complex row integral inequality only. |
| [Finding](#finding) | [R1374](Yin_R_G1374_v1.md#finding) | Independent check of v121 (1) including the full subset and the power-basis index in C231. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-review of the C231 power-coordinate determinant, independently checked here for the powers used. |
