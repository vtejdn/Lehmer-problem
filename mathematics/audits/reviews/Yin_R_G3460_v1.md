---
author: Yin
---

# Independent proof review of the Hermitian spectral gap in C1039 v2

## Finding

At 2027-01-01T21:09 UTC I found no mathematical gap in the [statement](../../claims/Yin_C_G1039_v2.md#statement) or the full argument of C1039 v2.
For the stated algebraic matrices, under (1), connectedness, order at least three and Hermitian symmetry at every embedding, the characteristic coefficients are algebraic integers and the absolute gap (2) follows.
The complete norm has the asserted integrality, reciprocity, gap (3) and zero criterion for every allowed coefficient field.
Condition (4) gives both (5) and (1).
The eight-vertex example and the conditional comparison with single deletions have the stated scope.

Sheng Yin is the human author of this record.
I worked as a delegated Codex reviewer in a fresh isolated context with no role in proof development or repair.
I reviewed the entire working file `mathematics/claims/Yin_C_G1039_v2.md` at SHA-256 `CFCF02A2F99A2132E9ACC3D284A2603DE77CB84550361F3959CFBBF01E7A9E45`.
I received its identity, digest, the review questions, the objective and the main agent's startup facts.
I formed my initial findings from this candidate and the mathematical passages of its inputs with assessment histories and selectors withheld.
I then checked the relevant decisions, earlier findings, source evidence and the scope of the common contract.
I received no development dialogue or author defense.
This intermediate review makes no Claim or Task decision.

### Arithmetic and the deletion hypothesis

Conjugation exchanges the two entries of each transposed pair in the generating field, and every embedding preserves that relation.
This transports all squared moduli, including after any of the algebraic changes of phase of modulus one at every embedding.
Successive separable adjunctions give equal extension counts, so the means can be computed in a common splitting field.
The underlying real symmetric operator has the same norm and projections because each eigenspace and its real orthogonal complement are stable under multiplication by $i$.

For each distinct eigenvalue $\lambda$, combining shifted power sums with the coefficients of $p_\lambda$ leaves exactly $m_\lambda p_\lambda(\lambda)\lambda^r$.
The bound $\max_h |c_h|_v$ holds at each finite place for every shift because the traces are integral.
The factor $m_\lambda p_\lambda(\lambda)$ has fixed positive absolute value there, even at a prime dividing the multiplicity.
Consequently $|\lambda|_v\le 1$, also trivially for zero.
The finite height contributions then force leading coefficient one for the primitive minimal polynomial.
This proves integrality of all eigenvalues and hence of the characteristic coefficients.
Extension of embeddings puts every conjugate eigenvalue in the claimed real interval.

Over $L(X)$ the complementary block has monic determinant $D_{ij}$, and the determinant of the inverse principal pair is $D_{ij}/D_0$.
Multiplication by $D_0^2$ gives $D_iD_j-N_{ij}N_{ji}=D_0D_{ij}$ with the indicated sign.
At each finite place the two nonzero numerators normalized by respective maximal coefficients have nonzero product on reduction.
Thus the bound on their product controls every mixed coefficient product at the same place, even when conjugation moves that place.
A zero numerator gives zero products directly.
The series inverse of $X^{-n}D_0$ starts with one and has integral coefficients by recursion.
Multiplying two expansions therefore gives (5) for independently chosen powers, and $N_{ii}=D_i$ gives the diagonal moments, including order zero.
Hermitian symmetry gives the polynomial squared moduli by expansion, including the redundant last test of (1).

In the example $HH^*=4I$ at either embedding, so trace zero forces four copies of each sign of two.
The inverse principal pair has determinant $(X^2-|a_{ij}|^2)/(X^2-4)^2$, covering both same-part and opposite-part pairs.
All deletion data persist at $q=1$.
For the given $q$ the four-vertex determinant is $2-2\Re q=4/5$, while the two selected walks give $2+2\Re q=16/5$ in squared modulus and the full sum vanishes.
This checks the need to identify every contributing walk before applying integrality.

### Row estimates and propagation

In C904 v271 (3) the finite valuation bound for each nonzero difference yields the lower bound $-2h(a)$ for the mean normalized log distance.
Summing over all ordered pairs before averaging over base embeddings requires no transitivity on pairs.
Reflection into the disk bounds the normalized distance by $|1-w_i\overline{w_j}|$.
At $t=1-1/d$ for relative degree $d\ge2$, the absolutely convergent logarithm series bounds the squared reflected mean on average by $(2\log d+1)/d+2h(a)$, including the diagonal cost.
Returning to phases costs at most $2(h(a)+h(a^{-1}))$, and $d=1$ satisfies the bound directly.
For the real algebraic integers $t$ in C1039 v1 (4), the quadratic equation $z+z^{-1}=t$ gives units whose conjugate moduli tend uniformly to one.
The powers with exponents $\pm1,\pm2$ have heights tending to zero and growing degrees, giving both moments in (7) of v2.

For each fixed $k$, the recurrence gives $Q_m(Q_k)=Q_{mk}$ and $B_k^2=Q_{2k}(A)+2I$.
The norm is at most $2+o(1)$ uniformly, and $|Q_k(\lambda)|>2$ for real $|\lambda|>2$.
Each nonzero squared modulus contributes at least one to the mean squared row norm, bounding the count by four.
For growing degree of $x$ and nonzero $y$, a nonzero $s=4-x-y$ forces the means of $y$ and $|s|$ to tend to one.
The second derivative bound on $(0,5]$ gives the factor 50 in the mean square estimate, and $|s|-s\le2\epsilon$ at every embedding.
This would send the second moment of $x-2$ to zero in conflict with (7).
With $x+y=4$ the remaining entries vanish by their norms.
Nonnegativity of the two-coordinate principal minors of $(4+\epsilon)I-B_k^2$ bounds the off-diagonal squared moduli of $B_k^2$ by $(4+\epsilon)\epsilon$.
Their integrality forces (8) simultaneously, independent of matrix order.

For $k=1$ a failing row containing $x$ or $4-x$ would itself furnish a sequence with growing degree.
Thus connectedness transmits the pair of possible squared moduli throughout each sufficiently late graph.
Two entries everywhere give $A^2=4I$.
At a leaf the neighbor has a second neighbor by the order hypothesis and hence zero diagonal.
The equation at that neighbor forces the other endpoint to be a leaf too, leaving the three-vertex path with polynomial $X(X^2-4)$.
This proves bounded degree and then finiteness by the bounds on conjugates.

Ranks of power columns are embedding invariant, and interpolation at the distinct eigenvalues recovers the nonzero projections separately.
Hence (8) bounds $d_i$ by $2k$ and excludes visibility, while (9) bounds it by $k$.
Since squaring loses at most a factor two in degree, this proves finiteness for every fixed diagonal moment along growing cyclic dimensions.
At a visible index a diagonal Chebyshev value of growing degree must give (9).

By commutation the range of the full projection $P$ at $\sigma b$ contains $(\sigma A)e_i$.
The adjacent entry gives $Pe_j\ne0$ at every embedding and mean squared projection at least $\rho^{-2}$.
Averaging the two Fejér kernels gives precisely the coefficient $1/2$ in $K_N$.
The diagonal lower bound $N/2$ and nonnegativity lose only a uniform $o(1)$ on the enlarged interval since $N,k$ are fixed and spectral weights sum to one.
For $N=12$ this gives $3/2-o(1)$ in (12).

Bounded degrees for all eleven diagonal values $c_m$ would put them in a single fixed field $F$ by integrality and bounded conjugates.
For $z+z^{-1}=b$ and $a=z^{\pm m}$, the relative degree is at least $[\mathbb Q(b):\mathbb Q]/(m[F:\mathbb Q])$ and the height tends to zero.
The relative phase estimate applies above $F$ with equal extension counts.
Replacing phases by actual images costs uniformly $o(1)$, so Cauchy–Schwarz against the bounded $v(c_m)$ makes every nonconstant mean vanish in the limit.
The resulting limit one contradicts (12).
For a fixed $m$ with degree growth on a subsequence, a second entry in that row would give (8) for $mk$.
Applying $P$ to that equality would force $Q_m(b)^2=4$, a fixed polynomial constraint.
This proves (10) for any selected neighbor, with only finitely many iterations needed at a time.

### Long paths and cycles

A failure outside every fixed end margin gives a subsequence of failures with both distances tending to infinity.
This justifies taking a growing support radius with $\eta R\to0$, then choosing a fixed margin for the exact conclusion and increasing it for finitely many adjacent tests.
The alternating tent cancels the diagonal and the difference energy $2/R$ gives (13).
The possible mean edge moduli form a finite set bounded below by one, so equality holds eventually and forces modulus one at every embedding.
After shrinking the usable arc, averaging the two squared image norms leaves diagonal energy at most $2\eta R+8/R$ by the two-step differences.
The centered diagonal therefore vanishes.
The shift identities hold globally on a cycle and on the path with the stated support margins.
Compression gives (14) with the full outside block.

An outside row meeting a shortest path spans at most two steps there.
On a cycle the largest empty gap grows since the support has at most four positions.
After cutting there and extracting fixed or divergent gaps, the two-sided taper on one parity has energy $2/T$ and squared norm at most $2T+O(1)$.
Thus each group sum is uniformly small and a singleton contradicts its nonzero integral squared modulus.
One-sided tests have energy $1+1/T$.
Their supports and their difference supports are separately disjoint across distant intervals, across parities and for opposite endpoints separated by at least four.
Taking the supremum over unit coefficient vectors gives the sum of tested squared moduli bounded by $1+1/T+\eta(T+1)$.
Averaging permits only one tested endpoint, forcing one group with exactly two sites at distance two.
Testing either end separately and using finiteness forces both moduli to be one.
The same test in (14) excludes a second outside row on this pair.

The central path vertex and that unique row now exhaust the two-step sum.
Its value $1+\overline{b_{i-1}}b_{i+1}$ is uniformly small by (15), so the integral squared modulus forces zero.
The resulting row agrees with the signed difference up to a phase.
Changing the cut conjugates $D$ and introduces just the central phase on this row, which can be assigned independently at the outside vertex.

For a selected center, the forward taper gives $Dx=e_i+r$ with $r_i=0$ and $\|r\|^2=1/T$.
The partial isometry $J$ retains the unit component, so $y^*My\le1/T+\eta(T+1)$.
The inequality $M^2\le(4+\eta)M$ and the lower block identity on the enlarged support give (16), with the residual bounded by $2\rho/\sqrt T$.
This controls every outside coordinate and forces all entries at nonadjacent selections, unattached vertices and the diagonal to vanish.
In particular the possible row at $i-2$ contributes zero to $(A^2)_{u_{i+1},i-1}$.
The remaining terms are $-1-E_{u_{i+1},u_i}$, whose squared modulus is integral and tends uniformly to zero.
Transport across the cut gives the asserted negative cycle entry.

On a long induced cycle connectedness now excludes unattached vertices.
The isometry with second component $J^*$ gives the claimed compression since $JJ^*=I$ on the outside space, including the empty case.
Commutation and $D^*D=DD^*=4I-C^2$ make the larger square $4I$ at every embedding.
This excludes unbounded induced cycle lengths.
On paths the four possible entries in (17) have signs $+,-,+,-$ in row order when both layers are doubled.
The orthogonal directions separate the two sides.
Adjacent doubled layers give a single edge of weight two.
For separated layers the terminal inequality charges two at the endpoint and one at its neighbor, so even one singleton between two terminals receives total coefficient at most two.
The same estimate applies with only one terminal.

### Visible moments and bounded ends

In bounded order a spanning tree requires only finitely many applications of (10).
Every eigenspace has a nonzero projection of some coordinate, so the eigenvalue degree is at least the minimum of the degrees of the resulting scalar values.
This minimum diverges, and (7) with multiplicity gives $\mathbb E\operatorname{tr}((\sigma A)^2)=2n+o(1)$.
Each edge contributes at least two on average, so the edge count is at most $n$.
In a tree the determinant terms use only diagonal entries and paired edges.
For a unique cycle of length $a$ the two orientations enter the coefficient of $X^{n-a}$ as $-u-\overline u$, since using the cycle exhausts the chosen vertices.
Thus $u+\overline u$ is integral and both orientations have equal residual factors in every principal determinant.
This verifies every hypothesis of C1039 v1 at this invocation.

I traced the bounded-order part of that earlier gap through its minimal principal matrix.
The module generated by one and the full cycle products is stable because two distinct full cycles admit removal of a shorter cycle, leaving room for at most one full cycle, and the integral sum handles squares.
This supplies the squared moduli used under compression there.
A saturated coordinate could be deleted while retaining an expanding eigenvalue, and the exceptional singleton and isolated edge are excluded by the original connected graph.
Bounded cycle product degrees then give a fixed field by chord splitting.
For a fixed cycle length with growing product degree, the quadratic relation over the eigenvalue field and (7) force unit edges and zero diagonal.
The shift difference is invertible eventually since the product has growing degree.
In the adjugate test, smoothing at fixed radius below one allows termwise averaging with uniformly summable tails before that radius increases to one.
The upper limit of the mean logarithm is zero, while two nonzero coordinates would cost at least $\log 2$ by the geometric mean inequality.
The resulting rows have unit phase by finiteness, and the determinant multiplier in the saturation estimate is a nonzero algebraic integer.
This justifies the distinct selections, exact outside equations and compression with norm at most two used there.

For growing orders the degree bound gives a long shortest path from any chosen visible vertex.
At a fixed interior position $j$, propagation gives a fixed $k_j$.
All vertices of $W_t$ have distance $t$ from the start by adjacency to the preceding and following path vertices.
If there is no intervening split, the first $k_j+1$ power columns have successive new coefficients one, including when either endpoint layer has two vertices.
The dimension bound forces a split strictly inside this fixed interval.
Fixing the first such position on a subsequence and repeating from there gives two successive splits at fixed positions.
The projection of $e_{v_r}$ onto their invariant path is $f_r^+/\sqrt2$, so the scalar at $r$ must be a fixed polynomial value on a finite spectrum.
This contradicts degree growth.
Monicity converts finiteness for each fixed Chebyshev index to finiteness for each fixed power.

On a diameter path any surviving connection between the two boundary layers would close a long induced cycle.
Minimality excludes chords in the outside portion and the full neighbor description excludes chords across the two portions.
Connectedness places every remaining component at one boundary.
The distance from that boundary to the opposite endpoint is at least $D-M-2$, placing its entire end within radius $M+2$ of at most two vertices.
Both orders are bounded.
Splitting only the strictly intermediate doubled layers leaves each original end coordinate unchanged up to phase.
An expanding block must contain an end and an expanding eigenvector must be nonzero on some original end coordinate by the compression estimate.
This includes a single split, an isolated terminal and repeated eigenvalues.

### Resolvents and the final bound

The diagonal resolvent has one simple pole per distinct eigenvalue seen by the coordinate, with positive residue equal to the full squared projection.
A degree bound $b$ on both numerator and denominator makes the coefficients through order $2b$ decisive by cross multiplication.
Thus bounded cyclic dimension at a visible coordinate gives finitely many resolvents and a common number field for every moment.

For a growing chain the first arrival at $x_j$ from $x_1$ is unique at step $j-1$ since the ends have no other connection.
This gives cyclic dimension at least $d$ and hence fixed-order moment finiteness at either path endpoint, independently of visibility.
Successive elimination starts with $X-h_V$ and uses $d-1$ reciprocals to give (18).
At $X=z+z^{-1}$ the error from the fixed point $z$ gains two orders per iteration, so $r_{d-1}-z=O(z^{2d-3})$.
Consequently the coefficients of (19) agree with those of the substituted resolvent through any prescribed fixed order for all sufficiently large $d$.
The adjugate degree bound $2s+1$ and the finite coefficient test give finitely many $H_U$.
Injectivity of the substitution recovers $h_U$, and reversal recovers $h_V$, including $2/X$ for a split terminal.
The varying chain length only iterates rational operations in the resulting fixed field.

Solving with right-hand side $e_i$ gives the product $(R_Ug_U)_i(g_U^*R_U)_i$ in (20), with the plus sign.
The bounds $2s,4s,2s+1$ give the stated $8s+1$ for $P_i$, whose initial coefficients are controlled by visibility at the end.
The involution $z\mapsto1/z$ fixes $X$, and $H_U(z)^{-1}-H_U(1/z)^{-1}=z^{-1}-z$.
Thus (21) separates the two bounded-degree functions even for $q_i=0$.
An eigenvector supported off the path and nonzero at $i$ gives a positive residue in $p_i$ by restriction to $U$.
The recovery uses rational identities and requires no division by a path projection.
This gives one field for all orders along a subsequence.

One extension per embedding of that field can retain the expanding summand.
The real direct sum has integral trace moments, squared vector norm $B=[F:\mathbb Q]$ and a nonzero expanding projection because squared weights add.
In C917 v221 the even trace polynomials combine both exterior signs with positive mass at most $B$ and give circle mass at most $2B$, counting coincident lifts twice.
For maximum rate $g\le1/16$ and exterior mass $W$ with $Wg\le1/32$, the curvature starts at most at $2Wg^2\le g/16$ and grows without bound because some positive mass lies away from zero.
From the crossing of $g/16$, rounding and taking the required interval multiply the curvature by at most $e^{1+2g}<4$.
The increments therefore span at most $1/4$ with gaps at least $g/16$.
Discarding at most $1+8/\sqrt g$ near-integer increments and charging at most $12/\sqrt g$ for the remaining blocks gives the uniform $32\sqrt g$ bound after division by $\lfloor1/g\rfloor$.
The convolution exponential has variation at most $e^{2\pi V}$ for circle mass $V$.
Integrality gives $1\le32\sqrt g\,e^{2\pi V}$, and the other entries of the minimum also dominate $2^{-10}e^{-8\pi B}$.
Halving the maximum rate gives $\operatorname{arcosh}(\rho/2)\ge2^{-11}e^{-8\pi B}$.
Constancy of $B$ on this subsequence suffices to contradict convergence to two.

### Measure, source evidence and limits

Embeddings of either field extend to $KL$, so the maximum absolute root across the conjugate characteristic polynomials is exactly $R(A)$ even for incomparable fields.
Normal closure invariance gives rational integer coefficients.
Each quadratic is monic reciprocal with constant term one and contributes zero through $|\lambda|=2$, including the repeated boundary roots.
Beyond two its exterior logarithmic radius is $\operatorname{arcosh}(|\lambda|/2)$.
The total sums all multiplicities and embeddings with the leading term $\log|1|=0$ and no degree divisor.
For the conditional reflection example in v1, squaring gives $(2+t)I$, each single cofactor loses one quadratic and gains $X$, and the full cost is $n\operatorname{arcosh}(t/2)$.
The indicated inverse square root choice of $n$ works subject to the assumed trace sequence.
No such sequence or representation covering the unrestricted polynomial contract follows here.

I found the local source evidence sufficient at the cited editions and passages.
Mil22 supplies separability and conjugacy, Bin22 the finite real spectral facts and Smy08 the finite contributions and absolute height normalization.
CSS12 (A.7) uses the inverse transpose, which preserves a principal determinant.
R1785 verifies that attribution and the candidate proves the determinant factor directly.
DTU17 uses kernel index $N-1$.
Den09 supplies Haar probability and the root sum follows from the centered Hay59 formula after removing zero roots, with integrable boundary logarithms.
I accepted those inputs at the recorded scopes without a new inspection of the original works or formal verification.
The proof prefixes of C1039 v1, C904 v271, C904 v313 and C917 v221 before the assessment append match the respective digests in R3442 and R3443, R2177, R2875 and R1927.
Their evidence concerns the indicated earlier interfaces only.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1039_v2.md#statement) | I checked all hypotheses, (1) through (5), the quantifiers on fields and sizes and the zero case. |
| [Finding](#finding) | [Starting point](../../claims/Yin_C_G1039_v2.md#origin) | I checked the change in available integrality from v1. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G1039_v2.md#arithmetic) | I checked conjugation, realification and isolation of repeated eigenvalues at finite places. |
| [Finding](#finding) | [Two deletions](../../claims/Yin_C_G1039_v2.md#deletions) | I checked the principal pair identity, mixed coefficients and all independent power indices. |
| [Finding](#finding) | [Eight vertices](../../claims/Yin_C_G1039_v2.md#example) | I checked all deletion types, the failed minor and the partial and full path sums. |
| [Finding](#finding) | [Row estimates](../../claims/Yin_C_G1039_v2.md#rows) | I checked (7), the mean square contradiction and uniform saturation in (8). |
| [Finding](#finding) | [Entry degrees](../../claims/Yin_C_G1039_v2.md#entries) | I checked propagation of squared moduli, leaves and finiteness. |
| [Finding](#finding) | [Scalar equations](../../claims/Yin_C_G1039_v2.md#propagation) | I checked cyclic rank, (9) through (12), relative phases and subsequence choices. |
| [Finding](#finding) | [Long arcs](../../claims/Yin_C_G1039_v2.md#arcs) | I checked fixed margins, tent energies, simultaneous phases and (13) through (14). |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G1039_v2.md#pairs) | I checked the cut, parity groups, disjoint tests, uniqueness and the complete two-step sum. |
| [Finding](#finding) | [Outside edges](../../claims/Yin_C_G1039_v2.md#outside) | I checked the residual in (16), the possible extra row and the exact edge signs. |
| [Finding](#finding) | [Layers](../../claims/Yin_C_G1039_v2.md#layers) | I checked cycle compression, all neighbors in (17) and the terminal weights. |
| [Finding](#finding) | [Visible moments](../../claims/Yin_C_G1039_v2.md#visible) | I checked the bounded graph reduction and both fixed split positions for growing orders. |
| [Finding](#finding) | [Finite determination](../../claims/Yin_C_G1039_v2.md#rational) | I checked pole counts and uniqueness from the first coefficients. |
| [Finding](#finding) | [Ends](../../claims/Yin_C_G1039_v2.md#ends) | I checked induced cycles, diameter bounds, block sizes and visibility in an original end. |
| [Finding](#finding) | [Endpoint functions](../../claims/Yin_C_G1039_v2.md#returns) | I checked first arrival, both eliminations, formal orders and degree bounds in (18) and (19). |
| [Finding](#finding) | [End coordinates](../../claims/Yin_C_G1039_v2.md#projection) | I checked (20) and (21) including vanishing path projections and repeated eigenvalues. |
| [Finding](#finding) | [Trace](../../claims/Yin_C_G1039_v2.md#trace) | I checked the common field, real direct sum, integer moments and constant in the contradiction. |
| [Finding](#finding) | [Measure](../../claims/Yin_C_G1039_v2.md#measure) | I checked both end coefficients of the norm, all embeddings, multiplicities and boundary roots. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G1039_v2.md#scope) | I checked the conditional single-deletion comparison and the restriction to this matrix class. |
| [Finding](#finding) | [Earlier gap](../../claims/Yin_C_G1039_v1.md#statement) | The bounded-order invocation satisfies every principal minor hypothesis. |
| [Finding](#finding) | [Earlier decision](../../claims/Yin_C_G1039_v1.md#decision-connected-hermitian-matrices-over-varying-fields) | I checked the selection of the gap and deletion examples. |
| [Finding](#finding) | [Embeddings](../../claims/Yin_C_G1039_v1.md#norm) | I checked extension counts, real projections and quadratic contributions. |
| [Finding](#finding) | [Closed walks](../../claims/Yin_C_G1039_v1.md#cycles) | I checked the module argument under integral principal minors. |
| [Finding](#finding) | [Means](../../claims/Yin_C_G1039_v1.md#means) | I checked both limits in (4) and the integer norm bounds. |
| [Finding](#finding) | [Earlier rows](../../claims/Yin_C_G1039_v1.md#rows) | I checked saturation and the small minimal submatrices in v1. |
| [Finding](#finding) | [One field](../../claims/Yin_C_G1039_v1.md#field) | I checked chord splitting and the trace argument retaining a visible summand. |
| [Finding](#finding) | [Fixed cycles](../../claims/Yin_C_G1039_v1.md#short) | I checked growth of eigenvalue degrees and the resulting unit edges. |
| [Finding](#finding) | [Arc estimates](../../claims/Yin_C_G1039_v1.md#long) | I checked both tent estimates used in v2. |
| [Finding](#finding) | [Shift](../../claims/Yin_C_G1039_v1.md#shift) | I checked the norm bound and closure of row products in v1. |
| [Finding](#finding) | [Fixed cycle rows](../../claims/Yin_C_G1039_v1.md#adjugate) | I checked invertibility, the logarithmic limit and single-coordinate conclusion. |
| [Finding](#finding) | [Earlier compression](../../claims/Yin_C_G1039_v1.md#compression) | I checked saturation with the determinant multiplier for bounded orders. |
| [Finding](#finding) | [One deletion](../../claims/Yin_C_G1039_v1.md#deletions) | I checked the reflection, cofactors and conditional cost. |
| [Finding](#finding) | [Relative phase estimate](../../claims/Yin_C_G0904_v271.md#phases) | I checked (3) and (4) over the rationals and the fixed field of the neighboring values. |
| [Finding](#finding) | [Phase decision](../../claims/Yin_C_G0904_v271.md#decision-rank-over-the-coefficient-field) | The selected argument includes the relative estimate. |
| [Finding](#finding) | [Height weights](../../claims/Yin_C_G0933_v4.md#weights) | I checked the signed finite terms and inversion in the phase estimate. |
| [Finding](#finding) | [Coefficient norm](../../claims/Yin_C_G0904_v313.md#places) | I checked multiplicativity by reduction at one finite place at a time. |
| [Finding](#finding) | [Norm decision](../../claims/Yin_C_G0904_v313.md#decision-whole-blocks) | The selected local argument contains the reduction step. |
| [Finding](#finding) | [Finite reduction](../../claims/Yin_C_G0904_v312.md#finite) | I checked the same maximal-coefficient normalization cited by v313. |
| [Finding](#finding) | [Jacobi attribution](../../claims/Yin_C_G0928_v24.md#compounds) | I checked the index convention and determinant-one scope. |
| [Finding](#finding) | [Operator gap](../../claims/Yin_C_G0917_v221.md#operator) | I checked (2) for one real vector with all moments integral. |
| [Finding](#finding) | [Positive rates](../../claims/Yin_C_G0917_v221.md#statement) | I checked the minimum in (1) and the mass conditions. |
| [Finding](#finding) | [Curvature](../../claims/Yin_C_G0917_v221.md#curvature) | I checked the interval, twist bound and convolution estimate. |
| [Finding](#finding) | [Spectral weights](../../claims/Yin_C_G0917_v221.md#spectral) | I checked the recurrence, both signs, coincident lifts and constants. |
| [Finding](#finding) | [Operator decision](../../claims/Yin_C_G0917_v221.md#decision-positive-moments) | The decision covers the positive rates and operator bound. |
| [Finding](#finding) | [Interval argument](../../claims/Yin_C_G0147_v186.md#gap) | I checked the increment and summation estimates used for the positive distribution. |
| [Finding](#finding) | [Trace polynomials](../../claims/Yin_C_G0917_v209.md#moments) | I checked the recurrence and its Laurent normalization. |
| [Finding](#finding) | [First kind](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | I checked the recorded DLMF 18.5.1 normalization. |
| [Finding](#finding) | [Jacobi source check](Yin_R_G1785_v1.md#finding) | I checked the attribution of CSS12 v2, Appendix A, (A.7), p. 96. |
| [Finding](#finding) | [Inverse transpose](Yin_R_G1785_v1.md#source-completeness-and-limits) | The two index sets coincide for a principal pair. |
| [Finding](#finding) | [First v1 review](Yin_R_G3442_v1.md#finding) | I checked its proof digest and coverage of the v1 gap and examples. |
| [Finding](#finding) | [Second v1 review](Yin_R_G3443_v1.md#finding) | I checked its matching input and the principal minor and trace interfaces. |
| [Finding](#finding) | [Phase review](Yin_R_G2177_v1.md#finding) | I checked the scope of the relative phase and height calculations. |
| [Finding](#finding) | [Norm review](Yin_R_G2875_v1.md#finding) | I checked the finite multiplicativity finding for v313. |
| [Finding](#finding) | [Operator review](Yin_R_G1927_v1.md#finding) | I checked the positive-rate and visible projection coverage for v221. |
| [Finding](#finding) | [Mil22](../literature/Mil22/readme.md#finite-splitting-field) | I checked separability, conjugacy and fixed fields on book pp. 37, 42 and 44–46. |
| [Finding](#finding) | [Bin22](../literature/Bin22/Yin_U001.md#bin22-u001) | I checked the finite real spectral input in Sections 1 and 2, pp. 1 and 3–4. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the finite contributions and absolute height in arXiv v2, pp. 322–327. |
| [Finding](#finding) | [DTU17](../literature/DTU17/readme.md#edition) | I checked the Fejér convention in arXiv v3, Section 2.1, p. 15. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength and natural logarithms in arXiv v1, pp. 1–2. |
| [Finding](#finding) | [Root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction retaining the leading coefficient and all roots. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary zeros in the TIFR edition, Part I, pp. 3–4. |
| [Finding](#finding) | [Individual scope](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I identified the cited continuation as the context of this review. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the class and normalization to the unrestricted objective. |
