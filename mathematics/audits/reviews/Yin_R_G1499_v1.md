---
author: Yin
---
# Independent whole-proof review of joint Taylor divisibility and Salem capacity

<a id="finding"></a>
## Independent finding on C858 v6

At 2026-12-12T18:58 UTC I found **no unresolved mathematical gap** in the [fixed candidate](../../claims/Yin_C_G0858_v6.md#joint), including (1)–(14) and the concluding comparison.
This finding supports acceptance at the stated scope and makes no adoption decision.
It concerns the full rectangular window for each fixed input and an eventual comparison along hypothetical shrinking Salem inputs.
It gives neither the missing divisibility of selected minors nor a solution of the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

Yin is the human record author.
I was the separate Codex reviewer, outside proof development, with the fixed text, requested checks, local rules and mathematical inputs, without proposer discussion or defenses.
I checked the proofs and formed my findings before consulting the relevant earlier R passages on C855 and C147.
I used no conclusions from the simultaneous C858 v4 or v5 reviews.
The SHA256 of C858 v6 was `98F6442FA38E34FFF6A0A19F0416811E43AD54742B66A0B5D2B09A4A216C1DCB`.
The interface readings of C858 v4 and v5 were respectively at `E54C14F32758C826D3D8BADD641F0AB7497090F8049CBF8659ADD6268AAA00D1` and `342BD8F1DF73202B9DD9E931B439C04BA121C97C692F91A1924A78F6D4F153B5`.

### Primitive relations and the Wronskians

Work over the completion at the chosen place, with \(v_p(p)=1\).
The unit endpoints make every \(\alpha_\ell\) and its inverse integral.
A primitive input has some primitive \(B_u\), so a unit \(\lambda_{ui}\) in that support gives a primitive coefficient polynomial.
Disjointness prevents its loss upon expansion, even when \(f_u(0)\) is a nonunit.
After omitting zero terms one can divide each polynomial by a coefficient of minimal valuation, retaining these scalars \(z_i\) and at least one unit among them.

By (1), stripping \(g_i\) from a derivative row applies the integral operator \(Q\mapsto bSQ'+Q\sum_\ell c_{i\ell}S/(x-\alpha_\ell)\).
Row \(a\) therefore costs at most \(m-1+a(n-1)\) degrees, giving \(d_k\) upon summation.
Replacing the column with unit \(z_i\) by the relation and its derivatives multiplies the determinant by \(z_i\).
Multiplication by \(bS\) cannot diminish precision, differentiation loses at most one known coefficient per step, and division by the product of constant-one germs preserves the prefix.
The margin is
\[
 L_m-k+1-d_k=(K-k)m+\left(\binom K2-\binom k2\right)(n-1)+1\ge1 .
\]
Thus every coefficient of the surviving full polynomial is divisible by \(p^s\).

For (4) work in the formal Laurent field, so no nonzero minor needs a unit constant term.
For \(h=|J|\), the minor on rows \(0,\ldots,h-1,h+1\) for \(J,i\) is \(\partial W_{J,i}\) because all earlier differentiated rows repeat.
After elimination against the first \(h\) columns, the two bottom entries of column \(i\) are therefore \(W_{J,i}/W_J\) and \(\partial W_{J,i}/W_J\), and likewise for \(j\).
Expansion in that order gives the positive sign of (4), also for empty \(J\).
In the quotient the common germs cancel and differentiation gives precisely (5) with \(c_j-c_i\) in the sum.
At a differing site the bracket has residue in \(c_{j\ell}-c_{i\ell}+b\mathbb Z\), excluding zero even if a polynomial vanishes there.
This proves nonvanishing by induction for every prefix with an allowed last column, starting with \(Q_jg_j\).
In particular
\[
 \frac{W_{J,i,j}}{W_{J,i}}=\frac{W_{J,j}}{W_J}C_{ij}.
\]
Iteration first in \(i\), then multiplication in \(j\), proves both identities in (6).
The primitive \(Q_j\) contribute zero Gauss valuation, and \(k=1\) already contradicts \(s>0\).

### The local input and both prime sums

I checked v5 (4) directly with \(U=P_{J,j}\), \(V=P_{J,i}\), residue data \(c_i-c_j\), \(a=\deg U+\deg V\le2d_i\), and \(n_*\) differing sites.
Scaling either polynomial to Gauss valuation zero leaves its logarithmic derivative unchanged.
Compute \(t_\ell\) and \(\delta_\ell\) using all sites, including the omitted ones.
On disks of valuation radius parameter \(t>t_\ell\) sufficiently close to \(t_\ell\), no boundary root intervenes and the disks are disjoint.
The two geometric expansions of a simple pole contribute respectively one and zero to the inverse linear coefficient for inside and outside roots.
Thus the coefficient for \(C_{ij}/S\) is the nonzero integer \(bk_\ell-(c_{i\ell}-c_{j\ell})\), where the signed multiplicity counts satisfy \(\sum |k_\ell|\le a\).
The Laurent valuation of \(C_{ij}/S\) is at most \(v_p(bk_\ell-c_{i\ell}+c_{j\ell})-t\), and \(S\) contributes \(t+\delta_\ell\).
Since \(C_{ij}UV\) is a polynomial with Gauss valuation \(v_G(C_{ij})\), the smaller-disk valuation of this product bounds \(v_G(C_{ij})\) from above.
Passing down to \(t_\ell\) uses continuity of polynomial valuations.
When \(D_p=0\) the translated unit disks give zero increments for \(U,V\).
An index with \(|k_\ell|\le a/n_*\) gives the floor in (7) even under ramification.

For the other primes the minimum quadratic energy of the v5 matrix on the chosen simplex is at most \(2D_p/n_*^2\) by uniform weights, since \(t_\ell\le\delta_\ell\) and \(\sum\delta_\ell=D_p\).
At a minimizing weight the potential is constant on its support by variation between positive coordinates, hence equals that minimum.
For an integral root \(\beta\) of either polynomial, maximize \(\min(t_\ell,v_p(\beta-\alpha_\ell))\) on this support.
The corresponding matrix row dominates all the truncated distances there by the ultrametric inequality.
Each such factor therefore adds at most the minimum energy on average, while nonintegral roots add zero relative to the original Gauss valuation.
This gives \(2aD_p/n_*^2\) in addition to the maximum \(\delta_\ell\) and the ordinary logarithmic bound for the integer residue.
It covers collisions in reduction and the empty distance maximum for \(n=1\).

Each prefix size \(i\) occurs \(k-i\) times, so these nonnegative bounds enlarged to \(K-i\) give (7).
A nonzero kernel over \(\mathbb Q_p\) would allow arbitrary primitive precision, proving full rank by contradiction.
The last \(RN-Rm+1\) Smith directions intersect the \(Rm\) prescribed shift coordinates nontrivially over \(\mathbb Q_p\).
Scaling there to a primitive vector preserves integrality in Smith coordinates, and restricting to \(L_m\) rows preserves its divisibility.
Hence exponent \(Rm\) is at most \(B_p(m)\), also trivially when zero.
Invertible integral operations preserve the maximal-minor ideal in both directions, so diagonalization and grouping consecutive blocks of \(R\) exponents give \(v_p(G_N)\le R\sum_m B_p(m)\).

Now \(\sum_m d_i=iN(N-1)/2+N\binom i2(n-1)\) and \(\sum_i i(K-i)=\binom{K+1}3\).
For \(p\mid D\) only the linear degree term survives quadratic normalization, giving \(2D_p/n_*^2\) times \(\binom{K+1}3/R\), and the fixed good-prime limit is zero.
For varying good primes the weighted floors sum to at most \(\psi(C+2bd_i/n_*)\) before summing in \(m\).
[Ked07, Theorem 4, p. 3](../../literature/pdf/Ked07.pdf#page=3) with modulus and residue one gives the required prime-power sum \(y+o(y)\).
The error sums to \(o(N^2)\) for each fixed affine argument of positive slope by bounding its tail by any positive multiple of that argument.
This yields the \(b/n_*\) term of (3) with the same prefactor and includes \(D=1\).

### Powers and the unweighted orbit module

I read \(P\) in the applications with the monic irreducible integer hypotheses of the referenced constructions and \(\mu=m(P)\) the total logarithmic measure.
For the noncyclotomic units here \(\mu>0\), since otherwise bounded monic power polynomials of fixed degree would have only finitely many possible roots, forcing torsion.
Each full powered orbit has size \(d\) and measure \(2^t\mu\), unchanged by unit-endpoint reversal.
An intersection forces equality of orbits and contradicts the differing measures.

In v4, \(U_t(x)U_t(-x)=U_{t+1}(x^2)\) gives a coefficient map equal to coordinatewise squaring modulo two as a polynomial map.
It fixes integer vectors modulo two and gains a digit from congruence modulo \(2^s\), \(s\ge1\), by the difference of squares and the remaining even coefficients.
Thus \(J\ge j\) makes all chosen levels congruent modulo \(2b\).
For the product divide by \(U_J^b\), and for the ratio divide the two congruent levels.
Both units are now \(1+2bZ\) with \(Z(0)=0\) integral.
The \(k\)-th binomial coefficient including \((2b)^k\) has valuation \(k-v_2(k!)\ge1\) for \(k\ge1\), and odd-prime root extraction is integral by recursion.
Multiplication or division by \(U_J\) preserves integrality.
The orders at the first level are respectively \(1,1-b,-1,b-1\) for the four listed choices, and all later orders are one.
More generally, whenever each residue is a unit modulo \(b\), multiplying it by the exponents \(0,\ldots,b-1\) gives distinct residues at each site, including for composite \(b\).
The four sets of orders above satisfy this hypothesis, as do the signs for a coprime squarefree ratio.

With \(R=K=b\) the prefactor becomes \((b^2-1)/6\).
The squared Vandermonde row bound gives \(\log D\le n\log n+2(n-1)m(S)\), with \(D=1\) for \(n=1\).
This proves (8) with \(n=bd\) or \(2d\) and the full sum of the level measures even for the quotient.

Rotation multiplies each coefficient by a root of unity to the corresponding power.
The constant-one choice makes Galois act on subsets without a sign, through all of \(\mathbb F_q^\times\).
Within a level, equality after rotation implies equality of the original conjugates after powering by \(2^tq\), and hence equality of the rotation labels.
Across levels it would identify the \(2q\) and \(4q\) orbits.
Consequently \(S\) has \(2dq\) distinct sites, integer coefficients by invariance and integrality, leading coefficient \(\zeta^{2d\sum_j j}=1\), and measure \(6q\mu\).
The two indicator vectors differ at \(2d\) sites per differing rotation.
Summing once per distinct subset gives rational integer coefficients by Galois invariance and integrality, with unit weights even at primes dividing the orbit size.
Thus \(K=2^q\), \(R\ge K/(q-1)\), \(n_*=2d\).
Replacing the radicals by the ratios gives signs \(-1,+1\) with the same separation modulo two and a different map.

For \(q=3\) the involution swaps 1 and 2, giving three orbits on subsets of those two labels and an independent choice of membership of 0.
This gives exactly the six L455 sums with \(N\) unweighted shifts each.
There are \(8N+28(6d-1)\) rows, \(\binom93/6=14\), \(2/n_*^2=1/(2d^2)\), \(b/n_*=1/d\), and \(m(S)=18\mu\).
These give (9) including its discriminant bound, without a Boolean basis change, stabilizer multiplicity or division by an orbit size.

### Contours for the same rows

For a nonzero minor the coordinate columns force the first \(N\) rows.
The remaining row \(N+e_i\) against shift \(N-1-j\) indeed reads coefficient \(e_i+j+1\).
Expansion and reversal cost only the reversal sign \((-1)^{(R-1)\binom N2}\).
Cauchy extraction on a large circle uses \(z^{e_i+j}\,dz/(2\pi i)\).
On a fixed polygonal chain the continuous factors are bounded and the length finite, permitting product integration and permutation of variables.
Column multilinearity supplies the single alternant on all \(m=(R-1)N\) variables.
Within each block its permutation sign antisymmetrizes the monomials to \(V_{J_u}/N!\), giving precisely the integral in v6.

Reduction modulo the monic node polynomial factors the first alternant through the coefficient matrix and the ordinary Vandermonde even at coincident nodes.
Of \(H=m+E_N\) possible exponents only \(E_N\) are at least \(m\).
For these, the polynomial part at infinity has at most \(H\) coefficients bounded by \(2^H M^{H-m}\), by the stated complete homogeneous expansion.
Multiplication by the node polynomial costs at most \((1+M)^m\) in coefficient length.
Thus the v6 remainder bound \((1+H)[2(1+M)]^{2H}\) applies to at most \(E_N\) rows, with all others coordinate rows.
Hadamard gives precisely the allowed loss, including \(E_N=0\).
The \(E_N\log(1+H)\) term and the fixed contour costs are \(o(N^2)\).
The two Vandermonde exponents divided by \((RN)^2\) sum in the limit to \((R-1)/(2R)\), and \(2E_NH/(RN)^2\to2(K-R)(K-1)/R^2\).
The bound is uniform in row selection, so one may take the maximum, which is positive and at least \(G_N\) by full rank and divisibility.

Filling bounded complementary components preserves the maximum modulus and every finite diameter by the maximum principle in each coordinate.
All incident squares are included at grid contacts, so the canceled boundary misses the filled set.
Its winding is one throughout the interior and zero outside the union, including any holes.
The large circle minus this chain has zero index off the continuation domain, justifying the deformation even at touching vertices.
For each fixed tuple size, limits of maximizing tuples in the decreasing unions give convergence of the finite diameters.
Taking their infimum then gives decreasing capacity convergence, with monotonicity in tuple size following by multiplying all one-point deletions.
The maximum modulus converges by compactness as well.
Taking \(N\) to infinity first on each contour proves (10).

For \(K=R=2\), adjoining the forced rows recovers every maximal minor of \(H_{N+n-1,N}\) up to sign.
Multiplication by four converts the capacity coefficient \(1/4\) to one in the scalar \(N^2\) convention.
For these two series with \(n_*=n\), (3) alone gives twice the v5 upper bound after this conversion.
The sharper v5 scalar arithmetic bound follows by summing (6) there for \(0\le r<N\), using \(\deg P_*\le2r+n-1<h+r\) when \(h\ge r+n\).
Its defect identity follows by substituting \(U=fV-W\) and \(bSf'=Tf\), with \(U,V\) primitive since \(f(0)=1\).
For \(K=8,R=6\) the coefficients are \(5/12\) and \(7/9\).
Deleting the excess rows loses the arithmetic upper bound for the resulting gcd.
In the scalar square comparison, intersecting the final \(m-i+1\) square Smith directions with the kernel of \(n-1\) extra rows still leaves dimension at least \(m-i-n+2\).
Intersecting again with the first \(i+n-1\) rectangular directions gives \(e'_i\le e_{i+n-1}\) for \(i\le m-n+1\) by primitivity.
At most the last \(n-1\) factors can escape this comparison, exactly where \(h=m,r=m-1\) leaves possible defect degrees \(2m-1,\ldots,2m+n-3\) in v5 (7).
This range is empty for \(n=1\).

### Salem cuts and uniformity

A collision of powered Salem conjugates transports to a collision involving the unique expanding root, which is impossible.
The monic reversal on the \(l\) distinct levels has \(n_0=ld\) simple roots and measure at most one under (11).
Each site order of the exterior \(b\)-th power is prime to \(b\), whereas the possible order at zero is \(0\) or \(-bd\).
The identity of the continued power with this rational function forces all sites into the filled compact.
For a component of a square union, the finer boundary can be chosen disjoint from all components and avoiding zero, since there are finitely many separated compact components.
Its total winding isolates that component even if other components lie in holes.
The rational change of argument divided by \(2\pi\) must be divisible by \(b\) on this chain, excluding a singleton branch site.
Intersecting squares give paths inside each component, with no path assumption on the original cut.

For (12) the two incoming lengths \(r\ge s\) give cosine at most \(s/(2r)\), hence indegree at most six and undirected degree at most seven.
Each edge conflicts with at most twelve others.
Dividing matched row differences in the Vandermonde gives a bound \(n_0^{n_0/2+|E|}M(S_0)^{2(n_0-1)}\) for the new determinant for matching \(E\).
The original absolute determinant is at least one.
Using \(|E|\le n_0/2\), thirteen colors and directed multiplicity at most two gives the constants 26 and 52.

The stopped projection covers a segment of length \(r_i\) and its first hitting times are Borel since the projected initial path images are compact intervals.
The lift increases distances weakly, giving self-energy at most \(\log(4/r_i)\) by the cosine parametrization and the zero circle mean of \(\log|1-e^{i\theta}|\).
Compact support bounds the negative part of the energy kernel.
The relative displacement for two sites is at most \(1/(4n_0)\), costing at most \(1/(2n_0)\) in mutual energy.
Removing the \(2l\) exceptional sites from the nonpositive ordered discriminant sum costs at most \(4ln_0\log(2e)\).
Together these bounds give
\[
 I(\nu_0)\le
 \frac{m_0\log(32n_0/u)+26n_0\log n_0+52n_0m(S_0)+4ln_0\log(2e)}{m_0^2}
 +\frac1{2n_0}.
\]
Since \(m_0\ge n_0/2\), \(l/n_0=1/d\) and \((\log n_0)/n_0\le(\log d)/d\), (13) is uniform in \(l\).

All other moduli are at most \(e^{u/2}\), so stopping at \(u/8\) about \(e^u\) is possible and gives the stated \(L=\log(32/u)\) and modulus bounds.
For such \(z\), the logarithm truncated at distance \(u/4\) is \(4/u\)-Lipschitz and bounded by \(O(1+\log(1/u))\) on the support of the unit-Lipschitz cutoff.
Extension by zero gives a real globally \(O(1/u)\)-Lipschitz test supported in radius \(e+1\).
Its circle mean is \(\log|z|\ge3u/4\).
Pri11 applies to the actual simple integer polynomial of degree \(n_0\ge55\) eventually, with \(\log\max(n_0,M(S_0))=\log n_0\).
Removing mass \(2/d\) costs at most twice that fraction times the sup norm.
Moving a neutral point by at most \(u/(8n_0)\) against distance at least \(3u/4\) costs \(O(1/n_0)\).
This proves (14) with the negative sign uniformly over the entire outer support.

Bounded-degree monic integer polynomials with bounded roots form a finite set, so \(d\to\infty\).
For \(d\ge55\), taking logarithms via \(\log(1+x)\ge x/2\) for \(0\le x\le1\) gives the stated \(1/2400\) from \(1/1200\).
Thus \(1/u\le1/\mu=O((\log d)^3)\) and \(\log(1/u)=O(\log\log d)\), whether or not \(u\to0\).
The error in (14) divided by \(u\) and \(\varepsilon(L+3)/u^2\) both tend to zero.
With mutual energy at most \(-u/2\), the choice \(t=u/(2(L+u))\) minimizes the displayed upper quadratic and saves \(u^2/(4(L+u))\) before the neutral error.
The expected logarithm of the absolute Vandermonde of \(k\) independent samples is \(-\binom k2 I(\nu)\), so \(\log\operatorname{cap}H_v\ge-I(\nu)\ge u^2/(8(L+u))\) eventually for every mesh.
Decreasing the unions proves (11) on the actual compact.

Finally \(2^{t_{\max}}\ge b\), so \(m(S)\le1\) gives \(b\mu\le1\).
Using \(2d\le n\le bd\) in (8) gives \(O((\log d)^9/d)\), uniformly **after** the fixed-input Taylor limit.
For the six sums the arithmetic measure is \(18\mu\), but the common cut already works for \(F_0\), with measure \(6\mu\) and \(u=4\mu\).
Both that \(O(\log(2d)/d)\) arithmetic estimate and the dyadic bound are \(o(u^2/(1+\log(1/u)))\) in their respective cases.
The capacity coefficient is at least \(1/4\) and the displacement term nonnegative.
Only the absolute capacity upper envelope is thereby too large for a contradiction from common divisibility.
No lower bound on minor sizes, simultaneous growing-input Taylor limit, uniform growing-\(q\) comparison, or exclusion of analytic cancellation follows.

### Source completeness and limits

I accept the external statements at the following checked scopes, without a new audit of the source proofs.
I inspected the local Ked07 page above, [Dim19, §3, pp. 12–13](../../literature/pdf/Dim19.pdf#page=12) for capacity equal to transfinite diameter, and [Pri11, pp. 2 and 7, Theorem 3.1 (3.2)](../../literature/pdf/Pri11.pdf#page=7) for normalized arclength and the factor \(A(2R_0+1)\).
[Smy08, §4.2 (11), p. 326](../../literature/pdf/Smy08.pdf#page=5) agrees with [Dobrowolski, Theorem 1 and the first sentence on p. 392](../../literature/pdf/Dob79--published.pdf#page=1) for the original nonzero nontorsion algebraic integer.
The survey's resultant explanation is unused.
The capacity, discrepancy and numerical checks also agree with the pertinent portions of [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole), [v5](Yin_R_G1086_v5.md#compact-exterior-salem-cut-whole) and [R381 v1](Yin_R_G0381_v1.md#cyclic-loglog-whole-independent-finding).
No earlier verdict supplies coverage of the new joint or varying-level arguments.

There is one sign caution for attribution.
In the accessible English text of [Berest and Veselov, p. 38, (3.48)–(3.50)](https://www.mathnet.ru/eng/rm1247), (3.50) appears to put the column with \(\chi\) first in the two-function bracket but last in the extended determinant.
With the order in (3.48), \(\psi_1=1,\psi_2=x,\chi=x^2\) would then give \(-2\) against \(2\).
The page image could not be verified after a retrieval timeout, so I cannot distinguish print from transcription there.
[Odake, arXiv:2003.00219v2, pp. 2 and 4, (1) and (5)](https://arxiv.org/pdf/2003.00219v2#page=2) gives the matching column order for ordinary differentiation.
The candidate cites the construction and proves its own identity for the actual derivation, resolving the mathematical sign independently.

For attribution I also checked [Pomerat and Straub, Theorem 1.1 and Proposition 1.2](https://arxiv.org/pdf/2406.12010v1#page=1) for the prime-power root test and [Dim19, Lemma 2.1 and Proposition 2.2](../../literature/pdf/Dim19.pdf#page=3) for the reversed mod-four specialization.
The discriminant inequality is [Mahler's bound as stated in Smy08, §9.1 (33)](../../literature/pdf/Smy08.pdf#page=15).
Block antisymmetrization uses the determinant expansion behind [Andréief's formula, For19 (1.7)](https://arxiv.org/pdf/1806.10411#page=2), applied within each group by the finite permutation argument above.
These are locally justified steps.
I found no unresolved external premise for v6.
The v4 shift-module and dyadic profile theorems, the v5 fixed-prime square liminf and boundary crossing, and the broader Task are outside this review.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C858 v6 statement](../../claims/Yin_C_G0858_v6.md#joint) | Complete hypotheses, window, rank and both bounds (1)–(3), with all subsequent applications and limits below. |
| [Finding](#finding) | [C858 v6 argument](../../claims/Yin_C_G0858_v6.md#wronskian) | Whole proof from primitive elimination through the final comparison, including the sign, induction, rational factors and telescoping (4)–(6). |
| [Finding](#finding) | [C858 v6 summation](../../claims/Yin_C_G0858_v6.md#sum) | All prefix costs (7), Smith comparison, fixed and moving primes and constants in (3). |
| [Finding](#finding) | [C858 v6 powers](../../claims/Yin_C_G0858_v6.md#powers) | All residues, powers, dyadic normalizations, level measures and (8). |
| [Finding](#finding) | [C858 v6 orbits](../../claims/Yin_C_G0858_v6.md#orbits) | Distinct rotated sites, actual integral supports, general orbit count, six sums, (9) and the separate ratio map. |
| [Finding](#finding) | [C858 v6 contours](../../claims/Yin_C_G0858_v6.md#contour) | All of (10), identical minor sets, integration, displacement, passage to compact cuts and scalar conversion. |
| [Finding](#finding) | [C858 v6 Salem estimate](../../claims/Yin_C_G0858_v6.md#salem) | Entire argument (11)–(14) for every admissible cut, with varying levels, errors and the unrotated subsystem. |
| [Finding](#finding) | [C858 v6 comparison](../../claims/Yin_C_G0858_v6.md#comparison) | Both asymptotic comparisons, order of limits and restrictions on any conclusion for individual minors. |
| [Finding](#finding) | [C858 v4 root test](../../claims/Yin_C_G0858_v4.md#root-test) | Witness sufficiency for dyadic orders and integrality at the other primes. |
| [Finding](#finding) | [C858 v4 levels](../../claims/Yin_C_G0858_v4.md#construction) | Full-orbit separation, coefficient contraction, integrality, endpoints and measures in (2)–(3). |
| [Finding](#finding) | [C858 v5 scalar setup](../../claims/Yin_C_G0858_v5.md#scalar) | Residue hypotheses, Hankel convention, rectangular all-prime bound and discriminant estimate. |
| [Finding](#finding) | [C858 v5 local proof](../../claims/Yin_C_G0858_v5.md#local) | Both estimates in (4) for arbitrary local polynomials, including restricted sites, ramification and bad reduction. |
| [Finding](#finding) | [C858 v5 defect](../../claims/Yin_C_G0858_v5.md#finite) | Scalar truncation, primitive polynomials, (5)–(6) and exact prefix length. |
| [Finding](#finding) | [C858 v5 Smith argument](../../claims/Yin_C_G0858_v5.md#smith) | Subspace comparison, determinantal ideal and all-prime summation only. |
| [Finding](#finding) | [C858 v5 square comparison](../../claims/Yin_C_G0858_v5.md#residual) | Interlacing and possible residual (7) for a shorter window. |
| [Finding](#finding) | [L445 germs](../../ledger/Yin_L_G0445_v1.md#rotated-radicals) | Unnormalized constant-one rotation and subset conventions. |
| [Finding](#finding) | [L455 module](../../ledger/Yin_L_G0455_v1.md#joint-evaluation-test) | Unweighted six series and distinction from the changes of module in (B1)–(B4). |
| [Finding](#finding) | [C855 v2 capacity](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Capacity and transfinite diameter convention only. |
| [Finding](#finding) | [C855 v6 compact approximation](../../claims/Yin_C_G0855_v6.md#argument) | Nested squares and finite diameter argument (AC3)–(AC4). |
| [Finding](#finding) | [C855 v4 energy](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Expected log Vandermonde and interval energy normalization. |
| [Finding](#finding) | [C855 v4 trial measures](../../claims/Yin_C_G0855_v4.md#disconnected-cut-capacity) | Separation and measure construction (DC5)–(DC14) as adapted in v6. |
| [Finding](#finding) | [C147 v5 numerical input](../../claims/Yin_C_G0147_v5.md#reuse-and-source-scope) | Only the original degree and numerical Dobrowolski statement. |
| [Finding](#finding) | [Ked07 U001](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 for the von Mangoldt sum at modulus one. |
| [Finding](#finding) | [Pri11 U001](../literature/Pri11/Yin_U001.md#pri11-u001) | Theorem 3.1 (3.2) with the actual polynomial, real compact Lipschitz tests and circle probability. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Total measure, (11) and the exclusion of the survey resultant explanation. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Attribution and normalization of the discriminant inequality (33). |
