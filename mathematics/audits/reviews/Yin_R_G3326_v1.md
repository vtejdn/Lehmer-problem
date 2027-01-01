---
author: Yin
---

# Joint height with prescribed simple poles and a varying modulus

## Finding

I found no mathematical gap in (4), the integral bound (5) or the stated implication for shrinking strict records in [C1028 v12](../../claims/Yin_C_G1028_v12.md#statement) at the source limits below.
The second alternative of (3) and the unrestricted range of moduli in (5) use the external evidence for the asymmetric height estimate.
The first alternative of (3) suffices on its own for (4).
This finding concerns the intermediate Claim only and makes no Task determination.

I completed this review for Sheng Yin at 2027-01-01T13:30 UTC as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I reviewed the entire working file `mathematics/claims/Yin_C_G1028_v12.md` at SHA-256 `04D764DFA22CE9999E9B4AAF2D5296B5D68CB1A0658920CF2E9D78CF292AD81F`.
I first reconstructed the implications from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories withheld.
The mathematical text included source qualifications and cross-references to earlier checks.
I then compared the applicable fixed decisions, selected review evidence and local source records.
I received no proof-development dialogue or author defense.
For the fourteen directly cited Claim versions, the mathematical bodies ending with one newline before the assessment histories match the SHA-256 values in their selected findings.

### Normalization and the scale of a possible failure

Removing powers of $X$ leaves the boundary moduli unchanged.
Centered Jensen adds $\log(1/|z|)$ for each interior root to the logarithm of the absolute constant term after this removal.
This gives the total root formula including the leading coefficient, with integrable singularities and zero radial correction for boundary roots.
The absolute height of each root of $P$ is $\mu/d$.
The product formula applied to a leading coefficient gives a nonnegative single-polynomial height, so $H\ge0$ even for unreduced pairs.

An unbounded deficit in (4) forces $d\to\infty$ and $k^2=e^{8H}=o(\log x)$, with $x=\log d$.
If $|a|=1$ and $\mu\le\mu_0$, v8 (2) applies with its order equal to $-1$, its integer equal to $M$ and its coefficient equal to $a/M$ at every conjugate of the same pair.
The field and all other poles are allowed there.
It gives $\log(2+\log M_0)\ll\log(2+x)+\exp(O(k))=x^{o(1)}$, which suffices for the fixed positive $\delta$ in (6).
This also works on the corresponding indices of a sequence alternating between the two alternatives.
Positive measure and irreducibility exclude torsion, so Vou96, Corollary 2 gives $\mu>2/\log^3(3d)$.

The common box argument uses one mass averaged over embeddings with total at most two.
For $\tau=c e^{-4H}$ the exterior row bound on $s$ of $2s$ independent rows would give a mean log determinant at most $-2sH+(s/2)\log(2Cc)$ after analytic division.
This contradicts the product formula lower bound $-2sH$ for sufficiently small absolute $c$.
The signed minors yield both rows on the same shift set with joint coefficient height at most $2sH$.
One can use the size of this set for $s$, since a constant quotient cannot have the prescribed poles.
Every root of $P$ is a zero of $V$ even in this presentation.
The conjugates of its coefficient row still give multiples of $P$.
Normalizing a basis of their span on pivot columns gives rational rows by uniqueness under Galois action.
For rank $p\le s$ the minors cost at most $2psH+\log(p!)$ in projective height and conversion to primitive integer length adds at most $\log s$.
Thus (7) and the stated $J_0$ hold independently of the field degree.

### The two minimality conditions and the derivative

In a minimal vanishing subsum, the suffix shifted to start at zero across a gap of length $b$ has nonzero integral norm.
Its modulus at $\gamma$ is at most $e^{J_0}\max(1,|\gamma|)^{-b}$ by using the opposite side outside the disk.
Consequently $b\mu\le dJ_0$ and the span is at most $dW_0$.
Selecting a minimally dependent subset over $\mathbb Q$ preserves this bound and keeps all original positions available for the lift.

For $t$ selected powers the conjugate evaluation matrix has rank $t-1$ by evaluation of the rational remainders modulo $P$.
The signed minors of independent rows equal the primitive relation vector times a nonzero algebraic integer, by primitivity.
Averaging over the splitting field bounds the log length by $\log(t!)+(t-1)W_0\mu\le J_1$.
Every proper nonempty subset is independent, which gives the nonvanishing in (8) and applies also to the changed coefficients in $XL'$.
As $L(0)\ne0$, differentiation removes exactly the constant position in $XL'$.
Thus $L$ has a simple zero at every root of $P$.
The norm bound for each subsum costs at most $dJ_1+dW_0\mu=dJ_2$.

Here $s,J_0,J_1,J_2\le x^{o(1)}$ and $W_0\ll x^{3+o(1)}$.
For the integer $B$ of (9), $B^{s-1}\le\sqrt M$ and $\log M\ge x^\delta$ imply both $B\ge2$ and $W_0B^{s-1}<M$ eventually.
The simultaneous approximation uses at most $s-1$ coordinates.
If all residues vanished, the exponents would be divisible by $M/\gcd(j,M)>W_0$, giving a polynomial of degree below $d$ vanishing at the corresponding power of $\alpha$.
The nonzero $L_1$ therefore has proper support and $L_1(\alpha)\ne0$.
In the ring modulo $(M,P)$ the ideal of $L_1$ is contained in the ideal of $L'$ even when $j$ is a nonunit.
The determinant bound for $L_1$ uses $\ell(L_1)\le M e^{J_1}/B$ and gives $l_M(L')\le d(\log M-\log B+J_2)$.
The floor costs at most $\log2$, and $s(J_2+\log2)=o(\log M)$ yields (9) for the actual derivative.

### Geometric multiplicities and a single line of exponents

The product of the three lifts has diameter at most $6\sqrt n R$ and nonzero image $UVX^bL$.
Its image length parameter in v9 is at most $4sH+2\log s+J_1$ by subadditivity and the separate coefficient bounds.
Hence $\log(2+J)=O(k^2)$ is available.
With $\eta=x^{-10}$ the radius in v9 has logarithm $O(\log x)$ and the covolume is at most the $n$th power of its construction bound.
In particular $\log(2+Z)=O(n\log x)=o((\log x)^{3/2})$.
Part (A) compares a single geometric divisor and controls the excess of the radical of the full product under the same map.

Fix an irreducible $A$ with $u=\operatorname{ord}_A D_0>v=\operatorname{ord}_A Q$.
For a nonzero nontorsion root $\beta$ of $A_w$ of multiplicity $j$, the presence of any other vanishing geometric factor gives order at least $j+1$ in $S_w$.
Taking the radical after substitution removes exactly one copy there.
If only $A$ vanishes there, the actual pole and the zero of $Q_w$ have orders $ju$ and $jv$ respectively, with order zero allowed for $Q_w$.
Their strict inequality excludes $\Omega$, where both orders are one.
At an extra pole, $e_\beta=ju\ge j$ includes all cancellations between the original rows.
Summing for this fixed $A$ charges the first set of roots to the radical excess and the second to (2).
Torsion roots have height zero even with repetitions.
The one-variable height sums the absolute heights of these individual roots with multiplicity, including finite contributions for nonintegral roots.
This gives $\mathcal H(A_w)\le\eta+A_0(\log x)^{-3/2}$ and (A) adds at most $\eta$.
There is no sum of (11) over the different factors.

A bounded integral functional of positive width restricts to the support difference lattice and has width at most $Z$ by additivity on products.
For rank at least two a prime above $\lceil2\log(2+Z)\rceil$ and at most twice that integer meets the threshold of C955 v1 (2).
The least eligible prime is thus at most $6\log(2+Z)$.
Multiplication by $\log(2+Z)$ gives a lower bound of $\log2/192$ and an upper bound tending to zero by (11).
Rank one and geometric irreducibility give a binomial in a primitive direction.

Choose a single occupied exponent of $\widehat V$ and use it for all directions.
The entire product in a direction with the excess multiplicities divides $\widehat V$.
In the direct sum over cosets of $\mathbb Z\gamma_i$, multiplication by that product preserves every summand.
The nonzero row on the chosen coset therefore contains the whole divisor, including coincident copies.
After shifting, its constant term and that of the divisor are nonzero, giving ordinary divisibility in (13).
Each line has a second occupied exponent and its difference from the fixed one determines the primitive direction up to sign.
This gives $t_0\le s-1$.
A bounded functional nonzero on the direction changes by at least $\deg H_i$ in absolute value between the extremes, proving $q_i\le\deg H_i\le Z$.
Reversing the direction reverses both polynomials and preserves these conclusions.

### One substitution for all roots

The integer solution of C147 v311 (6) works for the prescribed positive integer $T_0$.
Solving independent equalities by minors and varying the free coordinates on the exclusion grid costs at most $T_0(2nR_*)^{O(n)}$, including the unique-solution case.
It preserves the short kernel data, hence descends through the same saturated lattice of v9.
All support differences have representatives within the tested radius.
Small signed differences are fixed and larger distances stay above $T_0$.
Consequently positions remain distinct and each component of the union is translated as a whole in both rows, even if the order of the components changes.
The entire relation moves together since $dW_0<T_0$.
Two surviving positions on each line give $1\le T_i\le N$ after orientation.
In the logarithm of $N/d$ the costs apart from $\log(1+\log M_0)$ are $O(\log x+n\log(2nR_*))=o(x^{\delta/3})$, as needed in (14).

Fix any $\gamma$ and work over a common field containing this root and the coefficients.
The gap test follows by applying the product formula to the lower partial sum if nonzero, bounding it by the upper part at embeddings with $|\sigma\gamma|<1$.
At finite places $\gamma$ is a unit.
Thus a gap of length $b$ with nonvanishing partial sums would satisfy $b\mu/d\le h_{\rm coeff}+\log s$.
After removal of translations the block degrees are at most $sT_0$.
Integer derivative multipliers do not increase finite maxima.
For the mixed identity the archimedean multiplier is at most $2sM_0(1+sT_0)^s$, including overlaps.
Adding $\log s$ gives exactly the allowance in (16), of order at most $x^{1+o(1)}+x^{o(1)}\log M_0$ against a lower bound of order $(1+\log M_0)x^7$ on the right.

The Vandermonde matrix on occupied exponents bounds the order of either nonzero row by $s-1$ before and after the move.
At every derivative index below its order, lower derivatives of all blocks already vanish by induction.
The terms differentiating a translating monomial therefore disappear and the gap test separates the remaining translated derivatives.
An identically zero sum separates by disjoint supports.
Each block has at least the order of the full row and at least one attains it, with zero blocks assigned infinite order.
Applying this in both presentations gives the same minimum for each row.

For $l=\operatorname{ord}_\gamma V$, the numerator has order $l-1$.
In $X=\gamma e^z$ the ratio of the first nonzero Taylor coefficients is $l\theta^{l-1}U(\gamma)/\theta^l V(\gamma)=a/M$ because $e^z-1$ has linear coefficient one.
This includes $l=1$.
The product rule removes all translation derivatives in (15) by the block minima.
The mixed gap bound then makes every $a\theta^l V_j-Ml\theta^{l-1}U_j$ vanish at $\gamma$.
Translating the blocks again restores (15) with the same two exact orders.
The substitution was chosen before $\gamma$ and works for every $l$ that occurs.
No Galois invariance of the individual cancellation orders is required.

### The charge at the finite places

Gauss norms multiply by nonvanishing of products of primitive reductions.
Thus the two original presentations give the same finite quotient norm and preservation of the coefficient lists carries it to $f_*$.
Its positive logarithm is $r_{\mathfrak p}\log\mathrm N\mathfrak p$.
Subtracting the absolute polynomial height of $G$ from $H$ leaves the full sum of normalized positive finite logarithms and the embedding mean of $I(f^\sigma)$.
Both are nonnegative, giving (18) for any subset of places above $M$.

Every divisor used before substitution has nonzero image by (A).
The reduced denominator divides the image of $D_0$, and $Q_{w'}$ is a monomial times $L$.
The preserved poles are simple, so removing one $P$ yields $D_*\mid (L/P)\prod_iD_i(X^{T_i})$ over the field.
This remains valid if new common factors appear.
Locally $P D_{*,\mathfrak p}$ is primitive, so $\pi^{r_{\mathfrak p}}N_{\mathfrak p}$ is integral.
The residue identity implies that
\[
  \pi^{r_{\mathfrak p}}\big(MN_{\mathfrak p}-aXP'D_{*,\mathfrak p}\big)
\]
is integral and vanishes at all $d$ distinct roots.
After clearing a Laurent shift, monic division gives zero remainder even if $P$ splits over the coefficient field.
Modulo $(\pi^m,P)$, $M$ vanishes and $a,X$ are units by coprimality and $P(0)=\pm1$.
This gives the claimed annihilation of $\pi^{r_{\mathfrak p}}P'D_{*,\mathfrak p}$.

Primitive reductions preserve the divisibility on multiplying by a primitive local quotient.
The integral $L/P$ is primitive since $L$ is primitive.
The identity $P'(L/P)\equiv L'\pmod P$ yields the zero product with the original coefficients of $L'$.
In particular its content is retained.
For a product $AB$, the image of $R_{\mathfrak p}/BR_{\mathfrak p}$ onto $AR_{\mathfrak p}/ABR_{\mathfrak p}$ gives subadditivity.
The zero product costs $dm$, and the scalar costs $d\min(r_{\mathfrak p},m)$.
For fixed integer coefficients the diagonal valuations and the truncation level both scale by the relative ramification index.
The logarithmic weight scales by the residue degree before normalization.
Summing gives the rational Chinese remainder value in (17) and $\sum_{\mathfrak p\mid M}\omega_{\mathfrak p}m=\log M$.
These facts give (20) for every prime power simultaneously, including ramified extensions.

### Comparison with the saving

For v10 (10) the input $F=L$ has constant term, at most $s$ terms, width at most $dW_0$ and nonzero proper subsum norms bounded by $e^{dJ_2}$.
For each direction take $D=D_i$, $H=H_i$, $T=T_i$, $q=q_i$, $2\le r\le s$ and $n_r=\deg H_i\le Z$ in that estimate.
Its single rational subsum is chosen before localization in the large-period case.
When a translating constant has nonzero valuation, its primitive factor reduces to a monomial or a nonzero constant and acts invertibly.
For unit constants the exponent determinant bounds the sum of distances in valuation after removal of at most $r-1$ positions, retaining repeated roots as indexed copies.
The separated groups have at most $r-1$ members and the external sum of their scaled modules is a subquotient of the original quotient.
This explains the single factor $r-1$ on the distinguished coefficient cost even with many nearby translates.
The width and separation costs in v10 allow primes dividing $T$.

With $B_0=\lceil\exp(x^{\delta/2})\rceil$, the logarithm of $s^2ZW_0B_0^{s-1}$ is at most $x^{\delta/2+o(1)}=o(x)$ since $\delta\le1$.
Also $\log(2s^2ZN/d)\le 2x^{\delta/3}+o(x^{\delta/2})$, so division by $B_0$ absorbs this term.
After multiplication by $s^2$ the remaining fraction in the candidate is still at most $x^{-\delta/2+o(1)}$.
Each normalized directional cost is thus $o(s^{-2})$ uniformly.
There are at most $s-1$ directions, possibly none, and $sH=o(\log M)$.
Equation (20) now requires $l_M(L')\ge d\log M-o(d\log M/s)$, contradicting (9).

### The integral and the record implication

I read (5) with the standing polynomial hypotheses, including preservation of the degrees of positive powers.
The full ideal congruence makes $F$ integral, and $G=PC$ has unit leading coefficient at every finite place.
At a root of $P$ the first summand $E/(MC)$ is regular and the term $XP'/(MP)$ supplies $1/M$ in the given coordinate.
This also forces $F\ne0$.
Every remaining finite nonzero pole is torsion.
Thus one takes $\delta=1$, $A_0=0$ and the second alternative of (3).

Irreducible reciprocity and positive measure exclude the fixed points of inversion, so $g=d/2$ is integral.
For the reflected kernel $K$ in C992 v1 the centered derivative has boundary modulus $g|\Im K|$ and $\Re K\ge0$ at regular boundary points.
Hence $|1+(g/M)K|$ majorizes both one and the modulus of the centered derivative divided by $M$.
This rational function has no interior zeros or poles and its log mean is $\log(1+g/M)$ by Jensen.
Since $g/M\le1/2$ even at $M=d$, restoring the constant and applying the stated triangle inequality costs $O(1)$.
The original pair has height $\mu+\mathbb E_\sigma I(f^\sigma)$ with $\mu\le\mu_0$, proving (5) with repetitions and arbitrary coefficient fields.

A failure of the uniform gap gives strict drops of the minima over all degrees up to a bound, by coefficient finiteness at the ceiling $\log2$.
Below it, a strict minimizer is monic up to sign, has unit constant term by removal of zero roots and the root formula, and is irreducible by additivity.
Smy71 supplies reciprocity on the shrinking tail and hence constant term one.
If $E_0=\mathbb Q(\alpha^j)$ were a proper subfield of $\mathbb Q(\alpha)$, the relative norm $\xi$ of $\alpha$ would be a unit of smaller degree.
All extensions of an embedding of $E_0$ give $\alpha$ the same modulus, so $[E_0:\mathbb Q(\xi)]m(P_\xi)=\mu$ for its minimal polynomial $P_\xi$.
This contradicts strictness.
One may therefore apply the conditional construction in the last paragraph to a sequence of strict records.
An arbitrary sequence tending to zero need not itself contain records.
The proposed small-cost families would contradict the growing lower bounds, and their existence remains open.

### Source evidence and limits

I found the local source evidence sufficient at the cited depths.
Den09 supplies the Haar convention, Hay59 (1.2) supplies centered Jensen including boundary zeros, and Smy08 and BGH21 give the degree and place normalizations.
The degree factor in $h=\mu/d$ avoids the height issue recorded for Den09.
I accept Vou96 at statement depth, Hen02 for the Euclidean first minimum of the projected lattice and its dual in their real spans, and Erd32 for both prime intervals used in the directional bound.
Their underlying determinant, geometry of numbers and prime interval proofs were outside this inspection.
Smy71 applies to the monic irreducible unit with $e^\mu$ strictly below the real root greater than one of $X^3-X-1$.
The constant endpoint of its coefficient lemma is absent from that theorem's applications.

For v8 I checked the use of Nguyen-Dang, Hexagon 2612.05226v1, Theorem 2.1, p. 6, at the scope of v7 and R2337.
Subtracting the first finite orders from the height of $1/(z-1)$ leaves the mean negative logarithm at infinity plus nonnegative finite excess.
The auxiliary roots give $z\ne0,1$ by the two nonvanishing evaluations, and the second use takes distinct nonzero images.
Both integer parameters are eventually at least four.
The factor $r^{32^{18}}$ multiplies the discriminant term too.
The separate fields for the auxiliary roots and the field of a pair of conjugates admit the power basis bound of C944 v5, including nonintegral generators.
The original coefficient field has already been removed.
The substitute covering estimate in ND26 U001 suffices independently of the unchecked sharper attribution on p. 7.

The local ND26 and Ser26 U001 files and R2334 match the digests in R2337.
For Ser26 at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` the range specialization permits width $27\le32$.
The point and valuation sets precede both tests.
The first family's decay with the strict weight bound on the elimination coefficients bounds the univariate value by $e^{-t}$ on the second set.
A first coordinate of modulus greater than one would give $t>0$ and a dominant leading term of modulus at least one.
The second family can therefore test one, contradicting unitality in the proof of Lemma 2.3.
The two declarations are intermediate results outside the direct challenge targets.
I retain the reported build and external checks, export fidelity, correspondence with that release and the checkers' trusted foundations as assumptions.
J218 traces references without type checking.
I used the local inspections without rereading the publications, rebuilding the formalization, replaying kernels or independently proving Witt vanishing.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1028_v12.md#origin) | I distinguished the starting comparisons from the new argument. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1028_v12.md#statement) | I checked (1) through (4), the uniformity and both alternatives. |
| [Finding](#finding) | [Congruence](../../claims/Yin_C_G1028_v12.md#correction) | I checked the standing hypotheses, full ideal and embedding mean in (5). |
| [Finding](#finding) | [Parameters](../../claims/Yin_C_G1028_v12.md#scales) | I checked the deficit, size restriction, common box and rational descent. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G1028_v12.md#circuit) | I checked both minimality conditions, the norm bound and the saving in (9). |
| [Finding](#finding) | [Geometric factors](../../claims/Yin_C_G1028_v12.md#directions) | I checked (10) through (13), including repeated poles and divisibility on one line. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G1028_v12.md#move) | I checked the common quotient, signed differences, span and orientation. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G1028_v12.md#orders) | I checked (15) and (16) with a separate order at each conjugate. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G1028_v12.md#lengths) | I checked (17) through (20), primitive normalization and derivative content. |
| [Finding](#finding) | [Summation](../../claims/Yin_C_G1028_v12.md#sum) | I checked the hypotheses of v10 and the uniform comparison with (9). |
| [Finding](#finding) | [Circle integral](../../claims/Yin_C_G1028_v12.md#application) | I checked the residue sign, torsion poles and the endpoint at equality of modulus and degree. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v12.md#limits) | I checked the verification assumptions and the conditional consequence for strict records. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked extension weights, Gauss norms and the pair decomposition (7). |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the joint support and height at the actual pair height. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and (6) on the denominator alone. |
| [Finding](#finding) | [C1028 v11 width](../../claims/Yin_C_G1028_v11.md#width) | I checked the gap norm and the finite determinant comparison (5). |
| [Finding](#finding) | [C1028 v11 minors](../../claims/Yin_C_G1028_v11.md#derivative) | I checked (7) and the approximation before passage to the derivative of the minimal polynomial. |
| [Finding](#finding) | [C1028 v9 comparison](../../claims/Yin_C_G1028_v9.md#statement) | I checked both parts of (A) and the specialization bound (4). |
| [Finding](#finding) | [C1028 v9 heights](../../claims/Yin_C_G1028_v9.md#heights) | I checked the finite terms and the root sum for one geometric factor. |
| [Finding](#finding) | [C1028 v9 sizes](../../claims/Yin_C_G1028_v9.md#size) | I checked the product diameter and the radius and width parameters. |
| [Finding](#finding) | [C1028 v9 poles](../../claims/Yin_C_G1028_v9.md#poles) | I checked which multiplicities pass to the radical excess and the extension under (2). |
| [Finding](#finding) | [C1028 v9 lines](../../claims/Yin_C_G1028_v9.md#directions) | I checked the integral functionals, line count and incidence. |
| [Finding](#finding) | [C955 v1](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) on the support difference lattice with positive integral width. |
| [Finding](#finding) | [C147 v311](../../claims/Yin_C_G0147_v311.md#vector) | I checked (6) for the actual radius and cutoff, including full rank. |
| [Finding](#finding) | [C1028 v3 move](../../claims/Yin_C_G1028_v3.md#move) | I checked the simultaneous preservation conditions in (12). |
| [Finding](#finding) | [C1028 v3 blocks](../../claims/Yin_C_G1028_v3.md#blocks) | I checked the block method and the new mixed derivative argument over the given field. |
| [Finding](#finding) | [C904 v286](../../claims/Yin_C_G0904_v286.md#cut) | I checked the gap threshold for unit roots with arbitrary algebraic coefficients. |
| [Finding](#finding) | [C1028 v10 global](../../claims/Yin_C_G1028_v10.md#global) | I checked the weighted length, extension and both branches of (10). |
| [Finding](#finding) | [C1028 v10 subsum](../../claims/Yin_C_G1028_v10.md#approximation) | I checked the common coefficient and the removal of nonunit translations. |
| [Finding](#finding) | [C1028 v10 modules](../../claims/Yin_C_G1028_v10.md#separation) | I checked how the subquotient controls the cost across nearby groups. |
| [Finding](#finding) | [C1028 v8 size](../../claims/Yin_C_G1028_v8.md#statement) | I checked (2) for common reciprocal coefficients of either sign and order minus one. |
| [Finding](#finding) | [C1028 v8 fields](../../claims/Yin_C_G1028_v8.md#inputs) | I checked the asymmetric input and relative discriminant term. |
| [Finding](#finding) | [C1028 v8 integral](../../claims/Yin_C_G1028_v8.md#application) | I checked the circle comparison and its extension to the full modulus range. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel, real part and Jensen majorant. |
| [Finding](#finding) | [C1028 v7 context](../../claims/Yin_C_G1028_v7.md#statement) | I compared the earlier prime and integer hypotheses for context only. |
| [Finding](#finding) | [C1028 v7 excess](../../claims/Yin_C_G1028_v7.md#excess) | I checked the conversion to the archimedean mean in (2). |
| [Finding](#finding) | [C1028 v7 sources](../../claims/Yin_C_G1028_v7.md#sources) | I checked the verification limits inherited via v8. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked strict minima over all integer polynomials and the norm descent. |
| [Finding](#finding) | [C1028 v1](../../claims/Yin_C_G1028_v1.md#support) | I checked the opening record argument for every positive power. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked the exterior mass bound used for the common shifts. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#rows) | I checked triangular division and both determinant bounds. |
| [Finding](#finding) | [C944 v5](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for power bases over the auxiliary fields. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithm. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) with zeros at the center removed and boundary zeros allowed. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor and the heights of nonintegral roots. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer ideal order and absolute residue norm. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at statement depth for the individual nontorsion unit. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean specialization used in v9. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the prime interval and the composite upper endpoint. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | I checked the strict multiplicative threshold on records. |
| [Finding](#finding) | [Smy71 endpoint](../literature/Smy71/Yin_U001.md#smy71-coefficient-lemma) | I checked the scope of the constant case. |
| [Finding](#finding) | [ND26](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the field uniformity and exponent in Theorem 2.1. |
| [Finding](#finding) | [ND26 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the scope of the sufficient replacement estimate. |
| [Finding](#finding) | [ND26 Witt steps](../literature/ND26/Yin_U001.md#witt) | I checked the order and purpose of the two tests. |
| [Finding](#finding) | [ND26 conclusion](../literature/ND26/Yin_U001.md#conclusion) | I checked the small height and bounded parameter cases. |
| [Finding](#finding) | [Ser26 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the range specialization for arbitrary field degree. |
| [Finding](#finding) | [Ser26 chain](../literature/Ser26/Yin_U001.md#chain) | I checked the common point, prior valuation sets and decay. |
| [Finding](#finding) | [Ser26 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the limits of the reported kernel and export evidence. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the scope of the export comparison for the two declarations. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the scope of the external theorem and its reliance on R2334. |
