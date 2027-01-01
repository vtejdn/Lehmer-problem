---
author: Yin
---
# Independent review of precision bounds for marked exterior powers

## Finding

I found the full implication in [C928 v28](../../claims/Yin_C_G0928_v28.md#statement) valid under its stated price and height hypotheses.
The finite-place deficit in (6) holds for every fixed positive saving, however small.
The mixed deficit retains the minimum with \(\delta/a\).
The proof leaves the existence of the assumed prices and global bounds conditional and leaves the strict drop question at general placements open.

At 2027-01-01T04:32 UTC I completed this initial independent review for Sheng Yin as a separate Codex reviewer with no role in proof development or repair.
I checked the entire working file `mathematics/claims/Yin_C_G0928_v28.md`, lines 1–550, with SHA-256 `766178EE77CD3B7F5AF86038A5F35E0440C344E6C7FF57709529559701FB4CE7`.
I received the fixed input, scope and startup facts from the responsible main agent.
I first read the mathematical bodies with assessment histories withheld, checked the cited mathematical inputs and original passages, and formed my findings before consulting the relevant input decisions, source notes and earlier reviews.
I used no development dialogue, author defense or prior verdict to establish a step.
This finding covers the intermediate proof and its source interfaces only.

### Prices, congruences and powers

I checked the two distinct global hypotheses against Paper I of 30 December 2026 at the locally recorded commit `a2bbc6fd79ca59f967fa6599169d1e688ca75185`.
Theorem 3.1 fixes the law before the array, field and scale, gives domination on its support and bounds the sum of expected gaps.
Theorem 2.2 tests simultaneous powers of one fixed target over a number field and allows a different approximant at each place.
I checked the statements and the cited word arguments without auditing the existence proofs.
For the planar normalization, radial integration in the Gaussian formula on page 14 gives half the angular integral of the support function.
Integrating the maximizing vertex against the direction over each successive normal sector sums to the perimeter before this halving, with a segment traversed twice.
The normalized local degrees above each place sum to its original weight on extension and give total weight one at infinity, with complex places counted by their local degrees.

For positive width, full sums followed by integral folding give subadditivity after exponentiation by \(1/w\).
Invertible scalar changes preserve \(H\), so subtraction in the estimate of \(H(E)\) is allowed.
At a selected finite place the strict error forces \(\ell_v(Z)=k\ell_v(T)\) for any target dimension.
The two upper estimates for the local prices save at least \(k\delta\) on \(Z\) and \(k\lambda a_v-w\ln 2\) on the error relative to \(k(H(T)+\lambda\ell_v(T))\).
Folding costs at most one more \(w\ln 2\).
Division along the common powers at fixed \(\lambda\) proves (4) pointwise.

A singleton label restricts integrally to a unit and conversely, and the full sum formula evaluates each larger label at its own width.
All products of these labels therefore have zero gap.
For a single congruence, the exponential sum inequality retains coefficient one on the approximant since its finite norm is one.
The fixed error with negative log norm disappears as the scale grows, and zero error gives equality immediately.
In v8 the divisible error gives that conclusion for \(Z+L\).
For instance, taking \(G=0\) and choosing \(L\) with just one diagonal unit entry gives \(\rho=1/\sqrt K\) even though \(Z\) misses that entry modulo two.

For the converse in the strict drop test, both summands are nonzero and the strict price inequality allows the choice of \(t\) before \(\theta\).
For \(j\le\theta n\), multiplying the weighted contribution by \(t^{-\theta n}\) dominates its unweighted value.
The binomial sum thus saves \(n w\ln(\phi(X)/b)>0\).
Every discarded word has more than \(\theta n\) errors, and the maximum norm bounds their sum without a count factor.
Dividing by \(nl_v\) yields positive rates even for a ramified place or nonzero \(\ell_v(T)\).
Common multiples and a minimum over the finite list suffice because the approximants can differ.
Any one common power gives necessity.

### Integral data, cuts and chains

The characteristic polynomial of \(A_1^b\) counts every powered root with multiplicity and has unit constant term.
Each companion and its inverse therefore act integrally in every exterior degree, including zero.
The identity slice fixes all finite log norms of the target at zero.
For the seven cuts I obtained full identity minors at the two ends and at both mixed cuts, whose upper ranks follow by factoring the slices in the appropriate order.
In the degree-one block at \(b=1\), the constant input gives distinct coordinate outputs through exponent \(2r-2\le d-1\).
This gives unit minors of orders \(r\) and \(2r-1\) for the mark cuts, and equal sums give the joint upper bound.
Tensoring the minors and factorizations gives the exact ranks at every power.
Reduction preserves the minors even with coincident roots in the residue field.
For marks on the segment the three consecutive wires cost \(a\ln D\) in total, and the commuting contractions produce the slices in either order.
Projection to both zero marks recovers the full wire integrally, forcing equality by domination for every \(r\).

I rechecked the integral argument in v26 independently of its functional assumptions.
The dual shifts use indices from \(1\) to \(2\lfloor d/2\rfloor-1\), so the change completing the coordinate vectors is an integral shear.
Conjugation shifts the projections on entire exterior summands.
The early starts cost at most \(\ell 2^{-h}\) by a union bound, and the disjoint length-\(h\) blocks give the exponential term in the missed fraction.
Two windows shifted by less than \(\ell\) and sharing a retained word would contain the same first run, since it starts at least \(\ell\) positions into the earlier window.
Its absolute start forces equal shifts in the chosen residue class.
The translates are thus disjoint coordinate summands with integral bases and a coordinate complement.

For \(\ell=3r-2\) the forward and reverse product degrees are at most \(5r-5\) and \(\ell-1\), respectively.
The first restriction uses \(5r-4\) rational evaluations, including the constant inputs on the complement.
In reverse the chain basis recovers all coefficients, and the derivative of \(x^n-1\) at each root is a unit for \(p\nmid n\).
Every difference in its product is integral and hence a unit there.
The inverse evaluations and input transposes are allowed over the sampled valuation ring even for \(r>p\).
This gives the lower price \(a\ln N+w\ln r\) directly.
Taking \(\lambda a_v\ge\delta\) bounds the saving by the price difference in the candidate.
In the range of v26, the missed fraction is bounded by \(O_C(\ln^3(d)/\sqrt d)+\exp(-c_0\sqrt d/\ln d)\) for some \(c_0>0\).
Consequently \(rR/N\to0\) uniformly, and \(a/w\le1\) gives \((5-4/r)(1+R/N)^{a/w}<5\) eventually, including \(R=0\).

### Projection at all places and the finite budget

Distinct roots in each companion give diagonalization by evaluation, and wedging the eigenbases preserves diagonalizability even with repeated products.
The inverse transpose on one end and the matching change on the other realize similarity, so \(H(T_0)=H(T)\).
At a finite place normalizing a first eigenvector by a largest coordinate gives an integral replacement matrix of unit determinant up to sign.
The lower diagonal block represents the quotient and has the remaining split characteristic polynomial.
Induction thus gives an integral triangularization in the prescribed order without dividing by eigenvalue differences.
At infinity the invariant line gives the same block factorization in an orthonormal basis.
Conjugation, orthogonalization and normalization preserve algebraicity.
Since \(B\) is rational, the ordered conjugate lists are finite in number, and a normal closure containing the chosen bases lets each embedding pull back its own unitary change.
Transposition on the input preserves unitarity at that embedding.
All the resulting targets and maps can be taken over one fixed number field.

For an upper triangular slice each output index is at most its input index on the support.
A zero total difference forces equality factor by factor, also for the identity slices.
The equal-sum operation keeps disjoint coordinate blocks of any transformed error, so it contracts both relevant norms and costs at most \(w\ln(k(D-1)+1)\) in price.
Its action on the target gives exactly the ordered diagonal power.

For a prescribed count vector \(t\), each ordered string has precisely \(M_t\) copies.
Matching their enumeration at both ends gives (8) by permutations, and zero padding is reversible on the retained spaces.
The maximum geometric price over the at most \((k+1)^m\) counts is at least \(kH(T)-wm\ln(k+1)\) by folding.
The same maximizing count works for every local upper estimate in (9).
The copy wire has price \(a\ln M_t\) on both sides and finite log norm zero, so it cancels in the gap.
This proves (10) with the stated \(C_k\) without any invariance assumption on \(H\) under field automorphisms.

For a nonempty finite selection of finite places, fix \(0<\lambda\le\min_v\delta/a_v\) over that selection.
Events for distinct places over the same prime are disjoint, and the sum of their marginal weights is unchanged on adjoining the eigenvalues.
Nonnegativity permits omitting every other event in (2).
After division by \(k\lambda\) the error is bounded by \(C_k\sum_{v\text{ selected finite}}n_v/(k\lambda)\), which tends to zero for the fixed data.
An empty finite selection gives \(A_f=0\) directly.
The log norms of \(R_t\) at finite places vanish by the zero marks.
At infinity its norm is bounded by the norm of the power of \(Y\), and its square times \(M_t\) is the squared norm of \(T_t\).
These give both bounds in (12).
Embeddings permute the distinct eigenvalues, so their squared mark contributions give exactly the sum in (5).
Each omitted copy contributes at least one, and the triangular projection at \(k=1\) bounds the full diagonal norm by the original norm, proving strictness in (5) for \(m<D\).

### Forced multiplicity and mixed precision

Inverse pairs remain paired in every powered block under the distinctness hypothesis.
Choosing neither or both members gives the same contribution, yielding the bound \(m\le|\mathcal B|3^{d/2}\).
In the toggle count the image retains its block and subset.
Within that block each of the two possible ratios identifies at most one root, and toggling back then determines the original subset.
This bounds the number of preimages by two even when products collide across blocks.
Thus \(m_\xi\le\lfloor 2D/d\rfloor\le L\), including \(d=2q\).
Cyclic distribution of consecutive equal entries cannot repeat one inside a group of the first \(qL\) entries.

The interpolation identity has degree at most \(q-1\) on \(q\) distinct algebraic nodes.
The Nat26 record checks the complex formula in DLMF 1.2.8, equations (3.3.1)–(3.3.2), and the vanishing argument proves the needed identity directly.
Only the geometric restriction uses these potentially nonintegral coefficients.
The products of groups use disjoint coordinate indices even when the same eigenvalue occurs in several groups.
Mapping each group product to its assigned end coordinates places the coefficient product at one end and ones at the other.
Diagonality pairs the same input at both ends, so independent choices on the groups realize all \(\lfloor L^k/s_t\rfloor s_t\) requested outputs without cross terms when \(s_t\le L^k\).
The resulting wire costs \(a\ln\lfloor L^k/s_t\rfloor\), bounded by the geometric shortfall in (9).
The floor loses at most \(\ln 2\) in the logarithm, and \(s_t>L^k\) already suffices.
Using \(s_t=N_tM_t\), \(N_t\le m^k\) and \(M_t\ge1\) proves (13) for every maximizing choice.
The order of limits fixes \(D,m,w/a\) before \(k\) grows.
Together (11) and (12) then give the finite bound in (6), and \(L\ge D/(2q)\) gives the claimed large-degree estimate.

For (14) I tested the case of a negative weighted sum with some individual \(b_v\) positive.
Choose \(\epsilon\) first, preserving strict negativity, and then one allowed \(k\) large enough for both strict inequalities.
In power \(n\), each retained word saves at least \(n(\epsilon k\gamma-w\ln2)\) before addition.
Each omitted word uses fewer than \(\epsilon n\) approximant factors, whose log norms are at most \(kC+\ln2\).
Since \(C\ge b_v\), addition of at most \(2^n\) such terms gives the stated \(nB_v\) bound, even for zero approximants.
The sum of the positive weighted differences \(\ell_v(Q_k)-B_v\) dominates \(h(Q_k)-\sum_{v\in W}n_vB_v\) by integrality outside \(W\).
It exceeds the nonnegative height, so the selected set is nonempty.
The saving \(\epsilon k\gamma-2w\ln2\) is fixed and positive as \(n\) grows.
This contradicts the assumed test on that one \(Q_k\), with no uniform test on moving targets required.

For \(0<\eta<\min(c,\delta/a)\), the first partial multiplicity product reaching \(e^{k\eta}\) divides \(M_t\) and overshoots by at most a factor \(D\).
The quotient tensor is common to all lifted places.
All \(s\) matching diagonal blocks have that target, and the sum of their squared errors is bounded by the squared error of the full array at infinity.
Choosing the best block locally saves \(\tfrac12\ln s\) in absolute log error, and any matching block contracts the finite norm.
The price loss from removing the wire is at most \(ak\eta+a\ln D\).
Combining this with \(C_k=o(k)\) leaves the fixed positive \(\gamma=(\delta-a\eta)/2\) in (14).
The choice \(C=h(T)\) works since the original array is integral with an identity slice and the archimedean norm is independent of the embedding.
The same block estimate applies at added infinite places with zero approximant.
Summation gives exactly \(h(T)-A-\eta/2\), and taking the supremum in \(\eta\) proves the mixed bound.
At \(c=0\) the original height test suffices.

### Normalization and limits of the comparisons

I checked Den09 v1 for the Haar probability integral and the Hay59 electronic edition for the centered formula (1.2) and the boundary argument on printed pages 3–4.
After removal of the zero roots, the correction \(\ln(1/|\beta|)\) for each interior root cancels its term in the logarithm of the constant coefficient.
Boundary zeros have integrable logarithms and zero correction.
This leaves the leading coefficient and every exterior contribution with multiplicity, including the empty root sum for constants.
The estimate on each subset product follows by dropping negative logarithms before multiplying by \(b\le b_*\).
There are \(r^2\) mark entries per distinct eigenvalue in \(Y\), and each of the \(r^2\) integral slices in \(T\) has at least \(D\) nonzero entries.
These counts give both scale estimates.

In the example the ranks are two and one, the squared norm of \(X\) is \(33\), and one lower right coordinate with all others upper left gives exact difference \(16\) in every power.
The direct powered pair therefore has precision \(4\ln(2)/k\) per copy at two.
The positive rate in the criterion uses a different sum of words.
The earlier placewise loss exceeds \(w\ln7\) since \(3/(\sqrt2-1)>7\).
Paper VII.A gives generic products for its specified disjoint subwords and Paper VII.B compares regular readings under the stated split prime procedures.
Neither comparison is used to lift a prescribed projection.
I found no missing source support at the invoked interfaces.
The proof gives necessary precision bounds and a finite-place equivalence for some positive rates.
It supplies no deduction of excess precision from small positive total Mahler measure and makes no Task determination.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C928 v28 statement](../../claims/Yin_C_G0928_v28.md#statement) | I checked all hypotheses, powers, place selections and conclusions (4)–(6). |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0928_v28.md#origin) | I distinguished the conditional comparison from the two Lehmer contracts. |
| [Finding](#finding) | [Prices](../../claims/Yin_C_G0928_v28.md#prices) | I checked the norms, support, weights, folding and fixed-target hypotheses in (1)–(3). |
| [Finding](#finding) | [Local loss](../../claims/Yin_C_G0928_v28.md#gap) | I checked pointwise division by the power and the single-congruence limit. |
| [Finding](#finding) | [Strict drop](../../claims/Yin_C_G0928_v28.md#lift) | I checked both directions, the weighted binomial bound and common multiples. |
| [Finding](#finding) | [Cuts](../../claims/Yin_C_G0928_v28.md#cuts) | I checked all seven ranks, their unit minors in powers and the segment construction. |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G0928_v28.md#chains) | I checked both restrictions and the uniform strict saving bound. |
| [Finding](#finding) | [Diagonal](../../claims/Yin_C_G0928_v28.md#diagonal) | I checked ordered triangularization, the common field, disjoint projections and their costs. |
| [Finding](#finding) | [Wire](../../claims/Yin_C_G0928_v28.md#wire) | I checked the common maximizing count, exact cancellation and (8)–(12) at all places. |
| [Finding](#finding) | [Multiplicity](../../claims/Yin_C_G0928_v28.md#size) | I checked inverse pairs, the toggle count, interpolation, rounding and the limit in (13). |
| [Finding](#finding) | [Height test](../../claims/Yin_C_G0928_v28.md#amplify) | I checked (14) with signed errors and one fixed target for all further powers. |
| [Finding](#finding) | [Mixed places](../../claims/Yin_C_G0928_v28.md#mixed) | I checked the divisor choice, least error block, price margin, weights and endpoints. |
| [Finding](#finding) | [Scale](../../claims/Yin_C_G0928_v28.md#scale) | I checked the measure, both norm estimates, the example and the stated limitations. |
| [Finding](#finding) | [C928 v26 data](../../claims/Yin_C_G0928_v26.md#statement) | I checked the powered companions, (1), the chain hypotheses in (2) and the uniform range in (5). |
| [Finding](#finding) | [Wire and label](../../claims/Yin_C_G0928_v26.md#functionals) | I checked the format and pointwise maps for the product of a wire and a shared label. |
| [Finding](#finding) | [Integral basis](../../claims/Yin_C_G0928_v26.md#chains) | I checked the shift projections, run counts, disjoint translates and integral complement. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0928_v26.md#products) | I checked the degree endpoints, transposes and inverse evaluations over the indicated rings. |
| [Finding](#finding) | [Remainder](../../claims/Yin_C_G0928_v26.md#replacement) | I checked the scale limit for fixed errors and the uniform estimate on the unused dimensions. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0928_v26.md#placewise) | I checked the extra finite-place condition and the loss in Proposition 9.3 for context. |
| [Finding](#finding) | [C928 v8 data](../../claims/Yin_C_G0928_v8.md#data) | I checked the dyadic decomposition and the scope of the Frobenius error. |
| [Finding](#finding) | [R1824](Yin_R_G1824_v1.md#finding) | I matched the reviewed v26 body digest and the integral and comparison interfaces after my initial findings. |
| [Finding](#finding) | [R1677](Yin_R_G1677_v1.md#finding) | I matched the reviewed v8 body digest and the scope of its decomposition data. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | I compared the unrestricted total measure objective with the intermediate statement. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | I checked the leading coefficient, multiplicities and full polynomial domain. |
| [Finding](#finding) | [Dyadic context](../../strategies/Yin_S_G0013.md#inputs-and-obstructions) | I checked the cited dyadic motivation only. |
| [Finding](#finding) | [Marked powers context](../../strategies/Yin_S_G0017.md#pause-decision) | I checked the reference to the two-mark comparison only. |
| [Finding](#finding) | [Ope26af prices](../literature/Ope26af/readme.md#price) | I checked the recorded edition, admissibility and the simultaneous fixed-target test. |
| [Finding](#finding) | [Ope26af laws](../literature/Ope26af/readme.md#local) | I checked the support and order of choices in the stated local laws. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | I checked the recorded DLMF formula for distinct complex nodes at attribution depth. |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the Haar probability convention for the integral. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation and the attribution to the centered Jensen formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the nonzero center, boundary argument and signs of the zero contributions. |
| [Finding](#finding) | [Ope26ag](../literature/Ope26ag/readme.md#sections) | I checked the scope of generic surjectivity for the specified lists. |
| [Finding](#finding) | [Ope26ah](../literature/Ope26ah/readme.md#specialization) | I checked both split prime procedures for the comparison only. |
| [Finding](#finding) | [Ope26k](../literature/Ope26k/Yin_U001.md#ope26k-u001) | I compared the older field and norm conventions used in v26. |
| [Finding](#finding) | [Ope26l](../literature/Ope26l/Yin_U001.md#ope26l-u001) | I checked the conditional scope of the earlier placewise loss. |
| [Finding](#finding) | [Paper I, page 13](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=13) | I checked the example, placement, matrix prices and full sums. |
| [Finding](#finding) | [Paper I, page 14](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=14) | I checked the Gaussian width, admissibility and local norm conventions. |
| [Finding](#finding) | [Paper I, page 15](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=15) | I checked Theorem 2.2, especially the quantifiers in (2.3)–(2.4). |
| [Finding](#finding) | [Paper I, page 17](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=17) | I checked extension weights and the word expansion after fixing a power. |
| [Finding](#finding) | [Paper I, page 19](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=19) | I checked the weighted word argument used as a model for the strict drop test. |
| [Finding](#finding) | [Paper I, page 24](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=24) | I checked the marginal probabilities of the prolongations. |
| [Finding](#finding) | [Paper I, page 25](../../literature/pdf/Ope26af--atc-2026-12-30.pdf#page=25) | I checked Theorem 3.1 on Euclidean placements, including (3.1)–(3.2). |
| [Finding](#finding) | [Den09 v1](../../literature/pdf/Den09.pdf#page=1) | I checked the normalization in Section 1 on pages 1–2. |
| [Finding](#finding) | [Hay59 boundary](../../literature/pdf/Hay59--tifr17.pdf#page=7) | I checked the disk factors and boundary indentation on printed pages 3–4. |
| [Finding](#finding) | [Hay59 formula](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the displayed moduli and signs in (1.2) on printed page 4. |
| [Finding](#finding) | [Paper VII.A](../../literature/pdf/Ope26ag--atc-2026-12-30.pdf#page=3) | I checked Theorem 1.1 and the distinction from local spanning on pages 3–4. |
| [Finding](#finding) | [Paper VII.B](../../literature/pdf/Ope26ah--atc-2026-12-30.pdf#page=2) | I checked the weighted readings and hypotheses of Theorem 1.1 on pages 2–3. |
| [Finding](#finding) | [Ope26k placements](../../literature/pdf/Ope26k.pdf#page=5) | I checked the grouped restrictions and shared label convention used in v26. |
| [Finding](#finding) | [Ope26l comparison](../../literature/pdf/Ope26l.pdf#page=44) | I checked the hypotheses and loss constant in (9.4). |
| [Finding](#finding) | [Ope26l contraction](../../literature/pdf/Ope26l.pdf#page=46) | I checked the deletion sign in the exterior calculation preceding (10.1). |
