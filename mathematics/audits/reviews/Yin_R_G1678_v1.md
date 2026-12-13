---
author: Yin
---

# Independent review of the width-independent Witt hypersurface bound in C928 v16

<a id="finding"></a>
## Whole-proof finding

**Pass for (2), the growth estimate (3), the square-block separation (4) and the stated consequences under the standing hypotheses.**
I found no unresolved mathematical premise.
The decoder conclusions in [the square-block section](../../claims/Yin_C_G0928_v16.md#square) retain \(T\ge4m_0/\rho\) and existence at arbitrarily large primes for each required target.
The example below rules out an inference from one prime alone.
This finding supports adoption at the checked scope and makes no Claim or Task decision.

At `2026-12-13T06:33` UTC I completed the mathematical review for Sheng Yin as a separate Codex reviewer outside proof development, with no proposer discussion.
I inspected the entire [fixed v16](../../claims/Yin_C_G0928_v16.md#statement), SHA-256 `EE44D6EE600C8DDD1A1A67490F89343A5654390859BC379980401253A721FC64`.
I formed findings from that text, the actual v4 proof through (5) and the v11 assumptions before consulting [R1674](Yin_R_G1674_v1.md#finding) and [R1671](Yin_R_G1671_v1.md#finding).
The respective mathematical texts before assessment history, with a single final LF, match the candidate hashes in those findings.
I compared their coverage with the [v4 decision](../../claims/Yin_C_G0928_v4.md#decision-bounded-rows-and-projection) and [v11 decision](../../claims/Yin_C_G0928_v11.md#decision-positive-degree-count) and checked the relevant source passages separately.
No earlier verdict supplies a proof step.

### Fixed data and the two row spaces

Fix \(f,s\ge1\) integral, \(C\ge1\), \(0<\rho,\epsilon\le1\), \(m_0=fs(s+1)/2\), \(L=\lceil4C/\rho\rceil\), \(c=\epsilon/(2L^{m_0})\) and integral \(T\ge4m_0/\rho\).
For this \(T\), the sizes \(1\le a\le r\), finite indexed integer tuples, target and rational \(a\)-planes satisfying (1) precede the primes.
At a witnessing prime the same \(a\times r\) matrix \(G\) works at every indicated label, with entry degrees at most \(CTP\) for \(P=p^{s-1}\).
Clearing denominators and retaining nonzero maximal rank minors of the bases and their stacks with the target basis preserves all intersection dimensions outside a finite set.
We may also impose \(p>CT\).

A nonzero target minor gives \(d_0=a\) over \(K=\mathbb F_p(X)\).
Every derivative row belongs to \(KW\) by constant linearity.
Conversely, in the expansion in \(\Xi\) of \(G(X+\Xi)\) no coefficient above weight \(CTP\) occurs by joint homogeneity.
Substituting the inverse Witt translation over \(K\) expresses every original coefficient row in \(V_{CTP}\).
Thus \(V_{CTP}=KW\), of dimension \(w\), even though the coefficient rows defining \(W\) are over the constant field.

### Strict order, digits and (3)

Marking increases the rank exactly once per marked pair \((\alpha,b)\), with finitely many predecessors and all \(a\) zero indices marked.
In a dependence for an unmarked pair, translate the coefficients in \(K\) at the generic point, where their denominators have invertible constant term.
No such denominator has to be evaluated at a label.
By v4 (3), every derivative index \(\gamma\) in the composition for \(\alpha,\beta\) has weight \(\operatorname{wt}(\alpha+\beta)\).
Each factor of \((\Theta+\Xi)^\gamma\) has ordinary order at least one.
A correction in slot \(j\) uses only lower slots of smaller weight and has ordinary order at least two.
Consequently \(|\gamma|\le|\alpha|+|\beta|\), and equality requires \(\gamma=\alpha+\beta\) with coefficient
\[
 \prod_\nu \binom{\alpha_\nu+\beta_\nu}{\alpha_\nu}.
\]
In each component the factorization \((1+t)^n=\prod_u(1+t^{p^u})^{n_u}\) in characteristic \(p\) gives the product of digit binomials.
For a carry-free sum every lower digit is at most the corresponding upper digit, which is below \(p\), so this scalar is invertible.

Positive weight spent differentiating a coefficient of the dependence gives strictly smaller derivative weight.
With no such expenditure, shifting an earlier index by the same \(\beta\) preserves the first strict comparison in weight, ordinary order, lexicographic order and row number.
All correction terms precede even that shifted pair by ordinary order at equal weight.
A zero leading coefficient on the right can only remove a term from the leading order.
Solving for the left leading row propagates dependence under every carry-free addition.
Subtracting a digitwise smaller index from a marked one gives just such an addition back, proving downward closure for each row.

A marked index has weight at most \(CTP<p^s\), so an exponent in slot \(j\) is below \(p^{s-j}\).
Padding by zeros gives \(f\sum_{j=0}^{s-1}(s-j)=m_0\) positions of unit weights \(p^{j+u}\le P\).
Rounding \(v\) to \(\lceil v/L\rceil\) decreases it weakly, preserves nonzero indices and has at most \(L\) preimages per digit, with zero having only one.
The row number is retained.
For \(h=\rho TP/2\) the image weight is bounded by
\[
  CTP/L+m_0P\le \rho TP/4+\rho TP/4=h.
\]
Thus the \(w-a\) positive-weight marks map to at most \(d_h-a\) marks with fibers of size at most \(L^{m_0}\).
This proves (3), including \(w=a\), \(s=1\) and equality at the cutoff.

### One minor for all nontargets

If \(w\ge(1+\epsilon/2)a\), (3) gives \(d_h-a\ge ca\).
Hence \(t=a+\lceil ca\rceil\le d_h\le r\) and \(t\le2a\) since \(0<c\le1\).
Choose independent derivative rows through \(h\) and a nonzero polynomial minor on fixed columns.
At any label a further derivative through \(h\) uses only original coefficients through \(2h\) by v4 (3).
The truncated rows after column restriction therefore span dimension at most \(a\) over the fraction field of the increment ring.
Multilinearity in whole rows kills each determinant with more than \(a\) truncated rows.
Every surviving determinant uses at least \(t-a\) remainders of order strictly greater than \(h\), so the index is at least \(cah\).

If \(w<(1+\epsilon/2)a\), the target value rows span \(U_*\) inside \(W\).
The quotient \((W\cap U_i)/(U_*\cap U_i)\) injects into \(W/U_*\), giving \(\dim(W\cap U_i)<(1-\epsilon/2)a\) for \(i\ne *\).
Translation at a fixed label takes constant combinations of the original coefficients, so the truncations of \(G\) through \(2h\) lie in the extension of this intersection.
Any nonzero maximal minor of \(G\) then needs more than \(\epsilon a/2\) remainders of order greater than \(2h\), sufficient since \(c\le\epsilon/2\).
A zero remainder contributes nothing in either expansion.
Both cases give one nonzero \(D\) of degree at most \(2aCTP\) working simultaneously at all nontargets, without any rank condition there.
Separation is essential in the second case, since a constant full-rank matrix in a common plane would allow arbitrary labels.

### What v4 (5) proves and why it applies

I checked [the scalar estimate](../../claims/Yin_C_G0928_v4.md#projection) from its proof.
For fixed \(f,s,A,\delta\) with \(A,\delta>0\), every nonzero scalar \(Q\) of weighted degree at most \(AP\) over \(\mathbb F_p\) at sufficiently large \(p\) admits
\[
 b(X_0)^{p^s}\in I_{\delta P}(Q),\qquad
 0\ne b\in\mathbb F_p[X_0],\qquad
 \deg b\le\mathcal B(f,s,\max(1,A/\delta)).
\]
Here \(I_u\) uses weights strictly below \(u\), so index at least \(u\) suffices.
There is no bound on multiplier degrees.
The restriction \(\rho T\ge2r\) in the separate v4 matrix theorem, stabilization of its rows and the height argument there play no role.

For the coordinate laws, \(w_j-\phi(w_{j-1})=p^jX_j\) gives the ghost congruence for the operations.
Raising congruent polynomials modulo \(p\) to \(p^{j-1-i}\) gains \(j-1-i\) powers of \(p\), so the term with factor \(p^i\) has precision \(p^j\) in the recursion.
This proves integrality, and triangular ghosts over \(\mathbb Q\) give the identities with homogeneous triangular addition.
Agreement of ghosts modulo \(p^{j+1}\) gives slot agreement modulo \(p\) inductively.
For \(pX\) and the shifted slotwise powers the ghost difference is \(p^{j+1}X_j\).
Hence the unit has order \(p^s\), giving the integer map by cardinality with ordinary reduction on the base.
Associativity and convolution give v4 (3) and the product rule.
In particular differentiating a polynomial combination with initial derivative weights at most \(v\) through weights below \(u\) costs strictly less than \(u+v\).
Also \(I_{ku}(Q^k)\subseteq I_u(Q)\) because at least one of the \(k\) factors receives weight below \(u\), even for \(k\ge p\).

For \(s\ge2\), the penultimate pure increment \(t\) changes the last slot \(Y\) by \((x^p+t^p-(x+t)^p)/p\) before reduction.
Its linear operator \(E=\partial_x-x^{p-1}\partial_Y\) has weight \(P/p\).
By the Leibniz rule \(E^p\) is a derivation, killing all generators except \(Y\), on which it gives \(-(p-1)!=1\) by inverse pairing.
Thus \(E^p=\partial_Y\).
For \(d=\deg_Y Q\le A\) and \(p>d\), a first dependence among \(E^iQ\) for \(0\le i\le d\) would make the preceding span stable under \(E\), since the coefficient field omitting \(Y\) is stable.
It would contain the \(d+1\) polynomials \(\partial_Y^jQ\) of distinct degrees \(d-j\), impossible.
Translation in \(Y\) changes the coefficient columns by a unit triangular matrix.
The resulting determinant \(\Gamma\) is nonzero, independent of \(Y\), with degree factor \(A'=(d+1)A\).

The entry in row \(i\), column \(j\) uses derivative weight \((j+i/p)P\).
For \(d/p\le\delta/2\), the \(m=\min(d+1,1+\lfloor\delta/4\rfloor)\) columns with \(j\le\delta/4\) each start at weight at most \(3\delta P/4\).
Distributing weight strictly below \(m\delta P/4\) across a determinant term puts less than \(\delta P/4\) on some such factor.
Hence \(I_{\delta'P}(\Gamma)\subseteq I_{\delta P}(Q)\) for \(\delta'=m\delta/4\).
Truncation preserves addition, so this inclusion works by extension from the smaller ring while other vectors keep their lengths.
If \(m=d+1\) the ratio is \(4A/\delta\), including \(d=0\).
Otherwise \(d+1\le2A\) and \(m\ge\delta/4\), giving at most \(32(A/\delta)^2\).
This verifies one update \(x\mapsto32x^2\) of the ratio bound \(x\ge1\) per vector, still at scale \(P\).

After all \(f\) removals, reuse \(Q,A,\delta\) for the shortened polynomial and updated factors.
With \(k=\lceil2f/\delta\rceil\), write \(Q^k=\sum_I U^I H_I^p\) by residues of each exponent modulo \(p\).
Modulo individual increment powers \(\Xi_{ij}^p\), translation fixes \(H_I^p\).
The triangular change to ordinary slot differences and its inverse preserve this ideal by Frobenius and their zero constant terms.
Ordinary shifts then give an invertible triangular change of module basis.
Thus each \(H_I^p\) is a polynomial combination of derivatives of \(Q^k\) through weight \(f(P-1)\).
For \(\operatorname{wt}\beta<k\delta P/(2p)\),
\[
 (\partial^{[\beta]}H_I)^p=\partial^{[p\beta]}(H_I^p)
   \in I_{k\delta P}(Q^k)\subseteq I_{\delta P}(Q),
\]
since \(p\operatorname{wt}\beta+f(P-1)<k\delta P\).
Frobenius extends this to every element of the shorter ideal.
A nonzero \(H_I\) exists and has degree at most \(kAP/p\).
At scale \(P/p\) the factors \(kA,k\delta/2\) double the ratio.

At length one \(k=\lceil fp/\delta\rceil\) gives \(f(p-1)<k\delta\), and the same extraction supplies a nonzero \(b\) with \(b^p\in I_\delta(Q)\) and degree at most \(fA/\delta+A/p\).
Taking \(p>A\) gives \(\lceil fx+1\rceil\) as an upper bound after \(s-1\) rounds of \(f\) updates and one doubling each.
Those shortenings and the base step give exponent \(p^s\).
The intermediate \(d\)'s have finitely many choices at each stage for fixed initial data, allowing a single threshold before the final choice of \(k\).

For v16 take \(Q=D\), \(A=2aCT\) and \(\delta=ca\rho T/2\).
Then \(\delta P=cah\) and \(A/\delta=4C/(c\rho)\ge1\).
The threshold may depend on the scales separately.
At each nontarget all generators vanish, so \(b\) vanishes at its reduced base tuple.
For \(B=\mathcal B(f,s,4C/(c\rho))\), the fixed integer evaluation matrix on all monomials of total degree at most \(B\) therefore has a nonzero kernel modulo arbitrarily large primes.
Full column rank over \(\mathbb Q\) would persist away from the divisors of one nonzero minor.
This proves (2) without requiring the same \(b\) across primes or nonvanishing at the target.
An empty nontarget set allows \(F=1\).

### Square blocks and the prefix condition

I used [v11 (3)](../../claims/Yin_C_G0928_v11.md#statement) with \(d=a\), the maximum entry norm and \(|q|_q=q^{-1}\) at a prime \(q\).
For a menu the \(b\) disjoint invertible blocks exhaust \(r=ba\) rows.
An arbitrary common output determines each input block uniquely, so \(U_i\) has dimension \(a\) and its map by \(S_{i,1}\) is an isomorphism.
For \(j<i\), write \(u=\dim(U_j\cap U_i)\).
The annihilators of the successive column spans of \(D_j\), then \([D_j,D_i]\), then \([D_j,D_i,S_{i,1}]\) have dimensions \(a,u,0\).
The respective basis increments are \(r-a,a-u,u\).
Each replacement of the final \(u\) columns changes them by elements of the span of the first \(r-u\), so the same nonzero integer determinant \(\Delta\) works at every place.

At a finite prime the earlier columns are integral and the ultrametric bound is \(|\Delta|_q\le(\min_l\|S_{i,l}\|_q)^u\).
At infinity orthogonalizing the columns bounds the volume by the product of their lengths.
The minimizing menu member costs at most \(\min_l\log\|S_{i,l}\|_\infty+\tfrac12\log r\) per final column.
Each difference column at label \(k\) costs at most \(3TH_k+\log2+\tfrac12\log r\le4TH_k\), since \(TH_k\ge32\) and \(\tfrac12\log r\le\zeta TH_k/8\).
Prime factorization gives \(\sum_v\log|\Delta|_v=0\), and only finitely many places contribute.
Summing with the local saving of v11 (3) and dividing by \(TH_i\) gives
\[
  (7\zeta/8)u\le4(r-a)H_j/H_i+4(a-u)
      \le\zeta a/8+4(a-u),
\]
using \(H_j/H_i\le\zeta/(32b)\).
It follows that \(a-u\ge6\zeta a/(32+7\zeta)\ge\zeta a/16\), also accounting for \(u=0\) and ruling out \(u=a\).
The height argument needs no bound on the labels.

Away from finitely many rank exceptions the reduced kernels are exactly the kernels of the reduced differences.
In [v11 (4)](../../claims/Yin_C_G0928_v11.md#degrees) the **difference equations** are equivalent to coefficient membership through \(\rho TP\) on the prefix including the target.
The separate recovery equation implies target rank already at weight zero and imposes more than that rank alone.
Thus a last-target decoder at arbitrarily large primes gives (2) with \(\epsilon=\zeta/16\).
Neither v11 (5) nor its rank count enters.
For \(f=1\) this gives at most \(B\) distinct earlier values.
With a decoder at every target, a repetition contradicts rank \(a\) at the later occurrence because its value rows would lie in an intersection of dimension below \(a\).
Each target can have its own unbounded set of primes.
Consequently \(N\le1+B\).

The prime quantifier in v16 lines 23–29 is indispensable when reading lines 183–190.
For example, set \(f=s=a=C=\rho=\zeta=1\), \(T=4\), \(r=b=2\), \(H_i=32\cdot64^{i-1}\), \(z_i=i\) and use columns \(e_1,6^{4H_i}e_2\).
The maximal log norm at infinity is \(4H_i\log6\le3TH_i\), and the sum of local minima is \(-4H_i\log6\le-TH_i\).
The spacing and size conditions hold.
At \(p=5\) the constant row \((1,1)\) satisfies even full recovery and all differences for arbitrarily long lists, because both alternatives give \(1\).
Here the distinct rational kernels coincide after reduction.
This excludes a conclusion from a decoder at just one prime and leaves the stated result intact.

### Source completeness and limits

I checked the indicated passages of the retained OpenAI manuscripts dated 11 December 2026 and used an existing source check for the volume inequality.

* In [Ope26l, §§2.1–2.3, pp. 9–12](../../literature/pdf/Ope26l.pdf#page=9), (2.1)–(2.2) give the model, with the integer identification after Lemma 2.2 and the index defined by formal translation.
  [Lemma 3.4, pp. 15–16](../../literature/pdf/Ope26l.pdf#page=15) uses the constant column and Frobenius extraction with separate dependence on degree and order.
  The simultaneous low-column estimate controlling their ratio is justified in v4.
* [Ope26m, Theorem 3.1, pp. 16–17](../../literature/pdf/Ope26m.pdf#page=16) uses helper differences and target recovery, which alone would not give the target difference condition used here.
  [Lemma 6.3, (6.7), pp. 41–43](../../literature/pdf/Ope26m.pdf#page=41) has a base argument \(X_0^P\), inclusive derivative cutoff \(2msP\) and multiplier bounds.
  The v4 identity at strict cutoff \(\delta P\) is established locally.
* V16 gives the digit expansion and uses the column volume bound without naming the classical steps.
  The former is Lucas's congruence, with the same coefficient comparison and digit weights in [Ope26l, §§5.3–5.4, pp. 25–26](../../literature/pdf/Ope26l.pdf#page=25).
  That calculation for additive slots does not supply the ordered Witt row argument.
  The latter is Hadamard's inequality, [Lin and Sinnamon, arXiv:2007.13155v1, §1, (1), p. 1](https://arxiv.org/pdf/2007.13155v1#page=1), using [R1613's source check](Yin_R_G1613_v1.md#finding) on the positive definite column Gram matrix with diagonal entries the squared column lengths.

These locators supply the classical attributions for the two unnamed steps.
I found no missing mathematical input and made no priority determination or whole-paper audit.
The [placewise choice](../../strategies/Yin_S_G0014.md#target-and-mechanism) and [Witt recovery](../../strategies/Yin_S_G0015.md#target-and-mechanism) motivate the hypotheses.
Their tensor assertions and the external obstruction theorems are unused.
The degree bound is uniform in \(a,r,T\) at fixed \(f,s,C,\rho,\epsilon\), even for unbounded \(r/a\).
Unused rows can invalidate the square-block dimension counts, and for \(f>1\) even a hyperplane can contain arbitrarily many distinct integer labels.
This is a mathematical proof review without proof-assistant verification.
It supplies neither a probe construction nor completion of the [individual](../../tasks/Yin_T_G0001_v1.md#contract) or [common](../../tasks/Yin_T_G0002_v1.md#contract) Lehmer problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [V16 statement](../../claims/Yin_C_G0928_v16.md#statement) | All assumptions, (1)–(2), choice of constants, prime order, degree uniformity and scope of the consequences. |
| [Finding](#finding) | [V16 growth](../../claims/Yin_C_G0928_v16.md#growth) | Reduction, full growth argument (3), strict order, carry-free propagation, digit weights, rounding and fibers. |
| [Finding](#finding) | [V16 row spaces](../../claims/Yin_C_G0928_v16.md#rows) | Constant and generic spans, dimensions at both endpoints and the marked derivative rows. |
| [Finding](#finding) | [V16 minor](../../claims/Yin_C_G0928_v16.md#minor) | Both size regimes, simultaneous index and degree bounds, projection parameters, descent and univariate roots. |
| [Finding](#finding) | [V16 square blocks](../../claims/Yin_C_G0928_v16.md#square) | All hypotheses and (4), determinant replacements and local costs, prefix recovery, repetitions and the length bound under the standing prime quantifier. |
| [Finding](#finding) | [V16 scope](../../claims/Yin_C_G0928_v16.md#limits) | Separation, unused rows, unrestricted positive-slot degrees, multivariate labels and limits for Lehmer. |
| [Finding](#finding) | [V4 degree function](../../claims/Yin_C_G0928_v4.md#statement) | Definition of the recurrence before (2) and distinction from the bounded-row assumptions. |
| [Finding](#finding) | [V4 source scope](../../claims/Yin_C_G0928_v4.md#origin) | Model, attribution and comparison for the Witt laws and scalar projection method. |
| [Finding](#finding) | [V4 coordinates](../../claims/Yin_C_G0928_v4.md#witt) | Ghost recursion, triangular homogeneous addition, truncation and integer image. |
| [Finding](#finding) | [V4 derivatives](../../claims/Yin_C_G0928_v4.md#derivatives) | Formal translation, rational coefficients, inclusive jets, strict ideals, composition (3) and products (4). |
| [Finding](#finding) | [V4 projection](../../claims/Yin_C_G0928_v4.md#projection) | Full scalar (5), ideal power, ratio bound, threshold and projected zero set applied to the v16 minor. |
| [Finding](#finding) | [V4 last-slot removal](../../claims/Yin_C_G0928_v4.md#columns) | Derivation, basis, determinant, all low columns, (6), mixed lengths and the factor 32. |
| [Finding](#finding) | [V4 shortening](../../claims/Yin_C_G0928_v4.md#shortening) | Truncated bases, Frobenius inclusion (7), scale, doubling, length one and uniform choice of threshold. |
| [Finding](#finding) | [V11 heights](../../claims/Yin_C_G0928_v11.md#statement) | Integer matrix model, norms, both inequalities in (3) and fixed data with the v16 size and spacing assumptions. |
| [Finding](#finding) | [V11 decoder](../../claims/Yin_C_G0928_v11.md#degrees) | Equation (4) with output dimension \(a\), full target prefix and inclusive jets, without the degree restriction (5). |
