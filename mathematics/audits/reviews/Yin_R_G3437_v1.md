---
author: Yin
---
# Counting scalars and their local values at powers of one small unit

## Finding

At 2027-01-01T19:52 UTC I found no mathematical gap in the full [C1028 v25 argument](../../claims/Yin_C_G1028_v25.md#statement) on its stated domain.
Both counts are simultaneous over the allowed points and coefficient fields for each fixed $\alpha$.
The phrase “all integral powers” in the corollary means all **nonzero** integral powers, as required by $\mathcal P_\alpha$ and the preceding height condition.
At the excluded point $\alpha^0=1$, the pair $X^m-1,X^n-1$ would give every positive rational $m/n$ with joint torus height at most $\log 2$.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I reviewed the entire 23,554-byte working file `mathematics/claims/Yin_C_G1028_v25.md` at SHA-256 `D925523275B7461B603F1C84571CD3C60E5922FCCF09381AEF5AC3F67DB51576`.
I received the fixed input, scope, mathematical questions and startup facts without proposer dialogue or defenses.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited Claims with assessment histories and selectors withheld.
I then checked the selected input decisions, local source records and applicable earlier findings at the interfaces below.
This review concerns an intermediate Claim and makes no Task determination.

### Counting on one vector

Let $l$ be the length of $z$ and choose one presentation for each scalar.
The kernel of evaluation on $z$ has dimension $l-1$ over the algebraic numbers.
A basis from the rows $w_c$ therefore has size $r\le l-1$ even for an initially infinite set.
The row $b_c$ evaluates to a nonzero number, so adjoining it gives a nonzero minor of size $r+1$.
In that minor the last row $a_c=w_c+cb_c$ gives exactly $c$ times the original determinant.
Expansion in the first $r$ rows gives (5) with a nonzero denominator, also for $r=0$ and for a scalar used in the basis.

Each signed minor uses one row from each of $r+1$ pairs.
Bounding all of them together by the product of the joint local maxima costs an additional factor of at most $k!$ at infinity.
This gives height at most $kW+\log(k!)$ before descent.
There are $2^{r+1}\le 2^k$ coordinates.
The conjugates fixing $K=\mathbb Q(c_1,\ldots,c_r,c)$ obey the same first equation because every subset product and $c$ lie in $K$.
Their span is invariant, and projection to any nonsingular set of pivot columns is an isomorphism on this span.
The unique inverse images of the coordinate vectors are fixed over $K$.
The denominator functional is nonzero on the span, hence nonzero on some such row.
Clearing its common pivot determinant gives signed maximal minors and zeros.
For rank $p\le 2^k$ this costs at most $p(kW+\log(k!))+\log(p!)\le V_*$ in projective height.

After division by any nonzero entry each coordinate has height at most $V_*$ and degree at most $[K:\mathbb Q]\le q^{r+1}\le D_*$.
For degree $j\le D_*$ the primitive polynomial has coefficients bounded by $2^j e^{jV_*}$ by expansion, including its leading coefficient.
There are at most $(2\lfloor 2^j e^{jV_*}\rfloor+1)^{j+1}$ such integer lists and at most $j$ roots per nonzero polynomial.
Allowing zero and taking at most $2^k$ coordinates still gives $\exp(O_{k,q}(1+W))$ tuples over all fields together.
With the reference scalars fixed, the nonzero denominator in (5) determines the value uniquely from the tuple.
This proves (4) without bounding the heights of the reference scalars or $z$.

### Separation at one place

A nonzero ratio of two tuple entries has height at most $V_*$ by restriction to the pair.
At a prime above $p$ with ramification index $e$ and residue degree $f$, the logarithm extending the rational one is $-\operatorname{ord}(x)\log(p)/e$.
Weighting by $ef$ recovers the ideal norm formula.
Restriction of the chosen place to the small field $K$ gives weight at least $1/D_*$ in the absolute height, also at infinity.
Applying the height bound to the ratio and its inverse bounds the absolute local logarithm by $D_*V_*$ regardless of the larger field in use.

Suppose that for a list of $k$ scalar logarithms the sums on any two different subsets of indices differ by more than $L_*$, including comparisons with the empty subset.
Take the first dependent row, allowing a zero first row.
Its predecessors are independent, and the same minor calculation uses only this prefix.
The nonzero summands are labelled by different subsets according to whether the last scalar occurs.
The denominator ensures a nonzero summand.
Among nonzero summands the one with largest subset sum exceeds each other one in modulus by a factor greater than $\exp(L_*-D_*V_*)>2^k$.
There are at most $2^k$ terms, so their sum cannot vanish at the chosen place.
A maximal list with this subset separation thus has at most $k-1$ members.
A collision upon adjoining another value must involve the new entry on exactly one side, since a shared entry cancels.
This gives at most $3^{k-1}$ centers with radius $L_*$, including center zero for an empty list.
The argument allows $W=0$, repeated local values and vectors of length one.

### Good automorphisms in each stabilizer

For a unit, the sums of positive and negative logarithms agree in absolute value.
Thus $\|f\|_1=2h(\alpha)>0$ and the two signed translation errors have norms twice the quotient and product heights in (7).
For $q=1$ the stabilizer is $G$.
In v24, failure of the half-height bound gives a sign character with nonzero signed average.
The ordinary average vanishes, so the character is nontrivial and its kernel product uses exactly $d/2$ distinct images.
The kernel fixes the product $z$, whose image logarithms are $d/2$ times the signed average.
It is therefore a nontorsion unit of degree at most two with $2h(z)\le\mu$.
Rational units are torsion.
For the larger modulus $r>1$ the integral trace gives $r-r^{-1}\ge1$ at norm $-1$ or $r+r^{-1}\ge3$ at norm one.
A nonreal quadratic pair would have height zero.
Thus $2h(z)=\log r\ge\log((1+\sqrt5)/2)$, contradicting (1).
The conjugate supplied by v24 occurs in every finite Galois field under consideration.

For $q>1$ use $U=\operatorname{Stab}_G(c)$, of index at most $q$.
If every element fails the half-height bound, each translate has distance less than $\|f\|_1/2$ from a unique signed copy.
The composed error is less than $\|f\|_1$, so an inconsistent product sign would force the distance $2\|f\|_1$ to be less than $3\|f\|_1/2$.
The character is trivial on the stabilizer of $\alpha$ in $U$, and its signed average differs from $f$ by less than half its norm.
Equal fiber sizes therefore identify the logarithms of the signed product over distinct images with that nonzero average times the orbit size.
The kernel permutes the factors with their signs, so the product is a nontorsion unit of degree $m\le 2q$ and height at most $d h(\alpha)$, even for the trivial character.

For any nontorsion unit of degree $m$ and height $h$, (SC17) and (SC20) give $1/10\le m\sum_i\ell_i^2\le 2m^3h^2$, since each sign contributes total absolute logarithm $mh$.
The ordinary norm descent in C855 v2 multiplies the square sum by $e/f$ and the degree by $1/(ef)$ with its notation, so the endpoint bound applies at the original degree.
Consequently $h\ge1/(\sqrt{20}m^{3/2})$, contradicting the second range of (1) for the signed product.
No power stability of the input is needed.

In both ranges let $E$ be the elements of $U$ failing (7).
If $2|E|>|U|$, each translate $uE$ meets $E$, so $U=EE^{-1}$.
Inversion preserves the best signed error and composition of two errors below $\|f\|_1/4$ gives one below $\|f\|_1/2$.
This contradicts the preceding existence result and leaves at least $|G|/(2q)$ good elements fixing each scalar.
Equality at either separation threshold is allowed.

### Powers and the cost of common zeros

For a finite sample take one witness per scalar and a common multiple $m$ of their positive denominators $b$.
For $\delta^m=\alpha$, the quotient $\gamma/\delta^{am/b}$ has $b$th power one, including when $a<0$.
All the points and $\delta$ are units by their finite valuations.
All witnesses fit in one finite normal closure.
The stabilizer argument applies in this enlarged group.

For the leading term case, $T_0h(\gamma)\ge10^4 k^2 D^2$ and
$$
 \log(1+kT_0)\le\log(2\cdot10^4)+3\log k+2\log D+\lambda\le20kD .
$$
Here $D\ge1$, $J,\lambda\le D$ and $k\ge2$, so the claimed strict cut inequality holds even at $h(\gamma)=e^{-\lambda}$.
For a vanishing weighted sum let a nonzero prefix equal the negative of its suffix at a cut $u<v$.
Using the prefix at expanding embeddings and suffix at contracting ones gives an average exponent contribution $(u-v)h(\gamma)$, also for negative exponents.
At finite places only the coefficient maximum remains.
For offset multipliers of order below $k$ the width bound $kT_0$ gives
$$
 0\le J+k\log(1+kT_0)+\log k-(v-u)h(\gamma)<0
$$
by the product formula.
Hence a vanishing offset sum vanishes separately on each block.

For $r$ distinct exponents the determinant of their powers of orders $0,\ldots,r-1$ is a product of nonzero differences.
Multiplying the coefficient columns by the corresponding nonzero powers of $\gamma$ preserves this rank.
Each order is therefore smaller than the number of terms in its polynomial.
Expanding powers of each exponent about its block origin kills the lower offset moments by induction, beginning with multiplier one.
At the first nonzero order the total remains unchanged, even if some offset terms disappear.
For orders $i,j$ of $U,V$ the coordinate $X=\gamma(1+t)$ gives $\theta=(1+t)d/dt$, hence the leading quotient is $j!\theta^i U(\gamma)/(i!\theta^j V(\gamma))$.
The integer factors cost at most $\log(k!)$ jointly.
Multiplying the denominator by $\beta$ then gives height at most $J+k\log(1+kT_0)+\log(k!)+B$.
For ordinary nonvanishing rows the cost is at most $J+B$.
Only after this evaluation step is the variable replaced by $\zeta X^s$, so there is no derivative factor involving $s$.
The nonzero exponent preserves distinct terms, and torsion factors have modulus one everywhere.

### Uniform lists of vectors

For good $g$, taking $m$th powers scales both heights for $\delta,g\delta$ by $m$, proving (7) relative to $h(\delta)$.
Set $M=\max(|u|,|v|)$ and $t=M-\min(|u|,|v|)$.
The reverse triangle inequality gives $t h(\delta)$ as a lower bound for the mixed power height.
Grouping the common powers with either sign gives the second bound $((M-t)/4-t)h(\delta)$.
Their maximum is at least $M h(\delta)/9$, with equality of the two bounds at $t=M/9$.
This includes zero exponents, proves rank two and bounds the first projection on the entire group by a factor of nine.

I checked the recursion in v24 for a minimal relation of length $l$ in a group $\Lambda$ of rank at most $r$.
Length two uses the coefficient ratio.
For $n=l-1\ge2$ division by the last term places $X$ in $\Lambda^n$ of rank at most $nr$, with $Z_i=-a_i/a_l$ and $h_{\rm aff}(Z)=h_{\rm pr}(a)$.
Above the perturbation threshold each group ratio has height at most $h_{\rm aff}(X)<(8n)^{6n^3}h_{\rm pr}(a)$.
Otherwise AV09 covers all products $XZ$ at once by at most $(8n)^{6n^3(n+nr)}$ proper linear subspaces.
For each fixed containing hyperplane take $b_l=0$ and $b_u\ne0$.
Subtracting the multiples $0,b_u$ of the original relation gives two proper supports, and adjoining the nonzero factors $b_i-c$ for each choice costs at most $l$ generators.
The remaining coefficient sublists have height at most the original height.
On each connected component both shortened sums vanish, so subtraction forces the original sum there to vanish.
Minimality gives connectivity.
The two partitions give at most $l^{2l}$ choices and at most $2l$ shorter pieces, with paths of at most $l-1$ edges.
These bounds fit (9) of v24.
Nearest group entries exist by bounded height finiteness in the field of the generators and the chosen entry, using the identity as an initial competitor.
The actual ratio is also a competitor, so replacement costs at most a factor of two, including at zero height.

Fix $g$ and restrict to the scalars it fixes.
Conjugating (8) preserves the scalar and gives a nonzero conjugate denominator even when $g$ moves the coefficients.
With $J'$ the joint coefficient height in (8), the labelled product difference has at most $L=k^2$ terms and projective coefficient height at most $2J'$.
The error on a minimal part in the group is therefore at most $4D_LJ'$ and after projection at most $36D_LJ'$.
Coincident powers remain separate labels.
Restricting the first indices to a component keeps complete parts with the entire conjugate factors.
Some component has nonzero denominator because the component denominators sum to $B_0(\delta)\ne0$.
It gives the original ratio, and a path from a fixed vertex costs at most $36kD_LJ'$ per vertex.
Absorbing all errors permits $W=(1+36k^2D_L)J'$, or a common upper bound of order $O_k(D)$.
The two term counts, partitions, arrays and component choices give at most $k^3L^L C_L(2)^L=P_k$ vectors.
These choices depend on the fixed pair of images and the labels, with a bound independent of the witness exponents, fields, heights of the covering forms and sample size.

### Counting across fields and places

Counting incidences with $g$ gives at most $2qP_k\exp(O_{k,q}(1+W))$ distinct scalars in each finite sample.
The bound is independent of the normal closure, so it holds on the whole set and gives (3) since $D\ge1$.

For a finite selection of local values first choose their scalars and places, then a common normal closure and one fixed place on it.
Prime extension follows from injectivity and integrality of the inclusion of rings of integers.
Distinct primes above $p$ are maximal and pairwise comaximal.
For two disjoint orbits the product of the primes of the second orbit is comaximal with any prime of the first.
Thus an algebraic integer can be chosen congruent to zero at that first prime and to one at every prime of the second orbit.
Its group norm is a rational integer zero modulo $p$ at the first prime and one modulo $p$ at the second, an impossibility.
Thus all these normalized absolute values are obtained by conjugation, also at ramified primes.
At infinity the embeddings give the same conclusion.

For each selected value choose one conjugate realizing it at the fixed place.
At least $|G|/q$ maps $s$ send the scalar to that conjugate by the orbit bound.
Each can be paired with every good $g$ fixing the scalar, giving at least $|G|^2/(2q^2)$ pairs for that value.
For a fixed ordered pair $(g,s)$ one uses the list for $g$ and the single place composed with $s$.
Even if the same scalar occurs several times, this pair assigns it only one value.
Each list vector thus contributes at most $3^{k-1}$ values separated by more than $2L_*$.
Dividing the incidence bound by $|G|^2/(2q^2)$ gives at most $2q^2P_k3^{k-1}$ separated values.
Maximality gives covering intervals of length $4L_*$.
At $p$ each contains at most $1+\lfloor4L_*/\log p\rfloor$ points of the rational logarithm lattice, whatever its location.

### Joint height, examples and scope

Since $0<h(\alpha)<1$, the choice $\lambda=\log(1/h(\alpha))$ is nonnegative and at most $\tfrac12\log20+\tfrac32\log d$.
Every nonzero integral power qualifies by height homogeneity, including when its degree drops.
In C904 v284 the first independent rows undergo a triangular transformation with diagonal $e^{-L_\sigma}$.
The product formula bounds the average log modulus of a transformed nonzero maximal minor below by $-pT$ for rank $p$.
Full column rank would give at least a quarter of the rows with mean squared norm at most $\epsilon$, yielding at most $p(\log(\epsilon)/8+\log(2)/2)<-p(H+1)$.
The resulting dependence gives a cofactor relation $FV=GU$ over the given field with at most $p+1\le2|S|\le N(H)$ terms.
The vector of minors has projective height at most $pT$, so the joint coefficient height is at most $N(H)(H+1)$.
A common monomial shift handles negative exponents.
Equality as rational functions preserves the leading term at every nonzero point, including a common zero of the new pair.
With $H$ fixed this absorbs the new coefficient and term bounds into the constants for $1+B+\lambda$.
The ordinary value estimate without $\lambda$ requires nonvanishing sparse witnesses.

In the example, $(1+t)^m-1$ and $(1+t)^n-1$ have first coefficients $m,n$.
The joint finite maxima are one, and the averaged logarithm of the archimedean maxima is $\max(m,n)h(\gamma)$, so $B=0$ with $\beta=1$ and $J\le1$ for the four terms.
The circle estimate adds at most $\log 2$.
The extra denominator factor equals $t$ in this coordinate and yields the same coefficient at a simple pole.
It leaves at most six terms and increases the height bounds by at most $\log 2+h(\gamma)$, including the merged coefficient for $n=1$.

The discarded pairs number at most $N^2(1/4+\int_2^\infty x^{-2}\,dx)=3N^2/4$.
Reduced pairs give distinct values, and taking a power of $p$ on either side against one realizes every asserted valuation for $N\ge1$.
For $N=0$ there is no pair to test.
At $\gamma=\alpha$ we have $N=\lfloor d/\mu\rfloor$.
The Salem family in C345 v286 has degree $60h$ with unique exterior root between one and the root $\theta$ of $X^3-X-1$ above one.
The cubic is increasing there and positive at the golden ratio, so the family meets (1) for $q=1$.
This verifies growth at least of order $\log d$ for the logarithmic count and each fixed prime count.
Taking $b$th roots of a fixed admissible $\alpha$ gives height $h(\alpha)/b$, hence enough room for every prescribed positive pair when the cutoff is removed.

For C1036 v11 the prescribed denominator divided by $t$ tends to $\alpha^L-1$ and the numerator tends to $(\alpha^L-1)/M$.
Thus the scalar is $1/M$ with multiplier one.
At bounded joint height in the common unit range, injectivity in $M$ and division of the logarithms by $\log p$ give the claimed polynomial count and intervals for the exponents.
The interpolation condition prescribes the auxiliary denominator $X^L-1$ and allows cancellations.
The common zero example supplies no such interpolation family, and the count establishes no supply of distinct witnesses on shrinking records.

### Source evidence

I found the local source evidence sufficient for the uses checked here.
I used the recorded statements in Mil22, Kea Books 2022, Propositions 2.7 and 3.2, Theorem 3.10 and Remark 3.14, for finite splitting fields, fixed fields and orbits.
Smy08, arXiv v2, pages 322–327, supplies the primitive polynomial convention, and The26b, Stacks Tag 00GQ, Lemma 10.36.17, supplies lying over.
I accepted AV09, Torino author-final edition, internal pages 1 and 25, (6.23) and Theorem 6.1, at the recorded statement scope with the initial coordinate one and the rank of the product group.
I used the cited local inspections without a new reading of private originals or a new proof audit of the external theorems.

I checked the selected proved decisions and the corresponding review scopes of the seven input Claims.
Through the last prose newline before the assessments, the bodies of C1028 v24, C1036 v7, C904 v309, C904 v284 and C1036 v11 match the working digests in the respective findings below.
For C855 v2 and C345 v286 I checked the statements and relevant arguments against the adopted findings at their fixed locators.
I relied on the reviewed square norm bound, sparse representation and Salem family at those scopes without repeating their full antecedent proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G1028_v25.md#origin) | I checked how the comparison with v24 differs from the count of distinct scalars. |
| [Finding](#finding) | [C1028 v25](../../claims/Yin_C_G1028_v25.md#statement) | I checked (1) through (3), the domain of powers, both height regimes and all corollaries. |
| [Finding](#finding) | [Fixed vector](../../claims/Yin_C_G1028_v25.md#vector) | I checked (4) through (6), the surviving denominator, pivot heights and the uniform tuple count. |
| [Finding](#finding) | [Local intervals](../../claims/Yin_C_G1028_v25.md#places) | I checked the weight in the descended field, dominance and the maximal subset argument. |
| [Finding](#finding) | [Good elements](../../claims/Yin_C_G1028_v25.md#images) | I checked both thresholds in (1), the signed product and the proportion in each stabilizer. |
| [Finding](#finding) | [Varying points](../../claims/Yin_C_G1028_v25.md#powers) | I checked the common root, offset orders, (8), mixed powers and the vector list for each good element. |
| [Finding](#finding) | [All fields and places](../../claims/Yin_C_G1028_v25.md#count) | I checked the two incidence counts, all extensions, the rational lattice and both changes of parameters. |
| [Finding](#finding) | [Common zeros](../../claims/Yin_C_G1028_v25.md#example) | I checked orders, heights, pair counts, prime valuations, simple poles and realizability. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G1028_v25.md#limits) | I checked the scope of the consequences for distinct moduli and the remaining existence question. |
| [Finding](#finding) | [C1028 v24](../../claims/Yin_C_G1028_v24.md#statement) | I checked the joint heights, Laurent coordinate and the earlier separated height comparison. |
| [Finding](#finding) | [Two images](../../claims/Yin_C_G1028_v24.md#pair) | I checked (6) in the rational case and the quadratic threshold. |
| [Finding](#finding) | [Minimal relations](../../claims/Yin_C_G1028_v24.md#cover) | I checked (8) through (10), both eliminations, rank costs, connectivity and approximation inside the group. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G1028_v24.md#values) | I checked (11) through (14), the labelled graph and the size of the common list after changing the projection cost. |
| [Finding](#finding) | [Euler derivatives](../../claims/Yin_C_G1028_v24.md#derivatives) | I checked the gap argument, offset induction and factorials with the new cutoff. |
| [Finding](#finding) | [C1036 v7](../../claims/Yin_C_G1036_v7.md#places) | I checked the local degree weights, product formula and extension invariance. |
| [Finding](#finding) | [C904 v309](../../claims/Yin_C_G0904_v309.md#descent) | I checked the minors in (5) and pivot normalization over the field of the chosen scalars. |
| [Finding](#finding) | [C855 v2](../../claims/Yin_C_G0855_v2.md#statement) | I checked the domain of the unconditional raw norm bound in part A. |
| [Finding](#finding) | [Unit norm](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | I checked the normalization in (SC17) with all embeddings. |
| [Finding](#finding) | [Norm descent](../../claims/Yin_C_G0855_v2.md#the-exact-square-norm-change-in-c231s-descent) | I checked the actual degree factors in (SC18) and (SC19). |
| [Finding](#finding) | [Unit bound](../../claims/Yin_C_G0855_v2.md#reciprocal-and-nonreciprocal-endpoints) | I checked the scope of (SC20) for both the signed product and the original unit. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked (1) through (3) for a pair over an arbitrary number field with common factors. |
| [Finding](#finding) | [Initial rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the transformation of minors and the product formula bound. |
| [Finding](#finding) | [Common translates](../../claims/Yin_C_G0904_v284.md#translates) | I checked the full rank contradiction and sizes of the two cofactor rows. |
| [Finding](#finding) | [C345 v286](../../claims/Yin_C_G0345_v286.md#statement) | I checked the degree and measure for the unbounded family in the rational range. |
| [Finding](#finding) | [Salem factor](../../claims/Yin_C_G0345_v286.md#salem) | I checked the degree after removal of the cyclotomic factors and the exterior root interval. |
| [Finding](#finding) | [C1036 v11 context](../../claims/Yin_C_G1036_v11.md#origin) | I checked the prescribed auxiliary denominator and the scope of possible cancellation. |
| [Finding](#finding) | [C1036 v11](../../claims/Yin_C_G1036_v11.md#statement) | I checked the exact order setting and the required integral value at the original unit. |
| [Finding](#finding) | [Coefficient of the pole](../../claims/Yin_C_G1036_v11.md#heights) | I checked the Laurent coordinate, the scalar and the joint height convention. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the recorded fixed field and orbit statements for both Galois constructions. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the leading coefficient, all local weights and the fixed degree finiteness estimate. |
| [Finding](#finding) | [The26b U002](../literature/The26b/Yin_U002.md#the26b-u002) | I checked the integral inclusions for the two uses of lying over. |
| [Finding](#finding) | [AV09 U001](../literature/AV09/Yin_U001.md#conic-cover) | I checked the simultaneous cover, affine height, threshold and subspace count in Theorem 6.1. |
| [Finding](#finding) | [AV09 edition](../literature/AV09/readme.md#torino) | I checked the edition and internal page correspondence for the conic neighborhood theorem. |
| [Finding](#finding) | [R3432](Yin_R_G3432_v1.md#finding) | I checked the v24 binding and the recorded verification of the Torino statement. |
| [Finding](#finding) | [R3433](Yin_R_G3433_v1.md#finding) | I checked the v24 coverage of separation, recursion, projection and offset derivatives. |
| [Finding](#finding) | [R3417](Yin_R_G3417_v1.md#finding) | I checked the v7 coverage of place weights under field extension. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the v309 coverage of pivot minors and their heights. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | I checked the coverage of the original degree unit bound and both descent endpoints. |
| [Finding](#finding) | [R2221](Yin_R_G2221_v1.md#finding) | I checked coverage of the common translates and the bounds uniform in the field. |
| [Finding](#finding) | [R562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | I checked the coverage of the exact irreducible family and its Salem signature. |
| [Finding](#finding) | [R3423](Yin_R_G3423_v1.md#finding) | I checked the coverage of the coefficient at the original pole and cancellation at auxiliary points. |
