---
author: Yin
---

# Independent review of recovery on a Bohr neighborhood in C933 v130

## Finding

At 2026-12-26T09:45 UTC I found no mathematical gap in [C933 v130](../../claims/Yin_C_G0933_v130.md#statement).
I checked the entire working candidate, lines 1–393, 23,712 bytes, SHA-256 `B3914A86A326AABE8FBE500E9B23C766589F43462A184DC522AFC51A9A47F60E`.
For monic integral \(P\) with \(P(0)\ne0\) and positive total natural logarithmic measure \(\mu\to0\), (1)–(2) suffice for \(p_P(\mu)/\mu+\sigma/\mu\le1+o(1)\).
This covers a conjugation-invariant selection with arbitrary finite multiplicities varying with the input, without a positive uniform lower bound on depths or angular separations.

Sheng Yin is the human record author.
I worked as a Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed candidate, review scope, human objective and startup facts.
I formed my initial findings from the candidate and the mathematical passages of its local inputs before checking source evidence, selected decisions and earlier findings for the uses below.
I used no development dialogue, author defense or alternative route.
This is an intermediate proof review with no Claim adoption or Task verdict.

### Integer times

The box has \(\prod_v(2N_v+1)\) distinct images among at most \(2rL+1\) integers, so \(\mu L\) is bounded below.
The triangular lattice matrix has absolute determinant \(1/\prod_v N_v\asymp\mu\).
In dimension \(r+1\) the upper product bound forces at least one vanishing minimum after extraction.
Dividing by the lower bounds for the remaining minima gives \(\prod_{i\le k}\lambda_i\ll\mu\).
At tied lengths one extends the independent choices inside the span available at that radius.
The full parallelepiped has volume an integer multiple of the covolume, so division by the product of lengths bounds the absolute determinant of the unit directions away from zero.
This gives a uniform bound on the coefficients of bounded vectors in the first span.

A lattice vector of length below one with \(T=0\) has all labels in the injectivity box, hence all zero, and its integral last coordinate also vanishes.
Positive orientations follow, but the time components could still tend to zero on this evidence alone.
For an index attaining \(L\), the hypothesis \(N_v\to\infty\) gives \(m\ge\tau N_v/(8D)\) eventually.
The pigeonhole difference \(1\le d\le D\) produces a vector with first \(r\) coordinates of norm \(dm/N_v\le\tau/4\) and last coordinate of modulus below \(\tau/4\).
It lies in the first span by the choice of \(\tau\), trivially so if \(k=r+1\).
Its \(\ell\)-value is \(dm/N_v\ge\tau/(8D)\).
Bounded coefficients and convergence therefore force a positive limiting \(\ell(b_i)\) for some fixed \(i\).

The mesh has at least \(H^k/\prod_{i\le k}\lambda_i\) points and integer times in \([0,k\sqrt r HL]\).
Equal times put distinct images in a single affine slice of dimension \(k-1\) with mutual distances at least one.
Comparing balls of radii \(1/2\) and \(2kH+1/2\) bounds the fiber size by \((4kH+1)^{k-1}\), including one point at most for \(k=1\).
This gives (4) with the extraction fixed before choosing \(H\).

### The past and the evaluation point

The two reflected grids remove each angle with probability at most \(2L\cdot 2\zeta/(8L)=\zeta/2\).
Averaging with the depths works even at coincident angles, since \(\sigma\le\mu\).
The remaining components are reflection invariant as a family, have length at most \(1/L\) and gaps at least \(\zeta/(4L)\).
For v128 (1) the length, gap and depth constants can therefore be taken as \(1,\zeta/4,C\) on the retained multiset.
If nothing remains, \(p_P(\mu)\le\mu\) and \(\sigma\le\zeta\mu\) suffice.

The lower estimate in v128 (2) bounds the inverse synthesis map from the whole complex past to the external sum.
The shift intertwines synthesis and the component shifts, also for inverse powers.
At a midpoint, \(h_v/L\le1/N_v\) gives the stated bound on \(\xi_{iv}\) using a single sign for all \(v\).
On the mesh the two variable phase terms sum modulo one to
\[
 s_i t\theta_0+\sum_v m_v h_v(c_i-s_i\theta_0)=t c_i .
\]
Since \(\exp((j+t)G_i/L)=e(-(j+t)c_i)S_i^{-(j+t)}\), summing recovers (6) for either sign of \(j+t\).
Reality follows from the real whole state, without coordinating the off-mesh extensions of paired arcs.

For every allowed start, \(|j|/L\le(c_2+2)H\), so \(x_j\) stays in a common compact box at fixed \(H\), even outside the sampling box.
There \(j/L+\ell(Bx_j)=0\), and all scalar phases have modulus one.
The complex row on the external sum has squared norm at most \(2\sigma'/\mu\).
Composing with inverse synthesis costs at most \(C_4^2\) in the squared norm.
A real orthonormal basis of the real past is a complex orthonormal basis of its complexification, so the second moment before taking real parts equals the squared row norm.
This proves (7) for a single standard Gaussian in the whole past, with no independence assumption on its components.

At zero every derivative in a mesh coordinate inserts a bounded scalar multiple of the identity plus a bounded multiple of \(G_i\).
These factors commute on their summand, and the initial exponential costs at most \(\exp(C_4|j|/L)\).
The same row estimate gives (8) with constants independent of the number and sizes of the clusters.
The Taylor cutoff costs at most \(C_5 e^{C_5H}(4/3)^k/C_H^2\) in probability.
Coefficient extraction and the factorial denominators give compactness with derivatives on every compact box.
The cutoff \(C_6\) from (7) can be fixed independently of \(H\), so \(\lceil 8C_6/\delta\rceil\) value intervals suffice regardless of \(C_H\).

### Lists and coverage

For the separated pairs in one interval, the condition that the difference has modulus at most \(\delta/4\) somewhere in \(\mathcal R_H\) is closed by compactness of the witness points.
A limit difference constant on the sampling box would be constant everywhere by analyticity, contradicting separation by \(\delta/2\).
Thus the oscillation argument of v120 applies to this compact set of pairs.
In a putative failure of uniform decay, some partial derivative of the limiting difference is nonzero as an analytic function.
Almost every parallel slice then has only finitely many derivative zeros on the closed interval, by the analytic zero set argument, also directly in one dimension.
Off arbitrarily short neighborhoods of those zeros, convergence with two derivatives gives an integration by parts bound \(O(1/R)\) on that slice.
The normalized integrals are bounded by one, so integration in the other variables gives the contradiction.
After fixing \(R\), bounded first derivatives give a uniform quadrature error \(O_R(\sum_i\lambda_i)\) at fixed \(H\).
Here one keeps every mesh point.

For the score at the true curve one instead combines equal times.
The resulting weights sum to one and their squared sum is at most \(c_3\mu/H\).
The probability of falling below \(5c/8\) is at most \(64c_3/(\epsilon Hc^2)\).
The compactness and evaluation exceptions cost at most \(\alpha/2\) together.
For large enough \(H\) the score exception costs at most the remaining \(\alpha/2\).
On the good event a net point within \(\min(\delta/4,c/(16R))\) of the true function loses at most \(c/16\) in score and hence passes.
A passing net point is retained or lies within \(\delta/2\) of a retained one in the same interval.
The resulting error is at most \(3\delta/4\), even if the true value belongs to two closed intervals.
For \(d'\) retained members in one interval the common observation gives the lower bound \((d')^2c^2/4\) on the squared norm of their phase vector sum, while the pairings give the upper bound \(d'+d'(d'-1)c^2/8\).
Thus \(d'\le8/c^2\).
The nets may grow with \(H,R\), but the total retained length \(l\) is bounded independently of both.
The fixed nets and finite comparisons make the list Borel.

On the real whole past deletion of the first lag gives \(\|Su\|^2=\|u\|^2-|au|^2\).
Telescoping at \(S^{-j}u\) for \(1\le j\le M\) gives \(A^*A=(D^{-1})^*D^{-1}-I=H_0^{-1}-I\), even for nonnormal \(D\).
The triangular shift counts \(\beta^{-1}\) once per retained occurrence after complexification.
Thus \(-\log|\det D|=M\sigma'\) and the nonnegative diagonal weights of half the matrix logarithm sum to this value.

For row \(s\) each distinct time \(t\) yields a different permitted start \(s-t\in[1-D_0,M]\).
There are at least \(H/(c_3\mu)\) distinct times by (4).
The \(m\) independent draws therefore miss each row with probability at most \(\alpha\).
Averaging works for any nonnegative row weights, including concentration on a single row.
Fixing the starts before observing anything and assigning each covered row once removes both overlap and repetition.
Dividing the expression inside the ceiling in \(m\) by \(M\mu\) gives \(c_3(1+D_0/M)\log(1/\alpha)/H\), with \(D_0/M\le c_2+1\).
The ceiling adds at most \(1/(M\mu)\ll1/H\) in (11).

The deterministic uncovered weight is at most \(\alpha M\sigma'\).
Each assigned piece fails with unconditional probability at most \(\alpha\), costing at most another \(\alpha M\sigma'\) in expectation.
The retained squared errors sum to at most \(M\mu\delta^2\) after rescaling.
The fixed pieces yield at most \(2^m\) possible sets and \((l+1)^m\) entries, including omission of everything.
The test uses the entire list from the observation, while only the selection used to bound its gain sees the state.
No simultaneous success or conditional success estimate is required.

### Off-block queries and singular innovations

Descending induction gives \(U_q\) standard since \(Q+DD^*=I\), with \((W_q,U_{q+1})\) independent of \((X^\circ,W_{<q})\).
The bilateral signals are sums of polynomial multiples of \(\beta^j\) with degrees below the corresponding multiplicities in \(P\).
The monic integral recurrence thus propagates the translation from the first \(\deg P\) coordinates, after the conversion from radians to turns.
The identity \(S^{-qM-j}D^q=S^{-j}\) holds for every integer \(j\), so subtraction of the known \(V_q\) term gives (13) outside the current block as well.
With \(b=\lceil D_0/M\rceil\) and \(0\le q<K-b\), every absolute query index lies between
\[
 j_0+1-D_0=n-KM-D_0
 \quad\text{and}\quad
 j_0+(K-b)M+D_0=n-1-bM+D_0\le n-1 .
\]
In particular the law from v126 (14) supplies the required means on the last \(KM+D_0\) sites for large \(n\) at fixed input and \(K\).
The variance estimate there suffices on nonnegative weights.
Entrywise nonnegative covariance also bounds the quadratic form on a real vector by its value on the coordinatewise absolute values.

Write \(Q_F=Q|_F,\ H_F=H_0|_F\) and let \(P_F\) denote orthogonal projection.
The cross covariance of \(W_q\) with \(U_q\) is \(Q\).
Consequently \(W_q-QU_q\) has covariance \(QH_0\) and is independent of \(U_q\) by joint Gaussianity.
Independence of the original pair from the torus point and previous innovations gives joint independence of this residual from \((U_q,X^\circ,W_{<q})\).
The entire \(Y\) is measurable in that tuple by \(U_0=V_q+D^qU_q\).
In particular, on \(F\) one has
\[
 Q_F^{-1/2}W_q=Q_F^{1/2}P_FU_q+H_F^{1/2}G
\]
with \(G\) standard independent of the tuple.
The identification uses conditioning on the state and side information and makes no Gaussian assertion given \(Y\) alone.

Equation (10) gives \(\ker A=\ker Q\).
For \(A_F=A|_F\) we have \(A_FA_F^*=AA^*\), \((I_F+A_F^*A_F)^{-1}=H_F\) and \(\det H_F=\det H_0\).
Thus v125 applies with state \(P_FU_q\), side information \((P_{F^\perp}U_q,X^\circ,W_{<q})\) and observation \((Y,W_{<q})\).
Both inverses used for normalization exist on \(F\), without a uniform spectral lower bound.
The change back to \(W_q\) contributes the same factor \((\det Q_F)^{-1/2}\) to both densities.
In v125 the negative part of the log ratio is controlled by the selected squared error in (12) and finite Gaussian second moments.
For the positive part, the conditional Gaussian log ratio to the prior is integrable and the positive log of the test density divided by the conditional density has conditional expectation at most one by normalization.
The admissible test depends only on the observation.
With determinant term \(M\sigma'\) the adaptive loss is at most \(\sqrt{2M\sigma' m\log 2}\), in addition to the list cost \(m\log(l+1)\), missed weight and half the squared error.
This verifies (14).

### Deletion, limits and scope

The field iteration in v126 depends on \(P,\mu,\epsilon,n\) and can serve both interval lengths.
Its nonnegative covariance follows from the two-copy Haar substitution and the sum of squares expansion.
Starting above the maximal fixed point, the iteration converges to it by monotonicity and the upper bound from iteration of the vector of ones.
The tangent inequality along this iteration gives the quadratic upper estimate for the log normalizer, hence the variance bound by differentiation on nonnegative rays.
Left extension preserves the Haar law because multiplication by \(X\) has nonzero determinant.
The increasing uniform log increments lie in \([0,\mu]\) and converge to \(p_P(\mu)\), giving the eventual terminal means by comparison with the uniform prefixes.

Only the last \(KM\) fields are deleted, holding all earlier fields fixed.
Reverse integration of the test densities at fixed \(Y\) still normalizes their product when extra sites are queried.
Restoring the deleted fields costs at most \((1+\epsilon)KM\mu\) in the sum of field times mean.
Monotonicity gives \(J\ge\log Z_n(\mu)-\log Z_{n-KM}(\mu)\), with the right side tending to \(KM p_P(\mu)\).
The earlier-site cost includes lag zero and is at most \((1+\epsilon)R^2\dim E/2\) once, by summing the lag variances in the whole past with observation coefficient \(R/\sqrt\mu\).

Take \(n\to\infty\) for each fixed input and \(K\), then divide by \(KM\mu\) and send \(K\to\infty\).
The early cost vanishes even if \(\dim E\) grows arbitrarily fast across inputs, and at most \(b\) blocks use the prior.
By (11) and \(\sigma'\le\mu\) this gives
\[
 \frac{p_P(\mu)}{\mu}+(1-2\alpha)\frac{\sigma'}{\mu}
 \le 1+\epsilon+\sqrt{2C_7\log 2/H}
           +\frac{C_7\log(l+1)}H+\frac{\delta^2}{2}.
\]
Restoring \(\sigma\) costs at most \(\zeta+2\alpha\).
A fixed positive violation of (3) forces \(p_P(\mu)\ge c\mu\) for some fixed \(0<c<1\) since \(\sigma\le\mu\).
On that extraction one can fix the small parameters, then \(H\), then \(R\), before taking the input limit superior.
Letting \(H\) grow and then the small parameters decrease contradicts the violation.
No uniform threshold in \(n\) over \(K\) or in the input over \(R\) is used.

For the example, \(q\lceil1/\mu\rceil=L\) gives \(1/L\le\mu/q\), while distinct angular intervals have gap at least \((1-2C\mu)/q\) when present.
The rounding factor \(\mu\lceil1/\mu\rceil\le1+\mu\) is absorbed in both constants of (2).
The proof uses no inverse theorem.
Separate applications with the same pressure do not give a single bound with the sum of their depths.
The comparisons in v111 and v113 give no upper bound for the required arithmetic costs from (3).
The original degree-independent gap and the alternative of arbitrarily small positive measures remain outside this finding.

### Evidence used

I matched the mathematical prefixes of v119, v120, v124, v125, v126 and v128 to the SHA-256 values in their respective findings below, before the appended assessment sections.
I used the proved norm comparison of v128 at its stated scope and checked the other cited arguments at the interfaces used here.
I did not re-audit the full earlier Claims.
For Hen02 I accept the recorded preprint definition on page 1 and Theorem 1.3 on page 2 for the full-rank lattice and symmetric Euclidean ball.
For the product integrals in the cited arguments, Tao11, preliminary edition, Theorem 1.7.15, pp. 200–201, applies to the nonnegative parts on sigma-finite spaces.
Splitting integrable expressions suffices without the duplicated display in Theorem 1.7.21(iii).
I used the local source inspections without reopening the originals or reviewing the external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v130.md#statement) | Full hypotheses (1)–(2), pressure, total depth with multiplicity, (3) and unbounded q example. |
| [Finding](#finding) | [Integer times](../../claims/Yin_C_G0933_v130.md#mesh) | Covolume, independent limiting directions, nonzero time component, integer kernel and (4). |
| [Finding](#finding) | [Retained arcs](../../claims/Yin_C_G0933_v130.md#groups) | Symmetric discard, whole past, signs, modulation and exact interpolation (5)–(6). |
| [Finding](#finding) | [Evaluation](../../claims/Yin_C_G0933_v130.md#compact) | Starts of either sign, external row norm, real Gaussian, (7)–(8) and Taylor compactness. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0933_v130.md#lists) | Observation (9), nonconstant limits, uniform oscillation, finite nets, score variance and length. |
| [Finding](#finding) | [Row coverage](../../claims/Yin_C_G0933_v130.md#coverage) | Identity (10), arbitrary weights, repetitions, disjoint assignment, (11)–(12) and measurable selection. |
| [Finding](#finding) | [Innovations](../../claims/Yin_C_G0933_v130.md#observation) | Joint law, query endpoints, (13), restriction to the support, normalized tests and gain (14). |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0933_v130.md#limits) | One early cost, terminal deletion, all limits and restoration of the discarded depth in (15). |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v130.md#scope) | Single selection and the absence of an arithmetic upper estimate. |
| [Finding](#finding) | [v124 normalization](../../claims/Yin_C_G0933_v124.md#statement) | Total natural logarithmic measure and Haar pressure at fixed input only. |
| [Finding](#finding) | [Hen02 U001](../literature/Hen02/Yin_U001.md#hen02-u001) | Full-rank lattice, symmetric convex body and Euclidean volume convention. |
| [Finding](#finding) | [Hen02 minima](../literature/Hen02/Yin_U001.md#minima) | Preprint pp. 1–2, successive minima and Theorem 1.3 upper product in dimension r + 1. |
| [Finding](#finding) | [v120 lattice argument](../../claims/Yin_C_G0933_v120.md#steps) | Extension at successive minima and normalized determinant bound. |
| [Finding](#finding) | [v120 sampling](../../claims/Yin_C_G0933_v120.md#meshes) | Affine packing for repeated times and the combined probability bound in (7). |
| [Finding](#finding) | [v120 compactness](../../claims/Yin_C_G0933_v120.md#flat) | Taylor coefficients and factorial convergence only. |
| [Finding](#finding) | [v120 cancellation](../../claims/Yin_C_G0933_v120.md#oscillation) | Compact separated differences, analytic slices, integral decay and fixed-frequency quadrature. |
| [Finding](#finding) | [v119 list estimate](../../claims/Yin_C_G0933_v119.md#lists) | Unit vector sum with common observed pairing and per-list success. |
| [Finding](#finding) | [v128 comparison](../../claims/Yin_C_G0933_v128.md#statement) | Inverse synthesis under the retained arc length, separation and depth bounds, with arbitrary multiplicity. |
| [Finding](#finding) | [v128 real spaces](../../claims/Yin_C_G0933_v128.md#real) | Reflected arcs, complexification and the paired real dimensions. |
| [Finding](#finding) | [v128 signals](../../claims/Yin_C_G0933_v128.md#signals) | Evaluation norm, operator logarithm and signed shift identity (19)–(20). |
| [Finding](#finding) | [v128 whole past](../../claims/Yin_C_G0933_v128.md#whole-signal) | Intertwining and the real Gaussian row calculation with dependent components. |
| [Finding](#finding) | [v126 recurrence](../../claims/Yin_C_G0933_v126.md#recurrence) | Counting norm, bilateral recurrence, triangular determinant, (8)–(9) for one selection. |
| [Finding](#finding) | [v125 finite estimate](../../claims/Yin_C_G0933_v125.md#statement) | Hypotheses and losses of (1), fixed row family, side information, empty set and singular directions. |
| [Finding](#finding) | [v125 density](../../claims/Yin_C_G0933_v125.md#design) | Normalized test, observation dependence and log integrability for finite retained error. |
| [Finding](#finding) | [v125 row weights](../../claims/Yin_C_G0933_v125.md#weights) | Logarithm of the full matrix and the compression inequality (5). |
| [Finding](#finding) | [v125 adaptive loss](../../claims/Yin_C_G0933_v125.md#selection) | Fixed family maximum, quadratic fluctuation penalty and partition count. |
| [Finding](#finding) | [v126 support](../../claims/Yin_C_G0933_v126.md#innovation) | Positive covariances on the range, Gaussian conventions and admissible observation. |
| [Finding](#finding) | [v126 conditional law](../../claims/Yin_C_G0933_v126.md#conditioning) | Residual covariance and joint independence before the support normalization. |
| [Finding](#finding) | [v126 joint comparison](../../claims/Yin_C_G0933_v126.md#comparison) | Single translation, recursive law and arbitrary integrable conditional tests in (10)–(12). |
| [Finding](#finding) | [v126 full observation](../../claims/Yin_C_G0933_v126.md#given-observation) | Measurability in the state and earlier variables even for queries beyond the block. |
| [Finding](#finding) | [v126 early sites](../../claims/Yin_C_G0933_v126.md#prehistory) | Backward integration, entropy sign and one earlier-site cost in (13). |
| [Finding](#finding) | [v126 adjusted fields](../../claims/Yin_C_G0933_v126.md#fields) | Increment limit, terminal means, covariance, fixed point and deletion in (14) at the two lengths. |
| [Finding](#finding) | [Tao11 product integrals](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 as used in v120, v125 and v126, including nonnegative section integrals. |
| [Finding](#finding) | [v111 quotient comparison](../../claims/Yin_C_G0933_v111.md#statement) | Direction of the hyperbolic cost implication only. |
| [Finding](#finding) | [v113 periodic comparison](../../claims/Yin_C_G0933_v113.md#statement) | Direction of the periodic estimate with a subgroup term only. |
| [Finding](#finding) | [v119 decision](../../claims/Yin_C_G0933_v119.md#decision-recovery-on-a-perturbed-polygon) | List argument only. |
| [Finding](#finding) | [R2135](Yin_R_G2135_v1.md#finding) | Common pairing bound in the inspected v119 list argument. |
| [Finding](#finding) | [v120 decision](../../claims/Yin_C_G0933_v120.md#decision-recovery-on-a-progression) | Lattice, sampling, Taylor and oscillation passages only. |
| [Finding](#finding) | [R2136](Yin_R_G2136_v1.md#finding) | Original sampling and analytic arguments at their unchanged scope. |
| [Finding](#finding) | [v124 decision](../../claims/Yin_C_G0933_v124.md#decision-arbitrary-separated-angles) | Identification of the normalization in the selected statement. |
| [Finding](#finding) | [R2140](Yin_R_G2140_v1.md#finding) | Measure and fixed-input pressure conventions. |
| [Finding](#finding) | [v125 decision](../../claims/Yin_C_G0933_v125.md#decision-adaptive-row-lists) | Finite inequality and its selected density and selection arguments. |
| [Finding](#finding) | [R2141](Yin_R_G2141_v1.md#finding) | Singular directions, integrability, adaptive sets and row weights. |
| [Finding](#finding) | [v126 decision](../../claims/Yin_C_G0933_v126.md#decision-whole-past-innovations) | Lemmas 1–3 and fields at the uses above. |
| [Finding](#finding) | [R2142](Yin_R_G2142_v1.md#finding) | Support law, recurrence, common observation, earlier cost and adjusted fields. |
| [Finding](#finding) | [v128 decision](../../claims/Yin_C_G0933_v128.md#decision-norms-of-angular-clusters) | Comparison, real form and signal estimates under the retained arc conditions. |
| [Finding](#finding) | [R2144](Yin_R_G2144_v1.md#finding) | Uniform inverse synthesis, repeated nodes, shift signs and real Gaussian rows. |
