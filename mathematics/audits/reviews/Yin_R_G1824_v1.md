---
author: Yin
---

# Geometric gain from two marked powers on the full exterior algebra

<a id="finding"></a>
## Independent finding on C928 v26

At 2026-12-15T08:00 UTC I found the [whole claim](../../claims/Yin_C_G0928_v26.md#statement) supported at its stated scope.
The chains, restrictions and descent identity (9) hold under the elementary data and size hypotheses alone.
The geometric estimates (4) and (5) follow under the stated functional hypotheses.
In the range of (5), a direct contradiction of the displayed inequality of Proposition 9.3 by this tensor is impossible for sufficiently large degree if at least one finite place has strict agreement (3).
This leaves both alternatives of the unrestricted Lehmer problem open.

I reviewed for Sheng Yin as a separate Codex agent outside proof development, with no collaborator dialogue, defense or repair role.
Before inspection I verified the working file's SHA-256 as `AD0EE3C8D69AA52E605FC13927B7AEA73FE43AFCC6DD38C6431ADC29ECF072E6`.
The review covers lines 1–411 before any assessment append.
I used the assignment, local rules, selected contracts and allocation, then the candidate, its necessary mathematical inputs and the original source statements.
I formed my first findings before consulting prior review conclusions, then checked the relevant source units, decisions and fixed dependency findings at the scopes below.
There was no project erratum file.
This finding makes no adoption or completion decision.

### Integral basis and restrictions

The characteristic polynomial of \(A_1^b\) retains multiplicities even when powers coincide.
Its constant term is a unit, so each companion and its full exterior action are unimodular.
For both parities of \(d\), the inverse shifts in the pairing of \(\phi_i\) with \(u_j\) stay between indices \(1\) and \(2L-1\le d-1\).
The basis completion is an integral shear.
In its exterior basis the two deletion and reinsertion signs cancel, and the commuting projections read individual bits.
Conjugation carries both summands of each projection onto the next pair.
Consequently the image of a condition on an interval is the entire translated coordinate summand, without assuming individual wedges map to basis wedges.

Every word has the same rank \(2^{d-L}\).
The union bound for early starts and independence on the disjoint blocks beginning at \(\ell\) give the two terms of \(\delta\) even if candidate runs overlap.
For shifts \(t<t'<\ell\), the earlier window's first retained run starts strictly after \(t'\) and fits in the later window.
A run in the latter starting still earlier would also fit in the former.
The common absolute start would force \(t'-t\) divisible by \(\ell\), which is impossible.
The most frequent residue therefore gives disjoint translates of rank at least \((1-\delta)2^d/\ell\) each.
Adding the blocks preserves the fraction for every finite \(\mathcal B\).
Unimodularity gives lattice bases on these summands, and the unused coordinate wedges give the complement.
Thus \(N>0\), \(R=D-\ell N\le\delta D\) and \(R/N\le\ell\delta/(1-\delta)\), including \(R=0\).

For the upper restriction, the largest degree is \(2(r-1)+\ell-1=5r-5\).
The \(5r-4\) rational evaluations suffice, and the output map applies the interpolating polynomials to the corresponding \(x_c\), including the singleton inputs.
In reverse the degree is at most \(3(r-1)=\ell-1\), so projection in the integral basis reads every product separately with no step beyond a chain.
Inverse evaluation on the three inputs and evaluation on the output give the stated shared labels and wire.
Transposing input maps preserves the allowed coefficient ring.
The ring argument uses monic division and unit differences, which suffice even with zero divisors.

### Descent, comparison and limits

For \(m\ge r\) prime to \(p\), each adjunction has a power basis starting at \(1\) over the preceding ring.
Products of these basis elements form an \(\mathcal O_v\)-basis of the final algebra containing \(1\).
At each root \(\xi\), the product of the differences from the other roots is the unit \(m\xi^{m-1}\).
Every factor is a unit in the commutative algebra.
This supplies the nodes also at ramified places and above two, independently of residue field size.

The projection \(\pi\) fixes all base coefficients.
Its linearity suffices because the four basis elements are multiplied **before** applying it.
Taking powers over the same algebra and grouping by point first leaves four matrices to expand, hence at most \(s^4\) terms for every \(n\).
The projected scalar can multiply one matrix over \(\mathcal O_v\).
All four maps are then contractions for the finite maximum norm.
No functional on the auxiliary algebra and no multiplicative projection are assumed.

For \(K=\mathbb Q(\mathrm i)\), the two cited comparison statements give the required rules conditionally, with a single \(H\) for every \(\lambda>0\).
The wire and shared label contribute \(a\log N\) and \(w\log r\) to \(T(N,r)\), respectively.
Folding the blocks at all four points gives (7) for ordinary sums.
At fixed data and \(\lambda\), the cost after division by \(n\) is at most \(4w\log(s)/n\).
It vanishes before varying any other parameter, giving (10) for each supported local functional.
For \(E=X_B-Y\ne0\) the identity slice and \(F_v(E)<1\) force \(F_v(Y)=1\).
The same local functional bounds both terms of the sum via (6).
With \(Y,E,v\) fixed, \(H(E)\) is finite and \(\lambda\log F_v(E)\to-\infty\), while the lower bound (10) is independent of \(\lambda\).
This gives (4), with \(E=0\) covered by the rational reverse restriction.

Eventually \(L-2\ell\ge d/4\) uniformly for \(2\le r\le C\log^3(3d)\).
The floor in the exponent is then bounded below by \(d/(8h)\), and \(2^{-h}>1/(2\sqrt d)\).
Thus \(r\ell\delta\to0\) uniformly, since the polynomial term is \(O_C(\log^9(d)/\sqrt d)\) and the other term decays exponentially in \(\sqrt d/\log d\) up to logarithmic factors.
In particular \(rR/N\to0\).
Projection onto the line through \(U,V\) has range at least \(a\), and the perimeter covers that range twice, so \(0<a\le w\) even for a segment.
Eventually \(R/N<4/(5r-4)\), so
\[
 (5-4/r)(1+R/N)^{a/w}\le (5-4/r)(1+R/N)<5 .
\]
This proves strictness even for varying widths, places, exponents and replacements.

### Arithmetic and scope of the obstruction

The \((1,0)\) slice exists already for \(r=2\).
Its first exterior degree at \(b=1\) gives the negative coefficient column.
The map from reciprocal perturbations in even degree to changes of this column is injective and has rank \(d/2\).
A least denominator \(q^J\) forces an actual entry of norm \(q^J\) above \(q\).
This verifies full observation without extending integral packing to nonintegral inputs.
For the integral inputs, the coefficient map \(c_i\mapsto c_i^p+pH_i(c)\) fixes the vector modulo \(p\) and improves precision \(u\ge1\) to \(u+1\) by the binomial expansion.
Starting at \(b/p^{v_p(b)}\) guarantees precision at least \(1+v_p(b)\), without requiring simple reductions.
The companion columns, minors and powers preserve the congruence, including simultaneous replacements at the same prime.

In the application, degree preservation gives simple powered spectra.
In orthogonal embedding coordinates each nonreal pair contributes its modulus twice.
Maximizing the products over exterior degrees includes the empty product, and the orthogonal sum takes the maximum over \(b\).
This gives \(t\mu\max b\) for the log operator norm, including \(t=0\).
In the displayed bases the identity slice alone has Euclidean norm \(\sqrt D\).
Voutier's strict bound applies to each nonzero nontorsion unit of degree \(d\ge2\) with \(\mu=d h_{\rm abs}(\alpha)\).
It forces \(d\to\infty\) along a shrinking sequence and \(1/\mu<\log^3(3d)/2\).

The finite menu gives a maximum over the chosen \(Y_v\).
A finite place of strict saving supplies a nonzero \(Y_{v_*}\), so subtracting the maximum gives at most the drop for that one choice.
A negative weighted sum ensures such a place when the infinite contribution is nonnegative.
The comparison retains the extra finite-place hypothesis in general.
With \(H_0>2\log(2)/\sigma\) and \(\sigma>0\), the source exponent satisfies \(0<\eta=\sigma/(2(\sigma+20))<1/2\), whence
\[
  \frac{3}{2^\eta-1}>3(\sqrt2+1)>7>5 .
\]
Thus even granting the height bounds cannot produce the strict excess over the stated loss.
The argument applies equally to cyclotomic padding under the same finite hypotheses.
It neither establishes a height saving nor excludes savings confined to infinity, other marked actions, tagged insertions or a decoder using positive Witt slots.

### Source completeness

I checked the retained Ope26k and Ope26l statements, conventions, contraction sign and numerical loss directly.
The existence theorem remains a hypothesis.
The Ope26l source unit's check of Proposition 9.3 is conditional on Theorem 9.1, and the comparison here uses only the displayed loss.
I accepted Voutier at statement and applicability depth without auditing its proof.
The interpolation attribution covers the field formula only.
For the symmetric-polynomial input to the earlier coefficient argument, Hungerford states the field version.
The monic reductions in its proof use integer operations on integral coefficients, and the elementary symmetric generators remain algebraically independent modulo \(p\) since the formal roots are algebraic over their field.
This checks the integral and reduction scope of the cited contraction.
I found no outstanding source issue affecting this implication.
The comparison with the earlier trimmed menu excludes a uniform fractional saving as the radius grows and leaves the general sign at bounded radius open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0928_v26.md#statement) | All data, tensor (1), finite conditions, quantifiers and conclusions (2)–(5). |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0928_v26.md#inputs) | Mathematical provenance, conditional assumptions and comparison boundaries. |
| [Finding](#finding) | [Functionals](../../claims/Yin_C_G0928_v26.md#functionals) | Placement, widths, wire, shared label, folding, (6)–(7) and quantifier order. |
| [Finding](#finding) | [Chains](../../claims/Yin_C_G0928_v26.md#chains) | Integral duals, (8), word summands, run probabilities, disjoint translates and lattice complement. |
| [Finding](#finding) | [Products](../../claims/Yin_C_G0928_v26.md#products) | Both restriction directions, degree endpoints, transposes, ring interpolation and rational estimates. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0928_v26.md#descent) | Free algebra, unit differences, all powers in (9), integral maps, fixed term count and (10). |
| [Finding](#finding) | [Replacement](../../claims/Yin_C_G0928_v26.md#replacement) | Zero and nonzero errors, finite norm, two limits, uniform remainder and strict constant in (5). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0928_v26.md#arithmetic) | Full coefficients, true denominators, power congruences, normal metric, entry norm and height range. |
| [Finding](#finding) | [Placewise comparison](../../claims/Yin_C_G0928_v26.md#placewise) | Finite list, weights, signed and positive bounds, extra finite-place condition, maximum and strict loss. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0928_v26.md#limits) | Padding, excluded extensions and scope relative to the original problem. |
| [Finding](#finding) | [Ope26k unit](../literature/Ope26k/Yin_U001.md#ope26k-u001) | Global and supported local functional properties only, conditionally. |
| [Finding](#finding) | [Ope26k placement](../../literature/pdf/Ope26k.pdf#page=5) | 9 December 2026, pp. 5–7, grouping, norms, direct sums and wire normalization. |
| [Finding](#finding) | [Ope26k Theorem A.1](../../literature/pdf/Ope26k.pdf#page=6) | Parts (1)–(3), common geometric functional and supported finite-place rules at statement depth. |
| [Finding](#finding) | [Ope26l unit](../literature/Ope26l/Yin_U001.md#ope26l-u001) | Theorem 9.1 interface and existing conditional inspection of Proposition 9.3. |
| [Finding](#finding) | [Ope26l conventions](../../literature/pdf/Ope26l.pdf#page=41) | 11 December 2026, pp. 41–42, half-perimeter including segments, grouping and place norms. |
| [Finding](#finding) | [Ope26l Theorem 9.1](../../literature/pdf/Ope26l.pdf#page=42) | Common functional, full support measure, (9.1)–(9.3) and finite-place folding. |
| [Finding](#finding) | [Ope26l Proposition 9.3](../../literature/pdf/Ope26l.pdf#page=44) | Hypotheses, constants and (9.4) for comparison only. |
| [Finding](#finding) | [Ope26l exterior identity](../../literature/pdf/Ope26l.pdf#page=46) | Deletion sign in the calculation leading to (10.1). |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, §3.3(i), (3.3.1)–(3.3.2), distinct rational nodes within the recorded field scope. |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure of a monic minimal polynomial and absolute height. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | Author v2, printed pp. 322–323, (2) and (5) only. |
| [Finding](#finding) | [Voutier unit](../literature/Vou96/Yin_U001.md#height) | Corollary 2, strict bound in degree at least two. |
| [Finding](#finding) | [Voutier original](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Author v1, pp. 1, 3–4, normalization, hypotheses and first bound in Corollary 2. |
| [Finding](#finding) | [Full powers](../../claims/Yin_C_G0911_v1.md#digits) | Only (3) and its proof for the complete multiset at every prime and exponent. |
| [Finding](#finding) | [C911 selection](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected congruence argument and evidence, without the window hypothesis. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Independent coverage of (3) including repeated residues and two. |
| [Finding](#finding) | [Coefficient contraction](../../claims/Yin_C_G0904_v244.md#digits) | Universal coefficient polynomials and gain of one digit per iteration only. |
| [Finding](#finding) | [C904 selection](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Identified the adopted contraction, first-digit support and review. |
| [Finding](#finding) | [R0562 v1967](Yin_R_G0562_v1967.md#finding) | Independent contraction check at arbitrary multiplicity. |
| [Finding](#finding) | [First digit](../../claims/Yin_C_G0904_v239.md#frobenius) | Supporting characteristic-\(p\) identity for the full power operation only. |
| [Finding](#finding) | [R0562 v1960](Yin_R_G0562_v1960.md#finding) | Independent first-digit check in that supporting comparison. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=280) | Chapter V, §2 appendix, printed pp. 252–255, Proposition 2.20 and its monic reduction argument for the symmetric-polynomial input. |
| [Finding](#finding) | [Exterior norm](../../claims/Yin_C_G0926_v1.md#statement) | Singular products, normal eigenvalue moduli and degree zero only. |
| [Finding](#finding) | [C926 selection](../../claims/Yin_C_G0926_v1.md#decision-simultaneous-slope-bound) | Source of the expansion identity, with no use of a slope estimate. |
| [Finding](#finding) | [R1491](Yin_R_G1491_v1.md#finding) | Independent expansion check, including nonreal pairs. |
| [Finding](#finding) | [C910 domain](../../claims/Yin_C_G0910_v16.md#statement) | Degree and reciprocal perturbations for the observation comparison. |
| [Finding](#finding) | [C910 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the fixed-endpoint space and least denominator. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation threshold, used for comparison only. |
| [Finding](#finding) | [Earlier menus](../../claims/Yin_C_G0928_v25.md#statement) | Comparison only, distinguishing the two signed requirements. |
| [Finding](#finding) | [Full menu](../../claims/Yin_C_G0928_v25.md#height) | Positive lower bound for that list only. |
| [Finding](#finding) | [Trimmed menu](../../claims/Yin_C_G0928_v25.md#trimmed) | Normalized obstruction as the radius grows. |
| [Finding](#finding) | [Tagged insertion](../../claims/Yin_C_G0928_v25.md#insertion) | Separate placement and transports outside (1). |
| [Finding](#finding) | [R1799](Yin_R_G1799_v1.md#finding) | Earlier independent coverage of menu and insertion comparisons only. |
| [Finding](#finding) | [Exterior permutation](../../claims/Yin_C_G0926_v27.md#exterior) | Original operator versus periodic lift, motivation only. |
| [Finding](#finding) | [R1807](Yin_R_G1807_v1.md#finding) | Independent coverage of that distinction only. |
| [Finding](#finding) | [Ope26m unit](../literature/Ope26m/Yin_U001.md#ope26m-u001) | Lemmas 6.2–6.3, comparison with Witt-slot methods only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected research scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original polynomial question and completion boundary only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure and both alternatives, without completion review. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026, full arithmetic observation and scope only. |
| [Finding](#finding) | [S12](../../strategies/Yin_S_G0012.md#calibration-gates) | Denominator, padding and dimension comparisons only. |
| [Finding](#finding) | [S17](../../strategies/Yin_S_G0017.md#next-step) | Scope of the separate recovery question on a common lift. |
