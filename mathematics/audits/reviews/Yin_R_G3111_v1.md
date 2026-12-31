---
author: Yin
---

# Independent review of individual factors and attainable reductions at prime order

## Finding

The proof establishes the full [statement of C1017 v3](../../claims/Yin_C_G1017_v3.md#statement), including (1) through (6) and the examples.
The probability is conditional on a fixed permutation and uniform sampling of distinct attainable reductions.
The estimate permits exceptional words, and no implication from the existence of shrinking records to their realization by words has been proved.

I performed this review at 2026-12-31T12:33 UTC as an isolated agent for Sheng Yin with no role in developing the proof.
I checked the entire working file with SHA-256 `C621B22D945D026DD35DF732D1B470AF1C687A0B33533D16850E3E930394E0DC`.
The delegation supplied project status and other version labels.
I formed my initial findings from this candidate and the cited mathematical arguments before consulting input decisions, source inspection records or the local estimate in R0562 v1373.
I used no proposer discussion or defense.
The bindings below distinguish the mathematical inputs from the comparison with the unrestricted question.
This review makes no Task decision.

### Quotient, field and height

The power basis follows from the integer ring and degree in Bel17, and multiplication by the unit \(q\) gives the second integral basis used in (9).
The geometric sums in both directions prove association of all \(1-q^a\) to \(\varpi\), so their product \(p\) gives \(v_\varpi(p)=p-1\).
The quotient at \(\varpi\) is \(\mathbb F_p\).
Inside the sum kernel one can set the first coordinate to zero uniquely by subtracting a multiple of \(v\), and the last coordinate is then determined by the others.
This splits off the primitive line even though the earlier vector \(w=\varpi v\) vanishes on reduction.
Each letter fixes \(v\), preserves the sum and has unit determinant.
The two trivial quotients in the permutation flag give (7) even for a single cycle in characteristic \(p\).

Pulling a root back through a coefficient automorphism places a root \(\alpha\) of \(Q\) in \(F\), and the monic integral product with unit constant term makes it a unit.
The minimum of \(q\) over \(\mathbb Q(\alpha)\) has all roots in \(K\), so its coefficients lie in \(E\) and its degree is \([K:E]\).
The tower law gives relative degree \(e=d/t\) for \(\alpha\) over both \(K\) and \(E\).
The product of the \(t\) conjugates of \(f\) has degree \(d\) and equals \(Q\).
Separability excludes repeated factors, so the coefficient stabilizer is exactly \(H\).
The conjugates coincide on reduction at \(\varpi\), giving (8).
At any other prime the same specialization \(q\mapsto u\) preserves the degree of the common monic divisor of the twists within a coset, also in characteristic two.

In C1017 v1 the partial sums of \(p\) equal angles \(a/p\) cross \(a\) half-integers, giving \(a\) negative pivots.
No partial sum equals a half-integer since \(p\) is odd.
Removing the plane through the isotropic line leaves indices \((p-1-a,a-1)\).
Inverse powers contract the whole expanding generalized eigenspace, so it is totally isotropic and its dimension is bounded by both indices.
The identical polynomial throughout a coset obeys the smallest of these bounds.
Definiteness at \(a=1\) places every root there on the circle, forcing \(t>1\) by positivity of \(\mu\).
Both embeddings are definite when \(p=3\).

For the height estimate the relative degree over the abelian field \(K\) is \(e\), and the root is nontorsion.
Passing to the compositum with \(\mathbb Q(\sqrt5)\) changes this degree to one in \([e/2,e]\), with the fixed discriminant factor \(5\) in AD07.
The logarithms remain comparable down to degree one.
Thus \(\mu/t=e h(\alpha)\gg g(e)\), or equivalently \(|H|=(p-1)/t\gg(p-1)g(e)/\mu\).

### First coefficient and the prime

The coordinates of \(c\) in the basis \(q,\ldots,q^{p-1}\) are integers constant on \(H\)-cosets.
The cyclic generator moves \(c\) even if \(c\) alone generates a proper subfield of \(E\).
The coordinate differences sum to zero and include at least two nonzero integers.
Fourier orthogonality has factor \(p\), zero contribution at frequency zero and the same repetition \(|H|\) on both sides.
This gives (9), in particular \(\max_\sigma|\sigma(c)-\sigma\tau(c)|^2\ge 2p/t\).

The disk inequality in C345 v628 applies separately to the simple roots of each monic factor.
The ordered off-diagonal terms give \(-\log|\operatorname{disc} f^\sigma|\) and charge each exterior logarithm \(2(e-1)\) times.
The norm of the nonzero integral discriminant has absolute value at least one.
With \(\rho=\exp(-1/e)\), the two smoothing costs per embedding are \(e-1\) and \(O(e\log(2e))\), giving \(\sum_\sigma D_\sigma\ll d\log(2e)\) even for \(e=1\).

The two root lists are disjoint and their reversed polynomials agree up to index \(j-1\).
Since \(U(0)=1\), the coefficient of degree \(j\) in \(UzR'/R\) is \(j(\sigma(c)-\sigma\tau(c))\), and expansion of each signed logarithmic derivative gives (10).
For an exterior parameter cancellation leaves \(V_x/(1-b(x)z)^2\) in the displacement formula.
The two length-\(j\) geometric sums have squared norms at most \(j\), and \(|x-b(x)|/|x|=1-|x|^{-2}\).
Thus the total displacement costs at most \(2\exp(B)B\).
For the reflected sums the weighted square norm is bounded by \(j\exp(2B+2)\) since \(\rho^{-2j}\le\exp(2)\), including \(j=e\).
Squaring and summing over the same cyclic differences uses \(B\le\mu\le1\) and \(\sum B^2\le4\mu^2\).
Consequently \(2pj\ll d\log(2e)+j\mu^2\ll d\log(2e)\), with no loss of a factor \(t\).

### Discriminant, depths and records

For a root \(x\) over \(u\), let \(r,f_0\) be the ramification index and residue degree of \(\mathbb Q_p(x)\), and let \(a\) be the degree of \(u\).
Residue Frobenius in a local normal closure gives \(rf_0/a\) embeddings over \(u\), so \(r\le b_u\) since \(a\mid f_0\).
The derivative of \(X^{p^a-1}-1\) at the residue is a unit.
Simple-root lifting in the individual complete field and uniqueness in the residue disk yield the same \(\xi_u\) for the cluster and \(v_p(x/\xi_u-1)\ge1/r\).
For each pair above \(u\) the binomial expansion gives \(v_p(x_i^p-x_j^p)\ge\min(p/b_u,1)\).

Degree preservation makes the discriminant of the powered minimum nonzero.
Its valuation counts \(b_u(b_u-1)\) ordered terms from each original cluster at the preceding lower bound.
The squared Vandermonde determinant is at most \(d^d\exp(2(d-1)p\mu)\) in absolute value by the row norms and the full list of conjugate powers.
Integrality and division of the logarithms by \(d\log p\) give (11).

Outside the single-cycle case \(p\nmid L\) and \(u^L=1\), so uniqueness gives \(\xi_u^L=1\).
Thus \(h_x\ge(p-1)/b_u\), and integrality of \((M^L-I)/\varpi\) gives the separate lower bound one.
Nontorsion ensures finiteness.
There are exactly \(b_u/t\) roots of \(f\) above \(u\).
Weighting \(\min(1,b_u/(p-1))\) accordingly and splitting at \(b_u=p\) yields the stated reciprocal average.
Only depths equal to one can be lost when counting zeros after reduction, and triangularization preserves algebraic multiplicities through collisions.

The coefficient bound at fixed degree forces \(d\to\infty\) for shrinking records.
In a proper power subfield the norm has positive measure at most \(\mu\), since all extensions of a given embedding have equal root modulus.
Its smaller degree contradicts strict descent even at equality.
Since \(d\le(p-1)(p-2)\), the primes also tend to infinity.
The bounds \(p\ll d\log(2p)\), \(d=et\), \(e\le p-2\) and \(t\ll\log^4(2p)\) imply \(\log e\sim\log d\sim\log p\).
Inserting the full bound for \(t\) gives the lower bound in (3) for \(e\).
For a single cycle the left side of (11) divided by \(\min(p,d)\) tends to one while the right side is \(o(1)\) since \(p/d\ll\log p\) and \(\mu\to0\).
Otherwise \(\delta\log p\to0\) bounds the fraction of shallow roots.
For a power source, \(h(\beta)=\mu/(Nd)\) whether or not taking the power changes the degree.
Using \(D\le p-2\) and \(D h(\beta)\gg g(D)\gg g(p)\) gives both inequalities in (4).

### Conditional count

Scaling the transported form gives diagonal \(-(1+q)\) and off-diagonal entries \(\pm\varpi\).
It descends with reduction \(-2\) times the nondegenerate dot pairing on \(V_0\).
Conjugation reverses the sign of \(\varpi\) to first order, so the derivative of an identity-permutation word is self-adjoint.
Direct squaring gives the negative outer product of an adjacent difference.
Conjugation supplies all pairs, and the off-diagonal entries prescribe every symmetric matrix with zero row sums.
Every symmetric form on \(V_0\) extends on the quotient by constants and pulls back to such a matrix.
Addition of derivatives therefore realizes the entire self-adjoint space over the prime field.

For the specified \(S\), multiplying a fixed lift on the left parametrizes the distinct attainable matrices bijectively by these derivatives \(B\).
Taking the power gives a translate of the linear sum of the \(L\) conjugates of \(B\).
Its image is the commuting self-adjoint space because \(s\) is orthogonal and the sum acts there by the invertible scalar \(L\).
The translation belongs to this image and all fibers have equal size.
This establishes the conditional uniform law without a mixing hypothesis.

Separability of \(X^L-1\) gives a direct sum of eigenspaces, and orthogonality gives a perfect pairing of each with its inverse eigenspace.
For an orbit of length \(m\), row reduction gives an eigenbasis over \(\mathbb F_{p^m}\), and transport by Frobenius gives descent in both directions.
At the two possible signs one obtains symmetric pairings.
Distinct inverse orbits give one arbitrary matrix and its prescribed adjoint.
In a self-inverse orbit of length \(2a\) away from the signs, inversion shifts by \(a\), so \(\langle x,\phi^a y\rangle\) is Hermitian since \(\phi^{2a}\) fixes the chosen vectors.
These choices are independent by the product bijection, with multiplicity weights \(1,2a,2a\) in the three cases.

For unrestricted matrices a specified line is killed with probability \(r^{-n}\), and conditional on that event the quotient matrix is uniform.
In the form cases the first row and column of the new form vanish with probabilities \(r^{-n}\) and \(r^{-(2n-1)}\), respectively.
Conditioning on killing that line leaves the complementary form entries uniform.
For an isotropic line \(J\), the middle block induces the uniform operator on \(J^\perp/J\), and the two outside quotients each supply one zero.
For a nonisotropic line one zero splits off.
The polynomial count follows by taking degree \(v_0\) in the last variable and bounding the exceptional leading-coefficient locus using degree at most \(d_0-v_0\).
The diagonal evaluation polynomials of degrees two and \(r+1\) are nonzero by odd characteristic and distinct Hermitian monomials, respectively.
Dividing by the numbers of generators gives the two isotropic line bounds claimed for \(r\ge3\).
For \(b\ge2\) the combined union bound costs at most \((1/2+3/16)(4/r)^b\), and for \(b=1\) it costs at most \(2/r+3/r^2\le4/r\).
This induction counts algebraic multiplicity, including long nilpotent blocks.

A contribution \(z\) costs at most \((4/\sqrt p)^z\) since in either paired case \(r=p^a\) and \(z=2ab\).
Padding the independent contributions to \(p\) slots gives at most \((2\exp(1)p/z)^z\) allocations for \(1\le z\le p-2\).
The product yields the constant \(24\) in (5), and the tail has geometric ratio at most \(1/2\) after fixing the base at \(k\).
The event is empty for \(k>p-2\).
As \(e/k_p\to\infty\), (3) forces passage eventually, and \(k_p\log(24\sqrt p/k_p)\sim-p/(2\log^4 p)\) proves (6).

### Calibrations and source limits

At \(p=3\) the quotient is one-dimensional and the permitted permutations give a uniform scalar test.
At \(p=5\) a three-cycle leaves one trivial dimension and one inverse orbit of length two by (7).
The scalar on the trivial dimension is uniform in \(\mathbb F_5\), and Hermitian self-adjointness restricts the independent scalar in \(\mathbb F_{25}\) to another uniform choice in \(\mathbb F_5\).
Thus \(Z_M=3\) has conditional probability \(1/25\) for this permutation.

For \(A_1A_2^{-1}\) the first three coordinates have determinant one and trace \(2-q-q^{-1}\).
Removing the sum quotient gives the quadratic in the candidate, and the remaining \(p-4\) dimensions have trivial action modulo its invariant plane.
The unique largest trace stays uniquely largest under powering since it exceeds two and the smaller traces are all greater than \(-2\).
Hence \(u_N\) generates \(K^+\), and \(x^N\) is nonreal at the identity but has a real conjugate.
This gives degree \(p-1\) and intersection exactly \(K^+\) for every \(N\).
At \(p=5\) the trace sum and product give \(X^4-3X^3+3X^2-3X+1\).
Each further \(p\)-th powering in (12) gains at least one valuation unit, and choosing \(p^h\equiv1\bmod L\) preserves the permutation.
Such deep examples have \(T_M=0\) and measure \(p^h m(Q_1)\) with \(m(Q_1)\) bounded below absolutely.
They illustrate the limitation of the test outside the shrinking regime.

I checked the cited source interfaces using the recorded editions and inspection limits.
Den09 supplies normalized Haar measure, and Hay59 supplies the centered Jensen calculation, including integrable boundary zeros and the leading coefficient after removing zeros at the origin.
Smy08 gives the absolute height normalization.
I accept the cyclotomic statements in Bel17 and the fixed-base use of AD07 at their recorded scope, including the corrected degree factor and the retained constant and prime count in the final estimates.
I did not re-audit the original integer-ring proof, the general determinant and ramification arguments in AD07 or the foundational local-field proofs.
The finite-field argument uses the explicitly constructed Frobenius orbits and a fully proved count of kernel lines.
The general polynomial grid bound in the count is recognizable as the Schwartz-Zippel bound.
I found no bibliographic locator for that bound in the assigned inputs and leave attribution for the main agent to check.
This source limitation leaves no unproved step in the induction.

### Grid attribution

At 2026-12-31T12:41 UTC I rechecked the [count in C1017 v3](../../claims/Yin_C_G1017_v3.md#count) as the independent reviewer of the [full argument](#finding).
The revised working file has SHA-256 `B9FFAB4F0380159AAB0A2CE35CA0AB64604B2B13E72D1B222D36038FD99DF99A`.
Removing the single 223-byte attribution insertion in memory reproduced the reviewed SHA-256 `C621B22D945D026DD35DF732D1B470AF1C687A0B33533D16850E3E930394E0DC`.

[Mos10, Section 1, page 1](../literature/Mos10/readme.md#zeros) gives the full-grid bound \(d_0u^{n-1}\) for a nonzero polynomial of total degree \(d_0\) in \(n\ge1\) variables over a field of size \(u\).
The symmetric and Hermitian cases use \((d_0,u)=(2,r)\) and \((r+1,r^2)\), respectively.
[Sch80, Lemma 1, page 702](../literature/Sch80/readme.md#edition) identifies the induction on successive leading coefficients.
The local proof supplies the estimate on the exceptional locus from the degree bound \(d_0-v_0\) for the leading coefficient.
I compared the two local source records without reopening the original papers or relying on the incomplete display in the Schwartz scan.
This resolves the attribution follow-up above.
My full independent finding remains valid for the revised digest with the same mathematical scope and limits.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1017_v3.md#origin) | The question concerns one rational factor of the full product. |
| [Finding](#finding) | [C1017 v3](../../claims/Yin_C_G1017_v3.md#statement) | I checked all hypotheses, (1) through (6), and the example claims. |
| [Finding](#finding) | [Integral quotient](../../claims/Yin_C_G1017_v3.md#lattice) | I checked saturation, ramification, reduction and (7). |
| [Finding](#finding) | [Relative factors](../../claims/Yin_C_G1017_v3.md#pieces) | I checked the coefficient field, cosets, specializations, (8) and the height bound. |
| [Finding](#finding) | [First difference](../../claims/Yin_C_G1017_v3.md#coefficient) | I checked (9), (10), both energy estimates and the uniform bound on the prime. |
| [Finding](#finding) | [Individual depths](../../claims/Yin_C_G1017_v3.md#depth) | I checked (11), the lift for each root, reciprocal averaging and multiplicities in (2). |
| [Finding](#finding) | [Shrinking records](../../claims/Yin_C_G1017_v3.md#sequence) | I checked degree descent, single-cycle exclusion, the limits in (3) and both bounds in (4). |
| [Finding](#finding) | [Attained matrices](../../claims/Yin_C_G1017_v3.md#image) | I checked the entire derivative space and the conditional law of the power. |
| [Finding](#finding) | [Frobenius orbits](../../claims/Yin_C_G1017_v3.md#blocks) | I checked descent, inverse pairings, independence and all three multiplicity weights. |
| [Finding](#finding) | [Zero multiplicity](../../claims/Yin_C_G1017_v3.md#count) | I checked the conditional induction, finite-field bounds, allocations and tails in (5) and (6). |
| [Finding](#finding) | [Deep examples](../../claims/Yin_C_G1017_v3.md#powers) | I checked (12), the explicit word, its trace fields, degrees and measures. |
| [Finding](#finding) | [Limitations](../../claims/Yin_C_G1017_v3.md#limits) | I checked what the test says about individual words and the unresolved realization condition. |
| [Finding](#finding) | [C1017 v1](../../claims/Yin_C_G1017_v1.md#statement) | I specialized (1) through (3) to equal colors and checked the relative degree in (7). |
| [Finding](#finding) | [Invariant line](../../claims/Yin_C_G1017_v1.md#moves) | The integral moves and flag give the line over the field and the unit property. |
| [Finding](#finding) | [Transported form](../../claims/Yin_C_G1017_v1.md#form) | I checked the signs, removal of a plane and the scaled pairing used modulo the prime. |
| [Finding](#finding) | [Expanding roots](../../claims/Yin_C_G1017_v1.md#expansion) | The dimension bound includes generalized eigenspaces. |
| [Finding](#finding) | [Relative height](../../claims/Yin_C_G1017_v1.md#height) | I checked embedding repetitions and the uniform comparison of the height functions. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I used (9), finiteness at fixed degree and the norm descent for every positive power. |
| [Finding](#finding) | [C345 v628](../../claims/Yin_C_G0345_v628.md#statement) | I distinguished its mixed-signature hypotheses from the local energy calculation. |
| [Finding](#finding) | [Reflected sums](../../claims/Yin_C_G0345_v628.md#energy) | I checked the individual discriminant term and its sum over the coefficient field. |
| [Finding](#finding) | [C967 v3](../../claims/Yin_C_G0967_v3.md#statement) | I checked distinct parameters, opposite signs and the first nonzero index. |
| [Finding](#finding) | [Logarithmic derivative](../../claims/Yin_C_G0967_v3.md#radial) | I verified (2) and the change to reflection in the disk. |
| [Finding](#finding) | [C901 v260](../../claims/Yin_C_G0901_v260.md#statement) | I checked (1) at exponent p with the original geometric multiplicities. |
| [Finding](#finding) | [Powered differences](../../claims/Yin_C_G0901_v260.md#discriminant) | I checked ramification in each root field and the ordered pairs in the powered discriminant. |
| [Finding](#finding) | [C901 v217](../../claims/Yin_C_G0901_v217.md#statement) | Only the general squared Vandermonde row estimate enters the discriminant bound. |
| [Finding](#finding) | [R0562 v1373](Yin_R_G0562_v1373.md#finding) | I compared the prior local check with the individual lifting and pair count after my initial findings. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | The Stacks Project tags 09EC, 09ED and 09E8 supply the residue action and local degree inputs. |
| [Finding](#finding) | [Con26e](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 on page 18 applies to the simple residue root in each completion. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention in version 1, pages 1 and 2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, formula (1.2) on pages 3 and 4 covers the centered disk and boundary zeros. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 6 and 7 supply irreducibility, degree and the full integer ring. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked total measure divided by rational degree and height under powers in a common field. |
| [Finding](#finding) | [AD07](../literature/AD07/Yin_U001.md#theorem-1-3) | I checked the recorded statement of the unconditional theorem on page 3 of ESI 1848 with the degree in the denominator. |
| [Finding](#finding) | [Abelian extension](../literature/AD07/Yin_U001.md#rational-base) | I checked the fixed quadratic base and the comparison of relative degrees. |
| [Finding](#finding) | [Final estimates](../literature/AD07/Yin_U001.md#fixed-base-estimates) | I checked the scope of the corrections on pages 21 through 23 and the absolute constant needed here. |
| [Finding](#finding) | [S81](../../strategies/Yin_S_G0081.md#relative) | The distinction between full products and individual factors provides context. |
| [Finding](#finding) | [Yin continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | The cited continuation identifies the assignment context only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure and quantifiers solely to delimit the intermediate claim. |
