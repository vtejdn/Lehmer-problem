---
author: Yin
---

# Independent review of divisibility per new rank after removal of one complete layer

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T08:34 UTC I completed an independent mathematical review for Yin of [C930 v5](../../claims/Yin_C_G0930_v5.md#statement), lines 5–247, SHA256 `A43F051B634091C3F2DAAFDDC751DAC971D58CE8F853DD3FBF3E132844D37CDF`.
I took no part in proof development and received the fixed candidate and review questions without proposer discussion or a prior verdict.
I formed my findings on the proof and the required dependency arguments before consulting earlier findings.
I checked the required arguments directly in the texts of [C930 v1](../../claims/Yin_C_G0930_v1.md#statement) through line 237 and [C930 v4](../../claims/Yin_C_G0930_v4.md#statement) through line 227.
The former text matches the input hash of [R1696](Yin_R_G1696_v1.md#finding) before the appended assessment, and the latter input has SHA256 `20B0ABE7223AC6FE5241CBBBFCEF3FAF716C1398223E2EEAA7E8E36DF70FFA3C`.

**Verdict.**
I recommend acceptance of (1), \(\mathcal D_+/r=o(d)\) for \(r>0\) after removing one complete layer at fixed \(K\), with the stated uniformity, the zero-rank qualification and the unprojected variant.
I found no missing mathematical premise or unaccounted loss in (2)–(7).
This finding supplies review evidence only.
It selects no assessment and gives no completion finding for the [unrestricted question](../../tasks/Yin_T_G0002_v1.md#contract).

### Inputs and scope of the layers (lines 10–30)

At bounded degree and bounded total measure the coefficient bounds \(\binom d i e^\mu\) give finiteness.
Thus shrinking positive strict records have \(d\to\infty\).
Factorization and first attainment force the positive-measure factor to have full degree.
Below \(\log 2\) in logarithmic measure the nonzero endpoint coefficients have modulus one, and a zero root would lower the degree.
After sign normalization this gives a monic irreducible unit minimum.
Eventually \(e^\mu\) is strictly below the plastic number, so [Smyth, p. 169](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) gives reciprocity.
The roots are nontorsion and hence occur in \(g=d/2\) distinct inverse pairs.

The torsion-quotient classes have common size \(f\).
Their products are conjugate units, distinct even modulo torsion, each a root of unity times the \(f\)-th power of a member.
Their degree is \(d/f\) and their absolute height is \(f\mu/d\), preserving the positive total measure.
Strictness forces \(f=1\).
This checks the descent in [C904 v82](../../claims/Yin_C_G0904_v82.md#records) and [R562 v1725](Yin_R_G0562_v1725.md#finding) using just the [class product](../../claims/Yin_C_G0345_v264.md#labels), independently of the wider claims in C345 v421.
In particular \(h_{\rm abs}(x_i^a)=|a|\mu/d>0\) for the allowed exponents.
An equality between powered entries or their inverses forces equal absolute exponents.
For two labels it then forces a torsion quotient of distinct original roots, and for an entry and its own inverse it forces torsion.
This verifies distinctness for every layer, even with negative and unequal exponents.

For the actual Galois application, the labels are exactly the inverse pairs and the compressed degree is \(d\).
The measure ceiling for [C345 v270](../../claims/Yin_C_G0345_v270.md#partition) can be one independently of \(M\).
Two different labels give independent roots by the same height argument.
Their joint degree in a block is at most \(\min(d^2,2db)\).
The [two-height bound](../literature/AD99/Yin_U001.md#ad99-u001) has exponent \(2(3(3!)^2-2)=212\), giving \(b\gg d/(\log(3d))^{212}\).
I used [R562 v264](Yin_R_G0562_v264.md#finding), [v268](Yin_R_G0562_v268.md#finding) and [v269](Yin_R_G0562_v269.md#finding) for the block bound and the natural action on each minimal block.
The block kernel has projections of index at most \(u!<b!/2\), so its commutator projects onto each \(A_b\).
A diagonal link would identify point stabilizers across blocks by the letter relabeling for \(b\ge9\), producing a block of size between two and \(u\), contrary to the same size bound.
This checks the independent product used from [R562 v270](Yin_R_G0562_v270.md#finding).

For [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles), a lift of a supported three-cycle has fourth power supported on the triple, of order three with positive sign product.
A nonconstant kernel sign on a block gives a double flip by a commutator, hence all localized even masks by conjugation and products.
These correct the two negative image signs when necessary.
Otherwise the kernel signs are constant per block, so supported lifts are unique and the square of the product of lifts of \((1\,2\,i),(1\,2\,j)\) for distinct \(i,j\ge3\) is trivial by its support of size at most four.
Its sign at 1 gives agreement of the transports from 1 to 2, yielding pure even permutations on a canonical half as in [R562 v274](Yin_R_G0562_v274.md#finding).

In the original positions let \(H\) be this supported subgroup.
For the common power tuple \(x^a\), each coset \(\sigma H\) gives the complete layer of \(\sigma(x^a)\), since applying \(\sigma\) entrywise commutes with the specified slot permutations and inversions.
This uses the orientations and blocks of the actual action.
An arbitrary relabeling across blocks would require transporting the blocks for this interpretation.
The estimate itself assumes the stated product of complete orbits on fixed positions and needs no Galois realization of the optional tuples.

### Local quotient and common integral columns (lines 32–95)

Write \(R=\mathcal O_{F,v}\) and \(s=\operatorname{rank}E_0\).
For a local diagonalization \(P E_0 T\) with \(s\) nonzero entries first, the saturated old row span in the coordinates given by right multiplication by \(T\) is \(R^s\oplus0\).
The localized column kernel is \(T(0\oplus R^{N-s})\).
Clearing denominators outside the prime identifies it with the localization of \(\Lambda_0\), which is saturated because its quotient embeds in a torsion-free module.
Thus \(I_+R\) is the order-\(r\) minor ideal of the last \(N-s\) columns of \(E_+T\), by expansion in those kernel coordinates.
Their rank is the stacked rank minus \(s\).
The same diagonalization survives extension of local rings, the valuation normalized by \(\nu_v(p)=1\) restricts unchanged, and the weights above each place sum to its original weight.
No global free basis or index of the unsaturated row module enters.

I checked the common column change in [C930 v4](../../claims/Yin_C_G0930_v4.md#chambers) as follows.
Sorting after perturbation by \(\epsilon\rho\) selects one chamber, with the last sign in type \(D\) fixed by even parity.
The dominant coordinates are integral also on the half-integral coset because the final two coordinates in the weight basis are \(\lambda_{b-1}\pm\lambda_b\).
A dominant coordinate must be at least one when the perturbation there points outwards, and may be zero otherwise.
This gives the unique indexing in (2) of v4.
For \(B_w\prod A_i^{n_i}\), comparison of squared norms after perturbation selects \(w\omega_i\) uniquely in each factor against \(wd_w+\epsilon\rho\).
The largest entries maximize the ordinary sums, the largest absolute entries with matching signs maximize the signed integer sums, and a forced spin sign change costs least at the smallest absolute entry.
The pairwise cross terms simultaneously attain their upper bounds at these choices by weak dominance.
The perturbed squared norm compares squared norm first and scalar product with the perturbing vector second.
Thus the greatest exponent has coefficient one, even for repeated factors.

The coordinate bounds keep all terms in the ordinary box or the centered signed box.
In the latter the parity of the total cost fixes the required lattice coset, so shifting back is integral.
The replacement of \(e_i(X+X^{-1})\) by \(C_i\) has coefficient one on \(e_i\) and coefficients \(\binom{b-r}{(i-r)/2}\) on the lower \(e_r\) of the same parity, by choosing the quadratic terms on unused slots.
The inverse is integral and carries each cost-two factor to a sum of such factors and possibly a constant.
Both substitutions preserve the admissible product spaces.
The tensor product therefore gives one unimodular column change for all layers.
The column change is independent of the transported square roots used to evaluate the centered factors.
Those roots are units since their squares are units, so the centering multipliers \(\prod_i r_i^{-j}\) are row units as well.

All \(B_w\) together span the evaluations on the full orbit by invariance of the \(A_i\) and interpolation at distinct tuples.
In the signed case sufficiently wide centered boxes of even \(j\) contain any prescribed nonnegative exponents.
The orbit and the family both have cardinality \(|W|\), giving independence.
Every cost up to the width minus one occurs with a nonvanishing coefficient row.
For odd unused signed width one spin factor suffices because the sum and difference of the two spin values are nonzero products.
For even unused width or ordinary blocks one may use the constant.
For width \(t\le K\) the signed sum of squared functional values on permutation operators vanishes by transposing two equal ordered letter pairs among \(b>t^2\) slots.
Thus each odd operator lies in the even span over characteristic zero by rational elimination, also for each fixed input mask.
This proves the rank assertion after restriction.
In particular the width-\(t\) factorization through the same \(D_{\ell B}\) prefix of costs at most \(t-1\) forces that prefix to have full column rank.
The coefficients for different widths need not coincide.
This argument uses no modular rank assertion.

The allowed invariant products depend only on \(\mathbf h\).
Padding a list of at most \(j\) generators in each block with blanks gives \(1\le L_{\mathbf h}\le(b+1)^{ju}\), proving (2) since \(u/d=1/(2b)\).
Evaluation now gives (3) with the full tensor of block matrices, using completeness of each layer.

### Removal and rank (lines 95–125)

Over \(F\) a left inverse of the base tensor separates the single equation \(c_{0,\mathbf h}z_w=0\) on the unknown column coordinates \(z_w\) in each group \(w\).
For \(c_{0,\mathbf h,a}\ne0\) the specified differences solve it and have diagonal coefficient \(c_{0,\mathbf h,a}\) in the other \(L_{\mathbf h}-1\) positions.
Mapping them back by the common column change therefore gives integral columns in \(\Lambda_0\) spanning its full field extension.
Their minor ideal is **contained in** \(I_+\), so a valuation upper bound from them suffices even where the chosen coefficient is a nonunit.

In (3) the coefficient at the new column \(i\ne a\) becomes \(c_{0,\mathbf h,a}c_{\ell,\mathbf h,i}-c_{0,\mathbf h,i}c_{\ell,\mathbf h,a}\), as in \(q_{\ell,\mathbf h}\).
For each remaining layer the tensor has a field left inverse, so its row space on these columns is the direct sum over \(w\) of the row lines generated by \(q_{\ell,\mathbf h}\), allowing zero rows.
Summing layers gives \(k_{\mathbf h}\) per \(w\), hence exactly
\[
  r=\sum_{\mathbf h}\left(\prod_B n_{B,h_B}\right)k_{\mathbf h},
  \qquad 0\le k_{\mathbf h}\le\min(m,L_{\mathbf h}-1).
\]
Length one, repeated layers and an empty added list create no spurious rank.
These field inverses never act on the integral row module in the minor estimate.
For each \(\mathbf h\) of positive rank select one nonzero minor \(Q_{\mathbf h}\) and use it for all \(w\) of that cost vector and all places.

### Embedding averages and quantitative loss (lines 127–173)

The degrees \(n_B\) sum to at most \(2g=d\).
Each root contributes at most \(M\mu/d\) on average, including inverses, so the sum of mean log measures is at most \(M\mu\).
For a monic polynomial the circle maximum is at least one by coefficient integration, and its maximizing point is distinct from the roots.
With \(n=n_B,\ k=\lceil\tau n\rceil,\ n'=n+k\), confluence divides out the mutual Vandermonde of the \(k\) approaching nodes.
The order-\(a\) row has entries \(\binom{i}{a}z^{i-a}\) for \(i\ge a\), zero otherwise.
Its norm is at most \(\sqrt{n'}\binom{n'-1}{a}\), and a root \(y\) costs at most \(\sqrt{n'}\max(1,|y|)^{n'-1}\).
The absolute determinant is \(|\iota\operatorname{disc}F_{\ell B}|^{1/2}\exp(kH_{\ell B,\iota})\).
This verifies both the factor \(1/2\) and the absence of a factorial loss.
The [C345 v73 calculation](../../claims/Yin_C_G0345_v73.md#determinant) and [its review](Yin_R_G0562_v73.md#endpoint-height-review) apply here before dropping the discriminant.
Its log can be negative at a particular embedding.
Its mean is nonnegative by the absolute norm of a nonzero algebraic integer.

Since \(n'\le2n\) and \(a\log(en'/a)\) is increasing up to \(k\), the binomial sum divided by \(k\) is at most \(k\log(2e/\tau)\).
Consequently for \(T_*=\max_\ell\sum_B\mathbb E_\iota H_{\ell B,\iota}\) one has
\[
 T_*\le \frac{u\log(4b)+2M\mu}{\tau}
                  +(\tau d+u)\log(2e/\tau).
\]
Divide by \(d\), take the upper limit for fixed \(\tau\), then send \(\tau\) to zero.
This gives \(T_*=o(d)\) uniformly over the allowed lists along each sequence.

The ordinary and signed integer coordinates are coefficients up to sign.
The spin identities give \((S_++S_-)^2=F_{\ell B}(-1)\) and \((S_+-S_-)^2=(-1)^b F_{\ell B}(1)\) in a signed block.
Taking half the sum or difference bounds each spin modulus by \(\exp(H_{\ell B,\iota}/2)\).
The mean positive log of the maximum entry is thus at most \(jT_*\) for \(c\) and \(2jT_*+\log 2\) for \(q\).
Hadamard on the fixed selected rows gives
\[
 \mathbb E_\iota\log|\det\iota Q_{\mathbf h}|
 \le k_{\mathbf h}\left(2jT_*+\log 2+\tfrac12ju\log(b+1)\right).
\]
This proves (5) with no maximum over the layer list inside the expectation.
The [full rational coefficient comparison](../../claims/Yin_C_G0929_v2.md#height) supplies no premise about these block polynomials.

### Prefix ideals and exact costs (lines 175–205)

At each finite place, use only row swaps and subtraction of integral multiples on \(D_{\ell B}\), keeping the cost order of its columns.
The least-valuation nonzero candidate divides every entry still to clear in that column.
Full column rank ensures existence at each step, and all later operations leave the earlier pivots in place.
For a prefix of \(R_h=H_b^W(h+1)\) columns only the first \(R_h\) rows can give a nonzero maximal minor after reduction.
The prefix ideal is preserved in both directions by invertibility, so its valuation is the sum of those pivot valuations.
The width-\((h+1)\) evaluation on the same orbit factors, up to unit rows and unimodular columns, as the prefix times an integral matrix of invariant values.
Its rank is \(R_h\).
Cauchy–Binet puts its order-\(R_h\) ideal inside the prefix ideal.
Thus the **raw evaluation** gives an upper bound on the prefix loss.

For \(h\ge1\) set \(t=h+1,\ N_t=t^b,\ A_{\ell B}=\sum_{i\in B}h_{\rm abs}(y_{\ell i})\).
I checked the following features of [C930 v1, (2)–(6)](../../claims/Yin_C_G0930_v1.md#parity) for this use.

* The pure even rows occur with the empty mask.
  Clearing the rational operator relation on \(t^2+1\) slots once and extending it by the identity costs a fixed \(C_t\) for the block, including arbitrary placements.
  In a \(t\)-packet alternation gives the Vandermonde times the alternating tensor.
  In a \((t+1)\)-packet the ratio of the full Vandermonde to the one omitting the reserved node cancels every interpolation denominator for \(t\) nodes.
  Hence the constructed standard spanning rows times a common scalar \(D\) belong to the integral row module, including at the bad primes.
  The pair probability is at most \(t/(b-1)\) and each nonzero difference has nonnegative mean log.
  Applying the row norm bound to the full Vandermonde gives one partition with
  \[
    \mathbb E_\iota\log|\iota D|
      \le \log C_t+\frac{tb}{2(b-1)}\log b+tA_{\ell B}.
  \]
* Choose \(s'\equiv b\bmod t\) in \([b^{4/5},2b^{4/5}]\) and \(p'=(b-s')/t\), so eventually \(s'\le p'\).
  For \(p'\) disjoint decreasing groups, the corresponding alternating row has its good word uniquely greatest with coefficient one up to sign.
  The greedy count reaching letter \(a\) is the minimum over cut positions of the count reaching \(a+1\) before the cut plus the number of \(a\)'s after it, by the one-letter update.
  Iteration gives the minimum over weak interval cuts, each of which hits every complete group.
  For a bad word delete the fewer than \(p'\) counted positions of a minimizing cut.
  No complete decreasing group remains, so endpoint lengths split the rest into at most \(t-1\) weakly increasing classes.
  The sum of distinct rearrangements within classes has the original word uniquely least.
  For each alternating row one group misses all deletions and contains two slots in one class.
  Their transposition fixes the sum and negates that row, so the pairing vanishes.
  Hence good coordinate columns and these zero-one columns form an integral triangular basis, and the latter span the full annihilator over \(F\).
* For a fixed cut the matching count is binomial with parameters \(b,1/t\).
  The exponential moment at \(-s'/b\) gives the upper bound \(\exp(-(s')^2/(2tb))\) for fewer than \(p'\) matches.
  Thus the good dimension \(r_*\) satisfies
  \[
     1-r_*/N_t\le\delta_t=(b+1)^{t-1}\exp(-b^{3/5}/(2t)).
  \]
  Pairing with the annihilator has rank \(k'=R_h-r_*\) on the raw rows because their span contains the good subspace.
  A nonzero complementary minor of order \(k'\) completes the scaled triangular determinant with multiplier \(D^{r_*}\), using the empty minor for \(k'=0\).
  The raw entry maximum has mean positive log at most \(2h A_{\ell B}\), since at every embedding the log is bounded by \(h\sum_{i\in B}\big|\log|\iota y_{\ell i}|\big|\) and each unit has mean log zero.
  Each complementary entry sums at most \(N_t\) entries.

Dividing the resulting determinant bound by \(R_h\) gives at most
\[
 \log C_t+\frac{tb}{2(b-1)}\log b+t A_{\ell B}
 +\frac{\delta_t}{1-\delta_t}
       \left(2h A_{\ell B}+\tfrac32 b\log t\right).
\]
Here \(k'/R_h\le\delta_t/(1-\delta_t)\) and \(k'\le N_t\).
In particular \(b\delta_t\to0\) for all these finitely many widths.
The series for the ordinary boxes divides the exact-cost numerator by \((1-z)^{b+1}\), and the signed one by \((1-z)^2(1-z^2)^{b-1}\), including the even unused width.
Thus both \(R_h\) and \(n_{B,h}=R_h-R_{h-1}\) equal \(t^b+O_K((b+1)^h h^b)\) for \(h\ge1\).
Their ratio tends to one uniformly in the finite set of costs and block types.
At \(h=0\) both counts are one and the constant pivot is a unit.
Discarding the lower costs by nonnegativity proves (6).

### Assembly and limits (lines 207–247)

Use the common column change and the unit row scalings, evaluate on the integral difference columns, then apply the tensor of the local block row operations to **all** rows within each remaining layer.
Selecting rows first would not justify those operations.
The transformed entries still have the same \(q_{\ell,\mathbf h}\) for each column group because the coefficient row is constant within the layer.
After discarding the extra zero rows, a row tuple later than a column tuple has a zero at the first differing block in the tensor product.
Select the transformed rows \((\ell,w)\) with \(\ell\in J_{\mathbf h}\) and columns \((w,i)\) with \(i\in I_{\mathbf h}\).
Even if a layer is used many times, the pairs \((\ell,w)\) are distinct.
Equation (4) gives \(r\) on each side.
Each diagonal block is \(Q_{\mathbf h}\) with row \(\ell\) multiplied by the product of the corresponding block pivots.
All factors are nonzero.

Expansion in the original rows puts this determinant in \(I_+R\).
The local choices may vary because each determinant bounds the minimum valuation there.
There are \(n_{\mathbf h}\) copies of \(\det Q_{\mathbf h}\), and each fixed block index occurs \(n_{\mathbf h}/n_{B,h_B}\) times for each chosen layer.
These are exactly the multiplicities in (7).
For \(v\mid p\), \(w_v\nu_v=f_v\operatorname{ord}_v/[F:\mathbb Q]\) with \(f_v\) the residue degree.
Consequently the weighted log sum for a fixed nonzero integral determinant equals its mean log absolute value over embeddings, counting both members of a complex pair.
This applies to \(Q_{\mathbf h}\) before summing the strata.
For the pivots, (6) cancels the block denominator, and for each chosen layer \(\sum_B A_{\ell B}\le gM\mu/d=M\mu/2\).
Since \(|J_{\mathbf h}|=k_{\mathbf h}\), summing and dividing by \(\sum_{\mathbf h}n_{\mathbf h}k_{\mathbf h}=r>0\) gives
\[
 \frac{\mathcal D_+}{r}
 \le 2jT_*+\log 2+\tfrac12ju\log(b+1)
             +O_K\big(u\log(3b)+M\mu\big)=o(d).
\]
No factor counting strata, layers or the ratio \(N/r\) remains.
Uniformity is along the stated sequences with \(M\mu=o(d)\), without imposing a common rate on that hypothesis.

For \(r=0\) all evaluations on the kernel vanish.
For the unprojected stack use all layers with \(q=c\), omitting the differences and using the rank of that stack throughout.
The same proof works with \(jT_*\) in place of \(2jT_*+\log 2\).
Neither calculation controls a specified individual minor.
Removing several old layers could require minors of their invariant matrix of growing order, with the corresponding number of row heights per annihilating column.
There is no uniform saving proved here for that quotient, arbitrary deletion of rows, growing \(K\), or the unrestricted Mahler gap.

### Source completeness and depth

I found the inputs sufficient at the stated scopes.
I accept the record threshold and the two-height input at statement and application depth using the cited source units and the primary-source checks in [R1696](Yin_R_G1696_v1.md#finding).
I matched [Smy08, (3)–(5)](../literature/Smy08/Yin_U001.md#smy08-height-normalization) and [Xia24, §2.1](../literature/Xia24/Yin_U001.md#almost) for the height and place conventions only.
For the v1 proof I used the same recorded identifications of [finite interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012), Greene–Kleitman Theorem 3.5 at chain parameter \(t-1\), and [Mahler, Lemma 1, p. 257](../../literature/pdf/Mah64--reprint.pdf#page=2) for the complex determinant bound applied to rows by transposition.
I did not re-audit the underlying external proofs or the full classification theory behind the block results.

For the classical steps implicit in v5, I checked [Stanley, Theorem 2.1(4), p. 2](https://math.mit.edu/~rstan/papers/snf_survey.pdf#page=2) for rectangular diagonalization over the local principal ideal domain and [Stacks, 0F0K](https://stacks.math.columbia.edu/tag/0F0K) for Cauchy–Binet after selecting square minor positions.
[Krattenthaler, arXiv:math/9902004v3, Theorem 20, (3.1), pp. 26–27](https://arxiv.org/pdf/math/9902004#page=26) gives the confluent determinant after transposition with multiplicities \(1,\ldots,1,k\) and division by \(\prod_{a=0}^{k-1}a!\).
These identifications supplement the local calculations.

I checked the [v4 attributions](../../claims/Yin_C_G0930_v4.md#sources) against [Adin–Brenti–Roichman, Claim 3.1, Corollary 3.4 and Lemma 3.5, pp. 15–19](https://arxiv.org/pdf/math/0112073v2#page=15) for descent exponents and integral straightening and [Ram, Theorem 1.17, p. 7](https://arxiv.org/pdf/math/0401329v2#page=7) for the weight-lattice monomials with the index inverted.
[Szendrői, Theorem 3.2](https://arxiv.org/pdf/2602.15017v1#page=6) and [Example 5.6](https://arxiv.org/pdf/2602.15017v1#page=16) concern a complex deformation and the descent and major index gradings.
These comparisons supply neither the integral box filtration nor a rank assertion for the present arbitrary tuples.
I relied on the local triangular and orbit arguments for both.
No finite-field computation, novelty claim or proof-assistant verification is part of this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v5 statement](../../claims/Yin_C_G0930_v5.md#statement) | Entire claim (1), uniformity, zero rank, unprojected variant and qualifications. |
| [Finding](#finding) | [Complete layers](../../claims/Yin_C_G0930_v5.md#layers) | Strict records, signed powers, distinctness, fixed product actions, even restrictions and common-power cosets. |
| [Finding](#finding) | [Quotient](../../claims/Yin_C_G0930_v5.md#quotient) | Saturation, rank difference, localized ideal, field extension and all cases of the conclusion. |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0930_v5.md#factor) | Common integral columns, width prefixes, nonvanishing, length and tensor factorization (2)–(3). |
| [Finding](#finding) | [Differences](../../claims/Yin_C_G0930_v5.md#differences) | Field basis inside the kernel, ideal direction, exact rank (4) and fixed coefficient minors. |
| [Finding](#finding) | [Heights](../../claims/Yin_C_G0930_v5.md#heights) | Algebraic discriminant, embedding average, both endpoint signs and uniform bound (5). |
| [Finding](#finding) | [Pivots](../../claims/Yin_C_G0930_v5.md#pivots) | Ordered integral elimination, prefix ideals, block losses and exact-cost estimate (6). |
| [Finding](#finding) | [Assembly](../../claims/Yin_C_G0930_v5.md#assembly) | Order of row operations and selection, triangular determinant, (7), valuation weights and total loss. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0930_v5.md#limits) | One complete old layer, possible growing cost of many layers and distinction from selected minors and the gap. |
| [Finding](#finding) | [C930 v1 statement](../../claims/Yin_C_G0930_v1.md#statement) | Near-full rank comparison and finite common-minor input at one block. |
| [Finding](#finding) | [Original data](../../claims/Yin_C_G0930_v1.md#data) | First attainment, reciprocal unit minimum, representatives, box and power convention. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Normalized finite content, unit scalings, extension and absolute heights. |
| [Finding](#finding) | [Root action](../../claims/Yin_C_G0930_v1.md#action) | Actual block positions, chosen orientations, pure even permutations and even masks. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Paired-letter cancellation, rational span and fixed clearing integer at each required width. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_G0930_v1.md#packets) | Integral alternation and interpolation at distinct units. |
| [Finding](#finding) | [Alternating space](../../claims/Yin_C_G0930_v1.md#space) | Common multiple in the integral row module of a single block. |
| [Finding](#finding) | [Packet cost](../../claims/Yin_C_G0930_v1.md#cost) | Fixed partition and normalized norm in v1 (4). |
| [Finding](#finding) | [Word bases](../../claims/Yin_C_G0930_v1.md#words) | Integral triangular changes, full annihilator and missing fraction in v1 (5). |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0930_v1.md#minor) | Finite v1 (6) at the actual rank with all additional block rows integral. |
| [Finding](#finding) | [C930 v4 statement](../../claims/Yin_C_G0930_v4.md#statement) | Both cumulative formulas, exact costs, uniform ratios and restriction in the required widths. |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0930_v4.md#orbits) | Ordinary and even inversion groups, distinctness and characteristic zero. |
| [Finding](#finding) | [Chambers](../../claims/Yin_C_G0930_v4.md#chambers) | Perturbed indexing, integer and half-integer coordinates and costs. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0930_v4.md#basis) | Unique greatest term, parity, box bounds and integral inverse. |
| [Finding](#finding) | [Orbit evaluation](../../claims/Yin_C_G0930_v4.md#evaluation) | Coherent lifts, interpolation, spin values, unused width and generating series. |
| [Finding](#finding) | [Restriction](../../claims/Yin_C_G0930_v4.md#restriction) | Even permutations for each fixed allowed mask. |
| [Finding](#finding) | [Invariant coordinates](../../claims/Yin_C_G0930_v4.md#invariants) | Triangular coefficient substitution and preservation of product spaces. |
| [Finding](#finding) | [Basis sources](../../claims/Yin_C_G0930_v4.md#sources) | Identification and comparison only. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Degree drop excluding any torsion quotient on the original records. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | Confluence, divided derivatives and row bounds before estimating the discriminant. |
| [Finding](#finding) | [C901 v80](../../claims/Yin_C_G0901_v80.md#statement) | Strict degree record definition. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Finiteness, first attainment and reciprocal unit reduction only. |
| [Finding](#finding) | [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) | Unit fiber norm and height scaling only. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product, preservation of measure and inverse pairs. |
| [Finding](#finding) | [C345 v264 block](../../claims/Yin_C_G0345_v264.md#block) | Pair degree, independent heights and size exponent. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, equal blocks and independent alternating actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Scope of primitive alternatives, block kernel and absence of linked factors. |
| [Finding](#finding) | [C345 v274 statement](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal input and two alternatives for the supported action. |
| [Finding](#finding) | [C345 v274 cycles](../../claims/Yin_C_G0345_v274.md#cycles) | Supported lifts in both cases on the actual roots. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic threshold for reciprocity. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute logarithmic height of units. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Local degree weights only. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent labels and absolute joint degree. |
