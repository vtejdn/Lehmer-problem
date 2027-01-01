---
author: Yin
---

# Independent review of critical points in connected preimages of small disks

## Finding

At 2027-01-01T09:24 UTC I found no mathematical gap in the full [C1022 v14 statement](../../claims/Yin_C_G1022_v14.md#statement) or its argument through the examples and final scope.
The SHA-256 of the entire working candidate was `6BE24D0056A4ED0AD8DF921EA3388B451107C4787585AC94B4594F2A553BD862`.
The comparison proves (1), the single factor identity (2) and the necessary concentration (3) under their stated hypotheses.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the mathematical objective, the requested checks and the applicable rules.
I formed my first findings from the candidate and the relevant mathematical bodies of its dependencies with assessment histories withheld.
I then compared the applicable fixed decisions, source evidence and earlier findings at the interfaces described below.
I used no development discussion or author defense.

### Multiplicities and products

For each root $r$ of $B$ of multiplicity $m_r$, differentiation removes exactly one copy in forming $G$.
Thus $S$ is squarefree and $U$ is monic of degree $\deg S-1$.
The monic factors are integral by the primitive product lemma.
The resultant of absolute value one expresses the inverse of each $r-c$ as the signed product of all remaining integral differences with repetitions.
Consequently $B(c)$ and $S(c)$ are units, and $G(c)\ne0$ gives order $e_c=h_c+1$ for $B-B(c)$.
All remaining critical points have value zero.
Each occurrence of a point in $U$ supplies one occurrence of its value in $Q$.
In the introductory lift the critical numerator after division by $G$ is $b(B^2-1)U$.
The sign factors contribute zero measure, and each reciprocal pair contributes $\bigl|\log|B(c)|\bigr|$, giving total measure $2\tau$.

I checked the use of v8 for individual zero measure factors even when $\tau>0$.
Such a factor has unit constant term and all roots on the unit circle.
The integral polynomials on positive powers of those roots have bounded coefficients at fixed degree, so each root has two equal positive powers.
The torsion exclusion in v8 holds for the whole ring of values independently of $\tau$.
In its descent the integral power basis over the unramified subfield represents the critical points, and differentiating the expression in their values gives zero.
For ramification index $e>1$ and further index $s$, the representative $J$ of the first uniformizer has reduction of exact order $s$ because the coefficient orders are multiples of $se$ and the powers have distinct orders modulo $se$.
Hence $a(J)=gW$ gives a unit $W(\rho)$ after evaluation at the second uniformizer.
The two derivative identities then give $a'(\pi)\mid q'(\pi)$ in the smaller valuation ring by cancellation and restriction.
For a root of odd prime order or order four, subtracting one gives a uniformizer with Eisenstein polynomial of degree greater than one.
The representative $1+T$ has unit derivative, contradicting this divisibility.
Every root of unity of order greater than two has a power of one of these types.

Thus the only extra nonzero critical values allowed are the two signs.
Every root of a positive measure factor belongs to $Z$, including any conjugate of modulus one.
There is at least one such factor and it has degree at least two, giving $2\le D\le b-1$ and a nonempty interval for $\eta$.
The signed sum of root logarithms vanishes, so both the positive and negative parts have mass $\tau$ and each absolute logarithm is at most $\tau$.
We have $\sum_\beta t_\beta\le b-1$, $s_\beta\ge t_\beta$, $\sum_{C_\beta}p_c=1$ and $\sum_{C_\beta}e_cu_c=1+t_\beta/s_\beta\le2$.
Concavity gives (4) since $1+b/D\le\mathrm e b/D$ and $1\le T_0\le Y_0\le X_0$.

Clearing the denominators of nonnegative rational weights constant on Galois orbits gives a product fixed by the group and integral.
It is nonzero for the differences and quotients used here, so its absolute value is at least one.
For symmetric coefficients one can give each orientation half the coefficient, which also handles a group element interchanging endpoints.
This proves $L\ge0$ and justifies increasing orbit coefficients even when individual distances are below one.
In the notation of (5), Cauchy–Schwarz on $t+s$ uses $j/(a(j+1))+a/(j(a+1))\le1$.
For $a,j\ge2$ both terms are at most $1/2$, and the case $a=1$ reduces to $1/(2j)\le1/(j+1)$ with the other case symmetric.
It follows that $aj(t+s)^2\le t^2a^2(j+1)+s^2j^2(a+1)$, giving (5) after division by $st(s+t)$.
The nonnegative difference in (5) for both orientations together and the quotient weights are invariant under simultaneous conjugation of the values and points.
Monic division of $B-\gamma$ removes each $(X-z)^{h_z+1}$ in that fiber with integral quotient.
The weights $ta^2/((s+t)s)$ sum over $c$ to $t/(s+t)$, and reversal adds $s/(s+t)$.
Thus each unordered value pair contributes its logarithm once to the upper bound, giving $\tfrac12\log\Delta(V)$.
Using exponents $h_z$ over the two signs also gives integral quotients, even for an empty fiber.
Together the two numerators give $\beta^2-1$ with weight $t_\beta/s_\beta$, proving $0\le L_\pm\le D\log(1+\exp(2\tau))\le2D$.

When one irreducible $F$ has all the contributing points, each embedding of $K$ has $k$ extensions, so $s_\beta=kh^2$ and the ordered weight is $1/k$.
The stabilizer of the block of $c$ fixes exactly the field $K$.
Removing the Vandermonde matrices of the blocks from the embedding matrix of an integral basis of $K$ times $1,c,\ldots,c^{k-1}$ leaves $k$ copies of the field basis matrix up to permutations.
Passing to the sublattice $\mathbb Z[c]$ multiplies the squared absolute determinant by $I^2$.
Dividing by the within-block discriminants therefore leaves $D_K^k I^2$ for the ordered product, proving (2) with no further factor of two.

### Local coefficients and the determinant estimate

The coefficient of $(X-c)^{h_c}$ in $B'$ is $bG(c)(U/(X-c)^{h_c})(c)$.
Integration and $G(c)S(c)=\beta$ give (6), including the residue $bB(c)/B''(c)$ when $h_c=1$.
The weighted sum of $\log|S(c)|$ vanishes by applying the orbit argument to the units and their inverses.
The term $\log W_c$ cancels exactly the other points in the same fiber in $\log|\rho_c|$.
Since $h_cu_c=p_c$ and $e_c\le1+t_\beta$, the two losses in (7) are at most $DT_0+2D$.

The sign roots are distinct from $Z$, so $V_*$ is squarefree, has measure at most $\tau$ and has absolute discriminant $4|V(1)V(-1)|^2\Delta(V)$.
In C992 v31 (13) the row for a node with $j$ earlier neighbors uses the original rows and has diagonal multiplier equal to the inverse product of the $j$ differences.
Ordering by modulus bounds the divided difference of degree $i\ge j$ by $\binom{i}{j}\max(1,|z|)^{i-j}$ and lower degrees give zero.
Each edge occurs once and the row norm costs at most $N^{j+1/2}\max(1,|z|)^{N-1}$.
Subtracting $\log N$ for each edge shorter than $1/N$ cancels the entire edge exponent.
The discriminant term absorbs $L$ and the excess over $\tfrac12 D\log D$ is at most $(D+1)/256+1+\log(D+2)\le3D$.

### Inverse branches and angular averages

For v7 (4) the sum $\sigma_B$ is $2\tau$ with repetitions.
After the substitution $t=1/w$ the equation $t^bB(V/t)=1$ has a simple root at $V=1$ for $t=0$.
Away from zero in $|t|<1/R$ all roots are simple since the target modulus exceeds every critical modulus.
Isolating circles satisfy the strict disk comparison for nearby parameters, and a finite subdivision of a radial segment continues the same choices for nearby endpoints.
The $b$ rotations are distinct near infinity and coincidence anywhere would persist by simplicity and the identity theorem.
This gives the univalent branch onto the full exterior and agrees with v6 (2), whose smallness hypothesis holds here.

I checked the constants of Hay59, Part III, §3.1, Theorems 1–3, printed pages 73–81, in the normalization of the candidate.
For a univalent disk function with $f(0)=0$ and $f'(0)=1$ the odd reciprocal $1/\sqrt{f(z^2)}$ with leading term $1/z$ is injective on the punctured disk by squaring and oddness.
Its linear coefficient is $-a_2/2$, so the area inequality with squared derivative gives $|a_2|\le2$.
For an omitted value $u$, applying this to $f/(1-f/u)$ gives $|a_2+1/u|\le2$ and hence $|u|\ge1/4$.
Normalizing after the disk automorphism $\zeta\mapsto(z+\zeta)/(1+\bar z\zeta)$ gives $|(1-|z|^2)f''(z)/(2f'(z))-\bar z|\le2$.
Radial integration gives $|f'(z)|\le(1+r)/(1-r)^3$ for $r=|z|$, then $|f(z)|\le r/(1-r)^2$.
On a disk of radius $d$ the second coefficient is $df''/(2f')$, proving (8).

The reciprocal map in the candidate has derivative one at zero and omits $R'/(x-a)$ for distinct points $x,a$ in the sublevel.
This gives diameter at most $4R'$, in particular $4\exp(2/b)<32$ at the indicated level.
Growth gives $|x-c|\ge R(2\cosh q-2)\ge q^2$ outside the smaller sublevel, proving (9) since $\log|B(x)|=2\tau+bq$ there.
Inside, the bound follows from the level itself.

For (10) the local logarithm has leading coefficient $b/(e_c\rho_c)$, giving the asserted inverse derivative.
Compact target segments have compact preimage in the chosen component by properness and relative closedness.
Off zero the value differs from $\beta$ and every possible limiting root there is simple.
Separated neighborhoods force a continuous tail to choose one root, and the same finite subdivision works for nearby rays.
This establishes holomorphy without any restriction on critical points in other components.
The exponential is injective in the parameter disk, and coincidence for distinct rotations would identify two branches with different derivatives at zero.
For the two choices of $a$, $\exp(\tau+1/8)<2$ ensures the required disk inclusions and $|\beta|>1/2$ excludes zero from the disk of radius $\delta_\beta/2$.

On the exterior arcs $7\eta/64\le\operatorname{Re}v\le9\eta/64$ and $|\operatorname{Im}v|<2\eta/64$ give $|v|\le\sqrt{85}\eta/64<\eta/4$.
Each root of $v$ varies continuously as $v$ moves in the right half-plane, and the angle of $w$ changes at speed $1/b$.
This gives probability $\ell=\eta/(32\pi b)$ per arc.
At one center coincidence forces equal angles in the given interval and then equal chart parameters.
For two centers the common endpoint of the lifted paths puts the values at distance at most twice $\exp(\tau+\eta/4)\eta/4$.
The joined paths stay in each inverse disk since $3\exp(\tau+\eta/4)/4<1$, contradicting membership in $\mathcal A_\eta$ even for equal values.

Logarithms of the differentiated identity in (11) use $\log(b/e_c)+\log|X_c'(0)|=A_c/e_c$.
The normalized derivative is zero-free, so the full angular mean of its log modulus vanishes.
The nearest sample is at angular distance at most $\pi/e_c$, and (8) bounds the angular derivative by $4\alpha/(1-\alpha)$.
Since $e_c(2^{1/e_c}-1)\ge\log2$, the mean error is at most $4\pi/\log2<19$.
The sign of the $\log|v|$ term and $s/b<1$ thus cost at most $20\sum e_cu_c\le40D$ in passing to the positive part.

The logarithm defining $g$ extends at zero with value zero.
Equation (8) and the maximum principle at radius $1/2$ give $|g'|\le16/(1-|z|)$.
The identity $\Delta f_q=q^2|g'|^2 f_q$ implies monotonicity of $J_q$, and $\int_0^r t(1-t)^{-2}\,dt\le r^2/(1-r)$ gives $(\log J_q)'\le256q^2 r/(1-r)$.
Integration from zero and $1-R\exp(-s/b)\ge3\eta/(64b)$ give (12).
Disjointness makes $0\le f\le1$ and $m_f\le2D\ell<1/2$.
For positive mass the logarithmic mean inequality for $f\,d\lambda/m_f$ uses $\exp(q\log^+x)\le1+x^q$.
The derivative in the mass of $m(\log(2/m)+1024q^2X_0)$ is positive up to $2D\ell$.
At this upper endpoint and $q=\sqrt{Y_0/X_0}/32$ the parenthesis is at most $2Y_0+4\le6Y_0$.
The integral divided by $\ell$ is therefore at most $2D(6Y_0)/q=384DA$, also valid at zero mass.
Together with $40D$ this proves (13).

### Circle potentials and flux

For $c\in\mathcal B_\eta$ the quarter theorem gives an open disk of radius $2r_c$ inside the chart with $a=\delta_\beta/8$.
Thus the closed disk in (14) maps within $\delta_\beta/2$ of the value and $r_c\le32$.
For $c\in\mathcal A_\eta$ the radius $t^{-2}$ gives $\log|B|\le2\tau+b/t$ by (9).
All these disks lie strictly below $K_\beta$ and the outer level is regular.

The inner circles have masses $h_c$ summing to $t$, and averaging the uniform measures on the $b$ roots gives outer mass one.
Factoring the monic level polynomial before taking circle means gives $P_{\nu_\beta}=b^{-1}\log\max(K_\beta,|B|)$, including boundary values.
The two normal derivative jumps are $1/r_c$ and $|B'|/(bK_\beta)$ before the mass factors.
The latter is $2\pi$ times the density of the pulled back probability since $|d\arg B|=|B'|\,ds/K_\beta$ along this level.
The finite circle means and the bounded positive logarithmic parts give absolute integrability of the pairings.
Linearity preserves the jumps at intersections, and bounded one-sided gradients make the boundary errors around finitely many intersections and tangencies vanish.
Cancellation of the equal masses gives decay of orders one and two for the potential difference and its gradient, removing the outer boundary term.
In (15) the mixed terms give twice $t^2\log K_\beta/b$ and the outer self term subtracts one copy.

The inner diagonal contributes $h_c^2\log r_c$ and the two successive averages for distinct centers are at least $\log|c-z|$ before weighting, including overlapping circles.
The ordered sum off the diagonal divided by $s_\beta$ bounds $\sum u_c\log W_c$ from above.
Since $t^2\log K_\beta/b=2t^2/b+2t\le4s_\beta$, this proves (16) with the negative energy term.
Multiplying $\log r_c$ in the second case of (14) by $e_c$ gives $\log(e_c|\rho_c|\delta_\beta/b)-(e_c+1)\log8$.
Hence (17) retains one positive copy of $\log r_c$.

For $R_1>8\delta$ I used one disk centered at $\beta$ for both endpoint estimates.
Properness on each component and local power coordinates give constant degree $n$ including multiplicities.
Both disks of radii $R_1/2$ and $2\delta$ contain the midpoint and the two values and exclude all other critical values.
The cuts directed away from the midpoint leave star-shaped domains with the same labels on the smaller one.
A loop around $\alpha$ contributes $h_c$ transpositions for each cycle of length $h_c+1$ and fixes regular sheets.
In the larger component paths between labels can avoid the finitely many exceptional preimages.
Perturbing intermediate vertices off the preimage of the line ensures that the real polynomial on each segment has finitely many zeros, so the two cut permutations generate a transitive action.
Their transpositions connect all $n$ labels, yielding $n-1\le j_\beta+j_\gamma$.
The shorter cuts induce the same permutations, and every preimage in the smaller disk can be joined to a label using a local power arc at a critical point.
This proves both parts of (18).
Since $n\ge j_\alpha+\#(C_\alpha\cap\Omega)$, a component with critical points above only one endpoint has just one such point.
In a component with several critical points they all belong to $\mathcal B_\eta$ by $R_1/2+\delta<\eta$.

Each selected closed disk maps within $3\delta/2$ of $\beta$ and lies in the connected smaller preimage by its center.
The quotient $P_\Omega/(B-\beta)$ is regular after cancellation, and on the boundary its modulus is at most $2\cdot32^n/R_1$.
Thus in the smaller set at least one root is within $32(4\delta/R_1)^{1/n}$ of each point.
The disks meeting this connected subset belong to one component of the intersection graph, so at most $n$ disks suffice to link any two points.
Comparing the diameter with $2r_c$ gives $\log r_c\le\log(32n)+(\log4-l)/n$, implying (19).

The annulus has no critical value, and the change of variables counts $n$ sheets for the integral with density $|B'|^2/|B-\beta|^2$ in the original plane.
This gives $2\pi n(l-\log4)$ in (20).
All boundaries of $O_r$ are internal to $\Omega$ with outward normal in the direction of increasing $g_1$.
The outer probability is absent there for either endpoint.
Except at finitely many tangency or constant levels, integrating each circle potential on the two sides gives outward flux equal to $h_c/r_c$ times the arclength inside $O_r$.
Even a partially intersecting circle gives nonnegative flux, and each selected circle supplies its full $2\pi h_c$.
Integrating with $d\log r$ cancels the normal scale factor $1/|\nabla g_1|$ against the gradient in the mixed area integral.
Cauchy–Schwarz and (20) then give (22) with denominator $n$ and factor $l-\log4>0$.
The regions for different components are disjoint, and the mutually unique nearest neighbors of an isolated pair prevent any reuse of an endpoint's energy.

### Charging each distance once

In a component with $j_\alpha^*>0$ we have $j_\alpha^*=j_\alpha$, including the possibility of a single selected point.
Combining the distance, contraction and energy terms leaves coefficient $j_\alpha^*(1-(1+j_\alpha^*)/n)/s_\alpha$ on $l$.
It vanishes if there is no selection or if the component contains a single critical point, since in the latter case the degree is one plus its multiplicity.
Increasing $n$ to $1+j_\beta+j_\gamma$ bounds the combined coefficient by the summand in (24).
For $x=j_\beta$ and $y=j_\gamma$, summing $xy/(x+y)=x-x^2/(x+y)$ over nonempty terms and using Cauchy–Schwarz gives at most $t_\beta t_\gamma/(t_\beta+t_\gamma)$.
Since $s_\alpha\ge t_\alpha$, the factor $1/s_\beta+1/s_\gamma$ is at most the reciprocal of this bound.
Thus one copy of the distance integral suffices for both endpoints together.

The $\log4$ loss in (22) costs at most $D\log4$ since $(j_\alpha^*)^2/n\le j_\alpha^*$.
The radius constants cost at most $5D+2DT_0$ since $\log128<5$, $n\le1+t_\beta+t_\gamma$ and each endpoint has weight at most one.
This includes the remaining disks bounded by $32$.
For $\delta<R_1\le8\delta$ the extra copy of $l$ costs at most $(D/2)\log8\le2D$.
The total allowance is bounded by $11DT_0$.

At distance threshold $r<r_0$ each nonisolated vertex of $Z$ has weight at most one and the signs have weight zero.
A component of size two with both vertices in $Z$ occurs on precisely its isolated interval up to endpoints.
The preceding estimate applies once over that whole interval, even across a dyadic boundary.
A component of size two containing a sign needs at most one edge.
For $k\ge3$ a two-edge path in a spanning tree supplies an additional edge at threshold $2r$ distinct from all tree edges.
The resulting $k$ edges are internal to that component's vertex set, so they cannot be counted for another component at the same $r$.
Integration against $dr/r$ with $2r_0=1/N$ gives exactly $E$ and proves (23), including ties and equal arguments of distinct values.

### Final bounds and controls

For the points in $\mathcal A_\eta$ the self terms cost at most $2\sum_\beta\log t_\beta\le2DT_0$.
On $\mathcal B_\eta$ the split at $r_0$ uses $2N\le4b$ and leaves exactly $P_0$ after including the radii and energies.
The coefficient of $\log b$ is bounded using $u_c(e_c+1)=p_c(1+2/h_c)\le p_c(1+2/H)$.
The constant logarithms cost at most $D\log4+3D\log8\le9D$.
Using $1\le T_0\le A$, the error in the upper bound for $\Sigma$ is at most $(430+4+2+2+7+11)DA=456DA$.
The loss in (7) raises this to $459DA$, within $500DA$, and the extra $3D$ in the determinant estimate fits within $512DA$ in (1).

For each contributing irreducible value factor $P$ of degree $d$, v8 (16) gives $\log d\ge C(t/\tau)^{1/3}\log(t/\tau)$ eventually since $\Delta(P)\ge1$ and $t=\operatorname{ord}_P Q\ge1$.
This use of C933 v233 requires only a monic irreducible unit with sufficiently small positive total measure.
Also a bounded degree would bound every integer coefficient by $\binom{d}{j}\exp(\tau)$ and give only finitely many possible positive measures.
Thus $D$ and $b$ diverge.
The proposed maximum defining $\eta$ eventually lies in the permitted interval and gives $\log(1/\eta)\le\tfrac12\log\log b$.
Under $\log D/\log b\to1$ this gives $A=o(\log b)$.
Dividing by $D\log b$ and using $H/(H+2)\le1$ gives (3) uniformly in $H$, including the lower bounds $1/6-o(1)$ and $1/4-o(1)$ in the indicated cases.

The monomial gives $U=Q=1$.
For $(X^n-1)^q$ differentiation gives $U=X^{n-1}$, value $(-1)^q$ at zero and $\rho_0=-1$.
At $n=2$ the branch with leading term $w$ has derivative $w/\sqrt{1+w^2}$, giving the displayed modulus and asymptotic $\sqrt{b/2}$ at $i\exp(1/b)$.
Subtracting $(-1)^m$ from $(X^n-1)^m$ gives order $n$ at zero and leaves $U=(X^n-1)^{m-1}$ with a common sign value.
These examples have empty $Z$.

For the quartic, $D_0'=4(X+1)(X^2-X-1)$ and $D_0(\xi)=-5\xi-3$ give value sum $-11$, product $-1$ and discriminant $125$.
Powers preserve $U$ and unequal value moduli, giving $L=\log5$ and measure $5q\log\varphi$.
For $D_0(X^m)$ the extra factor $X^{m-1}$ in $U$ gives $(T+1)^{m-1}$ and each old value occurs $m$ times.
Evaluating $X^m-\xi$ over the opposite fiber and reversing roles gives $|\xi-\xi'|^{2m}=5^m$ with weight $1/m$, and the within-fiber derivative products give $m^{2m}|\xi\xi'|^{m-1}=m^{2m}$.
For $m=2$, norm $-1$ excludes a square in $K$, and $\mathcal O_K=\mathbb Z[\xi]$ by squarefree discriminant five.
Since $c^2=\xi$, this gives $k=2$ and $I=1$, consistent with $400/16=25$ in (2).
The measure $5m\log\varphi$ agrees with v7 for $m=2n$ and lies outside (1).

### Evidence and limits

I found the source evidence adequate at the stated uses.
I used the cited local source inspections and the specific Hay59 theorem statements and page references recorded in v14.
I checked the normalizations and estimates above without a fresh inspection of the original PDFs or a full audit of their proofs.
Pri11 supplies the method of circle regularization and Green's identity.
The proof of (15) handles the unequal masses, varying radii and exterior polynomial level directly.

I checked the selected decisions and the relevant findings for C1022 v6 through v8, C992 v31, C904 v296 and C933 v233.
Their mathematical prefixes through the last sentence before assessment with one final newline agree with the corresponding recorded review hashes except for C904 v296.
I used R2236 and R2237 for comparison only and verified the current block determinant directly.
I used the established C933 estimate at the scope of R2817 without recursively reviewing its earlier remainder estimates.
The coefficient bound above also verifies the degree divergence independently.

The lower estimate concerns $L+E$ with a loss involving $M_\eta$.
With several contributing point factors the sum includes products between factors, and the argument gives no separate lower estimate for an individual field or index.
It supplies no conflicting upper bound for the concentration, and the error can be of order $D\log b$ outside the indicated degree regime.
The review establishes no representation of general small measures by this family and gives no Task verdict.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v14.md#origin) | I checked the lift measure and the two discriminant comparisons in v8. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v14.md#statement) | I checked the hypotheses, weights, quantifiers and all three conclusions. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G1022_v14.md#products) | I checked multiplicities, orbit sums, both signs, (5) and the index in (2). |
| [Finding](#finding) | [Scales](../../claims/Yin_C_G1022_v14.md#scales) | I checked the local coefficient, (7) and the upper bound for the close pairs. |
| [Finding](#finding) | [Branches](../../claims/Yin_C_G1022_v14.md#branches) | I checked (8) through (10), relative compactness and injectivity. |
| [Finding](#finding) | [Arcs](../../claims/Yin_C_G1022_v14.md#arcs) | I checked arc lengths, overlaps, (11) and the uniform sampling error. |
| [Finding](#finding) | [Mean](../../claims/Yin_C_G1022_v14.md#mean) | I checked the angular differential inequality and the weighted integral in (12) and (13). |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G1022_v14.md#energy) | I checked the radii, potential jumps, self terms and cancellations in (14) through (17). |
| [Finding](#finding) | [Components](../../claims/Yin_C_G1022_v14.md#components) | I checked the two cut permutations, connectedness and both assertions of (18). |
| [Finding](#finding) | [Flux](../../claims/Yin_C_G1022_v14.md#flux) | I checked (19) through (22) including partially enclosed circles. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G1022_v14.md#pairs) | I checked joint endpoint weights, (24) and the constants in (23). |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G1022_v14.md#graph) | I checked the integrated isolated intervals and the edge count at doubled radius. |
| [Finding](#finding) | [Bound](../../claims/Yin_C_G1022_v14.md#bound) | I checked the constants in (1), the choice of radius and uniformity in (3). |
| [Finding](#finding) | [Controls](../../claims/Yin_C_G1022_v14.md#controls) | I checked the powers, repeated points, quartic and all substitution degrees. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G1022_v14.md#scope) | I checked what the comparison leaves unresolved for the family and the general problem. |
| [Finding](#finding) | [C1022 v8 statement](../../claims/Yin_C_G1022_v8.md#statement) | I checked the arithmetic hypotheses and the distinct-root discriminant in (1). |
| [Finding](#finding) | [C1022 v8 units](../../claims/Yin_C_G1022_v8.md#units) | I checked the unit differences, embedding counts and reciprocal lift. |
| [Finding](#finding) | [C1022 v8 fibers](../../claims/Yin_C_G1022_v8.md#fibers) | I checked the ordered product and index direction in (5). |
| [Finding](#finding) | [C1022 v8 local](../../claims/Yin_C_G1022_v8.md#local) | I checked the power basis and derivative valuation for torsion. |
| [Finding](#finding) | [C1022 v8 descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the unit quotient and restriction in (9). |
| [Finding](#finding) | [C1022 v8 torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked exclusion of other roots of unity and the factorwise application. |
| [Finding](#finding) | [C1022 v8 small](../../claims/Yin_C_G1022_v8.md#small) | I checked (4) and (16) for a positive value factor as the measure tends to zero. |
| [Finding](#finding) | [C1022 v8 example](../../claims/Yin_C_G1022_v8.md#example) | I checked the two quadratic blocks and both discriminant products. |
| [Finding](#finding) | [C1022 v7 statement](../../claims/Yin_C_G1022_v7.md#statement) | I checked how the normalized branch is defined for monic complex polynomials. |
| [Finding](#finding) | [C1022 v7 branches](../../claims/Yin_C_G1022_v7.md#branches) | I checked continuation and exhaustion for the exterior inverse in (4). |
| [Finding](#finding) | [C1022 v7 powers](../../claims/Yin_C_G1022_v7.md#powers) | I checked preservation of the derivative quotient and the normalized germ. |
| [Finding](#finding) | [C1022 v7 quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the critical values and the resultant of the quartic. |
| [Finding](#finding) | [C1022 v7 degrees](../../claims/Yin_C_G1022_v7.md#degrees) | I checked the even substitution and its measure as a special case. |
| [Finding](#finding) | [C1022 v6 statement](../../claims/Yin_C_G1022_v6.md#statement) | I checked the earlier normalization and domain of (2) for comparison. |
| [Finding](#finding) | [C992 v31 graph](../../claims/Yin_C_G0992_v31.md#graph) | I checked (13) for the simple graph on the augmented root set. |
| [Finding](#finding) | [C904 v296 cross](../../claims/Yin_C_G0904_v296.md#cross) | I verified the current determinant in (4) with block field equal to the value field. |
| [Finding](#finding) | [C933 v233 statement](../../claims/Yin_C_G0933_v233.md#statement) | I checked the discriminant saving in (1) at the unit polynomial input. |
| [Finding](#finding) | [C933 v233 induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the uniform range and power degree cases used in the estimate. |
| [Finding](#finding) | [JT26 §2](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the resultant order and repetitions. |
| [Finding](#finding) | [Den09 §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zeros at zero. |
| [Finding](#finding) | [Hay59 I §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered mean and boundary singularities in (1.2). |
| [Finding](#finding) | [Smy08 §9](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the discriminant convention and factor of two. |
| [Finding](#finding) | [EP17 v1](../literature/EP17/readme.md#edition) | I checked the ordering of divided differences in Theorem 3 and (3). |
| [Finding](#finding) | [Hay59 III §3.1](../literature/Hay59/readme.md#edition) | I checked the edition and the three normalized bounds cited in v14. |
| [Finding](#finding) | [Hay59 area](../literature/Hay59/readme.md#area) | I checked the squared derivative and the coefficient weights for the area argument. |
| [Finding](#finding) | [Pri11 v1](../literature/Pri11/Yin_U002.md#pri11-u002) | I checked the method of (4.17) and (4.18) and the limits of its use. |
| [Finding](#finding) | [Hun74 III.6.11](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product input for monic factors. |
| [Finding](#finding) | [Smy08 p. 322](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the unit case of the zero measure criterion. |
| [Finding](#finding) | [The26b 09E8](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the local degree and valuation conventions. |
| [Finding](#finding) | [The26b in ND26](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the complete valuation ring and simple residue lift used in v8. |
| [Finding](#finding) | [Sha23 7.44](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict circle comparison for the simple roots in v7. |
| [Finding](#finding) | [R3218](Yin_R_G3218_v1.md#finding) | I compared the unit, block, descent and small measure checks for v8. |
| [Finding](#finding) | [R3219](Yin_R_G3219_v1.md#finding) | I checked coverage of torsion and the collision in v8. |
| [Finding](#finding) | [R3200](Yin_R_G3200_v1.md#finding) | I compared the exterior continuation and quartic checks for v7. |
| [Finding](#finding) | [R3201](Yin_R_G3201_v1.md#finding) | I checked the rotation and simple root arguments for v7. |
| [Finding](#finding) | [R3196](Yin_R_G3196_v1.md#finding) | I checked the scope of the earlier branch comparison in v6. |
| [Finding](#finding) | [R3197](Yin_R_G3197_v1.md#finding) | I compared the lift and exterior domain in v6. |
| [Finding](#finding) | [R2964](Yin_R_G2964_v1.md#finding) | I checked coverage of the arbitrary graph in C992 v31. |
| [Finding](#finding) | [R2236](Yin_R_G2236_v1.md#finding) | I compared the older block determinant check only. |
| [Finding](#finding) | [R2237](Yin_R_G2237_v1.md#finding) | I compared the ordered product and index calculation only. |
| [Finding](#finding) | [R2817](Yin_R_G2817_v1.md#finding) | I checked coverage of the unrestricted power degrees in C933 v233 (1). |
