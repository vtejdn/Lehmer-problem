---
author: Yin
---

# Independent review of the Hermitian spectral gap from diagonal moments and squared moduli

## Finding

At 2027-01-01T21:04 UTC I found **no mathematical gap** in the full statement and argument of [C1039 v2](../../claims/Yin_C_G1039_v2.md#statement) at SHA-256 `CFCF02A2F99A2132E9ACC3D284A2603DE77CB84550361F3959CFBBF01E7A9E45`.
The spectral gap is absolute for the connected matrices of order at least three satisfying the embedding hypothesis and (1).
The implication from (4), the examples and the complete coefficient norm conclusion hold at the stated scopes.
This intermediate review makes no Claim or Task decision.

Sheng Yin is the human record author.
I worked as a delegated Codex reviewer in a fresh isolated context with no part in proof development or repair.
I received the fixed working candidate, digest, scope, questions, Task objective and startup facts.
I formed my initial findings from the candidate and the relevant mathematical bodies of its fixed inputs with assessment histories and selectors withheld.
Those bodies contain references to earlier checks.
I consulted the applicable input decisions, review findings, source evidence and the cited Task passages only after forming my findings.
I used no development dialogue, author defense or later proof version.

### Integrality, complementary minors and the example

On the generators of $L$, conjugation exchanges the two indices at every embedding.
This proves commutation on $L$ and transports the squared moduli in (1) to actual squared moduli.
A finite extension repeats each embedding by its relative degree, so all averages below count both embeddings of a complex pair.
Realification preserves the norm and projections because a real eigenspace is stable under multiplication by $i$ and real orthogonality to that space implies complex orthogonality.

The traces $t_r$ are integral by the diagonal hypothesis.
The filter $p_\lambda$ over the distinct roots kills every other eigenvalue and gives the multiplier $m_\lambda p_\lambda(\lambda)\ne0$ in characteristic zero.
At a fixed finite place the bound by $\max_h |c_h|_v$ holds for every $r$.
Even a multiplier of small positive absolute value there cannot offset exponential growth of $|\lambda|_v^r$.
This covers repeated roots, and zero already satisfies the bound.
With $|p|_v=p^{-1}$ the finite contributions to the absolute height vanish, so the positive leading coefficient of the primitive minimal polynomial is one.
Symmetric functions give integral characteristic coefficients and every conjugate root lies in the spectral interval by extension of embeddings.

For (4), both $D_0$ and the complementary determinant $D_{ij}$ are monic and invertible in $L(X)$.
Elimination gives determinant $D_0/D_{ij}$ for the two by two Schur complement and hence $D_{ij}/D_0$ for the inverse principal block.
Equating this with $(D_iD_j-N_{ij}N_{ji})/D_0^2$ verifies the sign and power in (6) even at order three.
The calculation takes place before specialization and permits common roots of the polynomials.
At each finite place, dividing both nonzero numerators by maximal coefficients gives two nonzero reductions whose product survives in a polynomial ring over a field.
Thus every mixed coefficient product has absolute value at most one at that same place, even if conjugation permutes places.
A zero numerator gives the conclusion directly.
The series inverse of $X^{-n}D_0$ has integral coefficients by recursion.
Consequently (5) follows term by term for independent $r,s$, including order zero, with the diagonal case supplied by $N_{ii}=D_i$.
Hermitian symmetry for integer polynomials now gives (1), including the redundant last line.

In the eight-vertex example the two rows containing $q$ have mutual inner product $2-2|q|^2=0$.
All the other off-diagonal products cancel in opposite pairs, so $HH^*=H^*H=4I$.
The trace gives four copies of each sign and the resolvent gives $N_{ij}=a_{ij}(X^2-4)^3$ off the diagonal.
Equation (6) gives the displayed deletion polynomials for both same-part and opposite-part pairs, also for $q=1$.
The four-vertex determinant has positive sign and equals $2-2\Re q=4/5$.
The partial sum has square modulus $2+2\Re q=16/5$ although the full sum vanishes.
This rules out inferring integrality of arbitrary partial sums from (5).

### Rows and spectral weights over embeddings

Failure of a uniform gap produces a sequence $2<\rho\to2$ with all subsequent extractions retaining strict expansion.
The Laurent identity for $Q_k$ gives composition, $B_k^2=B_{2k}+2I$ and strict expansion in modulus on both exterior rays.
For each fixed $k$ the uniform bound $2+o(1)$ follows by continuity.
In particular (1) supplies the squared moduli of all off-diagonal entries of $B_k^2$ needed for (8).

For (7), if $|\sigma t|\le 2+\epsilon$ with $\epsilon\to0^+$, the lifts are units with $\big|\log|\sigma z|\big|\le\operatorname{arcosh}(1+\epsilon/2)$.
Their first and second positive and negative powers have growing degree and vanishing height.
C904 v271 (3) over $\mathbb Q$ makes each phase mean tend to zero.
The moduli approach one uniformly, so expanding $t^2=z^2+2+z^{-2}$ gives the second moment two.

Every nonzero integral squared modulus contributes at least one in mean, giving at most four entries per row.
For growing degree of $x$, (7) applies to $x-2$.
If $s=4-x-y\ne0$, both $\sigma y$ and $|\sigma s|$ have mean at least one and their sum has mean at most $4-\mathbb E\sigma x+2\epsilon$.
The means tend to one.
The second derivative of $v-1-\log v$ on $(0,5]$ is at least $1/25$, so the nonnegative logarithmic means force convergence to one in mean square.
The sign correction costs at most $2\epsilon$, contradicting (7).
With $x+y=4$ the remaining entries vanish by their norms.
Nonnegativity of the two-coordinate principal minors of $(4+\epsilon)I-B_k^2$ bounds the other squared moduli in $B_k^2 e_i$ by $(4+\epsilon)\epsilon$, proving (8).

For $A$, a failure anywhere among rows containing $x$ or $4-x$ and another entry would itself supply an offending sequence.
This gives simultaneous propagation by connectedness without an iteration limit depending on the order.
If every row has two entries then $A^2=4I$.
A one-entry row must be a leaf, whose neighbor has a second neighbor since $n\ge3$.
Equation (8) at the middle vertex forces the other endpoint column to be supported only there.
The resulting three-vertex path has polynomial $X(X^2-4)$.
Both alternatives exclude expansion, giving the finite lists of squared moduli and diagonals by bounded conjugates and degree.

The cyclic dimension is a rank over the entry field and counts the distinct supported eigenvalues by polynomial interpolation.
A diagonal entry $b$ of growing degree has a square of growing degree.
A second row entry gives (8), incompatible with visibility and also bounding the cyclic dimension by $2k$.
A scalar row gives (9) and dimension at most $k$.
This proves fixed-order finiteness at coordinates of growing cyclic dimension independently of visibility.

Under (9) the full projection $P$ at $\sigma b$ contains $(\sigma A)e_i$ in its range.
Cauchy–Schwarz gives (11) at every embedding with positive numerator since the neighbor entry is nonzero.
Averaging $|\sigma a_{ji}|^2$ and using $\|(\sigma A)e_i\|\le\rho$ gives the lower bound $\rho^{-2}$ for the mean projection weight.
The factor $1/2$ in $K_N$ gives exactly half the sum of the two Fejér kernels at the sum and difference angles.
Their diagonal lower bound for $K_N$ is $N/2$.
Uniform continuity on the enlarged square costs $o(1)$ after spectral summation because the weights of $e_j$ sum to one.
Thus (12) has lower limit at least $12/8$ even when several eigenvalues map to the same $b$.

If the eleven $c_m$ have bounded degrees, integrality and bounded conjugates put them in a single fixed field $F$.
For $a=z^{\pm m}$ the extension $F(z)/F(a)$ has degree at most $m$, so the relative degree $d$ in the proof tends to infinity.
The unit $a$ has height tending to zero.
In C904 v271 (3) each base embedding carries weight $1/[F:\mathbb Q]$ and each of the $d$ images above it weight $1/d$ conditionally.
For these units the differences of distinct conjugates have nonzero integer norm, giving the ordered-pair lower bound after subtracting the two height terms.
The reflected logarithm series at $1-1/d$ costs at most $2h(a)+(2\log d+1)/d$ for $d\ge2$ and restoring phases costs at most $4h(a)$.
This verifies the vanishing mean square used here without a transitivity assumption on pairs.
Replacing phases by images is uniformly valid, and $\sigma c_m$ is constant over each base embedding.
Cauchy–Schwarz gives the claimed vanishing correlation for both signs, forcing the kernel mean to tend to one.
Thus some fixed $m$ gives growing degree on a subsequence.
Applying (8) there and projecting onto $Pe_j\ne0$ would force $Q_m(b)^2=4$, a fixed degree constraint.
This proves (10) and permits any fixed finite sequence of successive extractions.

### Shortest paths, chordless cycles and the two exact cancellations

On an induced arc, diagonal phases make the edge entries positive separately at each embedding.
The alternating tent cancels the diagonal, and $2\sum f_j f_{j+1}=2\|f\|^2-2/R$ gives (13).
The mean modulus of each edge is at least one by the nonnegative mean logarithm of its squared modulus.
The finite set of squared moduli gives a finite set of means of their positive square roots.
Since $\eta R\to0$, a centered mean must eventually equal one, forcing unit modulus at every embedding.
On a smaller growing arc the norm tests cancel the mixed terms and the two-step difference costs at most $8/R$.
The resulting uniform bound on the central diagonal square tends to zero.
Any failure arbitrarily far inside paths would select a sequence with distances to both ends tending to infinity.
This proves the fixed margins, allowing enlargement by any fixed number of positions.
On cycles the center is arbitrary.

The unit edges allow algebraic phase choices valid at every embedding.
For a path the shift identities hold on the tested supports with the two-step margin, and for a cycle they hold globally with the remaining phase on the cut.
Testing the full matrix on $(x,0)$ gives (14).
A row meeting a shortest path meets positions at distance at most two from one another by the two-edge shortcut.
On a cycle at most four positions leave a growing empty gap in which to place the cut, also for odd length.
After the stated extractions the bounded intervals and increasing separations allow $T\to\infty$ with $\eta T\to0$ and all the required clearances.

The plateau test on one parity has two ramps of $T$ differences of size $1/T$.
It proves (15) uniformly, excluding singleton groups by the integer norm.
Each one-sided test has one further unit jump.
The tests for different parities have differences on opposite parities, the separated intervals have disjoint tapers, and the two inward jumps in one group are distinct for endpoint distance at least four.
Hence the tests are mutually orthogonal and their difference images are mutually orthogonal.
Taking the supremum over complex coefficients of norm one bounds the sum of tested squares by $1+1/T+\eta(T+1)$.
Averaging permits only one tested entry, so the sole group consists of two positions at distance two.
Testing each endpoint separately and using the finite list forces both moduli to be one.
The first endpoint test in the full inequality excludes a second outside row at that pair.

For this pair the only internal common neighbor is the center.
The full entry of $A^2$ is thus $\overline{b_{i-1}}(b_{i-1}+b_{i+1})$ in local unit coordinates.
Its integral squared modulus vanishes by (15), giving the exact opposite signs.
The relation $e_i^*DW=W_{ii}e_i^*W^*DW$ transports the row normalization across a change of cut.
Distinct outside phases can therefore be fixed simultaneously, with no arithmetic assumption on individual phases.

In the normalized region each column used in $Bx$ and $BCx$ agrees with the corresponding column of $JD$.
The right ramp gives $Dx=e_i+r$ with $r_i=0$ and $\|r\|^2=1/T$.
The entry one in $Bx$ bounds $y^*My$ by $1/T+\eta(T+1)$.
The inequality $M^2\le(4+\eta)M$ and the lower block $(JC+EJ)Dx$ give (16) with error from $r$ at most $2\rho/\sqrt T$.
For rows other than the two possible adjacent attachments, the small quantity is an entry of $E$ with integral squared modulus.
It vanishes, including at the diagonal.
At $u_{i+1}$ the full entry $(A^2)_{u_{i+1},i-1}$ has contribution $-1$ from $BC$ and $-E_{u_{i+1},u_i}$ from $EB$.
The only other possible row $u_{i-2}$ gives zero by the preceding nonadjacent conclusion applied there.
This second integral square forces the edge to equal $-1$ locally, hence $-C_{i+1,i}$ across a cut.
Neither cancellation uses integrality of a truncated path sum.

On a long chordless cycle connectedness now excludes unattached vertices and $JJ^*=I$ on the outside space, including the empty case.
Compression by $\operatorname{diag}(I,J^*)$ gives the asserted matrix since $B=JD$ and $E=-JCJ^*$.
Commutation cancels the mixed blocks of the square and $D^*D=DD^*=4I-C^2$ gives both diagonal blocks.
This excludes growing chordless cycles.
On a path the two-by-two interaction has rows $(1,-1)$ and $(1,-1)$ when both layers are doubled, with singleton cases obtained by restriction.
There are no other incident edges in the interior.
The outgoing plus and incoming minus directions are orthogonal at a double layer.
Adjacent doubles give weight two, and separated doubles give the two terminal weights $\sqrt2$.
Using $2\sqrt2|a||b|\le2|a|^2+|b|^2$ with $a$ at a terminal vertex bounds the quadratic form by twice the squared norm, also with one terminal or a single intervening vertex.

### Visibility and the diameter argument

Monicity makes the passage between fixed power moments and $1,Q_1,\ldots,Q_h$ integral in both directions.
At bounded order, propagation over a fixed spanning tree makes the least eigenvalue degree tend to infinity because every eigenspace meets some coordinate and $\mathbb Q(Q_{k_j}(\lambda))\subseteq\mathbb Q(\lambda)$.
The averaged trace of the square is then $2n+o(1)$ by (7), so the connected graph has $n-1$ or $n$ edges.
In a tree every principal determinant uses only integral diagonals and squared edge moduli.
For a unique cycle of length $a$, either orientation in the coefficient of $X^{n-a}$ has sign $(-1)^{a-1}(-1)^a=-1$ and exhausts the chosen vertices.
Integrality of $\chi_A$ therefore gives integral $u+\bar u$.
Pairing the orientations with identical remaining terms works in every principal determinant.
Only here does the proof invoke the gap of C1039 v1, with all its hypotheses verified and no dependence of that earlier argument on v2.

At growing order the degree bound gives an arbitrarily long shortest path from the specified visible vertex.
Choose $j$ beyond the fixed margin before propagating to it.
After this finite extraction $k_j$ is fixed, so the whole interval through $j+k_j$ is eventually usable.
The two incident path vertices pin the distance of $u_t$ from $v_0$ to $t$.
A shortest walk from $v_j$ to $v_{j+h}$ must increase that distance at every step.
Singleton intermediate layers would give the triangular array with leading coefficients one even for doubled endpoint layers, contradicting $d_{v_j}\le k_j$.
For $k_j=1$ the contradiction is immediate.
Otherwise choosing the first forced double layer and repeating from it gives two successive doubles at fixed positions on a subsequence.
The projection of $e_{v_r}$ onto their invariant interval is $f_r^+/\sqrt2$.
Some spectral component is nonzero, forcing the growing-degree scalar to come from a fixed finite spectrum and a fixed polynomial.
This proves finiteness for each fixed moment over visible coordinates.

For bounded cyclic dimension the distinct poles supported by the coordinate give numerator and denominator degrees bounded by that dimension in $X^{-1}$.
For degrees at most $b$ the difference numerator after cross multiplication has degree at most $2b$.
Agreement through order $2b$ forces equality, since presentations can be taken regular with nonvanishing denominators at zero.
This yields finitely many diagonal resolvents and one coefficient field.

On the diameter path an outside connection after removal of the middle layers would give an induced cycle by taking a shortest connection with free endpoints.
Its internal vertices avoid both boundary layers and have no edges into the removed layers.
The joining path has no chord by (17), and only its first and last edges meet the chosen endpoints.
The length grows at least as $b-a+1$, which is impossible.
Every remaining component touches one boundary by connectedness.
A shortest path from the left to $v_D$ must meet $W_a$, whose vertices are within two of $v_a$.
The diameter leaves at most $M+2$ steps before that meeting, with the reverse estimate at the other end.
Bounded graph degree bounds both end sizes.

Splitting only the strictly internal double layers leaves the original end coordinates intact up to phases.
With no split there is one block joining the ends, and with one split the two terminal coordinates are orthogonal.
All blocks strictly between splits have norm at most two.
An expanding vector in a remaining block cannot vanish at all its original ends because the remaining compression is an ordinary path with at most one terminal weight $\sqrt2$, or an isolated terminal or empty space.
A visible original coordinate therefore exists, and a bounded block gives the preceding cyclic dimension bound.

### Recovery of all moments and the arithmetic conclusion

In a growing block only the end columns couple to the unit path.
Successive elimination gives $r_1=1/(X-h_V)$ at $x_d$, then $d-2$ further reciprocals up to $x_2$, verifying (18) even at $d=2$.
A split terminal has $h_V=2/X$.
Under $X=z+z^{-1}$ the exact error multiplier $z/(X-r)$ has order two for $r=O(z)$.
Thus $r_{d-1}-z$ has order at least $2d-3$ and taking the final reciprocal gains two more orders.
This is equality of finite coefficient lists for sufficiently large $d$, requiring no convergence of end entries.

The unique shortest walks from $x_1$ to the path coordinates give cyclic dimension at least $d$ in the block and hence in the original matrix.
Consequently the fixed-order finiteness at growing dimension applies even to invisible path coordinates.
Each coefficient after substitution uses only finitely many of the original moments because $1/X=z/(1+z^2)$.
Writing $D(z)=\det((1+z^2)I-zU)$ gives $H_U$ numerator $zD(z)$ and denominator $D(z)-z^2 g_U^*\operatorname{adj}((1+z^2)I-zU)g_U$.
The denominator has constant term one and both degrees are bounded by $2s+1$ for $s$ vertices in $U$.
The finite coefficient test therefore yields finitely many $H_U$.
The leading Laurent term of a nonzero polynomial under substitution proves injectivity, so $h_U$ is recovered over $X$.
Reversing the path gives $h_V$ and (18) puts $G_{x_1}$ in a fixed rational function field for varying $d$.

For a visible original coordinate $i$ in $U$, eliminating $U$ with right side $e_i$ gives the scalar right side $g_U^*R_Ue_i$ at $x_1$.
Back substitution yields (20) with the two factors in $q_i$ evaluated at the same formal variable.
The bounds $2s,4s,2s+1$ give $8s+1$ for both degrees of $P_i$.
The coefficient agreement persists on multiplying by $q_i=O(X^{-2})$.
Visibility supplies finitely many initial coefficient lists at each fixed order for $G_i$, hence finitely many $P_i$ by one uniform degree bound.
In the rational function field the involution $z\mapsto1/z$ fixes $X$, while the two denominators of $H_U$ differ by $z^{-1}-z\ne0$.
This verifies (21) without evaluating a truncated series at infinity or dividing by a projection weight.
It allows $q_i=0$.
An eigenvector supported off the path with nonzero coordinate $i$ restricts to an eigenvector of $U$, giving positive residue in $p_i$ even if other vectors at that eigenvalue meet the path.
The finite possibilities for $P_i,H_U$ now give finite sets of $p_i,q_i$ by injectivity.
Their algebraic coefficients and (20) put all orders of the chosen diagonal moments simultaneously in one number field $F$ on the subsequence.

The original moments remain integral under (1).
Choosing one extension to $FL$ per embedding of $F$, retaining the expanding one, gives the integer field trace for every order and squared length $B=[F:\mathbb Q]$ at order zero.
Coincident eigenvalues in different summands add squared weights, so the chosen projection survives.
For C917 v221 (2) the even trace polynomials double the exterior rates and give circle mass at most $2B$, counting both lifts when they coincide.
The positive exterior mass is at most $B$.
Write $g$ for twice the maximum visible value of $\operatorname{arcosh}(|\lambda|/2)$ over expanding eigenvalues.
In the small-rate range of C917 v221 (1) the curvature crossing and the spacing $g/16$ give the normalized bound $32\sqrt g$ for every twist, and convolution costs at most $e^{4\pi B}$.
The other two entries in the minimum also dominate $2^{-10}e^{-8\pi B}$.
Halving the rate gives $\operatorname{arcosh}(\rho/2)\ge 2^{-11}e^{-8\pi B}$ even if the visible eigenvalue has modulus below $\rho$.
A single fixed $F$ on the extracted subsequence contradicts convergence to two, proving existence of an absolute gap without an effective value from this extraction.

### Measure, examples and source limits

The coefficients of the product over embeddings of $K$ are algebraic integers fixed by the Galois group of a normal closure of $K$ over $\mathbb Q$.
They are therefore rational integers.
Extension in both directions to $KL$ recovers exactly the maximum $R(A)$, including incomparable fields.
Each root gives a monic reciprocal quadratic with constant term one.
For $|\lambda|\le2$ both roots are on the circle, including the double roots at the endpoints.
Otherwise the exterior log radius is $\operatorname{arcosh}(|\lambda|/2)$.
The total sums all multiplicities over all embeddings with leading term $\log|1|=0$ and no degree divisor.
This proves (3) and its converse zero criterion.

In the one-deletion comparison the reflection in v1 squares to the identity and all its entries are nonzero for $n\ge5$.
With $r=2+t$ totally positive, the square of the block matrix is $rI$ and the diagonal resolvent is $X/(X^2-r)$, giving the stated integral single cofactors.
The opposite-part minor $-4r/n^2$ for unequal within-part indices has all moduli below one.
The full cost is $n\operatorname{arcosh}(t/2)$ by circle doubling and the single exterior trace.
Choosing $n$ as in v1 makes this positive cost tend to zero under the stated hypothesis of shrinking traces.
The eight-vertex example already separates (4) from all-principal-minor integrality.
The gap here controls the whole norm with real trace roots.
No reduction of the unrestricted integer-polynomial question to this class with controlled total measure is supplied.

I found the source evidence adequate for these uses.
I matched the five cited Claim bodies through their final mathematical text to the pre-assessment digests in the reviews bound below and checked the selected interfaces.
I accept the stated separability, finite spectral, height and Jensen inputs at the recorded editions and passages.
The inverse transpose in CSS12 gives the same principal determinant, and the general determinant factor is proved locally.
DTU17 supplies the kernel convention.
Den09 supplies the Haar normalization and its local audit derives the root sum from Hay59 after removing any zero roots.
The centered formula and boundary argument suffice despite the display issue recorded for the electronic Theorem 1.
I used the cited local source inspections without a new inspection of the original publications or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope of the new argument](../../claims/Yin_C_G1039_v2.md#origin) | I checked which uses of principal submatrices survive the weaker data. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v2.md#statement) | I checked the quantifiers, (1) through (5), the zero criterion and the full and deleted polynomials. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1039_v2.md#arithmetic) | I checked embeddings, spectral projections, finite places and multiplicities. |
| [Finding](#finding) | [Complementary minors](../../claims/Yin_C_G1039_v2.md#deletions) | I checked (6), the norm product and all mixed Laurent coefficients. |
| [Finding](#finding) | [Eight vertices](../../claims/Yin_C_G1039_v2.md#example) | I checked both embeddings, all deletion types and both nonintegral quantities. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_G1039_v2.md#rows) | I checked (7), the mean square contradiction and saturation in (8). |
| [Finding](#finding) | [Finite entry lists](../../claims/Yin_C_G1039_v2.md#entries) | I checked simultaneous propagation, leaves and the order restriction. |
| [Finding](#finding) | [Scalar equations](../../claims/Yin_C_G1039_v2.md#propagation) | I checked cyclic rank, projections, conditional averaging and finite iteration in (9) through (12). |
| [Finding](#finding) | [Long arcs](../../claims/Yin_C_G1039_v2.md#arcs) | I checked both tent tests, fixed margins, phases and (13) through (14). |
| [Finding](#finding) | [Paired positions](../../claims/Yin_C_G1039_v2.md#pairs) | I checked the parity tests, disjoint differences, uniqueness and the first exact cancellation. |
| [Finding](#finding) | [Outside edges](../../claims/Yin_C_G1039_v2.md#outside) | I checked (16), the possible extra row and the sign of the second cancellation. |
| [Finding](#finding) | [Cycles and layers](../../claims/Yin_C_G1039_v2.md#layers) | I checked the compression, all interactions in (17) and the terminal bounds. |
| [Finding](#finding) | [Visible coordinates](../../claims/Yin_C_G1039_v2.md#visible) | I checked both order regimes, the cycle coefficient and the two forced double layers. |
| [Finding](#finding) | [Bounded cyclic dimension](../../claims/Yin_C_G1039_v2.md#rational) | I checked the degrees and the uniqueness threshold at infinity. |
| [Finding](#finding) | [Diameter path](../../claims/Yin_C_G1039_v2.md#ends) | I checked the induced cycle, bounded ends, all split cases and the visible coordinate. |
| [Finding](#finding) | [End resolvents](../../claims/Yin_C_G1039_v2.md#returns) | I checked elimination, exact series agreement, degree bounds and recovery in both directions. |
| [Finding](#finding) | [Vanishing on the path](../../claims/Yin_C_G1039_v2.md#projection) | I checked (20) and (21), poles, zero coupling and the common field. |
| [Finding](#finding) | [Field trace](../../claims/Yin_C_G1039_v2.md#trace) | I checked the chosen extensions, integer moments, surviving weight and uniform contradiction. |
| [Finding](#finding) | [Total measure](../../claims/Yin_C_G1039_v2.md#measure) | I checked the compositum, norm coefficients, exterior roots and the full cost. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1039_v2.md#scope) | I checked the conditional single-deletion example and the limits of the polynomial conclusion. |
| [Finding](#finding) | [C1039 v1 gap](../../claims/Yin_C_G1039_v1.md#statement) | The tree and unique-cycle cases in the bounded-order contradiction have every principal minor integral. |
| [Finding](#finding) | [C1039 v1 selection](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I verified the selection of the gap and its two reviews. |
| [Finding](#finding) | [C1039 v1 norm](../../claims/Yin_C_G1039_v1.md#norm) | I checked realification, field extensions and the quadratic cost. |
| [Finding](#finding) | [C1039 v1 means](../../claims/Yin_C_G1039_v1.md#means) | I checked the lift and both moments in (4). |
| [Finding](#finding) | [C1039 v1 rows](../../claims/Yin_C_G1039_v1.md#rows) | I checked which row hypotheses are used for the full polynomials. |
| [Finding](#finding) | [C1039 v1 arc](../../claims/Yin_C_G1039_v1.md#long) | I checked the two tent inequalities for the induced arc. |
| [Finding](#finding) | [C1039 v1 trace](../../claims/Yin_C_G1039_v1.md#field) | I checked the single extension per embedding for the chosen coordinate. |
| [Finding](#finding) | [C1039 v1 examples](../../claims/Yin_C_G1039_v1.md#deletions) | I checked the reflection, cofactors, failed minor and conditional cost. |
| [Finding](#finding) | [C917 v221 operator](../../claims/Yin_C_G0917_v221.md#operator) | I checked (2) for the visible projection and squared length equal to the field degree. |
| [Finding](#finding) | [C917 v221 weights](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the recurrence, both exterior signs and doubled circle lifts. |
| [Finding](#finding) | [C917 v221 curvature](../../claims/Yin_C_G0917_v221.md#curvature) | I checked the interval and the exponential estimate underlying (2). |
| [Finding](#finding) | [C917 v221 rates](../../claims/Yin_C_G0917_v221.md#statement) | I checked the three terms of the minimum for the spectral measures. |
| [Finding](#finding) | [C917 v221 selection](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | I verified the operator input and the selected review. |
| [Finding](#finding) | [C904 v271 phases](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) over the rationals and over the field of bounded neighbor moments. |
| [Finding](#finding) | [C904 v271 selection](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | I verified the relative phase estimate and its review scope. |
| [Finding](#finding) | [C904 v313 finite norms](../../claims/Yin_C_G0904_v313.md#places) | I checked reduction after scaling the two numerator polynomials separately. |
| [Finding](#finding) | [C904 v313 selection](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | I verified the local norm argument selected there. |
| [Finding](#finding) | [C928 v24 attribution](../../claims/Yin_C_G0928_v24.md#compounds) | I checked the complementary index convention for CSS12 (A.7). |
| [Finding](#finding) | [C928 v24 selection](../../claims/Yin_C_G0928_v24.md#decision-cost-of-common-recovery) | I verified the selection of the Jacobi attribution check. |
| [Finding](#finding) | [R1785](Yin_R_G1785_v1.md#finding) | I checked the recorded inverse transpose convention for CSS12 v2, Appendix A, page 96. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | The book passages on pages 37, 42 and 44–46 support separability, fixed fields and conjugacy. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked the finite real symmetric input in Sections 1 and 2, pages 1 and 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive leading coefficient and finite weights in v2, pages 322–327. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I checked the index shift and angular normalization in v3, Section 2.1, page 15. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability in v1, Section 1, pages 1–2. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction with the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the boundary convention in Part I, Section 1.2, pages 3–4. |
| [Finding](#finding) | [R3442](Yin_R_G3442_v1.md#finding) | I checked its C1039 v1 digest and coverage of the gap, moments and examples. |
| [Finding](#finding) | [R3443](Yin_R_G3443_v1.md#finding) | I checked its matching v1 input, trace argument and comparison scope. |
| [Finding](#finding) | [R1927](Yin_R_G1927_v1.md#finding) | I checked the C917 v221 binding and the visible operator constant. |
| [Finding](#finding) | [R2875](Yin_R_G2875_v1.md#finding) | I checked the binding of finite multiplicativity in C904 v313. |
| [Finding](#finding) | [R2177](Yin_R_G2177_v1.md#finding) | I checked the C904 v271 binding, embedding weights and phase costs. |
| [Finding](#finding) | [G0001 context](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I compared the scope with the unchanged individual objective. |
| [Finding](#finding) | [G0002 context](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the total measure convention and the distinction from the full polynomial question. |
