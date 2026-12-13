---
author: Yin
---

# Independent review of common divisors of monomial evaluation minors

<a id="finding"></a>
## Whole-proof finding

At 2026-12-13T08:21 UTC I independently reviewed for Yin the entire [C930 v1 candidate](../../claims/Yin_C_G0930_v1.md#statement), lines 5–237, SHA-256 `34B0B4143105F96E8E584E174270279BEAE606EBAEE7B996A26B29D4AF2EF6F5`.
I was outside proof development and received the fixed input and review questions without proposer discussion, development notes or a prior verdict.
I formed my findings from the statement, argument and mathematical inputs before consulting the earlier project reviews cited below.

**Mathematical verdict.**
I find (1), the finite estimates (2)–(6) and the stated variants valid at their specified scopes.
I recommend acceptance of this proof for the common maximal-minor ideal, subject to the distinctions below.
This finding makes no assessment selection and covers neither a later proof version nor completion of Lehmer's problem.

### Strict records and actual roots (lines 10–35 and 68–79)

The [common question](../../tasks/Yin_T_G0002_v1.md#contract) and [Yin's individual question](../../tasks/Yin_T_G0001_v1.md#contract) agree here since content greater than one costs at least \(\log 2\).
Under a degree and measure ceiling, \(|a_j|\le\binom{d}{j}e^\mu\) gives finiteness.
The constant polynomial \(2\) gives a common log measure ceiling \(\log 2\) for finding the minima, hence attainment at each degree bound and strict drops at unbounded degrees if the infimum is zero.
Finiteness also forces \(d\to\infty\) along any such shrinking records.
A positive-measure irreducible factor must carry the minimum and have the whole degree by first attainment.
After removal of sign, both endpoint moduli are one eventually, since a zero root would lower degree and each nonzero endpoint modulus is at most \(e^\mu<2\).
The unit is nontorsion, and \(e^\mu\) is eventually below the real root greater than one of \(X^3-X-1\).
Thus Smyth applies to this algebraic integer distinct from \(0,1\).
Reciprocity and exclusion of \(\pm1\) give \(d=2g\).
I checked the same reduction against [R562 v1139](Yin_R_G0562_v1139.md#finding) and [v1223](Yin_R_G0562_v1223.md#finding) only at the record interfaces.

Torsion-quotient classes have common size \(f\) by transitivity.
A class product is a unit equal to a root of unity times the \(f\)-th power of a member.
Different classes give distinct products even modulo torsion, so the orbit has size \(d/f\), the height is \(f\mu/d\), and the total measure is exactly \(\mu>0\).
Thus \(f=1\).
This verifies the descent used from C904 v82 and agrees with [R562 v1725](Yin_R_G0562_v1725.md#finding), including its [norm input](../../claims/Yin_C_G0345_v421.md#norm).
The latter version's [full submission](../../claims/Yin_C_G0345_v421.md#decision-all-exponents-count-submitted) is open.
Only the fiber calculation is needed and it is also proved in [C345 v264](../../claims/Yin_C_G0345_v264.md#labels) with [independent coverage](Yin_R_G0562_v264.md#finding).
If two roots have torsion product, one has torsion quotient with the inverse of the other, so the labels are precisely the actual inverse pairs.

The compressed degree is therefore \(d\), the label count \(g\), and the fixed measure ceiling in C345 v270 can be one regardless of the power bound \(M\).
The exponent \(212=2(3(3!)^2-2)\) comes from [AD99, Theorem 1.6](../literature/AD99/Yin_U001.md#ad99-u001).
Two different labels give independent roots since a power relation forces equal absolute exponents by equality of their positive heights.
In a block their joint degree is at most \(2db\) and at most \(d^2\), so the height product \((\mu/d)^2\) gives \(b\gg d/(\log(3d))^{212}\).
The minimal blocks therefore have \(u=g/b\ll(\log(3d))^{212}\), with \(b\ge9\) and \(b>u+2\) eventually.

The [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) concern the same minimal blocks and leave natural \(A_b\) or \(S_b\) actions.
I used [R562 v268](Yin_R_G0562_v268.md#finding) and [v269](Yin_R_G0562_v269.md#finding) for these upstream results.
I checked the independence step of C345 v270 against [R562 v270](Yin_R_G0562_v270.md#finding).
The block kernel projects normally with index at most \(u!<b!/2\), so its commutator projects onto each \(A_b\).
A diagonal link in the [subdirect decomposition](../../claims/Yin_C_G0345_v268.md#normal) would identify point stabilizers across linked blocks by the letter relabeling proved for \(b\ge9\).
Their equality classes would be blocks of size between two and \(u\), violating the same size bound.
Thus the product acts independently on the labels, including the one-block case.

When every sign in the kernel is constant on each block, two supported lifts of a three-cycle coincide because their quotient is a kernel sign supported on at most three pairs.
As in [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles), the square of the product of the supported lifts of \((1\,2\,i),(1\,2\,j)\) for \(i\ne j\) is likewise trivial because it is a kernel sign supported on at most four pairs.
Its sign at 1 is the product of the two signs on \(1\to2\), giving consistent transport and pure permutations on either canonical half.
Otherwise commuting a nonconstant kernel sign with a suitable lifted three-cycle gives a supported double flip, and conjugation supplies all double flips in each block.
For any lift \(h\) of a supported three-cycle, \(h^6=1\), so \(h^4\) has order three, projects to that cycle and kills signs on fixed pairs.
The three edge signs multiply to one, and flipping the two negative image coordinates when present makes the action pure.
These generators fix all other roots and give the required product in \(G\), as also checked against [R562 v274](Yin_R_G0562_v274.md#finding).
The [parallel construction in C929 v1](../../claims/Yin_C_G0929_v1.md#blocks) is a comparison only.
No multiplicative basis of the unit group or Galois realization of arbitrary powers or odd permutations is required.

For reversal \(J\) of the \(K\) coordinates, \(a_K(z^{-1})=z^{1-K}a_K(z)J\).
Line 79 applies to the same **slot** throughout all rows.
For optional rows, replacing a base representative while freezing every \(\pi,m_i\) could instead change different slots in different rows.
A consistent slot reversal remains allowed by the signed exponents, and the proof works directly for every permitted optional list.

### From even rows to the common integral scalar (lines 81–159)

Expanding the square in (2) fixes two source words for each pair of matrix entries.
When \(n>K^2\), two positions have the same ordered pair of letters.
Precomposition by their transposition pairs equal terms with opposite parity even when the prescribed images are incompatible.
For a functional vanishing on the even operators, (2) forces the sum of squared moduli over the odd operators to vanish.
Separation in the finite-dimensional matrix space puts every odd operator in the complex even span.
The integer coefficient matrix and right side of the linear system give the same consistency over \(\mathbb Q\) by elimination.
At \(n=K^2+1\) clear denominators for just one transposition.
Tensor with identities, multiply by an even operator to reach any odd permutation, and use the same integer \(C_K\) trivially for even ones.
Tensoring over blocks gives the common multiplier \(C_K^u\) for each term of any integral combination.
No inversion of \(C_K\) modulo primes occurs.

The interval for \(s\) eventually contains a representative of \(b\bmod K\), and \((K+1)s\le b\) eventually ensures \(s\le t\).
The sizes total \(K(t-s)+(K+1)s=b\).
On \(K\) slots each coefficient of the alternation is a determinant of powers, zero for repeated exponents and otherwise the signed Vandermonde, with no factorial.
On \(K+1\) slots, extracting the coefficient of \(X^{a-1}\) in interpolation of \(X^\ell\) at the \(K\) distinct nodes gives \(\delta_{a-1,\ell}\) for \(0\le\ell<K\).
For \(j\in J\), the ratio \(\Delta(A)/\Delta(A\setminus\{j\})\) cancels every denominator and leaves up to sign the extra factor \(y_j-y_i\) for the single \(i\in A\setminus J\).
All remaining coefficients lie in \(\mathcal O_F\), even at primes where nodes coincide on reduction.
Tensor products and placements merely select permutations of the original list of values within each block.
This proves (3) for the standard-basis spanning rows of line 134 and their integral span.
Arbitrary field coefficients in the definition of \(W\) are used only for the vector space.
The nonzero scalar \(D\) gives \(W\) inside the characteristic-zero row space.

For a nonzero algebraic integer the normalized log absolute norm is nonnegative, even though an individual embedding can give a negative logarithm.
Conditional on the packet size of one label, another specified label joins it with probability at most \(K/(b-1)\).
At each embedding the full Vandermonde row lengths are at most \(\sqrt b\max(1,|\iota y_i|)^{b-1}\).
By additivity over pairs, multiplying each block's averaged log determinant bound by \(K/(b-1)\) and adding \(u\log C_K\) bounds the expected cost by
\[
 u\log C_K+\frac{Kub}{2(b-1)}\log b+K\sum_i h(y_i).
\]
Thus one partition realizes (4) simultaneously for the total norm cost, without choosing different determinants at different places.

### Pivots, annihilators and the deficit (lines 161–203)

On disjoint selected groups the decreasing assignment uniquely maximizes the word lexicographically, including for interlaced groups.
The first changed slot decreases, and the leading coefficient can be made one by a sign.
Thus good rows restricted to good columns have determinant one.

The scan keeps \(L_{a+1}-L_a\) groups ready to accept \(a\).
Starting with zero counts, the minimum in line 175 updates by taking the lesser of the new \(L_{a+1}\) and the old minimum plus the indicator of \(a\).
A new \(a\) cannot also create a new \(a+1\), so this is the exact greedy recursion.
Expanding it produces all weak cuts into the \(K\) intervals.
A group missing each counted letter so far must have advanced past each corresponding right endpoint, which is impossible after the last interval.
Disjoint groups meet distinct counted positions, so every cut bounds the packing size from above and the greedy count attains the minimum.

For a bad word delete the counted positions of a minimizing cut.
Fewer than \(t\) are deleted and no decreasing group survives.
The longest decreasing lengths ending at the remaining positions are at most \(K-1\).
Equal lengths give weakly increasing letters since a drop extends the earlier subsequence.
Summing **distinct** rearrangements within these classes gives a zero-one column with the original word uniquely least.
Among any \(t\) disjoint alternating groups one misses all deleted slots, hence has two positions in one class.
Their transposition fixes this column and negates the row, so the pairing vanishes.
With the good coordinate columns these columns are unitriangular in word order.
This gives the reverse dimension bound and an integral basis change.
Its tensor product has \(r_*\) good product columns with unit triangular pairing and \(N-r_*\) independent zero-one columns annihilating \(W\), hence the full annihilator over \(F\).

For a fixed cut each independent letter matches one prescribed symbol with probability \(1/K\), including when some intervals are empty.
For the count \(X\) and \(z=s/b\), the exponential moment gives
\[
 \Pr(X<t)\le e^{zt}\big(1+(e^{-z}-1)/K\big)^b
 \le \exp\big((-zs+bz^2/2)/K\big)=e^{-s^2/(2Kb)}.
\]
There are at most \((b+1)^{K-1}\) weak cuts.
Taking the union over cuts and blocks proves (5) with no independence assumption on the cut events.

### Maximal minors, all primes and limits (lines 37–63 and 205–237)

For \(v\mid p\), \(w_v\nu_v(I)=f_v\operatorname{ord}_v(I)/[F:\mathbb Q]\).
Thus the finite sum is the stated normalized logarithm of the ideal norm including all prime powers and ramification.
Extending scalars preserves the rank, extends the ideal of minors and leaves \(\nu_v\) unchanged on the original field, with the extending weights summing to \(w_v\).
Each row unit scales each affected minor by a unit.

Let \(V\) be the row space.
Pairing \(V\) with the complementary columns has kernel \(V\cap(W^\perp)^\perp=W\), so the evaluation on actual rows has rank \(k=R-r_*\).
A nonzero \(k\)-minor selects \(B_0\).
Prepending the scaled good rows and good coordinate columns gives the nonzero determinant \(\pm D^{r_*}\det B_0\), including \(\det B_0=1\) if \(k=0\).
Both changes use integral combinations, so expansion in rows and columns places the determinant in \(I_R(E)\).
Its principal ideal is contained in \(I_R(E)\), giving an **upper** bound for \(\mathcal D(E)\).
Each entry of \(B_0\) sums at most \(N\) entries and for \(k>0\) the row norm adds a factor \(\sqrt k\).
Taking the embedding average yields (6) with exactly \(k(H+\log N+\tfrac12\log\max(1,k))\) beyond \(r_*\lambda_F(D)\).
This finite argument permits arbitrary remaining integral rows, with their actual \(H\).

Each representative has height \(\mu/d\), hence \(K\sum_i h(y_i)=K\mu/2\) in (4).
Every embedding takes the selected roots to one root of each inverse pair.
The absolute values of the logarithms of their moduli sum to \(\mu\), also for conjugated Galois rows.
Permuting once and allowing signed powers of magnitude at most \(M\) therefore bounds \(H\) by \((K-1)M\mu\) pointwise before averaging, independently of the size of the finite list.
In particular \(M=O(d)\) suffices when \(\mu\to0\).

Put \(\delta=u(b+1)^{K-1}e^{-s^2/(2Kb)}\).
Then \(0\le1-R/N\le\delta\), and eventually \(k/R\le\delta/(1-\delta)\).
One can take \(c_K=1/(2K)\) in (1) with the specified interval for \(s\), or \(a^2/(2K)\) for a fixed lower comparison \(s\ge a b^{4/5}\).
Since \(b=d/(2u)\gg d/(\log(3d))^{212}\) and \(K\) is fixed, \(d\delta\to0\).
Thus the remainder per rank is at most
\[
 \frac{\delta}{1-\delta}\big((K-1)M\mu+\tfrac32\log N\big)=o(1)
\]
using \(k\le N\), \(\log N=(d/2)\log K\) and \(M\mu=o(d)\).
The remaining bound from (4) is \(O_K(u\log(3b)+\mu)=o(d)\).
This gives no uniformity for growing \(K\).

With fixed paired slots \((z_i,z_i^{-1})\), multiplying a row by \(\prod_i z_i^{K-1}\) shifts all differences to \(0,\ldots,2K-2\).
All shifted exponents occur, giving precisely width \(2K-1\).
Deleting repeated columns preserves the rank and the ideal because minors using two copies vanish and every other minor agrees up to sign with a retained one.
For the separate full \(d\)-variable orbit, inclusion of all permutations supplies the one-block even rows directly, with \(N=K^d\), \(\sum h(y_i)=\mu\) and \(H\le(K-1)\mu\) for the permutation rows.
These full permutations need not lie in \(G\).
The obstruction concerns the common divisor of all maximal minors.
It neither bounds an individually prescribed minor by (1) nor transfers that estimate to arbitrary row deletions or quotients by an earlier orbit.
It assumes no sparsity and resolves neither alternative of the unrestricted gap question.

### Source completeness

I checked [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1), [Smy08, p. 323, (3)–(5)](../../literature/pdf/Smy08.pdf#page=2) and [Xia24, arXiv v3, §2.1, p. 7](../../literature/pdf/Xia24--arxiv-v3.pdf#page=7) against the cited source units.
The strict threshold concerns multiplicative measure, the height divides the total logarithmic measure by the degree, and Xiao incorporates the local degree weight in the absolute value.
Counting conjugate embeddings separately supplies the complex weight two.
I also checked [AD99, p. 148, Theorem 1.6](../../literature/pdf/AD99--published.pdf#page=4) for the joint absolute degree and the product exponent.
I accept these inputs at statement and application depth.
I did not re-audit their original proofs or the entire classification and height theory underlying the reviewed block results.

The candidate leaves the following classical identifications implicit.
These are attribution details to retain with the proof, with no unresolved mathematical premise.

* Lines 122–127 use [finite Lagrange interpolation, DLMF 3.3.1–3.3.2](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) with \(n=K-1\).
  The recorded complex-node statement applies after embedding \(F\), and injectivity gives the identities in \(F\).
  The integral cancellation is local.
* For lines 149–153 and 216–221 I checked [Mah64, Lemma 1, p. 257](../../literature/pdf/Mah64--reprint.pdf#page=2) and [the Vandermonde estimate (3), p. 258](../../literature/pdf/Mah64--reprint.pdf#page=3).
  The complex determinant bound applies by transposing for rows, taking square roots and using absolute values.
* For lines 170–186 I checked [Greene and Kleitman, GK78, pp. 28–29](../../literature/pdf/GK78.pdf#page=4) and [Theorem 3.5, p. 34](../../literature/pdf/GK78.pdf#page=7).
  Order positions with the later, strictly smaller letter below the earlier, strictly larger one.
  The maximum length of a chain with a given bottom element then counts the longest decreasing subsequence ending at a position.
  At parameter \(K-1\), the theorem's minimum over chain partitions is \(b\) minus the maximum number of disjoint chains of size \(K\), since all chains have size at most \(K\) and a packing extends by singletons.
  This identifies the packing and deletion equality at statement depth.
  The candidate proves its specific interval cuts, greedy realization and integral annihilators directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C930 v1 statement](../../claims/Yin_C_G0930_v1.md#statement) | Entire claim (1), quantifiers, common-divisor obstruction and qualifications. |
| [Finding](#finding) | [Data](../../claims/Yin_C_G0930_v1.md#data) | Strict records, total measure, actual roots, fixed width, full Galois orbit and all allowed extra lists. |
| [Finding](#finding) | [Places](../../claims/Yin_C_G0930_v1.md#places) | Rank, ideal, local degrees, extension, units, heights and both estimates in (1). |
| [Finding](#finding) | [Action](../../claims/Yin_C_G0930_v1.md#action) | Pair blocks, supported permutations in both sign cases and consistent reversals. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0930_v1.md#parity) | Identity (2), rational span, denominator and block products. |
| [Finding](#finding) | [Packets](../../claims/Yin_C_G0930_v1.md#packets) | Integer sizes, alternation, interpolation and cancellation in the ring of integers. |
| [Finding](#finding) | [Space](../../claims/Yin_C_G0930_v1.md#space) | Standard generators, arbitrary placements, field span and common multiplier (3). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0930_v1.md#cost) | One partition, all finite places and constants in (4). |
| [Finding](#finding) | [Words](../../claims/Yin_C_G0930_v1.md#words) | Packing, cuts, unit triangular bases, full annihilator and probability bound (5). |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0930_v1.md#minor) | Completion at actual rank, integral determinant, (6), height maximum and deduction of (1). |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0930_v1.md#limits) | Paired widths, all-root permutations and limits of the obstruction. |
| [Finding](#finding) | [C901 v80](../../claims/Yin_C_G0901_v80.md#statement) | Definition of strict degree and first attainment only. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Finiteness, successive records, irreducible unit reduction and reciprocity. |
| [Finding](#finding) | [C904 v82](../../claims/Yin_C_G0904_v82.md#records) | Equal-measure descent on the original strict record only. |
| [Finding](#finding) | [C345 v421](../../claims/Yin_C_G0345_v421.md#norm) | Unit fiber norm, degree drop and exact height scaling only. |
| [Finding](#finding) | [C345 v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Class product, unchanged degree at a strict record and identification of pairs. |
| [Finding](#finding) | [C345 v264 size](../../claims/Yin_C_G0345_v264.md#block) | Two-root degree, height product and exponent 212. |
| [Finding](#finding) | [C345 v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Fixed ceiling, equal blocks and independent natural alternating actions. |
| [Finding](#finding) | [C345 v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Block kernel, elimination of diagonal factors and supported actions. |
| [Finding](#finding) | [C345 v274 alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Hypotheses and the two sign cases only. |
| [Finding](#finding) | [C345 v274](../../claims/Yin_C_G0345_v274.md#cycles) | Actual root lifts, orientation consistency and localized double flips. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic threshold for reciprocity. |
| [Finding](#finding) | [Xia24](../literature/Xia24/Yin_U001.md#almost) | Normalized absolute values only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height of algebraic integers and total measure. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Rank-two product bound used in the block estimate. |
