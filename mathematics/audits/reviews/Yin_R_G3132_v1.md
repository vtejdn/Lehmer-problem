---
author: Yin
---

# Sparse multiples, conjugate angles and the trace construction in C1020 v4

## Finding

At 2027-01-01T02:31 UTC I found no mathematical gap in the statement or argument of C1020 v4.
The two bounds in (2) hold for the irreducible polynomial under (1), including unrestricted cyclotomic degree.
For complete grids a bound on the exterior root bounds the number of grids and hence the term count in (16).
The deletion conclusion is conditional on (4) and the other hypotheses on the divisors.
I found a problem in one sentence of the source proof of MS12b, Theorem 3.2(i), and verified the needed conclusion from the cited project argument below.

I conducted this isolated independent review as a separate Codex agent for Sheng Yin with no role in proof development.
I checked the entire working file `mathematics/claims/Yin_C_G1020_v4.md` at SHA-256 `2025E2837E539ECDAE9D967AD565F23AED858EA166363BA1EE87637A4EB633FA`.
I received the objective, fixed input, scope and requested checks.
I formed my initial findings from the candidate and the mathematical portions of its cited Claims with assessment histories withheld.
I then checked the relevant fixed decisions, the proof of the minimal relation bound placed after the history in C262 v2, the indicated predecessor findings, the source records and selected original passages.
I used no development dialogue, drafts or author defense.
This finding addresses the intermediate Claim only and gives no Task verdict.

### The value estimate and the full multiplicities

I used Haar probability and the total natural logarithmic measure, including $\log |c|$ for the leading coefficient.
Den09 v1 supplies the normalization and integrability for nonzero Laurent polynomials.
The root sum follows by removing the monomial at zero and using Hay59, Part I, Section 1.2, (1.2), with zero boundary contributions and multiplicity.
Thus $m(S)=\log\lambda$ and $m(C)=0$.
Removing a scalar and the lowest monomial of a rational Laurent input and making it monic preserves the number of terms and gives (1).

In C262 v2 the extension degree of $\mathbb Q(\zeta_M)$ over $\mathbb Q(\zeta_{M/p})$ is $p$ when $p^2\mid M$ and $p-1$ for squarefree $M$ divisible by $p$.
The first degree forces each residue group to vanish separately, so minimality puts every normalized term in the zero class and contradicts the choice of $M$.
In the second case the residue sums are equal and nonzero, so there are at least $p$ terms.
This includes $p=2$ and repeated roots of unity.
Consequently C345 v330 has boundedly many minimal partitions and ratios for bounded support.
The simultaneous power equations give entire cosets by taking the gcd of their exponents, and consistency of the coefficient equations makes every point of each coset a zero.

For $u$ distinct exponents the first $u$ Euler derivatives starting at order zero give an invertible Vandermonde system at any nonzero root of multiplicity at least $u$, which is impossible.
Every positive Euler derivative of a polynomial with at least two terms is nonzero.
Intersecting the coset unions for successive derivatives gives the multiplicity layers.
Inclusion and exclusion in each layer costs a bounded number of rotated binomial logarithms of equal finite integral norm.
Summing the layers gives the full $K_s$ bound, so the negative logarithmic mean of $C$ is at most $K_s/2$.

AV19 v1, Theorem 1.1, gives the coefficient sum bound $2^{u-1}M(W)$ by summing in support order.
The centered positive part in C912 v2 is therefore bounded by $(s-1)\log 2$.
Subtracting the cyclotomic logarithm and dividing by $e\ge1$ gives (5) with the stated constants.
For each fixed $z$ the average of $\log|S(z)-w|$ over $w$ is $\log^+|S(z)|$.
Its positive part is uniformly bounded on the two compact products, so its negative part has bounded integral as well.
After interchange each root contributes $\log\max(r,|\alpha|)$ at radius $r$, proving the mean comparison.
On $|z|\le r_0<1/\Lambda$ the logarithm of the modulus is harmonic with center value zero.
The kernel in the zero-free formula on page 2 of Hay59 is bounded above by $(r_0+x_0)/(r_0-x_0)$ after rescaling, giving a uniform positive lower bound upon exponentiation.

### Extraction and loss of degree

Bounded degree and bounded roots allow only finitely many monic integer polynomials, and irreducibility excludes a root at one.
Thus a failing sequence has $d_j\to\infty$.
The multiplicity bound gives $e_j\le s-1$, so the coefficient sum is at most $2^{s-1}\Lambda^{s-1}$.
Integrality permits a fixed ordered coefficient list.

The diagonal choice on the countable lattice makes each evaluation constant eventually or divergent in absolute value.
The eventual kernel is finitely generated and saturated, so sufficiently late maps descend simultaneously to a free abelian quotient by Hun74, IV.6.1 and IV.6.5.
Evaluation at one on the first generator makes its image primitive.
In a basis extending it, a bounded subsequence for a nonzero remaining linear form would give an eventual relation with the first generator, proving (6).
In particular distinct Laurent monomials in any fixed finite support stay distinct eventually.
The Gauss content argument works after monomial clearing since nonzero reductions have nonzero product over each prime field.
Unit end coefficients of the product force unit end coefficients in every normalized integral factor.
Selecting one factor carrying $S_j$ and fixing its multiplicity gives (7) by unique factorization and Bel17.

For the selected factor the relevant support bound is its own fixed number of terms.
If $\deg C'_j$ were a positive fraction of $D_j$ on a subsequence, bounded multiplicities and the exact coset union would give a whole coset of size $g_j\gg D_j$.
Averaging against residue characters gives a vanishing sum in every occupied class, excluding singletons.
Within any class the evaluated difference of two distinct exponents is $hg_j$ with $0<|h|\le D_j/g_j$.
Fixing the partition and these integers gives $h'u-hu'=0$ even across different classes, since (6) excludes every eventual relation with a nonzero remaining coordinate and a constant relation must also vanish.
The differences therefore lie on one primitive integral line.
At one fixed index the same torsion power of the coset representative annihilates all block polynomials on that line.
Its cyclotomic minimal polynomial gives a common nonunit Laurent divisor after substitution.
Irreducibility then forces only torsion zeros in every late specialization away from zero, contradicting $S_j$.
Thus $D_j=f d_j+o(D_j)$, with no comparison needed between $\deg W_j$ and $d_j$.

### Sections and motion of the roots

The fixed group widths and diverging gaps give (9) including a possibly negative $p_h$.
On compact subsets of the disk the forward and reversed limits have unit constant coefficients.
For $\lambda_*>1$ the only possible interior zero of either is $\lambda_*^{-1}$ and it has multiplicity $f$ by the strict disk comparison around it.
For $\lambda_*=1$ any interior limit zero would force interior zeros on a fixed compact subset, contradicting escape to the boundary.
Jensen's formula at the center therefore gives (10) in both cases.
In Den09 v1, Theorem 14 on page 12 states Lawton's limit for complex Laurent polynomials with integral specialization vectors, including torus zeros.
For each fixed norm bound (6) eventually excludes all the finitely many possible nonzero relations with that bound.
The limit of the logarithms is legitimate since the measures are positive, giving the same value $f\log\lambda_*$ for $m(P)$.

For each integral cone vector the new exponents are strictly increasing from zero to $H$.
Haar invariance and integrability give the average section measure.
The interior and exterior logarithmic contributions are separately nonnegative with zero integrals by the two extreme coefficient identities.
The resulting coefficient inequalities extend by continuity from a set of full measure.
A common zero of the extremes on the circle would annihilate every coefficient and give a nonunit divisor in $x$ alone, impossible with irreducibility and at least two groups.
A disk away from the circle would preserve any exceptional off-circle root count on an open parameter set by Sha23, Corollary 7.44.
This proves the assertion for every section.

Fixing $v$ first makes the annulus and inner root bound uniform over $Y$ by compactness, also for the reversal.
Symmetry makes both sets of power sums holomorphic across collisions.
The rational slopes in C345 v940 and the maximum principle of Sha23, Corollary 7.52, give the stated Hadamard comparison with $\rho^{ck} B_1^k=1$.
The generating series converges for $|t|<r^c$.
In the rational expression each distinct pole has a nonzero contribution multiplied by its positive multiplicity.
Applying this to the roots and their inverses gives both bounds in (11).
The cone makes the powers nonnegative in the first homotopy and in the reciprocal homotopy after division by $u^H z^{b_h\cdot w}$.
Absorbing the boundary phase in $Y$ keeps the disk boundary free of zeros, and the initial polynomials are nonzero constants, giving (12).

For $L_0>c$ fixed and $J_j=b_h\cdot n_j+1$, every gap of $n_j$ eventually exceeds $L_0$ times the corresponding fixed gap and is less than $J_j$.
The gaps of $v$ are positive integers.
Both differences in the proof thus belong to the cone, and (8) and (9) give $J_j=O(d_j)$.
The substitutions have exponents $L_0v+(n_j-L_0v)$ and $J_jv-(J_jv-n_j)$, both equal to $n_j$.
They exclude respectively $|u|<r^{c-L_0}$ and $|u|>r^{-c-J_j}$.

The squarefree product over $\mathbb C(x)$ leaves only finitely many exceptional parameters for each $j$.
The simple-root integral gives local holomorphic branches on regular arcs.
Disjoint disks with fixed root counts for the original polynomial force endpoint limits and permit a backward choice from $u=1$ even at a collision.
For the continuous lift ending at zero both the argument derivative and the radial logarithmic derivative on each regular arc equal $\Re(xu'(x)/u(x))$.
Dividing the two logarithmic inequalities by $h<0$ gives $-c-J_j\le\phi'\le c-L_0<0$.
Continuity allows summation across the finite partition without any bound on its size.
Hence $0<(L_0-c)\theta_j\le\phi(0)\le(J_j+c)\theta_j\to0$, impossible for the finite zero set of the fixed nonzero polynomial $P(1,u^v)$, even if one is a root.

### Interlacing and the source comparison

For the distinct torsion trace nodes in C914 v3 the specified monic integral polynomial has degree $g$.
The variance in C345 v38 is at most $L^2$, and each unused root costs at most $L+2$ at a node, also when a residue vanishes.
Monic division and the trace recurrence give integer periodic coefficients with Fourier algebra norm at most twice the total absolute residue mass.
San20 v5, Theorem 1.1, thus gives boundedly many signed congruence indicators independently of the period.
The shifted quotient has at most $2h+3$ positions and constant term one.
The displayed clearing identity retains every noncyclotomic multiplicity since each other factor has torsion zeros only.
The case $g=0$ already has bounded degree.

MS05 v2, Proposition 5(a), requires a monic denominator and either $P(1)=0$ or $Q(1)=0$ with $2P(1)-Q'(1)<0$.
MS12b v2, Theorem 7.3, uses two monic polynomials and the equation with right side $2/(z+1)$.
The circle polynomial is $P$ for the circular pair and type I and $Q$ for type II.
Removing the endpoints costs at most four roots, including the possible triple root at one.
The semicircle sign changes in C901 v575 leave at most eight degrees beyond the distinct roots counted, so $(e-1)\deg S\le8$ and $e\le3$ for the Salem outputs of degree at least four.
The added endpoint factors leave trace deficiency at most five.
The reciprocal quadratic alternatives are excluded in this application, and types III and IV alone give no such conclusion here.

For MS12b v2, Theorem 3.2 on page 8, both CC denominators are monic.
Parts (i) and (ii) respectively require the right limits at two of $(r_1-2)(r_2-2)$ and $r_1r_2$ to be less than one and greater than one.
On page 9 the proof counts all numerator zeros of the reduced product between its extreme poles.
This count fails in part (i).
Choose the quotient having the largest pole of either quotient.
To the right of that pole its function $r_i(x)-x$ decreases from positive infinity to negative infinity.
Its zero survives in the product since both denominators are regular there.

I checked the required interface using the symmetric matrices for $H_1,H_2$ in C901 v575.
Their Schur complements give the complete polynomials, so every root is real and parity pairs the noncompact roots.
For $x>2$ the factors $x-r_i(x)$ increase strictly.
A solution of their product equation with both factors negative would force the first right limit to exceed one.
Once both are positive their product increases strictly from below one to infinity, giving exactly one simple exterior solution.
In part (ii) the positive product decreases strictly to zero, again giving exactly one simple exterior solution.
The monic reciprocal lift and Kronecker's criterion now give the required Salem factor and torsion remainder in the selected Salem cases.
This verifies the application independently of the printed zero count.

At $x_*=\sqrt\lambda+1/\sqrt\lambda$, positivity gives $r_i(x_*)\ge c_i/(x_*+2)$ for the positive integral masses $c_i$.
Part (i) bounds each mass by $x_*(x_*+2)$ and part (ii) bounds their product by $(x_*+2)^2$.
Clearing the two Fourier series thus has uniformly bounded term count and introduces only torsion zeros in the denominators.
The map $y\mapsto y^2$ is unramified away from zero, so multiplication by the reflected expression and descent give exactly $S^2$ after normalization.

### Trace roots, complete grids and deletion

In GM02, Theorem 7.3 in the author copy dated 1 January 2002 fixes a separable input and allows the threshold for $a$ to depend on it.
The remark on printed page 21 permits double roots with positive second derivative.
The sign at an input zero is $-1$ by the formula on printed page 19, correcting the value on page 20.
The candidate supplies the argument for the bounded parameter independently.

The two minus signs in $(4-y^2)(a-y)$ give a monic cubic.
The values of $F$ at $a$ and $a+1$ bracket one strictly, including for $B=1$.
With $b+2$ distinct compact roots this exhausts degree $D=b+3$.
The inverse pairs give the converse count for a Salem lift and the odd value of $D$ gives the two endpoint signs.
For a torsion trace $y$ the equation would make $a-y$ a unit with every conjugate greater than one, impossible even at $a=3$.
The monic factor containing $\lambda$ has unit constant term and therefore contains the only interior root.
Any remaining factor would have only circle roots, whose positive powers have bounded integral elementary symmetric functions at fixed degree and hence form a finite set.
This proves the claimed irreducibility by the Kronecker argument.

On each positive gap strict logarithmic concavity allows at most two level-one crossings and two require a maximum greater than one.
Counting incident ends bounds twice the number of positive gaps by $b+2$, while the distinct compact roots force the reverse inequality.
Equality is necessary at every zero, so a double zero touches two positive gaps, larger multiplicities are impossible, and every positive maximum exceeds one.
At most two even frequencies occur and each grid can occur at most twice.

The lower median $p$ of the odd frequencies is at least a constant times $r$, with at least a constant times $r$ distinct frequencies between $p$ and $q$.
Thus $(\cos\delta)^{-r}$ is bounded on $[0,5\pi/p]$ for large $r$.
The interval of length $4\pi/q$ starting at $\pi/(2p)$ contains at least three interior zeros of the largest frequency regardless of its parity.
An incident positive gap at the middle zero stays inside and the vanishing $p$ factor costs at most $4\pi p/q$.
For the distinct first odd zeros the sum of consecutive triple spans is at most $\pi/p$.
A triple of span $O(1/(pr))$ traps another positive gap where the middle factor is $O(q/(pr))$.
Additional zeros only shorten the adjacent gaps.
The geometric mean yields $O_A(r^{-1/2})$ for the least maximum, forcing bounded $r$ since $a<\Lambda+\Lambda^{-1}$.

Each lifted grid contributes one copy at every order $m>2$ dividing $2n_i$.
The lift of the cubic $(4-y^2)(a-y)$ contributes two powers of $z^2-1$ and the grids consume $r$ powers.
Equation (16) clears the deficit for $r>2$ and keeps the surplus for $r<2$.
Its constant is $(-1)^{k_0}$ and the torsion exclusion leaves exactly $k_0$ copies at each endpoint and none elsewhere.
The two summands contribute at most $3(k_1+1)2^r$ and $k_0+1$ terms, also for the empty product.
This gives (1) with $e=1$.

The lift of the monic integral divisor $Q_N$ divides the squarefree lifted grid and contains $\Phi_{2N}$, so its first angular zero is $\pi/N$.
Choosing a single $a$ with $4(a-2)\eta^2>1$ uses the common positive bound in (4) on every one of the $m_N+1$ intervals.
The expression $4(a-2\cos t)(\sin t\,Q_N(2\cos t))^2$ exceeds one somewhere in each interval and vanishes at both ends.
Two crossings per interval and the exterior trace exhaust the degree.
The lift has degree $4m_N+6\equiv2\pmod8$, and $d\theta_N\le d\pi/N\to0$.
Bounded degree on a subsequence would contradict finiteness at bounded exterior root and exclusion of one.
Thus any successful sequence eventually escapes each fixed term bound in (1).

The body of C1020 v3 before its assessment history with one final newline matches the SHA-256 in R3122 and R3124.
The endpoint values and signature $(8k+1,1)$ meet GM02, Theorem 1.2, for the even complement.
Shortening the integral negative cycle in v3 keeps the spatial bound and gives dimension $O_{K,\Lambda}(d)$.
Dividing by $1+x_0^{\ell'}\le2$ preserves its interior lower bound of order $d^{-2}$.
The angle obstruction uses $|\theta\cot(\theta/2)|\to2$.
The conditional outputs violate that necessary bound for the specified integral sums, while (2) satisfies both spectral tests in the sparse classes.
The existence of the divisors satisfying (4), a bounded integral basis in the sparse classes, and unrestricted additional factors and integral gluings remain undecided here.
Since $\lambda+\lambda^{-1}>3$, these conditional examples have $m(S_B)=\log\lambda>\log((3+\sqrt5)/2)$.

I accept the external theorem statements used here at the editions and hypotheses identified above and in the bound source records.
I checked the applications and the indicated source comparisons, using the existing source inspections for the remaining statement evidence.
My review includes no full audit of the external proofs, in particular the original proofs of Lawton's and Sanders's theorems.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Spatial tests](../../claims/Yin_C_G1020_v4.md#origin) | I matched both proposed failure tests to (4) of v3 at bounded exterior root. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1020_v4.md#statement) | I checked all quantifiers in (1) through (4), the Salem convention, and the degree after full division. |
| [Finding](#finding) | [Interior value](../../claims/Yin_C_G1020_v4.md#values) | I checked the centered logarithms, both circle means, absolute integrability and the Poisson estimate. |
| [Finding](#finding) | [Laurent factor](../../claims/Yin_C_G1020_v4.md#factor) | I checked the coefficient bound, diagonal extraction, primitive quotient coordinate, normalization and (7). |
| [Finding](#finding) | [Residual degree](../../claims/Yin_C_G1020_v4.md#degree) | I checked the torsion coset size, fixed ratios of differences, common divisor and (8). |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G1020_v4.md#cone) | I checked (9) and (10), specialization, both averaged equalities and removal of exceptional sections. |
| [Finding](#finding) | [Annulus](../../claims/Yin_C_G1020_v4.md#annulus) | I checked uniform bounds for both sets of power sums, their poles and the two disk exclusions. |
| [Finding](#finding) | [Argument variation](../../claims/Yin_C_G1020_v4.md#motion) | I checked both substitutions, root continuation, radial differentiation and the uniform speed estimate. |
| [Finding](#finding) | [Interlacing](../../claims/Yin_C_G1020_v4.md#classes) | I checked the three classes, their exact multiplicities and the additional torsion node hypothesis. |
| [Finding](#finding) | [Trace lift](../../claims/Yin_C_G1020_v4.md#trace) | I checked the source comparison, the two root counts, the norm obstruction and irreducibility. |
| [Finding](#finding) | [Positive intervals](../../claims/Yin_C_G1020_v4.md#intervals) | I checked the concavity and incidence count with shared zeros and multiplicities. |
| [Finding](#finding) | [Grid estimates](../../claims/Yin_C_G1020_v4.md#grids) | I checked the odd median, both short intervals and the dependence on the parameter in (15). |
| [Finding](#finding) | [Grid factors](../../claims/Yin_C_G1020_v4.md#clearing) | I checked all orders, the power of the endpoint factors, the term bound and (16). |
| [Finding](#finding) | [Orbit deletion](../../claims/Yin_C_G1020_v4.md#deletion) | I checked the retained primitive orbit, one fixed parameter, the compact root count, the degree and the angle. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1020_v4.md#limits) | I checked the conditional obstruction, the permitted summands and the lower bound for total measure. |
| [Finding](#finding) | [C1020 v3](../../claims/Yin_C_G1020_v3.md#statement) | I checked the Salem convention and the uniform hypotheses and bounds of (4). |
| [Finding](#finding) | [Even realization](../../claims/Yin_C_G1020_v3.md#realization) | I checked the endpoint, signature and integral splitting conditions for the conditional outputs. |
| [Finding](#finding) | [Shortened dimension](../../claims/Yin_C_G1020_v3.md#separation) | I checked the deduction of both spectral estimates after shortening the cycle. |
| [Finding](#finding) | [Tests in v3](../../claims/Yin_C_G1020_v3.md#limits) | I checked the small angle and small value implications for the prescribed integral sums. |
| [Finding](#finding) | [C345 v330](../../claims/Yin_C_G0345_v330.md#statement) | I used (1) for the full cyclotomic product of a rational sparse parent. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | I checked that each retained pattern consists entirely of zeros and that the number of patterns is bounded. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | I checked Euler derivatives, the Vandermonde bound and inclusion and exclusion with repeated factors. |
| [Finding](#finding) | [C262 v2](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | I checked the cyclotomic field degrees for minimal rational subsums, including the prime two. |
| [Finding](#finding) | [C912 v2](../../claims/Yin_C_G0912_v2.md#centered-logs) | I checked the ordered coefficient estimate and the positive part in (4). |
| [Finding](#finding) | [C345 v940](../../claims/Yin_C_G0345_v940.md#rates) | I compared the rational slopes in the annulus argument only. |
| [Finding](#finding) | [C914 v3](../../claims/Yin_C_G0914_v3.md#interlacing-boundary) | I checked exactly which representations give a bounded number of terms. |
| [Finding](#finding) | [Torsion nodes](../../claims/Yin_C_G0914_v3.md#torsion-nodes) | I checked strict separation, the degree deficiency, signed residues, exact clearing and the centered estimate. |
| [Finding](#finding) | [One pair](../../claims/Yin_C_G0914_v3.md#single-pairs) | I checked the two monicity conventions, endpoint losses and multiplicity bound. |
| [Finding](#finding) | [Two pairs](../../claims/Yin_C_G0914_v3.md#two-pairs) | I checked the mass bounds, simplicity and descent of the even product. |
| [Finding](#finding) | [C345 v38 residues](../../claims/Yin_C_G0345_v38.md#poles) | I checked the positive weights, their total variance and the effect of unused roots. |
| [Finding](#finding) | [C345 v38 clearing](../../claims/Yin_C_G0345_v38.md#sparse) | I checked the periodic integer sequence, constant coefficient and polynomial identity. |
| [Finding](#finding) | [C901 v575 types](../../claims/Yin_C_G0901_v575.md#circle) | I checked the semicircle signs and possible triple endpoint for types I and II. |
| [Finding](#finding) | [C901 v575 circular pair](../../claims/Yin_C_G0901_v575.md#other) | I checked bracketing with a monic denominator and a possibly nonmonic numerator. |
| [Finding](#finding) | [C901 v575 products](../../claims/Yin_C_G0901_v575.md#product) | I checked the two real symmetric matrices, the exterior roots and the descent through the square map. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability, the natural logarithm and integrability of the nonzero Laurent polynomial. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the one-variable deduction with leading coefficient and boundary roots. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the zero-free Poisson integral and the centered Jensen formula in Part I, Section 1.2. |
| [Finding](#finding) | [AV19 U001](../literature/AV19/Yin_U001.md#av19-u001) | I checked Theorem 1.1 for nonzero coefficients indexed in increasing exponent order. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#main-proof-chain) | I checked IV.6.1 and IV.6.5 for the eventual kernel and its torsion-free quotient. |
| [Finding](#finding) | [Gauss's lemma](../literature/Hun74/readme.md#primitive-products) | I checked the attribution to III.6.11 and the argument modulo primes for several variables. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic factorization, degrees, irreducibility and identification of a torsion minimal polynomial. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked strict boundary comparisons and homotopy of the disk count with multiplicity. |
| [Finding](#finding) | [Den09 U002](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | I checked Theorem 14 for the relation norm, integral vector and Laurent polynomial with possible torus zeros. |
| [Finding](#finding) | [MRV07 A502](../literature/MRV07/readme.md#circles) | I checked the attribution and logarithmic interpolation in Theorem 1.1. |
| [Finding](#finding) | [Maximum modulus](../../literature/pdf/Sha23.pdf#page=88) | I checked Corollary 7.52 on the open annulus and continuity on its closure. |
| [Finding](#finding) | [MS05 U001](../literature/MS05/Yin_U001.md#ms05-circular-interlacing) | I checked both alternatives in Proposition 5(a) of v2 and the Salem restriction. |
| [Finding](#finding) | [MS12b U002](../literature/MS12b/Yin_U002.md#ms12b-u002) | I checked the definitions and Theorems 3.2 and 7.3 in v2 at their respective hypotheses. |
| [Finding](#finding) | [Two endpoint tests](../../literature/pdf/MS12b.pdf#page=8) | I compared the two strict right limits and both product equations in Theorem 3.2. |
| [Finding](#finding) | [Source qualification](../../literature/pdf/MS12b.pdf#page=9) | I checked the zero count for part (i) against the positive partial fractions. |
| [Finding](#finding) | [San20 U001](../literature/San20/Yin_U001.md#san20-u001) | I checked the uniform signed coset conclusion of Theorem 1.1 for a finite cyclic group. |
| [Finding](#finding) | [GM02 trace formula](../literature/GM02/readme.md#trace) | I checked the edition, dependence on the fixed polynomial and the double root remark. |
| [Finding](#finding) | [GM02 author copy](../../literature/pdf/GM02--author-2002.pdf#page=20) | I compared printed pages 19 through 21, including the sign at a zero of the input. |
| [Finding](#finding) | [GM02 U001](../literature/GM02/Yin_U001.md#unimodular-realization) | I checked Theorem 1.2 at the signature of the even complement in v3. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the Kronecker criterion for each monic irreducible factor with all roots on the circle. |
| [Finding](#finding) | [R562 v330](Yin_R_G0562_v330.md#bounded-energy-band-dips-review) | I compared its coverage of the cosets and multiplicity layers of C345 v330. |
| [Finding](#finding) | [R1140 v1](Yin_R_G1140_v1.md#finding) | I compared its verification of the centered inequality of C912 v2. |
| [Finding](#finding) | [R1144 v1](Yin_R_G1144_v1.md#finding) | I compared its v3 node polynomial, endpoint and noncyclotomic multiplicity checks. |
| [Finding](#finding) | [R3122 v1](Yin_R_G3122_v1.md#finding) | I matched the reviewed body and the scope of the shortened cycle estimates in C1020 v3. |
| [Finding](#finding) | [R3124 v1](Yin_R_G3124_v1.md#finding) | I matched the reviewed body, realization and conditional spectral tests in C1020 v3. |
