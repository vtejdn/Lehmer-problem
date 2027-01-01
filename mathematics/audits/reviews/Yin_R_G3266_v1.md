---
author: Yin
---

# Independent review of critical points in connected preimages at two radii

## Finding

At 2027-01-01T10:17 UTC I found no mathematical gap in the full [statement of C1022 v15](../../claims/Yin_C_G1022_v15.md#statement) or its argument through (30), the examples and the final qualifications.
I checked the entire working file with SHA-256 `12BACE2829013766E2105E254A08C745D4878EF43BFB8CA7E0782CECF0DBCA66`.
Under the stated hypotheses I find (1)–(5) justified, including the existence of a component containing at least three distinct critical points for every sufficiently large index even with arbitrary multiplicities.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context and took no part in developing the proof.
I received the fixed candidate, the objective, the requested checks and the applicable rules.
I formed my initial findings from the candidate and the relevant mathematical bodies of its cited inputs with assessment histories and prior findings withheld.
I then compared the relevant decisions, earlier findings and local source evidence, including the comparison in C426 placed after its assessment history.
I used no development discussion or author defense.

### Values, powers and uniformity

Removing powers of the variable preserves the circle integral, and centered Jensen adds the interior corrections to the logarithm of the remaining constant term.
This gives the total natural logarithm with $\log|a|$ retained, counting multiplicities and allowing integrable boundary zeros.
The monic resultant gives $Q$ with each $B(c)$ repeated $h_c$ times.
Every difference of a root of $B$ and a root of $U$ is integral and has an integral inverse from the unit product.
Thus $S(c)$ and $B(c)$ are units, $G(c)\ne0$ and $B-B(c)$ has order $1+h_c$.
For each point factor the number of extensions of an embedding of the value field equals the relative degree of the point field.
Weighting by the order of the point factor in $U$ and summing gives $t_\beta$.
For the lift in the introduction, $(B^2-1)U$ is monic with unit resultant against $B$.
The two sign factors each give $2b$ lifted roots, and the additional reciprocal pairs contribute $\sum_{U(c)=0} h_c\bigl|\log|B(c)|\bigr|=2\tau$ over distinct points, retaining coincidences.

I checked the exclusion of torsion values other than the signs in v8, using its local notation.
Over the unramified subfield the first $e$ powers of a uniformizer form an integral basis by their distinct valuations modulo one.
The residue generator lifts by separability and completeness.
In the extension used for descent, ramification index $s$ over the smaller field gives initial degree $s$ modulo $p$ for the representative $J$ of its uniformizer when $e>1$.
Thus $a(J)=gW$ has unit $W(\rho)$ since the reductions of the two minimal polynomials are powers of degrees $e$ and $se$.
Differentiation and the vanishing derivative of the expression in critical values give $g'(\rho)\mid q'(\pi)J'(\rho)$ and $a'(\pi)J'(\rho)=g'(\rho)W(\rho)\ne0$.
Cancellation and restriction give $a'(\pi)\mid q'(\pi)$ in the smaller valuation ring.
For a root of unity of odd prime order or of order four, the shifted cyclotomic polynomial is Eisenstein of degree greater than one and the representative $1+T$ violates this divisibility.
Every higher torsion order would give one of these orders by powering.
Bounded integer coefficients of the polynomials on positive powers of a zero measure unit factor force torsion.
This leaves just the signs, while every conjugate of each positive factor stays in $Z$.
The unit constant term bounds each absolute log modulus by $\tau$, and counting multiplicities gives $D\le W\le\deg U\le b-1$.

For a point factor of relative degree $k$ over $J=\mathbb Q(\beta)$, the blocks are precisely the fibers of the embeddings of $J$.
On the product basis of $\mathcal O_J[c]$, removing the Vandermonde matrix in each block leaves $k$ copies of the embedding matrix of an integral basis of $J$.
The power basis changes the absolute determinant by the index $I$.
Squaring and cancelling the within-block products gives the ordered cross product $|\operatorname{disc}J|^k I^2$.
Monic division by each block polynomial to power $h_c+1$ and evaluation on the other blocks bound this product to that power by $\Delta(P)^k$ for the value polynomial $P$.

I checked the discriminant saving of C933 v233 at the scope needed for (6).
Inverses of the values belong to their integral ring by the unit equations, so the torsion conclusion makes all odd prime powers preserve the degree of $\beta$.
Thus the bounded relative degree case of v233 suffices throughout the interval $(y,2y]$ with $x=1/m(P)$ and $y=x^{2/3}\log x$.
The modulus-one prime count gives asymptotically $(3/2)x^{2/3}$ primes.
For clarity, let $l=\lfloor\epsilon_0 x^{1/3}\rfloor$ with small fixed $\epsilon_0\le1/100$ and choose between $l^2/2$ and $l^2$ such primes.
Their powered polynomials are coprime to one another and to $P$ by the distinct measures at equal degree.
Frobenius gives congruence to $P$ modulo each corresponding prime, hence an absolute resultant at least $p^d$.
The successive monic product basis for the stacked remainder maps puts the repeated modulus $P^l$ first and gives the product of resultants on the diagonal blocks.
Cauchy–Binet bounds the squared minor by the row Gram determinant, which successive orthogonal projection bounds by the product of the individual Gram determinants.
The powered columns occur at indices $pj$ after a basis change of nonzero integral determinant.

At length $d(l+l^2)$ the shift Gram determinant equals the remainder Gram determinant by the unit triangular bottom block of the shifts.
The Fourier expansion selects $n=dl^2$ points with prefactor times number of terms at most $1/n!$.
Sampling one point from each of $dl$ consecutive groups preserves points with probability $1/l$ and cross-group pairs with probability $1/l^2$.
The within-group log cost is at most $n(l-1)\log(2\pi/(dl))$ by the sum of spans.
Together with the sampled row bound $(d+dl)^{dl}$ and the factorial this leaves $O(l^3)$ after division by $d$.
Evaluation multiplies the remainder Gram determinant by $\Delta(P)$, so the squared row norms give v233 (7).
Writing $u$ for the number of selected primes and dividing by $lu\log x$, the largest radial error is at most $8(1+l)x^{-1/3}$ and the other errors tend to zero.
The lower coefficient is at least $4/3$, giving the asserted uniform deficit of order at least $x^{1/3}\log x$.

Since $0<m(P)\le\tau/t_\beta$ and $\Delta(P)\ge1$, this forces $d\to\infty$ uniformly and $t_{\max}\ll(\log b)^3$.
With $s$ pairs of nonreal embeddings, Sut18 gives a root discriminant at least $(\pi/4)^{2s/d}2^{2\lfloor d/2\rfloor/d}$, uniformly separated from one for large $d$.
The block inequality therefore yields $h_{\max}\ll\log b$.
These estimates apply to each point factor even when several give the same value polynomial.

### Products and local estimates

Clearing the invariant rational exponents makes the unit logarithms cancel and makes the sums for integral differences nonnegative.
The $W_c$ terms cancel precisely the other points of the same fiber in $\rho_c$.
In v14 (5) the inequality $j/(a(j+1))+a/(j(a+1))\le1$ holds also when one multiplicity is one.
Cauchy–Schwarz then bounds the two orientations by the weighted divisibilities of $B-\gamma$ and $B-\beta$, with total coefficient one on the unordered value pair.
The sign products divide the evaluations at the signs, costing at most $2D$ in (7).
The term $\sum p_c\log e_c$ is $o(D\log b)$ by (6).
Both exponent choices in (9) give invariant nonzero integer products with bounded positive log per unit of weight.
Thus the two sign neighborhoods cost $O(D/\log(1/\eta))$ in value count and $O(W/\log(1/\eta))$ in total multiplicity.

In (8) the divided differences are formed from the original Vandermonde rows in order of modulus.
The triangular diagonal uses each edge once, and the row with $h$ earlier neighbors has norm at most $d_Y^{h+1/2}\max(1,|z|)^{d_Y-1}$ by the monomial expansion.
Subtracting $\log N$ per edge leaves the nonpositive correction $|\mathcal E|\log(d_Y/N)$.
Singletons and the empty set have zero cost, and adjoining the signs multiplies $\Delta(V)$ by $4|V(1)V(-1)|^2\ge1$.

For simple contributing points, evaluation of both squared fiber divisors gives $2S_0\le\min(t_\beta,t_\gamma)A$.
For unequal sizes $t<t'$ the coefficient is at most $(1+t/t')/2\le1-1/(2(t+1))$.
For equal sizes $t$ the ideal of $H_\beta$ modulo its square and the quotient by that ideal each carry the same multiplication on the rank $t$ module modulo $H_\beta$.
Each contributes valuation $2S_0$ to the determinant.
The difference of the two values kills the cokernel, so each diagonal valuation after integral elimination is at most $A$.
The column of $1$ represents $H_\gamma^2-H_\beta^2$ since the leading terms cancel.
The minimum coefficient valuation is additive on products by reduction, the sum of the monic polynomials has leading coefficient two, and evaluating their difference at the $t$ roots gives $tq\le S_0$.
Thus the first pivot costs at most $S_0/t+v(2)$, so $4S_0\le (2t-1)A+S_0/t+v(2)$, giving (10).

At two the case of maximum depth $d=0$ costs zero and $d\ge2$ gives $A\ge2d\ge4$, leaving a saving at least $1/(2(4t-1))$.
For $0<d<2$ the coefficient of degree $j-1$ in the derivative loses at most $(j-1)d$ from the truncated sum, including the term at the center.
Multiplying by the displacement to power $j$ and dividing by $j$ leaves at least $m_x^*(d)+d-v_2(j)$.
Up to $2t$ the stated threshold gives $(2t+1)d$, and higher degrees give that bound by integrality.
The resulting coefficient is at most $2t/(2t+1)$.
For the exceptions assigned to a fixed $x$, each partner is distinct and the largest assigned depth is itself exceptional there.
Their summed depths are bounded by $m_x^*(d_*)\le4T+\lfloor\log_2(2T)\rfloor$.
At most $TD$ centers and cost at most $2Td$ per pair give precisely $C_TD$ after multiplication by $\log2$.
Every remaining required saving dominates $1/(8T)$.
Squaring after clearing exponents makes the products rational independently of orientation, so a single embedding per prime suffices for (4), including empty $Z_H$.

When every $t_\beta=1$, the ordered product gives $L=\log\Delta(F)$.
Evaluation at distinct coordinates shows that $\mathbb Z[y]$ has full rank and gives $\Delta(V)=\Delta(F)I^2$ even for reducible polynomials.
Differentiating a multiple of $F$ gives zero modulo $(F,F')$, and $F\mid B'$ kills the subring under the additive map.
Its target has size $\Delta(F)$ by multiplication by $F'$.
Under reduction modulo $F'$ the preimage of the derivative image contains the triangular list with leading coefficients $1,\ldots,D-1,D$ ending in $F'$.
Hence the cokernel order divides $D!$ and the image order divides $I$.
This gives $3v_2(\Delta(F))\le v_2(\Delta(V))+2v_2(D!)$.
Subtracting $(z-x)B'(z)$ from twice the Taylor difference leaves only degrees at least three since $B'(x)=0$.
Multiplication over ordered pairs gives the odd part, and $v_2(D!)<D$ gives (12) for either parity of $b$.

### Components, flux and contraction

The target disks omit zero, so every critical point they capture is counted in $U$.
Properness on a component follows from bounded preimages of compact sets and the boundary mapping to the circle.
Local power coordinates then give constant degree with multiplicity.
Counting over the center gives $n_c\ge j_c+\#(C_\beta\cap\Omega_c)$.
Cuts from the distinct critical values away from a generic base point leave a star-shaped domain.
Each endpoint permutation uses $h_z$ transpositions for the cycle at $z$, with separate cycles for coincident values.
Deleting the finitely many endpoint fibers preserves path connectivity.
Perturbing intermediate vertices off the preimages of the cut lines makes each segment meet them only finitely often, so the permutations act transitively.
The transposition graph needs at least $n_c-1$ edges, proving (13) also at radii with a critical value on the excluded boundary.
A single critical value thus permits just one critical point in the component of a center, with $n_c=e_c$.
This holds through $\delta_\beta$ and makes the integrands vanish near zero for each fixed input.

At a regular level the boundary degree equals the inside count by local inversion.
Consequently $\int_{\partial O}|\nabla g|\,ds=2\pi n_O$ and weighted Cauchy–Schwarz gives the normalized cost $f_O^2/n_O$ per $d\log r$.
The coordinates $g,\arg(B-\beta)$ give normal length $d\log r/|\nabla g|$.
Radial lifts over intervals free of critical levels give collars, and the finitely many critical levels have area zero by local power coordinates.
For one target center distinct components use disjoint regular boundary pieces.
The selections in the proof are measurable by nesting and the finite changes of the counts.

Circle means on the monic fibers give $P_{\nu_\Lambda}=b^{-1}\log\max(\Lambda,|B|)$.
The inner and outer normal jumps before weighting are $1/a$ and $|B'|/(b\Lambda)$, each giving $2\pi$ times its probability density.
Finite circle means control logarithmic singularities, and bounded one-sided gradients make the boundary errors at intersections and tangencies vanish.
Equal total masses cancel the leading terms at infinity.
In Green's identity the two mixed terms and outer self term leave one copy of $m_0^2\log\Lambda/b$, with the negative inner self integral in (15).
Away from the outer support the flux counts enclosed circle mass, including a nonnegative contribution from every partial circle.
The trigonometric restrictions exclude only finitely many tangency or constant levels per circle.

The first nonzero Taylor coefficient of $B(c+x)/\beta-1$ is $b/(e_c\rho_c)$ in degree $e_c$.
The chart for $\beta\exp(z^{e_c})$ continues from this germ since all noncentral values in the smaller disk are regular.
Equal chart images would give equal powers, and distinct rotations cannot agree by simplicity away from zero and their different derivatives at zero.
The quarter theorem with parameter $\delta_\beta/8$ gives the open disk of radius $2a_c$, mapping within $\delta_\beta/2$ of $\beta$.
Thus the selected component boundaries for $\delta_\beta<r<R$ lie in the annulus from $a_c$ to $d_c$ about $c$.
Unit flux for $\log|x-c|$ costs at most $\log(d_c/a_c)$ there.
Substitution of $a_c$ leaves $(e_c+1)\log8$ and the integral of $1-e_c/n_c$ in (16), including the case $\delta_\beta=R$.

For (17) a compact connecting path fits at some $s<R$.
Its projection supplies centers separated by at least $d|i-j|/m$, with $d=|c-z|$.
At large $m$ the circles of radius $d/(4m)$ remain inside the component.
The loss from $\log d$ in their averaged integral is at most $\log(4m)/m+2$ by the integral comparison for $\sum_k\log(m/k)$.
The outer level $\exp(2)$ contributes $2/b$ and the full inner mass gives unit flux from $s$ to $R$.
Nestedness allows $s$ to decrease to the joining threshold, with its endpoint immaterial to the integral.

### Exterior sampling and the two classes of centers

For v7 the rescaled equation $t^b B(V/t)=1$ has a simple root at one at $t=0$.
Strict disk comparison isolates the germ and simple roots continue along radial segments for $0<|t|<\exp(-2\tau/b)$.
The finite subdivisions work for nearby endpoints.
The $b$ rotations remain distinct by simplicity and their leading terms at infinity, so $\psi$ is injective and exhausts each exterior fiber.
For $R'\ge\exp(2\tau/b)$ and $|B(a)|\le(R')^b$, the function $R'/(\psi(R'/z)-a)$ is normalized univalent on the disk.
The omitted-value bound gives diameter at most $4R'$ for that sublevel, hence $d_c\le32$.
At the smallest $R'$ the growth bound gives $|x-c|\ge R'(2\cosh q-2)\ge q^2$ for exterior $x=\psi(R'/z)$ with $q=-\log|z|$.
This verifies $\log|B(x)|\le2\tau+b\sqrt{|x-c|}$ and the inclusion of the circles of radius $t_\beta^{-2}$ below $\Lambda_\beta$.

The $K+1$ test distances are spaced by at least $\eta/(6(K+1))>4\lambda$.
Each critical point of the restriction discards at most one, and angular motion costs less than $\lambda/4$.
Since $\tau=o(\eta)$, the surviving $q$ is between $\eta/4$ and $3\eta/4$ and every radius-$\lambda$ disk along that circle stays inside the larger target disk and avoids the restricted critical values.
Compact lifting and uniqueness therefore give univalent inverse branches on those disks, including when another component has a critical value there.
One turn starting from every boundary preimage covers the boundary even when the labels are permuted.
Rescaling the second coefficient gives $|X''/X'|\le4/\lambda$, so each turn changes $\log|X'|$ by at most $8\pi q/\lambda$.
Projection of the boundary covers every chord projection of the smaller component.
Using $X'(y)=w\psi'(w)/(by)$ and the sheet bound gives (19).

The regular collars allow continuous labels and a measurable choice at ties.
Each selected angle has a unique parameter on that center's interval and the change to angular probability gives $\ell=\lambda/(8\pi b)$.
At a shared sample the values differ by at most $e^\tau\lambda/4+e^\tau-e^{-\tau}<\eta/8$ eventually.
The paths to the common regular boundary point stay over both radius-$\eta$ disks.
All sharing centers therefore lie in one such component and there are at most $K$.
This gives the asserted density bound and mass $\ell\sum w_c$ without a sheet factor.

For the disk logarithm of the exterior derivative, v14 gives $|g'|\le16/(1-|z|)$ by the disk coefficient bound and the maximum principle.
Integrating $\Delta\exp(p\operatorname{Re}g)=p^2|g'|^2\exp(p\operatorname{Re}g)$ gives increasing circular means bounded by $(1-r)^{-256p^2}$.
All sampled radii in that disk are at most $\exp((2\tau-\eta/8)/b)$, leaving $1-r\ge3\eta/(64b)$.
Jensen with density $f/m_f$ gives the stated factor $C_3(K+1)^2(1+\log b)^2$ from the density bound and the sum over circles.
For fixed $p$ the mass expression increases up to $\ell W_0<1/10$, and zero mass gives zero.
At this endpoint the logarithm is bounded by $\log(b/D)+\log(1/\eta)+O_{C_2}(\log(2+\log b))=o(\log b)$.
The choice $p=\sqrt{Y_0/X_0}/32$ proves (18) since $X_0=O(\log b)$ and $K=o(\log b)$.

In (21) the outer cost is at most $4t\le4s$, the self terms are $h_c^2\log r_c$, and the ordered cross terms dominate the center logarithms.
For two radii $t^{-2}$ they also dominate $\log(t^{-2})$.
Same-fiber centers meeting by $R$ share their radius-$\eta$ component and hence their class.
In $\mathcal A$ the total multiplicity of partners at $R$ is at most $K$ whenever there is a partner.
The extra gain in (21) thus subtracts the integral of $(j_c-h_c)/n_c$ with weight $u_c$, up to $K(C_0+2\log t)$ per fiber by (17).
This leaves $1-(1+j_c)/n_c$ in (16).
The self cost is at most $2\log t$ per fiber.
Even a singleton of high multiplicity has $O(1+\log b)$ sheets by (6), so (18) applies with $u_ce_c/2\le p_c$ and $W_0=D$.

In $\mathcal B$ the self term leaves one copy of $\log a_c$ in $A_c-h_c\log a_c$.
Contraction gives the integral of $1-1/n_c$ above $\delta_\beta$.
There each selected component contains the complete circles of its own fiber centers and has flux at least $j_O$.
Counting it once gives $j_O^2/(s n_O)=\sum_{c\in C_\beta\cap O}u_c j_c/n_c$.
Subtracting this cost gives precisely the remaining terms of (14).
The leading expense is at most $2M_K(\eta)\log b$ and the other errors in (20) are negligible since $K\log(2+t_{\max})+\log(1/R)=o(\log b)$.

### Counting at every radius

For a fixed target center the source components are disjoint, giving the bound $jk/(s_\beta(1+j+k))$ per component.
Factoring out the maximum $(J_1+K_1)/(1+J_1+K_1)$ and using $\sum j^2/(j+k)\ge J_1^2/(J_1+K_1)$ gives (22), with zero contribution for an empty selection.
This argument works separately at each target center.
An isolated value contributes zero.
Two vertices in $Z$ alone cost at most $(t+t')/(1+t+t')$ and three cost at most $2t_0/(1+t_0)$.
A sign removes at least one unit from the trivial vertex bound.
In a tree of size $m\ge4$ deleting a leaf removes at least three pairs at distance at most three, preserving all other distances.
Starting from three vertices gives at least $3m-6\ge3m/2$ pairs, all at geometric distance below $12r$.

In a two-vertex component with both values in $Z$ and all contributing points simple, counting both fibers separately gives $2k\le n_O\le1+j+k$ and hence $k\le2j$ when $j>0$.
At the smaller endpoint the available opposite multiplicity is at most $\min(t',2t)$.
Combining with the reverse estimate gives at most $3t/(1+3t)$ on either side of $t'=2t$, and $2/3$ for $t=t'=1$.
Thus a small endpoint saves at least $\epsilon$, and only two endpoints in $Z_H$ can need the full coefficient among pairs in $Z$.
In components of size at least three the total cost is at most two thirds of the number of counted pairs.
Integrating the sign edges costs $O(D)$ by (9), and $12r_*=1/N$ gives exactly the three estimates in (23).

Combining the matching coefficients in (4), (7), (12) and (23) with (8) gives (24).
When $D\ge\kappa b$ and $T=\lceil2/\kappa\rceil$ is fixed, $D_H\le W/(T+1)\le D/2$ leaves $\lambda_0\le1/2-1/(32T)$.
Each singleton costs zero and for $m_c(r)\le j$ the cost is at most $q_jp_c$ since $n_c\le j+1$, $1+j_c\ge2$ and $u_c\le p_c$.
This gives $C(r)\le q_jD+(1-q_j)M_j(r)$ without assuming monotonicity of $C(r)$.
The sets counted by $M_j$ grow with radius, so (25) follows by bounding the interval above $r_*$ by its endpoint estimate and using $M_K(\eta)\le M_j(\eta)$.
For fixed $0<a<1$, $\log D\sim\log b$ and $\log(1/R)=o(\log b)$ put $b^{-a}$ strictly between the endpoints eventually.
The two lengths are bounded by $(1-a)\log b+O(1)$ and $a\log b$, giving (26).
In order $j=2,3,4$ the quotients in (25) give $1/16$, $1/(80T)$ and $1/36$ as lower coefficients.
The coefficients of $D$ on the right of (26) are bounded below up to vanishing errors by $1/12$, $a/2$ and $1/30$ at $a=1/8,1/(32T),1/12$ respectively.
Multiplication by $12,2,30$ gives the stated two-radius inequalities.
The removed sign neighborhoods have weight $o(D)$ even when counted at both radii.

### Arbitrary multiplicities and the two examples

With coefficient one on each distinct center the leading sum is $W\log b$.
The discarded terms in (27) are bounded above by $W\log(1+h_{\max})+2W$ using the sign divisibilities.
For multiplicities $a,j$ the ordered contributions give $a+j\le a(j+1)$.
Evaluating the opposite fiber divisor and reversing the roles bounds each unordered value pair at every prime by $\min(t_\beta,t_\gamma)v(\beta-\gamma)$.
That minimum counts the common layers exactly.
Each $Z_i$ is invariant and $\sum_i|Z_i|=W$, so (8) gives the right side of (28) with a single $W\tau$.

For masses one and $h_c$ the off-diagonal center logarithms with symmetric products of masses have nonnegative total separately by integrality and invariance.
The common radius $t^{-2}$ gives diagonal losses $2\log t$ times the squared masses.
Their respective sums of squares are bounded by $W$ and $Wh_{\max}$.
Polarization uses the same outer level in each fiber.
Cauchy–Schwarz over the planes indexed by the fibers bounds the mixed gradient term by $O(W\sqrt{h_{\max}}\log(2+t_{\max}))$.
The mixed diagonal is $-2\sum t_\beta\log t_\beta$, and the ordered off-diagonal terms dominate $\sum_c\log W_c$ with coefficient $h_z$ at $(c,z)$.
This last sum is nonnegative by its own invariant product.
The resulting bound is $o(W\log b)$ since $\sqrt{\log b}\log\log b=o(\log b)$, proving (29).

Suppose all contributing components at $\eta$ have at most two distinct critical points on a subsequence.
Discarding sign neighborhoods costs $o(W\log b)$ in (30) by (9), $e_c\le2h_c$ and $d_c\le32$.
The other components have at most $1+2h_{\max}$ sheets, and $e_c/2$ satisfies (18) with $W_0=W$.
In the remaining integral a nonzero term needs a partner of different value by (13).
A sign partner costs at most $\log^+(1/|\beta-\sigma|)$ per center after integration, hence $O(W)$ in all.

An encounter visible from either endpoint at $r<R$ supplies a path over both disks of radius $2r$ by the triangle inequality.
Two edges at one endpoint would place three distinct points in its component at $\eta$.
Thus the contributing pairs at each radius are disjoint even for one-sided encounters.
The two possible charges sum to at most $(a+j)/(1+a+j)$, bounded by both $(a+j)/3$ and one.
The first bound gives $W/3$ at every radius above $r_*$ up to $R$.
Below $r_*$ the second gives at most $\min(t_\beta,t_\gamma)$ per value pair at distance below $r$, hence integrated cost at most $\sum_i E(Z_i)$.
Adding (29) to the summed contractions now conflicts with (27) and (28), since $1\le1/3+(\log D)/(2\log b)+o(1)\le5/6+o(1)$.
This excludes every such subsequence and proves eventual existence.
It gives no positive fraction of centers with three distinct points for unrestricted multiplicities.

For the quartic, differentiation gives $4(X+1)(X^2-X-1)$ and at $\xi^2=\xi+1$ the value is $-5\xi-3$.
The values have sum $-11$ and product $-1$, giving discriminants $5$ and $125$.
After substitution the extra point zero has value $-1$ and the two quadratic blocks have resultant $(\xi-\xi')^2=5$.
Thus the ordered cross product is $25$, the absolute within-block product is $16$ and $L=\tfrac12\log25=\log5$.
The quartic lies outside the small measure range.
For the sextic, $f_a'=6(x^5-a^5)$ gives five simple points with values $1-5a^6\omega$ and second derivatives $30a^4\omega^4$.
The three terms bounding the difference along the radial paths cost at most $(1+6+5)a^6$.
All six sheets occur at large radius and no critical level intervenes above $12a^6$, so the count stays six there.
The integrand $1-2/6$ and the log of the inverse second derivative modulus $4\log(1/a)-\log30$ give the same coefficient $2/3$ relative to $\log(1/a^6)$.
The nonintegral family tests only this local behavior.

### Source evidence and limits

I found the local source evidence adequate for these uses.
I accepted the recorded statements and conventions at the passages bound below and checked their applicability without a fresh inspection of the original editions or a full audit of their proofs.
Den09 supplies the normalized integral and Hay59 supplies the centered formula with the boundary argument.
The Hay59 inequalities in v14 use the normalization $f(0)=0$, $f'(0)=1$ and the squared modulus of the derivative in the area calculation.
EP17 supplies the row ordering and Pri11 supplies the regularization method.
The determinant inequality and the identity for unequal circle masses with an outer polynomial level are proved locally.

I compared the selected input decisions and the relevant earlier findings after the mathematical check.
For C1022 v7, v8, v14, C992 v31 and C933 v233, v197, v178 the mathematical text before assessment history with LF endings and one final newline matches the hashes in R3200, R3218, R3248, R2964, R2817, R2458 and R2303 respectively.
The corresponding text of C904 v296 differs from the hashes in R2236 and R2237.
I used those findings for comparison only and verified the current block determinant directly.
My checks of earlier arguments concern their actual uses here, including the bounded relative degree case sufficient for the discriminant saving.
I give no Task verdict.
The proof leaves open a uniform bound for the weighted mean of the logarithms of inverse joining radii, a uniform positive gap for this family and a representation of arbitrary shrinking positive measures by this construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C1022 v15 · statement](../../claims/Yin_C_G1022_v15.md#statement) | I checked all hypotheses, quantifiers, weights and conclusions (1)–(5). |
| [Finding](#finding) | [C1022 v15 · origin](../../claims/Yin_C_G1022_v15.md#origin) | I checked the lift normalization and the earlier concentration comparison. |
| [Finding](#finding) | [C1022 v15 · inputs](../../claims/Yin_C_G1022_v15.md#inputs) | I checked the units, multiplicity bounds, ordered products and sign losses in (6)–(9). |
| [Finding](#finding) | [C1022 v15 · local](../../claims/Yin_C_G1022_v15.md#local) | I checked both orientations, the multiplication determinant, the cokernel and the first pivot in (10). |
| [Finding](#finding) | [C1022 v15 · two](../../claims/Yin_C_G1022_v15.md#two) | I checked every depth range, the exceptional assignments and the passage to real logarithms in (4). |
| [Finding](#finding) | [C1022 v15 · order](../../claims/Yin_C_G1022_v15.md#order) | I checked the additive derivative, the lattice index and both prime cases of (5), (11) and (12). |
| [Finding](#finding) | [C1022 v15 · components](../../claims/Yin_C_G1022_v15.md#components) | I checked properness, cut permutations, nested counts and the lower endpoint in (13)–(14). |
| [Finding](#finding) | [C1022 v15 · flux](../../claims/Yin_C_G1022_v15.md#flux) | I checked level coordinates, boundary degrees, partial circles and Green’s identity (15). |
| [Finding](#finding) | [C1022 v15 · diameters](../../claims/Yin_C_G1022_v15.md#diameters) | I checked the capped chart, annulus and projected path estimates in (16) and (17). |
| [Finding](#finding) | [C1022 v15 · sampling](../../claims/Yin_C_G1022_v15.md#sampling) | I checked the surviving radius, all boundary lifts, distortion, overlap and the weighted mean in (18)–(19). |
| [Finding](#finding) | [C1022 v15 · weights](../../claims/Yin_C_G1022_v15.md#weights) | I checked the two circle radii, ordered gains and flux subtraction in (20)–(21). |
| [Finding](#finding) | [C1022 v15 · graph](../../claims/Yin_C_G1022_v15.md#graph) | I checked the aggregation, tree counts and all three coefficients in (22)–(23) at each radius. |
| [Finding](#finding) | [C1022 v15 · bounds](../../claims/Yin_C_G1022_v15.md#bounds) | I checked the degree errors, scale split and substitutions in (24)–(26). |
| [Finding](#finding) | [C1022 v15 · layers](../../claims/Yin_C_G1022_v15.md#layers) | I checked the signs, both valuation bounds and the exact layer count in (27)–(28). |
| [Finding](#finding) | [C1022 v15 · mixed](../../claims/Yin_C_G1022_v15.md#mixed) | I checked the two energies, mixed diagonal and uniform error in (29). |
| [Finding](#finding) | [C1022 v15 · pairs](../../claims/Yin_C_G1022_v15.md#pairs) | I checked (30), one-sided encounters, disjointness and the contradiction with arbitrary multiplicities. |
| [Finding](#finding) | [C1022 v15 · controls](../../claims/Yin_C_G1022_v15.md#controls) | I verified the quartic, the substituted products and the six-sheet test. |
| [Finding](#finding) | [C1022 v15 · scope](../../claims/Yin_C_G1022_v15.md#scope) | I checked which conclusions require simplicity and the remaining limitations. |
| [Finding](#finding) | [C1022 v14 · statement](../../claims/Yin_C_G1022_v14.md#statement) | I compared the weights, admissible radii and the interpretation of the earlier concentration bound. |
| [Finding](#finding) | [C1022 v14 · products](../../claims/Yin_C_G1022_v14.md#products) | I checked both orientations in (5) and the contributions at the signs. |
| [Finding](#finding) | [C1022 v14 · scales](../../claims/Yin_C_G1022_v14.md#scales) | I checked the leading coefficient and the cancellation of same-fiber terms in (6)–(7). |
| [Finding](#finding) | [C1022 v14 · branches](../../claims/Yin_C_G1022_v14.md#branches) | I checked (8)–(10), the diameter bound, growth and the continuation of the chart. |
| [Finding](#finding) | [C1022 v14 · arcs](../../claims/Yin_C_G1022_v14.md#arcs) | I checked the reference radius used to compare the circular means. |
| [Finding](#finding) | [C1022 v14 · mean](../../claims/Yin_C_G1022_v14.md#mean) | I checked monotonicity and the uniform exponential moment in (12). |
| [Finding](#finding) | [C1022 v14 · energy](../../claims/Yin_C_G1022_v14.md#energy) | I checked the potentials, integrability, jumps and normalization of (15). |
| [Finding](#finding) | [C1022 v14 · components](../../claims/Yin_C_G1022_v14.md#components) | I checked the cut and sheet argument extended to arbitrary critical values. |
| [Finding](#finding) | [C1022 v14 · flux](../../claims/Yin_C_G1022_v14.md#flux) | I checked the annular change of variables and the flux of partial circles in (20)–(22). |
| [Finding](#finding) | [C1022 v8 · statement](../../claims/Yin_C_G1022_v8.md#statement) | I checked the fields, relative degrees and normalization of (2) and (4). |
| [Finding](#finding) | [C1022 v8 · units](../../claims/Yin_C_G1022_v8.md#units) | I checked the unit differences, orders, embedding counts and complete lift. |
| [Finding](#finding) | [C1022 v8 · fibers](../../claims/Yin_C_G1022_v8.md#fibers) | I checked the block index, monic divisibilities and Taylor identity (6). |
| [Finding](#finding) | [C1022 v8 · local](../../claims/Yin_C_G1022_v8.md#local) | I checked the valuation convention and the local power basis. |
| [Finding](#finding) | [C1022 v8 · descent](../../claims/Yin_C_G1022_v8.md#descent) | I checked the derivative divisibility through the extension used for torsion. |
| [Finding](#finding) | [C1022 v8 · torsion](../../claims/Yin_C_G1022_v8.md#torsion) | I checked the two ramified cases and the consequences for zero measure and odd powers. |
| [Finding](#finding) | [C1022 v8 · small](../../claims/Yin_C_G1022_v8.md#small) | I checked uniformity of (16) and the second field inequality of (4). |
| [Finding](#finding) | [C1022 v8 · example](../../claims/Yin_C_G1022_v8.md#example) | I checked the point and value polynomials and the ordered block products. |
| [Finding](#finding) | [C1022 v7 · branches](../../claims/Yin_C_G1022_v7.md#branches) | I checked (4) at infinity, radial lifting, injectivity and exhaustion of each exterior fiber. |
| [Finding](#finding) | [C1022 v7 · quartic](../../claims/Yin_C_G1022_v7.md#quartic) | I checked the critical values of the original quartic. |
| [Finding](#finding) | [C1022 v7 · centers](../../claims/Yin_C_G1022_v7.md#centers) | I checked substitution (8) at zero and the added sign. |
| [Finding](#finding) | [C992 v31 · graph](../../claims/Yin_C_G0992_v31.md#graph) | I checked (13) for arbitrary simple graphs, including the singleton case and unbounded vertex degrees. |
| [Finding](#finding) | [C1022 v3 · statement](../../claims/Yin_C_G1022_v3.md#statement) | I checked the primitive critical polynomial and lift convention. |
| [Finding](#finding) | [C1022 v3 · elimination](../../claims/Yin_C_G1022_v3.md#elimination) | I checked the content and leading coefficient formula for the indicated lift. |
| [Finding](#finding) | [C1022 v3 · exception](../../claims/Yin_C_G1022_v3.md#exception) | I checked all lifted factors, including shared sign roots. |
| [Finding](#finding) | [C1022 v5 · exception](../../claims/Yin_C_G1022_v5.md#exception) | I checked that the two unit hypotheses imply leading coefficient one. |
| [Finding](#finding) | [C426 v1 · critical-factor-and-value-account](../../claims/Yin_C_G0426_v1.md#critical-factor-and-value-account) | I compared the embedding multiplicities in (14) with the direct count in v8. |
| [Finding](#finding) | [C904 v296 · cross](../../claims/Yin_C_G0904_v296.md#cross) | I verified the current invariant partition identity (4) and its squared index. |
| [Finding](#finding) | [C901 v618 · basis](../../claims/Yin_C_G0901_v618.md#basis) | I checked the integral powers, trace pairing and derivative congruence. |
| [Finding](#finding) | [C901 v618 · derivative](../../claims/Yin_C_G0901_v618.md#derivative) | I checked the shifted prime power polynomials for the orders used here. |
| [Finding](#finding) | [C917 v234 · graph](../../claims/Yin_C_G0917_v234.md#graph) | I checked the triangular transformation on the original rows of order zero. |
| [Finding](#finding) | [C917 v80 · divided-differences](../../claims/Yin_C_G0917_v80.md#divided-differences) | I checked the recursion and the geometric series for monomials. |
| [Finding](#finding) | [C933 v233 · statement](../../claims/Yin_C_G0933_v233.md#statement) | I checked (1) for the minimal polynomial of each contributing value. |
| [Finding](#finding) | [C933 v233 · powers](../../claims/Yin_C_G0933_v233.md#powers) | I checked the Gram upper bound in (7) at the sampled lengths. |
| [Finding](#finding) | [C933 v233 · weights](../../claims/Yin_C_G0933_v233.md#weights) | I checked the threshold, length parameters and uniform errors in (8). |
| [Finding](#finding) | [C933 v233 · induction](../../claims/Yin_C_G0933_v233.md#induction) | I checked the prime interval and the case where every prime there preserves degree. |
| [Finding](#finding) | [C933 v197 · statement](../../claims/Yin_C_G0933_v197.md#statement) | I checked the definitions of the remainder matrices and their logarithms. |
| [Finding](#finding) | [C933 v197 · powers](../../claims/Yin_C_G0933_v197.md#powers) | I checked the column inclusion and nonzero integral basis determinant. |
| [Finding](#finding) | [C933 v197 · arithmetic](../../claims/Yin_C_G0933_v197.md#arithmetic) | I checked the stacked determinants and prime weights in (4). |
| [Finding](#finding) | [C933 v197 · lengths](../../claims/Yin_C_G0933_v197.md#lengths) | I checked (5) with the square of the repetition parameter. |
| [Finding](#finding) | [C933 v197 · fibers](../../claims/Yin_C_G0933_v197.md#fibers) | I checked the evaluated Gram determinant used in v233 (7). |
| [Finding](#finding) | [C933 v178 · inputs](../../claims/Yin_C_G0933_v178.md#inputs) | I checked the shift identity for monic polynomials. |
| [Finding](#finding) | [C933 v178 · powers](../../claims/Yin_C_G0933_v178.md#powers) | I checked the successive product basis with a repeated first modulus. |
| [Finding](#finding) | [C933 v178 · sample](../../claims/Yin_C_G0933_v178.md#sample) | I checked the Fourier minors, sampling probabilities and span bound in (6)–(8). |
| [Finding](#finding) | [C911 v1 · digits](../../claims/Yin_C_G0911_v1.md#digits) | I checked (3) at exponent one for the full list of powered roots. |
| [Finding](#finding) | [C904 v244 · digits](../../claims/Yin_C_G0904_v244.md#digits) | I checked reduction of the elementary symmetric functions under powering. |
| [Finding](#finding) | [C933 v66 · gram](../../claims/Yin_C_G0933_v66.md#gram) | I checked the kernel bases and the determinant identity for shifts. |
| [Finding](#finding) | [Den09 U001 · mahler-measure](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the natural logarithm and Haar probability in arXiv v1, §1. |
| [Finding](#finding) | [Den09 U001 · root-formula-scope](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction of the root sum with the leading coefficient. |
| [Finding](#finding) | [Hay59 U001 · hay59-u001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked Part I, (1.2) with the centered and boundary cases for circle means. |
| [Finding](#finding) | [JT26 U001 · polynomial-conventions](../literature/JT26/Yin_U001.md#polynomial-conventions) | I checked the monic product convention with repetitions in arXiv v1, §2. |
| [Finding](#finding) | [Smy08 U003 · smy08-discriminant-separation](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | I checked the squared differences in the polynomial discriminant in arXiv v2, §9. |
| [Finding](#finding) | [Sut18 · discriminant](../literature/Sut18/readme.md#discriminant) | I checked the first inequality of Corollary 14.20 with the number of complex pairs. |
| [Finding](#finding) | [EP17 · edition](../literature/EP17/readme.md#edition) | I checked the simple graph and row ordering from arXiv v1, Theorem 3 and (3). |
| [Finding](#finding) | [Hay59 · edition](../literature/Hay59/readme.md#edition) | I checked the edition and the normalized inequalities recorded in v14 for Part III, §3.1, Theorems 1–3. |
| [Finding](#finding) | [Hay59 · area](../literature/Hay59/readme.md#area) | I checked the squared derivative and the coefficient weights in the area argument. |
| [Finding](#finding) | [Pri11 U002 · pri11-u002](../literature/Pri11/Yin_U002.md#pri11-u002) | I checked the scope of the regularization method in arXiv v1, (4.17)–(4.18). |
| [Finding](#finding) | [Sha23 U001 · rouche-disk](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the strict boundary inequality for the simple germ in v7 using Corollary 7.44. |
| [Finding](#finding) | [Hun74 · primitive-products](../literature/Hun74/readme.md#primitive-products) | I checked the primitive product lemma III.6.11 for the monic factors. |
| [Finding](#finding) | [Smy08 U001 · smy08-height-normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the zero measure characterization with repetitions on page 322. |
| [Finding](#finding) | [The26b U001 · the26b-u001](../literature/The26b/Yin_U001.md#the26b-u001) | I checked the finite separable degree formula and valuation convention of Tag 09E8. |
| [Finding](#finding) | [ND26 U002 · nd26-u002-base-change](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the recorded Hensel and local degree inputs for the unramified subfield. |
| [Finding](#finding) | [Con26g U001 · con26g-u001](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked the trace and discriminant convention in v8 for the full ring of integers. |
| [Finding](#finding) | [Ked07 U001 · siegel-walfisz](../literature/Ked07/Yin_U001.md#siegel-walfisz) | I checked Theorem 4 at modulus one for the asymptotic prime count. |
