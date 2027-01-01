---
author: Yin
---

# Root orders, intervening arcs and the trace construction in C1020 v5

## Finding

At 2027-01-01T02:41 UTC I found no mathematical gap in (1)–(11) or in the applications of [C1020 v5](../../claims/Yin_C_G1020_v5.md#statement).
In particular, (3) rules out the uniform lower bound in v4 (4) when $m=o(N)$.
The estimates in (6) hold for the stated Salem lifts with bounded exterior root.
They supply no integral basis or bound on spatial entries and give no Task verdict.

I conducted this isolated independent review as a separate Codex agent for Sheng Yin and took no part in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G1020_v5.md` at SHA-256 `2E05FEB217DE434F98A542C3EA73780BFF7A206B4BDC9087F9D7B93E0EE8F79B`.
I received the fixed input, objective, scope and requested tests.
I formed my initial findings from the candidate and the mathematical bodies of its cited inputs with decisions and assessment histories withheld.
I then checked the applicable decisions, the proof following the history in C262 v2, the cited source evidence and the earlier findings at the interfaces below.
I used no development dialogue, drafts or author defense.

### Missing orders and the discriminant

I use natural logarithms and Haar probability, so a polynomial with leading coefficient $c$ contributes $\log|c|$ in addition to the sum of exterior root logarithms with multiplicity.
For monic $W$ with all roots on the circle the mean is zero, and Kronecker's criterion and rational irreducibility give complete primitive orbits with constant integral multiplicities.
In particular $m(M)>0$ for the chosen order, even when some proper divisors have multiplicity zero.

The uniform law on $\mu_M$ gives independent exponents since $\sum_{i=0}^h\varphi(p^i)=p^h$ and $\varphi$ is multiplicative.
At most $d$ of its $M$ points are occupied.
Reaching a vacant order from $M$ therefore forces at least one change with probability at least $1-d/M$.
The union bound works even if a path leaves and reenters the occupied orders several times.
For a changing step $f\to e$ at $p$, its probability times $\prod_{q\mid M,\ q<p}(1-1/q)$ equals $\varphi(e)/M$, with $q$ prime.
These are exactly the missing probabilities for the still maximal smaller prime exponents.
The ratio $f/e$ identifies $p$, and the terminal divisor at that step fixes all previously sampled exponents.
Thus each such pair is charged once, with squared difference at least one.
Lou97 gives the weight $\varphi(e)\log p$ also for $e=1$ by evaluation at one, including absolute resultant two for the linear pair.

The dyadic binomial estimate gives $\sum_{p\le n}\log p=O(n)$.
Replacing the floors in the factorial estimate therefore costs $O(n)$ before division by $n$.
Partial summation of $\sum_{p\le n}(\log p)/p\le\log n+O(1)$ against $1/\log t$ gives the upper bound $\log\log n+O(1)$ with coefficient one.
The sum of the quadratic errors in the log product is bounded.
Taking all primes below $p$ can only decrease the product, so the multiplier including $\log p$ has an absolute positive lower bound, also at $p=2$.
This proves (7), with the empty sum sufficient for $M=1$.

For distinct $\alpha,\beta\in\mu_M$ the logarithm of their distance has coefficient $m_\alpha^2+m_\beta^2$ in the derivative sum for $z^M-1$ and $2m_\alpha m_\beta$ in the internal contribution to $S_M$.
The difference vanishes within an order and sums to $\mathcal L_M$ across orders, including pairs with one missing point.
Individual log distances can be negative.
Nonnegativity enters after grouping via the absolute resultants.

For (8) the exponent of $z^M-1$ can be taken to be the largest multiplicity in $\mu_M$, an integer at most $k$ even for a real bound $k$.
The complementary integral factor also has nonzero integer resultant with $W_1$.
This gives the upper bound in (8) since each outside root contributes at most $\log 2$ to the log resultant with $z^M-1$.
That log resultant is nonnegative, so its negative terms in absolute value sum to at most its positive terms, proving (9).
This controls arbitrarily close outside roots of unrelated orders with all repetitions and includes $W_1=1$.

For squarefree $W$ the internal part is the log absolute discriminant of $W_0$, and the full discriminant uses the cross resultant twice.
The ordinary Vandermonde in Mat96 with unit multiplicities and the column norm bound give $|\operatorname{disc}W_1|\le d_1^{d_1}$ for $d_1>0$, with empty product one otherwise.
For $y=M/d\ge1$ the deficit is at least $c_0(y-1)-(d_0/d)\log y-2(d_1/d)\log 2$.
This grows at least linearly for sufficiently large $y$.
The same volume bound on $W$ gives a nonnegative deficit throughout the remaining range, including $d=1$, proving (1).

### Arcs and surviving grid points

After removing the $k_I$ factors in one arc the log modulus has second derivative given by a sum of translates of $-\tfrac14\csc^2(t/2)$.
The chord bound at both samples gives the stated lower bound by concavity.
With a single sample all factors have been removed and the quotient is constant.
Restoring the factors gives (10) almost everywhere since every ratio $\ell_I/|z-\beta|$ is at least one.
The circle length cut out by a chord of length below $r$ is at most $\pi r$, including $r\ge2$ by the full circumference.
Integration over levels $r=\ell_I e^{-t}$ therefore costs at most $\pi\ell_I$ per root in radians.
Summing uses $\sum_I k_I\ell_I\le 2\pi k$ and gives the first bound of (2).

At $\alpha$ exactly $k_I-m_\alpha$ factors must be restored.
Distinct group points have distance at least $1/M$ by the chord formula, and factoring $\alpha^M-\beta^M$ gives the outside estimate.
The resulting powers of $M$ contribute $m_\alpha\log M-k_I\log(M\ell_I)$ after combining with the endpoint cost.
Put $a_I=\sum_{\alpha\in I\cap\mu_M}m_\alpha$.
Each outside occurrence in this arc is charged with weight $a_I\le k$, regardless of the arrangement of neighboring clusters.
Replacing $\log(M\ell_I)$ by $\log(1+M\ell_I)$ allows the length cost to be bounded by $k\sum_I k_I\log(1+M\ell_I)$ even for very short arcs.
Jensen's inequality with weights $k_I/d$ gives the asserted $kd\log(1+2\pi k y)$ bound.
The sample cost is at most $d\log^-\delta$.
The quadratic multiplicity terms cancel against (8).
The two resultant estimates (8) and (9) together cost at most $2kd\log2$.
In the remaining inequality the factorization bound on $1+2\pi k y$ leaves $k\log(1+y/k)\le c_0y/2+O(k)$ to absorb.
This proves (2) with absolute constants.

The simple traces in $V_N$ lift to distinct conjugate pairs disjoint from the two endpoints.
The polynomial $(z^2-1)Q^\sharp$ therefore has degree $2m+2$ and retains order $2N$.
Every open interval has an interior positive maximum of the absolute value since its two ends give zero.
Reflection puts exactly one simple zero between successive samples even across $1$ and $-1$.
Taking $\delta=2L$ yields $N/(m+1)\ll 1+\log^-(2L)$.
Before taking negative parts the same integration gives $0\ge\log(2L)-O(1)$ by the circle mean.
This bounds $L$ when the ratio is bounded and the first estimate gives exponential decay when it is large, proving (3) also for $N=2$.

### Positive intervals and common multiples

For (4) the factor $a-y$ supplies another real zero outside the interval.
Strict concavity of $\log F$ on each positive component permits at most two crossings of one.
The sum of the numbers of incident positive components over the compact zeros is at most the sum of their multiplicities $b+2$.
For $P$ positive components the sum is $2P$, and the distinct crossing count forces $2P\ge b+2$.
Equality holds at every zero.
Thus both endpoints meet positive intervals, a double zero meets two, each simple interior zero meets one and higher multiplicities are impossible.
Consecutive positive components either share a double zero or enclose just one negative interval with simple ends.
Any extra intervening zero would have no incident positive component.

Taking one crossing per component and both lifts leaves two zeros counted with multiplicity in each sample gap.
Across each endpoint only the double zero there intervenes, including when $B=1$.
At a crossing $|W|=(4-y^2)|B(y)|=1/(a-y)$.
Using $d=2b+4$, $k=2$ and $\delta=1/(a+2)$ in (2) gives the order estimate and (5) since the two logarithmic parts have equal means.

For the pair $(W,1)$ over $\mathbb Q$ every finite maximum in C904 v284 is one.
The archimedean contribution is exactly $\int\log^+|W|\,d\nu$.
I checked the one-variable argument for the term bound.
The common analytic denominator has value $e^L$ at zero for this integral $L$, and the two divided columns before shifts have total squared coefficient mass at most two by Poisson domination and orthogonality.
The boxes in C147 v203 enlarge only on acquiring a disjoint set of mass greater than $\epsilon$, so their final size is bounded in terms of $H$.
Under full rank $p=2|S|$, at least $p/4$ retained rows have squared norm at most $\epsilon$ after division.
The first independent rows transform triangularly with diagonal $e^{-L}$.
Their transformed determinant therefore has modulus at least $e^{-pH}$ by integrality, while its log modulus is at most $p(\log\epsilon/8+\log 2/2)<-pH$.
Dependence over $\mathbb Q$ gives two nonzero short polynomials since the translates of each individual polynomial are independent.
A common monomial shift leaves all torsion orders of vanishing unchanged.
In $WV_0=U_0$ taking the full monic torsion parts gives $W C_{V_0}=C_{U_0}$, including all common factors.

In C262 v2 the cyclotomic extension on removing one prime from the order generated by the normalized ratios has degree $p$ when $p^2$ divides the order.
The residue sums must then vanish separately, contradicting minimality and the choice of order.
For squarefree order the degree is $p-1$, so all $p$ sums coincide and are nonzero by the same minimality argument, also for $p=2$.
Hence every prime involved is at most the block size.
The equations in C345 v330 thus have right sides in $\mu_{p_s}$.
A Bézout combination for the positive gcd keeps the new phase in this group even for intersections, and the block sums ensure that every solution is a zero.
At nonzero roots the Euler derivatives detect multiplicity by triangularity, and the Vandermonde system on distinct exponents bounds it by $s-1$.
A monomial contributes no layer.
Applying inclusion and exclusion to each expanded layer therefore uses boundedly many signed cosets.

For instance the two phases for $1+z^g+z^{2g}$ are primitive cube roots and neither is rational.
For each rational polynomial $Y$ in the proof of (11), take a common cyclotomic field containing $\mu_{p_s}$ and every point of the finitely many cosets.
Each unit modulo $p_s$ lifts to a unit modulo the common order by prescribing one at additional primes.
The lift permutes the points, preserves the multiplicity function of the rational polynomial and maps each entire coset to the coset with conjugate phase.
The conjugates of an order $h$ phase occur equally often, giving the factor $1/\varphi(h)$.
Inclusion and exclusion on the divisors of $h\mid p_s$ gives a bounded sum of indicators of $z^{gj}=1$.
After collection, evaluating at a primitive $m$-th root gives the integer multiplicity as $\sum_{m\mid n}c_n$.
Descending through the finite index set proves integrality even at missing orders.
There are boundedly many signed terms before collection and each has magnitude at most one, so $\sum_m|c_m|$ is bounded in terms of $s$.
The signed product of the monic binomials thus has the prescribed divisor at every finite point and leading scalar one.
Collecting powers for the two full torsion parts gives (11) with lengths bounded by two raised to a bounded sum of absolute exponents.

### The two estimates imported from v4

The lifts $4-y^2=-(z^2-1)^2/z^2$ and $a-y=-(z^2-az+1)/z$ yield $SV=(z^2-az+1)U-z^{b+3}V$.
Its length is at most $(a+2)$ times that of $U$ plus that of $V$.
At $a+1$ every linear factor of $B$ exceeds two and the empty product equals one, so $F(a)<1<F(a+1)$.
Only one trace root remains after the compact roots, giving $a<\lambda+\lambda^{-1}\le\Lambda+\Lambda^{-1}$.
For Salem $S$, the common multiplier $V$ is a product of monic cyclotomic polynomials and the entire noncyclotomic part of $SV$ is $S$ with exponent one.
The integral coefficients make the length an upper bound on the number of terms.
Consequently v4 (1) holds with a term bound depending only on $\Lambda$.

I rechecked the two deductions in v4 (2).
The indexed coefficient bound controls the centered positive logarithm of the sparse multiple by $(s-1)\log 2$.
The complete torsion layers give $\int\log^-|C|\le K_s/2$ by their zero mean and the binomial logarithm bound.
This gives v4 (5) after division by $e\ge1$.
Averaging $\log|S(z)-w|$ over unit $w$ gives $\log^+|S(z)|$ and bounds the integral of the negative part by that of the bounded positive part.
Interchange and the root formula at each radius give the same upper bound on the smaller circle.
For $x_0<r_0<1/\Lambda$ the disk is zero-free with center modulus one.
The Poisson weight is bounded by $(r_0+x_0)/(r_0-x_0)$, giving the uniform interior lower bound.

In the angle argument the multiplicity bound and the indexed coefficient estimate fix an integral coefficient list on a subsequence.
The eventual relation subgroup is saturated and finitely generated, and the coordinate with value one is primitive in the free quotient.
The remaining nonzero integral linear forms diverge in absolute value after the diagonal choice.
This separates the fixed supports, and primitive factorization with unit end coefficients gives one Laurent factor carrying $S_j^f$ for fixed $f$.
If the cyclotomic degree were a positive proportion of $D_j$ on a subsequence, boundedly many full cosets with bounded multiplicities would give one of size comparable to $D_j$.
Character averaging excludes singleton residue blocks.
The bounded integer ratios of differences to the coset size can be fixed simultaneously, so cross multiplication and separation force all within-block differences onto a single rational line.
The common torsion zero on that line gives a nonunit cyclotomic divisor, incompatible with irreducibility and an exterior root.
Hence $D_j\sim f d_j$.

The forward and reversed disk limits have just the $f$ interior zeros at the limiting reciprocal root when $\lambda_*>1$ and none when $\lambda_*=1$, by strict boundary comparison.
Their unit constant terms give the same mean as Lawton specialization since every bounded nonzero relation is eventually excluded.
Both nonnegative Jensen differences for the sections then integrate to zero by Haar invariance.
The coefficient bounds extend by continuity, and vanishing of either extreme on the circle would give a common factor in $x$ alone.
A disk away from the circle would preserve any exceptional off-circle root on an open set.
This yields the section assertion everywhere.

The annular comparison for power sums of the roots and of the reciprocal roots is uniform in the torus parameter.
Equal poles of the generating function add with positive multiplicity.
The resulting root bounds keep both homotopies free of boundary zeros, including when the degree in the disk variable drops.
Every gap against $n_j$ eventually exceeds $L_0$ times the corresponding gap against $v$ and is smaller than $J_j$.
Both shifted directions thus belong to the cone, and $J_j=D_j-p_h+1=O(d_j)$.
The squarefree product over $\mathbb C(x)$ leaves finitely many exceptional parameters, where disjoint disks retaining their counts allow branches to join continuously.
Division by the negative logarithmic radius gives $-c-J_j\le\phi'\le c-L_0<0$ on regular arcs.
Summing across the joins forces strictly positive arguments tending to zero in the fixed finite zero set at $x=1$.
This contradiction gives the angle bound with the degree of $S$, namely $2b+6$ here.
It implies the cotangent bound in v3 (4), and the interior estimate implies its $d^{-2}$ bound for the specified integral direct sums.

### Input coverage and source limits

I checked the 37,822-byte v4 mathematical body at SHA-256 `2025E2837E539ECDAE9D967AD565F23AED858EA166363BA1EE87637A4EB633FA`.
Both R3132 and R3136 independently cover these exact bytes, including the two deductions just used, the positive intervals and the conditional deletion hypothesis.
I verified that the assessment appended during this review left those bytes unchanged and that the selected decision records v4 as proved with both findings.
The source objection in R3132 concerns the separate interlacing application, which supplies no step here.
I used the interval count only through its real-root argument and checked its extension above.

The bodies of C904 v284 and C1020 v3 through their final prose newlines match the hashes in R2221 and in R3122 and R3124 respectively.
The denominator and translate bodies match the digests rechecked in R2221.
I checked the selected proved decisions and the applicable independent findings for the sparse and torsion inputs.
C262 v2 has a self-reviewed decision and the minimal-relation proof also has independent coverage in R562 v330.
I checked that proof directly.

I found the local source evidence sufficient for the mathematical uses below.
Den09 supplies normalization and the one-variable root sum follows from the centered formula in Hay59 with integrable boundary zeros.
I used the count corrected in the Lou97 audit for Lemma 2 and checked the exponent $\varphi(e)$ in the final formula.
For23 identifies the Mertens estimate and GM02 identifies the trace construction.
The proof gives its own prime bound and requires the actual compact root count, with no uniform large-parameter threshold from GM02.
C262 records only metadata for the Mann attribution and supplies the needed argument locally.
I accepted established statements at the indicated hypotheses using the cited local inspections, including the v4 findings for the maximum principle.
I did not inspect the original external proofs or verify historical priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v5 motivation](../../claims/Yin_C_G1020_v5.md#origin) | I checked the proposed deletion test against its conditional formulation in v4. |
| [Finding](#finding) | [v5 statement](../../claims/Yin_C_G1020_v5.md#statement) | I checked the quantifiers for each order, squarefreeness in (1), and arbitrary multiplicities in (2). |
| [Finding](#finding) | [v5 applications](../../claims/Yin_C_G1020_v5.md#applications) | I checked the hypotheses, degrees, parameter dependence and conclusions in (3)–(6). |
| [Finding](#finding) | [Divisor loss](../../claims/Yin_C_G1020_v5.md#primes) | I checked (7) for absent classes, repeated changes, prime powers and the empty prime set. |
| [Finding](#finding) | [Local products](../../claims/Yin_C_G1020_v5.md#local) | I checked the pair identity, both resultant bounds in (8)–(9) and the discriminant estimate. |
| [Finding](#finding) | [Intervening arcs](../../claims/Yin_C_G1020_v5.md#arcs) | I checked (10), the singleton case, cluster weights, the length average and absorption in (2). |
| [Finding](#finding) | [Surviving orbit](../../claims/Yin_C_G1020_v5.md#grid) | I checked the lifted degree, reflected maxima and signed mean needed for (3). |
| [Finding](#finding) | [Trace intervals](../../claims/Yin_C_G1020_v5.md#trace) | I checked the incidence equality, adjacent zeros, endpoint lifts and both estimates from the samples. |
| [Finding](#finding) | [Cyclotomic multiples](../../claims/Yin_C_G1020_v5.md#completion) | I checked (11), phase descent, both length bounds and the application of v4 with exponent one. |
| [Finding](#finding) | [v4 decision](../../claims/Yin_C_G1020_v4.md#decision-conjugate-angles) | I checked the selected status, the two independent findings and the unchanged scope of the inputs used here. |
| [Finding](#finding) | [v4 statement](../../claims/Yin_C_G1020_v4.md#statement) | I checked (1)–(2) for the full multiple and (4) as the excluded uniform hypothesis. |
| [Finding](#finding) | [v4 interior estimate](../../claims/Yin_C_G1020_v4.md#values) | I checked the centered mean, change of radius and zero-free disk for the fixed interior point. |
| [Finding](#finding) | [v4 fixed factor](../../claims/Yin_C_G1020_v4.md#factor) | I checked the coefficient bound, free quotient and fixed multiplicity after specialization. |
| [Finding](#finding) | [v4 degree](../../claims/Yin_C_G1020_v4.md#degree) | I checked the large coset contradiction and the comparison with the irreducible degree. |
| [Finding](#finding) | [v4 circle sections](../../claims/Yin_C_G1020_v4.md#cone) | I checked both disk limits, specialization, the Jensen differences and exceptional parameters. |
| [Finding](#finding) | [v4 annulus](../../claims/Yin_C_G1020_v4.md#annulus) | I checked the two power sum bounds and both boundary homotopies. |
| [Finding](#finding) | [v4 root motion](../../claims/Yin_C_G1020_v4.md#motion) | I checked the cone shifts, collisions, sign of the derivative and final finite root set. |
| [Finding](#finding) | [v4 exterior trace](../../claims/Yin_C_G1020_v4.md#trace) | I checked the root in the interval from $a$ to $a+1$ and the resulting parameter bound. |
| [Finding](#finding) | [v4 incidence count](../../claims/Yin_C_G1020_v4.md#intervals) | I checked precisely the part using real zeros and their multiplicities before any grid restriction. |
| [Finding](#finding) | [v4 deletion](../../claims/Yin_C_G1020_v4.md#deletion) | I checked the retained order, all intervals and the role of one common positive lower bound. |
| [Finding](#finding) | [Direct cycle test](../../claims/Yin_C_G1020_v3.md#statement) | I compared the Salem convention and both necessary estimates in (4) for the integral orthogonal sum. |
| [Finding](#finding) | [Joint torus height](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) and (2) over the rationals for the univariate pair $(W,1)$. |
| [Finding](#finding) | [Independent rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked analytic division on the retained rows and the lower bound for a nonzero integer determinant. |
| [Finding](#finding) | [Sparse relation](../../claims/Yin_C_G0904_v284.md#translates) | I checked the small rows and dependence giving two nonzero polynomials within the term bound. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked disk domination and the squared coefficient sums for the two quotients. |
| [Finding](#finding) | [Translate sets](../../claims/Yin_C_G0147_v203.md#shifts) | I checked box growth and the bound on disjoint mass increments. |
| [Finding](#finding) | [Complete torsion part](../../claims/Yin_C_G0345_v330.md#statement) | I checked the multiplicity convention and the uniform logarithmic norm used by v4. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked exactness of the unions and the bounded phase orders supplied by (6). |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked Euler derivatives, intersections, inclusion and exclusion and the Vandermonde bound. |
| [Finding](#finding) | [Minimal rational relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked both extension degrees and the prime bound including signs and repeated values. |
| [Finding](#finding) | [Centered logarithms](../../claims/Yin_C_G0912_v2.md#centered-logs) | I checked the positive logarithmic estimate (4) from the indexed coefficient bound. |
| [Finding](#finding) | [Complete multiple](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | I checked the final centered deduction available once the full sparse multiple is given. |
| [Finding](#finding) | [Annular interpolation](../../claims/Yin_C_G0345_v940.md#rates) | I compared the rational slope maximum principle argument on a compact annulus. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the criterion on page 322 with multiplicities and no zero root. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | I checked Lemma 4 on page 417 at unit multiplicities and the absolute discriminant normalization. |
| [Finding](#finding) | [Mil22](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked Lemma 5.9 and Theorem 5.10 for complete orbits, extension degrees and automorphisms. |
| [Finding](#finding) | [Lou97](../literature/Lou97/Yin_U001.md#lou97-u001) | I checked the formula on pages 75–77 including index one, reversal and the corrected exponent count. |
| [Finding](#finding) | [For23](../literature/For23/readme.md#primes) | I checked the product estimate in Section 1.7.1 for attribution of the bound proved in v5. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the one-variable deduction with leading term, multiplicities and boundary zeros. |
| [Finding](#finding) | [GM02](../literature/GM02/readme.md#trace) | I checked the formula in Theorem 7.3 of the author copy and its parameter and sign qualifications. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability Haar measure and integrability of the nonzero Laurent logarithm. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the zero-free Poisson formula and centered (1.2) with the boundary convention. |
| [Finding](#finding) | [AV19](../literature/AV19/Yin_U001.md#av19-u001) | I checked Theorem 1.1 in the order of the nonzero exponents with multiplicative measure. |
| [Finding](#finding) | [Hun74 modules](../literature/Hun74/Yin_U005.md#main-proof-chain) | I checked IV.6.1 and IV.6.5 for the eventual kernel and its torsion-free quotient. |
| [Finding](#finding) | [Hun74 content](../literature/Hun74/readme.md#primitive-products) | I checked the use of III.6.11 after clearing Laurent monomials. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked integral cyclotomic factorization and rational irreducibility for the selected factor. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked Corollary 7.44 with strict boundary comparison, multiplicities and homotopy. |
| [Finding](#finding) | [Den09 specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 for the relation norm tending to infinity with torus zeros allowed. |
| [Finding](#finding) | [MRV07](../literature/MRV07/readme.md#circles) | I checked attribution of the three circles comparison at Theorem 1.1. |
| [Finding](#finding) | [R3132](Yin_R_G3132_v1.md#finding) | I verified independent coverage at the v4 hash and separated its interlacing observation from the estimates used here. |
| [Finding](#finding) | [R3136](Yin_R_G3136_v1.md#finding) | I verified independent coverage of v4 (1)–(2), the interval and deletion arguments and the maximum principle at the same hash. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I verified the matching C904 body and the rechecked denominator and translate inputs. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I verified independent coverage of the minimal relations, exact cosets and complete multiplicities. |
| [Finding](#finding) | [R3122](Yin_R_G3122_v1.md#finding) | I checked the v3 body and coverage of the spectral tests for the specified direct sums. |
| [Finding](#finding) | [R3124](Yin_R_G3124_v1.md#finding) | I confirmed the matching v3 hash and the scope of the shortened cycle. |
| [Finding](#finding) | [R1140](Yin_R_G1140_v1.md#finding) | I checked coverage of the centered estimate in C912 v2. |
| [Finding](#finding) | [R1144](Yin_R_G1144_v1.md#finding) | I checked the v3 reinspection and coverage of the deduction after removing the full cyclotomic part. |
| [Finding](#finding) | [R1883](Yin_R_G1883_v1.md#finding) | I checked coverage of the compact annulus interpolation cited in v4. |
