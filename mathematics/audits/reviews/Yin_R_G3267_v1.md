---
author: Yin
---

# Independent review of critical points at two radii and discriminants of their values

## Finding

At 2027-01-01T10:19 UTC I found no mathematical gap in the full [statement and proof of C1022 v15](../../claims/Yin_C_G1022_v15.md#statement), including (1) through (30), the examples and the stated limits.
The SHA-256 of the entire working file `mathematics/claims/Yin_C_G1022_v15.md` was `12BACE2829013766E2105E254A08C745D4878EF43BFB8CA7E0782CECF0DBCA66`.
Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and selectors withheld.
I then checked the applicable input decisions, selected review evidence and cited local source records.
I used no development dialogue or author defense.
This review concerns an intermediate claim and gives no Task verdict.

### Inputs and uniformity

The logarithmic integral uses natural logarithms and angular probability.
Removing a monomial at zero preserves that integral, and Jensen's formula leaves the leading term $\log|a|$ and counts boundary zeros with zero correction.
Since $U$ is monic, its resultant lists the values with multiplicity.
The unit resultant makes each difference of a root of $B$ and a root of $U$ a unit, giving units $S(c)$ and $B(c)$.
Since $G(c)\ne0$, the local degree is $e_c=h_c+1$.
The signed logarithms of the value moduli sum to zero, so both parts have mass $\tau$ and the full lift in v8 has measure $2\tau$.

For a zero measure factor the monic polynomials on positive powers of its roots have integral, bounded coefficients in fixed degree.
Finiteness forces torsion.
In v8 the derivative condition descends because the reduction of the uniformizer substitution has order equal to the relative ramification index, making the quotient of the two Eisenstein expressions a unit at the larger uniformizer.
The shifted primitive root of odd prime order or order four would then give a representative with derivative one divisible by a nonunit.
Thus the only extra nonzero critical values are signs.
Every conjugate of a positive measure factor remains in $Z$, even on the unit circle.
Consequently $2\le D\le W\le b-1$, and the target disks of radius at most $1/4$ avoid zero.

Each contributing degree $d$ value factor $P$ has multiplicity $t_\beta$ across all point factors by separability, so $0<m(P)\le\tau/t_\beta$.
The absolute constants in C933 v233 (1) apply without a power degree restriction.
As $\Delta(P)\ge1$, v8 (16) gives $\log d\ge C(t_\beta/\tau)^{1/3}\log(t_\beta/\tau)$ uniformly for small $\tau$.
This forces every such $d$ to diverge and yields $t_{\max}=O((\log b)^3)$.
For a point factor of relative degree $k$, the embedding determinant for an integral basis of the value field times $1,c,\ldots,c^{k-1}$ splits into the within-fiber Vandermonde factors and $k$ copies of the field determinant.
Passing to the point power basis multiplies the absolute determinant by the index $I$.
Thus the ordered product between blocks has absolute value $|\operatorname{disc}J|^k I^2$.
Raising it to $h_c+1$ divides $\Delta(P)^k$ by monic division and evaluation in each other block.
Sut18 gives a root discriminant lower bound of at least $(\pi/4)2^{2\lfloor d/2\rfloor/d}$ since the complex places count pairs.
Its limit is $\pi/2>1$, so v8 (4) gives $h_{\max}=O(\log b)$.

The fiber sums of $p_c,u_c,e_cu_c$ are $1,t_\beta/s_\beta,1+t_\beta/s_\beta$.
In v14 (5) the two multiplicities $a,j$ satisfy $j/(a(j+1))+a/(j(a+1))\le1$, including equality at $a=j=1$.
Cauchy–Schwarz gives the stated two weights on the integral quotients from the opposite fibers, totaling one per unordered value pair.
Clearing denominators on Galois orbits justifies the comparison even for individual negative logarithms.
The unit logarithms cancel, $\log W_c$ removes precisely the same fiber, and the sign loss is at most $2D$.
Together with $\sum p_c\log e_c\le D\log(1+t_{\max})$ this gives (7).

For (8) the divided differences use original rows ordered by modulus.
With $h$ earlier neighbors the triangular diagonal divides by their differences once and the row norm costs at most $d_Y^{h+1/2}\max(1,|v|)^{d_Y-1}$ at $v$.
Subtracting $\log N$ per short edge covers the full edge cost since $d_Y\le N$.
Empty and singleton sets contribute zero.
Adjoining both signs multiplies $\Delta(V)$ by $4|V(1)V(-1)|^2\ge4$.
For (9) the invariant products with exponents one or $t_\beta$ are nonzero integers in absolute value.
The positive distance logarithms are bounded by $\log(1+e^\tau)$ each, giving respective discarded masses $O(D/\log(1/\eta))$ and $O(W/\log(1/\eta))$.

### Local and global divisibilities

For simple contributing points, evaluation of the two squared fiber divisors gives $2S_0\le\min(t_\beta,t_\gamma)A$ at every prime.
For sizes $t<t'$ the two orientations therefore cost at most $(1+t/t')A/2$, saving at least $A/(2(T+1))$ if $t\le T$.
For equal sizes $t$ the submodule generated by $H_\beta$ modulo $H_\beta^2$ and the quotient each carry multiplication by $H_\gamma^2$ modulo $H_\beta$.
Evaluation over the fraction field gives determinant valuation $2S_0$ on each.
The difference $\beta-\gamma$ lies in the ideal generated by the two squares, so every diagonal quotient has exponent at most $A$ in the normalization $v(p)=1$.
A least valuation pivot divides all entries, including in ramified extensions.
The column for one has minimum coefficient valuation at most $q+v(2)$ by additivity of the minimum coefficient valuation and the leading coefficient of the sum.
Evaluating the difference at the $t$ roots gives $tq\le S_0$.
Hence $(4t-1)S_0/t\le(2t-1)A+v(2)$, proving (10).

At two, maximum depth zero gives zero cost and depth $d\ge2$ gives $A\ge4$, absorbing the additive term with saving at least $1/(2(4t-1))$ in the coefficient.
At $0<d<2$ a degree $j-1$ term of the derivative can omit at most $j-1$ of the truncated constant contributions, including the contribution $d$ at $x$ itself.
Multiplication by $(z-x)^j$ and division by $j$ leave valuation at least $m_x^*(d)+d-v_2(j)$.
Up to $2t$ the stated threshold pays the full loss, and above $2t$ integrality suffices.
Thus $A\ge(2t+1)d$ in this case and the coefficient is at most $2t/(2t+1)$.
All these savings cover $1/(8T)$ when $t\le T$.

For the exceptional pairs assigned to one $x$, the partners are distinct and the largest assigned depth is itself exceptional there.
The sum of their depths is bounded by $m_x^*(d_*)\le4T+\lfloor\log_2(2T)\rfloor$.
At most $TD$ points can receive assignments, each pair costing at most $2Td$.
This gives exactly the stated allowance $C_TD$ after multiplication by $\log 2$.
Clearing rational powers and squaring eliminates orientation signs in the invariant products, including the restriction to $Z_H$.
One embedding per prime then computes the rational valuation, and pairs of two large fibers retain coefficient one.
This proves (4) for individual inputs, including $V_H=1$.

When every $t_\beta=1$, the ordered point pairs give $L=\log\Delta(F)$.
The distinct values give a full rank power lattice even in a product algebra, and the ratio of evaluation determinants gives $\Delta(V)=I^2\Delta(F)$ with the index of (11).
Differentiation modulo $(F,F')$ kills $\mathbb Z[y]$ because $F\mid B'$.
Its target has size $\Delta(F)$ by the multiplication determinant, and its image has order dividing $I$.
The inverse image of the image contains the triangular lattice generated by $jX^{j-1}$ for $1\le j<D$ and by $F'$, of index $D!$.
Thus $\Delta(F)\mid D!I$, giving $3v_2(\Delta(F))\le v_2(\Delta(V))+2v_2(D!)$.
At odd primes subtracting $(z-x)B'(z)$ from twice the Taylor difference cancels through degree two.
The ordered product gives the full odd divisibility, with no restriction on the parity of $b$.
This proves (5) and $v_2(D!)\le D$ gives (12).

### Components, flux and contraction

Over each disk the restriction to any component is proper because the boundary maps to the circle and the polynomial tends to infinity at infinity.
Local power coordinates and compactness make the degree constant at every target point when roots count with multiplicity.
Counting over $\beta$ gives at least $j_c(r)$ plus the number of its critical preimages there.
The generic base point makes the outward cuts disjoint and leaves a star-shaped domain.
After deleting the endpoint fibers, polygonal paths between labels can be perturbed within the open component so each segment has only finitely many contacts with the cut lines.
The cut permutations therefore act transitively.
The cycles at each value use $h_z$ transpositions per critical point, so connectivity gives $n_c(r)-1\le m_c(r)$.
These arguments allow repeated values and arbitrary ramification.
If all critical points there lie over $\beta$, the two bounds force just one and $n_c(r)=e_c$.
This holds through $r=\delta_\beta$ because the disks are open.
Counting on the central fiber gives monotonicity of $n_c,j_c$ and the integrand in (14) vanishes near zero on each fixed input.

On a regular boundary the covering degree gives $\int|\nabla g|\,ds=2\pi n_O$.
Weighted Cauchy–Schwarz gives the normalized lower bound $f_O^2/n_O$ after division by $2\pi$.
The normal length element is $d\log r/|\nabla g|$ and regular collars follow by lifting radial segments.
Critical levels have area zero and each regular boundary point is counted once for a fixed target center.
The circle mean and monic product give the outer potential $b^{-1}\log\max(\Lambda,|B|)$.
The jumps $1/a$ and $|B'|/(b\Lambda)$ give the two measures with factor $2\pi$.
The matched masses remove the boundary term at infinity, and the constant outer potential on both supports leaves a single positive copy of $m_0^2\log\Lambda/b$ in (15).
Coincident circles can be combined, and bounded one-sided gradients make the errors at intersections and tangencies vanish.
The restrictions to each circle have only finitely many exceptional levels, so even partially enclosed circles supply nonnegative flux almost everywhere.

With the cap $R$, the logarithmic chart maps into the disk of radius $\delta_\beta/2$ since $e^{\tau+1/8}/8<1/2$.
The quarter estimate includes the open disk of radius $2a_c$.
The exterior reciprocal map in v14 gives diameter at most $4e^{2/b}<32$ on the sublevel used here.
Unit flux from $\log|x-c|$ between $\delta_\beta$ and $R$ costs at most $\log(d_c/a_c)$ on the containing annulus.
Substitution of $e_c\log a_c=\log(e_c|\rho_c|\delta_\beta/b)-(e_c+1)\log8$ gives (16), including the case $\delta_\beta=R$.

For (17) a compact joining path fits in some smaller open sublevel and admits circles of radius $d/(4m)$ at the projected midpoints for all large $m$.
Their self terms cost $\log(4m)/m$ relative to $\log d$.
Projection gives separation at least $d|i-j|/m$, so the remaining loss is at most $2m^{-1}\sum_{k=1}^m\log(m/k)\le2$.
The full unit mass is enclosed above the chosen joining radius and the outer term costs $2/b$.
Decreasing the radius to the infimum gives exactly the indicator integral by nesting, regardless of the endpoint convention.

### Sampling and the weighted sum

The branch at infinity from v7 applies with $\sigma_B=2\tau$.
The simple germ after scaling by $1/w$ continues along compact radial segments, and its rotations exhaust the exterior fiber since a coincidence would persist to infinity.
The $K+1$ possible distances at angle zero are separated by at least $\eta/(6(K+1))>4\lambda$.
Each critical point of the restriction removes at most one choice.
The angular perturbation costs less than $\lambda/4$, leaving a radius-$\lambda$ disk free of those critical values everywhere along the circle, with $\eta/4<q<3\eta/4$.
It suffices that $\tau=o(\eta)$ since the exclusions use the actual modulus of $\beta$.
Properness and simple local inverses on that component give univalent branches on the small disks even at values branched in other components.

One turn from each of the $n_c(q)$ samples covers the boundary, allowing the labels to permute.
Projection of the boundary covers every chord projection of the inner component.
The normalized second coefficient bound gives $|X''/X'|\le4/\lambda$, so each turn changes $\log|X'|$ by at most $8\pi q/\lambda$ along any initial arc.
At the sample $X'=w\psi'(w)/(by)$ with $|w/y|\le1$.
Taking the logarithm of the total length costs $O(K+1+\log(1+\log b))$ besides the maximum in (19).

The regular collars allow continuous labels and measurable choice at ties.
Each selected angle contributes at speed $1/b$, so a full interval has angular probability $\ell=\lambda/(8\pi b)$.
At a shared sample the values differ by at most $e^\tau-e^{-\tau}+e^\tau\lambda/4<\eta/8$ eventually.
The two paths to the common boundary point then lie over both radius-$\eta$ disks.
Fixing one center bounds the multiplicity by $K$, since each center supplies at most one angle there.
Thus $m_f=\ell\sum w_c$ and the stated density bound holds on the disjoint union of circles.

In v14 the bound $|g'|\le16/(1-r)$ gives $(\log J_p)'\le256p^2r/(1-r)$ as well as increasing means.
Every selected radius $\exp((2\tau-s)/b)$ in the reciprocal variable is smaller than the one for $s=\eta/8$, so the same $1024p^2 X_0$ bounds the log mean.
The maximum density, the $K+1$ circles and $1+|\psi'|^p$ give the numerator $C_3(K+1)^2(1+\log b)^2$.
The logarithmic bound times the mass increases up to $\ell W_0<1/10$, and zero mass contributes zero.
There $Y_0\le\log(b/D)+\log(1/\eta)+O_{C_2}(\log(2+\log b))=o(\log b)$.
With $p=\sqrt{Y_0/X_0}/32$ the cost is at most $64W_0\sqrt{X_0Y_0}$.
This proves (18) uniformly for both choices of weights.

The growth bound in v14 at distance $t^{-2}$ gives $\log|B|\le2\tau+b/t$, below $\log\Lambda_\beta$.
The chart circles also lie inside.
The outer term costs at most $4t\le4s$, the self terms are $h_c^2\log r_c$, and the two averages for a pair in $\mathcal P_\beta$ dominate both center and radius logarithms.
Division by $s$ gives (21) with ordered coefficients $u_ch_z$.
Points of one fiber meeting by $R$ have the same class at $\eta$.
In $\mathcal A$ the partner multiplicity is at most $K$, so (17) subtracts $(j_c-h_c)/n_c$ inside the integral with weight $u_c$ and error at most $K(C_0+2\log t)$ per fiber.
This leaves $1-(1+j_c)/n_c$ in (16).
The degree is at most $K+1$ or is $e_c$ for a singleton, so (18) applies with $u_ce_c/2\le p_c$ and $W_0=D$.

In $\mathcal B$ the self term leaves one positive copy of $\log a_c$ after factoring out $u_c$.
Its contraction supplies $1-1/n_c$ above $\delta_\beta$.
Each selected component contains all its corresponding chart circles, hence contributes at least $j_O^2/(s n_O)$ to the energy density after division by $s$.
This equals the sum of $u_cj_c/n_c$ over its centers, with no repeated use of that component.
Subtraction restores (14) and $u_ce_c\le2p_c$ gives the leading cost in (20).
The other errors per fiber are $O(1+\log(1/R)+K\log(2+t_{\max}))=o(\log b)$.

### Graph and intermediate scales

For a fixed target the selected components are disjoint, so their other multiplicities can be summed against the available fibers once.
The upper sheet bound gives $jk/(s_\beta(1+j+k))$.
Bounding $(j+k)/(1+j+k)$ by its aggregate and using $\sum j^2/(j+k)\ge J_1^2/(J_1+K_1)$ proves (22) for nonempty selections.
An isolated vertex costs zero.
For two contributing vertices the two estimates sum to at most $(t+t')/(1+t+t')$.
For three they sum to at most $2t_0/(1+t_0)$.
A sign costs zero, so components of size two or three containing a sign cost at most one or two respectively.
The three pairs of a triple lie within $12r$.
For size $m\ge4$, removing a leaf from a spanning tree loses at least three pairs at tree distance at most three and preserves other tree distances.
Induction gives $3m-6\ge3m/2$ such pairs, each within $12r$.

For a simple two-value component, counting the two fibers separately gives $2k\le n_O\le1+j+k$ and hence $k\le2j$ when $j\ge1$.
At the smaller endpoint this caps the available other multiplicity at $2t$.
For $t'\ge2t$ the costs are at most $2t/(1+3t)$ and $t/(1+3t)$, and for $t'\le2t$ the original sum gives the same total bound.
Thus $t\le T$ saves at least $1/(1+3T)\ge\epsilon$, and $t=t'=1$ costs at most $2/3$.
Larger components already allow coefficient $2/3$.
Sign edges cost $O(D)$ after integration by (9).
Since $12r_*=1/N$, integrating each short-edge count gives exactly its term in $E$, proving (23).

The coefficients in (23) match the half discriminants in (7), (4) and (12) after adjoining the signs.
Using (8) on $Z^*$ and $Z_H$ gives (24) with $O_T(D+\log D)$ upper errors for fixed $T$.
Under the density assumption $D_H\le W/(T+1)\le D/2$, giving $\lambda_0\le1/2-1/(32T)$.
Eventually $64\tau\le\eta$, $1/N\le\eta$, $K\ge4$ and $r_*<b^{-a}<R$ for every fixed $0<a<1$, since $\log D\sim\log b$ and $\log(1/\eta)=o(\log b)$.

A singleton costs zero even at large multiplicity.
For $m_c\le j$ the numerator $1+j_c\ge2$ and $n_c\le j+1$ give the coefficient $q_j$.
Integrating above $r_*$ and using $M_K(\eta)\le M_j(\eta)$ gives coefficient $3-q_j$ in (25).
Splitting instead at $b^{-a}$ gives lengths at most $(1-a)\log b+O(1)$ and $a\log b$, yielding (26).
For $j=2,3,4$ the respective ratios in (25) are bounded below to leading order by $1/16$, $2a/5=1/(80T)$ and $1/36$.
With the respective choices of $a$, the right coefficients in (26) are at least $1/12,a/2,1/30$ before the vanishing errors.
Multiplication by $12,2,30$ gives the respective left coefficients $(24,7),(4,1-a),(60,11)$.
The deletion near signs costs $o(D)$ since each value carries mass one.

### Multiplicity layers and distinct points

With weight one per point the unit sums still cancel, the leading term is $W\log b$ and the sign product divides the product of $\beta^2-1$ with exponents $|C_\beta|$.
Its log lies in $[0,2W]$ and $\sum h_c\log e_c=o(W\log b)$.
At each prime the two orientations cost $a+j\le a(j+1)$ per difference before taking valuations.
Evaluating the monic divisors in each direction bounds the total by $\min(t_\beta,t_\gamma)v(\beta-\gamma)$.
This minimum counts common layers exactly.
Their degrees sum to $W$, so (8) gives (28) including all cross-factor pairs.

For the two masses the ordered off-diagonal center logarithms with coefficients $l_cl_z$ are nonnegative in aggregate by invariance.
The diagonal and outer terms give total energy bounds $O(W\log(2+t_{\max}))$ and $O(Wh_{\max}\log(2+t_{\max}))$ since $\sum h_c^2\le Wh_{\max}$.
Polarization uses the same outer level in each fiber.
The mixed diagonal is $-2\sum t_\beta\log t_\beta$ and the mixed off-diagonal has coefficient $h_z$.
Cauchy–Schwarz across all fibers and the separate invariant product with these exponents place $\sum\log W_c$ between zero and $O(W\sqrt{h_{\max}}\log(2+t_{\max}))=o(W\log b)$.

Under the pair hypothesis the centers near signs have multiplicity $o(W)$, so the diameter bound suffices for their part of (30).
Elsewhere $1+2h_{\max}$ bounds the degree, and $e_c/2\le h_c$ allows (18) with $W_0=W$.
Sign encounters themselves cost $O(W)$ by integrating from the sign distance and using (9).
The other partners have distinct values by (13).
Even a one-sided encounter gives a path over both disks of radius $2r<\eta$, so two edges sharing an endpoint would put three critical points together.
At each radius the edges thus form a matching.
The sum for an edge is at most $(a+j)/(1+a+j)$, bounded by $(a+j)/3$ and by one.
Above $r_*$ this costs at most $W/3$ per logarithmic unit.
Below $r_*$ there are at most $\min(t_\beta,t_\gamma)$ edges for a value pair with distance below $r$, giving total integral at most $\sum E(Z_i)$.
Combining with (27) and (28) would force $1\le1/3+\log D/(2\log b)+o(1)\le5/6+o(1)$.
This excludes every such subsequence and proves eventual existence of a component with three distinct critical points.
It gives no positive fraction of such centers in the general weighted case.

### Controls and evidence limits

At $\xi^2=\xi+1$ the quartic takes value $-5\xi-3$, giving trace $-11$, norm $-1$ and discriminants $5,125$.
After squaring the variable the two quadratic blocks have resultant $5$ and absolute discriminant product $16$.
Thus the ordered cross product is $25$, $L=\log5$ and the complete discriminant is $400$.
The small measure bound is omitted here.
For the sextic, $f_a'=6(x^5-a^5)$ gives five simple points with the stated values and second derivatives.
On $|x|\le a$ the deviation from any chosen value is at most $(1+6+5)a^6$.
Above that radius all five points connect, and there is no further critical level before the large disk containing all six roots counted with multiplicity.
Thus the degree is six, the integrand is $2/3$ and $-\log(30a^4)=(2/3)\log(1/a^6)-\log30$.
The coefficient $-6a^5$ is nonintegral in the indicated range.

I found the local source evidence adequate for these uses.
I accepted the stated normalizations, the three univalent function bounds and the signature bound at the cited passages.
The EP17 row method and Pri11 circle method have explicit local arguments here, including the sign of the kernel and the polynomial outer level.
I checked the selected decisions and review bindings for the five fixed input claims below.
Their mathematical texts before assessment history, with LF endings and one final newline, reproduced the hashes in the selected findings.
I used C933 v233 (1) at its reviewed scope without recursively auditing the earlier estimates, and I did not reinspect original publications or certify their complete proofs.
The result leaves the uniform joining-radius estimate and a positive gap for this family open.
It gives no representation of general shrinking Mahler measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G1022_v15.md#origin) | I checked the lift measure and the preceding concentration comparison. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1022_v15.md#statement) | I checked the hypotheses, degree regimes, weights, quantifiers and conclusions (1) through (5). |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G1022_v15.md#inputs) | I checked (6) through (9), unit products, uniformity and the sign costs. |
| [Finding](#finding) | [Local divisors](../../claims/Yin_C_G1022_v15.md#local) | I checked both fiber sizes, the determinant, the annihilator and the first pivot in (10). |
| [Finding](#finding) | [Prime two](../../claims/Yin_C_G1022_v15.md#two) | I checked all depth ranges, the exceptional assignments, the global products and the constant in (4). |
| [Finding](#finding) | [Derivative on the order](../../claims/Yin_C_G1022_v15.md#order) | I checked (11), the additive indices, the odd valuations and (12) also for reducible polynomials. |
| [Finding](#finding) | [Components](../../claims/Yin_C_G1022_v15.md#components) | I checked properness, cut permutations, degree bounds and nesting in (13) and (14). |
| [Finding](#finding) | [Flux](../../claims/Yin_C_G1022_v15.md#flux) | I checked the level integral, boundary multiplicities, circle jumps and the normalization of (15). |
| [Finding](#finding) | [Diameters](../../claims/Yin_C_G1022_v15.md#diameters) | I checked the chart, the two contractions and the joining threshold in (16) and (17). |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G1022_v15.md#sampling) | I checked the safe circle, all boundary lifts, distortion, overlap and the weighted mean in (18) and (19). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G1022_v15.md#weights) | I checked (20) and (21) with both classes, ordered gains and single use of each component energy. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G1022_v15.md#graph) | I checked (22) and (23) for all component sizes, signs and fiber imbalances. |
| [Finding](#finding) | [Scale bounds](../../claims/Yin_C_G1022_v15.md#bounds) | I checked (24) through (26), both intermediate intervals and all six numerical bounds. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_G1022_v15.md#layers) | I checked (27) and (28) with both orientations, all multiplicities and the layer degrees. |
| [Finding](#finding) | [Mixed masses](../../claims/Yin_C_G1022_v15.md#mixed) | I checked polarization, both diagonal terms and the uniform error in (29). |
| [Finding](#finding) | [Paired components](../../claims/Yin_C_G1022_v15.md#pairs) | I checked (30), asymmetric encounters, both ranges of integration and the subsequence contradiction. |
| [Finding](#finding) | [Examples](../../claims/Yin_C_G1022_v15.md#controls) | I checked the quartic, the substitution and the local six-sheet example. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1022_v15.md#scope) | I checked which conclusions count multiplicities and the limits on the general problem. |
| [Finding](#finding) | [C1022 v7 hypotheses](../../claims/Yin_C_G1022_v7.md#statement) | I checked the monic degree and nonzero critical point convention. |
| [Finding](#finding) | [C1022 v7 exterior](../../claims/Yin_C_G1022_v7.md#branches) | I checked (4), the domain at infinity, univalence and exhaustion. |
| [Finding](#finding) | [C1022 v8 bounds](../../claims/Yin_C_G1022_v8.md#statement) | I checked the hypotheses, field and polynomial discriminants and the second bound of (4). |
| [Finding](#finding) | [C1022 v8 units](../../claims/Yin_C_G1022_v8.md#units) | I checked the resultant, total multiplicities, local degrees and the lift measure. |
| [Finding](#finding) | [C1022 v8 differences](../../claims/Yin_C_G1022_v8.md#fibers) | I checked the block index, monic divisibility and the Taylor cancellation in (6). |
| [Finding](#finding) | [C1022 v8 valuation](../../claims/Yin_C_G1022_v8.md#local) | I checked the valuation convention and the local basis used for torsion. |
| [Finding](#finding) | [C1022 v8 descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the unit quotient and derivative condition used in the torsion exclusion. |
| [Finding](#finding) | [C1022 v8 torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked the exclusion of extra roots of unity and the zero measure argument per factor. |
| [Finding](#finding) | [C1022 v8 small measure](../../claims/Yin_C_G1022_v8.md#small) | I checked (16) and the uniform application of (4) across point factors. |
| [Finding](#finding) | [C1022 v8 quartic](../../claims/Yin_C_G1022_v8.md#example) | I checked the two blocks after substitution and their distinct products. |
| [Finding](#finding) | [C1022 v14 statement](../../claims/Yin_C_G1022_v14.md#statement) | I checked the weights, admissible radius and concentration cited for context. |
| [Finding](#finding) | [C1022 v14 products](../../claims/Yin_C_G1022_v14.md#products) | I checked the orbit argument, both orientations in (5) and the sign terms. |
| [Finding](#finding) | [C1022 v14 coefficients](../../claims/Yin_C_G1022_v14.md#scales) | I checked the local expansion and cancellation in (6) and (7). |
| [Finding](#finding) | [C1022 v14 charts](../../claims/Yin_C_G1022_v14.md#branches) | I checked the three normalized bounds, the diameter and (8) through (10). |
| [Finding](#finding) | [C1022 v14 radius](../../claims/Yin_C_G1022_v14.md#arcs) | I checked the reference radius used for the derivative mean. |
| [Finding](#finding) | [C1022 v14 mean](../../claims/Yin_C_G1022_v14.md#mean) | I checked the radial differential inequality and the constant in (12). |
| [Finding](#finding) | [C1022 v14 circles](../../claims/Yin_C_G1022_v14.md#energy) | I checked the kernel, jumps, outer support and Green identity (15). |
| [Finding](#finding) | [C1022 v14 sheets](../../claims/Yin_C_G1022_v14.md#components) | I checked the two-value permutation argument extended in (13). |
| [Finding](#finding) | [C1022 v14 levels](../../claims/Yin_C_G1022_v14.md#flux) | I checked the area and flux factors in (20) through (22). |
| [Finding](#finding) | [C1022 v14 limit](../../claims/Yin_C_G1022_v14.md#bound) | I checked the degree regime and the preceding positive fraction used for context. |
| [Finding](#finding) | [C992 v31 graph](../../claims/Yin_C_G0992_v31.md#graph) | I checked (13) for arbitrary simple graphs and its restriction to smaller value sets. |
| [Finding](#finding) | [C933 v233 deficit](../../claims/Yin_C_G0933_v233.md#statement) | I checked the scope of (1) used in v8 (16). |
| [Finding](#finding) | [C933 v233 uniformity](../../claims/Yin_C_G0933_v233.md#induction) | I checked the degree induction and the order of choices of the absolute constants. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the logarithm and Haar probability in arXiv v1, section 1. |
| [Finding](#finding) | [Den09 U001 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction including the leading coefficient and zeros at the origin. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, section 1.2, (1.2) and the boundary convention for circle averages. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic resultant product with repetitions in arXiv v1, section 2. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared difference convention of arXiv v2, section 9. |
| [Finding](#finding) | [Sut18 discriminant](../literature/Sut18/readme.md#discriminant) | I checked Lecture 14, Corollary 14.20, page 8, with the actual number of complex places. |
| [Finding](#finding) | [EP17 ordering](../literature/EP17/readme.md#edition) | I checked the simple graph and row ordering of arXiv v1, Theorem 3 and (3), pages 2 through 5. |
| [Finding](#finding) | [Pri11 U002](../literature/Pri11/Yin_U002.md#pri11-u002) | I checked the method of arXiv v1, (4.17) and (4.18), pages 15 and 16, at its recorded scope. |
| [Finding](#finding) | [Hay59 edition](../literature/Hay59/readme.md#edition) | I checked the edition for Part III, section 3.1, Theorems 1 through 3, pages 73 through 81, as inspected in v14. |
| [Finding](#finding) | [Hay59 coefficients](../literature/Hay59/readme.md#area) | I checked the area and coefficient cautions relevant to the normalized disk bounds. |
| [Finding](#finding) | [R3200 evidence](Yin_R_G3200_v1.md#finding) | I checked the prior coverage of the exterior germ. |
| [Finding](#finding) | [R3201 evidence](Yin_R_G3201_v1.md#finding) | I checked the prior coverage of inverse continuation. |
| [Finding](#finding) | [R3218 evidence](Yin_R_G3218_v1.md#finding) | I checked the prior coverage of units and small measure. |
| [Finding](#finding) | [R3219 evidence](Yin_R_G3219_v1.md#finding) | I checked the prior coverage of descent and the examples. |
| [Finding](#finding) | [R3248 evidence](Yin_R_G3248_v1.md#finding) | I checked the prior coverage of the weighted products and angular mean. |
| [Finding](#finding) | [R3249 evidence](Yin_R_G3249_v1.md#finding) | I checked the prior coverage of the analytic bounds and their source evidence. |
| [Finding](#finding) | [R2964 evidence](Yin_R_G2964_v1.md#finding) | I checked the prior coverage of the graph determinant. |
| [Finding](#finding) | [R2817 evidence](Yin_R_G2817_v1.md#finding) | I checked the prior coverage of the uniform discriminant deficit. |
