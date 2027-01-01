---
author: Yin
---

# Prime bounds and surviving labelled relations for a cyclotomic correction

## Finding

At 2027-01-01T12:24 UTC I found no mathematical gap in the full [statement and argument of C1028 v6](../../claims/Yin_C_G1028_v6.md#statement) at the stated scope.
I checked the 32,380-byte working file with SHA-256 `AE8118694F7449810B1BFED25BBDD98119F475CC348271E8A9D7FA56F90F96A7`.
The prime range, the assertions for every mixed minimal choice, the two simultaneous radial estimates and the elimination bound through (8) hold under the record and correction hypotheses.
The exclusion of a fixed number of small groups additionally assumes the relative Jacobian inequality and a fixed $\kappa>0$ with $y\ge d^\kappa$ along the subsequence.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context outside proof development and repair.
I received the fixed candidate, digest, objective, requested tests and operating scope.
I formed my first findings from the candidate and the mathematical bodies of its cited inputs with assessment histories withheld, without proposer discussion, drafts or defenses.
I then compared the relevant fixed decisions, findings, bindings and local source evidence with the uses below.
This is an intermediate proof review and makes no Claim or Task decision.

### Records, poles and one common multiplier

The root sum retains the log modulus of the leading coefficient, including for constants.
After removing central zeros, centered Jensen adds precisely the missing interior terms, and boundary zeros and poles have integrable logarithmic singularities.
The degree divisor enters the absolute height $h=\mu/d$.

At bounded degree the coefficient bounds at multiplicative measure at most two give finiteness, so $d\to\infty$.
A zero root could be removed and a proper factorization would give a lower-degree positive competitor by additivity.
The nonzero integer constant coefficient has modulus at most $e^\mu<2$ eventually.
Smyth applies below the stated strict threshold, giving reciprocity with constant term one and even degree since no root is fixed by inversion.
For $K=\mathbb Q(\alpha)$ and $L=\mathbb Q(\alpha^n)$, all extensions of an embedding of $L$ agree in modulus on $\alpha$.
Thus for $\xi=N_{K/L}\alpha$ one has $\mu=[L:\mathbb Q(\xi)]m(P_\xi)$.
A proper $L$ would contradict the strict drop even at equality of positive measures.
This proves injectivity of each power on the full orbit, including the inverses.

Cross multiplication gives integral $Y$ and $pY(\alpha)=C(\alpha)\alpha P'(\alpha)\ne0$.
The residues of $f$ and $f\,dX/X$ are respectively $\alpha/p$ and $1/p$.
Primitivity of $PC$ removes any finite coefficient cost, and cancellation away from zero removes only cyclotomic factors.
The coprime ordinary pair has joint height $H$ and denominator measure $\mu$.
For the pole bound the unique nonzero nontorsion pole class is the full simple orbit, with weight one.
The order estimate with $Z\ll e^{12H}$ gives $(\log(2+Z)/Z)^3\gg(1+H)^3 e^{-36H}$ by monotonicity.
Consequently $\log(1+\mu^{-1})=O(1+H)$ and $k^2=e^{8H}\le(\log\log d)^{1-8\epsilon}=o(\log\log d)$.

At the identity matrix the two entries have individual measures at most $H$ and nonconstant quotient.
C147 v310 (8) retains v293 (5) for one multiplier, integral by coprimality since its reduced denominator divides both entries.
The logarithm of the largest coefficient modulus is $O(1+H)$, and summing over at most $2s_0$ row labels costs at most $\log(2s_0)$ more.
Thus $\log(2s_0),J_0\ll k^2$ and $s_0,J_0,1+\mu^{-1}\le(\log d)^{o(1)}$.
The multiple $V$ of $P$ has at least two terms.

### One cover for the same prime

At precision $1/2$ C1028 v3 retains $P,p$ and gives a single admissible pair with the simultaneous bounds before common division.
In that construction the translated blocks preserve the leading derivative identity and the second minimum-order calculation prevents cancellation of the leading coefficients.
At this precision write $B=L+k^2+k\log2$ as in v3.
The substitution there gives $\log(2+S_*)\ll(1+\log(1/c_0))B$ for the joint span $S_*$ because $k\log L\ll k^2+L$.
The excess denominator mass is at most $2c_0/B^4$ and each extra nontorsion factor would cost at least a constant times $(1+\log(1/c_0))^{-3}B^{-3}$.
One sufficiently small absolute $c_0$ therefore excludes every such factor.
Primitive division therefore gives $PC_*$ up to a Laurent unit, and the preserved residue makes $(pY_*+C_*R)/P$ integral.
In particular $C_*$ divides the sparse $V_*$.
The length estimate gives $\log(2s)\ll k^2$ for the denominator support size $s$, and the span bound has one factor $d(1+y)$ and remaining factor $\exp(c k^2)(2L)^{c k}$.
The parameters here use the original $H$.

Each reduced root $z$ is nonzero and has multiplicity $m_z$ between one and $d<p$.
The pole coefficient $-m_z z$ forces $\bar C_*(z)=0$.
Separability at prime-to-$p$ orders and $\bar\Phi_{ap^j}=\bar\Phi_a^{\varphi(p^j)}$ for $j>0$ force a factor of order $ap^j$ with $j\ge0$ for each occupied order $a$.
Fixing the same exponent $e_0$ of $V_*$ for all orders is legitimate because a minimal part containing that label always has another term.
In the rational relation normalized by one root, a prime square in the ratio group order would give relative cyclotomic degree equal to that prime against a polynomial of strictly smaller degree with nonzero constant term.
For a prime occurring once, all residue classes must occur by the prime cyclotomic polynomial.
This gives the all-pairs divisor $Q_s$ even with repeated root values.
Hence $a$ divides some $Q_s|e_i-e_0|$ and still divides it after its $p$-part is removed.
There are at most $s-1$ groups, and $\log Q_s\le s\log(2s)$ proves (11).

C1028 v4 uses the original $V$, with auxiliary width parameter $(s_0-1)J_0/\mu=(\log d)^{o(1)}$.
The log determinant threshold for the multiplicity argument is $(\log d)^{o(1)}<\log p$ uniformly since its $K$ is at most that parameter.
The common divisor removed there cannot vanish at $\alpha^p$ by degree preservation.
The surviving coefficient polynomials have no common reduced zero, so the Vandermonde system on their distinct residues bounds multiplicity by $s_0-1$.
In the second case of the coset bound the subgroup order exceeds the auxiliary width parameter.
The exceptional cosets share the subsum of terms with exponents divisible by that order after the minimum exponent has been shifted to zero.
It is proper since otherwise the entire relation would descend to a polynomial of degree below $d$ in the indicated power.
Its norm charges each distinct exceptional zero at least $\log p$.
With $\lambda=\log d$ and the v4 choice $\lceil\exp(\lambda^{1-\eta/2})\rceil$, the three costs in its bound are $d^{o(1)}$, $o(d/\lambda)$ and at most $d\lambda^{-1+o(1)}$ for $T\le d\exp(\lambda^{1-\eta})$.
Dividing by $d/(s_0-1)$ permits a union of $\lambda^{o(1)}$ varying groups, even with overlaps.
If $\log y\le\lambda^{1-\delta}$ infinitely often for a fixed $\delta$, then $L=O(\lambda)$ there and $ck^2+s\log(2s)+ck\log(2L)=\lambda^{o(1)}$.
Thus (11) gives $\log(T/d)\le\lambda^{1-\delta/2}$ eventually on that subsequence, contradicting the cover at $\eta=\delta/2$.
The tail may depend on $\delta$.

### Lifting the two reductions

One group contains at least $d/((s_0-1)(s-1))\to\infty$ distinct reduced roots.
After choosing $x$ one can exclude both $x$ and $x^{-1}$ in choosing $z$.
The ring generated over $\mathbb Z$ by all roots is finite as a module, and $1/p$ cannot belong to it by integrality.
Reduction of the full factorization at one maximal ideal over $p$ therefore gives both lifts.
Units stay invertible there, so the collision among $(\lceil\sqrt T\rceil+1)^2>T$ products gives a valid reduction of $\xi=\alpha^a\beta^b$ to one even for negative exponents.
If $\xi=1$, equality of heights would force $|a|=|b|>0$, and power injectivity would contradict the two exclusions.
This also rules out equality when one exponent is zero.

The nonzero integral $\xi-1$ has minimal polynomial with nonzero constant term divisible by $p$.
Bounding it by the multiplicative measure and using degree at most $d^2$ gives $y\le d^2\log2+2d\mu\lceil\sqrt T\rceil$ without any unramifiedness assumption.
The range $y\le2d^2\log2$ already suffices.
Above it, $y\le8d\mu\sqrt T$, so squaring and using $(1+y)/y\le2$ and $\mu\le1$ leaves $128d^3$ times the remaining factor of (11).
For $v=\log y$, $L\le\lambda+v+\log6$ and $k\log(\lambda+v)/(\lambda+v)\le k\log\lambda/\lambda=o(1)$.
This absorbs the unknown $v$ uniformly and gives $v\le(3+o(1))\lambda$.

### Differentiation and every mixed minimal choice

For the original rows the orders at each conjugate are $l,l-1$ for $V,U$ and $l\mu\le m(V)\le J_0$.
In $X=\alpha e^t$ the quotient of the leading coefficients is $l\,\partial^{l-1}U(\alpha)/\partial^lV(\alpha)=1/p$, proving the factor $pl$ and nonvanishing in (13).
The cutoff of C147 v311 applies to each single row at $D=d$ and $J=J_0$.
Merging blocks preserves each lower bound on order, even with missing entries.
Each term in which a derivative hits the shift contains a lower derivative of its block and vanishes at $\alpha$.
When $l=1$ the numerator is unchanged by $\partial^0$ and has no such term.
Only the two original orders are needed here, so there is no cost for $p$ in $T_*$.

The restored exponents remain in their own blocks.
There are at most $2s_0$ labels and the length sum increases by a factor of at most $l(1+s_0 T_*)^l$ before inserting $p$.
Since $\log T_*=\lambda+O(\log\lambda)$ and $l\le J_0/\mu=\lambda^{o(1)}$, the log cost in (14) is at most $\lambda^{1+o(1)}$.
A partition consisting only of parts within single rows would force $\widetilde A(\alpha)=0$.
For any mixed minimal part, each nonempty selection from just one row is proper and has nonzero value.
Rational coefficients transport all these assertions to every conjugate at once.
This preserves separate labels at a common exponent and gives (3) for every such choice.

The norm of a nonzero evaluated integral Laurent row is a nonzero integer since $\alpha$ is a unit.
The full norm equality for the chosen rows gives $p^d\le |N(B(\alpha))|$.
Shifting $B$ to start at zero bounds the log norm by $dJ+W\mu$.
Now $qJ=o(y)$ by (2) at $\delta=1/2$, so $W>0$ eventually.
At a cut from $u$ to $v$ all labels at each exponent stay together and the nonempty proper prefix survives by minimality.
Using the prefix outside and the negative tail inside gives log norm at most $d(y+J)-(v-u)\mu$, including circle roots at cost $y+J$ each.
Summation over at most $q-1$ cuts and comparison with their maximum prove both bounds in (4).
In particular $W\le(q-1)(y+J)d/\mu\le d^{4+o(1)}$.

### Both ends with the same exterior weights

Each initial row after its own shift has a nonzero constant term and nonzero norm by minimality.
At an interior root of modulus $e^{-t}$ the left identity has scalar of modulus $e^{y-m_-t}$.
For $m_-t\le y$ solve for the initial $A$ row using the whole $B$ row and the tail of $A$.
For $m_-t>y$ solve for the initial $B$ row using the whole $A$ row and the tail of $B$.
The saving in the sum of the two log bounds is $\min(|y-m_-t|,bt)$, also at equality, for negative $m_-$ and for an empty tail.
The baseline is $2dJ$ and the exterior cost is at most $2a\mu$.
The product of the two absolute norms is at least one, and inversion sends these interior radii to the exterior radii.
Reversing both Laurent rows uses the same orbit and changes the left difference to $-n_A^++n_B^+=m_+$.
This proves (5) for every permitted gap.

We have $\log Q=(\log y-\log J)/(2q+2)\to\infty$ since $\log y>\sqrt\lambda$, $\log J=O(\log\lambda)$ and $q\le\lambda^{o(1)}$.
For each end separately one of the $q+1$ disjoint half-open intervals misses all positive offsets.
With $M=y/h$, division by $b\mu$ weights each term by $t_\gamma/\mu$ and truncates $(M/b)|h/t_\gamma-u_\pm|$ at one.
Since $1\le M/b\le Q^q$ and $J/y=Q^{-2q-2}$, its mean is at most $2/Q+2Q^{-q-2}\le4/Q$.
The threshold $Q^{-1/2}$ gives (6) and intersection leaves mass at least $1-8Q^{-1/2}$ on one set $\mathcal E$.
Hence the centers differ by at most $2Q^{-1/2}$ and
$$
\left|\frac{|\mathcal E|}{d}-u_\pm\omega(\mathcal E)\right|
 \le Q^{-1/2}\omega(\mathcal E).
$$
Indeed $(h/t_\gamma)(t_\gamma/\mu)=1/d$ and at most half the roots are exterior.
This proves the common subsequential limits and counts, with uniform inversion only for $u>0$.
A single exterior root gives $h/t_\gamma=1/d$, consistent with $u=0$.

### Elimination for arbitrary distinct inverse pairs

The pair in (7) can be chosen afresh from any two distinct inverse pairs.
Write $s_A,s_B$ for the two support sizes.
Before collecting, the list has $2s_As_B\le q^2$ terms of total coefficient length $2\ell(A)\ell(B)\le e^{2J}$.
Even coincident monomials retain their separate labels in the first coordinate.
For any partition into minimal vanishing sublists, the terms with first label in a graph component $I$ comprise whole parts.
Their sum is $A(\beta)(B_I(\alpha)-pA_I(\alpha))$.
Every vertex occurs, $A(\beta)\ne0$, and minimality of the chosen relation rules out a proper component.
Thus some part crosses a largest gap in the first exponents for each partition.
The part may depend on the pair and the partition.

For C933 v58 (H) the power degrees remove torsion quotients, leaving the inverse pairs as labels.
At ceiling one the independent alternating blocks have size $b_0\gg d/\log^{212}(3d)$.
In the sign case choose uniform even sign patterns independently across blocks.
Distinct signs have zero correlation, so correlation with one sign extracts the corresponding summand.
Its absolute value bounds the mean absolute logarithm from below.
Averaging over embeddings gives twice the height for each unit.
In the oriented case each block product has degree at most $d/b_0<d$ and measure at most $(d/b_0)b_0 h=\mu$, so strict minimality forces torsion.
The point stabilizer averages the other exponents on the chosen block and the full alternating factors average the other blocks.
Take the product over this group of order $M_0$ and remove the torsion block powers.
For a coordinate $i$ of maximal absolute exponent, the surviving exponent is $M_0$ times its signed exponent minus $M_0$ times the mean of the other $b_0-1$ signed exponents in its block.
Subadditivity bounds the height of the product by $M_0$ times the original height, allowing division by $M_0$.
At most one of those is occupied, giving the factor $(b_0-2)/(b_0-1)$ even for pairs in the same block.
This proves (15) uniformly in both integer exponents and the choices of representatives, independently of the Jacobian.

For the crossing terms the first difference alone has modulus at least $G$.
The rational coefficient ratio has height at most $2J$ since its reduced numerator and denominator are each bounded by $e^{2J}$.
Subadditivity applied after removing this ratio loses at most $2J$.
Using $Gh\ge(y-J)/(q-1)$ and $qJ=o(y)$ proves both comparisons in (8).

### Conditional exclusion of fixed covers

Choose any sequence of the indicated minimal parts with first span at least $G$ and let $G\le D\le W$ be their maximum coordinate span.
For fixed $\kappa>0$ and $y\ge d^\kappa$, the scale $\mathcal H=Dh$ is at least $(y-J)/(q-1)\ge d^{\kappa-o(1)}$.
The field $K=\mathbb Q(\alpha,\beta)$ has $d\le n\le d^2$.
A basis from integral products with both exponents below $d$ has squared embedding determinant equal in modulus to the absolute discriminant times the squared lattice index.
The row norm bound and equal embedding multiplicities give $\delta_K\le\log n+4(d-1)h\le\log n+4\mu$.
Thus $n^{\kappa/4}(1+\delta_K)\ll d^{\kappa/2}\log d=o(\mathcal H)$.
Only (5) of C933 v45 enters this calculation.

Given a cover by a bounded number of squares of side $o(D)$, assign every labelled occurrence once, discard empty groups and extract a fixed count and convergent representatives after translating and scaling by $D$.
Merging equal limits leaves diameter $w=o(D)$ within each group and at least two groups since the full normalized diameter is one.
Coordinate minima have the same limits as their representatives even if attained at different points.
Each group is proper, so minimality forces its coefficient $z_j$ after division by the group monomial $x_j$ to be nonzero.
The remaining exponents lie in $[0,w]$ in both coordinates.
Integrality and the bound on the entire coefficient sum give $h_{\rm abs}(z_j)\le2J+2wh=o(\mathcal H)$ independently of the number of terms.
The $x_j$ are units of heights at most $2\mathcal H$ and have zero nonunit prime weight.
By (15) each distinct limiting pair of minima gives a strictly positive lower limit of $h_{\rm abs}(x_j/x_l)/\mathcal H$.

Only now is the linear polynomial on a fixed set of coordinate vectors available.
C933 v58 permits its coefficients to depend on the tuple.
The bounded height ratios for all fixed characters admit one diagonal subsequence, and power homogeneity makes the zero-limit subgroup saturated.
An integral complementary basis gives positive limiting height ratio for every nonzero complementary character.
Two coordinate terms could collect only if their difference belonged to the zero-limit subgroup, which the pairwise bounds exclude.
Even if one coordinate is slow, its single coefficient after substitution stays nonzero.
The classification therefore gives eventual nonvanishing, contradicting the group sum.
This checks the use of (1)–(2) without assuming (A) on the original tuple.

Bounded cardinality on a subsequence would give a fixed cover by point squares.
For $k_0$ intervals of length $o(W)$ covering the original support, at least two occupied intervals remain after merging since their total length is $o(W)$.
The uncovered length forces $G\ge(W-o(W))/(k_0-1)$.
A crossing part then has $D$ comparable to $W$ and its pairs lie in at most $k_0^2$ products of the intervals, giving the excluded squares.
These subsequence arguments allow the rows, conjugates, partition, part and covers to vary throughout.

### Evidence and limits

I found the local source evidence adequate for these uses at the recorded depths.
I checked the cited Ope26u declarations at family 383, revision `0a7d702ba75db81ba09de7600adeefcd637588c1`, against the equal-field statement (J).
Taking both fields equal gives relative degree one and zero relative charge.
The constant rate $\kappa/4$ works for each fixed cost function since its value at that rate is fixed.
In the ultraproduct argument the field generated by the tuple and finitely many slow coefficients has the required evaluation laws and elementwise height bounds.
The basis tuple has determinant one and negligible penalty.
For a fixed finite list of nonzero determinants the eventual bound holds for every place assignment, allowing the maximum at each place with one penalty per selected tuple.
With weight $ef/n$ the finite step $\log p/e$ costs $\log N\mathfrak p/n$.
Replacing one column shows that logarithmic derivatives of the coordinates are slow and derivations preserve the slow subfield in that generated field.
Differentiation of a shortest relation normalized to have constant term one would then force every remaining term to have zero differential, hence to be algebraic over $\mathbb Q$ and slow, contradicting the complementary character bounds.
This is the use of (J) in the nonvanishing input.
The external comparison concerns SharpHigherABC and supplies no separate challenge comparison for (J).
I performed no Lean replay or audit of its transitive proof.

For C1028 v1, v3 and v4, C147 v293, v310 and v311 and C933 v35 and v45, the mathematical prefixes through the last prose line with one final LF reproduce the respective review digests.
For C933 v58 omitting only the three later attribution lines 755–757 in memory reproduces the byte count of 72,296 and the digest recorded in R1999.
Those lines concern a separate fourth-moment estimate.
R3296 records an unresolved older digest difference for C147 v199 against R1473.
I checked the two current arguments used here directly.
The Poisson majorant of each boundary log modulus gives bounded divided rows with squared coefficient mass at most two by Parseval, and the denominator has constant term $e^H$.
Comparison with integer Gaussian weights at parameter $1/(1+V)$ for second moment $V$ costs at most $1+\log(1+\sqrt{\pi(1+V)})$.
These checks require no historical byte identity.

The constant endpoint of Smyth's coefficient lemma lies outside the proof branch needed here.
I used Voutier's bounds for nontorsion points at statement depth.
I used the local proofs of the rational relation and unit cuts, with the attribution to Mann through Evertse.
I did not recheck Mann's original proof, Voutier's determinant and numerical choices, the classification literature behind the group inputs or every upstream proof.
The local lifting estimates later in C1028 v3 play no role here.

If $y=d^{o(1)}$, (4) gives $Dh\le Wh=d^{o(1)}$ and $n\ge d$ defeats every fixed positive field exponent at this scale.
The other range still requires a fixed number of groups before applying (J).
There is no uniform conclusion for growing lists.
The full Lehmer question concerns total positive logarithmic measure over all nonzero integer polynomials.
Failure of a uniform gap would supply shrinking records.
This argument assumes the additional corrections and cost (1).
It neither produces shrinking records nor rules them out.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v6.md#statement) | I checked all hypotheses, quantifiers and conclusions, including the conditional restriction. |
| [Finding](#finding) | [Two presentations](../../claims/Yin_C_G1028_v6.md#origin) | I checked the division of mathematical roles between the two presentations. |
| [Finding](#finding) | [Integral pair](../../claims/Yin_C_G1028_v6.md#inputs) | I checked the residues, height, pole class and simultaneous bounds (9)–(10). |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G1028_v6.md#cover) | I checked (11), simultaneous coverage and the lower bound in (2). |
| [Finding](#finding) | [Prime bound](../../claims/Yin_C_G1028_v6.md#prime) | I checked the common reduction, (12) and absorption of the prime-dependent cost. |
| [Finding](#finding) | [Minimal relation](../../claims/Yin_C_G1028_v6.md#mixed) | I checked (13)–(14), the cutoff and all mixed choices in (3). |
| [Finding](#finding) | [Span](../../claims/Yin_C_G1028_v6.md#width) | I checked the two norms, every surviving cut and all of (4). |
| [Finding](#finding) | [End gaps](../../claims/Yin_C_G1028_v6.md#radial) | I checked (5) for both signs and the two norm contributions. |
| [Finding](#finding) | [Exterior mass](../../claims/Yin_C_G1028_v6.md#mass) | I checked (6), the common set, its cardinality and both limiting cases. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G1028_v6.md#graph) | I checked arbitrary partitions, (15) and the coefficient loss in (8). |
| [Finding](#finding) | [Fixed covers](../../claims/Yin_C_G1028_v6.md#clusters) | I checked (16), field cost, collection, cardinality and both cover obstructions. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1028_v6.md#scope) | I checked the source qualifications, remaining scales and scope of the result. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the conclusion with the unrestricted total measure question only. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked all integer competitors, reciprocity and the norm descent for powers. |
| [Finding](#finding) | [C1028 v1 records](../../claims/Yin_C_G1028_v1.md#support) | I checked the strict drop and threshold assumptions used here. |
| [Finding](#finding) | [C1028 v1 poles](../../claims/Yin_C_G1028_v1.md#height) | I checked (3) for the full simple pole class over the rationals. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#orders) | I checked the invariant class and weight in (7). |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G0904_v309.md#shortening) | I checked the height parameter and exponent 36. |
| [Finding](#finding) | [C147 v303](../../claims/Yin_C_G0147_v303.md#statement) | I checked (2) for the nonempty selection by order vectors. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#rounding) | I checked (8) at the identity with both coefficient lists. |
| [Finding](#finding) | [C147 v293](../../claims/Yin_C_G0147_v293.md#upper) | I checked (5) and integrality for the same multiplier. |
| [Finding](#finding) | [Identity basis](../../claims/Yin_C_G0147_v293.md#digits) | I checked the common analytic denominator and digit bounds. |
| [Finding](#finding) | [Retained rows](../../claims/Yin_C_G0147_v293.md#rows) | I checked entropy, separation and simultaneous integral recovery. |
| [Finding](#finding) | [C147 v199 denominator](../../claims/Yin_C_G0147_v199.md#separation) | I checked the majorant and squared mass directly. |
| [Finding](#finding) | [C147 v199 entropy](../../claims/Yin_C_G0147_v199.md#entropy) | I checked the discrete Gaussian comparison directly. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the single-row cutoff (3) and minimum order after merging. |
| [Finding](#finding) | [Order comparison](../../claims/Yin_C_G0147_v311.md#comparison) | I checked the use of the same zero relations in compression. |
| [Finding](#finding) | [Integer vector](../../claims/Yin_C_G0147_v311.md#vector) | I checked linear dependence on the enlarged cutoff in v3. |
| [Finding](#finding) | [C1028 v3](../../claims/Yin_C_G1028_v3.md#statement) | I checked (3) at precision one half before common division. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G1028_v3.md#poles) | I checked the height and every retained residue. |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v3.md#rows) | I checked the simultaneous presentation and the factor in (9). |
| [Finding](#finding) | [Block residues](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the separate translation identities in the compression proof. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1028_v3.md#move) | I checked preservation of the order minima and the span budget. |
| [Finding](#finding) | [Primitive division](../../claims/Yin_C_G1028_v3.md#precision) | I checked exclusion of other poles and restoration at the same prime. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1028_v3.md#period) | I checked divisibility for each order using a fixed denominator exponent. |
| [Finding](#finding) | [Compression decision](../../claims/Yin_C_G1028_v3.md#decision-compression-at-the-same-prime) | I checked the selected support for compression and the order argument. |
| [Finding](#finding) | [C345 v204](../../claims/Yin_C_G0345_v204.md#orders) | I checked the rational all-pairs calculation with repeated root values. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#statement) | I checked the multiple, power degrees and auxiliary width parameter. |
| [Finding](#finding) | [Coset bounds](../../claims/Yin_C_G1028_v4.md#consequences) | I checked (4)–(5) and uniformity for unions with varying periods. |
| [Finding](#finding) | [Common divisor](../../claims/Yin_C_G1028_v4.md#common) | I checked the degree test and the minor surviving reduction. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G1028_v4.md#multiplicity) | I checked the distinct residue system and the root count. |
| [Finding](#finding) | [Exceptional cosets](../../claims/Yin_C_G1028_v4.md#coset) | I checked properness of the common subsum. |
| [Finding](#finding) | [Exceptional roots](../../claims/Yin_C_G1028_v4.md#norm) | I checked divisibility for all distinct exceptional points. |
| [Finding](#finding) | [Uniformity](../../claims/Yin_C_G1028_v4.md#sequence) | I checked both asymptotic thresholds and the union bound. |
| [Finding](#finding) | [Coset decision](../../claims/Yin_C_G1028_v4.md#decision-multiplicities-and-cosets) | I checked the scope of the adopted implication from (4). |
| [Finding](#finding) | [C345 v250](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the unit norm estimate for each surviving cut. |
| [Finding](#finding) | [C345 v270](../../claims/Yin_C_G0345_v270.md#statement) | I checked the measure ceiling and independent block actions. |
| [Finding](#finding) | [Block partition](../../claims/Yin_C_G0345_v270.md#partition) | I checked how the large block bound excludes linked diagonal factors. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#statement) | I checked the two alternatives for the inverse pairs. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | I checked the passage to pure alternating permutations. |
| [Finding](#finding) | [Oriented products](../../claims/Yin_C_G0345_v274.md#fields) | I checked their degree and measure before strict descent. |
| [Finding](#finding) | [C933 v58 records](../../claims/Yin_C_G0933_v58.md#records) | I checked (13) and the power condition on the tail. |
| [Finding](#finding) | [Character bound](../../claims/Yin_C_G0933_v58.md#galois) | I checked (H) on at most two labels with arbitrary integer exponents. |
| [Finding](#finding) | [Input scope](../../claims/Yin_C_G0933_v58.md#inputs) | I separated the group hypotheses from the relative Jacobian input. |
| [Finding](#finding) | [C933 v45](../../claims/Yin_C_G0933_v45.md#field) | I checked only the two-generator discriminant bound in (5). |
| [Finding](#finding) | [C933 v58 hypotheses](../../claims/Yin_C_G0933_v58.md#statement) | I checked (1)–(2) for fixed support and moving coefficients. |
| [Finding](#finding) | [Evaluation field](../../claims/Yin_C_G0933_v58.md#evaluation-field) | I checked finite generation and the differential kernel. |
| [Finding](#finding) | [Place choices](../../claims/Yin_C_G0933_v58.md#jacobians) | I checked the fixed lists, penalties and eventual quantifiers. |
| [Finding](#finding) | [Slow coefficients](../../claims/Yin_C_G0933_v58.md#slow) | I checked closure under derivations and the shortest relation. |
| [Finding](#finding) | [Collection](../../claims/Yin_C_G0933_v58.md#classification) | I checked saturation, subsequence extraction and the nonvanishing test. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and probability normalization. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation after removal of central zeros. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with the recorded boundary qualification. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked degree normalization, rational heights and the torsion criterion. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on page 169. |
| [Finding](#finding) | [Coefficient lemma](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the separate constant endpoint. |
| [Finding](#finding) | [Eve99 in ND26 U005](../literature/ND26/Yin_U005.md#nd26-u005-mann) | I checked the attribution and the ratio bound on pages 46–48. |
| [Finding](#finding) | [Len99a](../literature/Len99a/readme.md#yins-inspected-author-copy) | I checked the recorded scope of Proposition 2.3 on page 270. |
| [Finding](#finding) | [AD22](../literature/AD22/Yin_U001.md#lacunary) | I checked the sum over surviving cuts in Proposition 3.3. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked the Theorem and Corollary 2 at individual degree. |
| [Finding](#finding) | [Ope26u](../literature/Ope26u/readme.md#edition) | I checked family 383 and the recorded revision. |
| [Finding](#finding) | [Inequality (J)](../literature/Ope26u/Yin_U001.md#jacobian) | I checked the exact equal-field assumption used for nonvanishing. |
| [Finding](#finding) | [Normalization](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | I checked the fixed rate, height weights and single penalty. |
| [Finding](#finding) | [Evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | I checked the scope of the external comparison and its limits. |
| [Finding](#finding) | [RelativeJacobian.lean](../../literature/pdf/Ope26u/RelativeJacobian.lean) | I read lines 10–12 for the theorem entry and its proof input. |
| [Finding](#finding) | [Transfer-JacobianInequalities.lean](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | I read lines 42–65 for field cost and order of quantifiers. |
| [Finding](#finding) | [R1999](Yin_R_G1999_v1.md#finding) | I checked the coverage of (H), the Jacobian use and collection after restriction. |
| [Finding](#finding) | [R3296](Yin_R_G3296_v1.md#finding) | I checked the uniform coset estimate and direct inspection of both v199 passages. |
| [Finding](#finding) | [R3297](Yin_R_G3297_v1.md#finding) | I checked the coverage of varying periods and translates. |
| [Finding](#finding) | [R3298](Yin_R_G3298_v1.md#finding) | I checked the joint span and the order divisor before cancellation. |
| [Finding](#finding) | [R3299](Yin_R_G3299_v1.md#finding) | I checked the coverage of preserved residues and the restored correction. |
| [Finding](#finding) | [R3288](Yin_R_G3288_v1.md#finding) | I checked the full simple pole class and its quantitative cost. |
| [Finding](#finding) | [R3289](Yin_R_G3289_v1.md#finding) | I checked the scope of the order selection for the signed height. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | I checked coverage of the improved support bound with the same multiplier. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | I checked coverage of coefficient recovery and integrality. |
| [Finding](#finding) | [R2555](Yin_R_G2555_v1.md#finding) | I checked the minimum-order and substitution arguments. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the independent scope of norm descent at strict records. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | I checked the discriminant calculation for two integral conjugates. |
| [Finding](#finding) | [R562 v204](Yin_R_G0562_v204.md#cyclotomic-resultants) | I checked the all-pairs order argument for rational coefficients. |
| [Finding](#finding) | [R562 v250](Yin_R_G0562_v250.md#finding) | I checked the scope of the unit cut estimate. |
| [Finding](#finding) | [R562 v270](Yin_R_G0562_v270.md#finding) | I checked the independent block actions and classification limits. |
| [Finding](#finding) | [R562 v274](Yin_R_G0562_v274.md#finding) | I checked the supported lifts and least-degree descent. |
