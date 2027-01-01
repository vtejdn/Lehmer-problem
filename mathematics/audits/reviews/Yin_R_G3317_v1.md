---
author: Yin
---

# Leading coefficients on a small orbit over arbitrary number fields

## Finding

I found no mathematical gap in (2), its consequence (3) or the congruence application (4) of [C1028 v8](../../claims/Yin_C_G1028_v8.md#statement) at the source limits below.
The estimate is uniform in the coefficient field, the other poles, the order in (1) and the span of the Laurent supports.
It assumes a common signed integer or reciprocal leading coefficient on the entire orbit.
It gives no construction of corrections of small cost and no verdict on either Task.

I completed this review for Sheng Yin at 2027-01-01T12:58 UTC as a delegated Codex reviewer in a fresh isolated context.
Sheng Yin is the human author of this record.
I had no role in developing or repairing the proof.
I checked the entire working candidate at SHA-256 `54793C1D7428E270EAC0F32055B1DD2BAD29F59F351B130A14F89DAEDFF9D2E6`.
I received the fixed input, the mathematical questions and the scope of the delegation.
I first formed my findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment sections withheld.
Those bodies contain references to the limits of the external evidence.
I opened the input decisions, source records and earlier findings only after this first assessment.
I used no development dialogue or author defense.

### Normalizations and the integer relation

The logarithmic integral uses probability arclength and includes the log modulus of the leading coefficient.
Removing a power of the variable before applying centered Jensen accounts for zeros at zero, and boundary zeros have integrable logarithms and zero radial weight.
For a prime of ramification index $e$ and residue degree $f$ above $p$, the logarithm in the finite sum is $-f\operatorname{ord}_{\mathfrak p}(z)\log p$, which incorporates the local degree $ef$.
The relative local degrees sum to the extension degree above each prime, and the same number of extensions occurs for each complex embedding.
These weights give the product formula and preserve both heights under extension.
The leading coefficient of either member gives $H\ge0$.
For the unit, $h=\mu/d$ and the means of $\log^+|\gamma|$ and $\log^-|\gamma|$ over the conjugates both equal $h$.
The coefficient bound in degrees at most ten gives a finite set below measure one and $X-2$ supplies a positive example, so the strict choice of $\mu_0$ is possible.

Failure of an absolute constant in (5) gives a sequence along which the ratio of the two sides tends to infinity and hence (6), even if the degrees stay bounded.
A partition into minimal zero sums must have a mixed part since the full $A$ has nonzero value.
Keeping the two labels at a common exponent preserves this argument.
Every nonempty selection from just one row of that part is proper, so irreducibility excludes its vanishing anywhere on the orbit.
The unit makes the selected $A(\alpha)$ integral even at negative exponents.
After a monomial shift the absolute norm of $B(\alpha)$ is at least $m^d$ and at most $\exp(dJ+W\mu)$.
At each positive gap the normalized suffix has nonzero integral norm, with the prefix saving $(b-a)\mu$ in its log bound at the exterior roots.
Thus the gap costs at most $(x+J)/h$ and (7) follows by summation.
Coincident exponents add no gaps, and zero diameter is excluded eventually by $x-J>0$.

### Growing scales and the auxiliary roots

The counting bound uses only the number of possible vectors, so collisions and arbitrary generator sizes cause no loss.
We have $\log q=O(k^2)=o(\log S_0)$ and $e^{20k}L/\log x=L^{-9}$.
Since $10^{2n+1}(k+1)^3=O(e^{20k})$, all the scales through $S_{2n+1}$ are $x^{o(1)}$.
This also holds for $D,J,q$ and fixed powers of these quantities, including powers with exponent $a_*=32^{18}$.

Subtracting one exponent removes the translation and doubles the vector radius at most.
The half-open cubes give a common $T\le M_0^n$ for the generators, hence error at most $2nR/M_0\le\eta$ for each normalized row exponent.
Here $\log T=O(n(\log(2nR)+a_*\log S_0))=o(\log x)$, with the dimension $n$ in the bound even when the row has many more terms.
Since $W\ge x-J$ and $T^2/\eta=x^{o(1)}$, the rounding cost $T/2$ fits inside $\eta W/T$.
This proves the residual bound, $M_1\ge1$ and $TM_1\le2W$ eventually.

The indices with $b_i=0$ give a nonempty subsum with $r_i=e_i$, so $U(0)\ne0$.
Also $U(\alpha^{M_1})=A_0(\alpha)\ne0$.
The coefficients are integral and the embedding average of the log length is bounded by $H_1$ using the mean $2h$ of the absolute logarithms.
The same upper envelope is nonnegative and bounds the positive logarithm of the constant coefficient.
Over a splitting field finite Gauss norms multiply by reduction of normalized factors, and Jensen bounds the infinite root sum by log length after including the leading term.
The product formula cancels that leading term, giving the single budget $\sum_\zeta h_{\rm abs}(\zeta)\le H_1$ with multiplicities.
A constant $U$ gives an empty sum.

For (9) the lattice of the power basis lies locally in the fractional ideal it generates, so its trace discriminant includes the square of the norm of that ideal and an integral index square.
The local maximum of the basis is $\max(1,|\xi|_v)^{b-1}$, and the determinant bound at infinity gives the additional $\log b$ after normalization.
The tower identity gives (9) also for nonintegral generators and $b=1$.
Applying it at $\alpha$ and then at each $\zeta$ gives the field bounds in the candidate.
The unit contributes nothing to $\rho_{M_\zeta}(z_\zeta)$ and the two evaluations of $U$ exclude zero and one for the ratio.
The splitting field serves to average the factorization, with each summand having its own field mean.

For $r=\lceil S_0\rceil$ the sum of the relative discriminant costs involving root heights is at most $2T H_1$ before multiplication by $r^{a_*}$.
There is no second factor of $T$ because the sum of heights already includes all roots.
Indeed $S_0^{a_*}T H_1=S_0^{a_*}TJ+4S_0^{-6}Wh=o(x)$ since $Wh\le 2qx$ and $q=S_0^{o(1)}$.
This controls the radical cost as well.
The main height cost is $O((Wh+H_1)/S_0)=o(x)$, and $S_0^{a_*}T(1+D+\log T)^{a_*}=x^{o(1)}$.
This proves (10) under (6), including the case of bounded degree.

### Separation and the action on fibers

On the annulus in the first step of the separation argument, each exponent of the shifted $B$ has modulus at most $W$, so the negative logarithm for $A_0$ is at least $3x/4-J$ on a tail.
Equation (10) excludes all but $o(d)$ such roots.
At most $d/8$ roots exceed the other cutoff $16h$ in absolute logarithm.
Using $Wh\le2qx$ and choosing the more frequent sign gives (11) on at least $d/3$ roots.
Simultaneous inversion of the unit and the variable preserves the relation, the absolute height and the box bounds.

If all $n+1$ alternating intervals were occupied, a minimally dependent sublist of rank $l$ would give signed minors bounded by $l!(2R)^l\le(2nR)^n$.
The selected positive offsets have successive ratios exceeding $S_0^9$ by the open lower endpoints and the intervening scales.
This exceeds $(n+1)(2nR)^n$ eventually, precluding cancellation of the largest term with nonzero coefficient.
For an empty interval the endpoint $x/S^{10}$ belongs to the retained range and every omitted offset exceeds $x/S$.
The retained parts are nonzero by minimality and integral at the unit.
Only the negative logarithms of root moduli contribute to their exponent cost, giving $H_2$.

Now $\lambda=x^{1-o(1)}$ and $H_2/\lambda=100qSJ/x+100q/S^9=o(1)$.
The negative log means for the two retained values therefore remove only $o(d)$ further roots.
On a remaining set of at least $d/4$ good roots the relative tails are at most $\exp(J-12.5\lambda+\lambda)$, which gives (12) by division.
Taking log moduli gives $u\log|\gamma|\ge x/2$, hence $u>0$ and $uh\ge x/32$.
The opposite bound uses $u\le W$.

The rational function $Z$ is finite and nonzero everywhere on the orbit.
A splitting field automorphism maps a whole fiber bijectively to the fiber over the transported value, since its inverse gives the reverse inclusion.
Transitivity on roots gives common size $b$, and each conjugate of the product over a fiber is one of at most $d/b$ products.
This unit has height at most $bh$, hence total measure at most $\mu$.
For $b\ge d/10$ its degree is at most ten, forcing height zero.
Equality of images writes $(\gamma/\gamma')^u$ as a quotient of products of the four retained values of height at most $H_2$ each.
Multiplication over the fiber gives $buh\le4bH_2$ since division by a height-zero factor preserves height by subadditivity in both directions.
This contradicts (13).

The number of good ordered pairs with different images is at least $(d/4)(d/4-d/10)>d^2/40$.
The set of pairs with different images is invariant, so averaging over its orbits gives the required fraction in one orbit without assuming transitivity on pairs.
The two coordinates determine the embedding of $M_2$, and each embedding extends to the splitting field.
The pair orbit therefore has exactly $[M_2:\mathbb Q]$ members with equal embedding weights.
Thus (12) makes $|1-\sigma z|=O(e^{-10\lambda})$ on at least one fortieth of those embeddings.
The powers of units contribute only to the height, and the four retained values cost at most $8H_2$ in the radical.
The two successive degrees in (9) are at most $d$, giving $\delta_{M_2}\le2D+4\mu$.
After division by $\lambda$ the two terms involving $x$ in the upper bound with $r=\lceil S^2\rceil$ cost $O(q^2/S+q/S^3)=o(1)$.
The other terms before division are $x^{o(1)}$, which contradicts the positive proportion lower bound and establishes (5).

### Descent with common factors

Changing signs or interchanging the two members preserves the pair height and reduces the common coefficient to $m$.
A constant quotient then has order zero and contributes $\log m$ above the nonnegative single height of the denominator.
For a nonconstant quotient I checked the box construction with the actual pair height.
A common monomial shift makes the entries ordinary and cancels in the quotient.
At each embedding the analytic division in C904 v284 bounds the two Taylor square sums by one each, so their averaged mass has total at most two.
C147 v310 gives the exterior sum $O(\tau s)$ for every set of at most $2s$ indices with $\tau=c e^{-4H}$.
The Gaussian overlap argument there allows repeated generators since the zero fiber counts all collisions.
The scale average bounds the integrated excess by $O(\tau)$ and the truncation removes at most $\tau/4$ of the integrated cardinality before translation.
At full column rank at least $s$ retained indices are exterior.
The triangular scaling on the successive independent rows and the product formula give mean log determinant at least $-2sH$ after division.
The row norm bound gives at most $-2sH+(s/2)\log(2C'c)$ for an absolute exterior constant $C'$, a contradiction for sufficiently small fixed $c$.
Signed minors now give a relation over $K$ with both entries nonzero and joint coefficient height at most $2sH$.
This proves the use of (14) for arbitrary initial supports, including pairs with common factors.

Work in a finite Galois extension of $\mathbb Q$ containing the coefficients and roots.
For each $\tau$ transport (1) from $\tau^{-1}\gamma$ using algebraicity of the Laurent expansion and rationality of $m$.
The order difference is always $a$, even for rows with cancellation in their quotient.
The multiset of denominator orders over the automorphisms is unchanged when $\gamma$ is moved, by left multiplication on the automorphisms.
Its minimum $b$ and the numerator minimum $b+a$ are nonnegative and attained by the same pairs.
Since $\theta=(1+t)d/dt$, its $j$th iterate at zero agrees with the $j$th ordinary derivative there whenever all lower derivatives vanish.
This gives (15) at the minima and zero on both sides for higher orders.

For rank $p\le2s$ the pivot projection of the Galois invariant row space is bijective, so the inverse images of the coordinate vectors are rational.
Multiplication by the pivot determinant gives signed maximal minors and zeros.
The bound $\log(2s)+2psH+\log(p!)$ on the log length of a primitive integral vector follows by bounding minors at every place.
The same scaling applies to both entries of each pair.
All lower vanishing conditions and (15) are linear on this span.
At $\alpha$ the right side is a nonzero functional on it, hence some integral basis pair retains both exact orders.
This argument permits cancellation in other basis pairs.
No hypothesis on the degrees of positive powers of $\alpha$ enters here or in the fiber argument.

### Derivatives within translated blocks

For a row with $l$ occupied exponents the first $l$ Euler evaluations use an invertible Vandermonde matrix times the nonzero diagonal powers of $\alpha$.
Thus its order $j$ satisfies $0\le j<l\le s$.
The single-row assertion of C147 v311 applies separately since $\alpha$ is nonzero and nontorsion of degree $d$ and $J_0\ge1$ bounds both log lengths.
Indeed $j\mu\le J_0$ by integral divisibility and Jensen, and Vou96, Corollary 2 gives $\mu>2/\log^3(3d)$.
For $i<j$ this yields $J_0+i\log(1+T_1e^{J_0})<T_1h$ with a sufficiently large absolute $C_1$.
At that induction step the lower derivatives already vanish on each block, so the left side bounds the log length after differentiation in local exponents whenever the resulting row is nonzero.
A nonzero prefix value at a cut would violate the product formula gap bound.
Taking differences proves the required vanishing on each block, with zero pieces contributing nothing.

At order $j$, the terms involving $a_i$ in $(\theta+a_i)^jL_i$ all vanish at $\alpha$ because they use derivatives below $j$.
On each block $\ell(\theta^j L_i)\le (1+\deg L_i)^j\ell(L_i)$ since a coefficient at local exponent $v$ is multiplied by $v^j$ for $j>0$ and left unchanged for $j=0$.
The remaining polynomial $\sum_i X^{a_i}\theta^j L_i$ has integral coefficients on a subset of the original support and length at most $e^{J_0}(1+sT_1)^j$ since every local degree is at most $(s-1)T_1$.
This also covers order zero, singleton blocks and arbitrarily large negative translates.
Writing $\widehat U,\widehat V$ for these two polynomials, the correct entries for (5) are $B=b!\widehat U$ and $A=(b+a)!\widehat V$.
Both have nonzero values at $\alpha$.
The factorials cost at most $s\log(2s)$ each in log length.
Since $\log(2s)=O(k^2)$ and $k$ is chosen proportional to $e^{4H}$, we have $\log(2+J_0)=O(k^2)$ and $\log(2+T_1)=O(D+k^2)$.
Taking the logarithm of the resulting $J$ gives $O(k^2+\log(2+D))$ as required.
Substitution into (5) proves (2) with absolute constants.

### The prime and the coefficient field

For fixed $\delta>0$ the degree term in (2) is $o((\log d)^\delta)$.
The assumed lower bound on $\log\log m$ then gives $Ce^{4H}\ge\delta\log\log d-O(1)$ and (3) follows by another logarithm.
In (4) divisibility by the full ideal $p\mathcal O_K$ makes every Laurent coefficient of $F$ integral, even above ramified primes where the required order is $\operatorname{ord}_{\mathfrak p}(p)$.
At every finite place $G$ has norm one because its leading coefficient is a sign.
Thus the joint finite sum is zero for every $K$.

Each orbit point is simple, nonzero and nontorsion, so $D_0(\gamma)P'(\gamma)\ne0$ and $F(\gamma)=D_0(\gamma)\gamma P'(\gamma)/p\ne0$.
In the multiplicative coordinate the first term of $P$ is $\gamma P'(\gamma)t$.
It follows that $F/G$ has order $-1$ and coefficient $1/p$ at every point, independently of the embedding of the coefficients.
After factoring out $G$ on the circle, the height equals $\mu$ plus the mean over embeddings of $I(F^\sigma/G)$ because $m(D_0)=0$.

Odd reciprocal degree would force the root $-1$, which irreducibility and positive measure exclude.
With $g=d/2$ the centered function $R=XP'/P-g$ is purely imaginary on the regular circle.
For the reflected kernel of C992 v1, $|R|=g|\Im K(z)|$, $\Re K(z)\ge0$ there and $K(0)=1$.
Consequently $\max(1,|R|/p)\le |1+(g/p)K(z)|$.
The right side has logarithmic mean $\log(1+g/p)$ by Jensen on numerator and denominator, since there are no open disk zeros or poles and boundary logarithms are integrable.
As $g/p<1$, applying the triangle inequality to $(g-R)/p$ and then to $F^\sigma/G$ gives $H\le\mu+H_E+2\log 2+\log(1+g/p)$.
This transfers (3) with $m=p$ to the average in (4), uniformly in the field and the multiplicities of $D_0$.
It makes no assertion for a congruence only modulo the radical of a ramified ideal or for smaller primes outside the growth hypothesis.

### Source evidence and limits

I found the local source evidence sufficient for these uses.
Den09 supplies the Haar convention, Hay59 supplies centered Jensen including boundary zeros, and Smy08 and BGH21 supply the degree and place factors in the absolute height.
I used the recorded Mil22 splitting field statements and Vou96 bound at statement scope.
The simultaneous approximation argument is proved by the cubes in v8, with its attribution available through v7.
I compared the mathematical bodies through their final prose line with one LF against the cited review digests for the eight direct input Claim versions and the two supporting versions C904 v284 and C147 v310.
The digests agree.
I checked the relevant arguments at the interfaces used here, including the changed parameter choices in v8.

For (8) I accept ND26, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 with the exponent on p. 10 at the scope of ND26 U001 and R2337.
Computing the height of $1/(z-1)$ and subtracting one step at each finite zero leaves the stated embedding mean plus the nonnegative sum of the excess finite orders divided by $d_M$ with weights $\log N\mathfrak p$.
The same weights give $\rho_M(z)\le2h_{\rm abs}(z)$ by counting both signs of the orders.
The factor $r^{32^{18}}$ multiplies the discriminant term as well.
The estimate allows every integer $r\ge4$ with an absolute constant, including the low-height range by the elementary excess bound.
The substitute covering estimate in U001 suffices for the auxiliary height, leaving the sharper attribution on p. 7 unchecked.
Neither of the two applications uses a discriminant of the original coefficient field.

The ND26 and Ser26 U001 digests and the R2334 digest agree with those in R2337.
For Ser26 at commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16` the range lemma with $(2,2,32,r,32^{18},0)$ allows arbitrary field degree, and the atlas has width $27\le32$.
The point and valuation sets are fixed before the polynomial tests.
Decay on the second set together with the strict weight bound for the elimination coefficients gives a univariate value of modulus at most $e^{-t}$ there.
A first coordinate of modulus greater than one would have $t>0$ and a dominating leading term of modulus at least one.
Thus the second family clears the constant one, contradicting unitality in the argument of Lemma 2.3.
This is the two-step use of the chain in the source proof.

I used R2334 and R2337 within their recorded scope for the specialization and the deduction of the asymmetric estimate.
The range and chain declarations are intermediate results outside the direct challenge targets.
J218 traces references without type checking.
Reliance extends to the reported build and external checks, the export's fidelity and correspondence to that release, and the checkers' trusted foundations.
I used the local inspections without rereading the original publications, rebuilding the formalization, replaying the kernels or independently proving Witt vanishing.
This finding covers the stated working revision and its input interfaces alone.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1028_v8.md#origin) | I distinguished the two estimates reused from v7 from the new unrestricted order and field assertions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1028_v8.md#statement) | I checked the total measure, joint height, orbit condition, quantifiers and conclusions (2) to (4). |
| [Finding](#finding) | [Sparse relation](../../claims/Yin_C_G1028_v8.md#integer) | I checked the small measure cutoff and the precise uniform integer estimate (5). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G1028_v8.md#parameters) | I checked minimality with labels, both width inequalities and all growth bounds in (6) and (7). |
| [Finding](#finding) | [Height inputs](../../claims/Yin_C_G1028_v8.md#inputs) | I checked (8) and (9) with the normalized radical and discriminant for varying fields. |
| [Finding](#finding) | [Row estimate](../../claims/Yin_C_G1028_v8.md#row) | I checked simultaneous approximation of the generators and the summed errors proving (10). |
| [Finding](#finding) | [Leading terms](../../claims/Yin_C_G1028_v8.md#separation) | I checked inversion, the empty common interval, the good set and (11) to (13). |
| [Finding](#finding) | [Orbit images](../../claims/Yin_C_G1028_v8.md#ratio) | I checked the action on whole fibers, the ordered pair field and the second use of (8) proving (5). |
| [Finding](#finding) | [Simultaneous descent](../../claims/Yin_C_G1028_v8.md#descent) | I checked (14), the two minimum orders, (15) and preservation of a nonzero leading value. |
| [Finding](#finding) | [Translated blocks](../../claims/Yin_C_G1028_v8.md#blocks) | I checked every block order, the derivative length, factorials, retained support and passage to (2). |
| [Finding](#finding) | [Prime application](../../claims/Yin_C_G1028_v8.md#application) | I checked (3), the full ideal condition, the pole coefficient and the uniform averaged bound in (4). |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the local weights, field extension, product formula and denominator factorization. |
| [Finding](#finding) | [C1028 v4](../../claims/Yin_C_G1028_v4.md#subsum) | I checked the consecutive gap norm bound with the extra multiplier in the labelled relation. |
| [Finding](#finding) | [C1028 v7 comparison](../../claims/Yin_C_G1028_v7.md#statement) | I compared the prime range and power degree assumptions solely to delimit the final observation. |
| [Finding](#finding) | [C1028 v7 estimate](../../claims/Yin_C_G1028_v7.md#excess) | I checked the normalization and full parameter range in (2) used for (8). |
| [Finding](#finding) | [C1028 v7 rounding](../../claims/Yin_C_G1028_v7.md#approximation) | I checked the adaptation of simultaneous approximation to the exponent generators. |
| [Finding](#finding) | [C1028 v7 interval](../../claims/Yin_C_G1028_v7.md#gap) | I checked the dependence by signed minors at the new sequence of scales. |
| [Finding](#finding) | [C1028 v7 products](../../claims/Yin_C_G1028_v7.md#fibers) | I checked the height and degree bounds for a product over one fiber. |
| [Finding](#finding) | [C1028 v7 evidence](../../claims/Yin_C_G1028_v7.md#sources) | I checked the stated limits of the asymmetric estimate and its two Witt inputs. |
| [Finding](#finding) | [C901 v624](../../claims/Yin_C_G0901_v624.md#excess) | I checked the decomposition (7) and the sign of the discarded finite sum. |
| [Finding](#finding) | [C944 v5 roots](../../claims/Yin_C_G0944_v5.md#minor) | I checked the root height sum with multiplicities for an auxiliary polynomial over a number field. |
| [Finding](#finding) | [C944 v5 basis](../../claims/Yin_C_G0944_v5.md#discriminants) | I checked (5) for a fractional ideal and its application to power bases. |
| [Finding](#finding) | [C904 v309 box](../../claims/Yin_C_G0904_v309.md#box) | I checked the common shifts and minor heights for a Laurent pair over an arbitrary number field. |
| [Finding](#finding) | [C904 v309 descent](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and (6) for the concatenated vector of two rows. |
| [Finding](#finding) | [C147 v311 domain](../../claims/Yin_C_G0147_v311.md#statement) | I identified the degree cutoff and the nonzero nontorsion points of the first assertion. |
| [Finding](#finding) | [C147 v311 orders](../../claims/Yin_C_G0147_v311.md#gaps) | I checked the single-row cutoff (3) and the induction on derivative orders. |
| [Finding](#finding) | [C992 v1](../../claims/Yin_C_G0992_v1.md#circle) | I checked the reflected kernel and Jensen majorant for the centered logarithmic derivative. |
| [Finding](#finding) | [C904 v284 rows](../../claims/Yin_C_G0904_v284.md#rows) | I checked the analytic division, prefix ranks and both determinant bounds behind the common box. |
| [Finding](#finding) | [C904 v284 minors](../../claims/Yin_C_G0904_v284.md#translates) | I checked the nonzero relation extracted from the retained rows. |
| [Finding](#finding) | [C147 v310](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1) and (2) for the averaged mass and every permitted set of exterior indices. |
| [Finding](#finding) | [C147 v310 overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked inclusion of the kernel lattices and the change of Gaussian width. |
| [Finding](#finding) | [C147 v310 scales](../../claims/Yin_C_G0147_v310.md#stages) | I checked the removal budget and the choice of a stage by summing the weighted masses. |
| [Finding](#finding) | [C147 v310 integral](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the close pair contribution and summability of the remaining overlap bounds. |
| [Finding](#finding) | [C147 v310 radius](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the tail estimate and translation of a nonempty truncated level set. |
| [Finding](#finding) | [C147 v199](../../claims/Yin_C_G0147_v199.md#separation) | I checked the disk majorization used for the complex version in C904 v284. |
| [Finding](#finding) | [C345 v924](../../claims/Yin_C_G0345_v924.md#correlation) | I checked the parity decomposition and the translate inequality used in C147 v310. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and integrability of the logarithm. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with the leading coefficient after removing zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered Jensen formula (1.2) with integrable boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the degree factor between absolute height and total logarithmic measure. |
| [Finding](#finding) | [BGH21 U001](../literature/BGH21/Yin_U001.md#normalization) | I checked the integer orders, residue degrees and normalized place sums. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#finite-splitting-field) | I checked the characteristic zero splitting field and orbit statements used for fibers and descent. |
| [Finding](#finding) | [Vou96 U001](../literature/Vou96/Yin_U001.md#height) | I checked Corollary 2 at statement scope for the cutoff in the block argument. |
| [Finding](#finding) | [EPF26 edition](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the attribution for simultaneous approximation through v7. |
| [Finding](#finding) | [ND26 U003](../literature/ND26/Yin_U003.md#nd26-u003-discriminant-use) | I checked only the relative discriminant tower identity used in the basis bound. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#nd26-u001) | I checked Theorem 2.1 of Hexagon 2612.05226v1 with the absolute constant and the exponent from page 10. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#approximation) | I checked that the substitute covering bound suffices for the auxiliary height. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#witt) | I checked the two applications of the test with the same point and valuation sets. |
| [Finding](#finding) | [ND26 U001](../literature/ND26/Yin_U001.md#conclusion) | I checked the small height case, absolute cutoff and dependence on the field. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I checked the release identifier and locators of the two declarations. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#parameters) | I checked the numerical specialization of the range lemma with varying field degree. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#charts) | I checked the width, the inverse variable and the allowance for empty lists. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#chain) | I checked the order of quantifiers and the decay and clearing conclusions used in ND26. |
| [Finding](#finding) | [Ser26 U001](../literature/Ser26/Yin_U001.md#verification) | I checked the stated limits of the source transcription and reported external checks. |
| [Finding](#finding) | [Sut26b edition](../literature/Sut26b/readme.md#edition) | I checked which release, report and separate exports the local evidence identifies. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#finding) | I checked the specialization scope and identification of the Ser26 input. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#the-two-tests) | I checked the common valuation sets, the test for an empty list and the second clearing conclusion. |
| [Finding](#finding) | [R2334 v1](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the distinction between the selected exported terms and the direct challenge targets. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#finding) | I checked the scope of the deduction of (2.1) and the digests of both source units and R2334. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked how the alternative radius suffices without the sharper attribution. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#the-two-step-input-and-the-polynomial-criterion) | I checked the implication from simultaneous decay to the test of the constant one. |
| [Finding](#finding) | [R2337 v1](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the absolute estimates for every number field and the inherited verification limits. |
| [Finding](#finding) | [R2358 v1](Yin_R_G2358_v1.md#the-two-projections-and-the-field-term-in-4) | I compared the prior root sum and fractional basis checks with the uses in (9) and (10). |
| [Finding](#finding) | [R2875 v1](Yin_R_G2875_v1.md#records-and-heights) | I compared the normalized extension and product formulas in C904 v313. |
| [Finding](#finding) | [R3296 v1](Yin_R_G3296_v1.md#minimality-and-width) | I compared the minimal relation and the nonvanishing needed for each gap. |
| [Finding](#finding) | [R3297 v1](Yin_R_G3297_v1.md#width-and-multiplicities) | I compared the upper part norm calculation of C1028 v4. |
| [Finding](#finding) | [R2377 v1](Yin_R_G2377_v1.md#excess-and-the-two-scales) | I compared the finite and infinite parts of the excess identity. |
| [Finding](#finding) | [R3314 v1](Yin_R_G3314_v1.md#the-asymmetric-estimate-and-its-evidence) | I compared the substitute covering calculation and verification limits for v7. |
| [Finding](#finding) | [R3315 v1](Yin_R_G3315_v1.md#records-and-source-limits) | I compared the field dependence and order of the two Witt tests. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#rational-rows-and-the-gap-in-every-dimension) | I compared the pivot and primitive length bounds of C904 v309. |
| [Finding](#finding) | [R2861 v1](Yin_R_G2861_v1.md#the-common-box-in-one-variable) | I compared the uniform determinant contradiction and support parameters. |
| [Finding](#finding) | [R2555 v1](Yin_R_G2555_v1.md#pointwise-orders) | I compared the cutoff and induction for single rows of C147 v311. |
| [Finding](#finding) | [R2829 v1](Yin_R_G2829_v1.md#the-circle-estimate-and-the-spectrum) | I compared the boundary estimate alone for C992 v1. |
| [Finding](#finding) | [R2554 v1](Yin_R_G2554_v1.md#gaussian-overlap-and-the-choice-of-a-scale) | I checked the scope of the Gaussian translate inequality behind the shift bound. |
| [Finding](#finding) | [R2221 v1](Yin_R_G2221_v1.md#row-selection-and-the-two-determinant-inequalities) | I compared the triangular scaling in C904 v284. |
| [Finding](#finding) | [J218](../../computations/programs/Yin_J_G0218/readme.md#results) | I compared the recorded intermediate declaration identifiers and the limits of reference traversal. |
