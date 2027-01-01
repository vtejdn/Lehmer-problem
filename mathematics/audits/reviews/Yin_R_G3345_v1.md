---
author: Yin
---

# Independent review of individual pole coefficients and the cost of evaluation in C1028 v19

## Finding

At 2027-01-01T14:31 UTC I found **no mathematical gap** in (2), (3), the strict record exclusion or the local and global comparisons (5) and (7) of [C1028 v19](../../claims/Yin_C_G1028_v19.md#statement).
I reviewed the entire working file at SHA-256 `6C7739057504971E462F3EE713EAE1280DC7AA4C55FBEBE5EF13BCB0A4176E97`, including its header and final newline.
Sheng Yin is the human author of this record.
I was the delegated Codex reviewer in a fresh isolated context and took no part in proof development or repair.
I received the fixed input, the mathematical questions, the authorized scope and the main agent's startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies with assessment histories and prior findings withheld.
I then checked the fixed input decisions, relevant review scopes, local source evidence and the full norm calculation following the history in C231 v1.
I received no proposer discussion or defenses.

The conclusion is uniform for fixed $\delta,A_0$ under (1), including arbitrary dependence of $c_\gamma$ on $\gamma$ in the chosen embedding.
The comparison with v12 concerns the method and the common range of the two statements.
For example, $M=2^{\lceil x^\delta/\log 2\rceil}$ and $a=M+1$ eventually meet the explicit numerical restrictions of v12 and satisfy $h(a)>x^{\delta/2}$.
Thus the permission to vary coefficients comes with a separate height restriction.
This is an intermediate proof review with no Task verdict.

### Height and support

The integral uses probability arclength, includes $\log|b|$ and counts roots with multiplicity.
Removing powers of $X$ and applying centered Jensen gives the stated formula even with boundary zeros.
At a prime of ramification index $e$ and residue degree $f$ the local degree $ef$ cancels the division by $e$ in the valuation extending the rational one, giving exactly the weight $f\log p/n_K$ on integer valuations.
Both complex embeddings of a pair occur.
These conventions give $h(a)=m(P_a)/\deg P_a$ and the product formula gives $h(a^{-1})=h(a)$.
Removing local contents and multiplying nonzero reductions proves multiplicativity of the finite norm, also for Laurent rows.
Factoring out $G$ gives the decomposition in the candidate with nonnegative terms since the absolute height of a polynomial is the sum of its nonzero root heights.
Every presentation has $P\mid G$ after a shift, even with common zeros.
Consequently $0<\mu\le H$ and each root is a nontorsion unit of height $\mu/d$.

Failure of the uniform estimate gives a sequence with $\tfrac18\log\log x-H\to+\infty$ and $d\to\infty$.
Along it $e^{8H}=o(\log x)$, and Voutier gives $\mu^{-1}=O(x^3)$.
I checked the common box at the actual height of the pair.
Division by the zero-free analytic denominator with log modulus given by the Poisson extension bounds each Taylor square sum by one.
Taking the mean over embeddings gives a single mass of total at most two.
In C147 v310 the inclusion of Gaussian lattices and the rotation of two copies give $A_s\le A_{\sqrt2 s}^2$.
The stage average in (6) there controls the earlier mass by the integrated translate differences.
For the remaining mass, close pairs cost at most $4\tau v$, and the integrated contribution from the other pairs is $O(\tau^2)$ by the summable estimate leading to (7).
The Gaussian cutoff loses at most $\tau/4$ of the integrated cardinality, so the resulting shift set controls any $2s_0$ retained indices.

The first independent rows are chosen before embedding, so division scales their maximal minors by the same triangular determinant at each embedding.
At full rank the product formula gives a lower bound $-2s_0H$ on the mean transformed log determinant.
At least $s_0$ rows outside the shift set give the upper bound $-2s_0H+(s_0/2)\log(2Cc)$ for $\tau=ce^{-4H}$, contradictory for $2Cc<1$.
Signed minors at the smaller rank give (9) with projective height at most $2sH$, and counting the box gives $\log s=O(\kappa^2)$.
A relation must involve both rows since shifts of a single nonzero polynomial are independent.

### The two choices of a relation

The rational polynomial $P$ divides every coefficient conjugate of $V$ because the full orbit consists of poles.
In the span of these conjugates, pivot coordinates specify unique rows fixed by the Galois group.
The minor bound at rank $p\le s$ costs $2psH+\log(p!)$ in projective height, with only $\log s$ added for the length of a primitive integral row.
This gives $J_0$ without a field degree factor.

For the minimal vanishing subsum, the shifted suffix at each gap of size $b$ has a nonzero integer norm of modulus at most $\exp(dJ_0-b\mu)$.
Adding over the gaps bounds the span by $dW_0$.
Choosing a minimal rational dependence inside these positions gives rank $t-1$ after evaluation by the invertible power basis matrix.
The signed minors are an algebraic integer multiple of the primitive vector by Bézout's identity on its entries.
The multiplier has nonnegative mean log modulus by its norm.
Averaging the determinant estimate over the splitting field gives $\log\ell(L)\le\log(t!)+(t-1)W_0\mu\le J_1$.
The same span and the length bound give (10) since $W_0\mu=(s-1)J_0$.
Rational minimality prevents any nonzero rational combination on proper support from vanishing at $\alpha$.
This applies to $XL'$ and gives simple zeros of $L$ on $\Omega$ by conjugacy.

We have $s,J_0,J_1,J_2\le x^{o(1)}$ and $W_0\le x^{3+o(1)}$.
In the cube argument $B\ge2$ eventually and $B^{s-1}\le\sqrt M$, so $M/\gcd(M,j)>W_0$.
Zero residues throughout would contradict full degree at this power.
The changed coefficients of $L_1$ still give a rational combination on nonempty proper support, so its value at $\alpha$ has nonzero norm.
At a prime dividing $M$, $j$ can have positive valuation and the congruence still bounds $v(L_1(\gamma))$ below by $\min(a_{\mathfrak p},v(L'(\gamma)))$.
The logarithm of its absolute norm is at most $d(u-\log B+J_2)$, with $\log B-J_2\ge u/(3s)$ eventually.
This proves (11) with the content of $L'$ intact.

### Projection, multiplicities and shortening

For the three lifts the image length parameter is bounded by $1+4sH+J_1+3\log s$ by the separate coefficient bounds and finite multiplicativity.
With $W=6\sqrt n R$ and $\eta=x^{-10}$ this gives $\log(2+J)=O(\kappa^2)$ and $\log R_*=O(\log x)$ in v9.
The short relations already include every collision of the input support.
In the projection to the complement of the chosen lattice, the first minimum bound applies in the real span both to the lattice and its dual.
The cyclic steps preserve coefficient lists because their second width is less than the first substitution exponent.
The height comparison in (A) transports each divisor, and the radical estimate counts the full excess after specialization.
In particular the bound on the radical quotient uses the transported radical and the radical of the image in that order.
The covolume bound gives $\log(2+Z)=O(n\log x)=o((\log x)^{3/2})$.

I checked the use of (A) without assuming that $Q_w$ covers every pole.
For one excess factor $A$, a different geometric factor vanishing at the same nonzero root contributes at least one further copy before the final radical, leaving at least the full multiplicity $j$ of $A_w$.
In the absence of such a factor the pole order is $j\operatorname{ord}_A D_0$, strictly larger than the order in $Q_w$.
On $\Omega$ these orders are both one, so this case occurs only among the other poles.
Their actual orders pay for $j h(\beta)$, including zero cost for torsion.
This gives the bound $2\eta+A_0(\log x)^{-3/2}$ separately for each $A$.

Since the functionals from the complementary minors span the real dual, some integral functional in this family has positive width $b\le Z$ on the support of $A$.
Absolute irreducibility persists there since a factorization would map back.
In rank at least two, C955 v1 applies to that single width.
The prime above $\lceil2\log(2+Z)\rceil$ and at most twice this integer meets its threshold and is at most $6\log(2+Z)$.
The resulting lower bound multiplied by $(\log x)^{3/2}$ tends to infinity.
Rank one gives binomials after choosing the primitive generator.
Division respects the cosets of its line, so the entire product for a direction divides the same $H_i$ with all multiplicities.
Its nonzero constant term allows the shift to an ordinary polynomial.
The fixed support point has a partner on each such line, giving at most $s-1$ directions and $\deg H_i\le Z$ by integral width.

The integer construction in C147 v311 uses consistent equations, free coordinates fixed modulo a pivot determinant and integral homogeneous directions to avoid the finitely many excluded hyperplanes.
It includes zero and full equation ranks.
It preserves the signed differences up to and including $T_0$ and keeps every other tested difference outside that interval.
All chosen pairs are tested, so distinct positions in the combined support stay distinct, and $dW_0<T_0$ preserves $L$ up to translation.
A surviving pair on each line gives $1\le T_i\le N$ after reversal, which preserves divisibility.
The logarithmic cost beyond $\log(2+u)$ in (14) is $O(\log x+n\log(2nR_*)+\log(2R))=o(x^{\delta/3})$.

### A different coefficient at each pole

Connected blocks translate as units because every edge keeps its signed difference.
Distinct blocks remain separated even when their order changes.
At a fixed $\gamma$, the Vandermonde matrix on the exponents bounds the order of either nonzero row by $s-1$.
For a nonzero prefix at a gap $b$, the finite coefficient maxima and the minimum of the two archimedean bounds give $b\mu/d\le h_{\rm coeff}+\log s$.
The common power at the cut disappears on averaging because $\gamma$ is a unit.
This uses the product formula for the actual prefix in a common field and requires no separate vanishing with unchanged coefficients at other roots.

For both translation lists, induction through the orders below the row order eliminates every differentiated translating monomial by the lower block vanishings.
The remaining integer multipliers have size at most $(1+sT_0)^i$ at order $i$.
The gap test separates the entries, and disjoint supports handle an identically zero derivative row.
Thus the minimum block order equals the row order, also for order zero and with infinite order for zero entries.
The preserved orders are $l,l-1$ for denominator and numerator respectively.

In $X=\gamma e^z$ the factorial ratio gives $l\theta^{l-1}U(\gamma)/\theta^l V(\gamma)=c_\gamma/M$.
The combined translated row has at most $s$ positions even at overlaps.
Its local coefficient bounds cost $\max(1,|c_\gamma|_{\mathfrak p})$ at finite primes and $2sM(1+sT_0)^s\max(1,|\sigma c_\gamma|)$ at infinity relative to the original joint maximum.
Together with the gap allowance this gives precisely the left side of (16).
The bound $u+x^{1+o(1)}$ for that side is eventually smaller than $T_0\mu/d\gg(1+u)x^7$.
Each combined block therefore vanishes separately and can be translated with its own power of $\gamma$.
This proves (15) for the new pair, including $l=1$.
Only the height of the one coefficient fixed for this test enters the estimate.
The chosen map works simultaneously for the whole orbit.

### Finite losses and the evaluation index

All denominator factors have nonzero images.
Further cancellation and $Q_{w'}=X^b L$ for some integer $b$ give (17) after removing one copy of $P$.
Since the coefficient lists survive, the positive log Gauss norms are unchanged and the original height bounds their sum in (18).
At a prime of $M$ the primitive denominator has norm one, so $\pi^{r_{\mathfrak p}}N_{\mathfrak p}$ is integral.
The factor $\gamma$ in $MN_{\mathfrak p}(\gamma)=c_\gamma\gamma P'(\gamma)D_{*,\mathfrak p}(\gamma)$ comes from $X-\gamma=\gamma t$ and is a local unit.
Only positive valuations of $c_\gamma$ reduce the lower bound.
Summing these with the place weights costs at most $h(c_\gamma^{-1})$ for each root, even if the primes contributing differ for every root.

The quotient of $(L/P)D_{\mathfrak p}$ by $D_{*,\mathfrak p}$ is integral by the norm-one divisor and integral dividend.
At $\gamma$ the product rule gives $P'(\gamma)(L/P)(\gamma)=L'(\gamma)$.
The two valuations on the left of the resulting inequality are nonnegative and its right side is at most $a_{\mathfrak p}$.
Thus truncating both terms still suffices even for $D_{\mathfrak p}(\gamma)=0$ or a negative right side.
Summation gives (20), with $dH$ for the common cost and at most $dx^{\delta/2}$ for the varying coefficients.

In (4) the unit constant term makes Laurent evaluation well defined.
The powers $1,X,\ldots,X^{d-1}$ identify the evaluation index with the length $v(\Delta)$ by integral elimination on the Vandermonde matrix.
For the map modulo $\pi^{ka}$ and $D^k$ the cokernel is a quotient of the original evaluation cokernel.
No injectivity after reduction is required.
The target length is $k b_a(D)$ including $ka$ at each zero.
Each quotient $D^jR/D^{j+1}R$ is an image of $R/DR$ in $R=R_{ka}$, so the source length is at most $k l_{ka}(D)$.
Dividing by $k$ proves (5) with one index cost, also for imprimitive or zero $D$ and in degree one.

For a check with colliding reductions take $O=\mathbb Z_{(2)}$, $P=(X-1)(X-3)$, $D=X-1$ and $a=1$.
Then $b_1(D)=2$ and $l_1(D)=1$ since imposing $D$ leaves the residue field.
The difference equals $v_2(\Delta)=1$.
This also illustrates why an unrestricted comparison at the same modulus without the index would fail.

On extending the field, diagonal valuations including infinite ones and the truncation level scale together by ramification.
The residue degree and normalization by $n_K$ then preserve both sums.
The identity $\Delta^2=\operatorname{disc}P$ and integrality give the factor $1/(2k)$ in (7).
Bounding the squared determinant by the product of squared row norms gives (8) directly, including the empty product for $d=1$.
For $k=\lceil x\rceil$ the cost is at most $(dx+2(d-1)H)/(2k)=O(d)$.
Primitive representatives multiply up to local units and the image of multiplication by the first factor bounds the additional length from the second.
Thus (7) can be used once on $D$ before splitting the length, also when $D=1$.

### The larger modulus and the final exponents

I checked v10 with $F=L$, $W=W_0$, the present $J_2$ in place of its $J_0$, and modulus $M^k$.
The relation has constant term, at most $s$ terms and the nonvanishing norm bound (10) for every proper nonempty subsum.
Each monic $D_i$ divides a single $H_i$ of degree at most $Z$ with between two and $s$ terms.
After splitting, nonunit constants give invertible primitive factors modulo the local prime power.
For the remaining constants the Euler determinant on the exponents bounds the sum of the valuations of root differences after deleting at most $r-1$ positions for an $r$-term multiple.
The resulting classes have at most $r-1$ members even with repetitions.
The two maps in v10 (5)–(6) put the external sum of the scaled pieces in one subquotient and cost at most twice the separation exponent per generator.
On a linear quotient the distinguished coefficient has zero image if all specialized coefficients vanish modulo the prime power.
Otherwise let $t$ be the minimum valuation of the specialized coefficients on that quotient $V_\lambda$.
Dividing the relation by $\pi^t$ gives an annihilator of $\pi^t V_\lambda$, which contains the image of the distinguished coefficient.
Its nonzero reduction has width at most $w$, so the multiple needs at most $w$ generators over the valuation ring.
This explains why the distinguished coefficient costs at most $r-1$ times its length in the original ring.

The simultaneous approximation fixes the greatest common divisor $g$ of the approximating index and $T_i$ before localization.
If $T_i/g\le W_0$, monic division gives the first term of (21).
Otherwise the terms of $L$ whose exponents are multiples of $T_i/g$ form a proper subsum containing the constant, by full power degree.
Its determinant cost and the valuation sum of the integer exponent determinant are independent of the truncation.
Only the two width bounds use $ku$.
Dividing by $du$ thus gives exactly the factors of $k$ in (21).

With $\log B_0=x^{\delta/2}+O(1)$ and $\log k=O(\log x)$, the two log width bounds are $-x+x^{\delta/2+o(1)}$ and $-x^{\delta/2}+2x^{\delta/3}+x^{o(1)}$.
The remaining fraction is at most $x^{-\delta/2+o(1)}$.
Both width terms and the fraction are $o(s^{-2})$ for every fixed $0<\delta\le1$.
Summing at most $s-1$ directions and using $s(H+1+x^{\delta/2})/u=o(1)$ leaves $o(du/s)$ beyond the derivative in (20).
This contradicts the saving $du/(3s)$ in (11) and proves (2).

### Moments and strict records

The series at zero has vanishing constant and coefficient $-M^{-1}\sum_y w_y y^{-j}$ for $j\ge1$.
Multiplication by the integral $G$ through degree $n_E$ accounts for every coefficient of $F$, including the top one.
Its integrality and the monicity of $G$ give joint finite maxima one.
Each pole has coefficient $w_y/M$ in the required coordinate and each phase has modulus one at every embedding.
The mean denominator contribution is exactly $\sum_E h(y)$ by the unit hypothesis.

At each embedding the two expansions of $z/(z-y)$ separate the constant and kernels evaluated at $z$ or $\bar z$.
Splitting real and imaginary parts by sign on each list gives at most eight nonnegative groups, each of mass at most $n_E/M$.
The constant has modulus at most $n_E/M$.
Each kernel has nonnegative real part, so $|1+\mathcal K|$ dominates both one and $|\mathcal K|$.
The reduced numerator and denominator of $1+\mathcal K$ have no zeros in the open disk and centered Jensen includes their boundary singularities.
Conjugation preserves arclength.
Bounding the sum by nine times the product of the nine maxima gives exactly $\log 9+9\log(1+n_E/M)$, proving (3).

Bounded degree and measure at most $\log 2$ give finitely many integer polynomials by the coefficient bounds including the leading coefficient.
Thus the degrees of shrinking records diverge.
Strict decrease excludes zero roots and proper positive-measure factors, and the constant coefficient has modulus one below $\log 2$.
For a degree drop to $L_0=\mathbb Q(\alpha^j)$, the extensions of any embedding of $L_0$ give the same modulus for $\alpha$.
The relative norm $\beta$ is a unit of smaller degree with total logarithmic measure $\mu/[L_0:\mathbb Q(\beta)]>0$, contradicting strict decrease even at equality with $\mu$.
Finally $\sum_\Omega h(\gamma)=\mu$, and under $n_E/M\le\log\log x$ the whole left side of (3) is $o(\log\log x)$.
This establishes the asserted exclusion.

### Evidence and limits

I checked the cited mathematical interfaces directly and compared them with the selected findings after my initial review.
The pre-assessment bodies through their final prose newlines of C1028 v9 through v12 and C904 v309 match the digests in their corresponding findings.
R2861 covers the common box and rational rows independently.
R515 records a self-review of the norm argument, which I checked by the embedding count above.
I checked source statements and inspection limits through the local records bound below.
I did not reopen the original publications.
Voutier's determinant and numerical proof, the proof of the minimum theorem and the central binomial estimates for the prime interval remain outside this review.
I used no asymmetric estimate, external formal verification or conjectural construction.
The unrestricted comparison (7) leaves (2) subject to both modulus restrictions and the stated pole and height conditions.
The argument supplies no construction of the required corrections on shrinking inputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Comparison with v12](../../claims/Yin_C_G1028_v19.md#origin) | I distinguished the two coefficient ranges and the change in the divisibility argument. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G1028_v19.md#statement) | I checked the normalizations, polynomial and modulus hypotheses, all coefficient quantifiers and (2) for every presentation. |
| [Finding](#finding) | [Moment consequence](../../claims/Yin_C_G1028_v19.md#phases) | I checked the finite list, the range of moments, (3) and the eventual exclusion. |
| [Finding](#finding) | [Evaluation and length](../../claims/Yin_C_G1028_v19.md#comparison) | I checked (4) through (8), including the scaled modulus, zero values, field extension and the discriminant. |
| [Finding](#finding) | [Integer relation](../../claims/Yin_C_G1028_v19.md#relation) | I checked failure of uniformity, the common box, descent, both minimalities and (9) through (10). |
| [Finding](#finding) | [Truncated valuations](../../claims/Yin_C_G1028_v19.md#derivative) | I checked the approximation, full power degree and the fixed derivative content in (11). |
| [Finding](#finding) | [Extra denominator factors](../../claims/Yin_C_G1028_v19.md#factors) | I checked (12) and (13) with actual pole orders, geometric collisions and multiplicities on each line. |
| [Finding](#finding) | [New exponents](../../claims/Yin_C_G1028_v19.md#move) | I checked signed differences, the preserved relation, orientations and (14). |
| [Finding](#finding) | [Local leading terms](../../claims/Yin_C_G1028_v19.md#blocks) | I checked the minimum orders and (15) through (16) with a different algebraic coefficient at every root. |
| [Finding](#finding) | [Finite contribution](../../claims/Yin_C_G1028_v19.md#loss) | I checked local normalization, division, both signs of the valuation and the truncations in (17) through (20). |
| [Finding](#finding) | [Length at a higher power](../../claims/Yin_C_G1028_v19.md#sum) | I checked (21), all exponents, the empty product and the total cost against (11). |
| [Finding](#finding) | [Phase weights](../../claims/Yin_C_G1028_v19.md#circle) | I checked integrality, the nine terms, Jensen, norm descent and the strict record limit. |
| [Finding](#finding) | [Range of the proof](../../claims/Yin_C_G1028_v19.md#scope) | I checked the source boundaries and the roles of the modulus and extra poles. |
| [Finding](#finding) | [Common rational value](../../claims/Yin_C_G1028_v12.md#statement) | I compared the first numerical alternative in (3) with the conditions in v19. |
| [Finding](#finding) | [Height scales](../../claims/Yin_C_G1028_v12.md#scales) | I checked the direct size branch and the common box in (7). |
| [Finding](#finding) | [Rational dependence](../../claims/Yin_C_G1028_v12.md#circuit) | I checked (8) and the auxiliary relation preceding the quotient bound (9). |
| [Finding](#finding) | [Geometric factors](../../claims/Yin_C_G1028_v12.md#directions) | I checked (10) through (13) with a budget for other poles and a sparse multiple in each direction. |
| [Finding](#finding) | [Support translation](../../claims/Yin_C_G1028_v12.md#move) | I compared the cutoff and span estimate with the direct bound on the new modulus. |
| [Finding](#finding) | [Cancellation orders](../../claims/Yin_C_G1028_v12.md#orders) | I checked which block arguments survive a change from one integer to separate algebraic values. |
| [Finding](#finding) | [Rational divisibility](../../claims/Yin_C_G1028_v12.md#lengths) | I identified where the old argument uses a common numerator invertible modulo the modulus. |
| [Finding](#finding) | [Earlier length bound](../../claims/Yin_C_G1028_v12.md#sum) | I compared the two width terms before changing the modulus. |
| [Finding](#finding) | [Alternative hypotheses](../../claims/Yin_C_G1028_v12.md#limits) | I checked the separation of the explicit size branch from the asymmetric estimate. |
| [Finding](#finding) | [Local heights](../../claims/Yin_C_G0904_v313.md#places) | I checked the normalized places, finite norm, field extension and uncancelled identity (7). |
| [Finding](#finding) | [Common support](../../claims/Yin_C_G0904_v309.md#box) | I checked the shift size, retained rows and height at the actual value of the pair. |
| [Finding](#finding) | [Rational pivot rows](../../claims/Yin_C_G0904_v309.md#descent) | I checked (5) and (6) on the coefficient subvector for the denominator. |
| [Finding](#finding) | [Analytic division](../../claims/Yin_C_G0904_v284.md#rows) | I checked the initial independent rows and both determinant bounds for the same embeddings. |
| [Finding](#finding) | [Common shifts](../../claims/Yin_C_G0147_v310.md#shifts) | I checked (1) and (2) for the averaged mass and every permitted set of row indices. |
| [Finding](#finding) | [Gaussian overlap](../../claims/Yin_C_G0147_v310.md#affinity) | I checked inclusion, perpendicular shifts and the change of scale in (3). |
| [Finding](#finding) | [Mass selection](../../claims/Yin_C_G0147_v310.md#stages) | I checked the single stage average and the exponent in (5). |
| [Finding](#finding) | [Integrated excess](../../claims/Yin_C_G0147_v310.md#bounds) | I checked the close pair bound and the sum over all other pairs. |
| [Finding](#finding) | [Finite support](../../claims/Yin_C_G0147_v310.md#cutoff) | I checked the loss in integrated cardinality and the resulting box radius. |
| [Finding](#finding) | [Norm across a gap](../../claims/Yin_C_G1028_v11.md#width) | I checked the nonzero shifted suffix and the product bound at the conjugates. |
| [Finding](#finding) | [Primitive coefficients](../../claims/Yin_C_G1028_v11.md#derivative) | I checked the rank, the integral multiple of the primitive vector and the conjugate average in (7). |
| [Finding](#finding) | [Polynomial height](../../claims/Yin_C_G1028_v9.md#heights) | I checked finite contents, the image length budget and the sum of individual root heights. |
| [Finding](#finding) | [Common projection](../../claims/Yin_C_G1028_v9.md#statement) | I checked the diameter, precision, radius and both conclusions of (A) for the two maps. |
| [Finding](#finding) | [Projected lattice](../../claims/Yin_C_G1028_v9.md#flag) | I checked the short kernel, both first minima and the cyclic width bound. |
| [Finding](#finding) | [Accumulation of multiplicities](../../claims/Yin_C_G1028_v9.md#sum) | I checked the transported divisor and the excess after the final radical. |
| [Finding](#finding) | [Multiplicity comparison](../../claims/Yin_C_G1028_v9.md#poles) | I checked the collision calculation at a single factor and the new allowance for other poles. |
| [Finding](#finding) | [Integral directions](../../claims/Yin_C_G1028_v9.md#directions) | I checked the rank threshold, primitive lines, counts and surviving pairs. |
| [Finding](#finding) | [Box growth](../../claims/Yin_C_G1028_v9.md#size) | I checked the three supports and the radius and width estimates with the chosen precision. |
| [Finding](#finding) | [Width inequality](../../claims/Yin_C_G0955_v1.md#statement) | I checked (2) on the difference lattice of one absolutely irreducible factor. |
| [Finding](#finding) | [Prime choice](../../claims/Yin_C_G0955_v1.md#rates) | I checked the two logarithmic losses giving the constant in (2). |
| [Finding](#finding) | [Integer substitution](../../claims/Yin_C_G0147_v311.md#vector) | I checked the integral solution of (6), the exclusions and the size bound for arbitrary cutoff. |
| [Finding](#finding) | [Gap inequality](../../claims/Yin_C_G0904_v286.md#cut) | I checked the product formula for one unit and a row over an arbitrary common field. |
| [Finding](#finding) | [Lenstra attribution](../../claims/Yin_C_G0345_v250.md#cuts) | I checked the attribution to Proposition 2.3 and the two sides at a gap. |
| [Finding](#finding) | [Local module](../../claims/Yin_C_G1028_v10.md#statement) | I checked the hypotheses for the local product on unit roots. |
| [Finding](#finding) | [Root classes](../../claims/Yin_C_G1028_v10.md#distances) | I checked the Taylor coefficient argument with repeated roots and the separation exponent. |
| [Finding](#finding) | [Common subquotient](../../claims/Yin_C_G1028_v10.md#separation) | I checked the two maps in (5) and (6) and the cost per generator. |
| [Finding](#finding) | [Cyclic quotients](../../claims/Yin_C_G1028_v10.md#width) | I checked division on a multiple of the module and the width cost in (7). |
| [Finding](#finding) | [Weighted length](../../claims/Yin_C_G1028_v10.md#global) | I checked (8) through (10) with the full relation and the larger modulus. |
| [Finding](#finding) | [Common subsum](../../claims/Yin_C_G1028_v10.md#approximation) | I checked both branches, removal of nonunit constants and independence of the determinant costs from the modulus. |
| [Finding](#finding) | [Triangular identity](../../claims/Yin_C_G0904_v331.md#moments) | I compared (8) with multiplication of the series at zero through the top degree. |
| [Finding](#finding) | [Boundary means](../../claims/Yin_C_G0992_v1.md#circle) | I checked the kernel decomposition and Jensen step for each positive group. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment, factor removal and the strict comparison under a degree drop. |
| [Finding](#finding) | [Relative norm](../../claims/Yin_C_G0231_v1.md#all-positive-power-existence-descent) | I checked (17) through (19) using the common modulus in each embedding fiber. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in Section 1, pages 1–2. |
| [Finding](#finding) | [Root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction from Jensen with powers at zero removed. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, Section 1.2, (1.2) for the polynomial and both parts of the reduced kernel quotient. |
| [Finding](#finding) | [BGH21 v5](../literature/BGH21/Yin_U001.md#normalization) | I checked Section 2, page 4 for integer valuations, residue norms and height weights. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient, both complex embeddings and division by degree. |
| [Finding](#finding) | [Mahler discriminant bound](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked Section 9, (33) and its direct squared determinant proof. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | I used the inspected statement of Corollary 2 for a nonzero nontorsion root of degree at least two. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked the 2022 edition statements on the fixed field and transitivity used in the two minor arguments. |
| [Finding](#finding) | [Dirichlet attribution](../literature/EPF26/readme.md#dirichlet-simultaneous-selected-attribution) | I checked the denominator and error on Lecture 10, page 8 against the local cube proof. |
| [Finding](#finding) | [RS17 v3](../literature/RS17/readme.md#edition) | I checked the inspected translate inequality, Corollary 2.2 (4c) and Proposition 4.3 for Gaussian overlap. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | I checked the Euclidean consequence of Theorem 1.3 in the real spans of the projected lattice and its dual. |
| [Finding](#finding) | [Erd32](../literature/Erd32/Yin_U001.md#erd32-u001) | I checked the prime interval and both endpoints in Sections 4–5 for the two prime choices. |
| [Finding](#finding) | [R2861](Yin_R_G2861_v1.md#finding) | I checked the independently reviewed scope of the common box and rational descent for C904 v309. |
| [Finding](#finding) | [R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) | I checked the self-reviewed scope of the embedding count in C231 v1. |
| [Finding](#finding) | [R3318](Yin_R_G3318_v1.md#finding) | I compared the fixed v9 input and the check of geometric multiplicities and widths. |
| [Finding](#finding) | [R3319](Yin_R_G3319_v1.md#finding) | I checked coverage of the v9 divisor and radical estimates for a common quotient. |
| [Finding](#finding) | [R3323](Yin_R_G3323_v1.md#finding) | I checked coverage of v10 (10) and the uniform length normalization. |
| [Finding](#finding) | [R3324](Yin_R_G3324_v1.md#finding) | I compared the two branches of v10 and the common determinant charge. |
| [Finding](#finding) | [R3320](Yin_R_G3320_v1.md#finding) | I checked coverage of the two minimality conditions in v11. |
| [Finding](#finding) | [R3321](Yin_R_G3321_v1.md#finding) | I compared the v11 minor and simultaneous residue checks. |
| [Finding](#finding) | [R3326](Yin_R_G3326_v1.md#finding) | I checked the v12 scope for the geometric factors and the derivative. |
| [Finding](#finding) | [R3327](Yin_R_G3327_v1.md#finding) | I compared the v12 block calculation with the changed coefficient hypothesis. |
