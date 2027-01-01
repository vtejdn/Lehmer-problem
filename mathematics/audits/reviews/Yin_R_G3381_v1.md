---
author: Yin
---

# Independent review of the factor bound for signed cyclic products in C1030 v5

## Finding

I found no mathematical gap in (1) or its proof for the stated family.
For each fixed $B_0$ the lower bound is uniform over all the indicated monic noncyclotomic irreducible factors, including factors with no real root.
The proof permits an empty tail, arbitrary signs in the tail, arbitrarily many repetitions and all integer relations among the exponents.
The bound may depend on $B_0$.
There is no reduction here from general integer polynomials of small positive measure to this family.
This review makes no Claim assessment or Task decision.

I reviewed the entire working [C1030 v5](../../claims/Yin_C_G1030_v5.md#statement) for Sheng Yin at 2027-01-01T16:52 UTC under author key `Yin`.
The SHA-256 of the complete file was `9A38716D45767C2F4DFA212D28EC51FFA5349F36178E580F59B6FEB3C65E43A2`.
I was the delegated agent in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the objective and the requested checks without proposer dialogue or defenses.
I formed my first findings from the candidate and the mathematical passages of its cited inputs with assessment histories withheld.
I then compared the relevant decisions, findings and source evidence with the uses in this argument.
I treated mentions of earlier reviews inside the mathematical bodies as pointers only.

### Normalization and the first degree estimates

Den09 gives Haar probability and the natural logarithm.
After removing the monomial at zero, Hay59 (1.2) adds the interior corrections $\log(1/|z_i|)$ to the logarithm of the absolute constant term.
Boundary singularities are integrable and have zero correction.
This gives the total root sum with multiplicities and $\log|c|$ for the leading coefficient.

The matrix entry in row $u_{j-1}$ and column $u_j$ is $(-1)^{u_{j-1}u_j}t_j^{u_j}$.
The trace closes the word for any length $h+m$.
Positivity of the exponents makes each extreme word unique.
Complementation multiplies every coefficient contribution by the leading sign $(-1)^{h+m}\prod_j\epsilon_j$ at the reflected exponent, even after collisions.
Thus the roots of $P$ are units and inversion preserves their multiset.
The coefficients of $Q$ are rational algebraic integers by monicity and the integrality of its roots.
A torsion root would force the irreducible $Q$ to be cyclotomic.
For $0<|X|<6^{-1/h}$ the slope map has modulus bounded by $(1+2|t_j|)/(1-2|t_j|)<2$ on the closed disk of radius two.
Trace zero would make the square of the invertible product scalar, contradicting strict inclusion.
Inversion gives the other side of the annulus for all roots of $P$.

I checked C855 v2 A at the actual degree, with both complex embeddings counted at each complex place.
In the norm descent the square sum is multiplied by $e/f$ because the $e$ extensions have equal moduli and each norm conjugate occurs $f$ times.
The degree is multiplied by $1/(ef)$, so the raw square decreases by the factor $1/f^2$ or stays fixed.
The norm remains a nontorsion unit and the degree strictly drops.
At a reciprocal endpoint of degree $d'$ the modulo-four congruence gives the integral germ $\sqrt{P_2P_4}$, whose simple branch points follow from full power degrees and positive height.
The nonzero integer determinants give (SC9), which together with (SC14) at $t=1/d'$ implies $d'E_2\ge1/20$.
Pairing the logarithms doubles the square sum of positive parts.
At a nonreciprocal endpoint the accepted Smyth bound gives a raw norm at least $2\log\theta_0>1/\sqrt{10}$.
Consequently power coincidences are allowed at the initial use.
For $Q$, writing $u_\alpha=\log|\alpha|$, the product formula gives $\sum|u_\alpha|=2\mu$.
It follows that
$$
  1/10\le d\sum u_\alpha^2\le 2d\mu\log(6)/h.
$$
This forces $\mu>0$ and $d/h\to\infty$ on a hypothetical shrinking sequence.

### Tail residues and multiplicities

Reduction gives the product of the binomials even with repeated factors.
If all the valuations in (3) were below $1/2$, changing signs would preserve them since the change costs a multiple of two.
A nonempty set of $r$ edges removes at most $2r$ such factors and contributes valuation $r$, leaving the empty term uniquely minimal.
This proves (3).
At a matching odd exponent the difference quotient at the odd lift is a unit.
Thus a progression witness gives $x_\alpha\ge1/2$ and works at every multiple of the order.
This covers even tail exponents and also classes defined by an allowed but unused exponent.

C147 v6 (1) with $M=1$, $a=n\le6h$ and $K\ge2$ gives the stated $8Kh\mu/d$ term after division by $d$.
The determinant weight is at least $K^2/8$ and every embedding of the powered field occurs with its full multiplicity.
Since $h\mu/d\to0$, taking the upper limit first and then $K\to\infty$ gives $\log R_n=o(d)$ uniformly.
Each tail root contributes at least $1/2$ to some $\nu(R_{b_i})\le\log R_{b_i}/\log2$.
There are at most $B_0$ such norms.
Outside these classes the multiplicities of $\bar Q$ are bounded by those of the progression product, whose degree is $\sum_{j=1}^h(4h+2j-1)=5h^2$.
Thus $d\le5h^2+o(d)$, so $h\to\infty$ and $\log d=O(\log h)$ independently of $m$.

For a minimum in a tail class assigned to $b_i=2^e b_i'$ with odd $b_i'$, a valuation below $2^{-e-1}$ would stay unchanged under the odd power and double at each squaring, ending below $1/2$.
There are at most $b_i'$ distinct possible residues, giving cost at most $2b_i$ in (4).
All tail sums are empty when the alphabet is empty.

A common root of $Q(X)$ and $Q(X^2)$ would be conjugate to its square and iterating the conjugacy would make it torsion.
The product is squarefree of degree $3d$ and measure $2\mu$ since the two square roots share the original positive logarithm between them.
Smy08 (33) and divisibility of the polynomial discriminant by the resultant squared give
$$
 \nu(\operatorname{Res}(Q(X),Q(X^2)))\log2
 \le (3d/2)\log(3d)+2(3d-1)\mu.
$$
Tag 09ED applies over $\mathbb Z_{(2)}$ in a finite Galois extension containing all roots and lifts, with separable finite residue extension even at a ramified prime.
The lift of squaring preserves the valuation and sends each odd lift to its square.
In $\prod_{\alpha,\gamma}(\alpha^2-\gamma)$ the pairs $(\alpha,\tau\alpha)$ give at least $\sum x_\alpha$.
Separately, the $m_\xi m_{\xi^2}=m_\xi^2$ pairs for each nontail $\xi$ contribute at least $1/2$ each.
Adding the two bounds costs at most twice the same resultant valuation, as required in (5).

### Weights, the refined degree bound and powers

For nontail residues each matching progression position contributes one copy since its exponent is odd.
Spacing by $q$ and the endpoint cutoffs keep the symmetric blocks disjoint.
The identity $T(a)T(1)T(b)=2T(ab)$ collapses each block at the lift to $2^{w_j}T(1)$.
At truncation level $t$ each block contributes at least $\min(t,w_j)$ to the minimum coefficient valuation of the trace after translation and scaling.
For a product of scalar polynomials these minima add since normalizing each factor by a coefficient of least valuation gives nonzero reductions in a domain.
In the linear factorization it counts truncated distances with multiplicities, including an omitted root equal to the lift.
At the $m_\xi$-th weight each omitted root costs at most the cutoff and each omitted weight contributes exactly that much.
The zero cutoff is automatic.
At the minimum weight every root must reach that weight since the sum attains the largest possible truncated value.
These two deductions justify the different uses of the truncation.

By (5) distances above $H$ cost $O(d/\log(3h))$ roots.
Small orders give at most $O(h^{2/3})$ distinct residues and hence $O(h^{1/3}\sqrt{d\log(3h)})=o(d)$ nontail roots by Cauchy–Schwarz.
For larger orders $H+1<q/20$ eventually.
Two matches near one end violate the spacing, and opposite ends would require $q$ to divide $6k+4j-5$ strictly between zero and $q$.
Every other weight is at least $q/25$ eventually, so a repeated class costs at least $m_\xi q/50$.
Hence only $O(d\log(3h)/h^{1/3})$ roots lie in repeated nontail classes of large order.
The first positions discard at most $12h$ further simple classes.
Thus $\mathcal R$ has $d-o(d)$ distinct members.
A collision under a power of two would give every conjugate a distinct partner by transitivity.
The quotient would reduce to one and exclude every simple class, so all these powers retain degree.

At scale $r$, thickening the two intervals in (6) by $0,\ldots,r-1$ and adjoining the initial interval gives $j=O(r)$ and $\max\mathcal A\le7h$ eventually.
Each selected root has $\nu(1-\alpha^n)\ge k-1\ge r$, giving one factor $r$, and the distinct pairs $(a,a+n)$ for $0\le a<r$ give the other.
Over all embeddings the unit monomials cancel in absolute value, and each remaining absolute norm is a positive integer.
The row bound costs $(dj/2)\log j+(j-1)\mu\sum a$, giving (7) since $\sum a\le7hj$.
For a fixed large dyadic cutoff the summable first terms above it cost at most $d/4$, while the lower ranges cost $O(h)$.
The remaining cost is $O(h\mu\log(2H))$.
Absorbing the discarded $o(d)$ gives (8) and the large-order repeated count becomes $o(h)$.
For any $O(\log D)$ ranges, the weights below twice $\sqrt D$ give $O(h\sqrt D)$ members by position count.
The other ranges cost $O(d\log(2D)/\sqrt D+h\mu\log D)$.
Both bounds are $o(d)$ uniformly in the choice of ranges.

### The two determinant estimates and the required endpoint count

The statement of v3 (C) assumes full power-degree preservation for its specified real root.
I checked the underlying argument with only the fourth and eighth powers of the present roots.
Their simple orbits are disjoint because intersection would identify them and their maximal moduli differ by positivity of $\mu$.
Hence $A_8/A_4$ has a simple zero and $f$ is nonrational.
The even and odd parts give the squaring operation $B^2-XC^2$, which fixes the input modulo two and gains one digit on congruent inputs by factoring differences of squares.
Thus $A_8-A_4$ is divisible by eight and $Y+Y^2=(A_8/A_4-1)/4$ determines the integral branch $f=1+2Y$ recursively.

The powered blocks at $\eta$ have the same degree $m_\eta$ and reduction $(1-\eta X)^{m_\eta}$.
If any block difference had minimum coefficient valuation below three, dividing the product difference by a coefficient of least such valuation and reducing would retain only the linear terms.
Reducing modulo the full power for $\eta$ then forces its normalized difference to be divisible by that power, since the other blocks are coprime to it.
The degree bound and zero constant force zero reduction, contradicting minimality.
This verifies block congruence without any simplicity assumption on $\bar Q$.

In the coordinate $X/(1-\zeta_\eta X)$ the ratio minus one has valuation at least $\max(3,j\delta_\eta)$ at each positive order $j$.
The binomial coefficient at order $l$ loses at most $2l$ in valuation, and $\max(3,x)-2\ge x/3$ pays for each positive-order factor.
Truncation before $\lceil3t/\delta_\eta\rceil$ suffices modulo $2^t$ and bounds both degrees after clearing denominators.
The two inverse power maps permute the classes, yielding total degree at most $6tS$ for both numerator and denominator.

Let $b$ be the larger of the two polynomial degrees of the approximant.
For $j\ge b$ the shifted index $i+j+1>b$ gives a column recurrence of length at most $b$, and a constant approximant gives a zero shifted matrix.
After integral diagonalization of the exact matrix the approximant stays congruent over the extension ring.
Dividing rows on the minor with diagonal valuations below $t$ leaves the identity in the residue field, so there are at most $6tS$ such entries.
Summing $(N-6tS)_+$ over positive integers $t$ gives $N^2/(12S)+O(N)$ for fixed input.
For nonvanishing the monic orthogonal polynomial of degree $n$ has a first nonzero moment at some $j\ge n$ since a recurrence at all indices would imply rationality.
The extended basis through degree $j$ has zero mixed terms and a last block with nonzero constant antidiagonal and zeros before it.
Starting with $\Delta_0=1$ gives arbitrarily large nonzero shifted determinants.

The unit disk and all exterior fourth and eighth powers joined radially contain every branch endpoint.
The exterior becomes contractible after inversion.
For one slit the Joukowski interval has length $2+e^v+e^{-v}$, giving capacity $\cosh^2(v/2)$.
On the common exterior the sum of the disk Green function differences dominates the difference for the union by boundary comparison, with infinity removable.
A boundary point lies on a disk or a segment giving regularity, including at a tip or a repeated direction.
The coefficient integral with $z^j$ extracts $f_{j+1}$, and the two Vandermonde expansions give $N!$ copies of the same determinant.
At fixed contour the squared Vandermonde has transfinite diameter exponent $N(N-1)$ and the other factors have logarithm $o(N^2)$.
Taking $N\to\infty$ before shrinking the exterior-map radius to one gives the capacity bound for that fixed $Q$.
The inequality $2\log\cosh(v/2)\le v^2/4$ bounds the cost by $(4^2+8^2)\sum (u_\alpha)_+^2/4\le20\mu\log(6)/h$ without reciprocal pairing of $Q$.
On the nonzero integer subsequence this dominates $\log(2)/(12S)$, proving (9).

In $S$, the classes with $\rho_\xi>D$ cost at most $d/D\le h$ and (4) pays for all tail classes.
Every remaining term is at most two.
The small orders, first endpoints and repeated large orders together cost $O(h)$.
For the remaining classes the minimum weight is at most $D$, so the unique index lies between two and $D+1$.
This proves $S\le O(h)+2M$ and hence $M/h\to\infty$.

### Nonvanishing with dependent exponents

Dividing by the common power of two preserves a hypothetical vanishing and gives a nonzero reduction.
Monic division by $Q$ then forces vanishing throughout $\mathcal R$.
Choosing one representation per occupied integer exponent makes a difference in (12) nonzero even in the presence of exact relations.
Its size is $O(hL)$ and $n$ is comparable with $h$, so $|\lambda|=O(L)$ with denominator at most $6T_0^l$.

In dimension $a=l+2$ each further vector has an integer relation with a basis of the selected span involving at most $a+1$ vectors and coefficients $O(L^a)$ by minors.
The corresponding combination of $A\lambda$ has absolute value $O(L^{a+1}H/h)$.
Multiplying by the product of the denominators gives an integer of size $O(L^{a+1}H(6T_0^l)^{a+1}/h)=o(1)$ by (8).
This is uniform for $l\le B_0$ and forces exact consistency even for duplicate vectors or different choices of $A$.
The two forms in (13) take values $\lambda c$ and $A\lambda$, both nonzero.

In a minimal dependence among greedily selected vectors the largest absolute image has a nonzero integer multiplier.
The other at most $a$ images, each smaller by a factor exceeding $B$, cannot offset it with multipliers bounded by $(aL)^a$.
Thus each form needs at most $a$ intervals and their quotients at most $2a^2$ intervals of ratio at most $B^2$ including the two prefactors.
Since $2(k-1)\le|c|\le3(k-1)$ for $k\ge2$, the exceptional weights occupy $O(\log D)$ dyadic ranges and cost $o(d)$.

On an ordinary order the simultaneous approximation gives $r=At\le6T_0^l$, including $t=1$ for $l=0$.
The compressed exponents are congruent to $re$ modulo $n$ and distinct by nonexceptionality.
Every coset parametrization therefore gives a nonzero Laurent polynomial of width $O(L(T_0^l H+h/T_0))$.
The $g$ cosets and the $g$ preimages of each zero cancel exactly in counting, for every value of $g=\gcd(r,n)$.
All orders dividing $n$ are covered since $\Omega_n$ contains all their roots.
The sum is $O(LH^{4l+2}+Lh/H^3)=o(h)$, uniformly in the chosen polynomial.
Together with the exceptional count this contradicts vanishing on $d-o(d)$ distinct residues.

### Local precision across a cyclic endpoint

For a selected simple class the minimum weight is $k-1$, giving $x_\alpha\ge1$ and $\nu(\alpha^n-1)=x_\alpha$ by oddness.
This proves the first formula when $x_\alpha\ge s$.
Eventually $2s+1<h$ and $4(s+D+1)<q/20$.
A cyclic neighborhood meeting the other end still meets the progression only within $s+D+1$ positions of an end.
No tail argument reduces to one and each further match has a disjoint radius-$s$ progression block in the complement.
These statements also cover $m=0$.

For $0<\nu(\Delta)<s$ the constant matrix of such a block divided by $\Delta$ has positive valuation and so do all terms of degree at least two after evaluation and division.
Modulo the maximal ideal only the linear coefficient remains.
The reduced matrices have equal rows, so their row sums multiply as polynomials in $Z$.
Only the central row sum vanishes at zero and its derivative is one.
Thus the divided block is integral with equal rows and nonzero row sum in reduction.
After all divisions the last ordinary matrix still has first entry one and all preceding row sums are units, giving $B_{11}$ a unit.
No precision is lost in the exact trace identity.

Both reference vectors have unit first component.
Factoring $R_0$ from each column comparison and $L_0$ from each row comparison gives determinants divisible by $2^s$ because the remaining vectors are integral.
Substitution in the trace and division by $B_{11}$ give $1+r+Vw(1-r)\equiv0$ modulo $2^s$.
Right multiplication takes the ordinary row ratio to $t(1-r')/(1+r')$, giving (14) after the change of ratio.
The column product acts from right to left, so both transformed ratios start at one and use the farthest neighbor first.
At every step the denominator reduces to $1+\bar t\ne0$ and the new ratio is one modulo two.
This also gives $1+r$ a unit and verifies the sign $V\equiv-1/(uw)$.

### Digit substitutions and the coefficient space

At $Y=2$ the deformation recovers (14) and $1-Y=-1$.
Each tail factor $1-X^{2b_i}$ supplies either sign of the required divisor and is a unit at every selected root for the position.
The progression neighbors have at most $2s$ exponents of the form $4h+O(s)$ or $6h+O(s)$.
Thus $\Lambda$, $\Lambda/(1+t)$ and $t\Lambda/(1+t)$ have nonnegative actual powers and coordinate bounds $O(s^2),O(s),O(1)$.
A product adds these bounds and padding with $\Lambda$ allows addition at the larger bound.

At order $i>0$ a product of $k$ positive-order terms uses at most $2i-k$ powers of $\Lambda$.
This also proves closure under formal inversion at constant one and arbitrary nonnegative powers without dependence on the power.
In a transformation the terms of order $i-1$ from $(z-1)^k$ cost $2(i-1)-k$ and the other factors cost $k+1$, giving $2i-1$ even at $i=1$.
Padding once gives (16) with uniform constants through arbitrarily many repetitions.
All inversions have unit constant after evaluation, so evaluation at two modulo $2^s$ uses only the first $s$ coefficients.
This proves (17) for every exponent quotient, including zero.

For (19) reducing $b$ modulo $A$ changes the required constant coordinate by $O(Ds^2)=O(I)$.
The $s+1$ lifts per residue are distinct both within and across residue classes.
Their coordinates fit a box with sizes $O(I),O(s),O(s)$ in the three groups.
A bounded number of translates of the original box covers this box since $l\le B_0$.
Each translated image has cardinality $J$ even when the map is many-to-one.
This gives $O(J/s)$ possible residues.

For $1\le i\le t<s$, applying $\mathcal T_i$ to a term at time $t-i$ keeps its old residue before adding the support of $P_{i,v}$, whatever the new quotient $v$.
The extra costs are at most $Cs^2i,Csi,Ci$.
The $\Lambda^2$ term has the cost of one step and halving changes no nonzero exponent.
This proves the bounds $I+Cs^2t,s+Cst,s+Ct$ on representatives for all $t<s$.
The entire resulting residue box is fixed independently of the input coefficients.
Thus each parity map has at most $O(J/s)$ binary coordinates on its surviving subgroup, where division by two is additive.

With $\lambda=\Lambda(\alpha)$, at total index $1\le j<s$ in the sum of (20) the recurrence contributes $R_j+F_j-\lambda^2R_{j-1}/2$ evaluated at $\alpha$.
After weighting by $2^j/\lambda^{2j}$ the $F_j$ cancel and the last term cancels the preceding weighted remainder.
The final even remainder yields (22).
Both systems at every selected position act on the same initial $\mathbb Z^J$.
Multiplication of the $s$ successive index bounds and the injection into the product of the quotients for all systems give index at most $2^{O(DJ)}$.

### One integral norm

For a sufficiently large constant depending only on $B_0$ the coefficient box contains strictly more vectors than cosets.
Its difference polynomial is nonzero because the coordinates are actual distinct exponents.
We have $\log J=O(\log D)$, $\log\|F_0\|_1=O(D)$ and $\deg F_0\le I+(1+3l)hs=O(hs)$.
The support lies in (11) since $I=D^{12}\le D^{20}$ and $s=D^3$.
The nonvanishing test leaves the original coefficients available for (22).
Each of the $M$ distinct selected roots supplies at least $s$ to the valuation of the same nonzero integral norm, and every other term is integral.
The archimedean cost over all $d$ embeddings is $d\log\|F_0\|_1+\mu\deg F_0$.
It follows that $M/h\ll D^2/s+\mu=1/D+\mu\to0$, contradicting (10).

### Source evidence and limits

I found no unresolved source issue affecting this proof.
The mathematical texts of C1030 v2 and v3 before their assessment histories, with one final LF, match the respective candidate digests in R3342 and R3343, and in R3355 and R3358.
Their decisions and findings cover the original settings.
I checked the transfers above directly, including the repeated-residue and extension-field arguments in v3.
I relied on no identification of the C858 v4 bytes with the input of R1497.
The two v4 passages of C1030 explain the origin of the method.

I used the local source units and the edition checks in R1086, R1255, R3355 and R3358 at their recorded scopes.
In particular I accept the classical capacity identities at the scope of Dim19 v1, Sections 3–4, and the nonreciprocal threshold at the scope of Smy08 v2, (15).
The congruence gain beyond Dim19 Lemma 2.1, the shifted recurrence corresponding to BNZ22 v3 Corollary 2.3 and the contour determinant expansion are checked in the local arguments.
I did not newly inspect the external originals, re-audit the ancestor proofs of Tag 09ED or perform formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1030 v5 context](../../claims/Yin_C_G1030_v5.md#origin) | I checked the change from one constant tail to arbitrary exponent relations. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1030_v5.md#statement) | I checked all parameters, the factor quantifier and the total logarithmic measure. |
| [Finding](#finding) | [Annulus and degree](../../claims/Yin_C_G1030_v5.md#degree) | I checked the signed word, inversion and (2) at the original degree. |
| [Finding](#finding) | [Tail classes](../../claims/Yin_C_G1030_v5.md#tail) | I checked (3), the first upper degree estimate and (4) including even exponents. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1030_v5.md#weights) | I checked (5), truncation, separation, the simple classes and dyadic power degrees. |
| [Finding](#finding) | [Weight ranges](../../claims/Yin_C_G1030_v5.md#ranges) | I checked (7), (8) and the uniform bound for selected dyadic ranges. |
| [Finding](#finding) | [Endpoint count](../../claims/Yin_C_G1030_v5.md#necessary) | I checked both determinant estimates in (9) and the passage to (10). |
| [Finding](#finding) | [Exceptional orders](../../claims/Yin_C_G1030_v5.md#separation) | I checked consistency in (12), the linear forms in (13) and the interval count. |
| [Finding](#finding) | [Other orders](../../claims/Yin_C_G1030_v5.md#ordinary) | I checked the simultaneous approximation, coset count and uniform nonvanishing for (11). |
| [Finding](#finding) | [Local formula](../../claims/Yin_C_G1030_v5.md#local) | I checked cyclic crossings, block division, the unit pivot and both formulas through (15). |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G1030_v5.md#digits) | I checked the support and precision in (16) and (17) for all powers. |
| [Finding](#finding) | [Residue count](../../claims/Yin_C_G1030_v5.md#support) | I checked the lift and covering argument for (18) and (19) with collisions. |
| [Finding](#finding) | [Successive conditions](../../claims/Yin_C_G1030_v5.md#carry) | I checked (20) through (22), all intermediate supports and the common subgroup index. |
| [Finding](#finding) | [Final norm](../../claims/Yin_C_G1030_v5.md#conclusion) | I checked the coefficient box, the nonzero norm and the uniform contradiction. |
| [Finding](#finding) | [C1030 v4 residue test](../../claims/Yin_C_G1030_v4.md#nonvanishing) | I checked the single-exponent precedent as context only. |
| [Finding](#finding) | [C1030 v4 norm](../../claims/Yin_C_G1030_v4.md#norm) | I checked the earlier use of one norm as context only. |
| [Finding](#finding) | [C1030 v2 statement](../../claims/Yin_C_G1030_v2.md#statement) | I compared the earlier length and signs with the hypotheses of v5. |
| [Finding](#finding) | [C1030 v2 annulus](../../claims/Yin_C_G1030_v2.md#roots) | I checked the slope disk and the changes to the complement sign. |
| [Finding](#finding) | [C1030 v2 edge expansion](../../claims/Yin_C_G1030_v2.md#alphabet) | I checked the incident vertex estimate for both signs. |
| [Finding](#finding) | [C1030 v2 truncation](../../claims/Yin_C_G1030_v2.md#truncation) | I checked the deduction for any retained submultiset of roots. |
| [Finding](#finding) | [C1030 v2 determinant](../../claims/Yin_C_G1030_v2.md#scale) | I checked both multiplicity factors and the row cost at one scale. |
| [Finding](#finding) | [C1030 v2 decision](../../claims/Yin_C_G1030_v2.md#decision-assigned-multiplicities-and-tail-restrictions) | I checked the selected arguments and their original scope. |
| [Finding](#finding) | [C1030 v3 statement](../../claims/Yin_C_G1030_v3.md#statement) | I checked the power hypothesis and the original choice of factor in (C). |
| [Finding](#finding) | [C1030 v3 resultant](../../claims/Yin_C_G1030_v3.md#budget) | I checked the separate Frobenius and multiplicity counts. |
| [Finding](#finding) | [C1030 v3 radical](../../claims/Yin_C_G1030_v3.md#radical) | I checked integrality, nonrationality and the two required power degrees. |
| [Finding](#finding) | [C1030 v3 blocks](../../claims/Yin_C_G1030_v3.md#blocks) | I checked congruence with multiplicity and both degree bounds at precision $t$. |
| [Finding](#finding) | [C1030 v3 determinants](../../claims/Yin_C_G1030_v3.md#hankel) | I checked the extension-field minor, the sum over levels and nonzero indices. |
| [Finding](#finding) | [C1030 v3 contour](../../claims/Yin_C_G1030_v3.md#complex) | I checked the powered endpoints, the shift, the limits and the constant 20. |
| [Finding](#finding) | [C1030 v3 decision](../../claims/Yin_C_G1030_v3.md#decision-constant-tail-and-reciprocal-valuations) | I checked the adopted scope and the qualification concerning the earlier rank input. |
| [Finding](#finding) | [C855 v2 A](../../claims/Yin_C_G0855_v2.md#statement) | I checked the universal raw bound for nontorsion units. |
| [Finding](#finding) | [C855 v2 descent](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked (SC17) through (SC20) with the actual degrees. |
| [Finding](#finding) | [C855 v2 geometry](../../claims/Yin_C_G0855_v2.md#argument) | I checked (SC1) through (SC7) and the reciprocal endpoint calculation. |
| [Finding](#finding) | [C855 v2 sources](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | I checked the capacity conventions and the limits of the arithmetic inputs. |
| [Finding](#finding) | [C855 v2 decision](../../claims/Yin_C_G0855_v2.md#decision-whole-independent-review-2026-11-04) | I checked adoption of part A and the analytic comparison. |
| [Finding](#finding) | [C147 v6 norm](../../claims/Yin_C_G0147_v6.md#harmonic) | I checked (1) at the first cyclotomic index for every power up to $6h$. |
| [Finding](#finding) | [C147 v6 decision](../../claims/Yin_C_G0147_v6.md#decision-harmonic-cyclotomic-bound) | I checked the accepted original-degree scope. |
| [Finding](#finding) | [C904 v47 coefficient box](../../claims/Yin_C_G0904_v47.md#auxiliary) | I checked only the collision principle on distinct integer exponent coordinates. |
| [Finding](#finding) | [C904 v47 decision](../../claims/Yin_C_G0904_v47.md#decision-positive-rank-sparse-modular-relation) | I checked the scope of the earlier auxiliary argument. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and logarithm convention in v1, Section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction after removing zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the circle boundary terms. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked (33) for the degree $3d$ polynomial and the squared resultant. |
| [Finding](#finding) | [The26b U001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked Tag 09ED for a decomposition group above two with possible ramification. |
| [Finding](#finding) | [C231 v1 norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked preservation of units and nontorsion in the descent used by C855. |
| [Finding](#finding) | [C860 v2 congruence](../../claims/Yin_C_G0860_v2.md#statement) | I checked the modulo-four input at the reciprocal endpoint of C855. |
| [Finding](#finding) | [C858 v1 comparison](../../claims/Yin_C_G0858_v1.md#all-place-hankel-budget) | I checked the shifted rank convention and elementary divisor argument used in C855. |
| [Finding](#finding) | [Smy08 U002](../literature/Smy08/Yin_U002.md#smy08-reciprocal-number) | I checked the nonreciprocal unit threshold at the statement scope of (15). |
| [Finding](#finding) | [FM13 U001](../literature/FM13/Yin_U001.md#place-space-and-height-normalization) | I checked the 2013 place weights for the raw square norm. |
| [Finding](#finding) | [BR10 U002](../literature/BR10/Yin_U002.md#formal-hankel-rank) | I checked the one-letter Hankel convention for the shifted series. |
| [Finding](#finding) | [Hun74 U005](../literature/Hun74/Yin_U005.md#torsion-and-invariants) | I checked the invariant factor convention used in v3. |
| [Finding](#finding) | [For19 edition](../literature/For19/readme.md#edition) | I checked the attribution of the integrated determinant to (1.7). |
| [Finding](#finding) | [R1255](Yin_R_G1255_v1.md#finding) | I checked the original-field embedding multiplicities and the determinant weight. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the unit bound, the capacity identities and the recorded Dim19 and BNZ22 interfaces. |
| [Finding](#finding) | [R3342](Yin_R_G3342_v1.md#finding) | I checked the inspected v2 truncation, differences and tail estimates. |
| [Finding](#finding) | [R3343](Yin_R_G3343_v1.md#finding) | I checked the v2 input identity and the scope of its unit bound. |
| [Finding](#finding) | [R3355](Yin_R_G3355_v1.md#finding) | I checked the v3 block, rank and contour coverage and its source limits. |
| [Finding](#finding) | [R3358](Yin_R_G3358_v1.md#finding) | I checked the v3 power hypothesis, repeated blocks, determinant comparison and original edition checks. |
| [Finding](#finding) | [R562 v1671](Yin_R_G0562_v1671.md#finding) | I checked the earlier coefficient box and strict count of vectors against cosets. |
