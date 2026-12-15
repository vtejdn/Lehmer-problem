---
author: Yin
---

# Width and denominator bounds for a fixed factor under circular heat flow

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T15:45 UTC I found the full statement of [C917 v200](../../claims/Yin_C_G0917_v200.md#statement) supported, including (2)–(4), the integral exclusion and the optimal order for the specified pair.
The degree bound includes time zero.
The denominator conclusions apply along the positive-time indices, with a fixed target throughout.
The upper bound for the pair uses some fixed width and a choice of positive times.
It gives no existence assertion at every prescribed width or time.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, author defense or development narrative.
I received the task scope, fixed path, digest and requested checks.
Before reading the claim I verified SHA-256 `EDB0CFBF54E6C1176DDA4047F8845D598DB7E06128D0D5E1AE3CEBBF58A9A9DB` for the 13,841-byte working file, lines 1–245 before any decision append.
I read the applicable rules and Task materials, then the statement, argument, necessary mathematical inputs and source evidence.
I formed my first findings before consulting the prior project verdicts and then compared their decisions, findings and bindings with the actual uses below.
There was no `mathematics/erratum.md`.

### Uniform separation and elimination

Irreducibility and the exterior root exclude zero and all roots of unity among the roots of \(Q\).
Thus \(E_j(x)=x^j(1+x^{N-2j})\ne0\) on the tail \(2H<N\).
For \(j<k\le H\) the denominator \(1+\beta^{2k-N}\) stays bounded away from zero and the error in the exterior ratio is \(O(|\beta|^{3H-N})\).
This gives a common exponential rate since \(H=o(N)\).
Multiplication by \(E_k(\zeta)\) costs at most two and requires no lower bound for its modulus.

If separation failed infinitely often, we could choose one offending pair for each such \(N\).
Both coefficients of (6) are nonzero by the strict modulus inequality and have heights at most \((j+k)h(\zeta)+(k-j)h(\beta)+\log 2=o(N)\) in one fixed field.
In C345 v436 the outside-place errors are bounded by twice the sum of the coefficient heights.
Replacing a coordinate by the sum at the chosen place gains a positive multiple of \(N\) up to \(o(N)\) for a nonzero exponentially small sum.
The normalized local weight is fixed and the projective height is \(O(N)\), so Xiao's Theorem 2.1 gives a fixed relation on a subsequence.
Exact zeros already give a relation.
For these two bases it would make \(\zeta^N\) a fixed multiple of a ratio of the moving coefficients, of height \(o(N)\), whereas \(h(\zeta^N)=Nh(\zeta)\) grows linearly.
Thus the eventual lower bound with rate \(c/2\) applies on the selected sequence, proving (5).
The general lemma's longer subsum argument uses separate almost-unit inequalities for each coordinate.
It is unnecessary for two terms.

At every index of divisibility the polynomial in \(q\) obtained at \(\beta\) has nonzero constant coefficient \(1+\beta^N\) from the two endpoints, proving algebraicity even before separation.
Division in \(\mathbb Q[T][z]\) by monic \(Q\) gives remainder coefficients in \(\mathbb Q[T]\) vanishing at \(q\).
They therefore vanish at every conjugate \(q'\), with \(\beta,\zeta\) kept fixed even if the fields intersect.
All \(q'\ne0\), and \((q')^{-j^2}(q')^{Nj}=(q')^{j(N-j)}\).

Fix \(N\) now and keep the actual support, including zero and \(J\ge1\).
For \(X\ne0\) each leading coefficient in \(Y\) is nonzero.
A common root forces a proper image, while coprimality forces \(F_\beta\mid B\) and hence a zero kernel by the strict degree bounds.
If the determinant vanished identically, each positive \(X\) approaching zero would admit a common root \(Y\ne0\).
Dividing by a maximal monomial keeps every ratio in the closed unit disk, with one ratio equal to one on a fixed-index subsequence.
A single surviving term cannot cancel.
For any two surviving indices \(j<k\), taking the \((k-j)\)-th root of their modulus ratio gives \(X^{k+j}|Y|\asymp1\).
Three survivors would give two different powers with a common index, impossible as \(X\to0\).
The remaining two columns are independent by (5) and \(v_jv_k\ne0\).
This proves nonvanishing without specializing the root test at \(X=0\) or taking any limit in \(N\) during this step.
The entries in each of the \(2J\) columns have degree at most \(J^2\) in \(X\), and the \(b\) distinct inverse conjugates are roots of this same determinant.
Hence \(b\le2J^3\le2H^3\), irrespective of its field of coefficients.

### The two estimates for the constant term

In the splitting field every \(\gamma\) is integral at each finite place.
Clearing **all** coefficients by \(D\) makes the interior terms at most \(|q|_v^{N-1}\) when \(|q|_v<1\).
At the other finite places the endpoint expression itself has modulus at most one.
The product \(L\) is a nonzero integer by the integral multiplication matrix and the exclusion of torsion.
The weighted sum of the negative finite logarithms of \(D^lL\) is \(l\log D+\log|L|\).
For \(1/q\) the reversed primitive polynomial has leading coefficient of modulus \(|f(0)|\).
Smy08 (3)–(5) give finite contribution \(\log|f(0)|/b\), unchanged on enlarging the field since the local degrees above each place sum to the extension degree.
The \(l\) roots contribute \(l\) copies of this bound.
Using \(|L|\le 2^l\exp(Nm(Q))\) and dividing by \(l\) gives exactly (7), independently of width.

For \(|q'|\le1\) the coefficient sum bound \(2^N e^M\) and the exterior endpoint give \(|q'|^{N-1}\ge 2^{-N-1}e^{-M}\) eventually.
Its \((N-1)\)-th root tends to \(1/2\), so the lower bound \(1/4\) holds uniformly over all conjugates, including those outside the disk.
The monic quotient gives \(m(\mathcal H_sV_N)\ge m(Q)>0\).
In v193 the reciprocal partners contribute \(\coth v_i\), and the ordered cross terms and neutral roots supply \(N-2\) copies of \(\tanh(m_s/2)\) by concavity.
Thus \(Y=\cosh m_s-1\) satisfies \(-Y'\ge1+(N-1)Y\) whenever \(m_s>0\) and the roots are simple.
The discriminant at zero parameter is nonzero and continuity joins the comparison across finitely many collisions, excluding a restart from zero.
Positivity therefore forces the strict cutoff in v200 and \(e^{s_N}-1=O_M(\log N/N)\).

For \(s_N>0\), irreducibility excludes \(f(1)=0\).
The product at one gives \(1\le |f(0)|\,O_M(\log N/N)\,5^{b-1}\), also for \(b=1\).
After division of the logarithm by \(b\), the loss is at most \(\log 5\).
The numerator \(\log N-\log\log N-O_M(1)\) is eventually positive, so substituting the upper bound for \(b\) has the claimed direction.
For bounded \(H\) the positive term dominates all linear losses.
If \(\log D=O(N)\), division by \(N-1\) forces \((\log N-\log\log N-O_M(1))/H^3=O(1)\), giving the asserted lower bound on \(H\).
For larger widths the estimate can be vacuous.
The argument at one would fail at \(s_N=0\), which is expressly excluded here.

### Padding and the degree-eight to degree-ten example

Multiplication by the given nonzero padding is injective before convolution and expands the two intervals to width parameter \(d+h_N\).
The diagonal composition preserves the support bound, symmetry and both endpoints.
With \(\lambda_j=k_j/\binom Nj\), Pri08 Theorem 1.1 gives \(m(V_N)\le m(P)\) because both auxiliary polynomials have measure one in multiplicative notation.
This requires no record hypothesis on \(P\).
The denominator \(D_CD_K\operatorname{lcm}_j\binom Nj\) clears the whole output, including when the kernel erases coefficients.
The factorial floor differences are zero or one, so the binomial least common multiple divides \(\operatorname{lcm}(1,\ldots,N)\).
Each new prime power in \((m,2m]\) contributes one to the central binomial valuation, giving the doubling bound and hence logarithmic cost \(O(N)\).
This proves (4) with \(M=1+m(P)\).
An unbounded subsequence of integral witnesses with bounded \(h_N\) would contradict its \(N\log N\) lower order by taking \(D_C=D_K=1\).

I checked the polynomials in v197 against v193 and Leh33 p. 477, and the degree-ten polynomial against v194.
The centered polynomials give \(3,-1,1,-3\) and \(-1,3/32,-1,3,-1\) at the respective test points in v197.
Rational endpoint evaluations gave signs \(-,+\) on both stated exterior intervals.
These account for every trace root and hence all simple lifts, including the unit roots of \(g\).
For \(a=z^3-z-1\) I verified \((z-1)g=z^8a-a^*\).
The cubic has discriminant \(-23\) and its nonreal pair lies inside the circle.
Strict Rouché comparison for \(z^8a-u a^*\), \(0<u<1\), leaves at most one exterior root at the limit.
The exterior and interior roots must share a monic unit factor, and Kronecker makes all other factors cyclotomic.
The three primitive substitutions in C345 v131 preserve order in their respective cases.
I checked the eliminant identities and the remainders for orders \(3,5,12,30\).
The residues of eight are \(2,3,8,8\), outside the respective forbidden classes \(1,2,4,6\), and the numerator has derivative \(-1\) at one.
Thus \(g\) itself is irreducible.

The choice \(t=\log(\alpha/\beta)>0.08\) matches the sole exterior roots, and downward rounding in v197 (4) gives \(0<q_N<1\) and \(t_N=t+O(N^{-2})\).
I checked that the scaled interior condition has derivative coefficient \(2tw_z^2P'(w_z)\ne0\) and that the conjugate unit data cancel the reflected terms.
The fixed interpolation inverse and bounded logarithms allow one Taylor truncation with a positive disk margin.
The exact map differs by \(O(N^{-1})\) on this fixed space, so its correction retains that margin.
The full rational remainder equations are consistent and have bounded dimensions.
The exponents are \(O(N)\) and the cleared entries have logarithmic size \(O(N\log N)\).
Maximal pivot minors bound the response to each free coordinate by one, so a fixed rational mesh preserves the margin at the same logarithmic denominator order.
The disk identity in v197 gives neutral padding, and \((1+z)^N\) is an integral identity kernel.
This supplies the matching upper order for all sufficiently large even \(N\).

### Source coverage and limits

I verified the v193 and v194 mathematical texts against the pre-decision digests in R1897 and R1898.
In v197 line 321 the current link to v193 `#cayley` reaches the record discussion.
Reversing that locator alone to `#proof` in memory reproduced the 22,071-byte input digest of R1904.
The present links to v197 `#example`, `#records` and `#rational` and v194 `#certificate` reach the intended pair, root computations, construction and irreducibility argument.

For the record designation I used the reported catalogue exhaustion only through degree ten.
The only row through degree nine is \(f(-z)\).
On lines 154–160 of the full table I obtained signs \(-,+,+,+,+,+,+\) against \(6/5\) by independent integer root squaring after \(8,8,7,6,7,6,5\) steps respectively.
At step \(j\) I compared \(\max_i(|a_i|/\binom{10}{i})\) and \(\sum_i|a_i|\) for the transformed coefficients with \((6/5)^{2^j}\).
Positive-measure factor selection, the subplastic reciprocity threshold and restoration of signs and power substitutions give the unrestricted comparison in these degrees.
The explicit pair and its cost do not require catalogue exhaustion.

The source evidence is sufficient at these scopes.
Mil22 pp. 72–73 gives the product convention, in particular Proposition 4.35(b) for \(L\).
The precise shifted-column convention is in [Syn26](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix), with both degrees \(J\).
I checked that attribution separately since the cited Mil22 pages do not display the Sylvester matrix.
The specialized determinant test is proved locally.
I accepted the external height and Subspace Theorem statements, the disk count, Kronecker's criterion, Smyth's threshold and the composition inequality at the indicated source scopes.
I did not re-audit their original proofs, rerun the catalogue enumeration or execute the entire J194 verifier.

The result tests a fixed divisor with rational inputs and a width restriction.
Negating v193 (C) requires a nonterminal record of degree \(d\) with \(0<\mu\le1/4\) for which every even \(N\), every integer \(d<e\le N\), every allowed kernel and every \(s\ge0\) with \(Ns\ge\mu^{1/3}\log(e/d)/20\) fail to yield **any** monic integral divisor of degree \(e\) and positive measure.
The original assertion fixes the padding to \((1+z)^{N-d}\), while negating its variable-padding version requires exclusion for every admissible padding as well.
This review establishes neither negation.
Even failure of the sufficient mechanism would leave both unrestricted Lehmer alternatives open.
This finding makes no Claim or Task decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v200.md#statement) | All hypotheses, algebraicity, eventual degree, (3), both width implications and their time quantifiers. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0917_v200.md#consequences) | Equation (4), integral exclusion and the meaning of optimal order for the fixed pair. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0917_v200.md#ratios) | Uniform exterior error, moving indices, absolute heights and both zero and nonzero sums in (5)–(6). |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0917_v200.md#elimination) | Rational remainders, all conjugates, actual support, specialization, limiting ratios and degree count. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0917_v200.md#finite) | Local integrality, integer product, extension weights, reciprocal polynomial and all constants in (7). |
| [Finding](#finding) | [Real constraint](../../claims/Yin_C_G0917_v200.md#infinite) | Conjugate moduli, heat cutoff, evaluation at one, positivity of the numerator and growing widths. |
| [Finding](#finding) | [Padding](../../claims/Yin_C_G0917_v200.md#padding) | Support, composition, common denominator, subsequences, irreducibility and matching construction. |
| [Finding](#finding) | [Origin and scope](../../claims/Yin_C_G0917_v200.md#source) | Attributions, fixed target, limitations and the relation to the unrestricted objective. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0345_v436.md#small-coefficients) | Equation (1) with sublinear coefficient heights in a fixed field and two bases whose ratio has infinite order. |
| [Finding](#finding) | [Power sum decision](../../claims/Yin_C_G0345_v436.md#decision-mixed-lists-reviewed) | Selection of this lemma and its review only. |
| [Finding](#finding) | [R562 v568](Yin_R_G0562_v568.md#finding) | Moving coefficients, normalized proximity gain, exact vanishing and the one-coordinate case. |
| [Finding](#finding) | [R562 v578](Yin_R_G0562_v578.md#finding) | Subsequent check of the scalar almost-unit convention only. |
| [Finding](#finding) | [Xia24 edition](../literature/Xia24/readme.md#edition) | Preprint v3 and page correspondence. |
| [Finding](#finding) | [Xia24 unit](../literature/Xia24/Yin_U001.md#xia24-u001) | Source unit selected for C345 v436, limited to the small-coefficient lemma. |
| [Finding](#finding) | [Local weights](../literature/Xia24/Yin_U001.md#almost) | Normalized logarithms and individual outside-place heights only. |
| [Finding](#finding) | [Fixed forms](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | Theorem 2.1 and the scope of Lemma 2.11 in the general argument. |
| [Finding](#finding) | [Subspace Theorem](../../literature/pdf/Xia24--arxiv-v3.pdf#page=8) | Theorem 2.1 with projective dimension one, fixed forms and positive excess. |
| [Finding](#finding) | [Almost units](../../literature/pdf/Xia24--arxiv-v3.pdf#page=11) | Lemma 2.11 at statement scope for longer relations only. |
| [Finding](#finding) | [Smy08 unit](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and the height-zero criterion for nonzero algebraic numbers. |
| [Finding](#finding) | [Measure and height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total root product, multiplicativity, coefficient estimates, Kronecker qualification and finite-place normalization. |
| [Finding](#finding) | [Root product](../../literature/pdf/Smy08.pdf#page=1) | Printed p. 322, (1)–(2) and the irreducible measure-one case. |
| [Finding](#finding) | [Finite contribution](../../literature/pdf/Smy08.pdf#page=2) | Printed p. 323, (3)–(5) for the primitive minimal polynomial of the inverse. |
| [Finding](#finding) | [Mil22 edition](../literature/Mil22/readme.md#editions) | Book pagination and distinction from the course notes. |
| [Finding](#finding) | [Resultant](../../literature/pdf/Mil22.pdf#page=82) | Printed pp. 72–73, product definition and Proposition 4.35(b) for the monic target. |
| [Finding](#finding) | [Sylvester matrix](../../literature/pdf/Syn26/bezout-20261010.html#UResultantThe_sylvester_matrix) | Shifted columns, monomial bases, coefficient map and determinant definition, lines 87–106. |
| [Finding](#finding) | [Record convention](../../claims/Yin_C_G0917_v193.md#statement) | Total measure, strict records and nonterminal condition. |
| [Finding](#finding) | [Heat and convolution](../../claims/Yin_C_G0917_v193.md#operators) | Definitions in (2) and all-time bound (4) for monic real reciprocal inputs. |
| [Finding](#finding) | [Heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Derivative, reciprocal partners, ordered pairs, integration, collisions and persistence at zero. |
| [Finding](#finding) | [Composition estimate](../../claims/Yin_C_G0917_v193.md#transfer) | Unsigned multiplier, monicity, measure, strict cutoff and precomposition observation. |
| [Finding](#finding) | [Factor property](../../claims/Yin_C_G0917_v193.md#condition) | Both versions of (C), time cost, admissible factors and denominator scope. |
| [Finding](#finding) | [Quantifiers](../../claims/Yin_C_G0917_v193.md#remaining) | Necessary exclusions to negate either sufficient property. |
| [Finding](#finding) | [Test polynomials](../../claims/Yin_C_G0917_v193.md#finite) | Coefficient vectors only. |
| [Finding](#finding) | [Pair reference](../../claims/Yin_C_G0917_v193.md#cayley) | Opening record identification and exterior intervals at the corrected v197 locator. |
| [Finding](#finding) | [Heat decision](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Selection of the preceding interfaces and R1897. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent heat, composition, full observation and finite record checks only. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Recorded online reading of pp. 255–256, (1.1) and Theorem 1.1, with its access limits. |
| [Finding](#finding) | [Composition source](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, acceptance and limits of proof inspection for the de Bruijn–Springer inequality. |
| [Finding](#finding) | [Multiplier](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned composition with a measure-one kernel. |
| [Finding](#finding) | [Observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Degree and reciprocal perturbation setting for the allocation restriction only. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Full input before composition and limits of inference from a projection. |
| [Finding](#finding) | [Rational existence](../../claims/Yin_C_G0917_v197.md#statement) | Fixed positive limiting scaled time, squarefree reciprocal pair, bounded interval width and choice (4). |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0917_v197.md#example) | Degree-eight and degree-ten polynomials, matching time and denominator order. |
| [Finding](#finding) | [Disk and reflection](../../claims/Yin_C_G0917_v197.md#split) | Neutral padding, disjoint supports, identity kernel and exact reflected equation. |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0917_v197.md#jets) | Scaled derivative coefficient, conjugate phases and simultaneous divisibility. |
| [Finding](#finding) | [Uniform correction](../../claims/Yin_C_G0917_v197.md#exact) | Fixed inverse, bounded data, Taylor truncation, residual and disk margin. |
| [Finding](#finding) | [Complement](../../claims/Yin_C_G0917_v197.md#complement) | Distinction between the extra hypotheses for a neutral quotient and the divisibility needed here. |
| [Finding](#finding) | [Rational construction](../../claims/Yin_C_G0917_v197.md#rational) | Rounding, remainder system, maximal pivot, mesh and upper logarithmic cost. |
| [Finding](#finding) | [Binomial denominator](../../claims/Yin_C_G0917_v197.md#convolution) | Coefficient clearing, valuation bound and doubling estimate only. |
| [Finding](#finding) | [Pair calculation](../../claims/Yin_C_G0917_v197.md#records) | Exact trace expressions, root counts, exterior intervals, matching and corrected catalogue reference. |
| [Finding](#finding) | [Rational lower bound](../../claims/Yin_C_G0917_v197.md#lower) | Comparison with the rational numerator calculation only. |
| [Finding](#finding) | [Rational scope](../../claims/Yin_C_G0917_v197.md#cost) | Earlier rational restriction and distinction from the present lower bound. |
| [Finding](#finding) | [Construction scope](../../claims/Yin_C_G0917_v197.md#scope) | Attribution and limits of the earlier argument. |
| [Finding](#finding) | [Transfer decision](../../claims/Yin_C_G0917_v197.md#decision-bounded-interval-transfer) | Selected construction, denominator inputs and correction of the pair locator. |
| [Finding](#finding) | [R1904](Yin_R_G1904_v1.md#finding) | Independent bounded-width construction, rational cost, binomial estimate and exact pair, including the locator qualification. |
| [Finding](#finding) | [Valuations](../../ledger/Yin_L_G0462_v19.md#order-divisibility) | Prime-power count in (1) only. |
| [Finding](#finding) | [Degree-ten polynomial](../../claims/Yin_C_G0917_v194.md#statement) | Identification of the polynomial used in the index-eight argument. |
| [Finding](#finding) | [Index eight](../../claims/Yin_C_G0917_v194.md#certificate) | Opening calculation of irreducibility and exterior root only. |
| [Finding](#finding) | [Index-eight selection](../../claims/Yin_C_G0917_v194.md#decision-failure-at-lehmer) | Selection of the arithmetic input from C345 v131 and R1898 only. |
| [Finding](#finding) | [R1898](Yin_R_G1898_v1.md#finding) | Independent checks of the cubic, negative completion, eliminants and irreducibility only. |
| [Finding](#finding) | [Negative completion](../../claims/Yin_C_G0345_v131.md#statement) | Identification of the initial member at index eight. |
| [Finding](#finding) | [Exterior pair](../../claims/Yin_C_G0345_v131.md#minus) | Cubic, disk count, monic unit factors, Kronecker and division at eight. |
| [Finding](#finding) | [Cyclotomic factors](../../claims/Yin_C_G0345_v131.md#torsion) | Three primitive substitutions, eliminants, unique forbidden classes and removal of one. |
| [Finding](#finding) | [Completion decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of the index-eight calculation and its review only. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent negative-completion and cyclotomic checks at index eight. |
| [Finding](#finding) | [Pisot cubic](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Opening root and discriminant calculation only. |
| [Finding](#finding) | [Cubic decision](../../claims/Yin_C_G0222_v1.md#decision-complete-retained-proof-adoption) | Selection of the argument containing that calculation. |
| [Finding](#finding) | [R510](Yin_R_G0510_v1.md#current-salem-delay-finding) | Self-reviewed cubic calculation only. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Original scan and page correspondence. |
| [Finding](#finding) | [Historical pair](../../literature/pdf/Leh33.pdf#page=17) | Printed p. 477, both polynomials and the stated search limitation. |
| [Finding](#finding) | [Record pair](../../claims/Yin_C_G0901_v377.md#statement) | Polynomials and qualification on the exhaustive list. |
| [Finding](#finding) | [Identification](../../claims/Yin_C_G0901_v377.md#records) | Subplastic factorization, restoration of substitutions and record comparison through degree ten. |
| [Finding](#finding) | [Identification decision](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of the record evidence only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent check of the coefficient rows, comparison and reported classification range. |
| [Finding](#finding) | [Strict decreases](../../claims/Yin_C_G0901_v163.md#rows) | Positive factor selection and reciprocity below the plastic number. |
| [Finding](#finding) | [Reduction decision](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Selection for the strict-decrease step only. |
| [Finding](#finding) | [R562 v1223](Yin_R_G0562_v1223.md#finding) | Independent support for that step only. |
| [Finding](#finding) | [Reciprocity](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict threshold for the irreducible monic unit, printed p. 169. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | Full list, sign choice and reported exhaustion through the required degrees. |
| [Finding](#finding) | [Coefficient rows](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and lines 152 and 154–160, reflected coefficients and independent cutoff comparisons. |
| [Finding](#finding) | [Classification scope](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity, degree range for exhaustion and distinction from minima. |
| [Finding](#finding) | [Record calculation](../../computations/programs/Yin_J_G0194/readme.md#records) | Exact comparison and root signatures only. |
| [Finding](#finding) | [Record verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Input polynomials, row counts, cutoff and trace checks in verify_records. |
| [Finding](#finding) | [Comparison routine](../../computations/programs/Yin_J_G0188/radial_cores.py) | Integer bounds and repeated squaring in compare_measure. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Source keys and editions for the cited statements and comparisons. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected scope only. |
| [Finding](#finding) | [Individual objective](../../tasks/Yin_T_G0001_v1.md#contract) | Positive total logarithmic measure and limits of a restricted exclusion. |
| [Finding](#finding) | [Joint objective](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives and completion boundary. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 degree comparison and full arithmetic observation requirement only. |
