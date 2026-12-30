---
author: Yin
---

# Independent review of integral lifts in a ball of residue classes

<a id="finding"></a>
## Determinants, projected volume and the count with variable weights

At 2026-12-30T01:47 UTC I found no mathematical gap in [C933 v230](../../claims/Yin_C_G0933_v230.md#statement), including (1) through (12) and both exceptional proportions.
The SHA-256 of the inspected file was `75158DDB292A9CB1398649E7C437FDDE4A25CBC0004F05B786BC8308025A2677`.
Sheng Yin is the human record author.
I worked as an isolated review agent with no part in developing the proof.
I first read the fixed candidate and the necessary mathematical passages with assessments withheld and reported my initial findings before consulting the input decisions, earlier reviews and source evidence.
I received no development discussion or defense of the argument.

### Transport and both determinant bounds

For (7), expansion against \(e^v dx\) is absolutely integrable term by term and the Gram matrix is positive definite since \(v\) is finite almost everywhere.
At weight one, integrating out \(N-2\) coordinates for \(N\ge2\) leaves the sum of \(1-\exp(2\pi i(j-k)(x-y))\) over \(j\ne k\) after multiplication by the number of ordered pairs.
This is \(N^2-|S_N|^2\), with no further factor of two since the logarithm of the squared Vandermonde already counts ordered pairs.
For \(N=1\) this density vanishes.

For \(q\) bounded above and away from zero the inverse distribution function preserves null sets in both directions and the change of variables contributes \(-N\int q\log q\) in the logarithmic average.
The diagonals have measure zero, and boundedness of \(q\) controls the transformed logarithmic singularities by \(\|q\|_\infty^2\|K\|_1\) before the bounded pair factor.
Thus Jensen's inequality applies even for unbounded \(v\in L^1\) with \(e^v\in L^1\).
At fixed increment \(0<t<1\), the lift of \(F\) gives \(F(y+t)-F(y)\in(0,1)\) of mean \(t\).
Since \(K''(t)=-\pi^2\csc^2(\pi t)\), the averaged kernel difference is nonpositive.
Its product with \(-|S_N(t)|^2\) can be discarded for a lower bound.
The other part uses \(\int K=0\).
The mixtures with the constant density have a common upper bound, so dominated convergence applies to the linear term, the product against \(K\) and the entropy even where \(q=0\).

The reflected root measure counts multiplicity and includes atoms at circle roots.
Dividing the contact density in v227 by \(d\) yields mass one, cap \(R+1\) and saturation on strict separation.
Translation continuity of \(K\) in \(L^1\) and uniqueness give a continuous even representative of \(h\) since \(P\) is real.
The nonconstant Fourier coefficients of \(p\) yield \(\int ph=A-2E_h\).
Subtracting \((R+1)\delta_R\) gives \(\int pf=\mu-2E_h-R\delta_R\) in (8).
For \(q=1+\beta(p-1)\) the kernel integral is \(-2\beta^2E_h/d\).
At \(\beta=-1/R\) and \(N=Rd\), the two terms before entropy are \(2N\mu+4dE_h+2dR\delta_R\) and \(-2dE_h\).
The cap \(1+1/R\) gives the error in (3) after division by \(d\).
This works also for \(R<1\) with \(Rd\) a positive integer.
Neither integrality of coefficients nor parity of \(d\) enters this determinant estimate, so the comparison covers the real reciprocal case of v227 (4).

At \(\beta=1/a\) and \(N=D\), the two terms sum to \(-2DA+2dE_h\).
For \(a>1\), \(q\ge1-1/a>0\) permits the logarithmic splitting and \(\int\log q\le0\), leaving at most \(d\log(1+R/a)\) for \(D\int q\log q\).
At \(a=1\) the entropy of \(p\) is bounded directly by \(\log(1+R)\).
The finite upper estimate in v210 applies to both signs of the continuous majorant with unnormalized energy \(dE_h\).
Positive definite order compares \(e^{2f}\) with \(e^{2h}\), and Parseval identifies the first Gram determinant with the shift determinant.
These checks give (3) and (9).

### Projection and counting

Evenness makes the circle Gram matrix real in the monomial basis.
Monicity makes the change to remainders and consecutive multiples unimodular, so the projected remainders form a lattice basis and the unique orthogonal lift minimizes in each real coset.
The squared covolume is the Schur complement determinant, with the eliminated block of weight \(e^{2(f-h)}\).
The log determinant of that block lies between \(-2(D-d)\delta_R\) and zero by (7) at \(q=1\) and the pointwise upper bound.
At \(D=d\) the block is empty.
Subtracting the block's log determinant from all three terms of (9) and dividing by \(2d\) gives the covolume bounds in (2), including the single \(-\delta_R\) in the upper bound.

The product of \(d/2\) disks has squared diameter \(4(d/2)e^{2u}b_R^2/(2d)\).
Dividing its volume by \((b_R/\sqrt d)^d\) gives the claimed translate average.
Subtracting one point of a translate attaining at least this average loses just one point and introduces no repetitions.
The ball is bounded, so the count is finite.
For \(\delta_R\le t\), the weight in (10) has loss \(2\delta_R\) after harmless changes at the poles.
Orthogonality removes the cross term and Parseval bounds the rounding cost by \((D-d)/4\), including zero when \(D=d\).

For (11), the polynomial Poisson inequality allows roots inside the disk, at zero and on the circle.
Jensen applies to the integrable logarithm off the zeros for \(Q\ne0\), with the exponential integrable by admissibility at level \(s\).
For \(1\le m\le D\) the arc chord is at most \(2\pi m/D\) while \(1-r\ge(1-e^{-1})m/D\).
The resulting uniform kernel ratio and positivity of \(\lambda\) bound the sum of the suprema by \(O(Jt)\).
Taking floors loses at most \(m\) in the exponent and gives (12).
The first binomial count costs \(O((Dt/m^2)\log(2+m/t))\), since \(J\le2D/m\) and \(k\log(e(1+J/k))\) increases for \(k>0\).

For each fixed list \(g\) is bounded and piecewise continuous, so the radial squared moduli converge almost everywhere with an integrable constant bound for each fixed polynomial and list.
Parseval and monotone convergence of the coefficient sums give the asserted bound on \(\sum |b_j|^2\).
The list can be asymmetric, but the diagonal coefficient \(\rho_j\) is positive real.
The integer translation rule for the floor recovers \(q_j\) exactly even at half integers.
If \(n_j\ne0\), then \(|b_j|/\rho_j\ge |n_j|-1/2\ge |n_j|/2\).
Consequently \(\sum |n_j|\le\sum n_j^2\ll s^2e^{4m+2\mu}\) since \(t\le1\).
Distributing this integer mass and assigning signs costs \(O(B\log(2+D/B))\) in the logarithm.
Either count with zero mass has just one choice.
Every admissible numerator has at least one encoding and each encoding determines at most one numerator, even though the weight can vary freely.

For fixed \(Q\ne0\), integrability of \(\log Y\) gives the endpoint limits and continuity of the loss in \(\log b\), with strict decrease whenever the loss is positive.
Integrating the pointwise minimum with the penalty \(-b^2\log w\) and using saturation of the loss gives the minimum of the original moment.
Its integrand is bounded by \(b^2\) almost everywhere.
The zero polynomial is immediate and (11) gives finiteness at any positive comparison level, both for a fixed class and for the union of nonzero classes using \(Q=1\).
Monicity equates a nonzero class with \(P\nmid Q\), proving the first power identification with the infimum in v226.

### Shrinking records

The strict decrease of v35 excludes a zero root and a factorization into lower degrees by additivity.
The strict Smyth threshold eventually gives reciprocity, hence constant coefficient one and even degree since neither fixed point of inversion is possible.
If a positive power generates a proper subfield, the norm to that field has positive total logarithmic measure at most \(\mu\) because extensions of each embedding give equal root moduli.
Its smaller degree contradicts strict decrease.
These are the hypotheses needed in v226, and the same estimates apply when those hypotheses are imposed directly with \(\mu\to0^+\).

From \(G\gg\mu^{-1/3}\) and \(G\le Z\ll GL\) we get \(\ell\le L=O(\log Z)\) eventually.
The discriminant in v213 (13) enters with negative sign in the upper bound for \(2X_{\lceil R_0\rceil}\), while (3) bounds this quantity below by \(Z\).
This gives the degree bound in (4) with \(\Delta\ge1\) and rules out \(\log d=o(Z)\).
Since \(1\le R/R_0=Z/G\ll L\), both \(R\) and \(R/2\) lie in v226 (11) eventually.
Concavity gives \(0\le R\delta_R\le2(X_R-X_{R/2})=o(Z)\), so \(\delta_R=o(\mu)\) and \(E_h=Z/2+o(Z)\).
In (2), \(a\mu\sim Z\), \(a\delta_R=o(Z)\) and the logarithmic correction is bounded.
This proves the radius estimate and ensures (10) applies for every \(t\) in the stated range eventually.

At \(s=\sqrt{D\mu}\exp(-3m)\), we have \(B=D\mu e^{-2m+2\mu}\), \(D\mu\sim dZ\) and \(Dt\asymp dZ\).
For \(m=Z^{2/3}\) the bound in (11) divided by \(d\) is \(O(Z^{-1/3}\log Z)+o(1)\).
For \(m=\ell^{2/3}\) it is \(O(Z/\ell^{1/3})=o(u)\) at \(u=Z/\ell^{1/4}\).
Both choices lie in \([1,D]\) eventually.
Distinct classes have disjoint sets of numerators, so division by (2) gives the exceptional fractions in (5) and (6), including equality at the excluded lower thresholds.
The enlarged lower threshold equals \(\sqrt D\,\mu^{1/2+3\ell^{-1/3}}\).
For the original ball, \(\log(D/d)=O(\log Z)\) and \(0<T_R(y)\le b_R\) give both logarithmic comparisons.

### Evidence and limits

The cited project inputs have selected proved decisions at the inspected versions.
I checked the arguments used in the proof, the statements used for comparison and the applicability of earlier reviews within the scopes below.
I found no unresolved source issue for these uses.
I used the recorded Den09 convention and Smy71 threshold, and the retained checks of For19 (1.7), Fuk19 §1.3 and Sim05b Theorem 1.1 for attribution.
The determinant expansion and translate average are proved locally, and v210 supplies the finite upper estimate through its analytic factor argument.
I did not re-audit the original publications or all transitive project proofs.
The strategy and Task references give context only.
This review covers the intermediate claim, leaving open the existence of shrinking records and whether an exceptional or unsampled class gives a small integral lift.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v230 comparison](../../claims/Yin_C_G0933_v230.md#origin) | Sampling actual classes, unrestricted corrections and the analytic method. |
| [Finding](#finding) | [v230 finite statement](../../claims/Yin_C_G0933_v230.md#statement) | All hypotheses, minima, lattice, constants and quantifiers in (1) through (3). |
| [Finding](#finding) | [v230 record statement](../../claims/Yin_C_G0933_v230.md#records) | Conditional assumptions, budgets, both sampling laws and all consequences of (4) through (6). |
| [Finding](#finding) | [v230 transport](../../claims/Yin_C_G0933_v230.md#transport) | Ordered pairs, integrability, sign, \(N=1\) and vanishing densities in (7). |
| [Finding](#finding) | [v230 volumes](../../claims/Yin_C_G0933_v230.md#volumes) | Contact, Fourier normalization, both entropies, (8), (9) and the additive determinant error. |
| [Finding](#finding) | [v230 projection](../../claims/Yin_C_G0933_v230.md#projection) | Real Gram quotient, basis, point count and (10) including the empty block. |
| [Finding](#finding) | [v230 count](../../claims/Yin_C_G0933_v230.md#count) | Variable weights, both encodings, (11), (12) and attainment in and across classes. |
| [Finding](#finding) | [v230 asymptotics](../../claims/Yin_C_G0933_v230.md#asymptotics) | Discriminant, moving penalties, two choices of \(m\), exceptional proportions and logarithmic loss. |
| [Finding](#finding) | [C936 v1](../../claims/Yin_C_G0936_v1.md#statement) | Lebesgue volume of continuous perturbations for comparison only. |
| [Finding](#finding) | [C933 v214](../../claims/Yin_C_G0933_v214.md#statement) | Prescribed residue and distance outside exceptional positions in (1) for comparison only. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | Polynomial Poisson majorization and diagonal normalization of the analytic factor. |
| [Finding](#finding) | [C147 v227](../../claims/Yin_C_G0147_v227.md#lattice) | Translate averaging and subtraction in the proof of (8). |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Strict decrease in (9), irreducibility, reciprocity and preservation of degree. |
| [Finding](#finding) | [C933 v210 hypotheses](../../claims/Yin_C_G0933_v210.md#statement) | Reflected root measure and unnormalized energy. |
| [Finding](#finding) | [C933 v210 determinants](../../claims/Yin_C_G0933_v210.md#determinants) | Root potential and (13) for continuous real functions of finite energy. |
| [Finding](#finding) | [C933 v213 parameters](../../claims/Yin_C_G0933_v213.md#statement) | Monicity, irreducibility and obstacle normalization. |
| [Finding](#finding) | [C933 v213 growth](../../claims/Yin_C_G0933_v213.md#scales) | Discriminant term and uniform bound in (13). |
| [Finding](#finding) | [C933 v226 minimum](../../claims/Yin_C_G0933_v226.md#statement) | \(n=1\), degree range, nondivisibility and loss budget. |
| [Finding](#finding) | [C933 v226 records](../../claims/Yin_C_G0933_v226.md#records) | Record assumptions, parameters, (3) and degree error in (4). |
| [Finding](#finding) | [C933 v226 lengths](../../claims/Yin_C_G0933_v226.md#lengths) | Growth of \(G,Z\) and interval and relative error of (11). |
| [Finding](#finding) | [C933 v227 setting](../../claims/Yin_C_G0933_v227.md#statement) | Arbitrary finite positive mass and normalization of the obstacle problem. |
| [Finding](#finding) | [C933 v227 polynomials](../../claims/Yin_C_G0933_v227.md#polynomials) | Root multiplicity and scope of the comparison with (4). |
| [Finding](#finding) | [C933 v227 obstacle](../../claims/Yin_C_G0933_v227.md#obstacle) | Existence, uniqueness, derivative, density cap and contact identity (6). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure with probability length and circle singularities. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on printed page 169 in v35. |
| [Finding](#finding) | [For19](../literature/For19/readme.md#edition) | Preprint page 2, (1.7), determinant integral with conjugate lists and the factorial. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | Section 1.3, Theorems 1.3.1–1.3.2, attribution for the lattice argument. |
| [Finding](#finding) | [C926 v12](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Sim05b identification and Taylor limit in the finite upper bound used by v210. |
| [Finding](#finding) | [C147 v84](../../claims/Yin_C_G0147_v84.md#section) | Polynomial Gram compression underlying the finite estimate. |
| [Finding](#finding) | [R1482](Yin_R_G1482_v1.md#finding) | Recorded source checks for For19 and Fuk19 only. |
| [Finding](#finding) | [R1625](Yin_R_G1625_v1.md#finding) | Sim05b statement check and finite argument in C926 v12. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | C147 v199 disk bound and common denominator. |
| [Finding](#finding) | [R2041](Yin_R_G2041_v1.md#finding) | C147 v227 strict volume argument. |
| [Finding](#finding) | [R2113](Yin_R_G2113_v1.md#finding) | C936 v1 volume comparison. |
| [Finding](#finding) | [R2526](Yin_R_G2526_v1.md#finding) | C933 v214 prescribed residue comparison. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | C933 v35 record reduction. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | C933 v210 root formula and finite upper estimate. |
| [Finding](#finding) | [R2520](Yin_R_G2520_v1.md#finding) | C933 v213 discriminant bound. |
| [Finding](#finding) | [R2806](Yin_R_G2806_v1.md#finding) | C933 v226 first power, record reduction and comparison of lengths. |
| [Finding](#finding) | [R2808](Yin_R_G2808_v1.md#finding) | C933 v227 contact, derivative and polynomial comparison. |
