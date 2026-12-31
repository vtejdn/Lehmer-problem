---
author: Yin
---

# Optimal rates for Laurent tests on two classes of algebraic units

## Finding

At 2026-12-31T08:09 UTC I completed an isolated independent review of the entire working [C1010 v9](../../claims/Yin_C_G1010_v9.md#statement) for Sheng Yin.
The SHA-256 of all 453 lines was `3E683012C5A7278C06180D7FE9B5D02BD35ABF65ED0066D4B1B826075F4AF4E5`.
I was the delegated Codex reviewer in a fresh context and had no role in developing or repairing the proof.
The assignment supplied the fixed input, the problem, earlier adoption identifiers and the requested checks.
I formed my initial findings from v9 and the relevant mathematical bodies with assessment histories withheld.
I then checked the cited decisions, the relevant portions of the earlier reviews, the retained source evidence and the norm calculation filed after the assessment in C231 v1.
I used no development dialogue or author defense.

I find (1) proved for each $b\ge4$ and each of the two stated domains, including strictness for each test and simultaneous nonvanishing for every positive target rate below the minimum.
I also find (2) and the assertions surrounding (15) proved at their stated quantifiers.
This finding covers an intermediate theorem and makes no adoption or Task decision.

### Admissible tuples and the local inputs

The traces determine the inverse pairs with multiplicity through $X^2-(z_i+z_i^{-1})X+1$.
Grouping opposite powers after division by $X^b$ gives a monic integral trace polynomial by the stated recurrence, and the lift of any integral vector has monic integral polynomial with constant term one.
A collision at exponent $n$ gives the nonzero relation vector $n(\epsilon e_i-\epsilon'e_j)$ even when the indices agree and the signs differ.
Thus $\mathcal M_b\subseteq\mathcal D_b$, and a torsion coordinate is excluded already by comparison with its own inverse.
Signed permutations preserve both conditions.
The nonvanishing requirement ranges over all such tuples of algebraic units, including tuples whose trace vectors are outside $\mathbb Z^b$.

For an arbitrary class modulo $p^k$, C1010 v8 uses four distinct auxiliary primes $q>4b$ away from $p$.
The degree $e>1$ orbit of a generator of $\mathbb F_{q^e}^{\times}$ has length $e$ by its order and avoids both branch values.
There are enough remaining linear roots for the three patterns $(b)$, $(b-1,1)$ and $(2,1,\ldots,1)$.
At the fourth prime the inverse pairs away from $\pm1$ give $(q-3)/2$ split traces, leaving $(q-1)/2$ nonsplit traces away from $\pm2$.
This permits precisely one nonsplit pair.
Coprime congruences preserve the prescribed class and allow $|c_1|>2b$.

At each auxiliary prime the trace roots are distinct and avoid $\pm2$, so the monic lift has distinct reductions on all $2b$ roots.
The localization $\mathbb Z_{(q)}$ is a discrete valuation ring, the splitting field over $\mathbb Q$ is finite Galois and the residue extension is finite separable.
The decomposition group therefore lifts residue Frobenius, whose permutation is detected on the separated reductions.
No separability condition on the prescribed reduction at $p$ is needed.
The first two projected permutations give transitivity and a point stabilizer transitive on its complement.
Conjugating the third gives all transpositions on pairs.
The fourth fixes the pairs and inverts just one, so conjugation supplies the full kernel of independent inversions.
This gives $W_b$ and transitivity on roots, hence irreducibility.
The root sum excludes an orbit on the unit circle, and conjugacy then excludes torsion.
Dividing any relation by its image under the single inversion at $i$ gives $z_i^{2a_i}=1$, forcing $a_i=0$.
This supplies both nonemptiness and density without imposing a size bound.

### The minimum and the strict upper bound

In the powered product the quadratic for trace $X_i$ has middle coefficient $-C_n(X_i)$, so each coefficient is symmetric, integral and of separate degree at most $n$ in the traces.
The leading Laurent vector of $c^\alpha$ has entries $\sum_{j\ge i}\alpha_j$ with traces indexed from one.
Differences recover $\alpha$, and the first entry gives total degree.
The lexicographically largest such vector survives and every absolute exponent is bounded by the degree.
Subtracting the matching leading monomial from a symmetric polynomial preserves integrality and the separate degree bound and terminates in a finite box.
This gives ordinary degree at most $n$ for $a_{n,j}$ and proves the degree identity for pullbacks.
The torus maps onto $K_b$ because each trace independently covers $[-2,2]$.

Powering retains all multiplicities and multiplies the total logarithmic measure by $n$.
Bounding each root product gives the binomial upper bound in (3).
Reflecting each exterior root $\beta$ to $1/\overline\beta$ with factor $|\beta|$ preserves the boundary modulus and gives leading coefficient $e^{nm(P_c)}$.
Orthogonality bounds its square by the original squared coefficient norm even with coincident powers.
Zero measure at integral $c$ would put all powered polynomials in a finite integer box, forcing a repetition among the positive powers of each nonzero root.
This contradicts both eligibility conditions.
The bound at $n=1$ gives finiteness up to the measure of any eligible integral example, proving attainment and strict positivity.

The orbit product is nonzero in the Laurent domain and descends by inversion invariance and symmetry to $D_*$ over $\mathbb Q$.
Every labeling on the dense inputs has algebraic integer value by condition 1, so the rational product is integral.
Continuity into $\mathbb Q_p$ and closedness of $\mathbb Z_p$ give local integral values everywhere for every prime.
An integral vector therefore gives a rational value with no denominator prime.
At a minimizing vector every labeling is eligible by invariance, so condition 2 gives $|D_*(c)|\ge1$ even for a reducible minimizer.

With $s=|W_b|$ one has $t=\deg D_*\le sL(H)$ and $\|D_*\|_{K_b}\le\|H\|_{\mathbb T^b}^s$.
For $t>0$ start the disk estimate at an exterior representative, which exists by positivity of the minimum.
The polynomial in the disk variable obtained by inversion and multiplication by $w^t$ is nonzero at the evaluation point and satisfies $G(w)=w^{2t}G(1/w)$.
It cannot be constant, so the first interior bound is strict and stays strict through the remaining boundary suprema.
Taking representatives of modulus at least one gives the sum of log moduli $\lambda_b(\mathcal A_b)$.
Thus $1<e^{sL(H)\lambda_b(\mathcal A_b)}\|H\|_{\mathbb T^b}^s$.
For $t=0$ the product has modulus at least one and the rate is at most zero.
Conversely an admissible trace test pulls back with unchanged norm and degree and meets condition 1 by the integral trace representation.

### The finite grids and the exceptional primes

Fix $0<\tau<\rho<\lambda_b(\mathcal A_b)$ and then $r$ with $r\rho/(r+1)>\tau$.
The binomial polynomials have integer values also at negative integers.
Their scaled leading coefficients give covolume $\prod_{|\beta|\le k}(R^{|\beta|}/\beta!)$ by triangularity.
With a slack coordinate each index has mean $k/(r+1)$, so convexity applied to the factorial bound gives the stated geometric mean estimate.
The cube of side twice the $d_r$th root of the covolume has mean translated lattice count $2^{d_r}>1$.
A nonzero difference and summation over the $d_r$ coefficients give (4) since $R/k=(B+1)/(M+1)$.

All $3b+1$ scalar entries are integral on the lattice, have degree at most $N$ and have modulus at most $4^b$ on $K_b$ by the trace expansion and (3).
The substitutions stay in the real box there, with degree at most $Nk$ and norm at most $\delta$ for each listed polynomial.
The logarithmic cost of $2d_r$ divided by $Nk$ tends to zero for fixed $r$, while $\log M/N$ and $\log(M+1)/N$ tend to $\rho$.
Hence one $N$ works for both strict inequalities in (5).

Outside the first exceptional set, $C$ is invertible and $CQ$ has a nonzero coefficient modulo $p$.
For a fixed scalar residue $t$, independent choices of the two digit vectors run through the entire Cartesian power of the scalar residue set.
If there were $M^2=k+1$ different residues, successive univariate root bounds in each coordinate would force the reduction of $Q$ to be zero.
When $p<M^2$ a collision is automatic.
Since $p>M$, equal second digits in a collision would force equal first digits.
The nonzero second difference is invertible, and changing its sign if needed and reducing the fraction gives exactly the bounds in (7).
This argument needs no uniqueness of a small rational representative.

Any nonintegral representative of an original coefficient supplies a factor $dc_j-u$ divisible by $p$ at the tested vector.
At every algebraic unit tuple the traces and their elementary symmetric functions are algebraic integers, so this factor cannot vanish.
Otherwise choose an integral representative vector $c^0$ in the finite box.
The same grid argument applies to each powered coefficient and each $a_{N,j}$ respects congruence since it has integral coefficients.
Excluding the prime divisors of all nonzero differences $d\,a_{N,j}(c^0)-u$ over the whole box and fraction list forces actual equality for every selected powered representative.
This enlargement is finite and independent of the evaluation vector and prime.
The resulting bound on all $2b+1$ coefficients gives (8) by (3).

A tuple above $c^0$ consists of units and is ineligible by the definition of the minimum.
For $\mathcal D_b$ the chosen relation must come from a signed collision, including the possible vector $\pm2ne_i$.
For $\mathcal M_b$ any nonzero relation suffices.
In either case it fails on every relabeling of every eligible tuple.
The product defining $V_a$ has no zero Laurent factor and descends integrally by the recurrence and leading term subtraction.
The factor for the identity permutation with no inversions vanishes at the chosen tuple above $c^0$, so $V_a(c^0)=0$ and congruence transfers that zero modulo $p$.
The two finite lists of factors therefore give both claims in (6) for one $U$, including the empty product convention.

### Division, nonvanishing and the rate

The inverse series of $B_p$ has integral coefficients since its constant term is one.
Truncation below $h$ gives $A_p\equiv1$ through degree $h-1$, with degree at most $J\ell+h-1$.
After adjoining $q\nmid C$ to $S$, the prime powers in $D_\ell$ and the extra modulus $q$ are pairwise coprime.
Coefficientwise reduction modulo $qD_\ell$ gives (9), including the missing coefficients of degree $d$.
At integral $c$ any nonzero residue among the $G_i(c)$ gives a factor $1-G_i(c)^{p-1}$ divisible by $p$.
Raising that factor to $e_p$ gives $p^{e_p}\mid B_p(G(c))$, hence the same divisibility for $A_p(G(c))$ and then for $A(G(c))$.
At a common zero (6) supplies $p\mid U(c)$ and $e_p\le\ell$ suffices.
These alternatives may vary with both the prime and the point, and yield a single divisor of every numerator value.

For any algebraic unit tuple each $CG_i(c(z))$ is an algebraic integer.
Clearing a monomial of degree $|\nu|$ leaves a factor $C^{d-|\nu|}$, so $C^d A(G(c(z)))=C^d+q\beta$ with $\beta$ integral over $\mathbb Z$.
A zero would make $\beta=-C^d/q$ a rational algebraic integer, impossible since $q\nmid C$.
The same coefficient calculation in the Laurent ring leaves a nonzero constant modulo $q$, so the content is prime to $q$.
This proves nonvanishing of the auxiliary factor on all unit tuples.
Multiplication by $U^\ell$ preserves nonvanishing on the selected domain, and division by $D_\ell$ preserves it there as well.

The factorial valuation satisfies $v_p(\ell!)\le e_p$ by summing the geometric series before taking the integer part.
Omitting the fixed primes of $S$ loses at most $\ell\sum_{p\in S}\log p/(p-1)$ in the lower bound for $\log D_\ell$.
Also $e_p\le\lfloor2\ell/p\rfloor\le v_p((2\ell)!)$.
Thus $\log D_\ell$ has order $\ell\log\ell$ and dominates any fixed linear cost.

For fixed $K$ the monomial count $\binom{(K+J)\ell+J}{J}$ is polynomial in $\ell$ because the list was fixed before choosing $K$.
After division, the constant term of $A$ costs $D_\ell^{-1}$ and every other term costs at most $q\delta^{K\ell}$ before the factor $V^\ell$.
Eventually $D_\ell^{-1}\le\delta^{K\ell}$, giving (13).
The degree bound per $\ell$ is $u+(K+J)d_0$, and $u,V,J,d_0,\delta$ are independent of $K$.
Consequently the ratio in (14) tends to $\log(1/\delta)/d_0>\tau$.
Choose one such $K$ and then take $\ell$ sufficiently large.
The norm is below one and the polynomial is nonzero on the nonempty domain, excluding an integer constant.
The positive numerator of the rate therefore permits use of the degree upper bound, giving rate greater than $\tau$ simultaneously on the required domain.
Together with the strict upper bound this proves both suprema and their nonattainment.

### Quantifiers in the unrestricted implication

A gap for all integer polynomials bounds both minima below.
If the unrestricted infimum of positive measures is zero, the ceiling supplied by the constant two gives a finite coefficient box in each bounded degree, including the leading coefficients.
The positive minima through degree $d$ then have infinitely many strict decreases to zero.
Below $\log 2$ a minimizer at a decrease has degree $d$, unit leading coefficient and no zero root, since removing a zero would preserve measure.
The absolute constant coefficient lies between one and $e^{m(P)}<2$.
After a sign change the polynomial is monic, and any proper factorization would yield a positive competitor of smaller degree by additivity.
Smyth's strict threshold applies eventually to its nonzero root different from one.
Reciprocity and the absence of roots $\pm1$ give degree $2b$ and constant term one.

For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^n)$, all extensions of an embedding of $L$ give the same modulus on $\alpha$.
Their positive log contributions therefore add to the positive log contribution of the norm $\gamma=N_{K/L}\alpha$ at that embedding.
Counting the restrictions to $\mathbb Q(\gamma)$ gives $m(P)=[L:\mathbb Q(\gamma)]m(\gamma)$.
If $L$ were proper, the norm would be a unit of lower degree and positive measure at most the record, contradicting strict decrease even at equality.
Hence the $2b$ powers are distinct at every common exponent and the tuple belongs to $\mathcal D_b$ regardless of its Galois group.

Every competitor for $\lambda_b(\mathcal D_b)$ has positive measure at the record degree, so the record realizes this minimum.
The dimensions tend to infinity along a subsequence, which suffices to force the liminf in (2) to zero by (1).
Conversely a positive liminf permits one fixed smaller positive rate in every sufficiently large dimension with a separate test for each dimension.
The inclusion of the two domains gives $R_b(\mathcal M_b)\ge R_b(\mathcal D_b)$.
Distinct signed powers alone give no deduction of full multiplicative independence here.

For (15) a collision-free example has positive measure and the extra term $\log(2b+1)/(2n_b)$ is less than $\sigma$ since $n_b\ge4b/\sigma$ and $\log(2b+1)<2b$.
The bound at $n=1$ then gives finiteness for fixed $b,\sigma$.
Conversely $b\log4<2b\le n_b\sigma/2$, so (3) places every record with measure below $\sigma/2$ inside (15) without a collision.
A gap exceeding $2\sigma$ suffices for the proposed assertion, and its validity for some fixed positive $\sigma$ in all sufficiently large dimensions would exclude shrinking records.
The construction uses $\rho<\lambda_b(\mathcal A_b)$ to infer ineligibility in (8) and supplies no uniform positive choice of $\rho$.
The earlier vanishing rate concerns tests nonzero even on independent algebraic tuples with nonunit coordinates.
An extension to the tests for $\mathcal D_b$ would imply arbitrarily small positive measures by (2).

### Evidence and limits

The pre-assessment texts of C1010 v8, C1010 v2 and C933 v35 through their final line endings match the digests in R3070, R3034 and R1890 respectively.
I checked the selected arguments and the earlier findings at the interfaces below and verified the norm calculation directly.
R515 records self-review.
I used the retained source inspections at their specified editions and passages without a fresh audit of the original publications.
Den09 supplies the Haar probability convention and the local root calculation uses the centered formula in Hay59 after removing any power at zero.
The boundary logarithms are integrable and contribute zero correction, leaving the full leading coefficient term even for constants.
The recorded qualifications about normalized height and the electronic display do not affect this calculation.
I accept the field and residue statements and Smyth's strict threshold at the checked hypotheses.
The symmetric polynomial, disk, coefficient and volume estimates have local proofs at the scopes used here.
I found no unresolved source or mathematical dependency for these assertions.
The unrestricted gap question remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Unit restriction](../../claims/Yin_C_G1010_v9.md#origin) | I checked why the earlier specialization permits nonunits. |
| [Finding](#finding) | [Two suprema](../../claims/Yin_C_G1010_v9.md#statement) | I checked both domains, both test classes, strictness, approximation and the exact equivalence in (2). |
| [Finding](#finding) | [Least measure](../../claims/Yin_C_G1010_v9.md#minimum) | I checked reciprocal parametrization, nonemptiness, (3), positivity and attainment. |
| [Finding](#finding) | [Upper bound](../../claims/Yin_C_G1010_v9.md#upper) | I checked integer values on the entire lattice, both orbit product cases and the rate of a pullback. |
| [Finding](#finding) | [Small polynomials](../../claims/Yin_C_G1010_v9.md#grid) | I checked the constants in (4), the scalar list and the simultaneous choices in (5). |
| [Finding](#finding) | [Common residue zeros](../../claims/Yin_C_G1010_v9.md#residues) | I checked interpolation over each allowed residue field and the finite exceptional sets in (6) and (7). |
| [Finding](#finding) | [Forbidden relations](../../claims/Yin_C_G1010_v9.md#relations) | I checked (8) and the separate constructions of integral factors for the two domains. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G1010_v9.md#divisor) | I checked the truncated inverse, the congruences in (9) and integer values in (10). |
| [Finding](#finding) | [Extra prime](../../claims/Yin_C_G1010_v9.md#units) | I checked denominator clearing, nonvanishing on unit tuples and the content assertion. |
| [Finding](#finding) | [Rate limit](../../claims/Yin_C_G1010_v9.md#rate) | I checked (11)–(14), the order of choices, eventual positive degree and the supremum. |
| [Finding](#finding) | [Unrestricted problem](../../claims/Yin_C_G1010_v9.md#records) | I checked both implications of (2) and the scope of the comparison with multiplicative independence. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G1010_v9.md#limits) | I checked the dependence on the minimum, both estimates for (15) and the conditional consequence of a vanishing rate. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the measure and the unrestricted infimum in (2) with the original quantifiers. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm in arXiv v1, Section 1, pp. 1–2. |
| [Finding](#finding) | [Den09 root calculation](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and all multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR electronic edition, Part I, Section 1.2, pp. 3–4. |
| [Finding](#finding) | [C1010 v8 tests](../../claims/Yin_C_G1010_v8.md#statement) | I checked the Laurent normalization, the unchanged integrality hypothesis and the larger domain of the earlier obstruction. |
| [Finding](#finding) | [C1010 v8 specialization](../../claims/Yin_C_G1010_v8.md#specialization) | I checked the use of rational coordinates with nontrivial prime divisors for the comparison in the introduction. |
| [Finding](#finding) | [C1010 v8 density](../../claims/Yin_C_G1010_v8.md#density) | I checked the four auxiliary primes, the orbit product and the passage to all local coefficients using condition 1 alone. |
| [Finding](#finding) | [C1010 v8 decision](../../claims/Yin_C_G1010_v8.md#decision-independent-coordinates) | I checked the selected density argument and the range of the earlier limit. |
| [Finding](#finding) | [R3070](Yin_R_G3070_v1.md#finding) | I matched the reviewed statement, specialization and density argument to the uses in v9. |
| [Finding](#finding) | [C1010 v2 conventions](../../claims/Yin_C_G1010_v2.md#statement) | I checked the definitions of the coefficient body, ordinary degree and the full powered product. |
| [Finding](#finding) | [C1010 v2 inverse pairs](../../claims/Yin_C_G1010_v2.md#roots) | I checked the leading vector, integral subtraction, torus norm and strict form of (8). |
| [Finding](#finding) | [C1010 v2 powers](../../claims/Yin_C_G1010_v2.md#powers) | I checked the degree bound for each coefficient and both measure bounds with multiplicity. |
| [Finding](#finding) | [C1010 v2 lattice](../../claims/Yin_C_G1010_v2.md#binomial) | I checked the integer values, scaled determinant and strict volume estimate in (10). |
| [Finding](#finding) | [C1010 v2 substitutions](../../claims/Yin_C_G1010_v2.md#grid) | I checked the independent choices of affine digits used before reduction modulo a prime. |
| [Finding](#finding) | [C1010 v2 decision](../../claims/Yin_C_G1010_v2.md#decision-optimal-rate) | I checked the adopted proof sections supplying these four estimates and constructions. |
| [Finding](#finding) | [R3034](Yin_R_G3034_v1.md#finding) | I matched the checked degree, power, volume and interpolation arguments to the inputs used here. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), all integer competitors, reciprocity and the degree of every positive power. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I checked the selection of the strict record reduction and its threshold and norm inputs. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I matched the independent check of the minima and the norm descent to the reduction used in (2). |
| [Finding](#finding) | [Mil22 symmetric polynomials](../literature/Mil22/readme.md#symmetric) | I checked the coefficient rings and leading term attribution in the Kea Books edition, Theorem 5.36, pp. 99–101. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I checked the generator and Frobenius orbit facts in Propositions 4.19–4.20 and their proofs on pp. 65–66. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I checked finite Galois splitting and conjugate orbits over the rationals on pp. 31, 37, 42 and 44–46. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the decomposition group and residue surjectivity in Tags 09EC and 09ED of the October 2026 snapshots. |
| [Finding](#finding) | [C984 v5 reductions](../../claims/Yin_C_G0984_v5.md#approximation) | I checked the four prescribed residue patterns used in the proof of density. |
| [Finding](#finding) | [C984 v5 action](../../claims/Yin_C_G0984_v5.md#group) | I checked the projection onto permutations and generation of individual inversions. |
| [Finding](#finding) | [Sha23](../literature/Sha23/readme.md#polynomials) | I checked the disk maximum and factorization attributions in the May 2023 notes, pp. 54 and 88. |
| [Finding](#finding) | [MV226](../literature/MV226/Yin_U001.md#mv226-graeffe-transform) | I checked the integer coefficient and Landau bounds in version 1.0 at 25cfec7, Section 2. |
| [Finding](#finding) | [Fuk19](../literature/Fuk19/readme.md#edition) | I checked the strict volume attribution in the Spring 2019 notes, Section 1.3, Theorems 1.3.1–1.3.2, pp. 10–11. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold and positive reciprocity on printed p. 169. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | I checked the scope of the published 1971 edition inspection of pp. 169–175. |
| [Finding](#finding) | [Smy71 qualification](../literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | I checked that the constant endpoint qualification does not enter the theorem used on records. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked the embedding counts and exact total measure in (17)–(19) at a degree drop. |
| [Finding](#finding) | [C231 v1 decision](../../claims/Yin_C_G0231_v1.md#decision-complete-retained-proof-adoption) | I checked selection of the retained norm argument and the relationship of its review. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the scope of the self-review of the norm product used in C933 v35. |
