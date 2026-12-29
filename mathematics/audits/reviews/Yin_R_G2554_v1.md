---
author: Yin
---

# Independent review of Gaussian level sets for a common box of shifts

<a id="finding"></a>
## Finding on C147 v310

At 2026-12-29T02:10 UTC I found the full statement and argument of [C147 v310](../../claims/Yin_C_G0147_v310.md#origin) valid at SHA-256 `41C667395B0E08193653D16981F9A453B9C0005361413625E24105B048AF6C99`.
I worked as an isolated Codex reviewer for Sheng Yin outside proof development.
I formed and reported my first findings from the unassessed candidate and the necessary mathematical sections of its inputs before consulting their assessments, earlier reviews, source evidence or the question in S48.
I received no development discussion, draft or author defense.
The mathematical texts of C147 v293, v295, v303 and v304 before their appended assessments match the hashes in R2523, R2528, R2544 and R2547 respectively.

### Gaussian overlap and the choice of a scale

The pushforward \(F\) has finite sum even for repeated or zero generators, and \(F(0)\ge1\).
The numerator and denominator of the normalized overlap are the Gaussian sums on a fiber of \(g\cdot(u-v)\) and on its kernel, respectively.
The zero fiber accounts for all coincidences in the image.
An empty fiber gives overlap zero.
Translation invariance of the \(\ell^2\) norm gives \(\|f-f(\cdot-y)\|_2^2=2(1-A(y))\), hence the triangle inequality used throughout.

I checked the normalization, statements and relevant proofs of Regev and Stephens-Davidowitz in the [retained v3 edition](../literature/RS17/readme.md#edition), pages 1, 3–4 and 8.
Theorem 2.1 gives the geometric mean inequality by the parity decomposition and Cauchy–Schwarz, and Corollary 2.2 (4c) gives the arithmetic mean form.
The summation over cosets is their Proposition 4.3.
Rescaling both lattice and shift by \(1/s\) gives the required width.
For perpendicular components the parallelogram identity gives the same factor on both sides before taking the arithmetic mean.
The nonnegative sums over cosets converge to finite Gaussian sums even when the ranks differ.
Thus the inclusion comparison applies to the kernel with two zero coordinates inserted, and also to the orthogonal image of the product of two kernels.
The latter shift has both components \(a/\sqrt2\), giving the square of the ratio at width \(\sqrt2s\) on the larger lattice.
Pairing opposite points gives the lower bound for a unit vector, including a new zero generator.
Eight doublings of the variance multiply the width by 16 and give the exponent \(256\) in (5).

Each addition spends more than \(\tau\) of the original mass, so the loops terminate even for infinite support.
Both defects \(1-A(z-b)\) and \(1-A(b)\) after insertion are at most \(1/16\), giving \(A(z)\ge3/4\).
The final removal at each stage can only reduce the mass in every tested translate.
This proves (4), including the use of \(u_d=w_{d+1}\).
For each \(i\) the sum over \(1\le j\le d\) of \(2^{-|i-j|}\) is at most three.
Hence one choice of \(j\) works in (6) for the early masses and all later batches together.

### Integrated excess and truncation

For \(i\le j\), (4)–(5) give \(A_j(y)\ge 2^{-256^{-(j-i)}}\) on the support of \(w_i\).
The integral of the one-sided level-set difference is half the \(\ell^1\) difference of the probability masses.
Factoring the difference of squares and using Cauchy–Schwarz bounds this by \(\sqrt{1-A_j(y)^2}\).
Thus the early contribution is \(O(\tau)\) by (6), including \(i=j\).

For a later pair ordered by \(j<i\le k\le d+1\), the point \(z\) in batch \(k\) has \(u_{k-1}(z)>0\).
If \(i\le k-2\), then \(A_{k-1}(y)\ge2^{-1/256}\), so closeness would force \(A_{k-1}(z)\ge3/4\) against (4).
For each fixed \(i,y\), each remaining choice \(k=i,i+1\) within range has close mass at most \(\tau\) by (4) at \(k-1\).
Allowing both orders bounds the close contribution by \(4\tau v\), including the diagonal.
For every other pair the integral of the intersection count is at most \(A_j(y-z)\) by bounding a minimum by the geometric mean.
At \(k=j+a\), (6) bounds both \(m_k\) and \(\sum_{i=j+1}^k m_i\) by \(3\tau 2^a\).
The resulting series with terms \(4^a(15/16)^{256^{a-1}}\) converges, giving an integral of \(O(\tau^2)\).
All countable sum and integral exchanges here have nonnegative integrands.
When \(v>4\tau\), division of \(v(v-4\tau)\le E\) by \(v\) gives (7) after adding the early contribution.

The tail bound has logarithm at most \(-(50\pi-4)d^2\), enough for \(\tau/4\) since \(d\ge4\) and \(\tau\ge2/d\).
Each removed point creates at most two units of new exterior contribution, and the remaining cardinality integrates to at least \(1-\tau/4\).
Averaging with this cardinality as weight yields a nonempty finite set.
Translation shifts the output indices by the same amount, preserving (1).
The empty list gives the singleton box, covering also the zero measure.
The radius has logarithm \(O(d)\), so \(n\log(2nR)=O(d^2)\).
Every choice of at most \(2|S|\) rows adds at most \(8\tau|S|\) below the cutoff in (2).
For the counting assertion choose \(c\) so \(4\tau\le\epsilon/2\) and the upper bound in (1) is at most \(\delta\epsilon|S|/2\).
This proves the counting conclusion and leaves open the uniform quadratic cost as \(\delta\) tends to zero.

### The rank argument and the two pole rows

The Vandermonde determinant bound and the real reduction in v293 apply to every nonconstant quotient in the claim.
They give \(0\le H_r\le H+\log\sqrt2\).
The adapted rows form a unimodular integral basis of the span, with \(1\le l_1l_2\le2/\sqrt3\).
Reality suffices for the analytic denominator and the bound \(\sum w\le2\).
The selected \(S\) precedes the choice of rank-increasing rows, which is allowed by the universal quantifier in (2).
For each row, independence, centering and \(l_iQ_i\le K_0e^{H_r}\) give the second moment bound \(32v_x/\tau\) before rounding and \(128v_x/\tau\) afterwards.
The Gaussian entropy comparison costs at most \(2H_r+\log K_0+O(1)\) on each of at most \(|S|\) retained indices in \(S\).
Outside \(S\), subadditivity and (2) give total cost \(O(|S|+\sum_{I\setminus S}v_x/\tau)=O(|S|)\).
All implicit constants in these entropy estimates are uniform in \(K_0\), so the input lower bound leaves a strict saving for one absolute choice.

A first nonzero polynomial difference must occur at a rank-increasing row and would give a scaled difference at least four there.
A collision therefore produces a polynomial relation, with both digit differences nonzero.
Taking their respective quotients by the opposite basis rows with opposite signs gives a single multiplier \(C\).
Unimodularity gives integral products on \(S\), and coprimality in \(\mathbb Z[z]\) forces \(C\) itself to be integral when assumed.
The recovery estimate in v293 pairs \(Q_i\) with \(e^{m(A_i)}\) and uses only the unchanged digit bounds.
This preserves the coefficient bound simultaneously for every nonzero integral combination, including the sharper bounds on the two original rows for the identity matrix.
Since \(d\ll e^{4H}\), counting the box gives (8).

Choose \(A_i=aG+bP\) with \(a\ne0\) and \(m(A_i)\le2H_r+O(1)\).
The support and individual coefficient bounds give \(H_0\ll e^{8H}+m(P)\) for \(U=CP,\ V=CA_i\).
In particular \(\log(1+H_0)\ll1+H+\log(2+m(P))\), giving the asserted bound by \(Z_*\) after multiplication by \(n\) and inclusion of the box terms.
Removing the common translation and lifting one representative per exponent give two admissible Laurent rows for v303.
Their direction is nonzero since \(V/U=aG/P+b\) is nonconstant.
The positive difference of their orders selects exactly the pole classes in \(\mathbb C^\times\) off torsion.
Each order class is a disjoint union of whole simultaneous classes, so summation preserves the relative comparison at every order with the same vector.
The degree after a common shift is at most \(2nR\|w'\|_\infty\), and the all-empty case permits the model \(t\).
Any nonconstant product in the claim assigns positive integral weight to some realized class.
By decrease of \(\log(2+z)/z\) and v303 (2), its measure has the asserted lower bound.
For \(m(P)\le1\), \(Z_*\asymp e^{8H}\) and \(\log(2+Z_*)\asymp1+H\), retaining the cubic logarithmic gain.

### Integral moments and packing

For \(0<\mu\le1\) the moment hypotheses match those in v304, including finite complex disk measures and nonempty finite or countable lists of distinct exterior points with nonzero weights.
The generating function has genuine interior poles and a reduced integral denominator with constant coefficient one and measure \(\mu\).
Taking the nontorsion pole polynomials with their actual orders removes only cyclotomic factors from that denominator up to sign.
The boundary square root estimate at \(T=1+B\) bounds \(\int\log^+(|F|/T)\) absolutely.
Thus \(H=\tfrac12\log T+O(1)\) with \(H\ge\tfrac12\log T\), proving the first inequality of (9) in this range.
The right side of the first inequality stays bounded for \(B\ge0\), covering larger \(\mu\).
First \(T\gg\mu^{-1/12}\), then \(\log(2+B)\gg\log(1/\mu)\) for small \(\mu\), giving the stated \(L(\mu)\) after taking twelfth roots and absorbing the additive one.

For the packing step the degree of the product of the distinct exterior minimal polynomials is at least \(\max(1/\mu,\mu/\rho)\) for small \(\mu\), by the individual degree estimate in v304 and the exterior count.
The filter degree cutoff therefore satisfies \(N\ge\rho^{-1/2}/2\).
Choose \(a\) first for separation and then \(c_0\) with \(a/c_0^2\ge2\).
The floor leaves at least half the unrounded value of \(l\), while \(l\ll\mu^{-1/4}\le\rho^{-1/4}\).
This gives \(1\le l<N\) and the uniform logarithmic lower bound on \(N/l\).
A nonzero difference polynomial of degree below \(N\) preserves integral moments and cannot remove every exterior point.
The surviving sum \(0<\mu'\le\mu\) gives a variation lower bound \(bL(\mu)\) since \(L\) decreases on this range.
Sampling without replacement has variance at most \(e^2l\) pointwise as \(N\rho\le1\).
The two Markov bounds keep at least half the subsets even when \(V=0\).
Their difference on the discarded part costs at most \(8e\sqrt a L(\mu)\), leaving separation at least \(bL(\mu)/2\) on the selected atoms.
The centered vectors have radius at most \(4e\sqrt l W\), so the ratio of radius to half the separation is \(O(W/(1+V))\).
Volume comparison in real dimension \(2s\) and \(\binom Nl\ge(N/l)^l\) prove the bound since \(l\log(N/l)\) absorbs \(\log 2\) uniformly.

### Source scope and limits

I found no unresolved source premise at this scope.
The local parity and coset arguments supply the Gaussian comparisons with the attribution verified above.
I used the recorded source inspections for total logarithmic measure, primitive products and Voutier's estimates at statement and applicability scope.
I relied on the prior independent checks below for the unchanged inputs and did not re-audit their full upstream chains or the other original publications.
The task and strategy references identify the question only.
I did not review development history, priority or Task completion.
The estimates supply no construction of representations along shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v310.md#origin) | Cost of a common substitution and comparison with the earlier enlargement and rank arguments. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v310.md#shifts) | All masses of total at most two, \(0<\tau\le1/2\), (1)–(2), box cost and the separate counting implication. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0147_v310.md#affinity) | Normalization, arbitrary integer fibers, inclusion, perpendicular shifts and (3). |
| [Finding](#finding) | [Stages](../../claims/Yin_C_G0147_v310.md#stages) | Termination, all three clauses in (4), scale comparison (5), averaging (6) and the residual batch. |
| [Finding](#finding) | [Excess](../../claims/Yin_C_G0147_v310.md#bounds) | Integrated early mass, ordered pairs, both endpoints, convergence and (7). |
| [Finding](#finding) | [Cutoff](../../claims/Yin_C_G0147_v310.md#cutoff) | Absolute tail estimate, intersection, weighted averaging, translation and the empty list. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v310.md#rounding) | All nonconstant integral quotients and complex determinant-one changes, uniform entropy saving, (8), integrality and coefficient conclusions. |
| [Finding](#finding) | [Pole models and moments](../../claims/Yin_C_G0147_v310.md#poles) | Every permitted precision, simultaneous order classes, nonconstant products, both parts of (9) and the full packing implication. |
| [Finding](#finding) | [Earlier shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Comparison of the number of additions and the dilation per addition. |
| [Finding](#finding) | [Parity](../../claims/Yin_C_G0345_v924.md#correlation) | Coset decomposition modulo twice the lattice and the geometric and arithmetic mean inequalities. |
| [Finding](#finding) | [RS17 edition](../literature/RS17/readme.md#edition) | arXiv:1502.04796v3, page 1, Theorem 2.1 on pages 3–4, Corollary 2.2 (4c) on page 4 and Proposition 4.3 on page 8. |
| [Finding](#finding) | [C147 v293 costs](../../claims/Yin_C_G0147_v293.md#cost) | Common translated integer box, length and support conventions. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity, passage to real coordinates and the exact conclusions of (4) and (5). |
| [Finding](#finding) | [Digits](../../claims/Yin_C_G0147_v293.md#digits) | Reduced basis, individual measures, analytic weight and entropy lower bound. |
| [Finding](#finding) | [Retained rows](../../claims/Yin_C_G0147_v293.md#rows) | Rank selection, second moments, separation and collision with the replacement shift set. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | Every constant-term case and the same multiplier for all integer combinations. |
| [Finding](#finding) | [Pole rows](../../claims/Yin_C_G0147_v293.md#sharp) | Choice of numerator row, common cancellation and order difference only. |
| [Finding](#finding) | [Iterated Jensen](../../claims/Yin_C_G0345_v331.md#pair) | Integrability and nonnegative mean of the log modulus of the Vandermonde determinant. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Real symmetry, value at zero and the combined squared coefficient sum. |
| [Finding](#finding) | [Entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Discrete Gaussian comparison at a free positive parameter. |
| [Finding](#finding) | [Coefficient comparison](../../claims/Yin_C_G0904_v289.md#difference) | First differing coefficient with both constant terms one and arbitrary degrees. |
| [Finding](#finding) | [Common vector](../../claims/Yin_C_G0147_v303.md#statement) | Two nonzero Laurent rows, specialized length, all accuracies, complete classes and nonempty selections. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0147_v303.md#lift) | Common power reduction and preservation of relations in the doubled box. |
| [Finding](#finding) | [Orders](../../claims/Yin_C_G0147_v303.md#contact) | Identification by joint orders using pairs of rows. |
| [Finding](#finding) | [Classes](../../claims/Yin_C_G0147_v303.md#classes) | Relative error for the same class and simultaneous survival. |
| [Finding](#finding) | [Termination](../../claims/Yin_C_G0147_v303.md#iteration) | Size and uniform selection bound (2) used for the positive order differences. |
| [Finding](#finding) | [Models](../../claims/Yin_C_G0147_v304.md#models) | Degree, same precision for all pole orders, empty classes and integral products. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0147_v304.md#moments) | Total variation, exterior frequencies, transform and centered height at scale one plus the variation. |
| [Finding](#finding) | [Packing](../../claims/Yin_C_G0147_v304.md#packing) | Admissible filters, lower bound on the cutoff, partial loss of exterior points and real dimension. |
| [Finding](#finding) | [C147 v295 moments](../../claims/Yin_C_G0147_v295.md#moments) | Rational presentation, reciprocal interior poles and boundary bound. |
| [Finding](#finding) | [C147 v295 packing](../../claims/Yin_C_G0147_v295.md#packing) | Sampling variance and volume argument only. |
| [Finding](#finding) | [C147 v201 moments](../../claims/Yin_C_G0147_v201.md#moments) | Finite logarithmic sum and algebraic integrality of all exterior points. |
| [Finding](#finding) | [Integral series](../../claims/Yin_C_G0147_v201.md#poles) | Rationality, integral reduced pair and normalization at zero. |
| [Finding](#finding) | [Transform](../../claims/Yin_C_G0147_v201.md#transform) | Simple poles without cancellation and the radial square root estimate. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle and root formulas with leading coefficient and multiplicities. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Primitive products and divisibility in the integral polynomial ring. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Theorem and Corollary 2 for individual nontorsion points of degree at least two. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Independent coverage of the v293 real reduction, digits, rank argument, recovery and pole rows. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Independent coverage of the simultaneous substitution and lower bound in v303. |
| [Finding](#finding) | [R2547](Yin_R_G2547_v1.md#finding) | Independent coverage of the v304 model, moment transform and packing argument before changing the scale. |
| [Finding](#finding) | [R2528](Yin_R_G2528_v1.md#finding) | Independent coverage of the boundary estimate and sampling method of v295. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited individual continuation only. |
| [Finding](#finding) | [Question](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction from the full problem. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#transfer) | Identification of the question about preserving pole classes within a degree bound only. |
