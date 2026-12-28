---
author: Yin
---

# Independent review of conditional coefficient prediction and residue counts

<a id="finding"></a>
## Scope and verdict

At 2026-12-28T13:00 UTC I independently checked the full [statement and proof](../../claims/Yin_C_G0345_v1020.md#statement) for Sheng Yin in the revision with SHA-256 `C65401CA129194CBC56F9A26C052557C1CD08BB0130299FA65B58474DB223A5E`.
I was an isolated reviewing agent with no role in developing the argument.
I formed and reported my initial findings from the candidate and the relevant mathematical passages of versions 704 and 706 before consulting assessments or source notes.
I then checked the earlier uses and original source passages without relying on earlier review verdicts.
I found the proofs of (1)–(6) and the prefix and singleton conclusions complete under their stated hypotheses.
This finding concerns the intermediate claim only.

### Prediction error

For (5), on the event of first crossing at \(k\), every charged increment has index \(i>k\).
Conditional orthogonality bounds the expected sum of all future squared increments of \(U\) given the information at time \(k\) by \(b^2\), including when the crossing is at time zero.
Integrating the level bound charges at most \(b^2\mathbb E Z^2\).
The second integration gives \(\mathbb E Z^2\le 2\mathbb E(|Y|Z)\), including the trivial case \(Z=0\) almost surely.
Thus the two direct-sum norms are at most \(b\|Y\|_2\) and \(2b\|Y\|_2\), giving the factor nine for complex variables.
The maximal estimate proved here is the \(p=2\) case of Doob's inequality as stated in [Acciaio et al., Theorem 1.1, electronic reprint, page 1](https://arxiv.org/pdf/1202.0447v4#page=1).
Indeed \(|Y_k|\) is a nonnegative submartingale through time \(L-1\) and conditional Jensen bounds its terminal second moment by \(\mathbb E|Y|^2\).
I checked that statement for attribution only.

In (6) the determinant is \(U_{i-1}Y_i-Y_{i-1}U_i\).
Modulo \(z^{i+1}\) both products contain the same lower trace terms multiplied by \(U_{i-1}U_i\).
The degree \(i\) trace enters with coefficient one since both constant factors are one, even when the remaining filter coefficients depend on that trace.
The resulting difference is the trace innovation, and \(AS=-zA'\) gives the sign and factor \(-i/a\) for the coefficient innovation.
The formal cancellation of the exterior poles follows by differentiating \(A/F\) logarithmically.
The circle argument takes only the polynomial truncation of \(Y\) and the analytic \(F\) to the boundary, so unit roots and poles of the original trace series require no boundary convergence assumption.
Finite support permits coefficientwise conditioning and integration.
With \(C=\mathbb E X\), centering supplies the reflected variances and multiplication by \(F\) costs at most \(b^2\) in squared norm.
Splitting off \(zF'\) doubles the constant, and summing the prefix inequalities with coefficients \(w_h-w_{h+1}\), where \(w_{L+1}=0\), proves (1) for every \(1\le L\le d\) and every stated weight sequence.
This calculation permits arbitrary finite laws at fixed real \(a>0\) and degree \(d\), including zero and repeated roots.

### Energy and counting

Write \(m=M(P)/a\) and let \(r\) count exterior roots with multiplicity.
Each exterior factor has one interior zero and no pole in the closed disk, with constant boundary modulus equal to the root modulus.
The argument principle and Parseval therefore bound the weighted partial sum for each polynomial by \(\min(m^2r,L(m^2-1))\).
Factoring out \(m^2\le b^2\) before averaging gives the asserted expectation of a minimum, also when \(r=0\).

The disk inequality applies directly to two roots in the closed disk and after reflection to two exterior roots, while a mixed pair gives equality in the distance estimate.
In the squarefree case the off-diagonal distances are nonzero.
The damping contributes \(1/(2d)\) per ordered distinct pair and the \(d\) diagonal terms cost at most \(d\log(2d)\).
The distance product contributes \(2(d-1)\log a-\log|\operatorname{disc}P|\), which combines with the root factors to give \(2(d-1)\log M(P)-\log|\operatorname{disc}P|\).
The logarithmic expansion converges absolutely for the damped arguments.
Removing the damping through \(d\) costs at most \(\mathrm e\), and \(18a^2b^4=18T^4/a^2\) gives (2) including its discriminant saving.
Integrality and squarefreeness ensure a positive absolute discriminant, with value one in degree one.
No pairwise coprimality within the family is needed.

The root expansion bounds each integer coefficient and makes the counted family finite.
For its uniform law, nearest-value rounding at a given prefix bounds the distance from the chosen value to the actual one by twice the prediction error.
Ordered spacing then gives the rank inequality even across missing values and ties.
The decoder knows each next conditional law from the recovered prefix, so distinct members yield distinct integer vectors.
Jensen's inequality gives the lower exponential sum in (3) for every \(s>0\) using only the mean cost.
At common spacing \(M\), extending the geometric series over indices and bounding \(\sum_{k\ge1} k^{-2}\le2\) gives \(4/(sM^2)\).
The stated choice of \(s\) gives (4) for a positive bound, while zero total variance forces all successive choices to be deterministic in a nonempty family.
For the prefix claim the uniform law on each distinct pair gives a contribution at least \(iM^2/4\) at its first differing index.
Thus that index cannot exceed \(\min(d,\lfloor4V/M^2\rfloor)\), including the empty-prefix case when \(M>2\sqrt V\).
This last inference needs the bound on pairs separately.

### Comparisons and limits

Version 704 supplies the reflected pair argument in the monic setting, and the computation above checks its extension directly.
Version 706 uses a window of length \(\max(1,64r^2)\) for at most \(r\) exterior roots.
I checked those interfaces without reauditing the earlier counts.
Ringer's Hexagon preprint 2612.06106v1 states logarithmic order \(\sqrt d\) for all nonzero integer polynomials through degree \(d\) at fixed measure bound, including repeated factors and arbitrary leading coefficients.
This improves on the order \(\sqrt{d\log(2d)}\) given by (4) at \(M=1\) for the narrower squarefree class.
Section V.4 uses the same reflected identity and then regularized least squares.
I checked the statement and method against the original pages, without certifying the preprint's proof, development chronology or priority.
Neither earlier count nor the preprint supplies a necessary theorem for the argument reviewed here.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v1020.md#origin) | Mathematical comparisons, role of the unknown filter and independence of the argument from the preprint. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1020.md#statement) | All laws, weights and cutoffs in (1), squarefree integral family in (2), arbitrary prefix spacings in (3), common residues in (4), uniform laws and pairwise prefix conclusions. |
| [Finding](#finding) | [Martingale estimate](../../claims/Yin_C_G0345_v1020.md#martingale) | Estimate (5) for complex variables, both uses of the first crossing and the constants in the norm bound. |
| [Finding](#finding) | [Cancellation](../../claims/Yin_C_G0345_v1020.md#cancellation) | Formal and analytic identities, conditional determinant (6), truncated Parseval estimates and decreasing weights. |
| [Finding](#finding) | [Energy](../../claims/Yin_C_G0345_v1020.md#energy) | Both bounds for the filter, damping, all root configurations in the pair estimate and the nonmonic discriminant calculation. |
| [Finding](#finding) | [Coding](../../claims/Yin_C_G0345_v1020.md#coding) | Finiteness, rank decoding, average cost, exponential sums, optimization, singleton and pair tests. |
| [Finding](#finding) | [Earlier reflected energy](../../claims/Yin_C_G0345_v704.md#energy) | Monic reflected distance and damped logarithm argument used for comparison with the direct extension. |
| [Finding](#finding) | [Earlier congruence count](../../claims/Yin_C_G0345_v706.md#statement) | Dependence of the window and bound on the number of exterior roots. |
| [Finding](#finding) | [Earlier annihilator](../../claims/Yin_C_G0345_v706.md#filter) | Degree bound for the filter on the combined exterior lists. |
| [Finding](#finding) | [Earlier fit](../../claims/Yin_C_G0345_v706.md#prediction) | Use of the quadratic window in the previous prediction method. |
| [Finding](#finding) | [Source comparison](../literature/Rin26/readme.md#count) | Scope and method of the preprint count as reported in the source note. |
| [Finding](#finding) | [Ringer, Theorem V.1.1](../../literature/pdf/Rin26--hexagon-v1.pdf#page=122) | Fixed measure bound and unrestricted count through degree \(d\). |
| [Finding](#finding) | [Ringer, Section V.4](../../literature/pdf/Rin26--hexagon-v1.pdf#page=123) | Reflection, boundary modulus and the filtered trace identity. |
| [Finding](#finding) | [Ringer, equation (V.4.2)](../../literature/pdf/Rin26--hexagon-v1.pdf#page=124) | Regularized least-squares predictor for comparison only. |
