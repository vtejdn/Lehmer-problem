---
author: Yin
---

# Independent review of simultaneous unit coefficients in random companion relations

<a id="finding"></a>
## Fixed-input rates and the uniform gap

At 2026-12-12T13:18 UTC a separate reviewing agent for Yin found the full [fixed candidate](../../claims/Yin_C_G0924_v1.md#rate) mathematically valid, including (1)–(6), the two rate bounds and the equivalence with a uniform Mahler gap.
The reviewed working file has SHA256 `24027679C9E45CB17F67472229EE560518EC982E32DD8CF6764613F972B6A8AE`.
The reviewer took no part in developing the argument and received the fixed input and scope without development dialogue or any earlier verdict on this candidate.
The review worked from the proof and its inputs, then compared the earlier [sphere](Yin_R_G0562_v373.md#isolated-pair-rate-review), [factor reduction](Yin_R_G1126_v1.md#finding) and [norm descent](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) checks at those interfaces only.
The [S6 question](../../strategies/Yin_S_G0006.md#integral-minor-proliferation-2026-11-05) motivates the construction.
This finding gives no uniform lower bound over \(P\), no common finite window and no Task completion assessment.

### Uniform congruences and preassigned divisors

The unit assumption gives \(C\in GL_d(\mathbb Z)\), hence primitive columns and a positive \(h\) as in the proof.
Full degree of every power means that no two distinct conjugates have a torsion quotient.
In particular \(1,\alpha^h,\ldots,\alpha^{(d-1)h}\) are independent, and multiplying them by \(\alpha^a\) preserves independence.
If every entry of the primitive row applied to these columns were divisible by \(3^{b_a+1}\), multiplying by the adjugate would make the row divisible by 3.

The bound \(v_3(k!)=\sum_{s\ge1}\lfloor k/3^s\rfloor\le k/2\) gives uniform convergence and permits collecting coefficients of like degree.
At nonnegative integers the binomial sum terminates and gives the prescribed values.
Thus the minimum coefficient valuation is at most \(b_a\), and the last index attaining it is at most \(2b_a\).
At a root \(u\in\mathbb Z_3\) the quotient series converges and its product with \(x-u\) recovers the original series including the constant term.
Strict dominance over the tail lowers the last maximal index by exactly one.
Summing the bounds \(2b_a\) over the residue classes proves the uniform zero bound.

More than this many congruence hits in an interval must span over \(\mathbb Q\).
For \(d\) independent hits the adjugate makes \(Q\) divide their determinant times every entry of \(w\), hence the determinant itself even for composite \(Q\).
Translation by the interval start preserves its absolute value and the chosen length gives \(0<|\det|\le\sqrt Q<Q\).
The final partial interval costs at most \(K_P/N\) in probability, also when the chosen length exceeds \(N\).
This gives (3) after increasing the constant for bounded \(Q\).
At the first dependence the previous span lies in a rational hyperplane, so summing the conditional bounds gives \(\Pr(D=0)\le dK_P/N\).

For a prefix of rank \(k-1\), its saturation is a direct summand because the quotient is free abelian.
Integral invertible row operations preserve the ideal of maximal minors in both directions.
In the adapted basis the nonzero new minors are the old top determinant times single bottom coordinates up to sign, so \(g_k/g_{k-1}\) divides the new row evaluation, including when that evaluation vanishes.
On full rank these factors multiply to \(|D|\).
For each prime the valuation truncated at \(v_p(M_N)\) is subadditive over this product.
One can drop the full-rank condition in bounding each resulting hit after fixing only the preceding independent columns.
For fixed \(B\ge0\) and \(T>1\) this gives
\[
 \sup_{1\le M\le e^{BN}}\frac{\mathbb E\log\gcd(|D|,M)}{N}
 \le \frac{O_{P,T}(1)}{N}
       +O_P\!\left(B\left(\frac1{\log T}+\frac1N\right)\right).
\]
Here each \(p^b\mid M\) has weight \(\log p\), and the singular event costs at most \(B\Pr(D=0)\) after normalization.
Taking \(N\) first proves the asserted uniformity at indices satisfying the budget.
For an eventual budget this applies from its onset, with no control of arbitrary earlier exceptions.

### Dependence divisors and arithmetic specialization

Degree one is impossible and for \(d=2\) each \(G_i=1\).
For \(d\ge3\) the conjugates modulo torsion are distinct points of one sphere under the averaged positive definite form.
A line meets that sphere in at most two points.
Thus differences from the first point have rank at least two, and in the chosen ratio basis the affine span has dimension \(r\) since \(e_1=0\).
This uses only the elementary argument in [C0345 v368](../../claims/Yin_C_G0345_v368.md#overlap).
The nonzero residue factors preserve both linear independence of the coordinate monomials as functions and the rank \(r+1\) of the column with its logarithmic derivatives, obtained by scaling the rows of \((1,e_l)_l\).

The images span, so independent \(k\)-tuples exist.
A dependence divisor would have dimension \(kr-1\).
A nondominant projection omitting one factor would have closure of dimension exactly \((k-1)r-1\), since fibers have dimension at most \(r\).
Containment and equal dimension then force equality with the product of that closure and the omitted torus.
Induction makes the retained columns generically independent there, contradicting the span of the omitted image.
Dominance of every such projection puts all \(k-1\) subtuples simultaneously in the independent locus at a general smooth point.
There the unique relation has no zero coefficient and can be normalized regularly by a nonzero minor.
Modulo the column span its differential kills the divisor tangent space, since the coefficient derivatives contribute only columns.
Its ambient rank is therefore at most one.
Two first-column derivatives independent with that column extend with the next \(k-2\) columns to \(k+1\) independent vectors by successive spanning.
This open condition holds generically by dominance, also for \(k=2\) and \(k=d-1\).
The last column belongs to the preceding span, so the two derivatives remain independent modulo the full span, contradicting the rank bound.

Consequently the \((d-1)\)-minors have no common Laurent prime.
Removing monomials individually also excludes common coordinate factors.
For each irreducible factor of a chosen nonconstant minor, divisibility of a linear combination imposes a proper linear condition.
Zariski density of the integer lattice allows a choice outside the finite union.
A nonzero constant already bounds the common divisor by its fixed norm.
The evaluation matrix takes \(v_j\) to \((\alpha_l^j)_l\).
It is integral over \(\mathbb Z\) entrywise, and every column scaling and monomial adjustment evaluates to a unit.
Cauchy–Binet therefore gives divisibility by \(G_i\) in the required direction, with no inversion of the Vandermonde determinant.

For the nonconstant pair use the splitting field \(K\), \(n=r(d-1)\) variables and precisely the archimedean places in \(S\).
All coordinates and inverses have zero finite local heights and the sum of coordinate heights is at most \((d-1)N\sum_t h(u_t)\).
At \(w\mid p\) the common finite contribution is at least \(v_p(G_i)e_w f_w\log p/[K:\mathbb Q]\) by integrality, giving \(\log G_i\) after summation.
[Xiao's Theorem 3.3](../literature/Xia24/Yin_U001.md#almost) has coefficient \(2(n^2\deg f+n\deg g)\sqrt\delta\), with no condition at the origin.
The pair is fixed for each residue list, independently of \(\delta\) and \(N\).
Enlarging the exceptional set by the two zero loci still leaves a proper closed subset.

Conditioning on a residue list preserves independence and gives uniform progression indices of lengths tending to infinity.
Distinct monomials in one block have bases with nontorsion ratios even after raising to the progression step \(b\).
Among \(H\) indices with at least \(\eta H\) zeros there are at least \(\eta H-\lceil H/L\rceil\) consecutive pairs of zeros within the partition blocks, counting neighbors in the ordered zero lists.
Choosing \(L>4/\eta\) gives a lag below \(L\) occurring for a positive fraction of starts.
The shifted difference at that lag removes exactly one active term, leaving a nonzero shorter sum unless there was just one term, which has no zeros.
Induction is uniform in coefficients because only finitely many lags and surviving supports occur.
Grouping a nonzero Laurent polynomial by the first block and retaining one nonzero coefficient polynomial now proves avoidance by induction on the blocks.
Thus for each fixed \(\delta\) the exceptional contribution divided by \(N\) tends to zero by the uniform minor size bound, with dependent columns assigned \(G_i=1\).
The other contribution has limit superior \(O_P(\sqrt\delta)\), proving (4) as \(\delta\) decreases to zero.

### Simultaneous coefficients and full prime powers

For \(D\ne0\) the adjugate identity gives \(q\mid D\) from any unit coordinate.
The admissible moduli include one and are closed under least common multiples by combining the strongest local witnesses.
Row \(i\) of the adjugate has content \(G_i\).
At a retained prime the row kernels cover at most \(dp^{d-1}<p^d\) vectors.
An integral lift outside them gives a single adjugate vector with every coordinate a unit and product under \(W\) divisible by the full \(p^{v_p(D)}\).
Combining these vectors by the Chinese remainder theorem proves simultaneous admissibility.

Fix all columns except \(i\).
If they are dependent there is no loss to count.
Otherwise \(G_i\), the primitive cofactor row and the set of primes \(p\le d\) or \(p\mid G_i\) are now fixed.
On \(D\ne0\), \(1\le |wv_{j_i}|\le |D|\le e^{c'_P N}\).
After truncation at \(c'_P N/\log p\), each valuation level costs \(O_P(1/l+\log p/N)\) by (3), dropping the nonzero restriction only inside the hit probability.
The harmonic sum is \(O_P(\log(2N))\) and the other terms sum to \(O_P(1)\), uniformly even for an empty sum.
The conditional expected loss on this set includes at most \(\log G_i\) from the content itself.
The remaining cost has expectation
\[
 O_P\!\left((1+\sqrt N)\log(2N)+\mathbb E\log G_i\right)=o_P(N),
\]
since each distinct prime divisor above \(\sqrt N\) contributes more than \(\tfrac12\log N\) to the content logarithm.
Summing over \(i\) can overcount the excluded primes and hence gives the needed upper bound.
This checks the entire lost powers, including valuations exceeding those in the cofactors.

### Equal moduli, normalization and scope

The determinant after root evaluation has modulus \(|D|\) times a fixed nonzero Vandermonde modulus.
The probability of some spacing below \(\sqrt N\) is \(O_d(N^{-1/2})\).
Otherwise exchanging an inversion between distinct levels improves the exponent by at least the minimum positive level gap times \(\sqrt N\).
After factoring out \(e^T\), the nonmaximal terms thus total \(O_P(e^{-c\sqrt N})\) in modulus and the maximal terms factor by tied blocks.

Within a block, geometric averages converge to one on the annihilator of the phase generator and to zero elsewhere.
Diagonalizing that integer lattice gives a product of finite cyclic groups and circles with these same Haar character averages.
Density of trigonometric polynomials gives weak convergence to this measure, whose support is exactly the orbit closure.
Independence gives product convergence for each fixed subset of unsorted columns.
Two coordinate characters agreeing on the identity component would have quotient of finite order on the generator, impossible since the moduli agree and the conjugate ratio is nontorsion.
Thus permutation terms on each tuple of components have distinct characters in the separate column variables and nonzero coefficients.
Their sum is a nonzero Laurent polynomial with Haar-null zero set by iterating the one-variable root bound, including the trivial singleton block case.
Taking closed sublevel sets of fixed radius and then shrinking the radius bounds the probability at \(1/N\) by \(o(1)\).
A finite union over subsets permits sorting without assuming independence after sorting.
The leading modulus is then at least \(N^{-d}\) with probability tending to one.
It dominates the discarded terms, so the log error is \(O_P(\log N)\) there and \(O_P(N)\) elsewhere, including \(D=0\).
This proves (6).

Flooring commutes with sorting and costs less than one per index.
The continuous spacings are uniform on the simplex of total length \(N\), so \(\mathbb E T=N\sum_a a\lambda_a/(d+1)+O_P(1)\).
The pair sum is \(\sum_a(2a-d-1)\lambda_a=2\sum_a a\lambda_a\) by the unit norm.
Subtracting the second loss in (2) and the overlap bounded by the first gives the stated limit, also with the convention \(q=1\) at singular samples.
The same relation reduces modulo \(q/\gcd(q,M_N)\).
For instance \(P=X^2-X-1\) has conjugates of distinct moduli and \(v_6=(5,8)^t\).
With indices \(0,6\) the vector \((-5,1)^t\) attains \(q=8\), and removing the gcd with 2 leaves 4.

Here \(d\ge2\) and \(m(P)>0\) by the [measure-one criterion](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm).
The nonnegative and negative groups have sums \(m(P)\) and \(-m(P)\), so cross differences total \(d\,m(P)\), while the triangle bound is \(2(d-1)m(P)\).
The resulting rate lies between \(m(P)/3\) and \(m(P)\).
For the converse reduction, [C0911 v1](../../claims/Yin_C_G0911_v1.md#digits) uses multiplicativity and the extreme coefficient bounds to extract a positive-measure unit factor whenever \(0<m(F)<\log 2\), after removing zero roots.
In the [norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent), if \(L=\mathbb Q(\alpha^n)\) is a proper subfield of \(\mathbb Q(\alpha)\), the relative norm of \(\alpha\) down to \(L\), denoted by \(\gamma\), is a unit of lower degree.
Equal moduli within each embedding fiber give \(m(\alpha)=[L:\mathbb Q(\gamma)]m(\gamma)\).
Iteration preserves positivity and terminates with all powers of full degree.
No reciprocal restriction or conjectural interval bound from C0911 is needed.
This proves both directions of the equivalence and leaves the uniform gap open.

### Source coverage

I accepted Xiao's outside-\(S\) estimate at statement level after checking the [retained v3](../literature/Xia24/readme.md#edition), Definition 1.2 on pp. 1–2, the normalizations on pp. 7–8 and Theorem 3.3 on p. 13.
I did not audit the complete source proof.
I verified sources for two standard steps that the candidate leaves unattributed.
For the [local zero count](../literature/PS91/Yin_U001.md#ps91-u001), dividing by a maximal coefficient gives exactly Strassmann's hypotheses in van der Poorten and Schlickewei, Lemma 1, pp. 217–218.
Their Theorem 1 on p. 216 also covers the hyperplane bound because the recurrence has nontorsion root ratios, algebraic units as roots and a nonzero initial vector.
The candidate proves the needed bound directly.
For the phase orbit, [Tao's notes](../literature/Tao10/readme.md#edition), Section 1, Proposition 1, Exercise 5 and Proposition 3, give the character test and the periodic and connected parts of a linear orbit.
The periodic part visits each quotient coset equally often, and the connected part equidistributes on every such progression.
These are attribution and background checks, with no outstanding mathematical premise from either omission.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement and comparison](../../claims/Yin_C_G0924_v1.md#rate) | Full input class, sampling, simultaneous relation, singular convention, three assertions in (2), budget uniformity, bounds and gap equivalence. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0924_v1.md#congruences) | Interpolation, uniform hyperplane bound, all moduli in (3) and singularity probability. |
| [Finding](#finding) | [Preassigned divisors](../../claims/Yin_C_G0924_v1.md#fixed) | Saturation, prefix factors, conditioning, prime powers and order of limits. |
| [Finding](#finding) | [Proper minors](../../claims/Yin_C_G0924_v1.md#minors) | Degree two, ratio rank, residue twists, projections, tangent ranks and absence of divisorial dependence for every proper size. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0924_v1.md#gcd) | Coprime pair, integrality, normalized finite gcd, exceptional sets on independent progressions and (4). |
| [Finding](#finding) | [Unit coefficients](../../claims/Yin_C_G0924_v1.md#units) | Simultaneous local witnesses, full prime powers, uniform conditional estimate (5) and total logarithmic loss. |
| [Finding](#finding) | [Real growth](../../claims/Yin_C_G0924_v1.md#infinite) | Tied moduli, componentwise nonvanishing, unsorted subset bound, (6), spacings and final limit. |
| [Finding](#finding) | [Sphere argument](../../claims/Yin_C_G0345_v368.md#overlap) | Affine independence of three distinct conjugates modulo torsion only. |
| [Finding](#finding) | [Factor reduction](../../claims/Yin_C_G0911_v1.md#digits) | Passage below log 2 to a unit and then to a degree-preserving endpoint only. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Embedding multiplicities, unit preservation, measure and termination. |
| [Finding](#finding) | [Outside-S estimate](../literature/Xia24/Yin_U001.md#almost) | Theorem 3.3 applied to the fixed coprime pair at ordinary units with all finite places included. |
| [Finding](#finding) | [Measure one](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Kronecker criterion for a monic polynomial of nonzero constant term. |
| [Finding](#finding) | [Strassmann bound](../literature/PS91/Yin_U001.md#ps91-u001) | Attribution of the locally proved last-index bound only. |
| [Finding](#finding) | [Character test](../literature/Tao10/Yin_U001.md#tao10-u001) | Qualitative character test on the connected torus, with the linear decomposition checked directly in the notes. |
