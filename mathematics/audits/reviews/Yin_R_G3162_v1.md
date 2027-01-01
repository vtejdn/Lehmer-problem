---
author: Yin
---
# Precision of marked exterior powers in C928 v28

## Finding

I found no mathematical gap in the [statement](../../claims/Yin_C_G0928_v28.md#statement) or its proof under the stated price hypotheses.
The finite comparison uses the pointwise local laws and, for the height estimates, the expected gap bound in (2).
The mixed comparison uses the fixed-target implication for (3) over every number field with the same geometric price.
The existence of these prices and the two global inequalities remain assumptions.
This intermediate review makes no Claim adoption or Task decision.

I completed this independent review for Sheng Yin at 2027-01-01T04:25 UTC as an isolated Codex reviewer with no role in developing the proof.
I checked the entire working candidate dated 1 January 2027, lines 1–550, with file SHA-256 `766178EE77CD3B7F5AF86038A5F35E0440C344E6C7FF57709529559701FB4CE7`.
I formed my initial findings from the candidate and the relevant mathematical bodies of C928 v26 and v8 with assessment histories withheld.
I then compared the fixed input decisions and the relevant parts of R1824 and R1677 and checked the cited source evidence.
No proposer discussion or defense entered the review.
The earlier findings identify the inspected versions and their scope.
I checked the arguments used here directly.

### Prices and positive rates

On the plane the Gaussian formula of Paper I gives half the integral of the support function over the unit circle by polar integration.
For a convex polygon the sum of absolute edge projections onto a line is twice the projected width.
Integrating over directions through a half turn gives the perimeter as the integral of the support function over the full circle, counting a segment twice.
This verifies the width convention for all the placements used here.
Restriction to a single coordinate and the reverse map from that coordinate give the singleton label price zero.
Full sums of units give the other label prices, and integral folding gives (1) at the full width of the placement.

At a selected finite place the strict norm inequality forces \(\ell_v(Z)=k\ell_v(T)\).
Writing \(E=T^{\otimes k}-Z\), the geometric price of \(E\) is at most \(kH(T)+w\ln 2\) by folding and invariance under negation.
At any supporting sample over that place the two local summands are thus bounded by \(k(H(T)+\lambda\ell_v(T))\) less \(k\delta\) and \(k\lambda a_v-w\ln 2\), respectively.
A zero summand has price \(-\infty\).
Another fold and division by \(k\) give (4) at each fixed scale.
The positive field marginal provides samples over each specified place, and the same law covers all the arrays being compared.
One supporting equality \(P_\lambda(T)=H(T)\) when \(\ell_v(T)=0\) therefore rules out a positive precision there.
A product of labels has zero finite log norm and identical prices, so its gap is zero.
For a congruent lift, the exponential contribution of a fixed nonzero error with negative log norm tends to zero as \(\lambda\) tends to infinity.
An exact lift costs the target price.
In v8 the even error gives the congruence for \(Z+L\), and a small real norm of \(L\) gives no divisibility at two.

For the converse criterion the two strict drops force both summands to be nonzero.
For \(\phi=\exp(H/w)\), first choose \(t>0\) below one with \(t\phi(E)<\phi(X)-\phi(Z)\).
Continuity at \(\theta=0\) then gives \(b=t^{-\theta}(\phi(Z)+t\phi(E))<\phi(X)\) even for an arbitrarily small strict saving.
Each retained word with \(j\le\theta n\) errors has weight \(t^j\ge t^{\theta n}\), so subadditivity bounds the retained sum by \(b^n\) in \(\phi\).
The ultrametric inequality bounds the discarded sum by the largest term, giving the asserted precision after division by \(nl_v\).
Common multiples and a minimum over finitely many places preserve a positive discount.
Any one common power in (3) gives the necessary strict drops.

### Cuts and integral chains

The characteristic polynomial of \(A_1^b\) gives the full powered multiset even with coincidences, and the unit determinant gives an integral inverse on every exterior degree.
For (7) assume \(2r-1\le d\).
For the two end cuts the identity slice is a unit minor of size \(D\).
For a single mark and for both marks the constant monomial in degree one at \(b=1\) produces distinct basis outputs through exponent \(r-1\) and \(2r-2\), respectively.
The latter is at most \(d-1\), and equal sums give equal rows.
Each mixed cut factors through \(D\) by splitting \(B^{i+j}\) at the two marks and contains the identity minor.
These upper bounds and unit minors tensor to their powers and reduction preserves the minors for every strictly accurate finite approximation.
For collinear marks between the ends, contraction along the ordered path costs \(a\ln D\) in total and projection to both zero marks recovers the full wire integrally.
Together with domination this gives equality of the prices for every \(r\).

In v26 the inverse shifts in the dual pairings stay in the basis range, and the integral shear makes the bit projections coordinate projections.
Conjugation translates the entire specified coordinate summand.
The early starts have probability at most \(\ell 2^{-h}\) in that version's notation, and disjoint blocks bound the probability of missing a run by the exponential in its remainder estimate.
For \(0\le t<t'<\ell\), the first run in the earlier window starts at or after \(t+\ell>t'\) and lies in the later window.
Any preceding run in the later window would lie in the earlier window.
The common absolute start contradicts equality of the two relative starts modulo \(\ell\).
Thus the most frequent residue gives disjoint translates and unimodularity supplies the lattice complement.

The forward product degree is at most \(5r-5\), and the reverse degree is at most \(3r-3=\ell-1\).
The reverse maps read all product coefficients in the integral basis.
Choose \(n\ge r\) with \(p\nmid n\).
At any \(n\)th root \(\zeta\), the product of its differences from all the other \(n\)th roots equals the unit \(n\zeta^{n-1}\).
Each factor is integral, so every pairwise difference among any \(r\) distinct chosen roots is a unit.
The reverse interpolation and its input transposes are therefore allowed at each sampled place over \(p\).
This gives the lower price \(a\ln N+w\ln r\) directly over the sampled valuation ring.
The rational forward restriction gives the stated upper price.
Taking \(\lambda a_v\ge\delta\) in (4) bounds the saving by the difference.
The v26 remainder gives \(rR/N\to0\) uniformly since the polynomial term is \(O_C(\ln^9(d)/\sqrt d)\) and the other term decays exponentially in \(\sqrt d/\ln d\) up to logarithmic factors.
As \(a\le w\), eventually \((1+R/N)^{a/w}(5-4/r)<5\), including \(R=0\).
The older comparison with Proposition 9.3 uses \(3/(2^\alpha-1)>3(\sqrt2+1)>7\) for \(0<\alpha<1/2\).

### One diagonal target at all places

Distinct roots in each companion give the diagonalization by evaluation, and exterior wedges give the list with multiplicity.
Similarity and its inverse act at the ends with the input transpose, giving \(H(T_0)=H(T)\).
Fix the list order algebraically.
At a finite place division by a maximal coordinate makes the eigenvector integral with one coordinate equal to one, so basis replacement has unit determinant up to sign.
The quotient matrix is integral and has the remaining characteristic factors.
Induction works with repeated eigenvalues and with coincident residues, with no division by a root difference.

For each conjugate ordered list the invariant line and successive orthogonal compressions give an algebraic unitary triangularization under that embedding.
Orthogonalization uses conjugation and square roots of positive algebraic numbers.
A finite normal extension containing the eigenvalues, the ground field and the finitely many choices allows pullback at each infinite place with the prescribed algebraic diagonal.
The finite-place eigenvector steps can also be performed in this field by linear elimination.
The input transpose of a unitary change is unitary as well.
After triangularization a nonzero target entry has output index at most input index in every factor.
Equality of the two index sums leaves precisely the matching strings, giving the same \(T_0^{\otimes k}\) everywhere.
On arbitrary errors the sum of the padded projections deletes coordinates, so it contracts the appropriate norm after the integral or unitary changes.
The sums range from \(k\) to \(kD\), so folding at most \(k(D-1)+1\) restrictions adds at most \(w\ln(k(D-1)+1)\) to either applicable price.

### Repetitions and finite precision

Fix the maximizing type in the algebraic array before taking any local sample.
There are at most \((k+1)^m\) types, so folding the padded projections loses at most \(wm\ln(k+1)\) in the geometric lower bound.
Every eigenvalue string of the chosen type has the same number \(M_t\) of copies.
Identically enumerating these at both ends leaves exactly the matching copy indices with the same mark entries for every copy.
Thus (8) is an exact product with a wire of price \(a\ln M_t\) for each price, since its only active sites are \(U,V\).
The eigenvalues and their inverses are integral, and the zero marks supply unit entries after projection.
All finite log norms in (10) vanish, so cancellation of the two wire prices and the preceding overheads gives (10) pointwise.

For a nonempty selected finite set take \(0<\lambda\le\min_{v\text{ finite selected}}\delta/a_v\) once.
Restrict the expectations for \(R_t\) to the disjoint events over the selected places at each prime, of masses \(n_v\).
Domination makes every omission harmless.
Division by \(k\lambda\) leaves an error \(C_k\sum n_v/(k\lambda)\) over this fixed set, tending to zero even for an arbitrarily small fixed discount.
The empty finite set gives \(A_f=0\) directly, and the unit entries imply nonnegative height for each \(R_t\).
At infinity, projection from \(Y^{\otimes k}\) gives the first estimate in (12), and the \(M_t\) equal blocks in the projection from \(T^{\otimes k}\) give the second by squared norms.
Every embedding permutes \(\Lambda\), so summing the squared mark entries gives exactly (5).
Each deleted copy removes at least one unit of squared norm, and the single-copy triangular projection bounds \(h(T_0)\) by \(h(T)\).

For reciprocal pairs there are at most three contributions per pair in each block.
For a fixed product, an image subset under toggling determines at most two possible toggled roots by the two ratios, hence at most two preimages in its block.
Thus \(m_\xi\le 2D/d\le D/q\), which gives the integer bound \(m_\xi\le L\).
Cyclic distribution of consecutive equal entries gives \(L\) disjoint groups of \(q\) distinct nodes apiece.
Each mark exponent is at most \(q-1\).
Interpolation of the monomials at a prescribed eigenvalue therefore works over the algebraic field for \(H\).
Each product of groups supplies one chosen output index by the two end maps, since diagonality eliminates cross terms.
Disjoint products permit simultaneous choices, including repeated outputs distinguished by a copy index.

Writing \(s_t=N_tM_t\), the extra wire has size \(\lfloor L^k/s_t\rfloor\) when \(s_t\le L^k\).
Its price is at most \(wm\ln(k+1)\) by maximality and (9).
The floor loses at most \(\ln2\) in the logarithm, and \(s_t>L^k\) already satisfies the lower bound.
Since \(N_t\le m^k\) and \(M_t\ge1\), this proves (13) with the tensor and placement fixed.
Using the second bound of (12) in (11) gives the finite deficit \(c/2\).
The inequalities \(L\ge D/(2q)\) and \(m\le|\mathcal B|3^{d/2}\) give the stated lower bound for \(c\) and the linear deficit in the indicated growth range.

### Changing targets and the mixed estimate

If the weighted sum of the \(b_v\) in (14) were negative, continuity on the finite set would preserve negativity after adding \(\epsilon(C-b_v)\) for small fixed \(\epsilon>0\).
For a fixed large \(k\), each retained word saves at least \(n\epsilon k\gamma\) before the allowance \(nw\ln2\) for the error factors and a further \(nw\ln2\) for folding.
Each discarded word uses fewer than \(\epsilon n\) approximant factors, of log norm at most \(kC+\ln2\) each.
Since \(C\ge b_v\), the triangle inequality including the count \(2^n\) gives the bound \(nB_v\) in the proof.
The zero conventions cover a vanishing approximant or error.
Choose \(k\) making both \(\epsilon k\gamma-2w\ln2>0\) and \(\sum_W n_vB_v<0\).
The positive parts of \(\ell_v(Q_k)-B_v\) then have weighted sum strictly greater than \(h(Q_k)\), because all outside log norms are nonpositive.
The height is nonnegative by the product formula on a nonzero entry.
The test now uses just this fixed nonzero \(Q_k\), a fixed positive saving and the common powers \(n\) tending to infinity.
This contradicts the assumed height implication and proves the assertion following (14).

For \(c>0\) fix \(0<\eta<\min(c,\delta/a)\).
By (13) the first partial product reaching \(e^{k\eta}\) exists eventually and is a divisor \(s\) with \(k\eta\le\ln s\le k\eta+\ln D\).
Splitting the matching copy indices into factors \(s\) and \(M_t/s\) makes every diagonal block equal to the single target \(Q_k=D_{\{U,V\}}(M_t/s)\otimes R_t\).
The changes of basis, approximants and minimizing blocks may depend on the place.
The disjoint diagonal error blocks have total squared Euclidean norm at most the initial squared error, so the least block gains \(\tfrac12\ln s\) in log accuracy at infinity.
Every finite projection is integral.
Removing the wire subtracts exactly \(a\ln s\) from the target price, leaving an approximant saving at least \(k(\delta-a\eta)-C_k-a\ln D\).
This permits \(\gamma=(\delta-a\eta)/2>0\) for all sufficiently large common powers.

All \(Q_k\) have a unit entry and are integral at every finite place.
At infinity \(\ell_v(Q_k)=\ell_v(R_t)+\tfrac12\ln(M_t/s)\le kh(T)-\tfrac12\ln s\), since \(T\) is rational with finite log norms zero.
Thus \(C=h(T)\) works in (14).
Lifting to the fixed field preserves the weights in aggregate.
Adding the missing infinite places with zero approximant gives the same block estimate there with \(a_v=0\).
The weighted absolute error rates sum to \(h(T)-A-\eta/2\), as the infinite weights sum to one.
Taking the supremum in \(\eta\) after the fixed-target argument proves (6) even when \(\delta/a\) is the smaller cutoff.
For \(c=0\) the mixed assertion is the assumed height test.

### Sources and scope

I checked the cited passages in the local 30 December 2026 editions of Papers I, VII.A and VII.B.
The local source records identify revision `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
Paper I states the algebraic extension and homogeneity, the Euclidean agreement on apartments, the field marginals, and the support and expectation inequalities with one common choice before the arrays and scales.
The two word arguments here use the indicated mechanisms with their constants checked above.
I checked the hypotheses and statements and did not verify the existence or global comparison proofs.
Paper VII.A concerns generic products for prescribed disjoint subwords and VII.B concerns weighted readings for the specified split prime procedures.
Neither comparison furnishes a lift in this argument.
The Nat26 record identifies the classical field formula, which follows here by subtracting the interpolant and counting roots.
The unit-difference argument supplies the integral version separately.

Den09 v1 supplies Haar probability normalization.
In Hay59 the centered formula at radius one adds \(\ln(1/|\beta|)\) for each interior root to the log modulus at zero after removing monomial factors.
The boundary indentation tends to zero at order \(O(\rho|\ln\rho|)\).
Factoring the remaining constant term therefore gives \(\ln|a_f|+\sum_\beta\ln^+|\beta|\) with multiplicity and no degree division, including the empty root list.
For monic \(P\) a subset product has modulus at most \(e^{b_*\mu}\), so each squared mark entry is at most \(e^{2(2r-2)b_*\mu}\).
Counting \(mr^2\) such entries gives the stated upper bound, and the \(r^2\) unimodular slices contribute at least \(Dr^2\) in squared norm.
In the two-site example the determinants are \(-16,0\), the ranks are \(2,1\), and the target has squared norm \(33\) and a unit entry.
Using the bottom right corner once and the top left corner elsewhere gives an entry of magnitude \(16\) in the powered difference.
All entries of that difference are divisible by \(16\), giving precisely \(4\ln2/k\) per copy at two.
The strict-drop argument uses new sums of words.
The existence of a strict drop for general placements and a deduction for unrestricted positive Mahler measures remain outside the proved implications.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C928 v28 statement](../../claims/Yin_C_G0928_v28.md#statement) | I checked all hypotheses, quantifiers and conclusions (4)–(6) and the strict drop criterion. |
| [Finding](#finding) | [C928 v28 origin](../../claims/Yin_C_G0928_v28.md#origin) | I checked the scope of the earlier loss and the conditional use of Paper I. |
| [Finding](#finding) | [C928 v28 prices](../../claims/Yin_C_G0928_v28.md#prices) | I checked the widths, local laws, norms, simultaneous powers and distinct global assumptions. |
| [Finding](#finding) | [C928 v28 local loss](../../claims/Yin_C_G0928_v28.md#gap) | I checked the pointwise estimate, shared labels and the congruence limit. |
| [Finding](#finding) | [C928 v28 strict drops](../../claims/Yin_C_G0928_v28.md#lift) | I checked both directions, the weighted expansion and the common multiples. |
| [Finding](#finding) | [C928 v28 cuts](../../claims/Yin_C_G0928_v28.md#cuts) | I checked the seven ranks, integral minors in powers and path contraction. |
| [Finding](#finding) | [C928 v28 chains](../../claims/Yin_C_G0928_v28.md#chains) | I checked the two price bounds, the valuation ring and the strict uniform constant. |
| [Finding](#finding) | [C928 v28 diagonal](../../claims/Yin_C_G0928_v28.md#diagonal) | I checked the common ordering, field, two triangularizations and disjoint projections. |
| [Finding](#finding) | [C928 v28 repetitions](../../claims/Yin_C_G0928_v28.md#wire) | I checked (8)–(12), including the exact price cancellation and the common type. |
| [Finding](#finding) | [C928 v28 multiplicities](../../claims/Yin_C_G0928_v28.md#size) | I checked the counting, simultaneous interpolation, floor and limit in (13). |
| [Finding](#finding) | [C928 v28 height test](../../claims/Yin_C_G0928_v28.md#amplify) | I checked (14), the word allowances and the fixed target used for all further powers. |
| [Finding](#finding) | [C928 v28 mixed places](../../claims/Yin_C_G0928_v28.md#mixed) | I checked the divisor, common center, local errors, price saving and endpoint. |
| [Finding](#finding) | [C928 v28 scale](../../claims/Yin_C_G0928_v28.md#scale) | I checked the normalization, size bounds, example and limits of the comparisons. |
| [Finding](#finding) | [C928 v26 input](../../claims/Yin_C_G0928_v26.md#statement) | I checked the integral companions, tensor (1), chain hypotheses (2) and range (5). |
| [Finding](#finding) | [C928 v26 wire notation](../../claims/Yin_C_G0928_v26.md#functionals) | I checked the product of the end wire and the shared label used in both restrictions. |
| [Finding](#finding) | [C928 v26 packing](../../claims/Yin_C_G0928_v26.md#chains) | I checked the integral shifts, first runs, rank fractions and lattice complement. |
| [Finding](#finding) | [C928 v26 products](../../claims/Yin_C_G0928_v26.md#products) | I checked both restriction directions and their exact degree and coefficient requirements. |
| [Finding](#finding) | [C928 v26 remainder](../../claims/Yin_C_G0928_v26.md#replacement) | I checked the scale limit and the uniform remainder estimate as the mark range grows. |
| [Finding](#finding) | [C928 v26 earlier comparison](../../claims/Yin_C_G0928_v26.md#placewise) | I checked the numerical loss and the extra finite-place condition for that comparison. |
| [Finding](#finding) | [C928 v26 decision](../../claims/Yin_C_G0928_v26.md#decision-marked-exterior-chain-bound) | I checked the recorded scope of the chain construction and its conditional estimates. |
| [Finding](#finding) | [C928 v8 data](../../claims/Yin_C_G0928_v8.md#data) | I checked the dyadic splitting and the location of the even summand. |
| [Finding](#finding) | [C928 v8 decision](../../claims/Yin_C_G0928_v8.md#decision-triangle-wire-cost) | I checked the scope of the diagonal example only. |
| [Finding](#finding) | [R1824](Yin_R_G1824_v1.md#finding) | I compared the prior checks of the chains, interpolation, remainder and earlier loss. |
| [Finding](#finding) | [R1677](Yin_R_G1677_v1.md#finding) | I compared the specified bases and dyadic data for the triangle. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the total logarithmic normalization and unrestricted degree. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the full integer polynomial domain as context for the limits of this result. |
| [Finding](#finding) | [Ope26af prescribed price](../literature/Ope26af/readme.md#price) | I matched the admissibility framework and the assumed fixed-target height test. |
| [Finding](#finding) | [Ope26af local laws](../literature/Ope26af/readme.md#local) | I matched the sample space, marginals, support, scales and bound on the sum of expected gaps. |
| [Finding](#finding) | [Paper I pp. 13–15](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I checked the example, spectral price, width and norm conventions. |
| [Finding](#finding) | [Paper I Theorem 2.2](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked (2.3)–(2.4) for a fixed target over every number field. |
| [Finding](#finding) | [Paper I §2.5](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=17) | I checked weight addition and the fixed-power word construction. |
| [Finding](#finding) | [Paper I converse](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=19) | I compared the weighted binomial estimate with the local adaptation. |
| [Finding](#finding) | [Paper I Theorem 3.1](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked pp. 24–25 for Euclidean agreement, field weights, local restrictions and (3.1)–(3.2). |
| [Finding](#finding) | [Ope26l Proposition 9.3](../../literature/pdf/Ope26l.pdf#page=44) | I checked (9.4) solely for the earlier loss comparison. |
| [Finding](#finding) | [Ope26l exterior identity](../../literature/pdf/Ope26l.pdf#page=46) | I checked the contraction sign in the v26 projection description. |
| [Finding](#finding) | [Nat26 interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I used the recorded DLMF §3.3(i) formulas (3.3.1)–(3.3.2) for distinct complex nodes as attribution. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the normalized integral and the natural logarithm. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the deduction and the division of source roles. |
| [Finding](#finding) | [Hay59 Jensen formula](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the nonzero center condition, signs and boundary contribution. |
| [Finding](#finding) | [Den09 v1 pp. 1–2](../../literature/pdf/Den09.pdf#page=1) | I checked the definition with Haar probability measure. |
| [Finding](#finding) | [Hay59 printed pp. 3–4](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the indentation estimate and the centered display (1.2). |
| [Finding](#finding) | [Ope26ag independent positions](../literature/Ope26ag/readme.md#sections) | I checked the scope of the comparison with generic multiplication. |
| [Finding](#finding) | [Paper VII.A Theorem 1.1](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I checked the lists, disjoint subwords and generic surjectivity on pp. 3–4. |
| [Finding](#finding) | [Ope26ah specialization](../literature/Ope26ah/readme.md#specialization) | I checked the scope of the weighted comparisons. |
| [Finding](#finding) | [Paper VII.B Theorem 1.1](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) | I checked the fixed and varying split prime procedures on pp. 2–3. |
