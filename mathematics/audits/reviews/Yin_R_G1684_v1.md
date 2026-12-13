---
author: Yin
---
# Independent review of the masked Hermite transports and insertion ranks in C928 v14

<a id="finding"></a>
## Whole-proof finding

**The proof supports adoption of [C928 v14](../../claims/Yin_C_G0928_v14.md#statement) at its stated conditional scope.**
I found no mathematical gap in (1)–(15), the two controls or the comparisons at the specified inputs.
The simultaneous row independence is algebraic.
The discrepancy and transport cost assertions use the three stated packet and expansion hypotheses.
The rank estimates for the residual arrays precede decoding.
Only the identification of those arrays with the two errors of a decoded test uses (8.6).
The construction supplies neither that decoder nor a geometric lower bound or an answer to the [full Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract).

At 2026-12-13T07:27 UTC I reached this finding for Sheng Yin as an independent Codex reviewer outside proof development, with no proposer discussion or defense.
I examined all 631 lines of the working candidate, SHA-256 `31DC018D124CE18921355CBDDFD243DEFFEF685F6ACF4725D78C950CFABD1EDA`.
I formed my findings from the candidate, the actual mathematical inputs and the retained original before consulting the corresponding review findings and source unit.
This is a mathematical proof review without proof-assistant verification.
It makes no Claim or Task decision.

### Packet hypotheses and the initial maps

I compared the definitions and estimates directly with OpenAI, [Ope26l, 11 December 2026](../literature/Ope26l/readme.md), [§§6–8, pp. 28–40](../../literature/pdf/Ope26l.pdf#page=28).
Step \(w\) retains slots \(0,\ldots,w-1\) in normal form, with weights \(wp^j\) and \(p^j\) in slot \(j\).
There are \(\sum_w w(s+1-w)=W_0\) such slots.
The tests through \(aqP\) fit the Carnot cutoff since \(sa<L_0\).
The common projection, packet images, invertible left action, both dimension ratios and polynomial growth in \(p\) agree with Lemma 6.2 and (6.1).
In particular the enlarged packets are nested in the same ambient space, with \(a+\sigma<1\).
The degree \(L_0q\) and aperture increment \((h+1)/q\) are exactly those of Lemma 7.2.
Only the node parameter on the fixed elementary line reduces modulo \(p\) for this purpose.
Two such lifts differ on the right by a first-step element of the subgroup in §6.1.
The central translation still uses the full integer map into \(W_s(\mathbb F_p)\).

For (2), projecting a transported input in the output packet sum forces its coordinates to be \((R\otimes I_b)x\) for input coordinates \(x\).
Thus the discrepancy kernel parametrizes the intersection bijectively and each discrepancy block projects to zero.
Applying the inverse transport or the same invertible left action in every copy preserves the intersection dimension.
There is no need to commute the projection with that action.
Matched positions contribute their full \(b\) dimensions.
Inserting and subtracting the intermediate section term gives (3), hence rank subadditivity, with exact averaging for block diagonals.
Finite maximum norms and the infinite maximum absolute row sum are submultiplicative.
Permutations and identical repetitions preserve the respective norms.

Lemma 7.1, pp. 32–33, supplies precisely the assumed path, uniform lists, both row heights and the prime quantifier of the box hypothesis.
The source constructs those paths in §7.4, using a separate choice of aperture increment at each scale.
The new \(\sigma\) in v14 is for the additional shift and does not have to serve as the sequence in source (7.6).
The argument uses only the stated conclusions of Lemmas 6.2, 7.1 and 7.2 as hypotheses.
I checked the interfaces and the needed interpolation argument directly, without assuming the full source proof.

The number of entries above the diagonal is at most \(s^2\), so bounding each side by \(3e^{wL}\) gives (8.2) with \(C_{\rm mask}=v\) once \(B\ge2s^2\log3\).
Here \(L_-/(64s)=\lambda B\) and \(L_+/(64s)\ge(\kappa+1)B\).
The order in [source (8.7)–(8.10) and Figure 2](../../literature/pdf/Ope26l.pdf#page=39) permits choosing \(B\) first, then the sufficiently large digit parameter \(k\), then the dimension bound and \(n\), before the list, \(q,t\) and finally \(p\).
An allowed multiple of \(Q^2\) is available, and (5.1) is unnecessary here.
For the digit choice, at power one the bound below is \(e^{3.6H_i}<\lceil e^{H_i/k}\rceil^{4k}\).
Thus \(4k+1\) signed digits for each of twelve entries and one base coordinate suffice.
The initial threshold absorbs rounding of the base into \(e^{2\mathcal H_i/k}\).
The rational fallback changes only the encoding.
For any allowed tuple the sign sum is bounded by \(F_0e^{2\mathcal H_i/k}\le e^{3\mathcal H_i/k}\).
All height thresholds are available by taking the multipliers \(H_i/L_d\) coprime to six arbitrarily large, with successive ratios at least \(\Lambda=1+128m_*>100m_*\).

Only the central coordinate moves in the middle permutation.
Its unmatched fraction is at most \(|y_{ij}|e^{-sL_i}\le e^{-(10s-3)\mathcal H_i/k}\).
Together with two expansions this gives \((2+1/2)e^{-(\kappa+1)B}\le e^{-\kappa B}/2\) for \(B\ge\log5\).
The first expansion costs at most \(e^{-\lambda B}\).
Since \(L_+\le\mathcal H_i/k\), the first admissible \(L_i\) is at most \(10r_0\mathcal H_i/k\).
Consequently the sum \(q(C(L_-)L_++2C(L_+)L_i)\) fits (4).
The paths are fixed before \(q\), so their finitely many lengths have polynomially bounded product for this list.
Repeating to that length and matching equal symbols allows one and the same ordered \(P_0\), including its discrepancy, for all \(i,j\).

### Hermite interpolation and simultaneous independence

For \(q\ge2/\sigma\), \(\sigma q/2\le\nu\le\sigma q\), whence \(L_0\sigma^{-2}\le K\le3L_0\sigma^{-2}\).
This gives \(K^n\ge N\) by integrality and \(4\kappa>J\).
Also \(M_+\ge e^{L_+}>2K\) eventually, since \(L_+\ge64s(\kappa+1)B\).
These choices are independent of \(n\).

The two sampling maps are isomorphisms by divisibility by the product of the \(K\) relatively prime node powers and the dimension \(K\nu\).
Their change of coordinates reduces correctly for \(p>2K\).
Coefficient extraction works even when factorials vanish.
For one input node \(l\), the polynomials with zero samples at all other input nodes are precisely \(Q_l w\), \(\deg w<\nu\).
A jet of \(w\) at any one point determines \(w\), and multiplication by \(Q_l\) is a unit on the jets at \(l\) and each shifted node.
This proves invertibility of each individual node block, a property that needs more than invertibility of \(H\) alone.

In (5), \(\lceil L_0q/\nu\rceil/K\le\sigma+1/K\le2\sigma<1\), so \(K'>0\).
The products used in the proof have degree at most \(K'\nu-1+L_0q\le K\nu-1\).
Every coefficient below order \(\nu\) uses line coefficients with \((h+1)/q\le\nu/q\le\sigma\).
On the first \(K'\) nodes the columns separate by node, then have the chosen basis on each diagonal block in increasing order of the jets.
This gives \(K'\nu b\) independent input vectors transported into the enlarged output.
Intersecting with the two original spaces loses at most \(2K\nu(b_\sigma-b)\) dimensions.
Division by \(K\nu b\) yields (5), agreeing with [Lemma 7.3, (7.4), pp. 34–35](../../literature/pdf/Ope26l.pdf#page=34).

For (6), the cardinal polynomial has the prescribed residue at \(l\) by truncated inversion and zero residues at the other nodes.
The node denominator divides \((K!)^\nu\), and a reciprocal term of degree \(j\) has denominator dividing \((K!)^j\).
Integer shifts and Taylor coefficients introduce no further denominators.
The reciprocal coefficient sum through degree \(\nu-1\) is at most \(\binom{K\nu-1}{\nu-1}\le2^{K\nu}\) by the negative binomial expansion.
Including both substitutions and the row length gives the bound
\[
  2\nu\log(K!)+\log(K\nu)+(K+1)\nu\log(K+1)
       +K\nu\log 2+K\nu\log(1+2K)
  \le 10K\nu\log(2+2K).
\]
Here \(\log(K\nu)\le K\nu\) suffices.
Using \(K\nu\le3L_0 q/\sigma\) gives the displayed \(C_H\).

Right multiplication by \(e(l)\) changes just entry \((1,2)\).
For fixed offset its cyclic version is a permutation, so the two groupings in (7) use every position once and the fibres have sizes \(D'/m_\pm\).
At \(\omega=0\) the row for \((\delta,k',h',u)\) uses group \(g=\delta\oplus(-K-k')\) and only the old row at \((g\oplus c,u)\) in the copies with node \(c=c_{ij}\).
Varying \(h'\) recovers the \(\nu\) copies by the individual block just checked.
Distinct \(k'\) have distinct old masks modulo \(M_+\).
For each order copy all \(Kd_+\) old rows are independent by invertibility of the starting matrix.
Thus the fibre has \(K\nu d_+\) independent rows supported on the specified input node.
Tensoring preserves independence and distinct words separate the label supports, even with repeated arithmetic data and identical starting matrices.

This singular specialization witnesses a nonzero minor per tuple.
The product degree is at most \(m_+^n nN(D'/m_+)^n=nN(D')^n\), since each channel contributes degree at most one.
The integer range (8) therefore contains a common good value.
At that value all factors in (7) are invertible, and the finitely many chosen minors and determinants survive outside finitely many primes.
The argument uses no packet property for independence.

### The two errors and the actual test

The weights act by the same scalar on either side of each section and have zero discrepancy.
For a group without wrap the masks are exactly \(\iota(y_{ij})ge(l)\) at all \(2K\) nodes.
At most \(2K-1\) values of \(g_{12}\) wrap, each with the same multiplicity, and the leakage there is at most one.
For \(q\ge W_0/\sigma\), put \(u=(\sigma+W_0/q)/a\le2\sigma/a\).
For \(W_0u\le1\), (6.1) gives \(2(b_\sigma-b)/b\le4W_0u\).
The three terms of (9) are therefore bounded by \(2\sigma,\ 8W_0\sigma/a,\ 6L_0e^{4\kappa B-L_+}\).
Each divided by \(e^{-\kappa B}\) tends to zero as \(B\) increases.
This pays the other half of the budget with no label factor.

Using \(F^0\) on the common side in (3) gives exactly the two maps in (10).
The first factors through the quotient by \(\ker\Delta(\widetilde P_0)\), of dimension at most \(e^{-\lambda B}D'b\), simultaneously for every label.
The second has rank at most \(e^{-\kappa B}D'b\) separately, by (4) and (9).
This is the distinction required by [Definition 8.1, (8.4)–(8.5)](../../literature/pdf/Ope26l.pdf#page=38).

For the cut between columns in [Figure 4, pp. 54–56](../../literature/pdf/Ope26l.pdf#page=54), a fixed pattern factors on its \(u\) first-error inputs through those common quotients even after stacking.
The resulting bound is \((D'b)^n e^{-\lambda Bu}\).
Multiplying the individual rank bounds and summing over the stack gives the same bound times \(Ne^{-\kappa Bw}\) for \(w\) second errors.
Taking the smaller bound is valid for this same pattern.
If \(u<\beta n/2\), then \(w>\beta n/2\) and \(Ne^{-\kappa Bw}\le2e^{-4JnB}\le e^{-\beta\lambda nB/2}\).
Otherwise the common quotient bound already saves that factor.
Summing at most \(3^n\) patterns gives (11) under \(\log4<\beta\lambda B/4\).
The strict cutoff includes integral endpoints correctly and the residual is zero for \(\beta=1\).

For the cut between rows, fixing \(x,y,i\) leaves only scalar multiples of sections and differences of sections by the unsplit (12.2).
One span of dimension at most \(m_-+m_+\) per channel works for all subsets at a fixed label.
This gives \(N(m_-+m_+)^n\) even after summing, independently of \(D'\) and \(\dim V\).
No assertion of this form for the individual split blocks is required.

The input transpose uses the \((\dim V)^n\) wire at \(A,T\), with the output mask choosing the decoder at \(T\).
Under (8.6), at most \(\lfloor\beta n\rfloor\) unrestricted factors place each such product in the required subspace.
The decoder kills the differences there.
At the target each discrepancy projects to zero, whereas zero discrepancies return \(W_i\) with the \(b^n\) wire on \(A,T\) and rank \(r\) identity on \(M,T\).
Thus the earlier stack and target singleton give \(\operatorname{Act}(U)\) and \(\operatorname{Act}(C)-C_{\rm id}\), respectively, after adjoining the remaining indices and decoding.
The separate dimension-\(m\) wire labels the test at \(A,T\) while the insertion tag stays at \(M\).
For fixed test position and \(m\ge2\), the match contributes \(U^{\otimes(m-1)}\otimes(\operatorname{Act}(C)-C_{\rm id})\) up to ordering and tags.
Deleting that position from the mismatches bijects their tags with \(1,\ldots,m-1\), giving \(X_{m-1}\otimes\operatorname{Act}(U)\) as in [(12.5), p. 57](../../literature/pdf/Ope26l.pdf#page=57).
At length one only the match remains.
This grouping establishes no restriction to the ideal sum.

### Heights, placement and ranks

With the list fixed, \(K\nu=O(q)\), so \(D'=DK\nu\) is polynomially bounded in \(q\).
Both \(\log(1+nN(D')^n)\) and \(n\log D'\) are then \(O(\log q)\).
The threshold for \(q\) can depend on the entire list.
By (4), (6), (8) and \(t\ge\gamma nq\), the three contributions to the sum of row heights, divided by \(t\mathcal H_i\), are at most
\[
 \frac{C_{\rm tot}}{\gamma k}\le\frac{\zeta}{8},\qquad
 \frac{C_H}{\gamma\mathcal H_1}\le\frac{\zeta}{16},\qquad
 \frac{\log(1+nN(D')^n)}{\gamma q\mathcal H_1}\le\frac{\zeta}{16}.
\]
This proves (12) with \((\zeta/4)(5/4)=5/32\).
Also \(r=t+1=O(q)\) and \(t\mathcal H_1/(1+\log(3rD'))\to\infty\).

Clearing denominators and dividing by the content leaves the sum of untruncated local log norms unchanged by the rational product formula.
For a primitive integral matrix this sum equals its log maximum at infinity, bounded by the old positive-part sum.
The same reasoning works for the row norm.
Each scaling multiplies both discrepancy parts by the same nonzero scalar at good primes, preserving the common kernels and individual ranks.
It preserves the unsplit formula and all selected row spaces.
Primitivity gives finite norm one at **every** prime, including primes of bad matrix reduction.

In [source (11.3)–(11.6), pp. 50–52](../../literature/pdf/Ope26l.pdf#page=50), the sites of the copied masks are \(A,T\), with columns at \(L\) and rows at \(M\).
Each product entry remains once, giving \(F_\ell(W_i)=1\) and multiplicativity of the Euclidean norms at infinity.
The \(D'^2\) entries per matrix cost at most \(n\log D'\le0.01tH_i\) in all, proving (14).
Only the \(LM\) term of the reference value (11.4) increases, by \(|LM|n\log(K\nu)\), for fixed probes and alphabets.

For a fixed output tuple, the embedding \(e_x\mapsto e_{m^-(x)}\otimes e_x\) is injective because \(x\) remains at \(L\).
The transport row and probe column vary independently at \(M\).
Projecting onto a label's transport summand preserves directness after tensoring with its probe column space.
Different output tuples have disjoint coordinates at \(T\).
For torsion-free input \(\det V_{ja}=R_{ja}\ne0\) and \(u_{ja}\ne0\), so the symmetric powers are invertible by substitution of the inverse.
Projecting to prime block two or three detects the corresponding difference injectively and kills the other one.
Each earlier label therefore contributes \(2r\) dimensions per independent transport row, and the target contributes \(r\) in a separate summand, irrespective of its padding at \(M\).

There are \(m_+^n(D'/m_+)^n=(D')^n\) rows per label over all tuples.
This proves the disjointness and both single-factor ranks of (1), including \(i=2,N\).
The tag at \(M\) permits each position to be selected separately.
In a basis extending bases of the two disjoint slice spaces, the words with a single target letter at different positions are disjoint.
Thus \(r_M(X_m)=m r_M(C)r_M(U)^{m-1}\), including \(m=1\).
These words are outside \(\mathcal R(U)^{\otimes m}\), and a map at \(M\) alone can only form linear combinations of those input slices.
Selecting precisely one block \((i,\ell)\) and otherwise earlier labels in the enlarged stack, recording its position and replacing its block tag, extracts the difference for \(\ell=2,3\).
All rank arguments persist after excluding the finitely many bad reductions of the fixed matrices and witnesses.

The comparison with [v3](../../claims/Yin_C_G0928_v3.md#extraction) is confined to its original transports and \(i\ge5\).
For either output row its two earlier pairs give bases invertible at two and three, with determinants one or eleven.
The graph comparison there has exponent \(t(2.4H_2-0.6H_3)<0\), so the two graphs span both blocks for each prime.
This explains the old extraction without using it as a premise for (1).

### Signed sum and controls

I used the full powered lists of [v2](../../claims/Yin_C_G0928_v2.md#probes), counting collisions with multiplicity.
At \(\ell=2,3\) the powering map on coefficients has components \(x_j^\ell+\ell Q_j(x)\) with integral \(Q_j\).
It fixes residues and gains a digit on congruences modulo \(\ell^u\) for \(u\ge1\) by binomial expansion, also at two.
Starting with the first congruence and iterating \(H_i-1\) times gives [C911 (3)](../../claims/Yin_C_G0911_v1.md#digits) at exponent \(\ell^{H_i-1}\).
The negative of the coefficient just below the leading term is the trace.
The positive representative thus has valuation in \([H_i,2H_i]\) on locally integral input, including \(2H_i\) for the zero class.
The other branch keeps a nonzero rational of negative valuation.

At finite places each original matrix entry occurs to power \(t\) in an extreme column and all symmetric power entries are integral homogeneous expressions of degree \(t\).
This gives exactly v2 (7) with the new \(W_j\).
On integral input \(F_\ell(U)=1\) by disjoint supports and the distinguished unit, and \(F_\ell(C_a)=|u_{ia}|_\ell^t\).
Every selected insertion is nonzero.
Disjoint tags give a maximum at finite places and a factor \(\sqrt m\) in the Euclidean norm.
The normalized weights above each rational place sum to one, including above two in \(\mathbb Q(\mathrm i)\).
This proves (15).
At infinity the distinguished entries and nonzero integral transports ensure \(D_\infty\ge0\).
Finite integrality and \(Y_\infty=0\) give the two positive sums \(D_\infty,0\).

For integral input \(B_{ia}=1\) and \(\prod_\alpha(1+|\alpha|^{s_aH_i})\le2^d e^{s_aH_i\mu}\) bounds both the coefficient sum in absolute values and the value at one in modulus.
The entries of \(V_{ia}\) cost at most twice this, and the column one-norm estimate in v2 (10) follows by multiplying \(t\) linear forms.
Writing \(h=tH_i\), the extra \(t(d+2)\log2+\log(t+1)\le t(d+3)\log2\) costs at most \(0.01h\) by v2 (3).
At \(\mu=1/6\) the two prime coefficients are at most \(7/6+2\log2+0.01\) and \(8/6+2\log3+0.01\), both below \(3.6\).
Hence the maximum entry bound is below \(3h_i=3.75h\) and the local minimum sum is at most \((6\mu+0.01-\log6)h<-(5/8)h=-\zeta h_i\).
The prescribed choices suffice for this upper bound without having to attain each minimum.
The aspect ratio is three, so \(\log3\le n\) completes the probe checks in (8.2)–(8.3).

The earlier stack has at most \(4N\) squared contributions with the distinguished probe counted twice.
The coefficient \(3.6+0.01+5/32\) and \(\tfrac12\log(4N)/(tH_{i-1})\) sum to less than four by the initial threshold.
The other \(m-1\) factors cost at most \(0.04h\) by spacing, and \(\tfrac12\log m\le0.01h\).
The total overhead is at most
\[
  (0.01+5/32+0.01+0.04+0.01)h=0.22625h<0.23h.
\]
Thus the saving exceeds \(0.56h\) even at the upper endpoint since \(\log6-1-0.23>0.56\).

For least denominator \(\ell^J\), the coefficient maximum is multiplicative by reduction of normalized factors over a splitting field.
The root product of local maxima therefore raises to the \(s_aH_i\)-th power.
There is no other denominator prime in the powered coefficients, so \(B_{ia}\) attains \(\ell^{Js_aH_i}\) in local norm.
The earlier stack and the archimedean distinguished insertion have norm at least one.
Away from \(\ell\) the retained rational trace branch is integral too, since its possible denominator is supported at \(\ell\).
Use \(a=\ell\) for \(\ell=2,3\) and \(a=0\) otherwise at this prime.
The \(V_{ia}\) term contributes at least \(6Jh\log\ell\) there, and the two trace costs together are at most \(2h\log6\), counting the coincident prime only once as in v2 (11).
The net coefficient is at least \(\log(16/9)>0\).
This computation concerns the specified rational arrays before clearing the input polynomial's denominator.

For a torsion root, its prime-to-\(\ell\) order survives reduction by the geometric sum test and divides some \(\ell^f-1\) with \(f\le d\).
The two surviving parts have least common multiple the full order.
After recomputing \(L_d\) and the schedule, every \(R_{ia}\) therefore vanishes on cyclotomic padding.
The measure stays fixed.
With \(B_{ia}=1\), both columns of \(V_{ia}\) coincide, so every symmetric power column is the same nonzero vector within that block.
Each difference has rank one and the two lines are independent by their prime blocks.
This gives (1) with \(r\) replaced in the ranks by one, even when the padding changes the reciprocal sign.
It gives no test separating products of nontorsion factors from irreducibles.

### Decoder obstruction and its limits

The modified output alphabet still contains the identity tuple and still uses \(F_{\iota(y_{ju})\delta}\) at symbol \(\delta\).
Neither mixing rows nor normalizing the rational matrices changes these section images.
Thus (8.6) would imply [v13 (8)](../../claims/Yin_C_G0928_v13.md#packets) at the identity tuple, including the target differences.
It acts on the entire indicated sum of subspaces, independently of the transport rows.
The constant test of a central evaluation is one.
Only central monomials survive, costing at most \(L_0qP/s\) per channel.
The integer linear encoding uses Witt addition, so its increment in slot \(j'\) has minimum weight \(p^{j'}\) when nonzero.
Through total weight \(\beta anqP\) at most \(\lfloor\beta n\rfloor\) factors can exceed \(aqP\), even with shared variables.
This gives the required formal jets and target identity with scale \(T=nq\), degree constant \(L_0/s\) and order constant \(\beta a\).

For the torsion-free integral probes, \(\det(u_{ja}V_{ja})=u_{ja}^2 R_{ja}\).
At either prime \(\ell\), each root is a unit with \(L_d\)-th power reducing to one.
The geometric quotient for \(H_j/L_d\) terms reduces to a unit, so \(v_\ell(R_{ja})=c_{\ell a}\) is independent of \(j\).
Consequently \(t(c_{\ell0}-c_{\ell\ell}-2e_{j\ell})\) strictly decreases by spacing.
The alternating tensor raised to power \(t\) has a coefficient one and transforms by the \(t\)-th power of the determinant.
Applying it to two copies of the jet equations and selecting a coordinate nonzero at the target doubles the degree bound and preserves the order.
The separated ratios consequently meet [v12 (1) and (9)](../../claims/Yin_C_G0928_v12.md#recursion) with \(A/\rho=2L_0/(s\beta a)\) once \(\beta anq\ge2\).

The scalar bound uses fixed rational data before the primes, allowing a different unbounded set per target.
In the descent the last target on each component gives a cleared norm of index at least \(\rho TP/2\) by using \(h\) for a constant quotient or a nonzero expression \(h\partial^{[\alpha]}g-g\partial^{[\alpha]}h\) with \(0<\operatorname{wt}(\alpha)\le P\) otherwise.
The bound in v12 (8) thus depends on the ratio and the cover data alone.
The simple fibres allow the next projection on every retained branch, giving the recursion (9).
I checked these premises against the scalar proof and the independent coverage below.
This step uses no common prime set for different targets.

At most \(N_0(f,s,2L_0/(s\beta a))\) targets can satisfy this necessary condition.
For the full all-target requirement one can first fix the tuple bound, then enlarge \(n\) so \(N\) exceeds the maximum of this bound over the allowed \(f\).
This count identifies no particular failing target and gives no exclusion for a list of length at most the bound.
The conclusion uses the actual Witt packets and does not extend by this reasoning to abstract sections or to arbitrary approximate tests.
The source digit parameter \(k\) and the underlying matrix size two play separate roles.

### Source completeness and prior evidence

I found the source identifications adequate for this argument.
The retained [original](../../literature/pdf/Ope26l.pdf#page=1) has SHA-256 `6397398788D164CF8F11348445AFE31452E764741F75AA04069867F339F36DBF`.
I checked the cited packet, Hermite, assembly, placement and test passages above, the Witt conventions on pp. 9–12, the sign encoding on pp. 23–24 and the norm conventions on p. 41.
The [source unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) records limited inspection of §§3–8 and 11–12.
Its summary of matching cannot justify discarding the two residuals or identifying the ideal comparison with an actual restriction.
The original on pp. 54–57 explicitly keeps both errors.
Neither the [v1 distinction](../../claims/Yin_C_G0928_v1.md#scope) nor the [v10 one-sided bound](../../claims/Yin_C_G0928_v10.md#statement) supplies an estimate here.

I compared the independent findings and bindings in [R1672](Yin_R_G1672_v1.md#finding), [R1673](Yin_R_G1673_v1.md#finding), [R1679](Yin_R_G1679_v1.md#finding) and [R1683](Yin_R_G1683_v1.md#finding).
With one final LF before assessment history, the v2 and v3 proof texts reproduce the respective recorded hashes after omitting only the later bold definition labels (two in v2 and one in v3).
The v12 and v13 proof texts through lines 508 and 298 reproduce their reviewed hashes directly.
I used this coverage for unchanged probe facts, the historical extraction, the scalar theorem and the determinant implication at the scopes above.
For attribution of the power congruence and Gauss norm I used the precise Mazur–Petrenko and Faber comparisons in [R1672](Yin_R_G1672_v1.md#sources-and-application-limits).
The new transport and its interactions were checked here.
This finding assumes no external obstruction theorem, geometric functional, uniform complexity as the input degree varies or further application of v14.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v14 statement](../../claims/Yin_C_G0928_v14.md#statement) | All three assertions, (1), quantifiers, reductions, controls and conditional scope. |
| [Finding](#finding) | [v14 inputs](../../claims/Yin_C_G0928_v14.md#inputs) | Actual packet data, section isomorphisms, dimensions, line polynomials and the three source hypotheses. |
| [Finding](#finding) | [v14 discrepancy](../../claims/Yin_C_G0928_v14.md#discrepancy) | (2)–(3), intersection, translation, inversion, matching and repetition. |
| [Finding](#finding) | [v14 height conventions](../../claims/Yin_C_G0928_v14.md#transport-height) | Local norms, height inequalities and weights. |
| [Finding](#finding) | [v14 expansion](../../claims/Yin_C_G0928_v14.md#expansion) | Exact path, length, inverse, height and leakage hypotheses of Lemma 7.1. |
| [Finding](#finding) | [v14 parameters](../../claims/Yin_C_G0928_v14.md#choices) | Constants, thresholds, box counts, digit and sign choices, heights and order of limits. |
| [Finding](#finding) | [v14 initial maps](../../claims/Yin_C_G0928_v14.md#initial) | Translated match, shared ordered input and both estimates in (4). |
| [Finding](#finding) | [v14 interpolation](../../claims/Yin_C_G0928_v14.md#nodes) | All node and block maps, reductions, triangular independence, both losses in (5) and height (6). |
| [Finding](#finding) | [v14 row operations](../../claims/Yin_C_G0928_v14.md#modification) | (7), grouping permutations, translated symbols, fibres and invertibility. |
| [Finding](#finding) | [v14 independence](../../claims/Yin_C_G0928_v14.md#independence) | Singular specialization, all labels and tuples, degree, common value (8) and good primes. |
| [Finding](#finding) | [v14 leakage](../../claims/Yin_C_G0928_v14.md#errors) | (9)–(10), true output sections, cyclic boundary, common kernel, individual ranks and unsplit blocks. |
| [Finding](#finding) | [v14 testing](../../claims/Yin_C_G0928_v14.md#residual) | (11), both cuts for any stack, exact decoder premise, wires and the two terms in (12.5). |
| [Finding](#finding) | [v14 cost](../../claims/Yin_C_G0928_v14.md#height) | (12), all three contributions, growth in the fixed list and primitive scaling. |
| [Finding](#finding) | [v14 placement](../../claims/Yin_C_G0928_v14.md#placement) | Sites and masks in (13), exact finite and complex norms and conversion in (14). |
| [Finding](#finding) | [v14 slices](../../claims/Yin_C_G0928_v14.md#slices) | All ranks in (1), direct sums, padded tags, failure of earlier extraction and enlarged-stack restriction. |
| [Finding](#finding) | [v14 signed sum](../../claims/Yin_C_G0928_v14.md#lehmer) | (15), positive parts, constants for every target and length, source probe bounds and reference value. |
| [Finding](#finding) | [v14 controls](../../claims/Yin_C_G0928_v14.md#controls) | Every single denominator prime, torsion including sign changes, rank substitution and limits. |
| [Finding](#finding) | [v2 conventions](../../claims/Yin_C_G0928_v2.md#statement) | Monic inputs, powers, traces, multiplicities and measure. |
| [Finding](#finding) | [v2 schedule](../../claims/Yin_C_G0928_v2.md#parameters) | (3), residue exponents, spacing and additional thresholds. |
| [Finding](#finding) | [v2 probes](../../claims/Yin_C_G0928_v2.md#probes) | (4), coefficient choices, residue branches, disjoint supports and symmetric powers. |
| [Finding](#finding) | [v2 insertion](../../claims/Yin_C_G0928_v2.md#tensors) | (5), padding, tags and extraction with the transport replaced as specified. |
| [Finding](#finding) | [v2 norms](../../claims/Yin_C_G0928_v2.md#height) | Place conventions, (6)–(9) and trace valuations used with the new integral transports. |
| [Finding](#finding) | [v2 sizes](../../claims/Yin_C_G0928_v2.md#archimedean) | Single-probe estimate (10) and the portable overhead estimates. |
| [Finding](#finding) | [v2 denominator](../../claims/Yin_C_G0928_v2.md#denominator) | Gauss product, (11) and one charge at a selected prime. |
| [Finding](#finding) | [v2 torsion](../../claims/Yin_C_G0928_v2.md#torsion) | Order divisibility, rank, constant valuations and the bound used in the v3 comparison. |
| [Finding](#finding) | [v2 order](../../claims/Yin_C_G0928_v2.md#order) | Digit count, tuple cap, rescaled heights and single-label conditions. |
| [Finding](#finding) | [C911 powering](../../claims/Yin_C_G0911_v1.md#digits) | (3) at the preceding prime power. |
| [Finding](#finding) | [C904 digits](../../claims/Yin_C_G0904_v244.md#digits) | First congruence and local contraction including two. |
| [Finding](#finding) | [C901 product](../../claims/Yin_C_G0901_v315.md#slopes) | Local coefficient maximum of a product only. |
| [Finding](#finding) | [C910 residues](../../claims/Yin_C_G0910_v8.md#finite-primes) | Residue degree and multiplicative exponent only. |
| [Finding](#finding) | [v3 comparison](../../claims/Yin_C_G0928_v3.md#statement) | Earlier four-label extraction and slice convention for the original placement. |
| [Finding](#finding) | [v13 invariant](../../claims/Yin_C_G0928_v13.md#invariant) | Determinant tensor and scalar ratio reduction at underlying size two. |
| [Finding](#finding) | [v13 arithmetic](../../claims/Yin_C_G0928_v13.md#arithmetic) | (6) and strict separation for these integral probes. |
| [Finding](#finding) | [v13 packets](../../claims/Yin_C_G0928_v13.md#packets) | (8)–(10), identity tuple, actual images, jet order and degree. |
| [Finding](#finding) | [v13 scope](../../claims/Yin_C_G0928_v13.md#scope) | Choice of length and restrictions on the decoder exclusion. |
| [Finding](#finding) | [v12 scalar input](../../claims/Yin_C_G0928_v12.md#statement) | (1) with fixed ratios, prefix separation, scale and prime quantifiers. |
| [Finding](#finding) | [v12 count](../../claims/Yin_C_G0928_v12.md#recursion) | Applicability and uniformity of (9) in the determinant argument. |
| [Finding](#finding) | [Ope26l source scope](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Recorded limits, supplemented by direct examination of the original passages specified above. |
| [Finding](#finding) | [Ope26k norms](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Normalized weights, finite and infinite norms only. |
