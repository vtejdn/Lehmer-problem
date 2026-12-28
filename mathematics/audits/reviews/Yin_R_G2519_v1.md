---
author: Yin
---

# Independent review of iterated sums of selected supports and the pole mass bound

## Finding

At 2026-12-28T13:49 UTC I found the full argument of [C147 v290](../../claims/Yin_C_G0147_v290.md#selection) valid for (1)–(8), the examples and the conditional statement about shrinking records.
I reviewed the candidate for Sheng Yin as an isolated Codex agent outside proof development.
The file before assessment had SHA-256 `C5A9B95E57E098C9EE61809D5681918736E6F27F58D075151D0FA0B426D6C5EB`.
I formed and reported initial findings from the candidate and the mathematical passages of its inputs before consulting assessment histories, prior findings and source records.
I received no development discussion, author defenses or prior verdict on the candidate.

### A single lattice for all sumsets

The order bound makes the selection finite and confines it to the nonzero nontorsion roots of the equations in \(I\).
The entire vector of orders is constant on each rational conjugacy orbit.
Products of primitive minimal polynomials therefore realize exactly the requested multiplicities, with measure zero for the empty product and positive logarithmic measure otherwise.

The level chosen in v289, immediately after the last exceptional level or zero if none was exceptional, gives a unique divisor through each relevant image point with simple specialization there.
The same level works for every selection since the exceptional levels were defined using all the equations.
The normalized product \(W\) divides the product over \(I\), and translating its Newton polytope by one point of the cofactor polytope puts it in the box of radius \(\ell nR\).
The maximal determinant basis gives an index \(A_0\le D_j\), with index one when \(j=0\).
The separate degree estimate in v289 gives \(\log D_j\ll nB\).
The geometric factors specialize nontrivially and give the prescribed nontorsion orders, leaving only a scalar, a Laurent monomial and complete cyclotomic orbits.

Write \(U\) for the support of \(W\) and \(\pi\) for restriction of characters to the curve.
Then \(tv+tE\subseteq\pi(tU)\), even if some coefficients cancel under restriction.
In the real coordinates of the chosen basis the full lattice is a union of \(A_0\) translates of \(\mathbb Z^d\).
The set \(tU\) lies in this same lattice and in one translated box of side \(2t\ell nR\).
Each coset contributes at most \((2t\ell nR+1)^d\) points, regardless of which summands gave them.
This proves (2) for every integer \(t\ge1\) without any assumption of injectivity.

Taking \(t=1\) gives \(\log(2k)\ll n(B+\log\ell)\).
With the absolute \(A\) of C345 v196 fixed, the prescribed ceiling gives \(\log t\ll\log(2k)\).
Thus (2) and \(d\le n\) give \(\log(2|tE|)\le C_0 Z\) with an absolute \(C_0\ge1\).
The polynomial to which v196 applies is \(C_wP_w\) itself, integral and of measure \(m(P_w)\), with exactly \(k\) terms.
For \(g(x)=\log(2+x)/x\), the derivative has the sign of \(x/(2+x)-\log(2+x)<0\).
Hence \(g(\log(2|tE|))\ge g(C_0 Z)\ge g(Z)/C_0\), proving (1) on its positive branch.

In the univariate example, shift each nonzero input separately and represent each occupied nonzero exponent by one variable.
The shifts preserve every tested order, and with no such exponent every input is a monomial.
Otherwise \(1\le n\le k\) for the union bound \(k\), and the displayed replacement for \(Z\) is an upper bound up to an absolute factor.
When \(\ell\le k\) and \(K\le\exp(\exp k)\) this bound is \(O(k^3\log(2k))\).
Evaluating \(g\) at that upper scale gives \(\gg k^{-3}\) for \(k\ge2\), hence the claimed ninth power after cubing.

### Arbitrary partners and pole selections

Logarithmic singularities on the circle are integrable, so the height identity follows off a finite set even with common zeros.
A common Laurent shift makes both inputs ordinary polynomials while preserving \(h\) and their quotient.
For a nonempty selection that quotient is nonconstant.
The collision in v203 gives two nonzero differences on the same translated box image, since one vanishing difference would force both to vanish.
An empty generator list or zero exponent vector would make the quotient constant.
The count of generators is \(O(1/\epsilon)\), the log radius is \(O(\epsilon^{-1}\log(2/\epsilon))\), and \(\log(1/\epsilon)=O(1+h)\).
Selecting a single preimage per occupied exponent preserves coefficient lengths, bounded by twice the digit bound times the shift set size.
These estimates give the stated bounds on \(n,H,\log(2+R)\) without a pole hypothesis, and integrality gives \(\log S\le H\).

The signed order of the quotient survives cancellation and \(\sigma(e_1-e_2)\le e_1+e_2\).
For \(I=\{1,2\}\) we get \(Z\le\exp(O(1+h))\), so the lower bound in (1) gives (3) by \(\log(2+Z)\ge\log 2\).
For (4), avoiding the primitive irreducible \(P\) excludes a common nonzero root, since such a root forces divisibility after clearing a Laurent monomial.
Positive measure excludes a cyclotomic \(P\), and \(P(0)\ne0\) excludes a root at zero.
The negative orders thus select \(P\) up to sign, and substituting \(h=\mu+\int\log^+|Q/P|\,d\omega\) in (3) gives (4).

Positive disk mass ensures a nonzero germ for v201.
Its reduced integral denominator has constant term one, so Jensen's formula counts exactly the interior poles with their multiplicities.
The finite pole sum tends to \(\mu_*\), and Fatou's lemma for the positive logarithm gives \(h\le H_*\) along the given radii, including when there are boundary poles.
Removing the cyclotomic factors leaves the full measure intact.
At each selected pole order \(s\) take any fixed \(1\le\sigma(-s)\le s\) and set \(\sigma\) to zero elsewhere.
Each primitive factor retained divides \(D\) and has constant term of modulus one, so the measure of the selection also equals the corresponding weighted disk sum.
Equation (3) now gives (5) for each nonempty selection.

For finite exterior sum at most one, the distinct nodes and nonzero weights give genuine simple poles by local normal convergence away from the listed poles.
The transform estimate of v201 contributes \(2\log(1+(1+8\sqrt2)\sqrt V)\), bounded by an absolute constant plus \(\log(1+V)\).
The pole term is at most one, giving (6) by exponentiating, with the larger and infinite sums covered by reducing \(c\).
For the multiplier, the single simple pole and \(0<\mu\le1\) bound the pole term by one.
The radial limsup in v285 allows another absolute unit of slack in choosing a sequence, giving \(H_*\le C+\Gamma\).
Rearranging (5) yields \(e^\Gamma\ge c\mu^{-c'}\), and for the stated monic circle-root polynomial the mean logarithm of its squared modulus is zero while its mean square is \(\sum_j|r_j|^2\).

### Powers, forms and the remaining quantifier

The pair \(A^k,P B_0^k\) has height \(\mu+k\,m(B_0)+\Gamma_k\).
Its signed orders reduce modulo \(k\) to the negatives of the orders of \(P\) even at common zeros.
The indicator of the negatives of any set of nonzero classes is bounded by the absolute signed order.
Every nonempty selection here is of nontorsion points as in (3).
Its primitive squarefree polynomial divides \(P\) by the content formula after shifting, so its measure lies in \((0,\mu]\).
Monotonicity of \(\log^+(1/x)\) gives (7) uniformly in \(k\).

For the integral semidefinite form all coefficient vectors before the first of positive quadratic value \(q\) lie in the kernel.
The projection therefore has initial coefficient \(q\ge1\) and satisfies \(2\log q\le 2m(A)\le\log q+m(G_0)\).
Subtracting and bounding \(m(G_0)\) by \(\mu+\Gamma_G+2m(B_0)\) gives the quoted cost of projection.
Using \(\Gamma_2\le\log q+\Gamma_G\) in (7) gives (8) with an absolute constant.
When \(m(B_0)=0\), the bounded terms are absorbed for sufficiently small \(\mu>0\), and the logarithmic cost of a constant majorant is its positive logarithm.

Failure of the unrestricted gap would supply shrinking strict degree records by attainment at each degree bound.
They are eventually primitive and irreducible with nonzero constant term by minimality and nonnegativity on integral factors.
Dividing (4) by \(\log(1/\mu)\) gives a positive lower limit on every such sequence of partners, excluding convergence of the normalized cost to zero even on a subsequence.
Existence of such partners remains unproved, and equal order vectors cannot be separated by these selectors.

### Sources and limits

I checked the selected decisions, the relevant portions of the prior independent findings below and the cited source records at their stated scopes.
The comparison with Ringer concerns the qualitative criterion in Chapter IV of Hexagon 2612.06106v1.
The present argument uses the project's integer presentation, without assuming the preprint's coprimality condition or relying on its completion theorem.
The earlier record cost and double exponential estimate also serve only as comparisons.
The attribution to Berstel and Reutenauer requested by R1477 is present in v201, and v203 explicitly uses the normalized arclength required by R1480.
I found no unresolved source issue affecting this argument.
I did not re-audit the original publications, all upstream proofs or development history.
This finding concerns the intermediate Claim and does not assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v290.md#origin) | Mathematical scope of the comparisons and the single lattice index. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0147_v290.md#selection) | All data, order rules, primitive normalization, positive branch and uniform constants in (1). |
| [Finding](#finding) | [Sumsets](../../claims/Yin_C_G0147_v290.md#sumsets) | Every positive summand count in (2), the prescribed growing count, (1) and the translated examples. |
| [Finding](#finding) | [Partners](../../claims/Yin_C_G0147_v290.md#partners) | All unreduced integral Laurent pairs, every allowed signed selector, (3) and unrestricted degree in (4). |
| [Finding](#finding) | [Poles](../../claims/Yin_C_G0147_v290.md#poles) | Sequence of radii, (5), pole levels, (6) for finite or countable lists and the multiplier conclusions. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0147_v290.md#powers) | All nonzero residue selections in (7), every finite matrix size in (8), denominators and constant majorants. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0147_v290.md#limits) | Subsequence criterion for every shrinking record sequence and inability to distinguish equal order vectors. |
| [Finding](#finding) | [Lehmer contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure over all nonzero integer polynomials for the conditional implication only. |
| [Finding](#finding) | [Circle cost](../../claims/Yin_C_G0933_v212.md#records) | Fixed-penalty record comparison only. |
| [Finding](#finding) | [Ringer](../literature/Rin26/readme.md#completion) | Theorem IV.1.1 and Corollary IV.5.1 on pp. 96–99 as qualitative comparisons only. |
| [Finding](#finding) | [Earlier pole bound](../../claims/Yin_C_G0147_v288.md#poles) | Same radial hypothesis and double exponential comparison. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability, natural logarithms and integrability. |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure, multiplicativity and Kronecker's criterion for products. |
| [Finding](#finding) | [Bell](../literature/Bel17/Yin_U001.md#bel17-u001) | Integral cyclotomic polynomials and the rational conjugacy orbit of primitive roots. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitivity and divisibility after clearing denominators. |
| [Finding](#finding) | [Jensen's formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Center value, pole weights via denominator zeros and boundary singularities. |
| [Finding](#finding) | [Order budget](../../claims/Yin_C_G0147_v289.md#selection) | Identical data, nonzero specializations, nontorsion points and arbitrary rules. |
| [Finding](#finding) | [Level](../../claims/Yin_C_G0147_v289.md#flag) | One level for all order vectors, including the terminal unramified map. |
| [Finding](#finding) | [Tangency](../../claims/Yin_C_G0147_v289.md#derivative) | Direction on the smaller torus and the order surviving differentiation. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0147_v289.md#height) | Uniform bound on the logarithm of the degree, independent of the list length. |
| [Finding](#finding) | [Factor support](../../claims/Yin_C_G0147_v289.md#count) | Exact specialization, translated Newton polytope and index of the chosen real basis. |
| [Finding](#finding) | [Character count](../../claims/Yin_C_G0147_v288.md#count) | Maximal minor, coordinate bounds and lattice cosets. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_G0147_v287.md#lower) | Equality of absolute complementary minors for saturated lattices. |
| [Finding](#finding) | [Degree comparison](../literature/AAS25/Yin_U002.md#inputs) | Degree lower bound by the largest absolute minor. |
| [Finding](#finding) | [Iterated sumset](../../claims/Yin_C_G0345_v196.md#statement) | (1) for the full univariate integer polynomial with arbitrary cyclotomic factors and prescribed ceiling. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0345_v196.md#collision) | The support used with repetitions, including collisions modulo the prime. |
| [Finding](#finding) | [Row descent](../../claims/Yin_C_G0345_v196.md#descent) | Uniform choice of the absolute constant and preservation of the original sumset bound. |
| [Finding](#finding) | [Signed selection](../../claims/Yin_C_G0147_v289.md#layers) | Lifting a nonconstant rational function without degree, pole or coprimality restrictions. |
| [Finding](#finding) | [Pair convention](../../claims/Yin_C_G0147_v203.md#estimate) | Height of two integral polynomials with normalized arclength. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Number of generators, enlargement factor and terminal radius. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Integer collision, both nonzero differences and coefficient lengths. |
| [Finding](#finding) | [Common box](../../claims/Yin_C_G0147_v285.md#box) | Same translation and box in (B), with nonconstancy ensuring positive rank. |
| [Finding](#finding) | [Integral series](../../claims/Yin_C_G0147_v201.md#poles) | Rationality, coprime normalization and equality with disk mass in (2)–(3). |
| [Finding](#finding) | [Boundary height](../../claims/Yin_C_G0147_v285.md#gap) | Fatou's lemma along the prescribed sequence and the reduced pair height. |
| [Finding](#finding) | [Moment hypotheses](../../claims/Yin_C_G0147_v201.md#moments) | Complex disk measure, distinct exterior nodes with nonzero weights, variation and integral moments. |
| [Finding](#finding) | [Moment transform](../../claims/Yin_C_G0147_v201.md#transform) | Exact pole list for finite expansion and the logarithmic estimate following (4). |
| [Finding](#finding) | [Multiplier](../../claims/Yin_C_G0147_v285.md#statement) | Identity (1), prescribed support, cost and monic circle-root case. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0147_v285.md#proof) | Meromorphic continuation and (4) with one simple disk pole and mass at most one. |
| [Finding](#finding) | [Order test](../../claims/Yin_C_G0147_v289.md#powers) | Arbitrary nonzero classes modulo the power and the primitive squarefree divisor. |
| [Finding](#finding) | [Integral form](../../claims/Yin_C_G0147_v289.md#gram) | First coefficient of positive value and scalar projection for a semidefinite integer matrix. |
| [Finding](#finding) | [Denominator](../../claims/Yin_C_G0147_v289.md#denominators) | Both denominator costs and the projected inequality on the circle. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment, strict decreases to zero under failure of the gap and eventual applicability of (4). |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Independent coverage of the v289 flag, simultaneous selection, signed orders and projection. |
| [Finding](#finding) | [R562 v196](Yin_R_G0562_v196.md#iterated-sumset-gap) | Independent coverage of the univariate whole-polynomial bound and uniform descent. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent coverage of v203 for normalized arclength, shifts and collisions. |
| [Finding](#finding) | [R1477](Yin_R_G1477_v1.md#finding) | Independent coverage of the v201 series, reduced denominator and moment estimates. |
| [Finding](#finding) | [R2485](Yin_R_G2485_v1.md#finding) | Boundary height, common box and radial estimate in v285. |
| [Finding](#finding) | [R2488](Yin_R_G2488_v1.md#finding) | Character count and earlier exponential scales in v288. |
| [Finding](#finding) | [R2517](Yin_R_G2517_v1.md#finding) | Scope of the v212 cost on shrinking records. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Record reduction and degree minimality in v35. |
