---
author: Yin
---

# Independent review of vertex deletions and integrality in C1015 v6

## Finding

I found no mathematical gap in (1) through (4) of [C1015 v6](../../claims/Yin_C_G1015_v6.md#statement) or in the stated limits of the constructions.
I reviewed the entire working file for Sheng Yin at 2026-12-31T10:30 UTC.
Its SHA-256 digest was `B894E3BAE91951ED53AC12D8909E5446B359D1155FB79AB4A3398F5FBAF9FBF8`.
This finding covers the intermediate claim alone.

I worked as a separate Codex reviewer with no role in developing the proof.
The assignment supplied the scope, the candidate digest, background on earlier adoptions and the questions to test.
I formed my initial findings from the candidate and the relevant mathematical sections of C1015 v1, v3 and v4 with assessment histories withheld.
I then checked the selected input decisions and the relevant findings in R3094 and R3095.
The mathematical texts of v3 and v4 through their final lines, each ending with one line feed before the separator and assessment history, reproduce the respective digests in those findings.
I checked the interfaces directly, including the use of a modified block outside the ordinary branch construction.

### The cyclic graph and the minimizing coefficient

The two forward edges at each \(o\) connect the blocks cyclically and raise its degree from four to six.
They end at distinct left vertices in the next block and raise their degrees to two and three.
The graph is simple, connected and bipartite.
For right subsets of sizes zero through three the lists of free left vertex counts are \((5),(1,2,4),(0,0,2),(0)\).
These give the coefficients \((1,8,20,20,10,2)\) of \(P_0\).
The remaining paths on six and three vertices give \(Q_0=1+6X+10X^2+4X^3\) and \(R_0=X(1+3X+X^2)\), respectively.
The incoming state excludes exactly \(C\) when it is one at \(t=0\), and choosing \(o\) already excludes \(C\).
This gives both rows of (5).
For general \(t\) the exponent counts the selected internal edges and adds \(i|S\cap C|\) for the selected incoming edges at the receiving block.
Each selection determines one cyclic sequence of states with the blocks labelled, so the trace counts it once.

Write \(\beta=\beta_n\) and \(\delta=1/n\).
The nonconstant coefficients of \(P_0\) are even, with valuation one at degree five.
The last coefficient of \(R_0(P_0-Q_0)\) is two at degree eight and all its coefficients are even.
Thus the weighted minima for \(P_0-1\) and the determinant are \(1-5\beta>0\) and \(1-8\beta=-2\delta\), each unique.
The odd cubic coefficient of \(R_0\) gives the matrix minimum \(-3\beta\), since all terms above degree three have even coefficients.
For \(v_2(t)\ge2\) the entry errors cost at least \(2-8\beta\) and the determinant error costs at least \(2-11\beta>0\) even at \(n=8\).
This preserves the unique minimizing degree of \(D_t\) and gives \(W_\beta(L_1-1)>0\).

For products, the largest minimizing indices give the only minimizing pair at their sum, so its coefficient cannot cancel.
In (6) the value of \(2D_t^j\) is \(1-2j/n\).
All doublings before \(j=n/2\) preserve strictly positive value for \(L_{2j}-1\), since \(L_j^2-1=(L_j-1)(L_j+1)\).
At the last doubling the determinant term alone attains zero, uniquely at \(8(n/2)=4n\).
The constant coefficient of \(L_n\) is one.
This proves uniqueness among all positive degrees and gives \(4n\beta=n/2+1\) for the valuation there, also for the full weighted polynomial.
At \(t=0\) the degrees \(10j>8j\) in (6) force degree \(5n\) and leading coefficient \(2^n\).
There are \(8n\) singletons and the leading coefficient excludes every odd prime from \(B_r\).
For \(r\ge6\) the excess of \((5n+2/r)\beta\) over the integer \(5n/8\) is \(5/4+1/(4r)+1/(2rn)\), strictly between one and two.
Thus \(B_r=2^{5n/8+1}\) disproves the proposed bound already for fixed \(r=6\), and the ratio also diverges for \(r=n\).

### The deletion condition and exclusion

For \(p\mid b\) the coefficients of \(Z_H\) are integral at \(p\), and the linear coefficient is \(|H|>0\).
Consequently \(\eta\) is finite and nonnegative.
For \(\eta<\beta<r\nu/2\) the substitution \(Y=q^rz^h\) sends degree \(k\) to \(kh\) and contributes the net weight \(-\beta k\).
The valuation of \(F\) still tests every integer degree.
In (7) the terminals are both outside \(H\), and each selected edge from \(U\) to \(H\) contributes \(q^{-2}=t\).
Expanding the factors for unselected neighbors forces exactly the exclusions indexed by \(T\) in (8), with every multiplier integral at \(p\).

The empty outside term has negative value, and integrality gives \(V_\beta(F)\ge0\).
A unique strict minimum there is impossible, so some nonempty \(U\) has value at most \(W_\beta(Z_H)\).
The monomial costs at least \((r\nu-2\beta)|U|\) because \(w(U)\ge2h|U|\) and the separation and internal edge terms are nonnegative.
Thus some deletion in (8) lowers the value by at least this strictly positive amount, which excludes \(T=\varnothing\).
Finiteness fixes both sets along a subsequence as \(\beta\) decreases to \(\eta\).
The nonzero polynomials have continuous values as minima of finitely many affine functions, and \(W_\eta(Z_H)=0\).
Counting incident edges gives \(|T|\le r|U|\), including the rounding in (2).

The terminal weights allow the choice \(L=H\) in v4.
For \(g\ge2\) its component estimate has \(\theta\ge1/(A+2/r)\), and \(Z_J\equiv I_J\bmod b^2\) transfers the required bound for \(k\le A\) since \(k/(A+2/r)<1\).
Here \(A=5n\) for the sole component, so (6) of v4 gives \(b\mid B_r(J_n)\) prime by prime.
For \(b\ge3\) this forces \(b=2^s\) with \(s\ge2\), giving \(v_2(t)=2s\) and \(\eta=\beta_n<rs/2\).

In (9) the bounds at zero and one follow from \(3\beta\ge\delta\) and the matrix minimum.
The two recurrence terms cost zero and \(-2\delta\) in their scalar factors, so the bound propagates.
For a restricted block of selection size \(j\), removing one endpoint per internal edge gives \(e(S)\ge j-5\).
Together with \(e(S)\ge0\) and \(2s>\beta\) this gives the lower bound \(-5\beta\).
Deleting \(o\) kills its selected column, and deleting an incoming endpoint removes its contribution at the receiving block.
The restricted trace therefore computes the induced deletion even across the cyclic boundary.
The \(d\) intervening runs have total length \(n-d\), allowing empty runs also when all blocks are hit.
Their contribution with the \(d\) restricted blocks gives \(W_\beta(Z_{H-T})\ge-1-d\) since \(8\beta-2\delta=1\).
Now \(d\le |T|\) and \((rs-2\beta)\lceil |T|/r\rceil>|T|+1\), contradicting (2).
This checks (3) for both parities of \(r\) and leaves \(b=2\) outside that exclusion.

### The two weighted induced graphs

For \(h=1\) the exponent after scaling is \(r(w(S)-|S|+\sigma(S))+2e(S)\) in powers of \(\tau\).
In the cyclic example the extra vertex in each block contributes the factor \(\rho X^2 t^{\mathbf1_{\{\ell_2\in S\}}}\) when selected.
The resulting matrix and \(M_t\) reduce to \(M_0\) modulo two.
Modulo two each of the three matrices has trace one and determinant zero.
Squaring improves a trace congruent to one modulo \(2^{i+1}\) by one power of two, and \(2(\det B)^{2^i}\) vanishes modulo \(2^{i+2}\), including \(i=0\).
This proves all three congruences on the cyclic set through \(2^{m+1}\).
Here \(g=2\) and \(\theta=1/(5n+2/r)\).
Since \(s\le m+1\le5n/8+1\), the slope \(\beta_n\ge s\theta\) proves v4 (4) through degree \(8n\) and v4 (6) through degree \(5n\).

In the second example there are \(n\) squares of each weight with no edges between squares inside \(W\).
The weight two substitutions give the factor \(Z_{C_4}(\rho X^2)^n\) alongside \(Z_{C_4}(X)^n\).
Each base polynomial and \(I_{C_4}\) is one modulo two, giving the same precision by repeated squaring.
For each component of \(H\), \(A=2\) and \(g=2\).
The quadratic coefficients of \(I_{C_4}\) and \(Z_{C_4}\) are \(2\) and \(2+4t\).
Both have valuation one, strictly below \(2s/(2+2/r)\), so the square fails v4 (6) and also v4 (4) in degree two.

In both graphs \(d_u+d_v>2h\), so v4 (1) and (2) have no terminal correction.
The inequality \(m+1\ge srK\) gives the aggregate precision \(b^{rK}\).
Every selection meeting the outside of \(W\) has scaled exponent at least \(r(D-1)>rK\), including those using a terminal.
Undoing the scaling gives \(v_2([z^j]F)\ge rs(K-j)\) for \(1\le j\le K\), and the minimum cut confines denominators to powers of two.
The constant is one.
Positive weights and \(D>w(W)>K\) isolate \(W\) at its own degree, respectively \(10n\) and \(12n\).
I count \(9n\) vertices and \(11n\) internal edges in the first \(W\), and \(8n\) of each in the second.
The cuts \((9r-22)n\) and \(8(r-2)n\) are positive, so each coefficient \(q^{c(W)}\) is strictly between zero and one.

### Regular completion and the switched branch

The connecting path has one vertex in the first case and \(2n\) in the second.
The joining edge at the extra vertex in the first case leaves its degree two, and each chosen square vertex reaches degree three in the second.
The path degrees are at most three and the components can be colored independently.
At each doubling the added matching between opposite colors raises every deficient degree by one and joins the two copies without adding an edge inside the original \(W\).
The first copy supplies an exterior edge and both colors for the weight adjustment.
Increasing a single exterior weight on the lighter side achieves balance and preserves the bound \(D\) outside \(W\).

Removing \(R_1L_3\) leaves the reserved cyclic matching intact and at least \(r-3\) common neighbors for each pair of left vertices in the ordinary block.
The exterior edge of \(G_0\) cannot be a bridge because a cut of size one contradicts the even degree sum on either side.
The two new edges join disjoint vertex sets across the colors and restore every lost degree.
Joining the blocks and the terminals restores the exposed degrees, with no repeated edges.
The reserved matchings concatenate to \(r\) edge-disjoint terminal paths and the singleton cut attains \(r\).
The modified block is balanced and all later corrections use vertices of weight at least \(D\).
Thus the same completed graph in each case carries both precision statements with exactly the specified \(H\) and minimum outside weight two.

### Transfer, precision and the full test

I used one branch in v3 with \(k=r\), edge variable \(\tau\), precision \(P\) and auxiliary integer \(D-2\).
The incoming edges are counted at the receiving block and \(Q\) counts the last terminal edges.
For homogeneous columns of the transfer product the matching terminal state adds zero cost.
The paths give off-diagonal divisibility by \(b^r\) for \(C(Y)\) and \(\mathcal T(Y)_{\mathcal I,\mathcal I}\).
In the diagonal entries balance gives the constant monomial one, and connectivity and even degree give cost at least two for every other assignment.
These arguments apply to the switched block.

In the Laurent ring over \(\mathbb Z[1/a]\) two lifts modulo \(b^{P+r}\) differ after division by \(\tau^r\) by a multiple of \(a^r b^P\).
The ordinary matrix reduces to the homogeneous projection modulo \(b\).
For a matrix \(V\) the defect \(V^2-V\) commutes with \(V\), so raising to the power \(b\) improves divisibility of the defect from \(b^i\) to \(b^{i+1}\) for \(i\ge1\).
Thus \(N=b^{P+r}\) suffices.
Writing the four blocks of \(E_0\) as \(U_0,V,V',J\) in row order, idempotence gives \((I-J)V'=V'U_0\) and \((I-J)J=V'V\).
Both \(I-J\) and \(U_0\) are invertible by finite geometric series, giving \(J=V'U_0^{-1}V\).
This verifies the factorization, hence the two product identities for padded words by right and left invariance under \(E_0\).

Only the ordinary insertion words use the classification of minimum cuts.
At equality each path changes once and the unused internal edges preserve membership.
For \(k=r\) their positive regular degree \(r-2\) gives equal color counts in each component, forcing equality across every reserved pair by monotonicity on the paths.
The block is then constant, and fixing the last outgoing state to zero excludes the final gap.
Thus the normalized \(10\) entry reduces to the proper prefix sum.
The padding contributes \(N\equiv0\bmod b\), so \(U_0\) and its inverse have off-diagonal entries divisible by \(b^{r+1}\).
The padded ordinary insertion has prefix sum \(2N+P_{Y_0}\), also for empty \(Y_0\).

For the difference of its reduced matrix from the identity, the diagonal costs at least two powers of \(b\) and the off-diagonal at least \(r\).
For \(2\le d\le b^j\) the valuation of \(b^{2(d-1)}\binom{b^j}{d}\) is at least \(sj+2s(d-1)-v_2(d)\ge s(j+1)\).
This kills the higher powers at the required precision even after reserving \(r\) powers for an off-diagonal entry.
At \(j=0\) only the linear term occurs.
In the \(10\) entry of \(Z(Y)V_j C(\mathcal E)\) the direct term has multiplier one modulo \(b\), diagonal terms gain \(b^r\) and the reverse term gains \(b^{2r}\).
In the \(11\) entry either off-diagonal term gains \(b^r\).
This proves (11) up to and including \(j=P-1\) for the actual word containing the switch.

The extra stationary step adds \(z^d\) for either sign of \(d\), including the empty return walk at zero.
Taking \(d=x+D\) cancels the terminal shift.
The common prefix contribution in the two batches has multiplier \(b^{j+1}\), leaving the desired correction \(b^j a_{j,x}z^x\).
Reduction modulo \(b\) permits each residue since \(a\) is a unit.
The finite support at the start of the stage suffices because the corrections add independently modulo \(b^{j+1}\).
Each pair of batches adds \(b^j(b(2N+2|x+D|)+a_{j,x})\) blocks to the initial \(2N+1\).
The graph consequently has \(2+2r\ell+|V(G_0)|\) vertices for final length \(\ell\).
Equal terminal weights give \(A-z^{-D}B\) for selections containing \(u\), and balance gives its value at \(z^{-1}\) for the complementary orientation.
Both vanish modulo \(b^P\).

Toggling the left color class gives \(F=-q^M z^{w(L)}\Psi\) with \(M=|E|-r=r^2\ell+r|V(G_0)|/2\).
The minimum cut on both orientations bounds the effective exponents between zero and \(M\).
Coprimality therefore makes the full test divisibility by \(b^M\).
In fact the coefficient of \(\Psi\) at \(w(W)-w(L)\) is \(-\tau^{M-c(W)}\).
All edges counted by \(c(W)\) remain in \(G_0\) away from the switch, so \(M-c(W)\ge r^2\ell>P\), and positivity of the cut gives \(M-c(W)<M\).
This checks compatibility of the prescribed precision with the failure of the full test on each actual graph.
The strict sign at one follows by toggling \(v\) as in v1, with strictness on \(\{v,x\}\) for a neighbor \(x\ne u\).
The existence of integral examples with \(r/b\to0\) remains open in this argument.

### Source scope

The cited local cut identities, valuation estimates and branch arguments supply the required inputs at the stated parameters.
R3094 and R3095 cover the preceding versions at their recorded scopes.
I checked the new deletion estimate, the switch and the simultaneous congruences on each of the two graphs.
I found no missing source input or unresolved attribution in this scope.
No external theorem, literature audit or computational result is needed for these steps.
The analytic measure estimates in v1 and their sources lie outside the arithmetic and sign interfaces used here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v6 Question](../../claims/Yin_C_G1015_v6.md#origin) | I checked the proposed numerical bound and the roles of the cited inputs. |
| [Finding](#finding) | [v6 Statement](../../claims/Yin_C_G1015_v6.md#statement) | I checked every quantifier, graph hypothesis, parameter and conclusion in (1) through (4). |
| [Finding](#finding) | [v6 Block counts](../../claims/Yin_C_G1015_v6.md#block) | I checked the three selection polynomials, edge counts and trace representation. |
| [Finding](#finding) | [v6 Minimum](../../claims/Yin_C_G1015_v6.md#slope) | I checked the determinant error, unique minimizing degree, exact valuation, top count and floor. |
| [Finding](#finding) | [v6 Deletion](../../claims/Yin_C_G1015_v6.md#deletion) | I checked both expansions, the cost of outside selections, nonemptiness and the limit in (2). |
| [Finding](#finding) | [v6 Exclusion](../../claims/Yin_C_G1015_v6.md#exclusion) | I checked the divisor of the base, the run estimates with deletions and the strict contradiction for every allowed degree. |
| [Finding](#finding) | [v6 Small weights](../../claims/Yin_C_G1015_v6.md#weights) | I checked both induced graphs, the three scaled congruences, individual bounds and the isolated fractional coefficients. |
| [Finding](#finding) | [v6 Graph construction](../../claims/Yin_C_G1015_v6.md#switch) | I checked the doubling, balance, switch, simple regular completion and exact separating cut. |
| [Finding](#finding) | [v6 Modified transfer](../../claims/Yin_C_G1015_v6.md#transfer) | I checked the terminal entries, padded factorization, normalized precision and multiplicativity. |
| [Finding](#finding) | [v6 Laurent correction](../../claims/Yin_C_G1015_v6.md#correction) | I checked (11), the finite residue corrections, length, weights and both orientations. |
| [Finding](#finding) | [v6 Scope](../../claims/Yin_C_G1015_v6.md#limits) | I checked the actual full modulus, the strict sign and the limits of the exclusion. |
| [Finding](#finding) | [v1 Cut polynomial](../../claims/Yin_C_G1015_v1.md#statement) | I checked the common edge specialization and exceptional parameter in the original graph. |
| [Finding](#finding) | [v1 Strict sign](../../claims/Yin_C_G1015_v1.md#sign) | I checked the strict terminal flip for both completed graphs. |
| [Finding](#finding) | [v3 Laurent conventions](../../claims/Yin_C_G1015_v3.md#statement) | I matched the edge variable, signed weights, one branch and precision parameters. |
| [Finding](#finding) | [v3 Full divisibility](../../claims/Yin_C_G1015_v3.md#cuts) | I checked the color change and the equivalence at the actual edge count. |
| [Finding](#finding) | [v3 Ordinary paths](../../claims/Yin_C_G1015_v3.md#branches) | I checked the reserved paths and the proof of the prefix description for ordinary words. |
| [Finding](#finding) | [v3 Boundary states](../../claims/Yin_C_G1015_v3.md#transfer) | I checked the incoming and last edges and the missing final gap in the homogeneous entry. |
| [Finding](#finding) | [v3 Projection](../../claims/Yin_C_G1015_v3.md#padding) | I checked the idempotent and its factorization, the loss from division and the insertion residue in (4). |
| [Finding](#finding) | [v3 Powers](../../claims/Yin_C_G1015_v3.md#powers) | I checked the powers of two in (5) and the matrix products in (6) used for (11). |
| [Finding](#finding) | [v3 Correction words](../../claims/Yin_C_G1015_v3.md#lengths) | I checked the signed excursions, multiplicities and terminal contributions at target ratio one. |
| [Finding](#finding) | [v4 Component conditions](../../claims/Yin_C_G1015_v4.md#statement) | I checked the choice of the minimum weight set alone and the exact ranges of (4) and (6). |
| [Finding](#finding) | [v4 Joint conditions](../../claims/Yin_C_G1015_v4.md#threshold) | I checked the absence of the terminal term and reduction to independent counts. |
| [Finding](#finding) | [v4 Component valuation](../../claims/Yin_C_G1015_v4.md#valuation) | I checked the product argument, decomposition (8) and the lower bound for each nonterminal component. |
| [Finding](#finding) | [v4 Separated weights](../../claims/Yin_C_G1015_v4.md#size) | I checked the passage to (6) and its use for a component of largest independence number. |
| [Finding](#finding) | [v4 Scaling](../../claims/Yin_C_G1015_v4.md#scaling) | I checked the denominator primes and the loss of precision through degree \(K\). |
| [Finding](#finding) | [v4 Doubling](../../claims/Yin_C_G1015_v4.md#completion) | I checked the matching between copies and its extension to the prescribed regular degree. |
| [Finding](#finding) | [v4 Numerical question](../../claims/Yin_C_G1015_v4.md#limits) | I checked the definition of the integer divisor and the scope of the proposed uniform bound. |
| [Finding](#finding) | [Selected v1 decision](../../claims/Yin_C_G1015_v1.md#decision-exceptional-edge) | I confirmed the adopted cut and sign inputs. |
| [Finding](#finding) | [Selected v3 decision](../../claims/Yin_C_G1015_v3.md#decision-finite-precision) | I confirmed the adopted ordinary branch and full test interfaces. |
| [Finding](#finding) | [Selected v4 decision](../../claims/Yin_C_G1015_v4.md#decision-minimum-weight) | I confirmed the adopted component estimates and the status of the numerical question there. |
| [Finding](#finding) | [R3094](Yin_R_G3094_v1.md#finding) | I checked the recorded review scope for the ordinary transfer and correction identities. |
| [Finding](#finding) | [R3095](Yin_R_G3095_v1.md#finding) | I checked the recorded review scope for the component estimates, scaling and completion. |
