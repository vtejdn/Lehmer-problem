---
author: Yin
---

# Independent review of relative cyclotomic products and the real orbit in C1038 v4

## Finding

I found no mathematical gap in the [statement and full proof of C1038 v4](../../claims/Yin_C_G1038_v4.md#statement).
For fixed $0<\mu<1/10$ and $0<\xi<1/4$, every sufficiently large even $d$ and every integer $Z\ge 2H$ admit a single example satisfying (1) through (3).
The field and the precision of approximation can depend on $Z$, and the dyadic ramification index can be arbitrarily large.
The integrality in (1) is relative to $K$ and the estimates in (2) and (3) concern one specified real embedding.

I completed this review for Sheng Yin at `2027-01-01T20:54` UTC as an isolated Codex reviewer with no role in proof development.
I reviewed the entire working file `mathematics/claims/Yin_C_G1038_v4.md` with SHA-256 `062AA1AC0D1E0F06E5A3EE164925C92E967DF4191D02395FF25ED130DE3B3E0A`.
I formed my initial findings from the candidate and the mathematical passages of its cited inputs with assessment histories and earlier findings withheld.
I then compared the relevant fixed decisions, review evidence and local source inspections with the interfaces used here.
I received no proof development discussion or author defense.

### Label counts and the integral prefix

The initial count is $\lceil H/2\rceil$, including order one.
For large $H$, $Q^2>H$ separates the groups for primes $p>Q$ from one another and from orders with a higher prime power above $Q$.
In a group $t=pu$ one has $p\nmid u$ and $u\le H/Q<Q$.
There is one initial pure label, so adding one for an odd group size or two for an even size gives the required parity and at least two pure labels.

The bound for $\vartheta(H)$ in C910 v18 gives at most $\sqrt H+(4\log 2+o(1))H/\log H$ primes by separating those above $\sqrt H$.
Thus the extra pure labels cost at most $8H/\log H$.
On each interval $(V,2V]$ the reciprocal sum is $O(1/\log Q)$ for $V\ge Q$.
The $O(\log\log H)$ intervals therefore cost $o(H)$ even counting all initial multiples via $H/p$.
The higher powers have at most $\sqrt H$ possible bases, at most $\log_2 H$ exponents each and at most $H/Q$ multiples each.
This costs $O(\sqrt H\log^7 H)$ extra labels and the binary choices cost $O(Q\log H)$.
Both are $o(H/\log H)$.
Since $s-\lceil H/2\rceil=(20+o(1))H/\log H$ and $r\le 2L$, reserving the $r$ nonunits and $7L$ positions leaves $D\ge10H/\log H$ unit labels at one in addition to the initial order one.

The finitely many odd orders divide $2^f-1$ for a common $f\ge2$, so cyclicity supplies all representatives and the chosen common prime components.
In characteristic two the coefficient at distance $j\le L$ depends on the new variable $b_j$ through $6b_j+b_j^2=b_j^2$.
All other terms use earlier variables or fixed coefficients.
Frobenius is bijective, and the roots of $U^{[2]}$ are the squared roots of $U$ with their multiplicities.
Each trace lifts to a nonzero representative by the quadratic with constant term one, including the double root at trace zero.
This realizes all seven positions per root even when the representatives require a larger residue field.

### Assigning every exponent vector

For $j_o=1$ the initial contribution is empty.
For $j_o>1$, $A\le H/3<s$ ensures a repeated positive entry or a positive entry and a zero.
At $t=j_ob_o$ we have $\gcd(t,b)=b_o$, including shared odd factors of $b_o$ and $j_o$.
Two copies with exponent $b$ square a contribution of order $j_o$, preserving that odd order.
Adding a pure $p$ label with the same exponent doubles only the $p$ component, preserving its order even when $p\mid b$.
A zero second exponent changes nothing.
A distinct pure label is available even for $t=p$, and removing these two positions leaves an even group.

The power $r$ is divisible by four.
While choosing blocks of four and seven there are $s-o(s)$ entries left.
Seven equal entries satisfy (4) and four of them allow a zero sum.
Otherwise there are at least $(s-o(s))/6$ distinct values and at most $19(2H+1)$ ordered pairs of distinct values with infrequent differences.
Some second coordinate therefore occurs with two distinct first coordinates in frequent pairs.
Each excluded value rules out at most two representations of a given difference.
Avoiding three and then five values leaves enough of the twenty representations for (4), and avoiding two suffices for the four positions.
The signed exponent $-e'$ at the squared representative contributes $-2e'$ in (4).
Through the duplicated orders only $o(H/\log H)$ entries are spent, so more than $(t+1)/2$ remain whenever another pair modulo sign is needed.

After each removal with nonzero remainder the gcd of the retained original entries increases by a factor at least the chosen prime and stays at most $H$.
Including a final removal leaving only zeros costs $O(\tau\log H)=o(H/\log H)$ of the $D$ positions.
Zeros can fill all remaining positions in that case.
Otherwise at least $\tau$ normalized entries are prime to each small odd prime.
All selections together cost $O(Q\log H)=o(\tau)$, so some invertible class modulo each $q$ still has at least $\tau/(2q)\gg\log^3 H$ entries.

For $p>H/3$ the next odd multiple $3p$ exceeds $H$, so each such group has exactly two positions after the addition.
Descending order keeps total expenditure through this range at most $(8+o(1))H/\log H$, leaving more than $(p+1)/2$ entries even at $p=H$.
For $Q<p\le H/3$ the total spent remains $o(H)$ against at most $H/6+1/2$ classes.
Every remaining group can thus be paired to cancel its common $p$ component.
In the normalized product every remaining prime power divides its corresponding $q\le Q$, since the cofactors $u$ are small and duplicated orders have already been treated.
For the selected common residue $b$ modulo $q$, the signed binary sums form a progression of $2^{\lceil\log_2 q\rceil}$ terms with invertible step $2b$, covering every residue.
Each correction acts on just its own prime component, and restoring the gcd preserves the identity on the normalized part.
This leaves exactly the prescribed odd order, including for sparse vectors and negative original exponents.

### Simultaneous realization over a real number field

In C1038 v3 take $p=3$, $m_0=2$ and $b=s$.
The modulus is admissible eventually and $X^s(X+X^{-1})^s$ is monic reciprocal of degree $2s$ with constant term one.
The triangular map with diagonal one gives the trace reduction $Y^s$ and hence even integral prefix coefficients for $F_*$.
The four distinct primes avoid both two and three.

A generator of $\mathbb F_{2^f}^\times$ has degree $f$ since no smaller field can contain it.
The irreducible reduction gives degree $f$ for the monic lift and forces residue degree at least $f$ above two.
The local degree sum gives one such prime with ramification index one.
The simultaneous congruences allow a negative constant term, and $f\ge2$ gives derivative one at zero modulo each $q_i$.
For the second polynomial the signs at zero and one give $0<\varpi<1$.
At every dyadic place reduction forces $v(\varpi)>0$ with $v(2)=1$.
The intermediate terms then have valuation greater than one, so $ev(\varpi)=1$.
The ramification index is divisible by $e$ and the residue degree is at least $f$, exhausting the global upper bound $ef$ at a single place.
The constant term makes $\varpi$ a unit at every other finite place.
The conditions on $c,b$ make the second polynomial vanish at one modulo each $q_i$ with derivative one, even if $q_i$ divides $e$.
For either polynomial the next digit solves a linear congruence with unit slope.
The resulting roots in $\mathbb Q_{q_i}$ define successive embeddings since the two polynomials have the full degrees $f$ and $e$ over their respective base fields.
The image contains $\mathbb Q$, so the induced residue field is exactly $\mathbb F_{q_i}$.

The zero prefix permits a lift of $\bar H_0$ with those exact trace coefficients since $s-r\ge L$.
In (5) only $Y^rH_0$ contributes to the prescribed prefix because $r>L$ and $\deg V<s-L$.
The coefficient of degree $s-r$ in $\varpi F$ reduces to $-1$, giving valuation $-1/e$ in $F$.
Triangularity preserves the integral prefix, the failure of integrality and the absence of other denominator primes.
The free coefficients can be matched separately over the four prime fields since two is invertible there.
At the real embedding the rounding step is $2(\prod_i q_i)\varpi^T$ and each integer chosen is $O(\varpi^{-T})$.
The simple real trace roots have disjoint neighborhoods away from $\pm2$.
The derivative bounds give opposite signs at distances $C\varpi^T$ and bounded inverse trace derivatives give the asserted changes of the angles and exterior logarithm.
The center satisfies the strict tolerance $1/d$, which therefore persists for large $T$.

The splitting field over $K$ is finite Galois and the selected local rings are discrete valuation rings with finite separable residue extensions upstairs.
Squarefree trace reductions avoiding $\pm2$ separate every lifted root, so a lift of residue Frobenius acts by the specified permutations.
The cycles of lengths $s$ and $s-1$ give transitivity and a point stabilizer transitive on the complement.
On pairs the third pattern has a quadratic and odd remaining lengths $s-2$ or $1,s-3$, giving a transposition by an odd power.
Double transitivity supplies all transpositions.
At the fourth prime the odd degree $h$ is $s-1$ for even $s$ and $s-2$ for odd $s$.
The $h$th power fixes both members over the long factor and any extra split pair, reversing just the nonsplit linear pair.
Its conjugates give the whole inversion kernel.
Transitivity and the exterior root exclude torsion roots, and one inversion in a torsion relation would force $x_i^{2a_i}$ to be torsion at a nonzero coordinate.
This also excludes equal powers of distinct roots for every common nonzero integer exponent, proving the degree assertions.

### Precision at one finite place

The inclusions of integer rings in finite extensions are injective and integral.
We may therefore work at one prolongation to a field containing the roots, the comparison lifts and the required roots of unity.
For $v(y)<0$ monicity gives $v(H_0(y))=(s-r)v(y)$, so (5) bounds $v(y^r-\varpi^{-1})$ below by $1+(r-L-1)v(y)>rv(y)$.
This forces $rv(y)=-1/e$ and gives $v(\varpi y^r-1)\ge1+(L+1)/(er)$.
Replacing each factor with $v(y)<0$ by $1-Y/y$ gives a polynomial with nonzero reduction equal to the monic product on the integral traces.
It differs from $\varpi F$ by a unit scalar since both minimum coefficient valuations are zero.
Comparison with $-\bar H_0$ counts exactly $r$ traces of negative valuation and matches all other traces with multiplicity.

The ratio of two such traces reduces to one since $r$ is a power of two.
If its distance from one had valuation strictly between zero and $1/r$, the top binomial term would be the unique term of valuation below one in the power difference.
For representatives of negative valuation $1-1/(xx')$ is a unit and $v(x')=v(y')$, so the same precision holds for their ratios.
The zero signed sum cancels the common representative exactly.

At an integral trace, $v(y^r-\varpi^{-1})=-1/e$ gives $v(H_0(y))\ge1+1/e$.
The two units above each trace permit the prescribed orientation, including at the repeated residue one.
Odd roots of unity reduce bijectively at each odd order by separability, so their lifts are multiplicative by using a common odd multiple.
Reducing the linear factorization of the lifted minimal polynomial supplies a root $w$ reducing to $z$ with $[K_0(w):\mathbb Q]\le2fs$ by the trace polynomial and the quadratic.
In $w^t-1$ only the factor $w-\zeta_z$ has positive valuation, at least $1/(2fs)$ by the degree bound, with infinity allowed.
The same lower bound applies to the coefficients of index below the residual multiplicity $m$ in the expansion about $w+w^{-1}$ since they lie in that same field and reduce to zero.
At displacement of valuation $\delta$ with $0<\delta<1/(2fs^2)$, the unit coefficient at $m$ gives $m\delta<1/(2fs)$, strictly below every competing valuation and incompatible with $v(H_0(y))\ge1+1/e$.
For $z\ne1$ the factor $1-1/(xw)$ is a unit.
For $z=1$ the center is $2$ in $K_0$, so the earlier coefficients have valuation at least one, giving $v(y-2)\ge1/s$ and $v(x-1)\ge1/(2s)$.
These arguments establish (7) uniformly in the ramification index.

### Relative products and the length comparison

Integer powers preserve each positive precision about one by geometric summation and inversion.
The signed action realizes the assignment at the chosen place, so for some $\sigma$ and primitive odd lift $\zeta$ we have $v(\sigma Y-\zeta)\ge c_*$.
For $j/j_o=2^k>1$ a primitive multiplier solves $X^{2^{k-1}}+1=0$.
The expansion at one has constant two and even intermediate coefficients, giving valuation $2^{1-k}\ge1/Z$ for the difference from one, including $k=1$.
For odd $j$ the lift already has the desired order.
One linear factor thus contributes at least $c_*$ and the others at that image have nonnegative valuations.

At any image the $r$ nonunit positions cost at most $rA/(er)=A/e$ in negative valuation, hence at most $\varphi(j)A/e\le Z/e$ for its cyclotomic factor.
The bound $c_*-(2^s s!)Z/e>0$ holds with all repetitions.
Galois invariance places the product in $K$, which has just one dyadic place, and monicity with constant term one makes every root a unit elsewhere.
Passing to distinct images divides the valuation by the stabilizer size.
For two entries the ordered choices have equal multiplicity even if some ratios coincide, and the removed homogeneous factors multiply to one by inversion.
For one entry each root occurs equally often.
For exponent one this gives $\prod_{x\in\Omega}\Phi_j(x)=\prod_{\operatorname{ord}\zeta=j}P(\zeta)$ since $d$ is even.
At $Z=2H$ both indices $j,2j$ qualify whenever $jA\le H$.
The orders dividing $n$ and the orders $2j$ with $j\mid n$ and $n/j$ odd give the two complete readings through $H$.

In C910 v22 the free degree count is $k=s-L$.
At two, either primitive prefix of length $N$ leaves $\lceil N/2\rceil$ reduced orders, and at odd primes at least that many survive.
A denominator would force a nonzero reduced polynomial of degree at most $k-1$ to vanish on at least one node per reduced order.
Thus $N=2(s-L)-1$ suffices for either sign.
Both this threshold and $H$ have ratio tending to one with $d$, and $H$ lies strictly below the threshold eventually.
The comparison uses separately integral primitive products.

### Changing heights and simultaneous powers

Fix the field, $e$, $d$, $Z$ and all the local data before letting $T$ increase.
At every embedding of $K$, the integer rounding bound and the factor $\varpi^T$ give coefficient moduli at most $\exp(O(T))$.
The monic equation bounds the modulus of any root outside the unit circle by the sum of the lower coefficient moduli.
With absolute local degree weights the total finite contribution to each root height is at most $(\log 2)/(er)$, since the valuation argument works at every prolongation.
Thus $h_{\rm abs}=O(T)$, including the finite contribution.
For each $T$ all the logarithm arguments lie in a field of degree at most $[K:\mathbb Q]d!$.
This bound is uniform even though the splitting field can vary.

For $l\mid j$ and a circle assignment the coefficients of the principal logarithms are bounded by $R=jA$.
The coefficient correcting the argument by a multiple of $2\pi$ has magnitude at most $sR+1$.
The resulting form is nonzero by nontorsion.
All arguments differ from zero and one, and Wus02 allows $-1$.
For their field degree $D'$ the relative height is $D'h_{\rm abs}$, giving modified heights $O(T)$ since the principal logarithms are bounded.
Dividing the coefficient vector by its gcd cannot increase its maximum absolute entry, so the modified form height is $O(\log(2R))$.
With at most $s+1$ logarithms and bounded degree this proves (8) since $2|\theta|/\pi\le |1-e^{i\theta}|\le2$ for $|\theta|\le\pi$.
For an occupied exterior position the residual distance after factoring the larger modulus lies between $1-e^{-\mu/2}$ and two.

Divisor inversion gives the leading multiplier $\sum_{l\mid j}\mu_{\rm M}(j/l)l=\varphi(j)$, also at $j=1$.
The prime factor formulas give $j/\varphi(j)\le\tau(j)$ and $\tau(j)\ll j^{1/100}$ by bounding the finitely many small prime factors separately.
Dividing the error in (9) by $A\varphi(j)$ gives $O(T^{s+1}\log(2R)R^{-0.98})$ since $j\le R$.
Above $T^{4(s+3)}$ the supremum tends to zero because $s+1-3.92(s+3)<0$ and the logarithmic factor times $R^{-0.98}$ decreases eventually.
The exterior position receives each coordinate with probability $1/s$ and either sign with probability $1/2$.
The mean leading term is therefore $\nu\varphi(j)\sum_i|a_i|/d$.
Since $\sum_i|a_i|\ge A$ and $d$ is fixed, this gives (2).
The multipliers for $W_j$ and $B_j$ are $d$ and $d-2$ respectively, with zero mean for the removed homogeneous logarithm.
This gives the factor $1-1/s$ for the pair and leaves the margins in (3) since $\nu>\mu/2$ and $M$ tends uniformly to infinity in the large range at $j=1$.

At and below the cutoff the fixed rational center gives distance at least $(2R)^{-C}$ for every circle divisor term.
The argument changes by $O(R\varpi^T)$, so even summing over at most $R$ divisors costs $O(R^2(2R)^C\varpi^T)=o(1)$ uniformly.
The nonzero exterior exponents keep their signs, and both the extracted logarithm and the residual logarithm change by $O(R\varpi^T)$ per term.
All root counts are fixed in this limit.
The center's embedding mean equals the signed mean by equal extension multiplicities.
Writing $\sigma$ for its exterior logarithm, the difference $\sigma/16-\nu/64$ tends to $3\sigma/64>0$.
The remaining margins are at least $\mu/8$ for the first two bounds of (3) and $\mu/32$ for the third.
One sufficiently large $T$ therefore works simultaneously at all powers.

The complete primitive discriminant increment is $dB_j(u,u)+W_j(2u)$, with identical indices excluded.
For $u\ne w$ the corresponding mixed expression is $dB_j(u,w)+W_j(u+w)+W_j(|u-w|)$.
These follow by restoring the inverse and, in the mixed case, identical indices and canceling extracted moduli by inversion.
Positivity, the order one mixed bound and strict increase under proper common multiples follow by divisor summation.

### Source evidence and scope

I found the local source evidence sufficient for these applications.
I accepted the field statements in Milne's 2022 Kea Books edition, the Stacks statements in the records for 15 October 2026, the absolute height convention in Smy08 v2 and the Baker–Wüstholz bound as stated in Wus02, Section 5, pages 5–6.
I checked the hypotheses and deductions using those records without a new inspection of the original works or their proofs.
I used C1038 v3 for the existence and simultaneous estimates of the rational center at its reviewed scope.
I checked the application of each earlier result here and did not repeat the construction of the center or reassign any earlier Claim assessment.

At the specified embedding the total natural logarithmic measure is $\nu$ since the leading coefficient is one and just one root lies outside the unit circle.
Taking $\mu$ small before choosing $d$ permits $\nu$ to tend to zero.
These estimates give no control of the corresponding sizes at other embeddings, rational integrality of the relative products or the cost of obtaining a primitive integer polynomial.
This review makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1038_v4.md#origin) | I checked the change from the rational center and ramified examples to simultaneous relative product conditions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1038_v4.md#statement) | I checked all parameters, the four properties, both orbit conventions, (1) through (3) and the threshold comparison. |
| [Finding](#finding) | [Residue labels](../../claims/Yin_C_G1038_v4.md#labels) | I checked the disjoint groups, multiplicities, prime estimates, total cost and unused positions. |
| [Finding](#finding) | [Trace coefficients](../../claims/Yin_C_G1038_v4.md#prefix) | I checked the triangular equations in characteristic two and the seven representatives with multiplicity. |
| [Finding](#finding) | [Odd orders](../../claims/Yin_C_G1038_v4.md#balance) | I checked the initial choice, both block relations, disjoint differences and the duplicated orders. |
| [Finding](#finding) | [Prime components](../../claims/Yin_C_G1038_v4.md#corrections) | I checked the gcd removals, zero case, successive selections, large prime counts and independent signs. |
| [Finding](#finding) | [The number field](../../claims/Yin_C_G1038_v4.md#field) | I checked both degrees, ramification, real roots and compatible local embeddings at all four primes. |
| [Finding](#finding) | [Free coefficients](../../claims/Yin_C_G1038_v4.md#approximation) | I checked (5), denominators, simultaneous approximation, the full signed group, torsion and all power degrees. |
| [Finding](#finding) | [Local precision](../../claims/Yin_C_G1038_v4.md#valuations) | I checked the counts and estimates (6) and (7) at a common place, including the double root at trace zero. |
| [Finding](#finding) | [Relative products](../../claims/Yin_C_G1038_v4.md#products) | I checked positivity, stabilizers, the homogeneous factors and both complete readings. |
| [Finding](#finding) | [Power estimates](../../claims/Yin_C_G1038_v4.md#transfer) | I checked the varying heights, (8) and (9), both ranges, uniform margins and the complete comparisons. |
| [Finding](#finding) | [Arithmetic scope](../../claims/Yin_C_G1038_v4.md#limits) | I checked the order of choices and the remaining conditions for integer polynomials. |
| [Finding](#finding) | [C1038 v3 statement](../../claims/Yin_C_G1038_v3.md#statement) | I used the rational center with prime three, modulus two, integral prefix and the exact margins in (2) and (3). |
| [Finding](#finding) | [C1038 v3 reductions](../../claims/Yin_C_G1038_v3.md#local) | I checked the triangular coordinates and the four prescribed patterns for both parities. |
| [Finding](#finding) | [C1038 v3 group](../../claims/Yin_C_G1038_v3.md#mesh) | I checked the retained congruences and the cycle and inversion argument over the new base field. |
| [Finding](#finding) | [C1038 v3 means](../../claims/Yin_C_G1038_v3.md#transfer) | I checked the embedding multiplicities and the single and paired normalizations at the center. |
| [Finding](#finding) | [C910 v22 statement](../../claims/Yin_C_G0910_v22.md#statement) | I checked the unrestricted algebraic row of (4) for reciprocal degree twice the trace degree. |
| [Finding](#finding) | [C910 v22 nodes](../../claims/Yin_C_G0910_v22.md#nodes) | I checked reduction of odd roots of unity and the identification of inverse pairs. |
| [Finding](#finding) | [C910 v22 denominator](../../claims/Yin_C_G0910_v22.md#necessity) | I checked the degree obstruction for a scaled trace polynomial at a denominator prime. |
| [Finding](#finding) | [C910 v22 field](../../claims/Yin_C_G0910_v22.md#ramification) | I checked the irreducible lift and the general monic ramification polynomial with constant term minus two. |
| [Finding](#finding) | [C910 v22 lengths](../../claims/Yin_C_G0910_v22.md#prefix) | I checked the reduced order counts for each sign in the unrestricted case. |
| [Finding](#finding) | [C910 v22 readings](../../claims/Yin_C_G0910_v22.md#complete) | I checked the orders for the two binomials and the direction from primitive to complete products. |
| [Finding](#finding) | [C1036 v9 measure](../../claims/Yin_C_G1036_v9.md#statement) | I used the total root formula with natural logarithms, leading coefficient, multiplicities and circle roots. |
| [Finding](#finding) | [C1038 v1 conventions](../../claims/Yin_C_G1038_v1.md#statement) | I checked homogeneous cyclotomic products, ordered pairs and the precise comparisons (1) through (3). |
| [Finding](#finding) | [C1038 v1 inversion](../../claims/Yin_C_G1038_v1.md#inversion) | I checked divisor inversion and restoration of the omitted pairs in (9). |
| [Finding](#finding) | [C910 v18 prime bound](../../claims/Yin_C_G0910_v18.md#small) | I used the dyadic upper bound on the sum of prime logarithms. |
| [Finding](#finding) | [C910 v18 lifting](../../claims/Yin_C_G0910_v18.md#local) | I checked the next digit calculation for the two unit derivatives. |
| [Finding](#finding) | [C910 v18 dyadic roots](../../claims/Yin_C_G0910_v18.md#unbounded) | I checked the binomial valuation calculation for every nontrivial power of two. |
| [Finding](#finding) | [C1036 v7 places](../../claims/Yin_C_G1036_v7.md#places) | I checked the local degree sum, valuation normalization and invariance of the weighted height. |
| [Finding](#finding) | [Mil22 finite fields](../literature/Mil22/readme.md#finite-fields) | I used pages 65–66 for finite field existence, multiplicative generators and Frobenius. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | I used pages 31, 37, 42 and 44–46 for degree, separability, invariance and conjugate orbits. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I applied Tag 00GQ to extend a prime through integral inclusions of integer rings. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tags 09EC, 09ED and 09E8 for residue surjectivity and local degree bounds. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute height with finite weights and the leading coefficient in arXiv v2. |
| [Finding](#finding) | [Wus02 U001](../literature/Wus02/Yin_U001.md#logarithmic-form) | I checked the nonzero complex form, admissible arguments, field degree and both modified heights at statement level. |
| [Finding](#finding) | [R3421](Yin_R_G3421_v1.md#finding) | I compared the selected coverage of the reductions, root pattern and uniform estimates in C1038 v3. |
| [Finding](#finding) | [R3424](Yin_R_G3424_v1.md#finding) | I checked the selected scope for the center with prescribed reduction and all monomial supports. |
| [Finding](#finding) | [R3448](Yin_R_G3448_v1.md#finding) | I compared the selected scope for the ramified lift and unrestricted primitive thresholds. |
| [Finding](#finding) | [R3449](Yin_R_G3449_v1.md#finding) | I checked the selected coverage of odd reduction, local degrees and both complete readings. |
| [Finding](#finding) | [R3404](Yin_R_G3404_v1.md#finding) | I checked the binding to the measure convention of C1036 v9. |
| [Finding](#finding) | [R3405](Yin_R_G3405_v1.md#finding) | I compared the contribution of the unique exterior root in the monic normalization. |
| [Finding](#finding) | [R3418](Yin_R_G3418_v1.md#finding) | I checked the binding to the primitive increments of C1038 v1. |
| [Finding](#finding) | [R3419](Yin_R_G3419_v1.md#finding) | I compared the ordered pair corrections and the exclusion of identical indices. |
| [Finding](#finding) | [R3422](Yin_R_G3422_v1.md#finding) | I checked the bindings to the prime, lifting and dyadic arguments in C910 v18. |
| [Finding](#finding) | [R3427](Yin_R_G3427_v1.md#finding) | I compared the prime sum, unit derivative and dyadic binomial calculations. |
| [Finding](#finding) | [R3408](Yin_R_G3408_v1.md#finding) | I checked the binding to changes of field in C1036 v7. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I compared the finite and infinite weights under field extension. |
