---
author: Yin
---

# Prime size, radial concentration and fixed clusters in C1028 v6

## Finding

At 2027-01-01T12:23 UTC I found no mathematical gap in the full [C1028 v6 argument](../../claims/Yin_C_G1028_v6.md#statement) at the stated scope.
Under the shrinking strict record and correction hypotheses, (2) through (8) hold on the specified tails.
The argument excluding a fixed number of clusters assumes the relative Jacobian inequality (J) and a subsequence with $y\ge d^\kappa$ for some fixed $\kappa>0$.
This finding gives no Task verdict.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context outside proof development and repair.
I verified the entire working file of 32,380 bytes at SHA-256 `AE8118694F7449810B1BFED25BBDD98119F475CC348271E8A9D7FA56F90F96A7`.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories withheld, without proposer dialogue, earlier findings or defenses.
I then compared the input decisions, review evidence and cited source passages at the uses below.

### Records and the original presentation

The root sum retains the logarithm of the absolute leading coefficient.
Removing central zeros before centered Jensen leaves the integral unchanged, and circle zeros and poles have integrable logarithmic singularities.
At the ceiling supplied by the constant two, the coefficient bounds $2\binom ji$ give finiteness at each bounded degree, so $d\to\infty$.
Strict decrease excludes zero roots and proper factorizations by additivity and nonnegativity on integer factors.
Below $\log 2$ the nonzero integer constant coefficient has modulus one.
Smyth's strict threshold applies to the nontorsion algebraic integer and gives reciprocity, constant coefficient one and inverse pairs without fixed points.
For $L=\mathbb Q(\alpha^n)\subseteq K=\mathbb Q(\alpha)$, all extensions of a given embedding of $L$ agree in modulus on $\alpha$.
Thus for $\xi=N_{K/L}\alpha$ one has $\mu=[L:\mathbb Q(\xi)]m(P_\xi)$, where $P_\xi$ is the minimal polynomial.
A proper inclusion gives a lower-degree competitor of positive measure at most $\mu$.
This proves power injectivity on the full orbit and excludes torsion quotients between distinct roots.

Cross multiplication gives integral $Y$ even for Laurent $E$.
At every $\alpha$ the value $pY(\alpha)=C(\alpha)\alpha P'(\alpha)$ is nonzero, giving residue $\alpha/p$ for $f$ and $1/p$ for $f\,dX/X$.
The maximum coefficient norm of the primitive denominator is one at each finite prime.
Only cyclotomic factors and monomial shifts need removal, leaving a coprime ordinary pair with denominator measure $\mu$ and joint integral $H$.
The whole simple pole class away from zero and torsion is $P$, so the single rational embedding permits weight one in C904 v309 (7) through C1028 v1 (3).
The order selection uses complete classes, with $Z\ll e^{12H}$ in C147 v303 (2), giving the factor $(1+H)^3 e^{-36H}$ by monotonicity of $\log(2+Z)/Z$.
Consequently $\log(1+\mu^{-1})=O(1+H)$ and $k^2=e^{8H}\le(\log\log d)^{1-8\epsilon}=o(\log\log d)$.

The poles give the required nonconstant quotient for the identity change of rows.
C147 v310 (8) preserves the simultaneous coefficient estimate of v293 (5), and a reduced denominator of the common multiplier must divide both coprime entries.
Each entry has measure at most $H$, so the logarithm of the maximum coefficient costs $O(1+H)$.
Counting both supports then gives (10), including $s_0\ge2$ because $V$ vanishes at a nonzero root.
In particular $s_0,J_0,1+\mu^{-1}$ are all bounded by $(\log d)^{o(1)}$.

### Cover and both prime bounds

C1028 v3 at precision $1/2$ preserves the prime and congruence.
Its span bound applies before common division, where the box also gives $\log(2s)\ll k^2$.
The translated blocks preserve the leading orders, the comparison leaves too little measure for another nontorsion pole, and primitive division gives $V_*=D_*PC_*$ in the integral Laurent ring.
This supplies the sparse row divisible by every needed cyclotomic factor.
The later calculations of lifted local residues play no role.

Every reduced root $z$ is nonzero, and its multiplicity $m_z$ gives residue $-m_z z\ne0$ in $d-X\bar P'/\bar P$ because $p>d$.
A root of order $a$ therefore requires $\Phi_{ap^j}\mid C_*$ for some $j\ge0$, by separability at prime-to-$p$ orders and the cyclotomic reduction formula.
In a minimal rational relation through the fixed term at $e_0$, normalization and grouping by a prime $\ell$ in the generated order give a nonzero constant class sum.
A repeated prime would require relative degree $\ell$ for an annihilator of degree at most $\ell-1$.
At exponent one all $\ell$ classes occur, so $\ell\le s$.
This also covers coincident root values, and the other exponent differs from $e_0$.
Thus $a$ divides the prime-to-$p$ part of $Q_s|e_i-e_0|$ for one of at most $s-1$ choices.
The span bound and $\log Q_s\le s\log(2s)$ give (11).

For v4 the input is the original $V$, with auxiliary width $(s_0-1)J_0/\mu$.
The degree of $\alpha^p$ permits removal of the common divisor of the residue rows, and the logarithm of the minor bound is $(\log d)^{o(1)}<\log p$.
The distinct residue indices then give the Vandermonde multiplicity bound and $|\Lambda|\ge d/(s_0-1)$.
In the coset estimate the exceptional cosets share one proper subsum by power preservation, so the determinant charges all their distinct points together.
With the approximation parameter of v4 this bounds each permitted coset by $d(\log d)^{-1+o(1)}$ uniformly.
If $\log y\le(\log d)^{1-\delta}$ infinitely often, then $L=O(\log d)$ there and (11) gives $\log(T/d)\le(\log d)^{1-\delta/2}$ eventually.
The union of at most $s-1\le(\log d)^{o(1)}$ groups then covers a vanishing fraction, contradicting the cover.

Some group contains at least $d/((s_0-1)(s-1))\to\infty$ distinct reduced roots.
Two distinct noninverse choices lift simultaneously because the ring generated by all roots is integral and finite over $\mathbb Z$, $1/p$ is not integral, and the full factorization reduces at one maximal ideal over $p$.
The $(1+\lceil\sqrt T\rceil)^2>T$ products in the index square give a collision in the group of order $T$ and hence exponents $a,b$ with $0<\max(|a|,|b|)\le\lceil\sqrt T\rceil$.
If $\alpha^a\beta^b=1$, equal positive heights force $|a|=|b|>0$ and power injectivity forces equal or inverse lifts.
Hence $\alpha^a\beta^b-1$ is a nonzero algebraic integer even for signed exponents.
Its reduction forces $p$ to divide the constant term of its minimal polynomial, whose degree is at most $d^2$.
Bounding the logarithm of its absolute value by the degree times $\log 2+(|a|+|b|)h$ gives (12) without a ramification restriction.
For $y>2d^2\log 2$ this gives $y\le8d\mu\sqrt T$, so (11), squaring and $(1+y)/y\le2$ give the stated factor $128d^3$.
For $v=\log y$ and $\lambda=\log d$, the ratio $k\log(\lambda+v)/(\lambda+v)$ is at most $k\log\lambda/\lambda=o(1)$ in this case.
The other logarithmic errors are $o(\lambda)$, giving $v\le(3+o(1))\lambda$ without a preliminary ceiling on $p$.
The complementary range already satisfies the upper bound.

### Differentiation, minimal lists and span

For the original rows, monic divisibility gives $l\mu\le m(V)\le J_0$, so $l\le(\log d)^{o(1)}$.
In $X=\alpha e^t$ the ratio of the first nonzero Taylor coefficients is $l\,\partial^{l-1}U(\alpha)/\partial^l V(\alpha)=1/p$.
C147 v311 (3) applies separately at degree $d$ with length parameter $J_0$.
Adding the other support only merges blocks, so every combined block has denominator order at least $l$ and numerator order at least $l-1$, allowing empty entries.
All lower derivatives multiplying powers of the starting exponent therefore vanish.
For $l=1$ the numerator operation is the identity.
Only local exponents up to $s_0T_*$ enter the coefficients, giving (14) with $\log(1+s_0T_*)=O(\log d)$ and no cost from the starting exponents or $p$.

The total of each differentiated row is nonzero at $\alpha$, so a partition into minimal zero sums must contain a mixed part.
For every such minimal choice each nonempty selection within one row is a nonvanishing proper sublist.
Rational coefficients transport minimality and the equality to every conjugate.
The retained lengths only decrease and at most $2s_0$ labels remain, giving (3).

All integral Laurent evaluations have integer norms since the roots are units.
Shifting $B$ to minimum exponent zero gives $p^d\le |N(B(\alpha))|\le\ell(B)^d e^{(n_B^+-n_B^-)\mu}$ using the nonzero norm of $A$.
Thus $Wh\ge y-J>0$ eventually by (2) and (3).
At a cut from $u$ to $v$ all labels at the same exponent stay together.
The nonzero prefix controls exterior values and equals the negative suffix on interior roots, with coefficient length at most $pe^J$ before collection.
The two sums of log moduli are $\mu$ and $-\mu$, giving $0\le d(y+J)-(v-u)\mu$ by the norm.
Summing at most $q-1$ positive gaps and taking their maximum gives both inequalities in (4).
Since $h^{-1}=d/\mu$, (2), (3) and (9) give $W\le d^{4+o(1)}$.

### The two radial tests

For an interior root $z$ with $t=-\log|z|$, the modulus of the relative scalar at the left is $e^{y-m_-t}$.
When $m_-t\le y$, solving for the initial part of $A$ costs $\ell(B)e^{m_-t-y}+\ell(A)e^{-bt}$.
For $m_-t>y$ solving for the initial part of $B$ costs $\ell(A)e^{y-m_-t}+\ell(B)e^{-bt}$.
These bounds allow signed $m_-$, equality at the switch and an empty tail.
Both initial parts are nonempty and have nonzero integer norms by minimality.
Their product costs at most $2J$ in logarithms on the circle, $2J+2at_\gamma$ outside and $2J-\min(|y-m_-t|,bt)$ inside.
Inversion pairs the last contributions with the exterior roots and proves (5).
Replacing both rows by their inversions changes the left difference to $n_B^+-n_A^+=m_+$ and preserves the orbit and lengths.

By (2) with $\delta=1/2$, $\log y$ dominates $\log J$ and $q$, so $\log Q\to\infty$.
At either end at most $q$ positive offsets meet the $q+1$ disjoint half-open test intervals, leaving one empty.
With $M=y/h$, division of (5) by $b\mu$ integrates $\min((M/b)|h/t_\gamma-u_\pm|,1)$ against the same probability for both ends.
Since $1\le M/b\le Q^q$ and $J/y=Q^{-2q-2}$, its mean is at most $2/Q+2Q^{-q-2}\le4/Q$.
On the exceptional set the integrand is at least $Q^{-1/2}$, proving (6).
The intersection of the good sets has mass at least $1-8Q^{-1/2}$ and forces $|u_--u_+|\le2Q^{-1/2}$.
On any exterior subset $S$ the integral of $h/t_\gamma$ is $|S|/d\le1/2$ by inverse pairing.
On the intersection this integral is $u_\pm$ times its mass up to $O(Q^{-1/2})$, giving the common subsequential limits and the stated count.
Uniform inversion requires $u>0$.
A single exterior root gives $h/t_\gamma=1/d$, consistent with $u=0$.

### Elimination and height

The two products together have $2|\operatorname{supp} A|\,|\operatorname{supp} B|\le q^2$ labels of total coefficient length $2\ell(A)\ell(B)\le e^{2J}$.
Every original label occurs in the first coordinate, including both labels at a shared exponent.
In any minimal partition each part lies in one first-coordinate component.
Summing over a component $I$ gives $A(\beta)(B_I(\alpha)-pA_I(\alpha))=0$.
The first factor is nonzero, so minimality forces the whole graph to be connected.
An edge crosses the cut at a largest distinct gap, furnishing the two terms in a single part for every such partition.

The power condition identifies the compressed labels with inverse pairs.
At measure ceiling one C345 v270 supplies independent alternating actions on blocks of size $b_0\gg d/\log^{212}(3d)$.
For uniform even sign patterns chosen independently across blocks, distinct signs have zero correlation and each sign has square one.
Correlation with one sign therefore isolates its summand, and the mean absolute log modulus of a unit is twice its height.
In the oriented case the block product has degree at most $d/b_0<d$ and measure at most $\mu$.
Strict minimality forces zero measure and hence torsion.
Averaging over the point stabilizer on the chosen block and the full alternating factors elsewhere makes the other exponents on that block equal and all other blocks constant.
After removing the common torsion powers and dividing the exponent by the group order, a coordinate $a$ of maximal absolute value becomes $a-c/(b_0-1)$, where $c$ is the sum of the other exponents on its block.
For a vector supported on at most two labels, $|c|\le |a|$.
Thus (H) gives (15) uniformly for signed exponents, including a zero coordinate, independently of (J).
For the crossing edge the rational coefficient ratio costs at most $2J$ in absolute height.
Using $Gh\ge(y-J)/(q-1)$ and $qJ=o(y)$ proves both lower bounds in (8).

### Field cost and fixed clusters

For any indicated minimal part, $G\le D\le W$ and $\mathcal H=Dh\ge(y-J)/(q-1)\ge d^{\kappa-o(1)}$ on the specified subsequence.
The field $K=\mathbb Q(\alpha,\beta)$ has $d\le n\le d^2$.
Choose $n$ independent integral products from $\alpha^i\beta^j$ with $0\le i,j<d$.
The squared modulus of the embedding determinant equals the absolute field discriminant times the squared lattice index.
The row norm bound and equal multiplicities of extensions give $\delta_K\le\log n+4(d-1)h\le\log n+4\mu$.
Thus $n^{\kappa/4}(1+\delta_K)\ll d^{\kappa/2}\log d=o(\mathcal H)$.
Only (5) of C933 v45 enters this calculation.

After translation and division of the exponent pairs by $D$, the diameter is one.
Assigning labels to covering squares before taking limits handles overlaps and repeated positions.
Pass to a subsequence with a fixed number of occupied squares and use compactness to obtain convergent representatives.
Merging groups with equal limits leaves a fixed number $r\ge2$ of groups with distinct limits and maximal internal coordinate width $w=o(D)$.
Each group is proper, so its coefficient $z_j$ after removal of the coordinate minima is nonzero.
The remaining exponents are in $[0,w]$ in both coordinates, giving integral $z_j$ and $h_{\rm abs}(z_j)\le2J+2wh=o(\mathcal H)$ by averaging the embedding bound with the full coefficient length.
The units $x_j$ have height at most $2\mathcal H$ and zero nonunit prime weight.
Their normalized exponent minima have the distinct group limits, so (15) separates every ratio in height by a positive fraction of $\mathcal H$ on this subsequence.

C933 v58 permits these moving coefficients over $K$ on the fixed support of coordinate vectors.
A diagonal extraction gives limits for every fixed character by the coordinate height bounds.
Power homogeneity makes the subgroup of characters of height $o(\mathcal H)$ saturated.
In a basis extending a basis of that subgroup, every nontrivial complementary character has positive limiting height ratio.
Two support vectors collect together exactly when their difference belongs to the subgroup.
Pairwise separation excludes this, even if other characters are slow.
Each surviving coefficient is a nonzero product of $z_j$ with a slow monomial, so the collected polynomial remains nonzero.
The eventual nonvanishing conclusion under (J) contradicts the translated equation.

For the use of (J), the two number fields at each index are both $K$, giving relative degree one and zero relative charge.
The constant rate $\kappa/4$ absorbs each fixed value of the source function at that rate.
The field in the ultraproduct generated by the coordinates and a finite coefficient list is essentially of finite type over $\mathbb Q$.
Representatives preserve the four evaluation laws eventually for each fixed input, and each rational expression has height $O(\mathcal H)$ along the ultrafilter with its own constant.
The logarithmic differential basis from these generators has total penalty $o(\mathcal H)$ by the unit condition and the height bound for slow elements.
The source quantifies over all place choices after the eventual quantifier, permitting the maximum over each fixed finite list of nonzero determinants.
The one-column replacements then give slow logarithmic derivatives of the coordinates and preserve the slow field inside this generated field.
Differentiating a shortest relation normalized to have constant term one forces each other term to have zero differential.
In characteristic zero these terms are algebraic over $\mathbb Q$ and hence slow, contradicting the complementary character condition.
This checks the nonvanishing interface without assuming independence of the full tuple.

Any subsequence of bounded term counts would give a cover by a fixed number of squares of side zero, so the counts tend to infinity.
A cover by $k_0$ intervals of length $o(W)$ has total length $o(W)$ and must use at least two intervals.
After merging overlaps and discarding empty intervals, the uncovered length forces $G\ge(W-o(W))/(k_0-1)$.
The graph supplies a part with $D\ge G$, and the interval products cover it by at most $k_0^2$ squares of side $o(D)$, a contradiction.
For $y=d^{o(1)}$, (4) gives $Dh\le d^{o(1)}$ and $n\ge d$ prevents the required saving for any fixed positive field exponent.
There is no uniform conclusion here for an increasing number of groups.

### Evidence and limits

I found the local source evidence adequate for these uses.
The constant endpoint issue in Smyth's coefficient lemma does not affect the strict threshold.
I used Voutier's estimates for individual nonzero nontorsion algebraic numbers of degree at least two at statement depth, with the elementary $\log 2$ bound in degree one.
I did not recheck the determinant proof, numerical parameters or the classification results behind the independent actions.
The rational relation and gap calculations are local, with Mann's attribution checked through Evertse and the cut method identified in Lenstra and Amoroso–David.
I did not inspect Mann's original proof.

The mathematical bodies of C1028 v1, v3 and v4 through the last prose line with one final LF match the respective pairs of review digests.
Hashing the mathematical text of C933 v58 with the three later attribution lines 755 to 757 omitted in memory gives the length of 72,296 bytes and the digest recorded in R1999.
Those lines concern a different moment estimate.
The corresponding current body digest for C147 v199 differs from R1473's recorded digest.
The discrepancy remains unresolved.
I checked the two current inputs directly as in R3296.
Poisson extension of the maximum of the boundary log moduli majorizes each log modulus by reflection of interior zeros, with integrable radial limits at circle zeros.
The analytic denominator has real coefficients by symmetry and constant term $e^H$, and Parseval gives combined squared mass at most two.
For a rounded integer variable of second moment $V$, comparison with weights proportional to $\exp(-j^2/(1+V))$ gives entropy at most $1+\log(1+\sqrt{\pi(1+V)})$.
These checks support the identity presentation independently of the older digest.

I compared the local declaration and definitions of (J) at Ope26u family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, with the cited statement and its application.
The recorded external comparison covers the SharpHigherABC solution invoking that theorem.
I found no separate challenge comparison for (J) in the cited evidence.
I performed no Lean replay or audit of the transitive proof and retain (J) as an explicit hypothesis only for the cluster restriction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1028 v6 origin](../../claims/Yin_C_G1028_v6.md#origin) | I checked the roles of the shortened and original rows in the mathematical outline. |
| [Finding](#finding) | [C1028 v6 statement](../../claims/Yin_C_G1028_v6.md#statement) | I checked all hypotheses, tail quantifiers, (2) through (8) and the conditional cluster restriction. |
| [Finding](#finding) | [C1028 v6 inputs](../../claims/Yin_C_G1028_v6.md#inputs) | I checked normalization, record descent, residues, heights and (9) through (10). |
| [Finding](#finding) | [C1028 v6 cover](../../claims/Yin_C_G1028_v6.md#cover) | I checked the order cover (11), original relation parameters and the contradiction for small primes. |
| [Finding](#finding) | [C1028 v6 prime](../../claims/Yin_C_G1028_v6.md#prime) | I checked common reduction, the collision, nonvanishing, (12) and the uniform upper bound. |
| [Finding](#finding) | [C1028 v6 mixed](../../claims/Yin_C_G1028_v6.md#mixed) | I checked orders, (13), the cutoff, differentiation, (14) and every mixed minimal choice. |
| [Finding](#finding) | [C1028 v6 width](../../claims/Yin_C_G1028_v6.md#width) | I checked both integer norms, coincident labels, gap summation and the upper bound on the span. |
| [Finding](#finding) | [C1028 v6 radial](../../claims/Yin_C_G1028_v6.md#radial) | I checked the two cases for each interior root, both norms and the right endpoint sign. |
| [Finding](#finding) | [C1028 v6 mass](../../claims/Yin_C_G1028_v6.md#mass) | I checked the empty interval, common weights, exceptional sets, count and zero limit case. |
| [Finding](#finding) | [C1028 v6 graph](../../claims/Yin_C_G1028_v6.md#graph) | I checked connectivity for every partition, gap crossing, (15) and the coefficient loss in (8). |
| [Finding](#finding) | [C1028 v6 clusters](../../claims/Yin_C_G1028_v6.md#clusters) | I checked (16), the field cost, compactness, coefficient heights, collection and both covering conclusions. |
| [Finding](#finding) | [C1028 v6 scope](../../claims/Yin_C_G1028_v6.md#scope) | I checked the evidence limits, subpower obstruction and single exterior root case. |
| [Finding](#finding) | [C933 v35 records](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict minimum over all integer competitors and the relative norm descent. |
| [Finding](#finding) | [C1028 v1 support](../../claims/Yin_C_G1028_v1.md#support) | I checked the shrinking record hypotheses and power degrees. |
| [Finding](#finding) | [C1028 v1 height](../../claims/Yin_C_G1028_v1.md#height) | I checked the single surviving pole class and the last bound of (3). |
| [Finding](#finding) | [C904 v309 orders](../../claims/Yin_C_G0904_v309.md#orders) | I checked the rational embedding and the nonconstant selection in (7). |
| [Finding](#finding) | [C904 v309 shortening](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the bound on the order parameter and the specialization (10). |
| [Finding](#finding) | [C147 v303 statement](../../claims/Yin_C_G0147_v303.md#statement) | I checked the whole class requirement and (2) for the positive order difference. |
| [Finding](#finding) | [C147 v303 iteration](../../claims/Yin_C_G0147_v303.md#iteration) | I checked transfer of the degree estimate for a realized class. |
| [Finding](#finding) | [C1028 v3 statement](../../claims/Yin_C_G1028_v3.md#statement) | I checked the same prime, admissibility and (3) at precision one half. |
| [Finding](#finding) | [C1028 v3 poles](../../claims/Yin_C_G1028_v3.md#poles) | I checked the integral pair after removal of common factors and shifts. |
| [Finding](#finding) | [C1028 v3 rows](../../claims/Yin_C_G1028_v3.md#rows) | I checked (8) and the leading derivative identity (9). |
| [Finding](#finding) | [C1028 v3 blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the enlarged cutoff for preservation of differentiated residues. |
| [Finding](#finding) | [C1028 v3 move](../../claims/Yin_C_G1028_v3.md#move) | I checked the common translation of both entries and the span before division. |
| [Finding](#finding) | [C1028 v3 precision](../../claims/Yin_C_G1028_v3.md#precision) | I checked the exclusion of extra poles and the exact integral denominator factorization. |
| [Finding](#finding) | [C1028 v3 period](../../claims/Yin_C_G1028_v3.md#period) | I checked the occupied orders and the use of one fixed exponent. |
| [Finding](#finding) | [C1028 v3 decision compression at the same prime](../../claims/Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) | I checked the selected compression and separated the later lifting inputs. |
| [Finding](#finding) | [C1028 v4 statement](../../claims/Yin_C_G1028_v4.md#statement) | I checked the finite hypotheses for the original sparse multiple. |
| [Finding](#finding) | [C1028 v4 consequences](../../claims/Yin_C_G1028_v4.md#consequences) | I checked (4) and (5) with varying periods and fixed loss exponent. |
| [Finding](#finding) | [C1028 v4 subsum](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the width of a minimal relation by its nonzero norms. |
| [Finding](#finding) | [C1028 v4 common](../../claims/Yin_C_G1028_v4.md#common) | I checked removal of the shared divisor and the bound on the nonzero minor. |
| [Finding](#finding) | [C1028 v4 multiplicity](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the Vandermonde argument and the number of distinct reduced roots. |
| [Finding](#finding) | [C1028 v4 coset](../../claims/Yin_C_G1028_v4.md#coset) | I checked the approximation and the common proper subsum. |
| [Finding](#finding) | [C1028 v4 norm](../../claims/Yin_C_G1028_v4.md#norm) | I checked the determinant divisibility counting distinct points. |
| [Finding](#finding) | [C1028 v4 sequence](../../claims/Yin_C_G1028_v4.md#sequence) | I checked uniformity of both estimates for primes above the degree. |
| [Finding](#finding) | [C1028 v4 decision multiplicities and cosets](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I checked the adopted finite and asymptotic conclusions at their own hypotheses. |
| [Finding](#finding) | [C147 v310 rounding](../../claims/Yin_C_G0147_v310.md#rounding) | I checked (8) for the common multiplier at the identity. |
| [Finding](#finding) | [C147 v310 shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked that (2) allows the retained rows to be chosen after the shifts. |
| [Finding](#finding) | [C147 v293 upper](../../claims/Yin_C_G0147_v293.md#upper) | I checked simultaneous integrality and the coefficient cost in (5). |
| [Finding](#finding) | [C147 v293 digits](../../claims/Yin_C_G0147_v293.md#digits) | I checked the identity basis and the input cost for the two real rows. |
| [Finding](#finding) | [C147 v293 rows](../../claims/Yin_C_G0147_v293.md#rows) | I checked the retained row criterion and recovery of the common multiplier. |
| [Finding](#finding) | [C147 v199 separation](../../claims/Yin_C_G0147_v199.md#separation) | I checked the analytic denominator and squared mass directly. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the discrete Gaussian entropy comparison directly. |
| [Finding](#finding) | [C147 v311 gaps](../../claims/Yin_C_G0147_v311.md#gaps) | I checked (3) separately on each original row with the degree cutoff and no dependence on the prime in the cutoff. |
| [Finding](#finding) | [C147 v311 comparison](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the reduced denominator order weights for compression. |
| [Finding](#finding) | [C147 v311 vector](../../claims/Yin_C_G0147_v311.md#vector) | I checked the linear dependence on the enlarged cutoff in the integer solution. |
| [Finding](#finding) | [C147 v308 statement](../../claims/Yin_C_G0147_v308.md#statement) | I checked simultaneous comparison of whole order classes for the lifted rows. |
| [Finding](#finding) | [C345 v204 orders](../../claims/Yin_C_G0345_v204.md#orders) | I checked the rational relation argument for every ratio, including repeated root values. |
| [Finding](#finding) | [C345 v250 cuts](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the integral unit estimate with both sides of each positive gap. |
| [Finding](#finding) | [C933 v58 records](../../claims/Yin_C_G0933_v58.md#records) | I checked (13) with the strict Smyth threshold. |
| [Finding](#finding) | [C933 v58 galois](../../claims/Yin_C_G0933_v58.md#galois) | I checked both proofs of (H) on at most two inverse pairs. |
| [Finding](#finding) | [C933 v58 inputs](../../claims/Yin_C_G0933_v58.md#inputs) | I checked the separate group and Jacobian inputs. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | I checked the measure ceiling and block size for the actual inverse pairs. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked the isolation of the alternating factors using the stated permutation inputs. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | I checked the signed alternatives for reciprocal units whose positive powers preserve degree. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | I checked localized sign changes and the supported permutation lifts. |
| [Finding](#finding) | [C345 v274 fields](../../claims/Yin_C_G0345_v274.md#fields) | I checked the degree and measure forcing torsion for a record. |
| [Finding](#finding) | [C933 v45 field](../../claims/Yin_C_G0933_v45.md#field) | I checked only the two-generator determinant bound in (5). |
| [Finding](#finding) | [C933 v58 statement](../../claims/Yin_C_G0933_v58.md#statement) | I checked (1) and (2) for a fixed number of units and moving coefficients. |
| [Finding](#finding) | [C933 v58 evaluation field](../../claims/Yin_C_G0933_v58.md#evaluation-field) | I checked finite generation, evaluations, heights and the differential kernel. |
| [Finding](#finding) | [C933 v58 jacobians](../../claims/Yin_C_G0933_v58.md#jacobians) | I checked the equal fields, local penalty and order of quantifiers in (5). |
| [Finding](#finding) | [C933 v58 slow](../../claims/Yin_C_G0933_v58.md#slow) | I checked the differential argument for nonvanishing on complementary characters. |
| [Finding](#finding) | [C933 v58 classification](../../claims/Yin_C_G0933_v58.md#classification) | I checked the extraction and the criterion for collecting two coordinate terms. |
| [Finding](#finding) | [Den09 Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability and natural logarithm convention. |
| [Finding](#finding) | [Den09 root formula scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with the leading coefficient. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the treatment of boundary zeros. |
| [Finding](#finding) | [Smy08 height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial, absolute height and measure zero criterion for units. |
| [Finding](#finding) | [Smy71 statement and conventions](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on printed page 169. |
| [Finding](#finding) | [Smy71 coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the limitation at constant modulus one. |
| [Finding](#finding) | [Hun74 primitive products](../literature/Hun74/readme.md#primitive-products) | I checked multiplicativity of content for the integral divisions. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked cyclotomic integrality and factorization of powers minus one. |
| [Finding](#finding) | [Mil22 cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | I checked rational irreducibility and the relative degrees used in the order argument. |
| [Finding](#finding) | [ND26 U005 on Mann via Evertse](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the attribution through Eve99 and the all-pairs calculation on pages 46 to 48. |
| [Finding](#finding) | [Len99a author copy](../literature/Len99a/readme.md#yins-inspected-author-copy) | I checked the author copy locator for the gap estimate in Proposition 2.3. |
| [Finding](#finding) | [AD22 lacunary](../literature/AD22/Yin_U001.md#lacunary) | I checked the sum over surviving cuts in the proof of Proposition 3.3. |
| [Finding](#finding) | [Vou96 height](../literature/Vou96/Yin_U001.md#height) | I checked the degree ranges and statement depth of the Theorem and Corollary 2. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | I checked the pinned revision of family 383. |
| [Finding](#finding) | [Ope26u Jacobian inequality](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the explicit conditional input (J) over varying fields. |
| [Finding](#finding) | [Ope26u Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the constant rate, evaluations, heights and local weights. |
| [Finding](#finding) | [Ope26u Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the limits of the recorded external comparison. |
| [Finding](#finding) | [Ope26u evidence](../literature/Ope26u/Yin_U001.md#evidence) | I checked which theorem the reported solution comparison concerns. |
| [Finding](#finding) | [RelativeJacobian](../../literature/pdf/Ope26u/RelativeJacobian.lean) | I checked the theorem entry and its type on lines 10 to 12. |
| [Finding](#finding) | [Transfer-JacobianInequalities](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | I checked the field cost, hypotheses and place choices on lines 42 to 65. |
| [Finding](#finding) | [FieldTerms](../../literature/pdf/Ope26u/FieldTerms.lean) | I checked the cost and relative charge on lines 13 to 22. |
| [Finding](#finding) | [Statements](../../literature/pdf/Ope26u/Statements.lean) | I checked the discriminant normalization on lines 188 and 189. |
| [Finding](#finding) | [ArithmeticJacobian-HeightCriterion](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | I checked the evaluation laws and penalty on lines 41 to 55. |
| [Finding](#finding) | [LogDifferential-Basic](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | I checked the differential convention on lines 24 to 40. |
| [Finding](#finding) | [Arith-AlgHeight-Defs](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | I checked the single degree normalization on lines 31 to 47. |
| [Finding](#finding) | [Arith-Place-Defs](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | I checked the local degrees and absolute values on lines 40 to 58, 77 to 83, 95 to 126 and 170 to 186. |
| [Finding](#finding) | [SharpHigherAbc-theorem](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | I checked the invocation of the Jacobian theorem on lines 11 to 25. |
| [Finding](#finding) | [R1999](Yin_R_G1999_v1.md#finding) | I checked the coverage of (H), strict minimality, collection and the conditional Jacobian argument. |
| [Finding](#finding) | [R3296](Yin_R_G3296_v1.md#finding) | I checked the v4 application and the direct treatment of the two v199 arguments. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | I compared the recorded digest only and rely on direct checks of the present passages. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked the scope of the whole pole selection. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the joint height normalization and quantitative pole bound. |
| [Finding](#finding) | [R3298](Yin_R_G3298_v1.md#finding) | I checked the support and preserved orders before common division. |
| [Finding](#finding) | [R3299](Yin_R_G3299_v1.md#finding) | I checked the range of the compression and order argument. |
| [Finding](#finding) | [R3297](Yin_R_G3297_v1.md#finding) | I checked uniformity of the coset bound and union estimate. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the record and norm descent coverage. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | I checked the scope of the two-generator determinant estimate. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked the common multiplier and integrality coverage. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked the retained row entropy and simultaneous coefficient coverage. |
| [Finding](#finding) | [R2555](Yin_R_G2555_v1.md#finding) | I checked the pointwise order cutoff and class comparison coverage. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | I checked the realized class and degree ranges in the lower bound. |
| [Finding](#finding) | [R2552](Yin_R_G2552_v1.md#finding) | I checked the scope of relative comparison for a fixed order selection. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the use of simultaneous orders in the quantitative pole estimate. |
| [Finding](#finding) | [R562 v204 cyclotomic resultants](Yin_R_G0562_v204.md#cyclotomic-resultants) | I checked the coverage of rational relations with coincident roots. |
| [Finding](#finding) | [R562 v250](Yin_R_G0562_v250.md#finding) | I checked the unit norm argument at nonvanishing cuts. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the precise scope of the permutation inputs and diagonal exclusion. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the coverage of the signed lifts and least degree descent. |
