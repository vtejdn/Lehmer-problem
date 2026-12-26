---
author: Yin
---

# Independent review of one-step recovery from past angles

## Finding

At 2026-12-26T09:57 UTC I found no mathematical gap in [C933 v133](../../claims/Yin_C_G0933_v133.md#statement).
The directional estimate (5), the gain (12) with its independence hypothesis, the counterexample, the translated observation (13) and the compensation lemma (15) are supported in their stated scopes.
In particular the bound in (5) holds for every finite \(m\) satisfying (2), with no upper bound on \(m\).

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I checked the entire working candidate, lines 1–399, 21,242 bytes, SHA-256 `32DACDC56465B22D3965CBB7E55EBA4BC4805618753F7CD739E774C6EC57DCA0`.
I received the fixed input, assignment, original objective and startup facts.
I formed my findings from the candidate and the mathematical passages of its inputs before consulting the selected decisions, source inspection evidence and earlier reviews and bindings.
I used no development dialogue, defenses, drafts or other routes.
This intermediate review makes no adoption or Task decision and includes no formal verification.

### The past and its truncations

For a nonempty selection, \(\sigma>0\).
On complexification the shift on the polynomial terms at \(\beta\) is triangular with diagonal \(\beta^{-1}\).
The factors belonging to other roots annihilate their terms and are invertible on this subspace.
Independence of the powers of the lag and conjugate pairing thus give \(|\det S|=e^{-\sigma}\) with the stated multiplicities.
Exponential decay gives a finite counting norm.
Deleting coordinate zero gives \(S^*S=I-a^*a\), so \(S\) is an invertible contraction and \(1-\|a\|^2=e^{-2\sigma}\) by determinants.
In particular \(\|F_i\|^2\le 2R^2\) at every lag.

The exact Gram matrix is \((R^2/\mu)(I-(S^m)^*S^m)\).
At fixed input the sum of the squared tails of a finite orthonormal basis tends to zero and dominates \(\|S^m\|^2\).
This gives eventual (2) without requiring a uniform starting length.
For \(u=F_i^*(1)\), the full row is \(V_{ij}=Ru_j/\sqrt\mu\) and \(\|u\|^2=V_{ii}\).
The sum of its squares is \(R^2V_{ii}/\mu\), and homogeneity in (1) gives a fourth power sum at most \(R^4\kappa V_{ii}^2/\mu\).
These are the two bounds in (6) before truncation.
Only the definition in v108 (1) is needed, so no hypothesis that \(\sigma/\mu\to1\) enters.

### Covariance and the error in a direction

Joint sign symmetry centers the compensated sines.
The Gaussian phase has covariance \(T=V+W\), including for singular \(W\) by a linear representation.
Its characteristic function at the sum and difference of two coordinate vectors cancels the diagonal multipliers in the sine product and leaves \(\cosh T_{ij}\) and \(\sinh T_{ij}\) as in (7).
Mixed sine and cosine products vanish under simultaneous negation.
The background cosine second moment is \(B_{ij}+d_i d_j\).

In each standard normal coordinate of \(U\), integration by parts has zero boundary term because the compensated sine is bounded.
The expected compensated cosine is \(d_i\) by independence and the variance \(T_{ii}\).
Thus \(\mathbb E[b(Y)U^*]=MF\).
Both cross covariances of \(b(Y)\) with \(MFU\) equal \(MVM\), as does the covariance of \(MFU\).
Their net contribution is \(-MVM\).
With \(v=V_{ij}\) and \(w=W_{ij}\), the scalar remainder in (7) contains \(\sinh(v+w)-v\), retaining the linear interference.

Positivity gives \(\sum_j L_{ij}^2\le\|L\|L_{ii}\) for each \(L=A,B,W\).
The diagonal bounds \(1,1,C_0\) give (8) and \(|w|\le C_0\).
At \(v=0\), removing \(A+MWM\) leaves \(A_{ij}(\cosh w-1)+B_{ij}\sinh w+d_i d_j(\sinh w-w)\) in entry \(i,j\).
The first and last terms each cost at most \(e^{C_0}w^2/2\), and the middle term costs at most \(e^{C_0}|B_{ij}||w|\).
Cauchy–Schwarz and symmetry give
\[
 \mu\|\Sigma_0\|\le C+C_0+e^{C_0}(C_0\sqrt C+C_0^2).
\]
This bound is independent of \(R\) for fixed \(C,C_0\).

For the difference in (10), the hyperbolic cosine increment costs \(O(|v|(|w|+|v|))\), the hyperbolic sine increment costs \(O(|v|)\), and its remainder after subtracting \(v\) costs \(O(|v|(w^2+v^2))\).
These bounds follow by integrating the derivatives on \([-2R^2-C_0,2R^2+C_0]\).
They cover either sign of \(w\) and the diagonal.
Write \(L_{ij}=|A_{ij}|+|W_{ij}|\) now, and put \(D_1=\sqrt C+C_0\).
Before multiplication by the constant in (10), the row bounds from (6) and (8) are
\[
\begin{aligned}
 \sum_j |v|^2(L_{ij}+|v|)
 &\le 2R^4\sqrt\kappa\,(D_1+\sqrt2 R^2)/\mu,\\
 \sum_{j:\,|v|\le\delta}|v||w|L_{ij}
 &\le \delta C_0D_1/\mu,\\
 \sum_{j:\,|v|>\delta}|v|(|w|L_{ij}+B_{ij})
 &\le 2R^4\sqrt\kappa\,(C_0D_1+\sqrt C)/(\mu\delta).
\end{aligned}
\]
The first two lines use \(\|L_{i,\cdot}\|_2\le D_1/\sqrt\mu\) and Cauchy–Schwarz.
The last line uses \(\sum_{|v|>\delta}v^2\le\delta^{-2}\sum_j v^4\).
Symmetry converts each absolute row bound into an operator bound.
For the remaining small entries, the absolute quadratic form is bounded by \(\delta |x|^{\mathsf T}B|x|\le C\delta\|x\|^2/\mu\) using entrywise nonnegativity.
This avoids any row sum assumption on \(B\).
For a nonempty selection every unit vector has a positive fourth power sum, so \(\kappa>0\).
Taking \(\delta=\kappa^{1/4}\) once \(\kappa\le1\) gives (11).

The direction in observation space is \(M^{-1}F\Gamma^{-1}\eta\).
Its squared norm is at most \(c^{-2}\langle\eta,\Gamma^{-1}\eta\rangle\le2\mu/(c^2R^2)\).
The residual is centered, so evaluating its covariance in this direction proves (5) with exactly the displayed \(C'\).
This controls the error covariance in operator norm for all deterministic unit directions.
It gives no dimension-free bound on the expected squared norm of the entire error.
The vanishing remainder may depend on \(R\).
The limit in \(P\) comes first, and \(c,C,C_0\) stay fixed when increasing \(R\).

### Innovation and conditioning

Similarity of \(SS^*\) to \(S^*S\) gives the single exceptional eigenvalue \(h=e^{-2\sigma}\) on \(J\).
Writing \(q=1-h\), the two Gaussian variances on \(J\) are \(q\) and \(qh\), both positive.
The empty selection separately has unit density on the zero space and zero gain.

The independent summands give \(\operatorname{Cov}U=I\) and \(\operatorname{Cov}(W_0,U)=Q\).
Thus \(\xi=W_0-QU\) has covariance \(QH\) and zero cross covariance with \(U\).
Orthogonal row spaces in standard normal coordinates imply independence.
Independence of \(\mathcal A\) from the generating pair gives the product law of \(\xi,U,\mathcal A\), so adjoining \(O\) to \((U,\mathcal A)\) preserves independence from \(\xi\).
Consequently \(W_0\) has law \(N_J(QU,(QH)|_J)\) given \(U,O\), with no such assertion given \(O\) alone.
The test center is computable from \(O\) and bounded at each fixed input since \(m\) is finite and both inverses exist.
Translation on \(J\) preserves the normalized Gaussian density's integral.
The center is measurable, and its boundedness and finite Gaussian second moments ensure log integrability.

Given \(U,\mathcal A\), write \(u=\langle\eta,U\rangle\) and \(\widehat u=\langle\eta,\widehat U\rangle\).
The numerator and denominator quadratic terms before division by twice their respective variances have expectations \(qh+q^2(u-\widehat u)^2\) and \(qh+q^2u^2\).
The log normalizers contribute \(-\log h/2=\sigma\).
Averaging cancels \(q(u^2-1)/2\) and leaves the loss \(q\,\mathbb E[(u-\widehat u)^2]/(2h)\).
Since \(q/(2h)=\int_0^\sigma e^{2t}\,dt=\sigma(1+O(\mu))\) for \(0<\sigma\le\mu\), (5) gives (12) even when \(\sigma/\mu\to0\).

Fresh independent sampling preserves the proposition's law of \((X,U,Z)\).
For a preassigned innovation, the example with \(X=0\) instead has standard normal \(Z_0=\langle\eta,\xi\rangle/\sqrt{qh}\) independent of \(U\), all other coordinates zero.
Here \(A=B=0\), \(d_i=1\) and \(W\) has norm and maximum diagonal one, admissible for \(\mu\le1\) and \(C_0=1\).
Yet \(e^{\mathrm i(Y_0-F_0U)}=e^{\mathrm i Z_0}\) is measurable from both \((U,Y)\) and \(\xi\), with variance \(1-e^{-1}>0\).
This disproves residual independence under just the proposition's hypotheses.
It leaves the regression valid and explains why the corollary assumes independence from the pair.

### Translation and adjusted fields

The bilateral sequences in v126 satisfy the forward recurrence with the selected multiplicities.
Monicity and integrality propagate the first \(d\) translated phases modulo \(2\pi\).
For \(0\le k<N\) and \(0\le\ell<m\), the indices range from \(n-N-m\) to \(n-2\).
Subtracting the part known from \(W_{<k}\) leaves \(S_i^{-(k-\ell)}S_i^k=S_i^\ell\) in each summand, including lag zero immediately before the new step.
The full translated point is a function of \(U_{k,i_*}\) and the displayed auxiliary tuple.
The external direct sum and independent times make the tuple independent of \((W_{k,i_*},U_{k+1,i_*})\) before observation.
The estimator needs only \(O_k\).

For each other summand the past restriction has norm at most one and squared row norms at most \(2\sigma_i\).
Its covariance contribution is \(r_i^2\) times the restriction times its adjoint.
Independence adds these matrices, so \(2\mu\sum_{i\ne i_*}r_i^2\le C_0\) gives both required bounds since \(\sigma_i\le\mu\).
No independence after conditioning on the translated point is used.

The field iteration starts from ones on the full interval and is independent of the terminal length.
The two-copy Haar substitution gives nonnegative cosine covariances by the square expansion in v126.
Left extension preserves the shifted Haar law since \(P(0)\ne0\).
The uniform log partition increments increase to \(p_P(\mu)\), and the adjusted mean at each site dominates the corresponding prefix increment divided by \(\mu\).
Thus for fixed \(P,N,m\) and sufficiently large \(n\), all the required means are at least \(3c_*/4\) by using the last \(N+m\) sites.
Only \(N\) fields are deleted in the comparison.
The quadratic bound from the fixed point in v126 (14) controls nonnegative cosine test vectors, and entrywise nonnegativity extends it to all signs by taking absolute values.
For sines, the Fourier expansion maximizes the offset integral at zero.
Conjugating its nonpositive log Hessian by the inverse field matrix gives \(A\preceq\operatorname{diag}(m_j^n/h_j)\preceq\mu^{-1}I\) on the selected sites as in v122.
Inversion preserves the law, and restriction and reversal preserve both operator bounds and the cosine entry signs.
The required \(n\) may depend on \(m\), while the regression constants do not.

### Compensation

Condition on the permitted independent data.
Every occurrence of an index, including repeated filter terms, is charged its weight in (14).
For each common shift position a given index receives at most the merged weight at one base.
For varying bounded integer offsets one sums over finitely many offsets with multiplicity at most \(D_0\).
Real coefficients suffice for lifted phases, and integer coefficients make the filter well defined modulo \(2\pi\).
For a row \(i\), (14) and (6) bound \(\sum_{u,k} w_u|V_{i,j_{uk}}|^4\) by \(4L_0R^8\kappa\).
Expanding the covariance uses at most \(D_0^2\) terms with coefficient modulus at most \(D_0^2\).
The fourth power of a sum of \(s\) terms costs at most \(s^3\) times the sum of their fourth powers.
Summing over the first filter gives \(\sup_t\sum_u w_u|\Lambda_{tu}|^4=O_{R,D_0,L_0}(\kappa)\) with no bound on the largest lag and no use of (2).

The Gaussian characteristic function gives \(\mathbb E_U H_t=0\) and its value for \(P_t-P_u\) yields \(\mathbb E_U H_t\overline{H_u}=e^{\Lambda_{tu}}-1\) for the centered terms.
Since \(|\Lambda_{tu}|\le2R^2D_0^4\), the absolute covariance is bounded by \(e^{2R^2D_0^4}|\Lambda_{tu}|\).
Hölder's inequality for the product weights gives a second moment \(O_{R,D_0,L_0}(\kappa^{1/4})\).
The score is Lipschitz in the supremum norm with constant at most \(\sup_t|H_t|\le1+e^{R^2D_0^4}\) because the weights sum to one.
A net of radius \(\tau/[2(1+e^{R^2D_0^4})]\) changes the score by at most \(\tau/2\).
The probability is at most \(4/\tau^2\) times the net size times the uniform second moment bound.
This proves (15) for each measurable test without selecting nets measurably across the independent parameters.
It gives no simultaneous guarantee for an unbounded collection of tests or permission to condition on data revealing \(U\).

### Source evidence and scope

I checked the selected decisions and the relevant findings and bindings in R2123, R2138 and R2142 after my mathematical review.
The first 16,384 bytes of v108, 32,720 bytes of v122 and 38,754 bytes of v126 respectively match the SHA-256 digests in those findings.
The earlier coverage concerns the indicated input passages only.
In particular v122's finite forward interval and Frobenius estimate do not supply the uniform operator estimate here.

I found no unresolved source issue affecting this argument.
I used the local source records without reopening the originals or auditing their proofs.
Smy08, arXiv:math/0701397v2, §1 gives the total logarithmic root product with multiplicities and no degree division for monic \(P\).
I accept Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201 at statement scope.
The probability laws are finite, and both integration orders apply to nonnegative measurable functions, then separately to the signs of integrable components.
The repeated order in the display of Theorem 1.7.21 is immaterial.

For RW06, Appendix A, (A.6) on p. 200 applies on \(J\oplus E\) because the block for \(U\) is the identity and the Schur complement on \(J\) is \(qh>0\).
The entropy formula (A.20) on p. 203 gives the same log normalizer difference when the true conditional mean is used.
The local square calculation supplies the error for an estimated mean.
The later source notes selected by v126 address the relevant attribution questions in R2142 through RW06 and FLV22, §4, Lemma 4.2.
The latter applies to real parts of torus characters with nonnegative fields, and the covariance sign is also proved directly in v126.

The estimates assume the selected fourth moment and the stated observation hypotheses.
They do not construct all needed selections, prove simultaneous recovery, or decide the original alternative for positive total logarithmic Mahler measures.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v133 Scope](../../claims/Yin_C_G0933_v133.md#origin) | Mathematical comparison with the earlier interval estimate and the remaining limitation only. |
| [Finding](#finding) | [v133 Directional recovery](../../claims/Yin_C_G0933_v133.md#statement) | All hypotheses, (1)–(5), order of parameters, empty case and uniformity in dimension and length. |
| [Finding](#finding) | [v133 Whole past](../../claims/Yin_C_G0933_v133.md#rows) | Gram bounds, eventual truncation and the full row estimates (6). |
| [Finding](#finding) | [v133 Residual covariance](../../claims/Yin_C_G0933_v133.md#covariance) | Compensated trigonometric moments, cross covariances and the single subtraction in (7). |
| [Finding](#finding) | [v133 Interference](../../claims/Yin_C_G0933_v133.md#interference) | Positive semidefinite row estimates (8), Taylor remainders and the amplitude-independent constant in (9). |
| [Finding](#finding) | [v133 Selected signal](../../claims/Yin_C_G0933_v133.md#split) | All mixed terms in (10), both threshold ranges, entrywise cosine sign and operator estimate (11). |
| [Finding](#finding) | [v133 Regression](../../claims/Yin_C_G0933_v133.md#regression) | Directional quadratic form and exact leading constant in (5). |
| [Finding](#finding) | [v133 One innovation](../../claims/Yin_C_G0933_v133.md#innovation) | Rank, support, test density, gain and relative error in (12). |
| [Finding](#finding) | [v133 Conditional law](../../claims/Yin_C_G0933_v133.md#conditioning) | Residual independence, information available to the estimator, integrability, averaging, fresh sampling and counterexample. |
| [Finding](#finding) | [v133 Translated point](../../claims/Yin_C_G0933_v133.md#translated) | All indices in (13), known subtraction, component independence, interference size and the two terminal lengths. |
| [Finding](#finding) | [v133 Compensation](../../claims/Yin_C_G0933_v133.md#compensation) | Occurrence weights, common and variable shifts, fourth moments, conjugate covariance, nets and per-test scope of (14)–(15). |
| [Finding](#finding) | [v108 Fourth moment](../../claims/Yin_C_G0933_v108.md#statement) | Real counting norm and (1) alone, without the full-depth hypothesis of Theorem 1. |
| [Finding](#finding) | [v122 Forward interval](../../claims/Yin_C_G0933_v122.md#scope) | Separation and common scale in the earlier estimate, for comparison only. |
| [Finding](#finding) | [v122 Estimator](../../claims/Yin_C_G0933_v122.md#density) | Formula (11) for the compensated linear estimate before adding interference. |
| [Finding](#finding) | [v122 Sine covariance](../../claims/Yin_C_G0933_v122.md#covariance) | Identity (13) and cross terms in the case without interference. |
| [Finding](#finding) | [v122 Gaussian phases](../../claims/Yin_C_G0933_v122.md#compensation) | Characteristic function, conjugated second moment and the common-shift argument (8)–(9). |
| [Finding](#finding) | [v122 Tilted law](../../claims/Yin_C_G0933_v122.md#fields) | Sign symmetry, nonnegative cosine entries and the two covariance bounds by the phase Hessian and absolute values. |
| [Finding](#finding) | [v126 Phase convention](../../claims/Yin_C_G0933_v126.md#statement) | Definitions of the integral recurrence phases and the pressure used in the illustration. |
| [Finding](#finding) | [v126 Past shift](../../claims/Yin_C_G0933_v126.md#recurrence) | Lemma 2, (8), real multiplicities, determinant, contraction and bilateral recurrence. |
| [Finding](#finding) | [v126 Gaussian densities](../../claims/Yin_C_G0933_v126.md#innovation) | Lemma 1, normalization on the range, zero space and observation hypotheses. |
| [Finding](#finding) | [v126 Gaussian residual](../../claims/Yin_C_G0933_v126.md#conditioning) | Independence and the conditional quadratic and determinant identities (6)–(7). |
| [Finding](#finding) | [v126 One translation](../../claims/Yin_C_G0933_v126.md#comparison) | Construction (10)–(11) for unit blocks, all nonnegative sites, and the deletion interval in (12). |
| [Finding](#finding) | [v126 Component conditioning](../../claims/Yin_C_G0933_v126.md#given-observation) | Measurability and joint independence with the other states exposed before observation. |
| [Finding](#finding) | [v126 Earlier sites](../../claims/Yin_C_G0933_v126.md#prehistory) | Comparison density with the last \(N\) fields deleted and use of the original joint law. |
| [Finding](#finding) | [v126 Adjusted means](../../claims/Yin_C_G0933_v126.md#fields) | Independence of the full iteration from the terminal window, covariance sign, prefix increments and (14). |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Section 1, total natural logarithm and multiplicities for monic polynomials. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 in the preliminary edition, both orders for nonnegative functions and integrable parts. |
| [Finding](#finding) | [RW06](../literature/RW06/readme.md#conditional) | Appendix A, (A.6) and (A.20) on the proper support, for attribution. |
| [Finding](#finding) | [FLV22](../literature/FLV22/readme.md#ginibre) | Lemma 4.2 and its real cosine specialization for the attribution in v126. |
| [Finding](#finding) | [v108 Selected decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Fixed scope of (1) and selection of R2123. |
| [Finding](#finding) | [v122 Selected decision](../../claims/Yin_C_G0933_v122.md#decision-adding-dispersed-roots) | Earlier compensation, density and field inputs with R2138. |
| [Finding](#finding) | [v126 Selected decision](../../claims/Yin_C_G0933_v126.md#decision-whole-past-innovations) | Lemmas 1–3, fields, pertinent source notes and selection of R2142. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Reviewed input and binding for the fourth moment normalization in v108. |
| [Finding](#finding) | [R2138](Yin_R_G2138_v1.md#finding) | Reviewed input and bindings for the earlier filter, covariance, tilted law and scope in v122. |
| [Finding](#finding) | [R2142](Yin_R_G2142_v1.md#finding) | Reviewed input and bindings for the innovation law, past, translation and fields in v126, including relevant attribution questions. |
