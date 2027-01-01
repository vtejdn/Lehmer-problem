---
author: Yin
---

# Independent review of phase moments at moving poles

## Finding

At 2027-01-01T14:07 UTC I found **no mathematical gap** in (2), the exclusion of (3), or the stated limits of [C1028 v16](../../claims/Yin_C_G1028_v16.md#statement).
I checked the entire working candidate at SHA-256 `BED6CF6F35646CE5DA622993DDBD2C76DD0520092CEE0114C2120470883C70B4`.
Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing or repairing the proof.
I received the fixed input, the review questions, the objective and the main agent's startup facts.
I formed my first findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
I then compared the applicable input decisions, source evidence and review findings at the uses identified below.
I received no proposer discussion or defense.
This review concerns an intermediate implication for (1) and gives no Task verdict.

### Records, moments and height

The measure includes the logarithm of the absolute leading coefficient, and each zero contributes with its multiplicity.
At the ceiling $\log 2$ the coefficient bound $2\binom ji$ in degree $j$ gives attainment and forces $d\to\infty$ when the positive minima tend to zero.
Below this ceiling strict decrease rules out a zero root and a factorization into positive degrees, since some factor would have positive measure at most $\mu$.
The nonzero constant coefficient has absolute value at most $e^\mu<2$, so the roots are units.
Irreducibility and $\mu>0$ exclude torsion.
For $K_1=\mathbb Q(\alpha)$ and $K_2=\mathbb Q(\alpha^b)$ with $b\ge1$, the extensions of any embedding of $K_2$ give one modulus for $\alpha$.
Taking the product in each fiber therefore gives $\mu=[K_2:\mathbb Q(\gamma)]m(P_\gamma)$ for $\gamma=N_{K_1/K_2}\alpha$.
A proper subfield would supply a lower degree competitor even in the equality case.
Thus all positive powers distinguish the $d$ conjugates, each of height $\mu/d$, and their total height is $\mu$.

The recurrence on $x^{-1}$ has leading coefficient one and constant term $(-1)^n\prod x^{-1}$, a unit.
It propagates the given block to all integer indices in the full ideal $M\mathcal O_K$.
The first $n$ Taylor coefficients of positive degree already suffice for integrality of $F$, since $f(0)=0$ and $\deg F\le n$.
The coefficient of $t^{-1}$ at $X=x(1+t)$ is $w_x/M$, so $F$ is nonzero and the indicated poles are simple.
Monicity of $G$ gives joint finite maximum one.
Factoring $G$ out of the circle maximum gives exactly $W$ plus the mean integral of $\log^+|f|$.

At each embedding the exterior kernel contributes a constant and the negative of $1/(1-z/x)$.
The other kernel is $1/(1-x\bar z)$.
Splitting real and imaginary parts by sign gives at most eight positive sums, each of mass at most $n/M$, since every conjugate of a phase has modulus one.
For each such sum $\mathcal K$, nonnegative real part gives $\max(1,|\mathcal K|)\le |1+\mathcal K|$.
Centered Jensen on numerator and denominator gives mean logarithm $\log(1+\mathcal K(0))$ for the right side, including integrable boundary poles.
Conjugating the circle parameter preserves probability arclength.
The constant costs at most one further $\log(1+n/M)$, and the triangle inequality costs $\log 9$.
This proves (4) uniformly.

### One set of shifts and one exponent vector

The common analytic denominator at each embedding majorizes both polynomial moduli by Poisson extension, including the radial limit for circle zeros.
Orthogonality on increasing radii gives an averaged coefficient mass of total at most two.
I checked the shift estimate for this one mass.
The parity decomposition of the Gaussian product gives the translate inequality by Cauchy–Schwarz.
Perpendicular displacements respect the geometric mean inequality by the parallelogram identity, and summing over cosets gives inclusion monotonicity even for different ranks.
The orthogonal sum and difference map on two copies gives $A_{\sqrt{2}s}^2\ge A_s$ for the overlap in C147 v310.
Eight iterations give the exponent $256$ for a width ratio of $16$.

Each new generator spends more than $\tau$ of the mass.
With $d_0=\lceil 2/\tau\rceil$ stages, the weights $2^{-|i-j|}$ sum to at most three over $j$, giving a common stage with weighted mass at most $6/d_0$.
There the earlier batches cost $O(\tau)$ by the integrated translate difference bounded by $\sqrt{1-A_j^2}$.
For later batches, closeness at the stage preceding the later removal forces the two indices to differ by at most one.
The close pairs contribute at most $4\tau v$ to the square of the remaining translated mass $v$, including the residual batch.
The other pairs have integrated contribution bounded by a constant times $\tau^2\sum_{a\ge1}4^a(15/16)^{256^{a-1}}$ by the overlap estimate and the same weighted mass bound.
All sums here are nonnegative.
On $v>4\tau$ the contribution of the other pairs dominates $v(v-4\tau)\ge4\tau(v-4\tau)$, giving the integrated $O(\tau)$ bound.
Truncation at radius $\lceil10d_0s_j\rceil$ loses at most $\tau/4$ of the squared mass and adds at most twice that loss to the integrated cost.
Averaging by the retained cardinality and allowing $8\tau|S|$ below the cutoff proves the estimate for every set of at most $2|S|$ indices.

Write $s=|S|$ and take $\tau=c e^{-4H}$.
Retaining the first rank increases before analytic division scales a rank $p$ minor by $e^{-pL_\sigma}$ after embedding, since every earlier row is spanned by earlier retained rows.
The finite determinant bound and product formula give mean log modulus at least $-pH$ for a nonzero transformed minor.
At full rank $2s$, choose $s$ retained indices outside $S$.
Their mean squared norms sum to at most $C\tau s$, and each remaining mean is at most two.
The row bound and concavity give at most $-2sH+(s/2)\log(2Cc)$, a contradiction with one absolute choice $2Cc<1$.
At smaller rank the signed minors of a column basis and one extra column give a relation involving both rows, since the shifts of either polynomial alone are independent.
The divided column norms are at most one, giving projective coefficient height at most $pH\le2sH$.
This argument permits common factors and arbitrary field degree.

The bounds for $k,\log(2R)$ cost $O(e^{4H})$ and counting the box costs $O(e^{8H})$ for $\log(2s)$.
By (4) these and $\log(2+J)$ are bounded by a fixed power of $1+A$ up to a constant.
Since $A\le\log\log u+O_{c_0}(1)$, even $k\log(2kR)+\log(sJ)=o(\log u)$.
A gap exceeding $n$ separates the cross products, so each occupied block supplies both rows and the same quotient.
Keeping a block decreases or preserves every coefficient maximum.
Subtracting the common preimage of its minimum gives the doubled box and scalar exponents in $[0,sn]$.
The system has positive rank because $f$ has poles.
Reducing free coordinates modulo the absolute pivot determinant $\Delta$ changes pivot coordinates by integers by the adjugate formula.
The other equations follow by consistency.
With $\Delta\le(kR)^k$, the pivot bound $k(kR)^k(sn+kR\Delta)$ gives (6) and preserves distinct scalar exponents.

### Counting all exceptional parameters

Saturation makes $J_r$ a direct summand, so the character ring of $T$ is a Laurent polynomial ring in $h=k-r$ variables over $\overline{\mathbb Q}$.
Unique factorization follows by inverting the variables in a polynomial ring over a field.
The primitive vector $v/g$ parametrizes the connected curve cut out by $\Lambda$ bijectively, and the original parametrization has exactly $g$ preimages per point.
The remaining characters together with $J_r$ generate a finite-index subgroup of $\Lambda$.
Their equations give finitely many possible values on a basis of $\Lambda$, with each attained list defining one disjoint translate of the curve.

For $r>0$ the degree comparison applies to the saturated character lattice in the stated projective embedding.
Saturation can only lower the covolume, so $\deg T\le 2^{k/2}\prod_{i\le r}\lambda_i$, also true for $r=0$ by degree one.
Appending a vector pairing to one with $v/g$ gives a unimodular basis with perpendicular distance $g/\|v\|_2$.
This gives $\det\Lambda=\|v\|_2/g$.
For $k>1$ the unit ball in the real span and its inscribed cube give (7) with $(k-1)^{(k-1)/2}$ in place of the larger factor there.
For $k=1$ the empty product equals $\|v\|_2/g=1$.

The original box permits a monomial shift to total degree at most $D=2kR$ for each row and each derivative equation.
Since $V(X^v)\ne0$, its restriction to $T$ is nonzero and every factor specializes nontrivially.
Over a common number field defining all finitely many geometric components, the degree inequality applies to each pair of irreducible projective closures.
A reducible equation costs at most its degree by summing its distinct hypersurfaces.
Components outside the open torus can be discarded at every stage.
The first cut by $V$ therefore gives $\sum_Q\deg Q\le D\deg T$ for distinct divisors, irrespective of multiplicities.

If $h=1$, each divisor is a point and a test nonzero modulo its factor misses it.
For $h\ge2$ the first proper cut of a divisor by any one test has dimension at most $h-2$ and total degree at most $D\deg Q$.
For a remaining index $i$, clearing negative exponents costs at most $d_i=\sqrt{k}\lambda_i$.
From a component of dimension $t$ and degree $D'$ with remaining indices $I$, the total final degree is at most $D'B_t(I)$ with $B_t$ as defined in the candidate.
The empty list gives equality.
Containment leaves the degree unchanged and deletes $i$ from $I$.
In a proper cut every child has dimension at most $t-1$ and their degrees sum to at most $D'd_i$.
Their combined cost is at most $D'd_iB_{t-1}(I\setminus\{i\})\le D'B_t(I)$, with an empty result for a proper cut of a point.
Repeated components along different branches can only increase this upper count.

A final irreducible component meeting $C_v$ lies in that translate.
Positive dimension would force it to equal $C_v$ inside the torus, contradicting $Q(X^v)\ne0$.
Hence every relevant point is counted by the degree bound even with curves on other translates.
There are $h-1$ remaining equations and at most $h-2$ degree factors, so the worst product omits $\lambda_{r+1}$, including the empty product at $h=2$.
Allowing four tests per divisor and all preimages gives
$$
4gD^2\deg T\prod_{i=r+2}^{k-1}\sqrt{k}\lambda_i
\le 4D^2 2^{k/2} k^k\|v\|_2/\lambda_{r+1}.
$$
The factor $g$ cancels through (7).
By (5) and (6) the numerator is at most $M u^{o(1)}$, while $\lambda_{r+1}>B$.
This proves the single bound $Z$ in (8) for all tests together, with zero exceptions when $h=1$.

### Cancellation, derivatives and simultaneous approximation

Annihilating $J_r$ makes the derivative multiplier well defined on character classes.
Coordinate widths add because the extreme terms multiply in a domain.
Thus a nonzero derivative divisible by $Q$ has a monomial quotient whose translation sends a finite support into itself, forcing translation zero.
Coefficient comparison, including the zero derivative case, gives the constant weight criterion.
For $\partial_v$ this would specialize $Q$ to a nonzero monomial, impossible for a factor under consideration.

At a pole the order difference is the sum of the differences $l-j$ weighted by specialized multiplicities.
At least one factor has $l>j$, even if other factors cancel there.
For any such factor the specialized denominator has a zero of multiplicity at least $l$.
With $t$ occupied terms, the first $t$ Euler derivatives starting at order zero have a Vandermonde matrix on their distinct exponents, so $l<t\le s$.
For $r>0$, solving for the pivot columns of the short relations with one free coordinate set to the pivot determinant gives a spanning list with entries bounded by $B^r$ by the row length bound.
For $r=0$ use coordinate vectors.
Since the span contains $v$, one direction $c$ has $\partial_c Q$ nonzero modulo $Q$.
It is fixed on the whole divisor.

Modulo $Q$, exactly one derivative must hit each of the $l$ copies in $Q^lV_0$ when differentiating $l$ times.
The first two tests thus give $l!(\partial_v Q)^lV_0$ and $l!(\partial_c Q)^lV_0$.
The third gives $j!(\partial_v Q)^j U_0$, including $j=0$.
All are nonzero classes.
Outside their zero sets the specialized root is simple in $Q$, both cofactors survive, and $l-j=1$ because every pole of $f$ is simple.
Thus factors with larger differences contribute only exceptional roots.
The ratio of the two mixed expressions in (9) is $l(\partial_vQ)V_0/U_0$ there.
The local parameter $X=y(1+t)$ makes $U_0/((\partial_v Q)V_0)=w_y/M$, giving exactly $Ml w_y^{-1}$ for that ratio.

One pair $q,m$ from the $N^k+1$ multiples works for all factors and points, with $\log q\le k\log N\le u^{\theta+o(1)}$.
The integers $m\cdot b_i$ for $i\le r$ have modulus at most $\sqrt{k}B e^{-u^\theta}<1$ eventually, so $m$ and $b=qv-Mm$ annihilate the saturated span.
The first expression in (10) has finite norm at most the joint coefficient maximum by integrality of all direction multipliers and the unit hypotheses.
The second gives a gain $e^{-u^\theta}$ at every embedding, since $|b\cdot e|/M\le kR e^{-u^\theta}$.
The shifted exponents in $[0,sn]$ cost at most $sn h(y)$ after averaging.
For nonzero $Z_y$ the product formula would imply
$$
0\le -u^\theta+J+O(sk\log(2kBR))+sn h(y)
\le -u^\theta+u^{\theta/2+o(1)}+u^{\eta+o(1)}.
$$
Here $l<s$, the direction cost uses $\|c\|_\infty\le B^r$, and $sn h(y)\le s A u^\eta$ at the cutoff.
For fixed $0<\eta<\theta<1$ the right side is eventually negative uniformly.

The mixed derivative in the second expression of (10) now vanishes.
Its reduction is $l!(\partial_bQ)(\partial_cQ)^{l-1}V_0$, so $\partial_bQ$ vanishes at the point.
When $Q\nmid\partial_bQ$, the fourth test $\partial_b^lV$ vanishes there and has nonzero reduction $l!(\partial_bQ)^lV_0$.
All tests use the original rows and hence the same degree bound.
When $b=0$ every factor passes the divisibility criterion and the fourth test is unnecessary.

### Completion of cosets and the first exclusion

For every surviving factor the support differences pair to zero with $b$.
Thus $q(v\cdot e)=M(m\cdot e)$ on differences, and $L_0=M/\gcd(M,q)$ divides every scalar exponent difference.
Its nonzero roots form complete $L_0$-cosets.
Every point of $S$ outside the exceptional union is an actual pole by the first three tests, independently of its height.
Conversely every pole outside that union with $Mh(y)\le u^\eta$ belongs to $S$ by the fourth test.
At most $MW/u^\eta$ poles exceed the cutoff.
These two inclusions give (11) even if several factors supply the same coset.

Failure of (2) puts every original root at or below the cutoff for $\eta=1-\epsilon$.
Fix any $\theta$ strictly between $\eta$ and one.
Voutier's Corollary 2 applies to a nonzero nontorsion root of degree $d\ge2$ and gives $\mu=d h(\alpha)>2/\log^3(3d)$.
Together with $u\ge\log d+\log c_0$ this gives $M/d=O(u^4)$, whence $Z=o(d)$ and $\log d=u+O(\log u)$.
There are at most $(n+Z)/L_0\le(A+1)q=o(d)$ cosets.
Each contains at most one original root by injectivity of powering, yet at least $d-Z$ roots must be covered.
Equality at the threshold also puts every original root at the cutoff, so the contradiction proves the strict inequality.
For $M\le Cd$ the left side tends to zero, proving the bounded ratio consequence.

### Sparse quotients on the grid

Every finite relation over $K'$ uses coefficients in a single cyclotomic field of conductor prime to $L$.
For any prime $p$ occurring in the orders of the terms, adjoining the other prime parts still gives a conductor prime to $p$.
The compositum formula and multiplicativity of $\varphi$ preserve the full degree $\varphi(p^e)$ for a primitive root of the largest occurring $p$-power order.
After grouping by the $p$-parts one obtains a polynomial of degree less than $p^e$.
A nonzero multiple of $\Phi_{p^e}$ in that range has at least $p$ terms, since the multiplier has degree less than $p^{e-1}$ and its $p$ shifted copies have disjoint supports.
Fewer than $p_0$ terms therefore force every group coefficient to vanish.
Iteration on the remaining primes proves independence for distinct roots supported on $\mathcal P$, allowing orders beyond the powers dividing $L$.

For a nonzero collected sum of at most $2s$ characters, any nonempty zero set makes its evaluation columns dependent there.
A minimal dependent list of size $h_2$ has rank $h_2-1$ and every signed maximal minor on a row basis is nonzero, since a zero coefficient would give a smaller dependence.
Expanding a determinant with the evaluation row first gives a relation on the zero set with at most $h_2!\le D_1$ signed terms.
This removes the arbitrary complex coefficients from the relation.
After combining equal constant powers within each column at least one term survives there.
Two terms of different frequencies can agree at at most $\gcd(i-j,L)\le L/p_0$ indices, and surviving terms of one column never agree.
Away from at most $D_1^2L/p_0$ indices independence precludes a relation, proving the zero bound.

On $I$ each original list is therefore independent, including the list multiplied rowwise by $w_t$.
The combined dependence uses both lists, and the same fixed-row minors now have entries that are roots of unity.
Collecting equal constant $\mathcal P$-parts within each column gives coefficients in $K'$ and at least one surviving term per selected column.
The same collision count within the two sides together leaves at least $L/4$ indices, since $p_0>8D_1^3$.
At each such index independence forces a chosen left term to meet a unique right term in its $\mathcal P$-part and to match its coefficient after inclusion of the complementary part of $w_t$.
One partner recurs on at least $L/(4D_1)$ indices.
The fixed coefficient ratio is a root of unity because it equals the complementary part at an attained index, even when both coefficients are sums.
The matching of the remaining parts gives the character exponent $i_{\lambda_0}-j_\kappa$.
The original difference $P_1-\omega X^{a_1}P_2$ has at most $2s$ terms and vanishes on more than $D_1^2L/p_0$ indices.
Its collected coefficients must all vanish, proving (12) throughout the grid, with phase agreement wherever the denominator is nonzero on $I$.

### Subtraction, determinant and the small prime example

Under (3), take $\eta=\epsilon/2$ and $\theta=2\epsilon/3$.
Then $L\ge M/u^{\epsilon/3}\to\infty$ and $\log q<u^\epsilon$ eventually, so $\gcd(q,L)=1$ and $\gcd(q,M)$ divides $a$.
Thus $L\mid L_0$ even when $a$ and $L$ share primes.
Both $Z/L$ and $MW/(Lu^\eta)$ tend to zero, the latter bounded by $H_0u^{-\epsilon/6}$.
Also $\log(8D_1^3)=O(s\log(2s))=u^{o(1)}$, so the grid lemma applies with the same $s$ for every coset.

One factor supplies an entire $L$-coset in $S$ and fixes $l,c$ throughout it.
At least $L-Z$ positions are genuine poles satisfying (9), so one may choose the representative $\beta$ among those units.
The numerator $Ml\partial_c^{l-1}U$ and denominator $\partial_v\partial_c^{l-1}V$ after substitution each have at most $s$ terms.
Their ratio is the prescribed phase at all these positions.
Equation (12) thus supplies one character times a phase for subtraction on every position, including holes.
The subtracted moment is zero unless $j\equiv a_1\bmod L$, when it is $L\omega\beta^{-j}$.
This lies in the full ideal over a common finite extension for every integer $j$.
The initial congruences persist there, and the remaining moments are divisible by $L$.

Only $E\setminus S$ and exceptional positions in $S$ can remain, giving $r'=o(L)$.
The residual weights are algebraic integers of modulus at most two at all embeddings, and every new position is a unit.
Constant height along a coset and at least $L-Z$ old positions per coset give total residual height at most $W(1+L/(L-Z))$.
Distinct original roots in $S$ require separate cosets, each charging $(L-Z)\mu/d$ to $W$.
Since $(L-Z)\mu\to\infty$ by the same individual height bound, $|\Omega\cap S|/d=o(1)$.
Untouched original weights equal one, so $r'>0$ even if $S$ is empty.

For each remaining $x$, the indices $0,-1,\ldots,1-r'$ allow evaluation against $D_0(X)/(X-x)$ over the integers of the enlarged field.
Writing $K$ for that field, the nonzero result $z_x D_0'(x)$ belongs to $L\mathcal O_K$.
The product has mean log modulus at least $r'\log L$ by taking the norm.
Each pair of distinct nodes contributes two opposite differences, so the derivative product is a signed Vandermonde square.
Row norms give the upper bound $r'\log 2+r'\log r'+2(r'-1)\sum_{x\in E'}h(x)$, also valid at $r'=1$.
Consequently $\log(L/r')=O(1)$, contradicting $r'=o(L)$.
For prime $M$ one can take $a=1$ since $u>u^\epsilon$ eventually.
This argument imposes no upper bound on $M$.

In the final example summing over a fiber first kills every index outside $r_0\mathbb Z$.
For $j=r_0k$ the four contributions divided by $r_0$ sum to $(1+i(-1)^k)(1+i^{-k})$, with successive values $2(1+i),-2i,0,2$ modulo four in $k$.
At $j=4r_0$ both cosets separately give $r_0(1+i)$, whose quotient by $M$ has rational norm $1/2$ in $\mathbb Q(i)$ and cannot become integral in an extension.
On the first coset the constant and order-two characters have nonzero coefficients $(1+i)/2$ and $(1-i)/2$ respectively.
This includes $r_0=1$ and tests separate subtraction only.
All points are torsion.
The proof leaves general composite moduli outside (3) subject to (2) and supplies no conclusion on the unrestricted Lehmer problem.

### Source evidence and scope

I found the local source evidence sufficient for the uses above.
I relied on the cited inspections and checked applicability without a new reading of the original works or a formal verification.
Den09 supplies the probability normalization, Hay59 supplies the centered Jensen formula with its boundary argument, and Smy08 supplies the degree divisor in absolute height.
The questioned height sentence in Den09 and the damaged electronic display of Hay59's general formula play no role.
BGH21 uses integer ideal orders, so a prime over $p$ contributes $-\operatorname{ord}_{\mathfrak p}(x) f_{\mathfrak p}\log p$ to the log absolute value.
The relative ramification and residue degree products sum to the extension degree, as does the number of extensions of an embedding.
This checks field invariance and the product formula for the same normalization throughout.

The mathematical body of C904 v309 with LF endings through its last prose newline matches the working digest in R2861.
I used only the one-variable box calculation there.
The RS17 inspection includes the translate proof, its arithmetic mean form and the inclusion argument.
I checked the rescaling, unequal ranks and application to the overlap separately.
I accept Hun74 III.6.11–14 at the polynomial factorization scope recorded for C934 v13 and checked localization directly.
For AAS25 v2 I use only Lemmes 2.2–2.3 and the degree part of Théorème 4.1.
The component count above requires neither a height inequality nor the later component selection in that preprint.
I accept these comparisons, Hen02 Theorem 1.3, Vou96 Corollary 2 and Bel17's cyclotomic irreducibility and degree statements at the recorded statement depth.
The underlying intersection theory, the proof of Minkowski's theorem, Voutier's proof and numerical verification, and the proof of cyclotomic irreducibility lie outside this inspection.
The three-phase example of C1028 v14 gives $s_1=0$ and $s_2/2=3/2$.
The joint height lower bound of v12 is contextual.
Neither its asymmetric estimate nor its two Witt inputs enter this proof.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v16.md#origin) | I checked the role of the two comparisons and the scope of the phase construction. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v16.md#statement) | I checked the normalization, strict records, all choices in (1), the quantifiers in (2) and (3), and both special cases. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1028_v16.md#circle) | I checked the recurrence, poles, integral numerator and (4) for complex phases. |
| [Finding](#finding) | [Common presentation](../../claims/Yin_C_G1028_v16.md#box) | I checked the shared shifts, (5), the block restriction and the integral solution in (6). |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_G1028_v16.md#torus) | I checked saturation, the disjoint translates, the covering degree and (7). |
| [Finding](#finding) | [Exceptional parameters](../../claims/Yin_C_G1028_v16.md#count) | I checked the projective cuts, all dimension drops, branches, preimages and the uniform bound (8). |
| [Finding](#finding) | [Multiplicities](../../claims/Yin_C_G1028_v16.md#orders) | I checked specialization, the three tests, the choice of direction and the factorials in (9). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G1028_v16.md#round) | I checked the common approximant, both expressions in (10), the height contradiction and the fourth test. |
| [Finding](#finding) | [Completed translates](../../claims/Yin_C_G1028_v16.md#cosets) | I checked both inclusions in (11), the count of cosets and the proof of (2). |
| [Finding](#finding) | [Grid lemma](../../claims/Yin_C_G1028_v16.md#phases) | I checked independence, both minor arguments, collision counts, the complementary phase and (12)–(13). |
| [Finding](#finding) | [Subtraction](../../claims/Yin_C_G1028_v16.md#remove) | I checked the parameters, completion at holes, all moments, (14)–(15) and nonemptiness. |
| [Finding](#finding) | [Residual determinant](../../claims/Yin_C_G1028_v16.md#determinant) | I checked the integral evaluations, norm, row bound and contradiction proving the exclusion in (3). |
| [Finding](#finding) | [Small prime](../../claims/Yin_C_G1028_v16.md#limits) | I checked the four sums, both separate failures, the two characters and the scope of the example. |
| [Finding](#finding) | [C1028 v14](../../claims/Yin_C_G1028_v14.md#limits) | I checked the three-phase comparison at the first two moments. |
| [Finding](#finding) | [C1028 v12](../../claims/Yin_C_G1028_v12.md#statement) | I identified the earlier joint height inequality as context. |
| [Finding](#finding) | [C1028 v12 inputs](../../claims/Yin_C_G1028_v12.md#limits) | I checked that the asymmetric and Witt inputs are unused here. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in v1, §1, pp. 1–2. |
| [Finding](#finding) | [Den09 deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation of the root sum and the monomial at zero. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I used the TIFR edition, Part I, §1.2, (1.2), pp. 3–4, including the boundary argument. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial and division by degree in v2, pp. 322–327. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, irreducibility, units and the degree of every positive power. |
| [Finding](#finding) | [C231 v1](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I compared the relative norm and the degree factor in (17)–(19). |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer valuation and residue degree in v5, §2, p. 4. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension of the field and the scalar product formula. |
| [Finding](#finding) | [C904 v275](../../claims/Yin_C_G0904_v275.md#layers) | I checked the local degree count and the ideal norm in (16). |
| [Finding](#finding) | [C904 v279](../../claims/Yin_C_G0904_v279.md#statement) | I matched (1) with the coefficient and circle maxima. |
| [Finding](#finding) | [C904 v331](../../claims/Yin_C_G0904_v331.md#moments) | I checked the unit endpoint recurrence after inversion of the nodes and the role of (8). |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernels and the Jensen step adapted to arbitrary phases. |
| [Finding](#finding) | [C904 v309 conventions](../../claims/Yin_C_G0904_v309.md#statement) | I matched the uncancelled pair height and projective coefficient height. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I reconstructed the one-variable shift costs and short relation over the given number field. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked first rank increases, (4) and (5) at the actual height. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#translates) | I checked extraction of both nonzero rows from the signed relation. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the common denominator and the part of its disk estimate valid for complex coefficients. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1)–(2) with one mass of total at most two and absolute constants. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked normalized fibers, inclusion and the width inequality (3). |
| [Finding](#finding) | [C147 v310 scales](../../claims/Yin_C_G0147_v310.md#stages) | I checked the common stage and the residual batch in (4)–(6). |
| [Finding](#finding) | [C147 v310 excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the two ordered pair estimates and integration in (7). |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the tail bound, averaging and translation. |
| [Finding](#finding) | [C345 v924](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity identity and Cauchy–Schwarz step for translates. |
| [Finding](#finding) | [RS17](../literature/RS17/readme.md#edition) | I checked the recorded v3 evidence for Theorem 2.1, Corollary 2.2 (4c) and Proposition 4.3 on pp. 3–4 and 8. |
| [Finding](#finding) | [C934 v13](../../claims/Yin_C_G0934_v13.md#proof) | I checked the use of Hun74 III.6.11–14, pp. 162–164, for polynomial rings followed by localization. |
| [Finding](#finding) | [C147 v287](../../claims/Yin_C_G0147_v287.md#flag) | I checked the saturated prefix upper bound in (2). |
| [Finding](#finding) | [AAS25](../literature/AAS25/Yin_U002.md#inputs) | I checked the saturated lattice in Lemmes 2.2–2.3 and the common field and set-theoretic degree bound in Théorème 4.1 of v2, pp. 5–6 and 8–9. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked Theorem 1.3, v1, p. 2, for the ball in the real span. |
| [Finding](#finding) | [C147 v217](../../claims/Yin_C_G0147_v217.md#direction) | I checked the width argument for divisibility by one Laurent factor. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 in the author manuscript, pp. 1 and 3–4, in both orbit estimates. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the cyclotomic degree over the rationals in the 12 April 2017 notes, pp. 3 and 6–7. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I matched the working digest and checked the coverage of the one-variable box for C904 v309. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the Gaussian proof coverage and uniform shift estimate for C147 v310. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked the complex Poisson argument and triangular transformation for C904 v284. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the fiber count and strict degree descent for C933 v35. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the extension and norm conventions used for C904 v313. |
| [Finding](#finding) | [R2913](Yin_R_G2913_v1.md#finding) | I checked the scope of the two-sided recurrence in C904 v331. |
| [Finding](#finding) | [R2829](Yin_R_G2829_v1.md#finding) | I compared the reflection and boundary Jensen calculation for C992 v1. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | I checked the recorded inspection of Hun74 III.6 for the polynomial ring input to C934 v13. |
| [Finding](#finding) | [R2487](Yin_R_G2487_v1.md#finding) | I compared the saturation and covolume calculation for C147 v287. |
| [Finding](#finding) | [R1962](Yin_R_G1962_v1.md#finding) | I checked the scope of the constant weight criterion for C147 v217. |
