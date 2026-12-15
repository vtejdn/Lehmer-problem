---
author: Yin
---

# Independent review of signed cancellation on a complete coset

<a id="finding"></a>
## Bounds for the whole polynomial and the example

At 2026-12-15T08:40 UTC I found the full statement of [G0345 v932](../../claims/Yin_C_G0345_v932.md#statement) supported, including (1)–(10), the growing support for both signs and the stated limitations.
The uniform gap concerns the whole difference after common factors are removed, for each fixed positive lower bound on \(q/L\).
I found no unresolved mathematical dependency.
There is a source qualification concerning the precise location of the product formula below.

Yin is the human record author.
I was the separate Codex reviewer, outside proof development and repair, with no collaborator dialogue, development notes or proposer defense.
I verified the supplied SHA-256 before inspecting the 13,991-byte working candidate, lines 1–270 before any assessment append.
Its digest was `779187C5A09596E16FB96470CBC05930DD91A059D7FA6CDF12B92997109F7998`.
I read the applicable rules, Task and allocation, then the candidate, the necessary mathematical arguments and source formulas.
I formed my first findings before consulting the earlier assessment decisions and project review findings.
I then compared the relevant bindings and checked the source passages and the dependency interfaces below.
There was no local mathematics erratum.
This finding makes no Claim or Task decision.

### Reduction and recovery of the signed multiplicities

Only \(\Phi_1=z-1\) has negative constant term, so its exponents in both products and their minimum are even.
The monic gcd has logarithmic measure zero and constant term one.
Dividing by it reduces both degrees equally and preserves \(Y/X\) and the total logarithmic measure of the difference.
All subsequent degrees and occupied roots refer to the reduced pair.
Inversion preserves each root multiset, and the leading and constant coefficients fix the reversal scalar.
The degree \(D\) reversal of \(z^\ell Y\) is \(z^{D-\ell-\deg Y}Y=z^\ell Y\).
Since \(D-\ell<D\) and \(\ell>0\), \(P\) is monic reciprocal of degree \(D\) with \(P(0)=1\).
Both circle logarithms have mean zero, giving the two expressions for \(H\).

For radii between \(1/2\) and one, the square of the distance from \(re^{it}\) to one is \((1-r)^2+4r\sin^2(t/2)\).
This gives an integrable absolute logarithmic majorant near zero, and convergence is uniform away from zero modulo \(2\pi\).
The Fourier coefficient of \(\log|1-re^{it}|\) at frequency \(n>0\) is \(-r^n/(2n)\) for \(r<1\) and thus tends to \(-1/(2n)\).
Translation to \(\zeta_j\) contributes \(\zeta_j^{-n}\), giving (4) with every multiplicity.

In the range \(1\le n\le2L-1\), the two indices in a pair range from 0 to \(L-1\), so \(r_n=\min(n,2L-n)\).
The weights are \(r_L=L\) and \((r_h,r_{h+L})=(h,L-h)\) for \(1\le h<L\).
In particular both endpoints have weight one and for \(L=1\) there is just the central term.
The factor \(n\) in \(K\) cancels \(1/n\) in (4), leaving \(r_n/L^2\) after multiplication by \(-2\).
Every residue therefore has weight \(1/L\) in (5), including residue zero from \(S_L=-2\ell\).
Orthogonality gives \(b_j\) with the indicated sign.

Splitting \(a+b+1\) symmetrically gives the factor \(2z/L^2\) in the product for \(K\).
On any rotated grid the two mean squares are \(\sum_{a=0}^{L-1}(a+1/2)^2=L(4L^2-1)/12\) and \(L\).
Thus the mean modulus is at most \(\sqrt{(4L^2-1)/(3L^2)}\le2\).
Summing (5) in absolute value costs at most \(4L\|f\|_1=8LH\).
Coprimality makes the left sum \(\deg X+\deg Y\ge D\), so \(H>0\).
The full list \(b_j\) separates the two monic products by its negative and positive parts and determines \(\ell\) by its sum.
With the supplied sign this determines every coefficient of \(P\).
The scalar \(H\) alone is never used for such recovery.
No rank assertion for a rational linear observation of an arbitrary reciprocal input is needed.

### The poles of \(G\) and the signed integral

The logarithmic derivative of a factor of multiplicity \(b_j\) contributes \(b_jz/(z-\zeta_j)\), even for a negative exponent.
At an occupied point \(G\) has a simple pole of residue \(b_j\zeta_j\).
It is \(W\) that has a finite value there, equal to \(L\zeta_j^{L-1}b_j\zeta_j=Lb_j\).
At an unoccupied point \(G\) is regular and \(W\) vanishes.
The factor \(z^L-1\) clears each cyclotomic logarithmic derivative integrally since every order divides \(L\).
The constant term of \(W\) is \(-\ell\), and the coefficient at degree \(L\) is \(\ell+\sum_j b_j=-\ell\), with no higher terms.

All \(q\) points of the coset are distinct and have \(|W|\ge L\).
For a root \(\alpha\) of \(W\) their distance product is \(|\alpha^q-\xi^q|\le2\max(1,|\alpha|)^q\).
Counting each occurrence and multiplying by \(|\operatorname{lc} W|^q\) gives the upper product \(2^{\deg W}\exp(qm(W))\).
Since \(m(z^L-1)=0\), division gives (8) even with cancellations off the coset.
The argument includes \(q=1\) and \(q=L\).

From \(F=1-R\) one gets \(A=-RG/F\) and \(A-G=-G/F\).
Both \(F(0)=1\) and \(G(0)=\ell\) are nonzero.
The log of the maximum in (9) is almost everywhere \(\log|G|+f_+-\log|F|\), a sum of integrable terms even at coincident zeros or poles.
Its integral is \(m(G)+H-m(P)\).

I checked (10) of G0345 v901 for each of \(P,X,Y\).
In \(2J_T-\deg T=-U_o+\overline{U_i}\), circle roots belong to the outside sum and the inside term is \((z+\alpha)/(z-\alpha)\) after conjugation on the circle.
Each repeated root contributes separately.
Each \(1+U/D\) has real part at least one in the disk and no interior pole, so its mean boundary logarithm is \(\log(1+U(0)/D)\le\log2\).
Its modulus majorizes both one and \(|U|/D\) almost everywhere.
The factor \(3/2\) for the normalized derivative therefore gives an integral at most \(\log6\), also for a constant product.
In \(A-G=J_P-J_Y-\ell\) the \(J_X\) terms cancel.
The bound by three times the product of normalized maxima after division by \(D\) gives \(C=\log3+3\log6\) as an admissible absolute loss.
This proves the lower half of (1) using (8).
The upper bound follows from \(|F|\le2\max(1,|R|)\), and \(D/L\le8H\le8(1+H)\) gives (2) without a sign restriction on \(\log(D/L)\).

### Separation and the order of the quantifiers

In G0147 v204 take the original pair \((P,1)\), the two correcting products \(1,X\) and \(w=0\).
The constants at zero are one and the measure parameter is exactly \(\mu=m(P)\).
For \(\mu>0\) monicity supplies an exterior root, which no factor of \(X\) can remove.
The theorem permits repeated and common factors, and requires neither irreducibility nor distinct powered conjugates.
The fixed-range frequency hypothesis elsewhere in G0345 v901 is unnecessary here.

I followed G0147 v204 through (1) and compared R1481 and the same use in R1490.
In particular, the transfer from G0909 v4 uses its coefficient and operator arguments only.
The old noncancellation proof assuming distinct bases up to roots of unity would not justify this application.
In v204 the maximal common substitution is removed on the nontorsion part, while each binomial is discarded or has its index divided with its integer weight unchanged.
The operator cost is at most \(\prod_{p\in\Pi}(p+1)/(p-1)=O(1)\).
A discrepant signed order moves inside the disk by conjugating the inverse algebraic integer and lifts under the power map away from zero.
For \(N\le Y^{(\log2)/64}\) in that proof, \(s(2N)^4=o(Y/\log Y)\) and \(2^{s+1}N/Y=o(1)\).
The remaining blocks distinguish the same exponent classes.
At the first possible order of each rotated polynomial the Taylor coefficient is a nonempty sum of distinct characters with nonzero coefficients.
Their number is below the least prime divisor even for prime-power rotations.
The union bound gives simultaneous minima on every nonempty subproduct and hence a nonzero mixed difference of signed orders.

For every proper divisor \(k\) of the selected squarefree \(r\), a prime missing from \(k\) kills the contributions of powers \(b>1\) dividing \(k\) by invariance on the larger fiber radius.
The \(b=1\) contribution survives with sign \(\mu_{\rm M}(k)\).
Fiber orders add with their multiplicities.
Successive binomial cancellation makes the first coprime log coefficient integral, and the congruences give divisibility by \(k\).
The unreduced rotated pair has equal degrees and summed measure at most \(2^s(1+2Y)^s e^{-L'}<\log2\), where \(L'=\log(1/\mu)\).
The first inequality of G0917 v5 permits common circle zeros and gives the normalized row bound \(3/16-1/(2^{s+1}k)\ge1/8\).
The input frequencies \(bn\) with \((n,r)=1\) have gcd \(b\) with \(r\).
The joint squared norm thus costs at most \(e^{2s/Y}\), and the \(2^s-1\) rows contradict the centered norm bound \(O(N)\) since \(2^{s/2}/N\to\infty\).

The height of the actual integral pair \((P,X)\) is \((\mu+\|\log|P/X|\|_1)/2\).
The presentation bound of G0147 v203 uses normalized arclength here, as required by R1480.
The two normalized series have combined squared coefficient mass at most two.
Division by their common analytic denominator scales the first nonzero integer coefficient of a polynomial combination by the exponential of minus the pair height.
The translate bound and digit estimates give a rounding collision at one quarter of that separation and hence an exact integral presentation.
The double exponential length bounds its support.
Taking two logarithms against the lower support bound gives the divergence in v204 (1), with constants independent of all multiplicities.

Consequently, along any sequence with \(0<\mu\to0\),
\[
 c_0\log\log(1/\mu)\le\|\log|P/X|\|_1
 =2\int\log^+|F|\,d\nu-\mu\le2(H+\log2)
\]
eventually for an absolute \(c_0>0\).
Thus \(H\to\infty\), and (2) forces \(L/q\to\infty\) for every choice of admissible grids and surviving cosets.
Indeed \(H-\log(1+H)\to\infty\), and a bounded subsequence of \(L/q\) would contradict (2).
Negating (3) for one fixed \(c\) would give \(0<m(P_i)<1/i\) with \(L_i/q_i\le1/c\) throughout.
This proves (3) while allowing zero measure.

### The integer example and its limits

For each odd divisor \(s>1\) of \(M\), the two orders \(s,2s\) contribute \(\varphi(s)\) to each degree.
Their total per side is \(M-1\).
The orders one and two add four to \(X\) and two to \(Y\), giving the asserted delay, coprimality and full grid.
Inversion permutes primitive roots, so the frequency-one contributions from those two special orders are \(-4,-2\) and each other pair contributes two.
Hence \(S_1=2^{k+1}-8\), and \(|S_1|\le4H\) gives \(H\ge2^{k-1}-2\).
Here \(D/L=(M+3)/(2M)\le1\), proving (10) directly from (1) for either sign.

When all primes exceed \(k\), divisor inversion through degree \(k\) retains only indices one and two.
For each \(s>1\) dividing \(M\) the resulting factors are \((1-z)^{\mu_{\rm M}(s)}\) and \((1+z)^{\mu_{\rm M}(s)}\).
Toggling one prime exchanges the signs on all divisors, so excluding one leaves \(u=2^{k-1}\) negative and \(u-1\) positive Möbius values.
Thus \(X(z)\) and \(Y(-z)\) agree through degree \(k\) with \((1+z)^{u-1}/(1-z)^{u-4}\) and \((1+z)^{u-1}/(1-z)^{u-2}\), respectively.
Both coefficient lists are strictly positive in this range since \(u>4\).
Writing their actual coefficients as \(x_j,y_j\), one has \([z^j]P=x_j+\sigma(-1)^j y_{j-1}\) for \(1\le j\le k\).
The even indices for \(\sigma=1\) and the odd indices for \(\sigma=-1\) each give at least \(\lfloor k/2\rfloor\) occupied exponents.
As an arithmetic check I also formed the cyclotomic polynomials by exact division of \(z^s-1\) by the factors of proper divisor order for \(M=5\cdot7\cdot11\cdot13\).
Multiplication gives the coefficients from degree zero through four of \(X-zY\) as \((1,10,72,125,924)\) and of \(X+zY\) as \((1,12,46,293,196)\).

For a nontorsion root \(\alpha\), monicity and constant term one give a unit, the relation uses \(\eta=\sigma\alpha\) with both residual polynomials one, and the largest surviving order is \(2M\).
For each fixed \(0<\lambda<1\), \((2M)^{1-\lambda}/(M+3)\to0\).
The threshold for an individual degree from G0933 v3 is therefore compatible with the total degree.
This comparison uses its recorded external scope only and supplies no premise for (1)–(10).

A large count need not supply the required coset in general.
For instance, on a grid of odd prime size \(L\), the roots of \(X=\Phi_L,\ Y=1\) occupy \(L-1\) points but admit only \(q=1\).
The argument leaves vanishing coset fractions open.
Removing the full cyclotomic divisor preserves the sum of the remaining factor measures with multiplicities.
A lower bound for that sum alone gives no positive lower bound for its smallest summand when a large nontorsion complement is allowed.
The example excludes shrinking total measure for that family and supplies neither a fixed-window counterexample for irreducible units nor a resolution of the unrestricted Lehmer problem.

### Source completeness

I checked the local Den09 arXiv v1, §1, pp. 1–2, for the Haar probability convention and integrability of the logarithm of a nonzero Laurent polynomial.
The text mentions Jensen's formula but does not print the general leading-coefficient formula attributed there in v932, line 31.
The linked Den09 unit gives the correct formula.
I verified it explicitly in Smy08, arXiv v2, printed p. 322, (1)–(2) and the following Jensen identity.
Applying it separately to numerator and denominator gives the rational version.
The normalized-height sentence in Den09 is unused.
For precise attribution the product formula belongs with this Smy08 locator.
This is a citation qualification only.

In Smy08, §4.1, p. 325, the display before (10) has constant term \(1/2\).
Twice that display with \(K=L-1\) gives the coefficients \(r_n/L\) at \(n-L\) in the normalization of G0917 v177.
The pair count covers all lengths independently of the even-length restriction on the sign construction there.
In Bel17, 12 April 2017, I checked pp. 1–3, 6–7, 13–14 and 28 for the primitive sums, factorization and inversion, integrality, constant terms, Ramanujan sums, disk expansion and finite Fourier normalization.
Lemma 15 at frequency one and the primitive-root definition on p. 1 agree with the direct divisor calculation.
Theorem 16 concerns the open disk for orders greater than one.
The single-root boundary passage is justified separately above.

For the separation proof I used the recorded source inspections and R1481 at the scopes bound below.
In particular the prime count needs only modulus one, the sublevel estimate uses imaginary frequencies, and the character estimate allows nonsquarefree group orders.
I accept these established inputs at statement and applicability depth without a new audit of the original proofs.
I found no circular reliance or outstanding source identification affecting the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [G0345 v932](../../claims/Yin_C_G0345_v932.md#statement) | All hypotheses, common-factor reduction, conventions, both signs, (1)–(3) and the announced example. |
| [Finding](#finding) | [Signed orders](../../claims/Yin_C_G0345_v932.md#fourier) | Boundary limit, every kernel weight, residue zero, shifted grids, (4)–(6) and exact recovery. |
| [Finding](#finding) | [Complete coset](../../claims/Yin_C_G0345_v932.md#grid) | Poles and removable values, integral clearing, leading coefficient, all multiplicities and (7)–(8). |
| [Finding](#finding) | [Cancellation and gap](../../claims/Yin_C_G0345_v932.md#cancellation) | Identity (9), normalized logarithmic derivatives, (1)–(2), separation for the actual pair and the full quantifiers in (3). |
| [Finding](#finding) | [Integer example](../../claims/Yin_C_G0345_v932.md#example) | Orders, degrees, first Fourier coefficient, (10), truncated products and occupied exponents of each actual difference. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0345_v932.md#limits) | Largest order, comparison of degrees, coset versus count, whole product and individual factors. |
| [Finding](#finding) | [G0345 v91](../../claims/Yin_C_G0345_v91.md#fourier) | Single-root radial limit and translated coefficients, plus the squarefree primitive sum at frequency one. |
| [Finding](#finding) | [G0917 v177](../../claims/Yin_C_G0917_v177.md#band) | Fejér normalization only, with the length restriction on the separate sign construction retained. |
| [Finding](#finding) | [G0345 v901](../../claims/Yin_C_G0345_v901.md#statement) | Alignment, reduction and earlier degree loss for comparison. |
| [Finding](#finding) | [Boundary identity](../../claims/Yin_C_G0345_v901.md#identity) | Equation (3) at radius one with the logarithmic derivative of F denoted by A here. |
| [Finding](#finding) | [Derivative estimate](../../claims/Yin_C_G0345_v901.md#boundary) | Proof of (10) for degree at most D, including repeated circle roots and constants. |
| [Finding](#finding) | [Separation argument](../../claims/Yin_C_G0345_v901.md#frequencies) | Last norm comparison and specialization to P and 1, without imposing the bounded frequency range. |
| [Finding](#finding) | [G0147 v130](../../claims/Yin_C_G0147_v130.md#coordinates) | Finite binomial coordinates by divisor inversion, including constant signs. |
| [Finding](#finding) | [G0147 v204](../../claims/Yin_C_G0147_v204.md#separation) | Equation (1) for the whole P and 1, correction 1/X, center zero and arbitrary multiplicities. |
| [Finding](#finding) | [Substitutions](../../claims/Yin_C_G0147_v204.md#periods) | Integral normalization, interior conjugation, lifting of orders and bounded removal of substitutions. |
| [Finding](#finding) | [Distinguishing primes](../../claims/Yin_C_G0147_v204.md#blocks) | Centered second moment, deletion budget and partitions for simultaneous blocks. |
| [Finding](#finding) | [Rotation differences](../../claims/Yin_C_G0147_v204.md#rotations) | Taylor minima on every subproduct, maximal discrepancy radius and projection. |
| [Finding](#finding) | [Powered lists](../../claims/Yin_C_G0147_v204.md#powers) | Signed fiber sums for proper divisors, first coprime coefficient and divisibility. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_G0147_v204.md#rows) | Unreduced rotations, coefficient size, disjoint inputs and support contradiction. |
| [Finding](#finding) | [Logarithmic separation](../../claims/Yin_C_G0147_v204.md#consequences) | Passage from integral length and support to (1), through the centered inequality only. |
| [Finding](#finding) | [G0917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | First inequality of (1) for equal-degree complex pairs with constant term one and possible common factors. |
| [Finding](#finding) | [G0909 v4](../../claims/Yin_C_G0909_v4.md#mixed) | Congruences, first coefficient and rotation normalization, excluding the older existence argument. |
| [Finding](#finding) | [Quadratic bound](../../claims/Yin_C_G0909_v4.md#operators) | Disjoint frequency sets and the sum over divisor weights, allowing different rotations by row. |
| [Finding](#finding) | [G0147 v199](../../claims/Yin_C_G0147_v199.md#height) | Identity (1) on an unreduced integer pair. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Disk majorant, coefficient energy and separation by the first nonzero integer. |
| [Finding](#finding) | [Digit moments](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison, second and fourth moments for the rounding bound. |
| [Finding](#finding) | [G0147 v203](../../claims/Yin_C_G0147_v203.md#estimate) | Double exponential length for the actual normalized arclength and integer polynomials. |
| [Finding](#finding) | [Translates](../../claims/Yin_C_G0147_v203.md#shifts) | Cardinality ratio, disjoint mass and dependence on the cutoff. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Finite joint entropy, strict deficit, coefficient separation and length of the resulting presentation. |
| [Finding](#finding) | [G0933 v3](../../claims/Yin_C_G0933_v3.md#statement) | Unit relation with both residual polynomials one and eventual threshold, for comparison only. |
| [Finding](#finding) | [Largest index](../../claims/Yin_C_G0933_v3.md#maximal) | Surviving order and exponent substitution for each fixed lambda, for comparison only. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Total measure, probability convention and integrable boundary singularities. |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | Section 1, pp. 1–2, actual scope of the integral definition and mention of Jensen. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Unnormalized root product and its constant-polynomial convention. |
| [Finding](#finding) | [Smy08 v2, p. 322](../../literature/pdf/Smy08.pdf#page=1) | Equations (1)–(2) and the one-root Jensen identity, with leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula (1.2) with boundary zeros, applied to numerator and denominator. |
| [Finding](#finding) | [Smy08 U001, §4.1](../literature/Smy08/Yin_U001.md#smy08-u001) | Fejér identity and its real phase-centered square only. |
| [Finding](#finding) | [Smy08 v2, p. 325](../../literature/pdf/Smy08.pdf#page=4) | Printed display before (10), conversion from cosine to complex weights. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive factorization and integrality for every order dividing L. |
| [Finding](#finding) | [Bel17, pp. 1–3](../../literature/pdf/Bel17--author-2017.pdf#page=1) | Primitive sums, divisor identities and Lemma 1 with the sign adjusted at zero. |
| [Finding](#finding) | [Bel17, pp. 6–7](../../literature/pdf/Bel17--author-2017.pdf#page=6) | Theorem 7 and Lemma 8 for integer coefficients and constant terms. |
| [Finding](#finding) | [Bel17, pp. 13–14](../../literature/pdf/Bel17--author-2017.pdf#page=13) | Lemma 15 at frequency one and scope of the disk expansion in Theorem 16. |
| [Finding](#finding) | [Bel17, p. 28](../../literature/pdf/Bel17--author-2017.pdf#page=28) | Finite Fourier inversion and squared norms on a grid. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic reversals when removing common factors in separation. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 at modulus one for the dyadic prime interval. |
| [Finding](#finding) | [MV226 U001](../literature/MV226/Yin_U001.md#mv226-u001) | Version 1.0, Section 3, for the Kronecker input. |
| [Finding](#finding) | [Interior conjugate](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Closed disk criterion for the minimal polynomial of an inverse root. |
| [Finding](#finding) | [BS13 U001](../literature/BS13/Yin_U001.md#bs13-u001) | Theorem 2.1 on a full period with purely imaginary frequencies and a measurable sublevel set. |
| [Finding](#finding) | [Mes06 U001](../literature/Mes06/Yin_U001.md#mes06-u001) | Theorem 1.2 on the dual group with support below the least prime divisor. |
| [Finding](#finding) | [R0562 v91](Yin_R_G0562_v91.md#cyclotomic-monomial-growth) | Prior independent coverage of the boundary logarithm and primitive coefficients. |
| [Finding](#finding) | [R1787](Yin_R_G1787_v1.md#finding) | Prior independent coverage of the finite kernel normalization and Smy08 conversion. |
| [Finding](#finding) | [R1383](Yin_R_G1383_v1.md#finding) | Prior independent coverage of the divisor inversion in G0147 v130. |
| [Finding](#finding) | [R1490](Yin_R_G1490_v1.md#finding) | Prior independent coverage of the boundary identity, derivative estimate and same separation application in v901. |
| [Finding](#finding) | [R1481](Yin_R_G1481_v1.md#finding) | Independent coverage of G0147 v204 through (1), including multiplicities, substitutions, supporting inputs and corrected pairs. |
| [Finding](#finding) | [R1162](Yin_R_G1162_v1.md#finding) | Independent coverage of the first boundary coefficient estimate for complex pairs. |
| [Finding](#finding) | [R1171](Yin_R_G1171_v1.md#finding) | Independent coverage of coefficient and operator arguments within their original hypotheses. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Independent coverage of the height identity, analytic denominator and moment estimates. |
| [Finding](#finding) | [R1480](Yin_R_G1480_v1.md#finding) | Independent coverage of the shifts and presentation bound with the Haar restriction. |
| [Finding](#finding) | [R1813](Yin_R_G1813_v1.md#finding) | Prior scope of the largest-order comparison, including its external premise, without a new review of that premise. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selection and scope of the active individual Task. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question, normalization and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full domain and the two alternatives, for comparison only. |
| [Finding](#finding) | [Current allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026, full arithmetic observation and scope of the construction test. |
| [Finding](#finding) | [Construction tests](../../strategies/Yin_S_G0019.md#split-lineage) | Distinction between fixed-window divergence and shrinking positive total measure. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0019.md#unexcluded-corridors) | 15 December 2026, surviving orders, residual costs and possible extraction of an individual factor. |
| [Finding](#finding) | [G0910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the rank obstruction for rational linear observations, for context only. |
| [Finding](#finding) | [Observation model](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank versus recovery from the full signed multiplicity list. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Prior coverage of the observation model and threshold only. |
