---
author: Yin
---

# Independent review of rounding in a prescribed polynomial residue class

<a id="finding"></a>
## Finding on C933 v214

At 2026-12-28T14:28 UTC I found the full argument of [C933 v214](../../claims/Yin_C_G0933_v214.md#statement) valid at its stated scope, including (1) through (7).
I acted for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the candidate and the necessary mathematical inputs before consulting dependency decisions and earlier findings.
I received no development discussion, draft, strategy or author defense.
The initial candidate had SHA-256 `254FA13D96452A676CD529E301902E11FBAC929B1581E4FF327FB58CDE54B14B`.
I flagged the joint citation in the projection argument because v213's smoothing section gives the radial estimate while v210 states the reflected root formula.
I checked the separate references in the corrected candidate with SHA-256 `966BFAFA25B10238D7A003DB3AF93B2895756C6DF733A39DFA285E8227D37980` before assessment.
Restoring the original link in memory reproduced the initial digest.

### Arbitrary exceptional coefficients

For the present monic irreducible \(P\) with \(P(0)=1\) and \(\mu>0\), the nonzero class of \(BR\) modulo \(P\) makes \(BR/P^n\) an infinite integral germ.
At the final level \(k=n\) in v213, reversing the divisions before rounding gives an integral sum of remainders plus \(P^n\) times the real quotient.
The first remainder represents the nonzero class \(y_n X^j\), and negating the quotient preserves the distances, also when the quotient vanishes.
The weight gives \(t=n\mu+n\delta(g)\), with no separate smallness conclusion about \(M\).
The volume comparison for arbitrary translates imposes no pointwise lower bound on this class.

Continuity of \(g\) gives uniform radial convergence of \(|W|\) to \(e^{-ng}\), enough for the maximum principle on growing disks and radial Parseval for \(BUW\).
This also works at circle roots and requires no convergence of the phase.
Subtracting the nonintegral errors outside \(I\) changes only finitely many coefficients and has squared norm \(D_I(BS)^2\).
Through the \(k\)-th nonzero integer outside \(I\), the complete occupied list has length \(u\le k+q\) and input norm at least \(\sqrt{k}\).
Triangularity gives the exact output there even when the germ has interior poles.
The determinant and contractivity give a lower norm bound \(e^{-tu}\sqrt{k}\), while the coefficients of \(BUW-bE\) have norm at most \(\|BUe^{-ng}\|_2+D_I(BS)\).
Since \(u\le k+q\), maximizing over \(k\) proves (1).
The norm estimate for \(B\) uses \(\sup |B|\le |B|_1\), and integral shifts of \(S\) preserve \(U\) and all the distances.

Rounding the real maximizer \(1/(2t)\) down yields \(K(t)\sim1/(2\mathrm e t)\).
As \(t\downarrow0\), deleting \(o(t^{-1}\log(1/t))\) coefficients leaves a lower bound \(t^{-1/2+o(1)}\) in norm after subtracting a subpolynomial cost.
Up to \((1/2-\epsilon)t^{-1}\log(1/t)\) deletions the right side still dominates every subpolynomial cost for fixed \(0<\epsilon<1/2\).
Each progression telescopes against its own factor, and the other factors at most double the support apiece.
No factor vanishes modulo \(P\), since a root of unity would force \(\mu=0\) by irreducibility.
For fixed \(v\) the error grows by at most \(2^v\), proving (2) independently of the lengths and amplitudes.

### Common rational projection

The complement has trace \(\ell\) and the central range contains at least \(N/3\) monomials.
Independent integral columns give a nonsingular Gram matrix with integer entries, so the first qualifying index and its rational coefficients are determined before choosing any \(F,V,I,j\).
The analogy to a window fit is exact at the level of orthogonality to the shifts of \(A\), which imposes the recurrence for \(A\) on the residual.
On the circle each factor has modulus \(|z-\alpha|=\max(1,|\alpha|)|1-\bar w_\alpha z|\).
The radial inequality has difference \((1-r)(1-r|u|^2)\ge0\), so the prefactor in \(O\) pays for all \(\ell\) factors and the mean of \(\log|O/A|\) is \(\eta\).
The logarithms are integrable even at the finite pole set.
The pointwise logarithmic difference is at most \(\log(1+|FU/A|)\), and \(\|FU/O\|_2\le M_F\) controls its excess over \(\log|O/A|\) after integration.
For \(0\le j<n\), the new radius \(r^{n/(n-j)}\le r\) preserves the displacement and gives a lower modulus bound at least \((1-r)^\ell\).
The new remainder \(X^m F\) avoids \(P\), so (1) gives the middle line of (4), including \(j=n-1\).
At \(j=n\) the integral polynomial \(X^m F\) itself gives the upper bound.

### Finite minima and shrinking records

Every listed pair gives an admissible \(Q=F+AV\), and \(\deg(FS)<N\) and \(m+\deg V<N\) follow from \(N\ge3w\).
At \(D=d\) the quotient is zero.
The joint height at \(Q=1\) is at most \(\log C\), so a minimizer exists by the finite coefficient bound \(|Q|_1\le 2^w C\).
Each division adds at most \(1+C\) times the current dividend length to the sum of lengths.
At most \(w-\ell\) steps thus suffice for the bound \(H\), and evaluating at all roots preserves the unit resultant condition.
Since \(r\ge1/2\), the chosen parameters give \(\eta\le1/(2s)\) and \(M_F\le1/s\) throughout the list.
Comparison in both directions proves (5).

The weight is the sum of squared moduli of \(1\) and the rational polynomial \(T^s\).
The autocorrelations are rational and the matrices are positive definite.
The complementary minor gives the stated predictor ratio.
In C147 v77 take degree bound \(sN\) and predictor degree \(a=(sN)^2\).
The logarithmic error is uniformly bounded because \((sN)^2/(a+sN)\le1\), including constant weights.
The pointwise difference from \(2s\log^+|T|\) is between zero and \(\log2\), so taking minima and dividing by \(2s\) gives (6) with an absolute constant.

Failure of the full gap would give shrinking strict records by attainment at each degree bound and strict descent.
Below the strict Smyth threshold these minimizers are monic irreducible reciprocal after normalization and have constant term one.
For any admissible \(Q\), selecting each negative order of \(Q/P^n\) once picks exactly \(P\), since no root cancels or is torsion.
Thus the selected logarithmic measure is \(\mu\) while the joint height at the minimum is \(n\mu+H_{n,D}\).
The resulting lower bound contradicts \(H_{n,D}=o(\log(1/\mu))\) along any such subsequence with \(n\mu=o(\log(1/\mu))\).
The error in (6) divided by \(\log(1/\mu)\) tends to zero uniformly for \(s\ge1\) and arbitrary \(D\ge d\).
Taking \(1/s=o(n\mu)\) gives \(t_0\sim n\mu\) separately.
The sufficient upper bound on the rational minimum remains open.

### Fixed polynomial and increasing projection length

For fixed \(P,n,F\), taking \(N\to\infty\) before \(r\uparrow1\) in (4) proves logarithmic convergence.
Without circle roots the \(L^2\) error tends to zero since \(|A|\) is bounded below.
Coordinatewise distance to the integers contracts differences in bilateral \(\ell^2\), and the shift by \(m\) preserves the norm of the distances.
For \(n=1\) this identifies the energy in C345 v653 without its scalar averaging assertions.

With a circle root, \(|U|_1\le\sqrt N\|U\|_2\) bounds \(|Y|_1\) uniformly.
Multiplying the partial fractions of \(1/P\) by \(Y\) gives polynomials \(Y/(P'(\beta)(X-\beta))\) since \(P\) divides \(Y\) and its roots are simple.
Expansion at infinity for roots of modulus at most one and at zero otherwise bounds their coefficients by \(|Y|_1/|P'(\beta)|\).
The chosen small fixed \(\delta\) works because the interval error is at most \(|F|_1\sqrt{3\ell(2\delta+1/N)}\) and \(F(\alpha)\ne0\).
For each eligible \(h\) the surviving terms come from the \(d\) starts just before the left endpoint or the last \(d\) starts inside the right endpoint.
Each start occurs for at most \(2d\) values of \(h\), giving a positive proportion of coefficients of magnitude at least \(c_0\).

On a block avoiding the forcing and with distances below \(\rho\), integrality forces the rounded recurrence on every complete window.
The stated block length gives more length-\(d\) states than possible distinct states.
Reversibility extends a repeated state periodically across the block and both ways forever.
Coprimality with every \(X^k-1\) forces this extension to vanish.
Hence the large coefficients are covered by bounded neighborhoods of the fixed number of forcing positions and of the positions with distance at least \(\rho\).
The latter number must grow at least linearly.
Convolution by \(P^{n-1}\) takes integral corrections to integral corrections and has norm at most \(|P^{n-1}|_1\).
This transfers the squared lower bound to \(FS\), and rounding its \(O_F(N)\) coefficients gives the upper bound.
These constants depend on the fixed inputs and give no uniform bound on varying records.

### Source coverage and limits

I found the mathematical citations adequate after the locator correction.
I checked the cited project arguments and the applicable findings at the scopes below, using the established uniform prediction and signed order estimates without repeating their complete antecedent proofs.
I used the recorded source inspections for Deninger's convention, Smyth's threshold and the scalar Fejér–Riesz statement without re-auditing the original publications.
The rationality argument uses autocorrelations directly and requires no rational spectral factor.
I did not inspect development history, test computational feasibility, or review Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0933_v214.md#origin) | Prescribed translates, scope of sparse corrections and comparison with all translates. |
| [Finding](#finding) | [Real lifts](../../claims/Yin_C_G0933_v214.md#statement) | All hypotheses, exceptional sets, integral changes and the last division in (1). |
| [Finding](#finding) | [Occupied positions](../../claims/Yin_C_G0933_v214.md#compression) | Radial norms, nonterminating germ, triangular compression, deletion thresholds and (2). |
| [Finding](#finding) | [Common projection](../../claims/Yin_C_G0933_v214.md#projection) | Choice of index, rationality, reflected roots and all levels of (3) and (4). |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0933_v214.md#test) | Both minima in (5), absolute error in (6) and all subsequence quantifiers. |
| [Finding](#finding) | [Rounding energy](../../claims/Yin_C_G0933_v214.md#circle) | Both alternatives of (7), the order of limits and dependence of constants. |
| [Finding](#finding) | [Last quotient](../../claims/Yin_C_G0933_v213.md#round) | Reverse division, residue and sign of the final correction for the power \(n\). |
| [Finding](#finding) | [Interpolants](../../claims/Yin_C_G0933_v213.md#lifts) | Nonzero residue in both constructions and degree before division. |
| [Finding](#finding) | [All translates](../../claims/Yin_C_G0936_v1.md#covering) | The volume argument leaves the prescribed translate undecided. |
| [Finding](#finding) | [Deninger](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of the 2009 preprint, total logarithm, root formula and circle singularities. |
| [Finding](#finding) | [Integer maximum](../../claims/Yin_C_G0345_v620.md#quotient) | Asymptotic constant only, independent of the earlier hyperbolicity assumption. |
| [Finding](#finding) | [Sparse compression](../../claims/Yin_C_G0345_v617.md#compression) | Occupied positions and determinant argument adapted to an exceptional set. |
| [Finding](#finding) | [Recurrence fit](../../claims/Yin_C_G0933_v166.md#statement) | Finite least squares comparison only. |
| [Finding](#finding) | [Reflected roots](../../claims/Yin_C_G0933_v210.md#statement) | The Gram determinant section gives the root measures and constant term of the logarithm. |
| [Finding](#finding) | [Radial displacement](../../claims/Yin_C_G0933_v213.md#smooth) | Circle inequality and continuity of the weight used for interpolation. |
| [Finding](#finding) | [Partner minimum](../../claims/Yin_C_G0933_v213.md#statement) | Degree and nondivisibility conditions, existence, joint height and unit variant. |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0147_v77.md#determinant) | Positive Toeplitz matrices, autocorrelations and determinant ratio. |
| [Finding](#finding) | [Uniform estimate](../../claims/Yin_C_G0147_v77.md#uniform) | Absolute error for a positive weight of degree at most \(sN\). |
| [Finding](#finding) | [Single factor](../../claims/Yin_C_G0345_v627.md#circle-zero) | Degree, zero, constant coefficient and absolute disk bound used for prediction. |
| [Finding](#finding) | [Dritschel and Rovnyak](../literature/DR10/Yin_U001.md#dr10-u001) | Page 2 of the author survey, scalar nonnegative trigonometric polynomial factorization. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Existence, irreducibility, reciprocity and reduction from failure of the gap. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed page 169, strict threshold for the reciprocal conclusion. |
| [Finding](#finding) | [Order conventions](../../claims/Yin_C_G0147_v290.md#selection) | Primitive polynomial of positive leading coefficient on nontorsion points. |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G0147_v290.md#partners) | Equation (3) for one copy at every negative order with unrestricted degree. |
| [Finding](#finding) | [Record inequality](../../claims/Yin_C_G0933_v213.md#limits) | Equation (14) with the full power in the height and one copy in the selection. |
| [Finding](#finding) | [Lehmer problem](../../tasks/Yin_T_G0002_v1.md#contract) | Domain and gap for the conditional implication only. |
| [Finding](#finding) | [Centered energy](../../claims/Yin_C_G0345_v653.md#statement) | Definition of the bilateral energy for a fixed class when \(n=1\). |
| [Finding](#finding) | [R2520](Yin_R_G2520_v1.md#finding) | Previous coverage of the v213 construction, regular weight, minima and record implication. |
| [Finding](#finding) | [R2113](Yin_R_G2113_v1.md#finding) | Distinction between coverage and one prescribed residue. |
| [Finding](#finding) | [R562 v757](Yin_R_G0562_v757.md#finding) | Integer maximum and asymptotic constant. |
| [Finding](#finding) | [R562 v754](Yin_R_G0562_v754.md#finding) | Triangular contraction and complete list of occupied positions. |
| [Finding](#finding) | [R2291](Yin_R_G2291_v1.md#finding) | Window projection convention only. |
| [Finding](#finding) | [R2515](Yin_R_G2515_v1.md#finding) | Root measure convention in v210. |
| [Finding](#finding) | [R1330](Yin_R_G1330_v1.md#finding) | Uniform estimate, degree endpoints and exact Toeplitz arithmetic. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Reduction to shrinking strict records and the Smyth threshold. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Uniformity for arbitrary integral pairs and signed selectors. |
| [Finding](#finding) | [R562 v790](Yin_R_G0562_v790.md#finding) | Fixed class and invariance under integral Laurent shifts. |
