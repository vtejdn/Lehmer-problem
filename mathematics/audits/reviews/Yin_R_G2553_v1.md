---
author: Yin
---

# Independent review of separation by finite monomial covers

## Finding

At 2026-12-29T02:10 UTC I found the full argument of [C147 v309](../../claims/Yin_C_G0147_v309.md#statement) mathematically sound at its stated scope.
I checked the unassessed file with SHA-256 `B5AC1623ECD2908E95ED377D2C916C80290D9FC1318F611BED4AB5236DFFA6E1` for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the fixed text and necessary mathematical passages before consulting earlier assessments, reviews, source inspections or the question in S48.
I received no development discussion or defense of the argument.

The separation holds simultaneously for every compatible lattice of finite index over the original lattice.
The measure comparison under the original threshold applies to whole groups and their unions.
The order comparison requires the indicated bound separately for each test.
The deduction of (7) for a strict record of degree \(d>W\) uses the separation hypothesis.

### Components and the common denominator

A finite cover gives an inclusion of exponent lattices of finite index.
The rational inverse of the inclusion identifies the larger lattice with an overgroup of the original one in \(\mathbb Q^n\).
The second map on that lattice must be the restriction of the rational extension of \(A\), so integrality there is exactly compatibility.

The least exponent of a product is the sum of the two least exponents in lexicographic order, with just one contributing pair.
Normalization therefore respects products and torsion translates of normalized polynomials.
Taking one copy of each member of a Galois orbit gives a rational divisor with rational complement by cancellation.
This proves transitivity and simplicity over the geometric field for the original irreducible.
For a power pullback the analogous invariant orbit product and complement descend because all invariant exponents lie in \(N\mathbb Z^n\).
A second orbit or repeated member would contradict irreducibility downstairs.
A shared factor would give the same entire normalized orbit over two different factors downstairs.

Extreme forms multiply without cancellation of the whole form, so Newton polytopes add.
Conjugation downstairs and translation over one geometric factor each preserve support.
Thus the respective shape ratios are \(1/s\) and \(N/c_N\), including in a proper affine subspace.
The projected independent vertex differences have lengths at most \(W/s\).
Hadamard's inequality on their positive definite Gram matrix gives \(1\le e\le(W/s)^h\).
The scaled differences are integral vertex differences upstairs even without assuming \(c_N\mid N\).
Together with the unused coordinate vectors multiplied by \(N\) they belong to the annihilator of the stabilizer.
The determinant is \((N/c_N)^h eN^{n-h}\) in absolute value.
Dividing by the stabilizer order \(N^n/c_N\), the index of its annihilator by finite character duality, gives the integer \(e/c_N^{h-1}\).
This proves (5) with no loss from the \(n-h\) other coordinates.

For \(N\mid M\), translations on the \(M\)-cover induce all translations on the \(N\)-cover by taking \(M/N\)-th powers.
The fibers of the map on components have equal sizes, proving divisibility of the counts.
Passing to a common multiple of \(N\) and an index attaining the maximum \(b\) shows that \(c_N\) divides \(b\).
The abelian transitive action factors through a group of order \(c_N\).
For \(b\mid N\) the kernel of passage to the \(b\)-cover consists of \(b\)-th powers, so all its orbits are singletons.
In particular \(c_N=c_b\), and a common multiple with a maximizing index gives \(c_b=b\).

For each compatible lattice choose its own common power cover with \(b\mid N\).
The annihilator of \(T_\Gamma T^b\) consists of the classes in \(\Gamma\) killed by \(b\), all represented in \(\Gamma_b\).
Taking annihilators reverses inclusion, so every normalized rational factor on \(\Gamma\) is fixed by \(T_{\Gamma_b}\).
Its orbit products thus give a subset of the rational factors there.
Primitivity passes to products because reduction modulo each prime is in a Laurent domain, and inclusions do not change coefficient lists.
This gives a partition up to integral Laurent units in the joint lattice.
When \(\Gamma\) contains \(\Gamma_b\), the inclusion gives the reverse refinement and hence equality.

### Heights and the common threshold

On the \(b\)-cover the \(sb\) geometric factors have shape ratio \(1/s\) to \(Q\).
In a common normal field containing the translation roots of unity, conjugation permutes all local terms and torsion translation preserves every finite minimum and every archimedean integral.
These operations act transitively together.
Additivity and primitive integral normalization give height \(m(Q)/(sb)\) for each factor.
The ambient integral direction restricts to the support difference lattice and gives width \(V/s\), a positive integer.
The directional estimate applies also when that restriction is nonprimitive.
For the uniform rate one may compare the least eligible prime to that for rank two and width \(W\) using a nonconstant coordinate.
The function \((\log x)/x\) decreases above three, and the prime two and bounded widths cost only absolute constants.

Each rational \(G^{(b)}\) meets every fiber over the \(s\) original factors in the same positive number \(k_G\) by Galois symmetry.
Adding the polytopes and heights proves (2), and counting in one fiber gives \(\sum_G k_G=b\).
In particular \(m(G)\gg s k_G g(W)\).

For \(r\ge1\), nonnegativity and the length bound give \(m(Q)\le m(F)\le H\).
Thus \(b\ll H/g(W)\ll HL/r\), and the assumed smallness makes \(b\tau\le1/4\).
The upper estimate of C147 v307 applies to the single row \(G^{(b)}\) with parameter \(k_G\tau\) regardless of its length.
The image commutes with powering and the latter preserves measure.
Hence the sum of positive errors is \(O(rb\tau)\).
Subtracting the total error, bounded below for the divisor \(Q\) of the original row, from the sum of positive errors gives a bound \(O(r\tau(H+L+b))\) for the sum of the absolute values of the negative errors.
Either bound controls its respective sign on any subset.
Dividing by the measure of a nonempty subset with total weight \(k\) gives
\[
 O\!\left(\frac{\tau L}{k}(H+L+HL/r)\right)
       =O\!\left(\frac{\tau(1+H)L^2}{k}\right).
\]
Here \(L\ge\log 2\), so decreasing the absolute threshold bounds the relative error by \(1/2\) and permits the logarithm in (4).
The simplicity assertion of v307 applies directly to the image of the parent \(Q\), even if \(F\) contains it repeatedly.
The map \(A\) is integral on the sum of any two compatible lattices, so the subset factorizations pass to the images with their units.
For an injection the restriction to every compatible lattice is injective, giving exact measure preservation and simple disjoint images with no size condition.

### Orders, records and the scope of separation

The maps given by multiplication by \(D\) on \(\Gamma\) and on the target are injections.
They preserve the orders of each parent at every irreducible child by simplicity and disjointness.
There is a positive measure child \(U\) of \(P^{(D)}\) by additivity.
The rows \(F^{(D)}, B^{(D)}\) satisfy the diameter and length hypotheses with \(W',H'\), since multiplication of exponents leaves the coefficients unchanged.
The unique parent of \(U\) for this pair must divide \(J^{(D)}\), since that divisor of the first row already contributes \(U\).
The second row therefore gives exactly (6), including order zero and nonvanishing.
No simultaneous threshold for a common cover enters this argument.
On the original lattice a nontorsion root gives a positive measure factor by the univariate height bound, or by the end coefficients in degree one.
A nonempty vanishing subsum of an irreducible row would then be a multiple of that row.
Containment of its polytope forces the quotient to have zero width in every direction, and a translate of a bounded polytope contained in itself has zero displacement.
Only a scalar multiple is possible.

A strict record below \(\log 2\) is irreducible with roots that are algebraic units and with all power degrees preserved as in C933 v35.
A prime integer cannot contribute the record.
For a rank one parent the primitive direction extends to an integral basis, so the one-variable polynomial is irreducible.
Noncollision keeps its exponent nonzero.
Any nonzero signed power of the record root has degree \(d\), forcing equality with the degree of that polynomial, bounded by the diameter since the primitive vector has length at least one.

When \(d>W\), all allowed tests are constant on the group containing \(P\).
Pairwise separation from every other positive measure factor thus makes this group a singleton.
Equations (2)–(4) give (7) for this singleton.
Along a shrinking sequence the eligible prime for a coordinate width must diverge.
For every fixed prime \(l\) this forces \(\log W>l^{h-1}\log l\) eventually, giving \(W\to\infty\) and \(h=o(\log\log W)\).
Without separation, subtraction of \(\mu<c_*g(W)\) leaves the asserted combined lower bound since \(s k_G\ge1\).
On the reciprocal tail, inversion preserves the diameter and length bounds.
Applying uniqueness to the two rows identifies the inverted parent with \(Q\), and the disjoint partition then identifies the inverted factor with \(G\).

For the separate estimate of C944 v28 one may translate by any support exponent of \(F\) before taking the dot product.
The remaining coordinates have absolute value at most \(\lceil W\rceil\).
The nonzero image has length at most \(\exp H\) and the root has infinite multiplicative order.
This verifies the box and height hypotheses with the original \(H\).
That comparison retains the arithmetic and geometric evidence limits of v28.

### The two examples

For the rank one row the powered conjugates are distinct and the root formula gives \(p\mu\).
The primitive kernel generator is \((N,-p)\), and \(N\) can be arbitrarily large in the class \(1\bmod p\).
The image contains the simple factor \(P\), giving exactly \(1/p\).

For the rank two row the Newton rectangle has side lengths \(1,p\), the length is \(2\cdot3^p\), and \((1,-pN)\) generates the kernel.
Here \(L=O(p\log p)\) and \(\tau=O(1/N)\), so both \(\theta\) and the absolute error for \(Q\) tend to zero.
Inverting both variables interchanges the blocks up to the monomial \(XY^p\).
The coprime coefficients in \(X\) give absolute irreducibility, and integrating the linear factor first gives \(p\log 2\) by the root formula, including the circle zero.
The \(p\) distinct linear factors on the \(p\)-cover are irreducible by the same coprimality test.
The determinant \(p\) in (5) forces \(b=p\).
The cover adjoining \(X^{1/p}\) is compatible since its new exponent maps to \(N\).

In the exterior count of C345 v241 the real seed \(t+2\) has exactly one exterior zero and reversal \(2t+1\).
This gives at most one exterior zero counted with multiplicity.
On the disk about \(-2\) of radius \(1/4\), the strict boundary inequality holds already for \(N=27\), the smallest value here.
The comparison polynomial has exactly one simple zero inside, so the exterior zero is simple and real by conjugation.
Its distance from \(-2\) has the stated exponential bound by the equation.
The monic polynomial \(S_N\) has constant term one, so this root is a unit.
It accounts for the whole positive measure of \(S_N\) and the reciprocal factor must coincide up to a unit by uniqueness.
An embedding fixing any positive power preserves modulus and hence fixes the root, proving degree preservation.
The nonzero integral norm bound gives \((d_N-1)\log 3\ge N\log(7/4)-\log(11/2)\).
The subsum test applies to the original row for large \(p\) and all its terms stay distinct.
Thus the proportion is asymptotic to \(1/p\), while the compatible cover already separates this contribution and its measure tends to \(\log 2\).

### Evidence and limits

I checked the relevant argument passages, selected decisions and review bindings for the project inputs below.
For C147 v307, C944 v4, C955 v1, C933 v35 and C944 v28 the texts before assessment history with one final newline matched the digests in their selected reviews.
I used these results within their recorded scope without repeating every transitive proof review.
Nguyen-Dang's Lemma 7.1 supplies the component method.
The determinant for arbitrary support rank and the maximizing denominator are justified locally.
I found no unresolved source issue in the uses checked.
I used recorded source inspections without rereading the original publications, repeating the external kernel checks or verifying the exported declarations for the two Witt steps.
I did not check development credits, priority or Task completion.
The argument leaves open whether a split group can contain a shrinking record of negligible relative measure and whether arbitrary shrinking records admit the required presentations.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C147 v309, origin](../../claims/Yin_C_G0147_v309.md#origin) | The fixed map, the component method and the limitation on splitting. |
| [Finding](#finding) | [C147 v309, statement](../../claims/Yin_C_G0147_v309.md#statement) | All compatible lattices, all ranks and directions in the stated ranges, (1)–(4), unions of groups and injections. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G0147_v309.md#components) | Orbit descent, projected determinant (5), maximality, divisibility and attainment on the b-th cover. |
| [Finding](#finding) | [Lattices](../../claims/Yin_C_G0147_v309.md#lattices) | Common power cover, dual inclusion, Galois descent, primitive partition and stability. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0147_v309.md#heights) | Local normalizations, geometric shapes, equal heights, weights and both uniform bounds. |
| [Finding](#finding) | [Errors](../../claims/Yin_C_G0147_v309.md#errors) | One-sided errors, the original threshold, all subsets and positive measure multiplicities. |
| [Finding](#finding) | [Auxiliary equations](../../claims/Yin_C_G0147_v309.md#auxiliary) | The two injections in (6), the threshold per equation and the assertion for proper subsums. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0147_v309.md#records) | Rank one, separation for (7), varying rank, combined mass, reciprocal tail and the separate individual estimate. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G0147_v309.md#examples) | Both proportions, admissibility, component count, contour, degree, reciprocity, power degrees and subsums. |
| [Finding](#finding) | [Prescribed map](../../claims/Yin_C_G0147_v307.md#statement) | The additive bounds for arbitrary divisors in (1), the threshold (2) and the unique simple parent and orders in (4). |
| [Finding](#finding) | [Injections](../../claims/Yin_C_G0147_v307.md#injective) | Haar probability, content, disjointness and simplicity, also under clearing denominators. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v307.md#consequences) | Nontorsion positivity and uniform comparison of the least primes in the proof of (10). |
| [Finding](#finding) | [Integral measure](../../claims/Yin_C_G0147_v306.md#statement) | Additivity, finiteness, nonnegativity and the coefficient length bound. |
| [Finding](#finding) | [Newton polytopes](../../claims/Yin_C_G0944_v4.md#component) | Multiplication of extreme forms and additivity of widths. |
| [Finding](#finding) | [Cover method](../../claims/Yin_C_G0944_v4.md#lattice) | Orbit products, stabilizer index and determinant method prior to the extension to lower support rank. |
| [Finding](#finding) | [Polynomial height](../../claims/Yin_C_G0955_v1.md#height) | Embedding weights, finite valuations, additivity and primitive normalization. |
| [Finding](#finding) | [Directional bound](../../claims/Yin_C_G0955_v1.md#statement) | Inequality (2) for absolute irreducibles on the support difference lattice. |
| [Finding](#finding) | [Rates](../../claims/Yin_C_G0955_v1.md#rates) | Rank two comparison and the varying rank conclusion for a positive coordinate width. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Definition (9), irreducibility, algebraic units, reciprocity on a tail and full degree of every power. |
| [Finding](#finding) | [Individual estimate](../../claims/Yin_C_G0944_v28.md#statement) | The translated box, root, coefficient length and scope of the comparison. |
| [Finding](#finding) | [Exterior count](../../claims/Yin_C_G0345_v241.md#counts) | The initial perturbation argument for any number of exterior roots, here one. |
| [Finding](#finding) | [Degree of powers](../../claims/Yin_C_G0345_v189.md#family) | The embedding argument for a conjugate unique at its modulus. |
| [Finding](#finding) | [Nguyen-Dang](../literature/ND26/Yin_U005.md#nd26-u005-isogenies) | Hexagon 2612.05226v1, Lemma 7.1, pp. 39–40, component method and original full rank condition. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Hungerford, Lemma III.6.11, pp. 162–163, applied after clearing Laurent monomials. |
| [Finding](#finding) | [Hadamard](../literature/Nay18/readme.md#edition) | Nayak, arXiv 1704.05421v2, Theorem 1.1, pp. 1–2, singleton blocks of the projected Gram matrix. |
| [Finding](#finding) | [Hadamard source check](Yin_R_G1622_v1.md#dependency-checks-and-source-attribution) | Identification and statement of the diagonal determinant inequality only. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Princeton notes of May 2023, Corollary 7.44, pp. 83–84, strict disk comparison with multiplicities. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#mahler-measure) | Deninger, preprint v1, §1, pp. 1–2, total logarithmic measure including circle roots. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2, author version pp. 1 and 4, positivity for nontorsion roots of degree at least two. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, reciprocity for sufficiently small measures of nontrivial algebraic units. |
| [Finding](#finding) | [Arithmetic evidence](../literature/ND26/Yin_U001.md#conclusion) | Recorded scope of Theorem 2.1 for the comparison with C944 v28. |
| [Finding](#finding) | [Witt steps](../literature/Ser26/Yin_U001.md#verification) | External build and correspondence assumptions retained in that comparison. |
| [Finding](#finding) | [Geometric evidence](../literature/ND26/Yin_U004.md#nd26-u004-evidence) | Recorded depth for the geometric steps of the same comparison. |
| [Finding](#finding) | [R2551](Yin_R_G2551_v1.md#finding) | Independent coverage of the prescribed map, its injections, bounds and consequences. |
| [Finding](#finding) | [R2356](Yin_R_G2356_v1.md#finding) | Coverage of the Newton polytope and full rank cover arguments. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Coverage of the height, directional estimate and prime choice. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of the strict record and degree arguments. |
| [Finding](#finding) | [R2532](Yin_R_G2532_v1.md#finding) | Coverage and limitations of the estimate for an individual root. |
| [Finding](#finding) | [R562 v241](Yin_R_G0562_v241.md#finding) | Coverage of the exterior count with multiplicity. |
| [Finding](#finding) | [R562 v189](Yin_R_G0562_v189.md#exact-length-count) | Coverage of the degree argument from a unique dominant conjugate. |
| [Finding](#finding) | [Prescribed substitution](../../strategies/Yin_S_G0048.md#transfer) | Identification of the prescribed map question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the cited decision only. |
| [Finding](#finding) | [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction from the unrestricted gap question. |
