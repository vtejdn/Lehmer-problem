---
author: Yin
---
# Independent review of recovery and monomial costs in the masked Frobenius packet

<a id="finding"></a>
## Finding on the whole proof

At 2026-12-15T05:26 UTC I found the full argument of [C928 v25](../../claims/Yin_C_G0928_v25.md#statement) sound at its stated scope.
Both menus admit the rational decoder for each target, and the full menu has signed sum at least \(H_i/16>0\).
For the trimmed menu the obstruction concerns a fixed fraction of \(H_i\) as \(R_i\) grows.
The selected-row obstruction has the additional hypotheses of (11).
I found no unresolved mathematical premise or source issue affecting these conclusions.

I reviewed this for Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `7A43CC50E6A21103836E4C342F7CE8509C1BD6B9B04EBE77303B705290CAB039`.
I read the assignment, rules, Task and observation requirement first, then the candidate, the necessary mathematical passages and the coupled test in the allocation.
I formed my first findings before consulting prior review conclusions, then compared the selected dependency findings, bindings and source units and checked the cited originals at the scopes below.
The review covers the text through the limits section before any later decision.

### Construction and recovery

Reciprocity fixes the constant coefficient at one.
Without an interior term the measure is zero, so the first positive index \(j\) is at most \(g\).
The \(X^j\) term of \(Q(X^2)\) vanishes and that of \(Q(X)^2\) is \(2c_j\).
Reversal at \(2d\) therefore gives \(a=2d-j\), and reduction modulo two gives divisibility before taking powers or translating.
The first block saves at least \(r\log 2\) locally.
The companion matrix preserves integrality under powering, and inversion of the root multiset preserves reciprocity with constant one.
Counting every root gives \(n m(P)\) even at collisions.
At first entry into the window, \((n-1)m(P)<u\) and \(m(P)\le u\) give the strict upper endpoint.

Here \(z_i^5=(5b_i)^{k_i}\) cancels the subtracted power exactly, including at \(b_i=0\).
The weaker congruence uses \(b_i^{5^{e_i}}\equiv b_i\bmod 5\).
Thus \(5^{k_i}\le y_i<5^{k_i+1}\) and \(y_i\le 2R_i\), and eventual avoidance follows from the finite root set of \(DQ\).
Neither distinctness nor irreducibility is required for (3).

Translation of the ordinary monomial basis and truncated multiplication give two triangular factors with diagonals \(1\) and \(M(t_i)\).
This verifies \(\det A_i=M(t_i)^c\) in all characteristics, including \(J=0\).
The same minor for each block uses rows present in both menus, and the zero-order column vanishes if its multiplier vanishes at the point.
The three quotients times \(t^K\) have weighted degrees at most \(dr+J,ar+J,(a+d)r+J\).
Consequently coefficient pairing uses all required rows even after trimming and yields \(BS_{i,\ell}=A_i\) simultaneously.
Left multiplication by \(A_*^{-1}\) requires invertibility only at the target and leaves the common value \(A_*^{-1}A_i\) at each label.

The lift extends to all indicated completions.
For one target, \(p\nmid M(t_*)\) suffices even if another label loses rank.
Conversely (3) would give each target block a left inverse, so a bad target is impossible.
Taking the union of exclusions gives the simultaneous prime condition.
At allowed primes the matrices in (3) are constant in the Witt slots, so every translated positive-weight coefficient vanishes, independently of the ordinary Taylor columns.
The degree and energy are zero for nonzero entries.
Tensoring with \(\pi^{\otimes n_0}\) verifies both output equations on the entire tensor space for every mask tuple, hence also on the required subspaces when supplied.
This supplies no sections, transport estimates or extraction of carries.

### Arithmetic information

At \(J\ge d\) the \(I=0\) row in block two gives \(Q(y_i+U_1)^r\) through degree \(d\) on setting \(U_2=0\).
After division by \(Q(y_i)^r\) the root with constant term one is determined successively since the coefficient of each new unknown is \(r\).
The degree-\(d\) coefficient of this root is \(1/Q(y_i)\), so monicity fixes the scale, including over fields with \(rQ(y_i)\ne0\).
The recovered reciprocal list has \(g\) free rational coordinates.
For fixed \(n\), any smaller affine rank on the original rational space leaves a nonzero kernel direction.
Along this line the nonvanishing conditions hold at infinitely many rational points since the powered coefficients are polynomial and the initial values are admissible.
A fixed powered list admits only finitely many root multisets before powering, even with repetitions.
This rules out that factorization without requiring unique inversion or applying the irreducible perturbation theorem to arbitrary \(Q\).

For least denominator \(p^b\) the original coefficient maximum at \(p\) is \(p^b\).
Normalizing by a largest coefficient leaves nonzero reduction, and the residue polynomial ring is a domain.
Multiplication of the linear-factor norms in a splitting field thus gives \(p^{bn}\) for the powered list.
This is recovery from rational data, with no reduction at a pole.
Block three has integral entries including one, so even this full observation cannot force a positive finite-place minimum.

### Signed sums and uniformity

For (6) the zero row index gives all multiplier coefficients through order \(J\), and the other rows use integral combinations of those coefficients alone.
The minimum log norm at \(p\) is therefore \(-\max_\ell v_p(c_\ell)\log p\), including primes common to several blocks.
Each content divides its nonzero constant term, so their least common multiple divides the product of those terms.
In column zero one can take the largest sampled monomial in each block, cancel that block's multiplier against the product bound and estimate only the others by \(A_jR^{\delta_j}\).
This proves all three lines, also for the maximum norm at infinity.
A full weighted set realizes its bound on a maximizing coordinate by the indicated pure power.
For selected sets containing zero the sampled maximum still gives (7) as a necessary condition.
Under the stated degree dominance the lower bound is at least \(-\sum_j\log A_j\), giving the asserted \(o(H)\) obstruction.

Specialization at \(U_2=0\) and the reverse integral substitution of zero constant term preserve the two truncated contents in both directions.
Thus (8) uses the same \(C(t)\) in both menus and \(\lambda\ge0\).
Since \(1+y^2\le(1+y)^2\) and \(1+y\le3R\), the root estimates bound \(\log|Q(y)|\) by \(d\log(3R)+\mu\) and \(\log|D(y)|\) by twice this plus \(\log 2\).
Each full budget leaves at least \(dr\log R\) before the constant losses.
Even at \(d=2,\mu=1\) the displayed numerical comparison follows from \(\mathrm e<3\) and \(2^5 3^{18}<5^{15}\).
Since \(R\ge5^5/2\), the remaining quarter gives \(H_i/16\).

At the trimmed degrees the three losses in (8) are precisely \(r\) times \(x,y',x+y'\).
The coefficient one-norms of \(Q,D\) are at most \(2^d e^\mu,2^{2d+1}e^{2\mu}\) by multiplication and the triangle inequality.
Using \(y\le2R\) at degrees \(d,a\) bounds all three losses above by \(r((4d+1+a)\log 2+3\mu)\le rC_Q\).
This gives (9), the sufficient sign test, (10) and the uniform bound
\[
  \frac{\max(0,-\Sigma_i^{\rm trim})}{H_i}
  \le \frac{(13/2)\log 2+3/2}{4\log R_i}.
\]
It requires no fixed \(r,J,d\) or positive lower bound on \(\mu\).
For \(b_i\ge2\), the strict estimate \(R_i/y_i>2^{k_i}/5\) follows from the upper endpoint for \(y_i\).
The two numerical bounds follow already from \(\mathrm e<11/4\), in particular \(32(11/4)^2<(32/5)^3\).
Together with \(a/d\ge3/2\) they make both losses \(x,y'\) negative.
Outside the sufficient tests the trimmed estimate alone leaves the sign at a bounded radius undecided.

### Selected rows and transport

For irreducible \(Q\), a common root with \(D\) would give \(Q\mid Q(X^2)\).
Iteration on the finite nonzero root set would force every root to be torsion.
Thus the two powered multipliers stay coprime after substitution of \(1+Z^5\) by the polynomial combination, with degrees \(5ar,5dr\).
The listed exclusions preserve the combination, degrees, distinct samples and target units independently of \(G\).

With \(W=1\), columns \((0,b)\) compare the actual translated coefficients through \(J\) of each fixed row polynomial.
The differences are divisible by the product of the pairwise coprime node powers, of degree \(N(J+1)\), even if factorials vanish in the field.
Only the strict inequality in (11) forces identity by this argument.
The target jets \(1,u,\ldots,u^J\) give \(J+1\) independent polynomials, still independent after division by the common product.
Their degree bound must be at least \(J\), giving all three inequalities.
These are integer bounds on the selected exponents even if proved in just one allowed prime field.
As \(R_i=z_i^5\), the actual sampled degrees are \(m_\ell/5\), at least the trimmed budgets plus \(J/5\), proving (12) over the rational data.
This inference requires constant row combinations on that list.

At \(i\ge2\) the separated stack blocks and probe supports ensure \(U\ne0\).
The \(m\) disjoint position tags give the same maximum at finite places and a factor \(\sqrt m\) in the Euclidean norm, including \(m=1\).
Each fixed nonzero rational factor \(U,W_i\) has nonnegative summed log norm by comparison with one nonzero entry and rational factorization.
The weights over each rational place sum to one, and only finitely many primes contribute for the finite menu.
The variable choice therefore costs at least \(\Sigma_i+\tfrac12\log m\).
For the full menu every such common transport therefore fails the negative bound required by Ope26l, Proposition 9.3.

Summing the row counts gives order \((dr+J+1)^2\) since all six budgets are between \(dr\) and \(4dr\).
Division by \(\binom{J+2}{2}\) confirms the aspect ratio and its quadratic growth in \(d\) when \(J\) is comparable to \(r\).
Admissible cyclotomic multiples retain (3).
The result rules out the stated saving for these full packets and a uniform fractional saving in the specified growing-radius regimes.
It leaves other row choices outside (11), variable decoders, other decompositions and the general coupled question open.
It establishes neither alternative of the unrestricted Lehmer contract and supplies no geometric functional lower bound.

### Source completeness and prior evidence

I checked the mask against Ope26t (1.14), (2.5) and the low-digit discussion including (2.9).
The source's powered summand here is \(z_i^5\).
The free-digit rank example and the filtering needed for multiplicity are outside this use.
Ope26l (4.6) and Lemma 4.2 explain the pairing and target normalization.
Here the degree budgets before subtracting multiplier degrees are \((a+2d)r,4dr,4dr\), with \(J\) added separately.
The weighted rows and the exact common product are justified locally.
I checked the comparison with (2.2), (8.6), the norm conventions and the negative hypothesis of Proposition 9.3.
No external obstruction, transport theorem, bridge inequality or residue approximation is assumed, and I did not audit the preprints' general proofs or Lean code.

I compared the prior independent findings below only at the indicated interfaces.
With one final LF the texts before assessment history reproduce the reviewed hashes directly for C910 v16 and C928 v4, v13 and v14.
For C928 v2 and v5 I reproduced the hashes by excluding respectively two and one later standalone bold definition labels from the comparison.
I checked the present passages directly, including the Gauss norm calculation and its attribution in R1672.
The current erratum concerns a torsion-average comparison and a separate padding test, neither used here.
This finding covers no later proof changes and makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v25.md#statement) | Whole claim, quantifiers, both menus, (3) and (4), and the attached tests and limitations. |
| [Finding](#finding) | [Packet](../../claims/Yin_C_G0928_v25.md#packet) | Window, exact degree of the difference, masks, (1)–(2), divisibility, dimensions, norms and normalization. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0928_v25.md#recovery) | All ranks, determinants, (5), completions, necessary and sufficient prime exclusions, formal jets and every packet equation. |
| [Finding](#finding) | [Observation](../../claims/Yin_C_G0928_v25.md#observation) | Recovery at order at least the degree, field condition, affine rank, finite fibres and denominator comparison. |
| [Finding](#finding) | [Radius](../../claims/Yin_C_G0928_v25.md#radius) | General integral samples, weighted maxima, exact contents, (6), necessity in (7) and the small-loss limit. |
| [Finding](#finding) | [Full list](../../claims/Yin_C_G0928_v25.md#height) | Univariate contents, nonnegative correction, (8), both root estimates and the numerical lower bound. |
| [Finding](#finding) | [Trimmed list](../../claims/Yin_C_G0928_v25.md#trimmed) | Actual degrees, (9)–(10), sign conditions, mask digit example and uniform normalized limit. |
| [Finding](#finding) | [Width](../../claims/Yin_C_G0928_v25.md#width) | Fixed line, irreducibility, good reduction, multiplicities, dimension and the transfer from (11) to (12). |
| [Finding](#finding) | [Insertion](../../claims/Yin_C_G0928_v25.md#insertion) | Nonzero stack, every length and place choice, tagged entry norms, rational factors and the failed negative hypothesis. |
| [Finding](#finding) | [C928 v25 source account](../../claims/Yin_C_G0928_v25.md) | Lines 412–433 of the hashed text, covering degree budgets, attribution and comparisons in the Inputs section whose heading duplicates the explicit `#inputs` anchor. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0928_v25.md#limits) | Row counts, aspect ratio, cyclotomic multiples and limits of the obstruction. |
| [Finding](#finding) | [C928 v2 powers](../../claims/Yin_C_G0928_v2.md#statement) | Full monic root multiset and archimedean contribution under positive powers. |
| [Finding](#finding) | [C928 v2 insertion](../../claims/Yin_C_G0928_v2.md#tensors) | Four sites, probe orientation, padding and position tag in (5). |
| [Finding](#finding) | [C928 v2 places](../../claims/Yin_C_G0928_v2.md#height) | Gaussian rational weights, finite maximum and Euclidean entry norm. |
| [Finding](#finding) | [C928 v2 denominator](../../claims/Yin_C_G0928_v2.md#denominator) | Only the powered coefficient maximum at the single denominator prime. |
| [Finding](#finding) | [C901 v315](../../claims/Yin_C_G0901_v315.md#slopes) | Product of local linear-factor norms only. |
| [Finding](#finding) | [C910 v16 domain](../../claims/Yin_C_G0910_v16.md#statement) | Scope of the irreducible perturbation comparison. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal space with endpoints fixed. |
| [Finding](#finding) | [C928 v4 slots](../../claims/Yin_C_G0928_v4.md#witt) | Integral laws, slot weights, integer map and base reduction. |
| [Finding](#finding) | [C928 v4 translation](../../claims/Yin_C_G0928_v4.md#derivatives) | Inclusive formal Witt jets and constants. |
| [Finding](#finding) | [C928 v5 weights](../../claims/Yin_C_G0928_v5.md#counts) | Weight, energy and order of choice of certificate prime. |
| [Finding](#finding) | [C928 v5 noncollision](../../claims/Yin_C_G0928_v5.md#resultant) | Only exclusion of a conjugate square for a nontorsion irreducible unit. |
| [Finding](#finding) | [C928 v13 packets](../../claims/Yin_C_G0928_v13.md#packets) | Domains, projection and (8), compared with all labels and mask tuples. |
| [Finding](#finding) | [C928 v14 scope](../../claims/Yin_C_G0928_v14.md#statement) | Conditional slice separation and absence of a supplied decoder. |
| [Finding](#finding) | [C928 v14 nodes](../../claims/Yin_C_G0928_v14.md#nodes) | Comparison with divisibility at distinct nodes using Taylor coefficients. |
| [Finding](#finding) | [C928 v14 placement](../../claims/Yin_C_G0928_v14.md#placement) | Orientation of transport coordinates and copied masks. |
| [Finding](#finding) | [C928 v14 stack](../../claims/Yin_C_G0928_v14.md#slices) | Earlier blocks, one padded target, placement and insertion formula only. |
| [Finding](#finding) | [C928 v15](../../claims/Yin_C_G0928_v15.md#bases) | Two-basis determinant criterion identified as a comparison only. |
| [Finding](#finding) | [C928 v24](../../claims/Yin_C_G0928_v24.md#data) | Rational frames and their separate cost hypotheses identified as comparison only. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Independent coverage of the affine observation convention. |
| [Finding](#finding) | [R1672 v1](Yin_R_G1672_v1.md#finding) | Independent coverage of powers, places, insertion, coefficient maximum and its attribution. |
| [Finding](#finding) | [R0562 v1429](Yin_R_G0562_v1429.md#finding) | Local product calculation in the slope argument only. |
| [Finding](#finding) | [R1674 v1](Yin_R_G1674_v1.md#finding) | Independent check of integer slots, translations and jets. |
| [Finding](#finding) | [R1675 v1](Yin_R_G1675_v1.md#finding) | Weight conventions and the nontorsion collision argument. |
| [Finding](#finding) | [R1683 v1](Yin_R_G1683_v1.md#finding) | Exact scope of (8), actual packet sections and original decoder requirements. |
| [Finding](#finding) | [R1684 v1](Yin_R_G1684_v1.md#finding) | Node interpolation, placement, stack, conditional transport scope and earlier proof-text comparison. |
| [Finding](#finding) | [Ope26t edition](../literature/Ope26t/readme.md#edition) | December 2026 source identity and pagination. |
| [Finding](#finding) | [Ope26t U001](../literature/Ope26t/Yin_U001.md#ope26t-u001) | Masking outline only, supplemented by the original low-digit discussion. |
| [Finding](#finding) | [Ope26t (1.14)](../../literature/pdf/Ope26t.pdf#page=5) | Pages 5–6, auxiliary prime power and the residue of the first summand. |
| [Finding](#finding) | [Ope26t (2.5)](../../literature/pdf/Ope26t.pdf#page=9) | Pages 9–10, varying digits and the separate rank example. |
| [Finding](#finding) | [Ope26t (2.9)](../../literature/pdf/Ope26t.pdf#page=15) | Pages 15–17, low digit, powered replacement and separate filtering requirement. |
| [Finding](#finding) | [Ope26l edition](../literature/Ope26l/readme.md) | 11 December 2026 source identity and pagination. |
| [Finding](#finding) | [Ope26l U001](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Witt and placewise comparisons, degree-one residue setting and limits of source coverage. |
| [Finding](#finding) | [Ope26l (2.2)](../../literature/pdf/Ope26l.pdf#page=9) | Pages 9–11, probes, integer map, inclusion of the endpoint weight and energy. |
| [Finding](#finding) | [Ope26l (4.6)](../../literature/pdf/Ope26l.pdf#page=19) | Pages 19–22, degree allocation, Taylor coefficients and Lemma 4.2 target normalization. |
| [Finding](#finding) | [Ope26l (8.6)](../../literature/pdf/Ope26l.pdf#page=37) | Pages 37–38, Definition 8.1 and the full decoder domains, separate from discrepancy bounds. |
| [Finding](#finding) | [Ope26l Propositions 9.3–9.4](../../literature/pdf/Ope26l.pdf#page=44) | Pages 44–45, required strict saving and separate scope of residue approximation. |
| [Finding](#finding) | [Ope26k edition](../literature/Ope26k/readme.md) | 9 December 2026 source identity and pagination. |
| [Finding](#finding) | [Ope26k U001](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Normalized weights and entry norms. |
| [Finding](#finding) | [Ope26k bridge](../literature/Ope26k/Yin_U001.md#bridge-inequality) | Separate geometric statement outside the conclusion. |
| [Finding](#finding) | [Ope26k norms](../../literature/pdf/Ope26k.pdf#page=1) | Pages 1 and 6, field, weights, norms and context of Theorem A.1. |
| [Finding](#finding) | [Ope26k Proposition A.12](../../literature/pdf/Ope26k.pdf#page=26) | Pages 26–27, identification of the separate comparison only. |
| [Finding](#finding) | [Fab13b edition](../literature/Fab13b/readme.md#edition) | Faber, Part I, arXiv version 4. |
| [Finding](#finding) | [Fab13b Gauss point](../../literature/pdf/Fab13b.pdf#page=5) | Pages 4–5, sections 2.1–2.2.1, unit-disk multiplicative norm over the completed algebraic closure, for attribution. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope of work only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and limits of partial conclusions. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted integer polynomials and the two completion alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 observation requirement as context only. |
| [Finding](#finding) | [Coupled test](../../strategies/Yin_S_G0017.md#next-step) | Single construction versus the universal pause condition, for scope only. |
