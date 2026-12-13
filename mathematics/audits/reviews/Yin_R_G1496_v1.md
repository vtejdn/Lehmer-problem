---
author: Yin
---

# Independent whole-proof review of Frobenius matching and rational graph heights

<a id="finding"></a>
## Finding on Yin C G0926 v4

**The argument supports (8)–(15) and the stated consequences at their precise quantifiers.**
For every fixed minimum \(P\) of a nontorsion algebraic unit and every fixed prime \(p\) of squarefree reduction, the leading bound and the separate finite bound are
\[
 \liminf_{k\to\infty}\inf_{A,\,\mathrm{metrics}}
 \frac{H_g(A)}{k\log p}\ge\frac{1-\sqrt{\beta_*}}2,
 \qquad
 H_g(A)\ge\frac{1-\beta_*}{4}k\log p-\frac{\log\Delta}{4d}
 \quad(k\ge1).
\]
Both allow all the specified rational lifts and two independently varying normal metrics of covolume one.
I found no unresolved mathematical premise or failed implication.
This finding supports adoption of the [fixed statement](../../claims/Yin_C_G0926_v4.md#statement) with the arguments bound below.
It makes no assessment decision and supplies no completion finding for the [unrestricted problem](../../tasks/Yin_T_G0001_v1.md#contract).

At 2026-12-12T18:46 UTC I completed the mathematical review for Sheng Yin as a separate reviewing agent with no role in development or repair and no discussion with the proposer.
The input was the full 500-line candidate of 2026-12-12T18:36 UTC, SHA256 `4E136732DF7FE6029B0898D48A620922719A57828A6255D67F981A5A426AA418`.
I received the fixed object and checking instructions and checked its proof, the required mathematical inputs and the relevant original passages before consulting the dependency findings.
No earlier verdict on this candidate or development dialogue was supplied.
This is a mathematical review without proof-assistant verification.

### Domain, lift existence and local weights

The [total measure](../../tasks/Yin_T_G0002_v1.md#contract) of the monic minimum is the sum of the positive root logarithms.
I checked the [MV226 version 1.0 argument](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) against §3 of the retained README at `25cfec7`.
At measure zero the squaring iterates have bounded integral coefficients, so two iterates would have identical root multisets and the resulting permutation would force each nonzero root to be torsion.
Thus \(\mu>0\), and each conjugate has absolute height \(\mu/d\) by averaging over embeddings, with zero finite contributions.

For a rational isomorphism the graph Jacobian is \(\sqrt{\det(\mathrm{Id}+A^*A)}\) on a domain of volume \([L:D_A]\).
This proves nonnegativity and retains the full index in v1 (4).
Termwise \(1\le\sqrt{1+s^2}/\max(1,s)\le\sqrt2\) gives \(H_g-\tfrac12\log2\le h(A)/d\le H_g\) by v2 (1)–(2).
Neither v1 (5) nor v2 (4)–(5) enters.
The usual sum of squared embedding moduli makes multiplication normal and admits scalar covolume normalization.

Modulo \(p\), iterated Frobenius is an automorphism of the product of finite fields, so the two powered lists are bases of \(L_p\) over \(\mathbb Z_p\) and hence of \(K\) over \(\mathbb Q\).
Their full power polynomials are consequently their minima.
The monic coefficient map for \(p\)-th powering has entries \(c_i^p+pH_i(c)\) with integral \(H_i\) by elementary symmetry and reduction in the formal roots.
It fixes integral inputs modulo \(p\) and improves congruences modulo \(p^s\) by a digit for \(s\ge1\), also at two.
Thus the two companion matrices agree modulo \(p^k\) after \(k-1\) improvements, including none for \(k=1\).
Identifying the lists gives one admissible rational lift without requiring global integral bases or preservation of degree under all powers.

I checked the absolute values, product formula and projective sup height in [Xia24, arXiv v3, §2.1, p. 7](../../literature/pdf/Xia24--arxiv-v3.pdf#page=7).
The infinite weights sum to one by the embedding count, and applying the product formula to each rational prime gives the corresponding finite weight sum.
For \(\mathbb Z_{(p)}\) and the finite Galois extension \(E/\mathbb Q\), [The26b, Tag 09EA](https://stacks.math.columbia.edu/tag/09EA) gives transitivity on primes.
All completions over \(p\) therefore have the same degree, so uniform conjugation gives exactly the distribution \(w_v\).
By the [inertia and degree formulas](../literature/The26b/Yin_U001.md#the26b-u001), with \(g\) primes of common indices \(e,f\), the stabilizer has order \([E:\mathbb Q]/g=ef\).
Inertia fixes all roots since \(p\nmid\Delta\), so this stabilizer injects into a residue automorphism group of order \(f\).
Hence \(e=1\), as needed for a full first digit.
The orbit comparison uses the ordered pair \((\alpha_j,\alpha_i)\) pulled back to \(v_0\), including the possibility of zero compatible mass.

For \(\eta=\alpha_j^p/\alpha_i\), torsion would imply \(p\mu/d=\mu/d\).
Its height is at most \((p+1)\mu/d\) by subadditivity and inversion.
The Vandermonde on the first \(N\) powers starting at exponent zero has \(\binom N2\) differences divisible by \(p\) at each matching place.
There are no finite denominators.
The logarithmic row bounds at infinity sum after weighting to at most \(N\log N/2+(N-1)\binom N2h_{\rm abs}(\eta)\).
Division by \(\binom N2\) gives (9) even for \(N=2\), and the proposed ceiling gives \(O_{p,M_0}(\sqrt{\log(2d)/d})\) for \(\beta_*\).

### Rows, metrics and divisibility

A common denominator prime to \(p\) for \(A\) gives \(D_A\otimes\mathbb Z_p=L_p\).
Both column lists then give local bases since \(AL_p=L_p\), and the evaluation determinant is a unit.
For \(x_t=f_t(\alpha^a)\) the iterated intertwining congruence gives
\[
 Y_{jt}\equiv \tau_j(A(1))f_t(\alpha_j^{pa})
 \equiv \tau_j(A(1))X_{s_v(j),t}\pmod{p^k}.
\]
The second step raises \(\alpha_j^p\equiv\alpha_{s_v(j)}\pmod p\) to \(p^{k-1}\), gaining at least one digit per step by the binomial expansion.
Invertibility of \(Y\) forces every multiplier to be a unit.
Thus \(j\) labels the target and \(i=s_v(j)\) the source throughout.

The tensor projection retains the product of \(m/2\) copies each of the nonzero pure minors, so \(z\ne0\) and all its coordinates are integral.
The simple spectrum and normality diagonalize each Hermitian metric in embedding coordinates, with equal conjugate scales by reality.
The squared determinant of the scaled power basis in absolute value is \(\Delta\prod_i u_i^2=1\), and likewise on the target.
Every balanced coordinate therefore scales by \(\Delta^{-m/2}\).
The scaled column wedge has the real graph volume as its norm by the Gram determinant.
Projection contracts the tensor norm and any other embedding permutes both row lists with their scales.
This gives (10) with \(mdH_g+(m/2)\log\Delta\) before place weighting, independently of both metrics.

In the exterior quotient the actions at distinct positions cancel in the commutator, leaving \([E_{ab},E_{cd}]=\delta_{bc}E_{ad}-\delta_{da}E_{cb}\).
Reversing each signed replacement gives \(E_{ab}^*=E_{ba}\).
For \(a\ne b\) the same position cannot be replaced twice, so the \(h!\) orders of each set of replacements give the finite exponential formula.
For \(C=FR=R^*R\), \([C,R]=-HR\) and \(HR^t u=2tR^t u\) subtract \(2+4+\cdots+2t=t(t+1)\) from the starting eigenvalue.
At the last nonzero power this forces \(b(b+1)\) with \(0\le b\le m/2\) by the target count.
Disjoint pairs commute, and rational joint kernels for these eigenvalues admit orthogonal integral bases by unnormalized Gram–Schmidt and denominator clearing.
Independence modulo \(p\) of those bases is unnecessary.

Balance of \(u\) gives \(u^{\mathsf T}z=u^{\mathsf T}w^{\otimes m}\) in the bilinear coordinate pairing.
The shear subtracting \(c_{j,v}X_i\) from \(Y_j\) uses \(e_{d+j,i}\).
Pulling the covector back from the original wedge to the sheared one uses the inverse transpose, hence \(+c_{j,v}R_{ij}\) in the exponential.
Each replacement removes one target occurrence.
Since the other factors commute, at most \(b_j\) such removals occur for pair \(j\).
Every remaining target row gives \(k\) digits in its minor.
Even charging all factorial denominators costs at most \(d\nu_p((m/2)!)\) digits, proving (11) uniformly in the multipliers.

### Operator bound and restriction to every subspace

Interpolation at invertible parameters keeps \(\mathcal D(M)\) on \(\mathcal W\).
The count projections are polynomials in the commuting diagonal operators, so \(z\in\mathcal W_0\).
Each \(C_{ij}\) restores the counts, and each summand defining \(D_v\) is a polynomial on the finite spectrum of its \(C_{ij}\).
These operators preserve \(\mathcal W_0\) even though a single replacement need not.

Conjugation contracts the two matrix indices to \(\delta_{il}\delta_{hj}\), leaving the ordered sum in (12) invariant.
On \(w_0\) the diagonal contributes \(dm^2\), and each of the \(d^2\) possible first replacements has \(m\) choices with only its inverse surviving, with positive sign.
The translates span precisely the required space \(\mathcal W\).
On its balanced part the diagonal costs \(dm^2/2\).
On balanced vectors \(RF=FR\) because \(H=0\), and every discarded product is positive semidefinite.
Dividing the remaining allowance by two gives \(dm^2/4+d^2m/2\) in (13).

At each place \((\sum b_j)^2\le d\sum b_j(b_j+1)\).
Weighted Cauchy–Schwarz on one common unit vector bounds the squared mean quadratic form of \(D_v\) by
\[
 d\sum_{i,j}\beta_{ij}\langle C_{ij}x,x\rangle
 \le (dm/2)^2\beta_*(1+2d/m).
\]
Here \(\beta_{ij}\) collects \(w_v\) exactly when \(i=s_v(j)\).
This proves (14) without commuting different places.

The greedy prefix count is the restricted rank over \(E\).
It equals the rank of \(Q_h|_U\) after complexification because the covectors are real rational and scalar extension preserves rank.
Its Gram operator \(P_UQ_hP_U\) on \(U\) is a positive contraction of that rank, so the count dominates the trace.
The trace is the sum of the squared projected lengths of the normalized prefix vectors.
At the full prefix both totals equal \(r\).
Thus the trace cost minus the selected cost is the sum of nonnegative prefix excesses times successive cost increases, including zero for ties.
Taking the trace of the compression in (14) bounds the weighted selected cost by \((rdm/2)\sqrt{\beta_*(1+2d/m)}\).
Subtracting from \(rdm/2\) gives exactly the claimed lower bound \(rdm\,c_m\) for the weighted saving.
This requires neither \(D_vU\subseteq U\) nor membership of the chosen vectors in \(U\).

### Fixed forms for a varying sequence

I accept the fixed-forms Subspace Theorem at statement and applicability depth after reading [Xia24, arXiv:2110.01751v3, Theorem 2.1, p. 8](../../literature/pdf/Xia24--arxiv-v3.pdf#page=8) in the retained PDF.
I did not re-audit the original proof.
Its projective dimension is \(r-1\), the field is \(E\), and \(S\) consists of all infinite places and all places over \(p\).
The absolute values already include the local degrees.

For fixed \(P,p,m\), take violating choices at strictly increasing precisions with \(0<\varepsilon<c_m\).
Minimal dimension among subspaces containing infinitely many indices fixes \(U\) even for repeated projective points.
The coordinate minor \(J\) keeps \(x=Jz\) integral and nonzero.
The coordinate forms at infinity and \(u_i^{\mathsf T}J^{-1}\) at \(p\) are bases over \(E\) fixed on this subsequence.
The latter evaluate exactly to \(u_i^{\mathsf T}z\).
No varying shear or metric occurs in their coefficients.
Each zero set pulls back to a proper subspace, so finitely many indices suffice to remove all zeros.

With \(t=k\log p\), each valuation in (11) contributes \(-w_v t(dm/2-B_v(u_i))\) as an upper bound on the log absolute value up to a fixed constant.
The total contribution at infinity is at most \(r(mdH_g+(m/2)\log\Delta)\).
Thus the sum of log form values is at most \(-rdm\varepsilon t+O(1)\).
For \(r=1\) integrality off \(S\) and the product formula bound this sum below by the fixed log scalar contributions.
For \(r\ge2\) the same integrality gives \(\sum_S\log\|x\|_v\ge h([x])\), while integrality at \(p\) gives \(h([x])\le md(c_m-\varepsilon)t+O(1)\).
Common factors cause no loss.
For \(\delta=r\varepsilon/(2c_m)\) the excess above \((r+\delta)h([x])\) is at least
\[
 rdm\varepsilon t\left(1-\frac{c_m-\varepsilon}{2c_m}\right)-O(1)
 \ge \tfrac12 rdm\varepsilon t-O(1).
\]
This diverges even for bounded heights.
The finite exceptional hyperplanes contradict minimality after pullback.

Nonnegativity covers the fixed-\(m\) assertion for \(c_m\le0\) and the limiting assertion for \(\beta_*=1\) or \(\xi\ge c_\infty\).
Otherwise, for \(0<\xi<c_\infty\), fixing \(m\) even with \(c_m>c_\infty-\xi/2>\xi/2\) before taking \(k\) large gives (8) with loss \(\xi\).
The infimum need not be attained.
The constant comparison with \(h(A)/d\) vanishes after division by \(t\).

### Finite precision and the separate discriminant saving

Each complementary minor takes one representative of every \(v_0\)-pair and is a unit there.
At \(v\mid p\), each same-side pair gives one divisible target row, with all subtractions disjoint.
If \(s_v(j)\ne s_0(j)\), the source belongs to trial \(s_0^{-1}(s_v(j))\ne j\), giving same-side probability \(1/2\).
A coincident pairing contributes zero.
Thus the expected weighted count is \(\tfrac12\sum_j(1-\beta_{s_0(j),j})\ge d(1-\beta_*)/2\), without independence between different counts.

Within each minor the source variables and target variables must remain separate before specialization.
Alternation within either list gives divisibility by each difference in the integral polynomial ring.
The differences are pairwise nonassociate primes there, so their product divides even if factors become equal upon specialization.
Consequently \(M_I/J_I\) is nonzero and integral, and \(J_I\) is a unit above \(p\).
In each list every pair lies together with probability \(1/2\), so the expected sum of the log absolute differences retained from that list is half the log absolute value of its full Vandermonde.
The two lists together give \(\tfrac12\log\Delta\) after infinite weighting.
The complementary product is a single balanced coordinate in (10) for \(m=2\).
Taking the product formula on the quotient before averaging yields
\[
 \tfrac d2(1-\beta_*)\log q
 \le 2dH_g+\tfrac12\log\Delta .
\]
This gives (15) at every \(k\) without the Subspace Theorem, with just the extra \(\tfrac12\log2\) loss for \(h(A)/d\).

### Sources, comparison and limits

The Hadamard estimates use the product of row lengths, which bounds the determinant by orthogonalization.
I checked the matching [Mahler discriminant bound in Smy08, §9.1, p. 336, (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) in the retained preprint.
It applies both to \(P\) and to the monic complex polynomial on the \(N\) powers at each embedding for (9).
For \(P\) this gives \(\log\Delta\le d\log d+2(d-1)\mu\).

I checked [EGHLSVY11, MIT text, Problem 2.15.1(b), (f), (g), pp. 37–38](https://math.mit.edu/~etingof/representationtheorybook.pdf#page=45) for the two-row comparison.
Its Casimir is \(RF+FR+H^2/2\), equal to \(2FR\) at weight zero.
For the distinct general linear normalization in (12), [Zhuoke Yang, *New approaches to \(\mathfrak{gl}_N\) weight system*, Example 5.4, p. 1265](https://www.mathnet.ru/links/46fe732fc0313cda54b393e7a95875a3/im9379_eng.pdf#page=11) gives the diagonal expression \(\sum_i(E_{ii}^2+(N+1-2i)E_{ii})\) after triangular reordering.
For \(N=2d\) the first \(d\) diagonal weights on \(w_0\) equal \(m\) and the remaining \(d\) vanish, giving \(dm^2+d^2m\).
These are attributions for calculations proved directly.
[BdS24, §§2.1–2.2, Theorem 7, pp. 4294–4296](https://ems.press/content/serial-article-files/48218#page=23) concerns a fixed diagonal flow and almost every point for a good measure with the specified Plücker closure.
It serves only as motivation.
The supplemental attributions identify known calculations and leave no unresolved source premise.
I did not audit the original proofs of the general source theorems or assess priority.

After the direct checks I compared [R1491](Yin_R_G1491_v1.md#finding) and [R1492](Yin_R_G1492_v1.md#finding) on graph volume, heights and existence, [R1126](Yin_R_G1126_v1.md#finding) and [R0562 v1967](Yin_R_G0562_v1967.md#finding) on coefficient powering, and [R0387 v2](Yin_R_G0387_v2.md#ramification-matching-review) and [v3](Yin_R_G0387_v3.md#finite-pool-finding) on compatible pairs and inertia.
Their relevant interfaces agree.
No commutator bound, reciprocal family, ratio-field norm estimate or earlier graph lower bound is needed for v4.

For fixed \(p\) and bounded \(\mu\), (9) makes the coefficient in (8) tend to \(1/2\) as \(d\) grows after the separate precision limits.
Under joint growth with \(\log q/\log d\to\infty\), (15) gives \(1/4-o(1)\) after division by \(\log q\).
The proof gives neither a field-uniform threshold nor the [bounded additive loss at coefficient one half](../../strategies/Yin_S_G0016.md#threshold).
It leaves repeated reduction, unrestricted joint growth and the Lehmer gap open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0926_v4.md#statement) | All hypotheses, definitions, (8)–(9), existence, the finite assertion, height transfers and order of limits. |
| [Finding](#finding) | [Local argument](../../claims/Yin_C_G0926_v4.md#local) | Normalization, inertia, pair orientation, (9), rate, both bases and every row congruence. |
| [Finding](#finding) | [Balanced projection](../../claims/Yin_C_G0926_v4.md#balanced) | Nonvanishing, integrality, real and complex metrics and (10) at all embeddings. |
| [Finding](#finding) | [Row operators](../../claims/Yin_C_G0926_v4.md#operators) | Exterior action, commutators, powers, spectra, integral bases, inverse transpose and (11). |
| [Finding](#finding) | [Operator sum](../../claims/Yin_C_G0926_v4.md#sum) | Invariant spaces, exact scalar (12), positivity, both orientations and weighted estimates (13)–(14). |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0926_v4.md#restrictions) | Every fixed subspace, prefix ranks, compressed traces, cost ordering and weighted saving. |
| [Finding](#finding) | [Precision limit](../../claims/Yin_C_G0926_v4.md#subspace) | Minimal subspace, fixed forms, integrality, all ranks and heights, exceptional sets and quantifiers in (8). |
| [Finding](#finding) | [Finite bound](../../claims/Yin_C_G0926_v4.md#finite) | Statement and proof of (15), complementary minors, four Vandermondes, discriminant cost and joint limit. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0926_v4.md#scope) | Mathematical comparisons, source roles, limitations and relation to the graph question. |
| [Finding](#finding) | [Graph](../../claims/Yin_C_G0926_v1.md#graph) | Domain, index and Gram formula (4) only. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0926_v2.md#statement) | Singular-value height (1), comparison (2) and local hypothesis (3) only. |
| [Finding](#finding) | [Local bases](../../claims/Yin_C_G0926_v2.md#local) | Powered bases and existence on the original order at the indicated precision. |
| [Finding](#finding) | [Power polynomials](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) for the two full lists at exponent \(p^{k-1}\). |
| [Finding](#finding) | [Coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Monic contraction and iteration at every prime. |
| [Finding](#finding) | [Ordered pairs](../../claims/Yin_C_G0162_v2.md#statement) | Definition of the compatible fraction for the orbit comparison only. |
| [Finding](#finding) | [Distinct residues](../../claims/Yin_C_G0162_v2.md#finite-pool) | Triviality of inertia under distinct reduction only. |
| [Finding](#finding) | [Kronecker](../literature/MV226/Yin_U001.md#mv226-kronecker-algorithm) | Positivity for the monic minimum of a nontorsion unit. |
| [Finding](#finding) | [Local algebra](../literature/The26b/Yin_U001.md#the26b-u001) | Inertia kernel and degree sum in the splitting field. |
| [Finding](#finding) | [Absolute values](../literature/Xia24/Yin_U001.md#almost) | ArXiv v3, §2.1, p. 7, local degree factors and product formula. |
| [Finding](#finding) | [Subspace Theorem](../literature/Xia24/Yin_U001.md#subspace-and-unit-equations) | ArXiv v3, Theorem 2.1, p. 8, projective height and fixed bases over the number field only. |
| [Finding](#finding) | [Discriminant](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Identification of the directly checked Vandermonde bounds with (33). |
