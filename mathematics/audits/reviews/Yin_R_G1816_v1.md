---
author: Yin
---

# Recovery from simple reductions and the signed dyadic average in C147 v215

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T07:16 UTC I found the [statement and complete argument](../../claims/Yin_C_G0147_v215.md#statement) mathematically supported at their stated scopes.
Recovery assumes (1), which the separately reviewed C933 v2 supplies at its accepted external scope.
The simultaneous modifications are unconditional under the reciprocal and power-degree hypotheses.
They change the signed average on an enlarged class while the degree restriction excludes the modified data on sufficiently large grids.
Neither alternative of the unrestricted Lehmer problem follows.

I worked for Yin, the human record author, as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or an author defense.
The assignment identified the fixed input, the requested interfaces and the existence of R1812.
Before opening the claim I verified SHA-256 `E171B6FAE5C2206B03BD527504D6DAE3778FF1FFB4CDADA385BF42834E1DEF1A` for the 24,992-byte working file, lines 1–395 before any decision append.
I read the applicable rules and Task scope, then the claim, the necessary mathematical arguments and source material.
I formed my first findings before consulting the dependency decisions and prior project review findings.
I found no project erratum file.
This review makes no Claim or Task decision.

### Recovery and the information retained

In (1) the order and valuation refer to the original unit in its own field, even when testing a power.
Each reduced element has a unique order, so the sets for different \(N\) are disjoint.
The uniform relative error tends to zero throughout the interval because its left endpoint tends to infinity.
Removing the common normalization gives \(W_X\sim\mu\sum_{X\le N\le2X}\varphi(N)\).
The common-divisor count loses at most \(3X^2/4+O(X\log(2X))\) of \(X(X+1)\) pairs, including the endpoints.
Voutier's Corollary 2 applies since a rational unit is torsion, so \(W_X/d^2\gg d^{2\kappa}/\log^3(3d)\to\infty\).

If \(H\) satisfies (2) and \(H(\alpha^e)\ne0\), its principal ideal lies in each of the distinct, pairwise comaximal marked ideals.
The quotient by this principal ideal therefore surjects onto the product of their residue fields, including separate factors over a common rational prime.
Its cardinality is the absolute field norm.
The monic factorization gives \(\ell(H)\le2^d\exp(m(H))\), and the \(d\) embeddings give the upper bound \(d\log\ell(H)+de\mu\le d^2\log2+2Cd\) in (6).
The contradiction is uniform in both \(H\) and \(e\).
Conversely \(F_e\) vanishes at the labelled residues and has measure \(e\mu\) with full multiplicities.
Degree preservation makes it the minimal polynomial of \(\alpha^e\), so divisibility and monicity give uniqueness, including \(e=1\) when eligible.
The data include the residue fields and labelled elements, so this recovers every coefficient on the bounded integral class.
The argument does not reconstruct the polynomial from the scalar weight alone or test arbitrary rational denominators.
C910 v16 concerns deficient rational linear observations at fixed degree.

### Units, products and finite realization

The classes for \(A,B\) restrict compatibly, including when the odd part or the power of two is one.
Taking even \(D\) and imposing \(B\equiv1\bmod A\) is possible since \((A,D)=1\).
In (8) the factor at order one cancels twice, and precisely the orders dividing \(AB\) but neither \(A\) nor \(B\) remain.
The remaining orders exceed two, giving reciprocity and positive even degree.
The geometric sums give value one at one and inverses off one since \(Aj\equiv1\bmod D\).
On the whole grid multiplication by \(C_{A,B}\) has determinant one by the permutation \(t\mapsto t^B\) of the nonvanishing geometric sums.
Its integral inverse survives reduction even in characteristic dividing \(D\).

For (9) the common representatives are coprime to \(L\), so each of the four power maps sends the fiber over \(T\) bijectively onto the fiber over the corresponding power of \(T\).
The symmetric product is polynomial in the target, which justifies specialization through the removable singularity at one.
For (10) the kernel size \(g\) leaves \(h\) images with \(h\)-th power \(\sigma^h z^c\).
Thus the unit belongs to \(\mathbb Z[\sigma^h z^c]^\times\) inside the required field and preserves all finite valuations of the original value.
Successive preimages count every final preimage once.
Inversion of the conjugate list and even degree give the constant-one factorization of \(F_e\), so the same product law holds for the modified evaluations.

All preimages in any finite list fit one even \(D\), enlarged to include the residue orders and requested exponents.
The extra polynomial is monic reciprocal with constant one and only torsion roots, hence adds zero measure and positive degree.
For (11), \(h\mid e\mid D\) ensures \((AB,h)=1\).
At a marked residue its argument is \(\sigma^h\bar\alpha_{\mathfrak p}^{\,k}\), a \(D\)-th root, so the integral inverse proves nonvanishing without assuming separability there.
All residue conditions refer to the original unit and its field.

On the translated complete grid each image has multiplicity \(t_m\), giving (12).
For \(\eta=1\) the argument is a sign, and division by the products at proper divisors gives (3), starting at \(N=1\).
In general the order divides \(2H\), so the four distances in (7) for a nonidentity argument lie between \(2\sin(\pi/(2H))\) and two.
Möbius inversion costs at most \(\tau(N)\) terms with \(gt_m\le gc=2bs\), independently of \(e\).
Using \(b<u\log^3(3d)\), \(1/\mu<\log^3(3d)/2\), \(s\le d\) and \(N/\varphi(N)\le\tau(N)=N^{o(1)}\), the error in (4) divided by \(\mu\) is at most \(N^{-\kappa/(1+\kappa)+o(1)}\) up to a fixed factor for \(H\le N^{C_1}\).
This uniform limit needs no inverse of \(e\) modulo the shift order and gives no exact equality of general shifted means.

### Signed comparison on the original input

The chosen row in v214 has \(A=Q=F_b,\ B=1,\ R=W=1\), hence \(X=\log|F_b|\), \(F=F_b,\ G=F_{2b}\) and \(J=3M\).
Both \(F\) and \(G\) have degree \(d\), constant term one and no torsion zeros.
Their measures differ.
The root-squaring map fixes integral coefficient vectors modulo two and sends congruence modulo \(2^j\) to congruence modulo \(2^{j+1}\) for \(j\ge1\).
Starting at \(P\) gives \(2b\mid a\), also for \(b=1\).

I checked the sign and loss in v214 (11) before applying its lower bound.
Each \(B_T\) is analytic on the closed disk, with boundary modulus \(\exp(m(T))\) and value one at zero.
The Fejér mean of \(B_FB_G\) uses the nonnegative mass-one kernel \(s^{-1}|\sum_{j=0}^{s-1}z^j|^2\), so \(|K|\le1\) even at \(s=1\).
In the coefficient identity of C917 v5, \(G/F=1+az^s+O(z^{s+1})\) gives \(sa\) on the left.
After division by \(s\), the terms from differentiating \(B_F,B_G\) combine with weights \(1-2j/s\).
Cauchy–Schwarz and Parseval bound their total contribution in absolute value by \(\exp(J)\).
The analytic logarithm of the remaining quotient has Taylor coefficients at positive indices equal to twice the corresponding Fourier coefficients of \(\log|G/F|\), since the removed boundary logarithms are constant.
The radial series converge in square mean even for circle factors by square summability.
This gives \(+2\exp(J)\int K\log|G/F|\,d\nu\) for the remaining term after taking real parts.
The sum over both square roots transfers this integral to \(\int LX\,d\nu\), with the factor two on \(K(z^2)\).

For a reflected root \(x_i\) of \(Q\), v52 (1) uses \(\bar x_i\) and \(\xi=-1\).
The near cells cost \(O((1+\log^-|1+x_i^n|)/n)\) by centering at \(\log(1-|x_i|+1/n)\) and factoring the difference of powers.
The other cells cost \(O(n^{-1}\sum_{j\ge1}j^{-2})\) by the second derivative estimate.
The nonzero integral resultant gives \(\sum_i\log^-|1+x_i^n|\le d\log2+nM\).
Thus the interpolant costs \(O(M+d/n)\) against \(|L|\le3\), independently of \(s\).
The affine basis has mass \(1/n\) per node, so (13) has precisely the normalization in v214.
Division by \(2\exp(J)\) gives
\[
 \left|\mathcal A_n(F_b)-\tfrac12\exp(-J)a\right|
 \le\tfrac12+O(M+d/n).
\]
Since \(|a|\ge2b\), the stated signed lower bound follows for every allowed grid.

### The change of average and its limits

For dyadic arguments the representatives \(3,5\) give \(\Phi_{15}\), also at one.
Both \(b\) and \(2b\) divide \(k\), so \(R_{[b]}\) and \(R_{[2b]}\) give (14) with multiplicities \(rb,2rb\).
Only the second correction contributes at degree \(s\), changing \(a\) to \(a-2rb\sigma\).
The sign and index persist for \(\sigma=-\operatorname{sgn}(a)\).
For either sign the statistic uses the original weights, even in case of cancellation.

For \(1/2\le\rho<1\) the radial inequality in the proof gives an integrable majorant by a constant plus the absolute boundary logarithm for each monomial.
The exceptional zeros form a null set.
Thus the four series yield the stated mean and the single term \(-\sigma\cos(2s\theta)\) through frequency \(2s\) in the limit.
The constant coefficient of \(B_FB_G\) gives the top term \(2\exp(-J)\cos(2s\theta)\) in \(L\).
Orthogonality and the squared cosine mean \(1/2\) give (15).

The \(16s\) roots of \(\Phi_{15}(\sigma z^{2s})\) lie on the circle and avoid the dyadic grid.
The product of \(|1+\bar\gamma^n|\) is at least one by the integral resultant, and each factor is at most two.
The resulting bound on the sum of negative parts, \(16s\log2\), permits the single-kernel estimate of v52 even though the polynomial has torsion zeros elsewhere.
The cost in (13) is \(O(s/n)\) before multiplication by \(rb\), giving
\[
 \mathcal A_n(\widetilde F_b)-\mathcal A_n(F_b)
 =-\sigma rb\exp(-J)+O(rbs/n)
\]
with an absolute constant.
For fixed \(u,r\) and \(n/d\to\infty\), division by \(b\) gives error \(O(rs/n)=o(1)\), with \(\exp(-J)\ge\exp(-6u)\).
No convergence of \(J\) is required.

If \(n>d+16rbs=\deg D_b\), a polynomial of degree at most \(d\) agreeing with \(D_b\) at all \(n\) nodes would equal it identically, an impossibility.
For \(z\) of odd order, \(\sigma z^{2s}\) has order dividing \(2\operatorname{ord}(z)\), on which both exponents act trivially.
A global polynomial would therefore coincide with \(F_b\) by infinitely many equalities, contradicting the large dyadic grids.
One finite realization may depend on the entire requested list.
The modified evaluations preserve ideals of individual values, with no assertion about differences or equality of the exact complex observations.
At the original degree even one exact evaluation at a primitive \(2n\)-th root recovers the reciprocal coefficients for dyadic \(n\ge d\).
The remaining degree after subtracting the endpoints is below \(n\), and \(z^n+1\) is Eisenstein at two after translation by one.
The earlier v214 example has a fixed real pair, a growing torsion part and large absolute heights.
Neither control is an irreducible shrinking family.

Below \(\log2\), an integer polynomial of positive measure has unit content and, after discarding zero roots, a positive-measure irreducible factor with both endpoint coefficients of absolute value one.
If a power lowers degree, put \(L=\mathbb Q(\alpha^m)\) and \(\gamma=N_{E/L}(\alpha)\).
Equal moduli in each embedding fiber give \(m(\gamma)=m(\alpha)/[L:\mathbb Q(\gamma)]>0\), and the norm remains a unit.
Degree strictly decreases, and Smyth's bound gives reciprocity at the endpoint below \(\log\theta\), where \(\theta>1\) satisfies \(\theta^3-\theta-1=0\).
On a hypothetical shrinking sequence \(d\to\infty\) by Voutier and the least dyadic multiplier with \(b\mu\ge u\) tends to infinity and satisfies \(u\le b\mu<2u\) eventually.
For fixed \(u,\kappa>0\), the exact negation of the proposed subsequence test is the existence of one such sequence and \(\delta>0\) such that eventually \(|\mathcal A_n(F_b)|/b\ge\delta\) for every dyadic \(n\ge d^{1+\kappa}\).
Indeed, on a sequence without this eventual bound one can choose increasing indices and an allowed grid at each with ratio below \(1/j\) at the \(j\)-th choice.
Conversely, an eventual positive lower bound excludes these choices.
The signed bound gives \(|\mathcal A_n(F_b)|/b\ge\exp(-6u)-o(1)\) uniformly on any such sequence.
The construction produces no such sequence and gives no upper estimate on the recovered polynomials.

### Review evidence and attribution

The proof through line 192 of C933 v2 and the Ope26u unit reproduce R1812's respective digests.
In that argument the equal-field unit triple has no exceptional polynomial restriction and the constant is uniform in the field.
With \(\rho=\kappa/(1+\kappa)\), the summed field cost relative to \(\varphi(N)h\) is \(O_{\varepsilon,\kappa}(N^{-5\rho/8+o(1)})\).
The excess cyclotomic degree is \(o(\varphi(N))\), and the loss of at most \(\log N\) from bad primes in extracting valuation one is negligible.
Taking the limit before decreasing fixed \(\varepsilon\) gives the uniform input used here.
I relied on R1812 for the external verification evidence without a further formal code audit.
The proof of v214 through line 494 reproduces R1798's digest on omission of just the two MP10 attribution lines 384–385, and v52 through line 115 matches R1304.
I checked the signed comparison and the norm descent directly, retaining R0515's self-review classification.

The bibliography contains Sil14, Hoe92 and Hoe95.
The indexed PDF text of [Sil14, slide 18 of 30](https://sired.udenar.edu.co/125/2/A5-Constructing-Units-of-Integral-Group-Rings.pdf) gives \(S_i(g^j)/S_i(g)\) with both indices prime to the order, matching \(i=A,j=B,n=D\).
I could not retrieve a page image.
The [Hoe92 reproduction](https://www.academia.edu/54459505/Constructing_units_in_commutative_group_rings) identifies Proposition 2.3 but does not support a reliable transcription of its exponents.
[Hoe95, pp. 113–114, equation (*)](https://doi.org/10.4153/CJM-1995-006-4) uses the odd-order symmetric convention.
These are attribution and comparison only.
The integral construction proves the unit assertion independently.
I found no unresolved source dependency at the checked uses and did not re-audit the underlying external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v215.md#statement) | All hypotheses, normalization, simultaneous quantifiers, (1)–(5) and both degree exclusions. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v215.md#recovery) | Disjoint orders, totient count, norm comparison (6) and uniform uniqueness. |
| [Finding](#finding) | [Cyclic units](../../claims/Yin_C_G0147_v215.md#units) | Compatible representatives, (7)–(8), value at one, integral inverse and attribution. |
| [Finding](#finding) | [Preimage products](../../claims/Yin_C_G0147_v215.md#powers) | Polynomial specialization in (9), multiplicities and field units in (10), and composition. |
| [Finding](#finding) | [Finite lists](../../claims/Yin_C_G0147_v215.md#finite) | Common polynomial, measure, full powers, (11) and nonvanishing at every marked residue. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v215.md#shifts) | Complete and primitive products from (12), order bounds, inversion and uniform relative error. |
| [Finding](#finding) | [Kernel](../../claims/Yin_C_G0147_v215.md#kernel) | Original weights, interpolation pairing (13), supremum and top frequencies. |
| [Finding](#finding) | [Signed change](../../claims/Yin_C_G0147_v215.md#signed) | Both signs in (14), coefficient cancellation, boundary limits, (15), resultant and absolute error in (5). |
| [Finding](#finding) | [Degree and remaining estimate](../../claims/Yin_C_G0147_v215.md#degree) | Strict grid size, global obstruction, normalized change, lower bound and exact negation. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Relative asymptotic (1) for simple prime ideals in the original field. |
| [Finding](#finding) | [C933 inputs](../../claims/Yin_C_G0933_v2.md#inputs) | Uniform equal-field inequality (3) and scope of reliance. |
| [Finding](#finding) | [C933 scale](../../claims/Yin_C_G0933_v2.md#size) | Height floor, divisor estimates and summed length errors. |
| [Finding](#finding) | [C933 twists](../../claims/Yin_C_G0933_v2.md#twists) | Twist degree, discriminant cost and descent of radical weights. |
| [Finding](#finding) | [C933 transfer](../../claims/Yin_C_G0933_v2.md#transfer) | Relative cost, unwanted factors and order of limits. |
| [Finding](#finding) | [C933 multiplicities](../../claims/Yin_C_G0933_v2.md#simple) | Valuation one, residue order and excluded primes. |
| [Finding](#finding) | [C933 limits](../../claims/Yin_C_G0933_v2.md#limits) | Range of indices and signed mean only. |
| [Finding](#finding) | [C933 assessment](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Selection of R1812 for the precise v2 estimate. |
| [Finding](#finding) | [C147 v214](../../claims/Yin_C_G0147_v214.md#statement) | Definitions of the grid, reflection, means and the row with one entry. |
| [Finding](#finding) | [Complete product](../../claims/Yin_C_G0147_v214.md#clipping) | Resultant and negative logarithm budget for the original polynomial. |
| [Finding](#finding) | [Exact observations](../../claims/Yin_C_G0147_v214.md#rank) | Recovery at one primitive node for \(n\ge d\), including equality. |
| [Finding](#finding) | [Earlier control](../../claims/Yin_C_G0147_v214.md#countertest) | Fixed positive measure and larger squarefree class for comparison only. |
| [Finding](#finding) | [Powered control](../../claims/Yin_C_G0147_v214.md#powered) | Torsion factors and fixed real pair in (9) for comparison. |
| [Finding](#finding) | [Absolute heights](../../claims/Yin_C_G0147_v214.md#profile) | Scope of the absolute logarithmic profile, using R1798 for the sampling comparisons. |
| [Finding](#finding) | [Sign proportions](../../claims/Yin_C_G0147_v214.md#signs) | Distinction between the two signs of unweighted logarithms and the signed test. |
| [Finding](#finding) | [Dyadic powers](../../claims/Yin_C_G0147_v214.md#tower) | Full-degree pair, \(R=W=1\), first unequal coefficient and divisibility. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0147_v214.md#weights) | Original Fejér mean, affine basis and exact normalization of (11). |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0147_v214.md#signed) | Derivative signs, square preimages, interpolation and the absolute error independent of \(s\). |
| [Finding](#finding) | [Lower bound](../../claims/Yin_C_G0147_v214.md#scope) | Signed consequence of (11) restricted to the specified row and grid range. |
| [Finding](#finding) | [C147 v214 assessment](../../claims/Yin_C_G0147_v214.md#decision-clipping-and-signed-powers) | Adoption of R1798 and the later MP10 attribution. |
| [Finding](#finding) | [C147 v52](../../claims/Yin_C_G0147_v52.md#interpolation) | Single rotated grid in (1), including logarithmic singularities away from its nodes. |
| [Finding](#finding) | [Grid product](../../claims/Yin_C_G0147_v52.md#convex) | Root product only, with nonvanishing on the selected grid. |
| [Finding](#finding) | [C147 v7](../../claims/Yin_C_G0147_v7.md#sampling) | Elementary divisor estimate at every fixed positive exponent. |
| [Finding](#finding) | [C911 v1](../../claims/Yin_C_G0911_v1.md#digits) | Full-power convention, congruence (3), unit extraction, descent and reciprocity. |
| [Finding](#finding) | [C904 v244](../../claims/Yin_C_G0904_v244.md#digits) | Integral coefficient contraction including the prime two. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Norm replacement, embedding multiplicities and existence of a degree-preserving endpoint. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Signed coefficient identity (2) before absolute values and the boundary Fourier formula. |
| [Finding](#finding) | [C917 v7](../../claims/Yin_C_G0917_v7.md#transfer) | Full square-preimage product and Haar change of variables. |
| [Finding](#finding) | [C345 v206](../../claims/Yin_C_G0345_v206.md#congruence) | Companion matrix interpretation and MP10 attribution. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the deficient-rank comparison at fixed reciprocal degree. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Dimension and rank on the reciprocal coefficient space. |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Restriction to outputs of the specified linear data. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, embeddings and total logarithmic measure. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-u002) | The nonreciprocal input identified in C911. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | Sign convention and strict threshold for units. |
| [Finding](#finding) | [Smy71 U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Primary theorem on p. 169 for the endpoint of the descent. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | Integer valuations and absolute residue field cardinalities. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | Corollary 2, author edition pp. 3–4, degree and strict height bound. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Divisor factorization, monicity and integrality on pp. 3 and 6–7. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar probability and integrable boundary logarithms only. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula with boundary zeros for the coefficient calculation. |
| [Finding](#finding) | [Sil12 U001](../literature/Sil12/Yin_U001.md#sil12-u001) | Fejér weights and positivity, for comparison only. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Eisenstein at two for the translated dyadic polynomial. |
| [Finding](#finding) | [Ope26u U001](../literature/Ope26u/Yin_U001.md#equal-field) | Equal-field triple with constant independent of the field as used by C933. |
| [Finding](#finding) | [Triple normalization](../literature/Ope26u/Yin_U001.md#normalization) | One division by degree and one charge per ideal on unit triples. |
| [Finding](#finding) | [External acceptance](../literature/Ope26u/Yin_U001.md#evidence) | Scope of published comparison evidence reused through R1812. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Identification of the 2021 lecture and pagination. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Propositions 6.6–6.7 and Theorem 6.10 on principal and prime ideal norms. |
| [Finding](#finding) | [MP10](../../literature/pdf/MP10.pdf#page=2) | Printed p. 184, Theorem 1.1(ii) for the integral companion matrix at two. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Registration of the three cyclic unit references and identification of MP10 and Sut21c. |
| [Finding](#finding) | [Sil14 citation](../../claims/Yin_C_G0147_v215.md#units) | [Slide 18 of 30, last display](https://sired.udenar.edu.co/125/2/A5-Constructing-Units-of-Integral-Group-Rings.pdf) in the indexed PDF text, quotient and name only. |
| [Finding](#finding) | [Hoe92 comparison](../../claims/Yin_C_G0147_v215.md#units) | [Section 2, Proposition 2.3](https://www.academia.edu/54459505/Constructing_units_in_commutative_group_rings), identification and transcription limits. |
| [Finding](#finding) | [Hoe95 comparison](../../claims/Yin_C_G0147_v215.md#units) | [Pages 113–114, equation (*)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1EA9CD51C658BF3CE0FD2A9C9058F0E3/S0008414X00046228a.pdf/div-class-title-units-in-integral-group-rings-for-order-span-class-italic-pq-span-div.pdf#page=1), odd-order convention only. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent review of C933 v2 including the external acceptance boundary. |
| [Finding](#finding) | [R1798](Yin_R_G1798_v1.md#finding) | Independent coverage of v214, especially (11), the control class and attribution. |
| [Finding](#finding) | [R1304](Yin_R_G1304_v1.md#finding) | Independent check of v52 (1), including near cells and the rotated grid. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Coverage of the small-exponent divisor bound in v7. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent application of the degree descent and the coefficient digits. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Derivative terms, Fourier signs and boundary limits in C917 v5. |
| [Finding](#finding) | [R1214](Yin_R_G1214_v1.md#finding) | Power transfer with full multiplicities in C917 v7. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Scope of the deficient-rank result only. |
| [Finding](#finding) | [R0515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | Self-reviewed norm descent, checked directly here. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Independent coverage of coefficient contraction at two. |
| [Finding](#finding) | [R0562 v206](Yin_R_G0562_v206.md#uniform-radical-bound) | Companion matrix congruence and MP10 attribution. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the active individual Task only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total measure and unrestricted completion criteria. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives, for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 arithmetic observation requirement, for context only. |
