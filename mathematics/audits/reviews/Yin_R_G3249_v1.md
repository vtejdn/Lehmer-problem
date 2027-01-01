---
author: Yin
---

# Weighted products and concentration of critical points in polynomial preimages

## Finding

At 2027-01-01T09:25 UTC I found no mathematical gap in the [statement of C1022 v14](../../claims/Yin_C_G1022_v14.md#statement) or its full argument, including (1)–(24), the examples and the stated limits.
The SHA-256 of the entire working file I inspected was `6BE24D0056A4ED0AD8DF921EA3388B451107C4787585AC94B4594F2A553BD862`.
Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the scope of the underlying question and the requested points of scrutiny.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
I then checked the applicable input decisions, earlier findings and source evidence.
I received no proof development discussion or author defense.
This review covers the intermediate Claim alone.

### Arithmetic and collisions

Each critical point $c$ with nonzero value contributes exactly $h_c$ copies of the factor $T-B(c)$ to the monic resultant $Q$, including when $c=0$.
The unit resultant makes every difference between a root of $B$ and a root of $U$ a unit, so $S(c)$ and $B(c)$ are units too.
The full lift in v8 includes both reciprocal contributions even at the signs, giving total measure $2\tau$ by the zero sum of the signed logarithms.
For any zero-measure factor separately, its unit constant term forces all conjugates onto the circle and the bounded integral polynomials on their powers force torsion.
The exclusion in v8 concerns the whole ring of values, so it applies even when other factors have positive measure.
In its descent the reduction of $J$ has order $s$ because the powers of the uniformizer have distinct orders modulo $se$.
Thus $a(J)/g$ is a unit at the uniformizer, and cancellation gives (9) of v8.
A root of unity of order greater than two would have a power of odd prime order or of order four.
In the corresponding totally ramified local field that power would have representative $1+T$ with derivative one and different of positive order.
Any nonzero critical value outside $Z$ is therefore a sign.
The positive factors retain all their conjugates, including those on the circle.
Consequently $2\le D\le b-1$, the interval for $\eta$ is nonempty and every nonzero critical modulus lies between $\exp(-\tau)$ and $\exp(\tau)$.
The identities $\sum p_c=1$, $\sum u_c=t_\beta/s_\beta\le1$ and $\sum e_cu_c=1+t_\beta/s_\beta$ hold separately in each fiber.
Concavity and $1+b/D\le \mathrm e b/D$ give (4).

For $c\in C_\beta$ and $z\in C_\gamma$ with $\beta\ne\gamma$, the coefficient of $\log|c-z|$ for the ordered pair $(c,z)$ is $aj/s$ in the notation of (5).
Reversing the pair adds $aj/t$.
Cauchy–Schwarz with the two factors $ta\sqrt{j+1}$ and $sj\sqrt{a+1}$ gives (5) because $j/(a(j+1))+a/(j(a+1))\le1$.
For $a=1$ the required comparison is $1/(2j)\le1/(j+1)$, and for $a,j\ge2$ the two terms are each at most one half.
The excess coefficient is a nonnegative rational number constant on each orbit, even for pairs from different point factors.
Splitting it equally over the two ordered differences and clearing denominators gives an invariant nonzero algebraic integer in $\mathbb Q$.
This justifies increasing the coefficients after summation even when some distances are below one.
The same argument gives $L\ge0$ with the original ordered weights.

Monic division removes all the factors $(X-z)^{h_z+1}$ over $\gamma$ simultaneously from $B-\gamma$.
Evaluating the quotient at $c$ leaves an algebraic integer with nonzero numerator $\beta-\gamma$.
The two weighted denominators have precisely the coefficients on the right of (5), and the numerator weights sum over the two fibers to $t/(s+t)+s/(s+t)=1$.
This proves the upper bound $\tfrac12\log\Delta(V)$ with all collisions retained.
For the signs, removing powers $h_z$ suffices and the identical orbit argument gives $0\le L_\pm\le D\log(1+\exp(2\tau))$ even for empty sign fibers.

In the single-factor case preserving the block of $c$ is equivalent to fixing $B(c)$, so the block stabilizer has fixed field $K$.
Each embedding of $K$ gives $k$ points and the coefficient on an ordered cross pair is $1/k$ for every $h$.
I verified the determinant in C904 v296 directly.
In the product basis of $\mathcal O_K[c]$, removing each block Vandermonde leaves $k$ copies of the embedding matrix of an integral basis of $K$.
Passing to the power basis of $\mathbb Z[c]$ multiplies the squared absolute determinant by $I^2$.
Cancelling the within-block products leaves $D_K^k I^2$ over ordered cross pairs, giving (2).

### Coefficients and close values

Integrating $bGU$ at $c$ gives leading coefficient $b\beta/(e_c\rho_c)$ in (6), including the residue $b\beta/B''(c)$ of $S/U$ when $h_c=1$.
The weighted unit logarithms vanish by applying the orbit argument to both $S(c)$ and its inverse.
The factor $W_c$ cancels exactly the other points in the same fiber.
Since $u_ch_c=p_c$, the remaining terms give (7) with loss at most $DT_0+2D$.

The two signs are distinct from the roots of $V$ and multiply its discriminant in absolute value by $4|V(1)V(-1)|^2\ge4$.
I checked (13) of C992 v31 on the $N$ simple nodes of $V_*$.
Using original rows in order of modulus divides the Vandermonde determinant by each edge difference once.
With $d$ earlier neighbors the monomial of degree $i\ge d$ contributes at most $\binom{i}{d}\max(1,|z|)^{i-d}$ in the row at $z$.
Thus the row norm costs at most $N^{d+1/2}\max(1,|z|)^{N-1}$, with unrestricted vertex degrees.
Subtracting $\log N$ per short edge cancels the edge cost and combining with the bound for $L$ cancels the discriminant loss.
The remaining excess over $\tfrac12 D\log D$ is at most $(D+1)/256+1+\log(D+2)\le3D$.

### Disks, exterior angles and means

The exterior parameter in v7 is $\sigma_B=2\tau$ with repetitions.
The germ at infinity is simple in the rescaled variable, and the rotated branches remain distinct by simplicity and their different leading terms.
They exhaust each exterior fiber, giving an injective inverse on $|w|>R$ with the normalization in v6.
The reciprocal map based at any omitted $a$ extends with derivative one at zero.
The quarter theorem bounds the diameter by $4R'$, and the growth theorem gives $|x-c|\ge R(\exp(q)+\exp(-q)-2)\ge q^2$, proving (9).
Rescaling the second coefficient gives (8) on any open disk of the stated radius.

In (10) the local power coordinate from (6) gives $|X_c'(0)|=(e_c|\rho_c|/b)^{1/e_c}$.
A compact radial segment lifts in a bounded set whose limits remain in the original component.
For $0<|z|^{e_c}<a$ the target $\beta\exp(z^{e_c})$ differs from $\beta$ and every limiting root in that component is simple.
Separated inverse neighborhoods on a finite subdivision persist for nearby rays and give a holomorphic continuation from the same germ.
Coincident images force equal powers, and a nontrivial rotation giving coincidence would identify two germs with different derivatives.
This proves injectivity also when other critical points share the value.
For the two chart radii the exponential estimate puts the images in the prescribed disks, and $\delta_\beta/2\le1/2<\exp(-\tau)$ excludes zero in the second case.

At $s=\eta/8$ the real part of $v$ is at least $7\eta/64$ and $|v|\le\sqrt{85}\eta/64<\eta/4$.
Each of the $e_c$ roots varies continuously and determines an exterior arc of angular length $\eta/(16b)$.
For a common center, equality of exterior points forces equality of the two angles $\theta$ by the interval length and then equality of the roots by injectivity of $X_c$.
At a shared exterior angle the radius is the same, so the two lifted paths have the same endpoint.
Each image stays within $a=\exp(\tau+\eta/4)\eta/4$ of its own center value.
The center values differ by at most $2a$ and $3a<\eta$, so the union connects the critical points inside each inverse image.
This contradicts membership in $\mathcal A_\eta$ for distinct centers, including centers above one value.

Differentiation gives (11) with the term $-s/b$ from $|w|$.
The harmonic logarithm of the normalized derivative has mean zero.
The angular error from sampling is bounded by the maximum angular derivative times $\pi/e_c$, hence by $4\pi/[e_c(2^{1/e_c}-1)]<19$ uniformly.
For $g$ the exterior disk estimate and the maximum principle at radius $1/2$ give $|g'|\le16/(1-r)$.
The radial Laplacian identity gives monotonicity of $J_q$, and $r/(1-r)+\log(1-r)\le r^2/(1-r)$ yields $\log J_q\le256q^2\log(1/(1-r))$.
At the selected radius $1-r\ge3\eta/(64b)$, giving (12).

The angular probability of each arc is $\ell=\eta/(32\pi b)$.
Disjointness gives $f\le1$ and the total mass is at most $2D\ell$.
Averaging (11) costs at most $20\sum e_cu_c\le40D$.
The concavity bound increases up to $2D\ell<1/2$ since $\log(2/m_f)>1$ there.
The stated $q$ gives $1024q^2 X_0=Y_0$ and the integral divided by $\ell$ is at most $64D\sqrt{X_0/Y_0}(2Y_0+4)\le384DA$.
The zero mass case contributes zero, so (13) follows.

### Circle energies

For (14) the quarter theorem gives twice the selected radius for a point of $\mathcal B_\eta$.
Its closed disk maps within $\delta_\beta/2$ of $\beta$ and has radius at most $32$.
For the other disks (9) gives $\log|B|\le2\tau+b/t$.
All the inner circles lie strictly below the level $K_\beta$.
The monic fiber product followed by the circle mean gives $P_{\nu_\beta}=b^{-1}\log\max(K_\beta,|B|)$.
The jump of its normal derivative is $|B'|/(bK_\beta)$, the angular density on the $b$ sheets multiplied by $2\pi$.
Each inner circle contributes the jump $h_c/r_c$.

The potentials are continuous with locally bounded one-sided gradients, so deleting small neighborhoods of circle intersections and tangencies costs a vanishing boundary term.
Equal total masses cancel the logarithm at infinity and leave decay of orders one and two for the potential and its gradient.
The sign in (15) follows from $\Delta v_\beta=2\pi(\mu_\beta-t\nu_\beta)$.
The outer potential is constant on both supports and the mixed integrals agree by the finite circle means.
The self terms have coefficient $h_c^2$ and the distinct terms have ordered coefficient $h_ch_z$.
A second circle average bounds the latter logarithms below by $\log|c-z|$ even for overlapping circles.
Division by $s_\beta$ and $t^2\log K_\beta/b\le4t\le4s_\beta$ give (16).
Substitution of $e_c\log r_c=\log(e_c/b)+\log|\rho_c|+\log\delta_\beta-(e_c+1)\log8$ gives coefficient $+1$ on $\log r_c$ in (17).

### Components and flux

For $R_1>8\delta$ the two target disks of radii $R_1/2$ and $2\delta$ contain both values and omit every other critical value.
Properness on each component and the local power coordinates make its degree $n$ constant with multiplicity.
The cut disks are star-shaped about the same regular midpoint.
The permutations across the two cuts have cycles of lengths $h_c+1$ and hence use $j_\beta+j_\gamma$ transpositions in total.
After deleting the two finite fibers the component remains path connected.
Perturbing intermediate vertices off the preimage of the line ensures finitely many contacts on each segment.
Thus crossings generate a transitive action and the graph of transpositions has at least $n-1$ edges.
The shorter cuts retain both permutations, so all midpoint labels still connect and every point above the smaller disk can reach a label.
This proves both parts of (18) for each component.

The inequality $n\ge j_\alpha+\#(C_\alpha\cap\Omega)$ excludes two critical points over just one endpoint in a component with no critical point over the other.
A component with several critical points lies inside both larger inverse images since $R_1/2+\delta<\eta$.
For a singleton critical point the actual selection is retained.
Consequently $j_\alpha^*$ is either zero or $j_\alpha$ in each component.

The selected disks lie over $|B-\beta|<3\delta/2$ in their own component.
Cancellation in $P_\Omega/(B-\beta)$ and the boundary diameter bound give $|P_\Omega|\le32^n4\delta/R_1$ on the connected smaller preimage.
The resulting cover by $n$ disks bounds its diameter by twice the sum of their radii.
This gives (19) since $\log32+(\log4)/n\le\log128$.

On the regular annulus the area change counts exactly $n$ sheets in (20).
For almost every intermediate radius the circle intersections with the level are transverse or empty, since the restrictions are trigonometric polynomials and a constant restriction excludes just one level.
Summing the flux over every boundary curve with the outward normal counts each circle by $h_c/r_c$ times its arclength inside $O_r$.
The outer measure is absent there, and partially included circles contribute nonnegatively.
Every selected circle contributes $2\pi h_c$ in full.
Integrating with $d\log r$ gives the scalar product with $\nabla g_1$ since the normal length element is $d\log r/|\nabla g_1|$.
Cauchy–Schwarz against (20) gives the lower bound $(j_\alpha^*)^2(l-\log4)/n$ after division by $2\pi$.
For a fixed endpoint these regions are disjoint across components and a second isolated pair cannot use the same endpoint.
Thus (22) consumes each available energy at most once.

### Pair counting and constants

The nearest-distance contribution, contraction and energy on the same component leave coefficient
$$
\frac{j_\alpha^*}{s_\alpha}\left(1-\frac{1+j_\alpha^*}{n}\right)
$$
on the full interval of logarithmic length $l$.
It vanishes for an unselected endpoint and for a selected singleton with $n=1+j_\alpha$.
Otherwise (18) bounds it by $j_\alpha j_{\alpha'}/[s_\alpha(1+j_\alpha+j_{\alpha'})]$.
Both endpoints use the same components, and $\sum_\Omega j_\alpha=t_\alpha$ counts all multiplicities.
After omitting zero denominators, Cauchy–Schwarz gives $\sum j_\beta^2/(j_\beta+j_\gamma)\ge t_\beta^2/(t_\beta+t_\gamma)$.
Subtracting from $t_\beta$ and using $s_\alpha\ge t_\alpha$ proves (24) with total coefficient at most one.

The error from $\log4$ is at most $2D$ since $j_\alpha^*\le n$.
The costs from $\log(128n)$ and the other radii are at most $5D+2DT_0$ by disjoint endpoints and $n\le1+t_\beta+t_\gamma$.
The short isolated ranges cost at most $\log8$ extra per pair, hence at most $2D$.
Each isolated pair is charged once over its entire range, including ranges crossing several dyadic intervals.
In the remaining graph a pair with a sign costs at most one and an isolated vertex costs zero.
For $k\ge3$ a spanning tree supplies $k-1$ edges and the ends of a two-edge path give a distinct edge at distance below $2r$.
Different components have disjoint vertex sets.
The resulting count is bounded by the number of all edges at distance below $2r$.
Integrating that upper bound with $dr/r$ gives exactly the unordered sum $E$ because $2r_0=1/N$.
Ties affect only individual thresholds.
The combined error is at most $9D+2DT_0\le11DT_0$, proving (23).

The self terms on $\mathcal A_\eta$ cost at most $2DT_0$.
On $\mathcal B_\eta$ the two logarithmic costs give $u_c(e_c+1)=p_c(1+2/h_c)$, bounded by $p_c(1+2/H)$.
The $\log4$ and $\log8$ terms cost at most $2D$ and $7D$ because $\sum_{C_\beta}u_c(e_c+1)\le3$.
With $1\le T_0\le A$ I obtain $430+4+2+2+7+11=456$ in the upper bound for $\Sigma$ and $459$ after (7).
The first line of (1) thus allows $500$, and absorbing $3D$ into $3DA$ leaves room for $512$ in the second line.

Every contributing factor has $0<m(P)\le\tau$ and integer discriminant of absolute value at least one, so (16) of v8 forces $D\to\infty$.
As a check, bounded degrees and moduli at most $\exp(1/256)$ would leave only finitely many possible monic integral factors.
The proposed maximum defining $\eta$ is eventually admissible and gives $\log(1/\eta)\le\frac12\log\log b$.
Hence $A/\log b\to0$ under the assumed degree ratio.
Division by $1+2/H$ preserves the uniform error, giving (3) and both special lower bounds.

### Controls and limits

For $X^b$ the product is empty.
For $(X^n-1)^q$ the point at zero has order $n-1$ in $U$ and $\rho_0=-1$.
At $n=2$ direct differentiation of the normalized square root gives the stated growth $\sqrt{b/2}$ asymptotically.
Subtracting $(-1)^m$ from $(X^n-1)^m$ gives order $n$ at zero and the remaining critical points have order $m-1$ in $U$ above one sign.
These cases require no $H$.

For the quartic, $\xi^2=\xi+1$ gives $D_0(\xi)=-5\xi-3$, value discriminant $125$ and ordered point product $5$.
Powers preserve the distinct moduli and multiply the measure by $q$.
For $D_0(X^m)$ the extra point contributes $(T+1)^{m-1}$.
The two blocks give ordered product $5^m$, weight $1/m$ and within-block discriminant product $m^{2m}$, with measure $5m\log\varphi$.
At $m=2$ the norm $-1$ excludes a square in $K$, and $\mathcal O_K=\mathbb Z[\xi]\subseteq\mathbb Z[c]$ gives $I=1$.
Thus $400=16\cdot25$ agrees with (2).
These examples test identities outside the small positive range.
The comparison retains $E$ and the loss involving $M_\eta$.
It supplies neither an individual lower bound from the mixed products nor a uniform positive gap for the family or for all integer polynomials.

### Source evidence and scope of reliance

I checked the cited local source records and the relevant passages in the retained editions.
JT26 §2 uses the absolute monic resultant product, and its audit makes the signed convention explicit.
Den09 §1 provides the logarithmic integral with Haar probability.
The root sum follows from Hay59 (1.2) after removing zeros at the origin and retaining the leading coefficient.
Boundary logarithms are integrable and the same circle calculation gives the two potentials, including a circle centered at the evaluation point.
Smy08 §9 gives the squared difference convention.
I accept these inputs at the stated scopes.

I checked Hay59, TIFR 17, Part III §3.1, printed pages 73–81, Theorems 1–3, for the normalized coefficient, omitted-value and upper growth bounds.
The area calculation uses the squared derivative and the weights $n|b_n|^2$ in the reciprocal series, as clarified in the edition note.
I accept the three inequalities used here.
EP17 v1, Theorem 3 and (3), supplies the ordered row method, and Pri11 v1, (4.17)–(4.18), supplies the circle regularization and Green identity method with the opposite potential sign.
The determinant estimate and the identity with unequal radii, unequal masses and a polynomial outer level are justified by the local arguments.
I found no unresolved source issue for these uses.
My source inspection was limited to the cited interfaces and selected proof steps.

The selected decisions for C1022 v6–v8, C992 v31, C904 v296 and C933 v233 cover the cited inputs.
For v6–v8, C992 v31 and C933 v233 the text before assessment history with LF endings and one final newline reproduces the respective earlier review hashes.
The analogous comparison for C904 v296 did not reproduce the whole-file hash in R2236 and R2237.
I checked the current block calculation above independently and make no claim of historical byte identity for that file.
I used prior findings only to check coverage of established inputs.
This review makes no Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v14 statement](../../claims/Yin_C_G1022_v14.md#statement) | I checked all hypotheses, the ordered and unordered conventions, the weights and conclusions (1)–(3). |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v14.md#origin) | I checked the lift measure and the distinction between root and critical fiber products. |
| [Finding](#finding) | [Weighted products](../../claims/Yin_C_G1022_v14.md#products) | I checked (4)–(5), orbit integrality, both orientations, the sign fibers and the index factor. |
| [Finding](#finding) | [Local coefficients](../../claims/Yin_C_G1022_v14.md#scales) | I checked (6)–(7), the cancellation of same-value terms and the edge estimate for the augmented value set. |
| [Finding](#finding) | [Inverse branches](../../claims/Yin_C_G1022_v14.md#branches) | I checked (8)–(10), the exterior normalization, local continuation and both chart radii. |
| [Finding](#finding) | [Exterior arcs](../../claims/Yin_C_G1022_v14.md#arcs) | I checked the angle intervals, disjointness for all centers, (11) and the uniform sampling error. |
| [Finding](#finding) | [Angular means](../../claims/Yin_C_G1022_v14.md#mean) | I checked the radial integral, the arc probability, the choice of exponent and (12)–(13). |
| [Finding](#finding) | [Circle energies](../../claims/Yin_C_G1022_v14.md#energy) | I checked (14)–(17), the measure normalizations, Green identity, self terms and ordered cross terms. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G1022_v14.md#components) | I checked properness, transitivity, the shorter cuts and both assertions of (18). |
| [Finding](#finding) | [Component energies](../../claims/Yin_C_G1022_v14.md#flux) | I checked (19)–(22), the sheet count, partial circles, outward normals and disjoint use of energy. |
| [Finding](#finding) | [Isolated pairs](../../claims/Yin_C_G1022_v14.md#pairs) | I checked the joint coefficient in (24), singleton cases and all errors entering (23). |
| [Finding](#finding) | [Distance counts](../../claims/Yin_C_G1022_v14.md#graph) | I checked ties, sign vertices, the two-edge path and integration of the unordered edge count. |
| [Finding](#finding) | [Combined bounds](../../claims/Yin_C_G1022_v14.md#bound) | I checked the constants in (1), the admissible sequence of radii and uniformity in the minimum multiplicity. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1022_v14.md#controls) | I checked the zero cases, derivative growth, powers, the quartic and all substitution multiplicities. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1022_v14.md#scope) | I checked the restrictions on degree growth, individual factors and the remaining concentration term. |
| [Finding](#finding) | [C1022 v8 statement](../../claims/Yin_C_G1022_v8.md#statement) | I matched the unit hypotheses, reduced discriminant, index convention and range of (4). |
| [Finding](#finding) | [C1022 v8 units](../../claims/Yin_C_G1022_v8.md#units) | I checked unit differences, the embedding count, the resultant and the full lift measure. |
| [Finding](#finding) | [C1022 v8 fibers](../../claims/Yin_C_G1022_v8.md#fibers) | I checked (5) with ordered pairs and the division by the within-block discriminant norm. |
| [Finding](#finding) | [C1022 v8 local basis](../../claims/Yin_C_G1022_v8.md#local) | I checked the uniformizer basis and positive derivative order in the ramified case used for torsion. |
| [Finding](#finding) | [C1022 v8 descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the unit quotient and the derivative divisibility in (9) for the ring of values. |
| [Finding](#finding) | [C1022 v8 torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked the sign restriction for an individual zero-measure factor even with positive total measure. |
| [Finding](#finding) | [C1022 v8 small measure](../../claims/Yin_C_G1022_v8.md#small) | I checked the degree divergence from (16) with the actual factor multiplicity. |
| [Finding](#finding) | [C1022 v8 collision](../../claims/Yin_C_G1022_v8.md#example) | I checked the field discriminant and the quartic block products after quadratic substitution. |
| [Finding](#finding) | [C1022 v7 conventions](../../claims/Yin_C_G1022_v7.md#statement) | I matched the root and critical point multiplicities for the monic polynomial. |
| [Finding](#finding) | [C1022 v7 branches](../../claims/Yin_C_G1022_v7.md#branches) | I checked the exterior germ, radial matching, exhaustion and regularity in (4). |
| [Finding](#finding) | [C1022 v7 powers](../../claims/Yin_C_G1022_v7.md#powers) | I checked the unchanged normalized derivative polynomial and exterior germ and the scaling of the measure. |
| [Finding](#finding) | [C1022 v7 quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the derivative factorization and the two values at the quadratic roots. |
| [Finding](#finding) | [C1022 v7 substitutions](../../claims/Yin_C_G1022_v7.md#degrees) | I compared the even exponent count with the calculation for every integer exponent in v14. |
| [Finding](#finding) | [C1022 v6 normalization](../../claims/Yin_C_G1022_v6.md#statement) | I compared (2) at the exterior pole and checked the smallness range. |
| [Finding](#finding) | [C992 v31 graph determinant](../../claims/Yin_C_G0992_v31.md#graph) | I checked (13) for arbitrary simple graphs on distinct nodes, including its discriminant and edge exponents. |
| [Finding](#finding) | [C904 v296 block product](../../claims/Yin_C_G0904_v296.md#cross) | I checked the fixed field, integral product basis and determinant in (4) as used by v8. |
| [Finding](#finding) | [C933 v233 degree input](../../claims/Yin_C_G0933_v233.md#statement) | I checked the range and normalization of (1) used in v8 for irreducible units. |
| [Finding](#finding) | [JT26 v1](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product with all root multiplicities in Section 2. |
| [Finding](#finding) | [Den09 v1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in Section 1. |
| [Finding](#finding) | [One-variable deduction](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the leading coefficient, monomial removal and boundary terms in the deduction from Jensen’s formula. |
| [Finding](#finding) | [Hay59 Part I](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked (1.2) and the integrable boundary logarithms on printed pages 3–4. |
| [Finding](#finding) | [Smy08 v2](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention in Section 9 for the monic squarefree products. |
| [Finding](#finding) | [EP17 v1](../literature/EP17/readme.md#edition) | I checked Theorem 3 and the original-row identity (3) on the distinct graph nodes. |
| [Finding](#finding) | [Hay59 Part III](../literature/Hay59/readme.md#edition) | I checked the unit disk normalization and the three inequalities in Section 3.1, Theorems 1–3. |
| [Finding](#finding) | [Hay59 area formula](../literature/Hay59/readme.md#area) | I checked the derivative square and coefficient weights used in the coefficient argument. |
| [Finding](#finding) | [Pri11 v1](../literature/Pri11/Yin_U002.md#pri11-u002) | I checked the circle potentials and sign convention in the proof of Theorem 4.2 on pages 15–16. |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I checked prior coverage of the v8 product, torsion, degree and collision arguments. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I checked the v8 descent, sign exclusion and degree estimate against the recorded review scope. |
| [Finding](#finding) | [R3200](Yin_R_G3200_v1.md#finding) | I checked coverage of the exterior germ and the v7 power and example calculations. |
| [Finding](#finding) | [R3201](Yin_R_G3201_v1.md#finding) | I checked the recorded v7 continuation and rotated-fiber scope. |
| [Finding](#finding) | [R3196](Yin_R_G3196_v1.md#finding) | I checked the recorded scope of the exterior branch comparison in v6. |
| [Finding](#finding) | [R3197](Yin_R_G3197_v1.md#finding) | I checked coverage of the v6 lift normalization and exterior domain. |
| [Finding](#finding) | [R2964](Yin_R_G2964_v1.md#finding) | I checked the recorded coverage of (13) for a simple graph in C992 v31. |
| [Finding](#finding) | [R2236](Yin_R_G2236_v1.md#finding) | I compared the ordered product and index calculation at the scope of C904 v296 (4). |
| [Finding](#finding) | [R2237](Yin_R_G2237_v1.md#finding) | I compared the determinant factorization for the same block identity at its recorded scope. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked coverage of the unrestricted irreducible unit estimate in C933 v233 (1). |
