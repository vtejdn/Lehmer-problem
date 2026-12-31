---
author: Yin
---

# Independent review of the complete norm at conjugate units

## Finding

I found no mathematical gap in the [statement and proof of C1016 v1](../../claims/Yin_C_G1016_v1.md#statement), including the examples and the conditional use of the disk bound.
The content estimate and the uniform comparison hold for every positive parameter width.
The comparison at the conjugates uses $r\le d$ and retains $L$ in the error.
The growth conclusions require the stated rank and rate hypotheses.

At 2026-12-31T09:53 UTC I completed this review for Sheng Yin as a separate Codex agent with no role in proof development.
The SHA-256 of the entire working candidate was `C68C7218984E05125DFBF38F523EF1113F435792946675320E9DF2A23F202FA0`.
The delegation supplied project context and earlier adoption identifiers.
I formed my initial findings from the candidate and the relevant mathematical passages of the cited Claims before consulting their decisions, source evidence or review findings.
I received no proof development dialogue or author defense.
This finding covers the fixed intermediate argument and makes no Task decision.

### Inputs and the two copies

The strict decrease in C933 v35 concerns the minimum over all degrees through $d$.
Bounds on degree and measure give finitely many integer coefficient lists, so failure of the gap gives infinitely many strict decreases.
Below $\log 2$ both endpoint coefficients have modulus one, since a zero root is removable and the multiplicative measure dominates both endpoint moduli.
A proper factorization would give a positive lower-degree competitor by additivity, and Smyth's criterion in C933 v35 gives reciprocity below its threshold.
If a power lost degree, extensions of each embedding of the power field would give equal moduli on the original root.
The relative norm would have smaller degree and positive total measure at most $\mu$ after accounting for repeated embeddings, contradicting strict decrease.
The estimates (1)–(3) themselves use the distinct algebraic units and the stated normalization.

Removing a monomial preserves the torus integral and multiplies the norm by a signed Laurent monomial.
The normalized polynomial has no variable divisor, and a common nonconstant coefficient factor in $\mathbb Q[Z]$ would contradict irreducibility.
Clearing denominators and applying Gauss's lemma thus gives irreducibility over $\mathbb Q(Z)$ in $T$.
If $F(t,Z)$ vanished identically, a nonzero coefficient in the expansion in $Z$ would make $t$ algebraic and its minimal polynomial would divide every coefficient.
Irreducibility and positive output width exclude such a divisor.
It follows that $D$ is nonzero, and choosing a full degree first fiber and avoiding its finitely many root conditions on the second proves $S\ne0$.
The Sylvester determinant contributes the leading coefficient to the prescribed second degree even when the actual second degree drops.
Multiplication modulo the first polynomial is triangular in the basis of successive products of root factors, so multiplicities are retained.

The reflected distance bound follows on the same side of the circle from $(1-|w|^2)(1-|w'|^2)\ge0$ and is an equality across it before smoothing.
The second squared difference is $(1-q)(1-q|w\overline{w'}|^2)$.
The leading coefficient logarithms and the root heights all enter with weight $r$.
For fixed $0<q<1$ the absolute series is bounded by $r^2\sum_{n\ge1}q^n/n$.
Independence of the two full phase tuples gives the squared modulus $\left|\mathbb E_Z\sum_\ell w_\ell^n\right|^2$ at each frequency.
Dropping the nonnegative sum before $q$ increases to one proves $m(S)\le2rI$.
Jensen applied successively to leading coefficients gives the other inequality in (6), including when $I=0$.

### Realizing the minima at a finite place

For each rational prime the grid and the list of polynomials to split are finite, so the common splitting field has finite degree over $\mathbb Q$.
One place above $p$ suffices since the final contents and discriminant are rational integers and $v(p)=1$.
After separate division by coefficients of minimum valuation the reductions have nonzero product.
The $N$ grid values stay distinct in each coordinate by separability of $x^N-1$ modulo $p$.
The degree in each coordinate is below $N$, so successive interpolation gives a single pair of grid points realizing every minimum, including that of the joint resultant.
Both leading coefficients survive specialization and primitivity makes each fiber's coefficient minimum zero.

At weight $u$, the sum of the least minimizing indices in two factors has exactly one minimal contribution.
This proves additivity even at a tie and gives (7) at zero.
The two translated coefficient lists have equal valuations term by term, with zero coefficients omitted in both.
Their common minimum as a function of $u$ has right derivative counting precisely the roots with $v(b_\ell-\alpha_i)>u$.
Thus every disk centered at an original root has equal counts from the two copies at that depth.
This is the reason for the square $b^2$ in (8).

For a unit $\alpha_i$ the negative part of the difference valuation comes entirely from roots of negative valuation and cancels the leading term by (7).
Integrating the remaining positive parts counts $nb$, and ordered distinct original pairs count $n(n-1)$.
For a cross pair the corrected valuation
$$
v(b_\ell-b'_k)-\min(0,v(b_\ell))-\min(0,v(b'_k))
$$
is nonnegative by the valuation inequality.
During any depth at which the pair is counted both roots are units in the same disk.
Its total counted length is therefore at most this corrected valuation.
Summing gives the third comparison in (8), with both leading factors included.
The bounds by logarithms of three nonzero integers ensure finiteness after summing with weights $\log p$.
Using $nb\le b^2+b\sqrt{n(n-1)}$ and Cauchy–Schwarz gives (1) by (6).

### The circle and the contact integral

The denominator of $\lambda$ in lowest terms has its $d$-th power dividing $c$.
Hence $\log|\lambda|\ge-(\log c)/d$ and $|\lambda^dc|\ge1$.
Integrating the uniform bound gives the first line of (2).
For each fixed interior point the bounded Poisson density permits integration of the logarithm in both orders.
For an interior root the difference of the two squared moduli in the comparison is $(1-|t|^2)(1-|b|^2)$, and boundary and exterior factors give equality.
Reversal at formal degree $r$ gives exactly the additional $r\log^+|t|$ outside.
Summation at the conjugates proves the upper bound, with $\log|\lambda^dc|$ accounting for the primitive part.

Irreducibility over $\mathbb Q(Z)$ and characteristic zero give $\Delta\ne0$.
A common factor with $G$ would force divisibility by $F$ over the fraction field and then in the polynomial ring.
Coordinate degrees force the quotient to be constant, incompatible with the presence of both zero and positive $X$-exponents.
Thus $R$ is nonzero even if $\deg_T G<r$.
Off the exceptional fibers simple roots continue along each cut arc, with positive speed by the derivative formula.
The products of the absolute derivatives in the denominator and numerator are $|a|^{2-r}|\Delta|$ and $|R|/|a|^r$.
Dividing and including the $H_\ell^{-2}$ proves (11).

At a regular point of the $X$-circle the reflected polynomial has full degree.
A common root there restricts $2u$ or $2iu$ to the finite list of sums or differences with conjugated roots.
Outside those levels each projection resultant is nonzero, and its degree in $X$ is at most $2rL$ by the determinant.
Allowing $r$ branches per point gives $2r^2L$ visits per projection almost everywhere.
This argument works for each admissible fixed $y$ and for the single output case.

Projection can only decrease the distance to the nearest original root.
Each singular term of the weight integrates to at most four within distance one of its center and at most four outside.
The nonsingular term integrates to four.
On intervals of nonzero projected derivative, monotone substitution and exhaustion count all visits with these weights.
On the remaining set that derivative contributes zero to the original integral, including constant projections.
The two projections and circle probability give the bound $64dr^2L$ uniformly in $y$.
The excluded fibers have measure zero, and continuous local labeling gives measurable symmetric sums.
The logarithm of the speed product is integrable by (11).
For the arithmetic mean $V$ in the proof, $\log^+ V\le V$ and $r\log V$ is bounded below by the log speed product plus $M/2$.
This proves integrability of both $\log V$ and $M$ before applying concavity.
Taking means gives (10) with the term $-2m(R)$ and with $2m(\Delta)+4I$.
The integrated Vandermonde bound (9) then gives $\mathbb E M\ll U$.

### Signed energy of both lists

Circle potentials have finite mutual energies even at intersections by the circle mean formula.
For a signed sum of mass zero the leading logarithm and the leading radial gradient cancel at infinity.
The product of its gradient with one circle gradient is integrable there and locally bounded almost everywhere.
Radial integration from the circle radius to infinity gives the mean of the signed potential on that circle.
Summation proves positivity of the Dirichlet form and polarization gives Cauchy–Schwarz.

At common radius $1/d$ the ordered off-diagonal contribution is at most $-\log|\operatorname{disc}P|-K$.
The diagonal contributes $d\log d$ and the correction from the unit circle is at most $2d(\mu+1)$, proving (12).
For the adaptive radii, each occupied group charges its nearest member at most $M_\ell$ above $\log(4d)$.
Every other member contributes at most $\log 2$ plus the term of one distinct ordered pair in $K$, since the original pair distance is at most $2e_i$.
This proves (13), including ties.

Across the two lists the sum of radii is at most half the center distance, so averaging preserves the cross logarithm exactly.
The two unit-circle corrections together differ from the center values by a total between zero and $r\sum_i s_i+d\sum_\ell t_\ell\le r/2$.
Restoring $d\log|a|$ in $\log|D|$ gives the sign and center $d h_Z+r\mu$ in (14).
In (15) the moving discriminant contributes $(2r-2)\log|a|$ and the unit-circle term contributes $-2r\log|a|$ after substitution.
The remaining $-2\log|a|-\log|\Delta|$ has nonpositive mean by integrality, including $\Delta=1$ for $r=1$.
Since $r^2/d\le r$, the two mean self-energies are $O(B+U)$ and $O(U)$.
The two applications of Cauchy–Schwarz thus cost $O(U+\sqrt{BU})$.
The same bound absorbs the error in (14) and $\log c$ by (1), $rI\le U$ and (5) for $P$.
This proves (3) for the complete primitive product.

### Directional height and rates

A product of one orbit of normalized geometric factors descends to a rational divisor.
Irreducibility forces a single orbit of multiplicity one.
The common support and multiplication of initial forms give the factor dimension $k$ and the positive integer width $W=r/s$.
Primitivity makes the finite correction of the parent zero.
Additivity, scalar invariance and permutation of all places by conjugation give each factor absolute height $I/s$.
Individual complex Mahler measures need not be equal.

Restriction to the factor's difference lattice preserves Haar probability since a nontrivial character pulls back to a nontrivial character.
Its monomial injection preserves nonunits, hence absolute irreducibility survives the coordinate change even for a nonsaturated lattice.
The $T$-exponent restricts to an integral functional of width $W$.
These are exactly the hypotheses of C954 v4 with rank $k$.
The ceiling in (16) is at most $1+128\log(256r)$ for $k\ge2$, proving the uniform lower bound for $I$.
This application concerns the parent before specialization.

For $\mu\to0$ the discriminant logarithm is $O(d\log(2d))$ by (5).
Division of the loss in (2) by $I$ gives the stated $2r/d$ plus $O(\sqrt{r\log(2r)\log(2d)/d})$.
Each original root has degree $d$ and absolute height $\mu/d>0$, so the singleton is multiplicatively independent.
The exponent in AD99 is $2\cdot2!-1=3$ in rank one.
Thus $r\mu=o(1)$ forces $r=o(\log^3(3d))$.
With $\epsilon\ge0$, vanishing of the proposed upper bound would then force $d\epsilon\ge(1-o(1))dI\to\infty$.
Under (4) we have $r\le d$ eventually and $dI\gg d/\log(2d)$.
Substitution of $1/I\ll\log(2r)$ in $U/(dI)$ and $BU/(d^2 I^2)$ gives the two displayed bounds after (16), both tending to zero.
The sign $r\mu\ge0$ now gives the claimed lower bound from (3).

### Examples and scope

The rank one polynomial $T-XY$ has zero measure by integration in $T$, and its norm is $P(XY)$ up to sign.
For the divided difference, substitution gives the product $P(X)^{d-1}$ of content one.
If the circle $L^1$ norm of $\log|P|$ were bounded by a fixed $H$ along a subsequence, eventually $\mu<\delta(H)$ there.
C147 v198 applied to the constant-one pair $(P,1)$ would then force a finite signed binomial product.
Such a product has measure zero, contradicting $\mu>0$.
Hence the norms tend to infinity.
The endpoint bounds follow by Jensen in $T$ and reversal, and $|P|\le2\max(1,|1-P|)$ gives the claimed divergence of $m(Q)$.
No irreducibility of $Q$ is needed.
Each $H(T,\alpha_j)$ has $d-1$ prescribed distinct zeros, so below that degree every such polynomial vanishes identically.
Divisibility by each $X-\alpha_j$ consequently gives $P(X)\mid H$.

For the split example, the coefficient one and the term $-T$ give the claimed normalizations, and $V$ has degree $d-1$.
A nontrivial factorization over $\mathbb Q(T)$ must separate the two linear variables, which would annihilate the determinant $-P(T)$.
No factor in $T$ alone survives the unit coefficient.
The projected support contains $(0,0),(1,0),(0,1)$, and each output has width one.
At each conjugate the displayed factorization uses $\alpha_i V(\alpha_i)=-1$.
Their product gives exactly the primitive norm up to sign because $\prod_i\alpha_i$ is a unit.
Thus $m(D_0)=2\mu$ while $dI$ diverges on the assumed sequence.

The stronger inequality (2) of C1013 v5 applies to a nonzero integral Laurent equation under all its germ hypotheses, with inverse radius $R'=R\exp(-M/A)$ and stabilizer order $h$.
For the split norm the field of meromorphic germs forces a constant coordinate.
The first has positive order, so the second is constant and $B=0$.
Its normalized logarithm vanishes since it vanishes at zero and its exponential is constant.
Hence $AV-BU$ has no nonzero coefficient.
The lower estimate for the whole product gives no lower estimate for an arbitrary selected factor.
A uniformly controlled disk construction for shrinking records remains open.

### Source coverage

I found adequate source evidence for these uses at the cited editions and passages.
I used the recorded inspections at statement and application depth without a new audit of the original publications.
Den09 supplies the convention and logarithmic integrability, and the explicit root sum follows from the centered formula in Hay59 after removal of zero roots.
The two orders of integration follow by applying Tao11, Theorem 1.7.15, separately to nonnegative parts.
The strict boundary comparison for root counting holds on disjoint circles by continuity and a positive minimum modulus there.
The local row calculation proves (5) also in degree one, beyond the range of Mahler's cited theorem recorded in R2441.
The angular comparison in C345 v353 identifies the earlier method via its specified historical decision.
The two projection counts and speed estimate for the present fibers were checked directly.
The mathematical texts of C954 v4, C147 v198 and C1013 v5 through the last pre-assessment sentence and its newline match the digests in their respective reviews.
I used earlier findings only for the indicated input interfaces.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G1016_v1.md#origin) | The linear comparison and the proposed disk application set the scope of the nonlinear estimates. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1016_v1.md#statement) | I checked all hypotheses and quantifiers in (1)–(4) and the assertions for shrinking sequences. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G1016_v1.md#inputs) | I checked the root formula, formal resultant degrees, discriminants and nonvanishing of the norm. |
| [Finding](#finding) | [Independent copies](../../claims/Yin_C_G1016_v1.md#copies) | The reflected distances and independent Fourier averages give (6) with both leading factors. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G1016_v1.md#finite) | The simultaneous grid and translated minima give the three depth comparisons and (1). |
| [Finding](#finding) | [Common scalar](../../claims/Yin_C_G1016_v1.md#circle) | Denominator divisibility and Poisson integration inside and outside the circle give (2). |
| [Finding](#finding) | [Moving roots](../../claims/Yin_C_G1016_v1.md#contact) | The formal derivative resultant, two projection counts and integrability give (9)–(11). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G1016_v1.md#energy) | I checked positivity, ordered pairs, both radius budgets, (12)–(15) and removal of the content in (3). |
| [Finding](#finding) | [Directional lower bound](../../claims/Yin_C_G1016_v1.md#width) | I checked the height and lattice hypotheses of (16), the rank one exception and both asymptotic regimes. |
| [Finding](#finding) | [Divided difference](../../claims/Yin_C_G1016_v1.md#difference) | I checked the norm, divergent parent measure and degree obstruction with the stated divisibilities. |
| [Finding](#finding) | [Split norm](../../claims/Yin_C_G1016_v1.md#split) | I checked irreducibility, both output widths and the exact product at degree d minus one. |
| [Finding](#finding) | [Disk limitation](../../claims/Yin_C_G1016_v1.md#limits) | The normalized logarithms preclude a transverse term for the split norm. |
| [Finding](#finding) | [C933 v35 strict records](../../claims/Yin_C_G0933_v35.md#records) | The minimum in (9) uses all integer competitors and gives the stated reduction and degree preservation. |
| [Finding](#finding) | [C954 v1 resultant](../../claims/Yin_C_G0954_v1.md#comparison) | The multiplication determinant gives the leading power and evaluations with multiplicities. |
| [Finding](#finding) | [C955 v1 discriminant identity](../../claims/Yin_C_G0955_v1.md#finite) | The derivative resultant gives integral coefficients and the degree one convention. |
| [Finding](#finding) | [C955 v1 discriminant bound](../../claims/Yin_C_G0955_v1.md#infinite) | The squared row estimate gives (5) with the full leading coefficient. |
| [Finding](#finding) | [C345 v331 reflected pairs](../../claims/Yin_C_G0345_v331.md#energy) | The pointwise comparison and the averaged logarithm in (3)–(4) apply to independent tuples. |
| [Finding](#finding) | [C345 v919 coefficient minima](../../claims/Yin_C_G0345_v919.md#content) | The reduction argument concerns the unweighted minimum, extended here by the least minimizing index. |
| [Finding](#finding) | [C954 v1 Poisson means](../../claims/Yin_C_G0954_v1.md#smoothing) | The reflected logarithm calculation includes boundary roots by radial convergence. |
| [Finding](#finding) | [C954 v1 interior evaluation](../../claims/Yin_C_G0954_v1.md#averages) | The disk inequality and reversal apply at the formal degree bound. |
| [Finding](#finding) | [C345 v353 angular method](../../claims/Yin_C_G0345_v353.md#decision-cyclic-angular-derivative-reviewed) | The cited decision identifies the crossing and derivative arguments used as a model. |
| [Finding](#finding) | [C345 v172 signed energy](../../claims/Yin_C_G0345_v172.md#disk) | The mass zero inequality is used on finite signed sums of circle probabilities. |
| [Finding](#finding) | [C904 v290 linear comparison](../../claims/Yin_C_G0904_v290.md#statement) | The contextual product is linear in each conjugate parameter before multiplication. |
| [Finding](#finding) | [C904 v290 single point comparison](../../claims/Yin_C_G0904_v290.md#energy) | I checked the circle potentials and the signs of the unit-circle terms used in the extension to two lists. |
| [Finding](#finding) | [C954 v4 directional estimate](../../claims/Yin_C_G0954_v4.md#statement) | I checked (1) for absolute height, rank at least two and an integral functional of positive width. |
| [Finding](#finding) | [C954 v4 constant in the bound](../../claims/Yin_C_G0954_v4.md#sum) | The choice of the integer in (6) gives the strict inequality and ceiling in (1). |
| [Finding](#finding) | [C954 v4 geometric descent](../../claims/Yin_C_G0954_v4.md#lattice) | I checked the orbit, height, dimension, width and change to the factor difference lattice. |
| [Finding](#finding) | [C970 v1 small heights](../../claims/Yin_C_G0970_v1.md#window) | Only the rank one estimate before the weighted minimization is used. |
| [Finding](#finding) | [C147 v198 comparison theorem](../../claims/Yin_C_G0147_v198.md#gap) | I checked (1) for each fixed norm bound applied to the polynomial and the constant one. |
| [Finding](#finding) | [C1013 v5 disk criterion](../../claims/Yin_C_G1013_v5.md#statement) | The conditional application retains the inverse radius, local stabilizer and factor four in (2). |
| [Finding](#finding) | [Den09 integral](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 supplies Haar probability, natural logarithms and integrability for nonzero Laurent polynomials. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The recorded deduction retains the leading coefficient and allows boundary roots. |
| [Finding](#finding) | [Hay59 centered Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2) in the electronic edition gives the zero counts and boundary convention. |
| [Finding](#finding) | [Tao11 product integration](../literature/Tao11/Yin_U001.md#fubini) | The preliminary edition, Theorem 1.7.15, applies on the finite tori to the nonnegative parts. |
| [Finding](#finding) | [Mah64 reprint](../literature/Mah64/readme.md#mahler-on-the-discriminant) | Theorem 1 on original page 261 identifies the estimate for degree at least two. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 applies to the polynomial coefficient domain over the rationals. |
| [Finding](#finding) | [Sha23 disk counts](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 in the May 2023 notes preserves multiplicities under strict boundary comparison. |
| [Finding](#finding) | [BGH21 valuation](../literature/BGH21/Yin_U001.md#normalization) | Section 2 of arXiv v5 gives the scaling by the ramification index used at each rational prime. |
| [Finding](#finding) | [Mil22 splitting fields](../literature/Mil22/readme.md#finite-splitting-field) | Proposition 2.7 gives finite extensions for the finitely many nonzero fibers after adjoining the grid. |
| [Finding](#finding) | [AD99 height theorem](../literature/AD99/Yin_U001.md#ad99-u001) | The published Theorem 1.6 uses the joint degree and the product of absolute heights. |
| [Finding](#finding) | [AD99 normalization](../literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | The singleton has height equal to total measure divided by the degree. |
| [Finding](#finding) | [AD99 exponent](../literature/AD99/Yin_U001.md#exact-selected-statement) | The formula for the exponent gives three for one nontorsion root. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | I checked the record reduction and relative norm calculation in C933 v35. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | I compared the determinant, boundary limits and disk inequality in C954 v1. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | I checked the discriminant reasoning in C955 v1 and the recorded inspection of Mahler’s Theorem 1. |
| [Finding](#finding) | [R562 v331](Yin_R_G0562_v331.md#averaged-band-resultant-review) | I compared the reflected distances and the independent moments in C345 v331. |
| [Finding](#finding) | [R1610](Yin_R_G1610_v1.md#finding) | I checked the coefficient minimum calculation over one place above each prime in C345 v919. |
| [Finding](#finding) | [R562 v353](Yin_R_G0562_v353.md#cyclic-angular-derivative-review) | I checked the scope of the cited precedent for counting visits and handling derivative degrees. |
| [Finding](#finding) | [R562 v172](Yin_R_G0562_v172.md#finding) | I checked the negative logarithm convention and mass zero positivity in C345 v172. |
| [Finding](#finding) | [R2229](Yin_R_G2229_v1.md#finding) | I checked the circle regularization and energy signs in C904 v290. |
| [Finding](#finding) | [R2440](Yin_R_G2440_v1.md#finding) | I checked the recorded coverage of the directional inequality and geometric descent in C954 v4. |
| [Finding](#finding) | [R2628](Yin_R_G2628_v1.md#finding) | I checked the rank one degree conversion in C970 v1. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | I checked the fixed bound quantifier and the signed product conclusion in C147 v198. |
| [Finding](#finding) | [R3082](Yin_R_G3082_v1.md#finding) | I checked the positive part calculation and the radius limit for C1013 v5. |
| [Finding](#finding) | [R3083](Yin_R_G3083_v1.md#finding) | I checked the stabilizer factor and the one-sided estimate for C1013 v5. |
