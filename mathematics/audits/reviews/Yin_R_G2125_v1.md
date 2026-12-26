---
author: Yin
---

# Independent review of the depth condition and its three consequences in C933 v110

## Finding

At 2026-12-26T05:49 UTC I found all three conclusions of [C933 v110](../../claims/Yin_C_G0933_v110.md#statement) supported under their stated hypotheses.
This includes the joint infimum in (3), uniform operator norm convergence for arbitrary occupied exponents and both divergences in part 3.
I found no unresolved mathematical step in this argument.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer in a fresh isolated context with no role in developing or repairing the proof.
I received the fixed inputs, their digests, the review assignment, startup facts and the original objective.
I checked the complete working candidate, lines 1–333, 17,836 bytes, SHA-256 `2D0A0646B21DDB4DF93342E3DB2CD1DEC24063C2ADC47ECC3EFC6B0DF5E02D58`.
I formed my initial findings from the candidate and the relevant mathematical passages of its inputs before consulting prior assessments, audit conclusions or source inspection reports.
I used no development discussions or author defenses.
I then compared the selected decisions, local source evidence and applicable portions of the earlier findings listed below.
I verified C933 v108 at SHA-256 `D276CC56B3D4DB616B7564A04680F59FDB13B8AC81DDBA5883AE06EC9B9FAF08` and checked that its first 16,384 bytes still have that digest after the assessment was appended.
This review covers the use of Theorem 1 of v108 and makes no Claim adoption, Task decision or assertion of formal verification.

### Depths and the orbit estimate

For a selection of \(s=o(d)\) conjugates the selected terms at or below the cutoff contribute at most \(As/d\) of the total depth.
Taking the sequence limit superior at fixed \(A\), then sending \(A\) to infinity, proves one implication of the equivalence in (1).
If the decreasing tail limit is positive, choose a smaller positive fraction and successively later inputs exceeding it at cutoffs \(A_j\to\infty\).
Their selected counts are at most \(d/A_j\), and empty selections elsewhere give the converse.

Monicity and \(1\le |P(0)|\le e^\mu\) give a unit eventually.
The positive and negative parts of the archimedean logarithms then each sum to \(\mu\), with no finite-place cost.
In the field of a root \(\alpha\), the absolute height of \(\alpha^k\) is therefore \(|k|\mu/d\) for either sign of \(k\).
Irreducibility and positive measure exclude torsion, so the nonzero powers form a strict sequence in dimension one.
For any varying \(0<|k|=o(D)\), \(D=d/\mu\), Bilu's Theorem 1.1 applies.
The bounded continuous test \(z\mapsto\bar z/|z|\) has Haar mean zero and gives exactly \(\widehat\omega(k)\).
Every embedding of the power field has the same number of extensions, even when the degree falls.

If there were \(N\to\infty\) exceptional frequencies in (5), dividing the interval into \(\lfloor\sqrt N\rfloor\) pieces would give a piece containing at least \(m\) members for any fixed integer \(m>\eta^{-2}\) and all large \(N\).
Select \(m\) distinct frequencies there.
Only their nonzero differences need be \(o(D)\).
After aligning the means, Cauchy–Schwarz would give \(m^2\eta^2\le m+o(1)\), since all off-diagonal entries of this fixed Gram matrix tend to zero.
This also allows frequency zero in the exceptional set.

### Smoothing and the change of weights

For a unit coefficient vector on at most \(K/\mu\) positions, \(\mu\|q\|_1^2\le K\) bounds both \(F\) and the sum of the absolute values of its Fourier coefficients.
The mean \(\mu\) of the nonnegative \(F\) bounds each such coefficient.
The frequencies are differences in \([-CD,CD]\).
The geometric series for the Poisson kernel gives positive averaging of mass one for \(0\le r<1\), and \(r=1\) gives \(F\) itself.
Splitting at the exceptional set of (5) bounds \(\int F_r\,d\omega\) by \(O_{C,\eta}(\mu)+K\eta\), uniformly in \(Q,r\).

The absolute Fourier sum \(L(r)\) controls the supremum norm of the difference at two radii because all the powers change in the same direction.
A mesh of size \(\varepsilon\) in its range gives at most \(2+K/\varepsilon\) representatives, allowed to depend on \(Q\).
Nonnegativity bounds the integral of the maximum by the sum of the integrals, with an additional \(\varepsilon\) for the approximation to \(F_*\).
Take the sequence limit first at fixed mesh and then refine it.
For the depth measure the resulting bound is
\[
 \frac1\mu\int F_*\,d\lambda
 \le A\int F_*\,d\omega+
       \frac K\mu\sum_{h_\beta>A\mu/d}h_\beta .
\]
Thus (6) is uniform by first fixing \(A\) and then using (1).
This step needs only the complete orbit estimate.

### The full product, including clusters

Fix \(\tau\) before taking the sequence limit.
Meeting arcs lift to intersecting intervals since their total length is less than \(1/100\).
Each merger preserves the sum of lengths and the assigned mass per unit length, and decreases the number of arcs.
For a final arc \(J\) of length \(a_J\), each assigned \(y\) has distance at most \(5a_J/2\) from every point of \(4J\).
Writing \(P_a=\mathcal P_{\exp(-a)}\), I used
\[
 |1-e^{-a}e(x)|^2=(1-e^{-a})^2+4e^{-a}\sin^2(\pi x),
 \qquad P_a(x)\asymp\frac{a}{a^2+\|x\|_{\mathbb T}^2}
 \quad(0<a<1).
\]
In particular \(P_{a_J}(x-y)\gg1/a_J\) on \(4J\).
Averaging the resulting integral bound over mass \(\tau a_J\) gives (8) even if the enlarged arcs overlap.

The positive frequencies and real constant of \(B\) give
\[
 \int |B|^2=2\int(\Re B)^2-\Big(\sum_J a_J\Big)^2 .
\]
The cross integral of the two translated real kernels is \(P_{a_I+a_J}(x_I-x_J)\) by their absolutely convergent expansions.
When \(a_J\le a_I\), moving \(x_J\) to \(y\in J\) changes the distance by at most \(a_I/2\), while \(a_I+a_J\le2a_I\).
Consequently
\[
 \sum_{a_J\le a_I} a_J P_{a_I+a_J}(x_I-x_J)
 \ \ll\ \sum_{a_J\le a_I}\int_J P_{a_I}(x_I-y)\,dy\le1 .
\]
The arcs before enlargement are disjoint, and the sum includes the diagonal term.
Multiplication by \(a_I\), summation and symmetry prove (9).

Off \(U\), \(\|x-y\|_{\mathbb T}\ge d_J-a_J/2\ge3d_J/4\).
The two denominators in the logarithmic derivative have equal modulus bounded below by a constant times \(d_J\) throughout \(0\le u\le h\).
The derivative at zero of the logarithm is \(-(1+w)/(1-w)\), and a further derivative is \(O(d_J^{-2})\).
Replacing \(w\) by \(e^{-a_J}e(x-x_J)\) in the fraction incurs \(O(a_J/d_J^2)\), since the two complex inputs differ by \(O(a_J)\).
Integration therefore gives an error \(O((h^2+ha_J)/d_J^2)\) for this factor.
Its logarithm along the path is purely imaginary and exponentiates to the factor since \(b(0)=1\).
Summing these logarithms gives a logarithm \(\ell\) of the entire product with
\[
 |\ell+\tau B|\ll\tau\sum_J a_J^2/d_J^2\ll\tau\Re B .
\]
This uses \(h\le\tau a_J\) and total assigned depth \(\tau a_J\) in each arc.
No bound on a winding number is needed.
Thus \(|1-\Theta|\le|\ell|\ll\tau|B|\) there, and (9) gives an unweighted squared integral \(O(\tau\mu)\) off \(U\).
The weighted integral in (7) is at most \(O(K\tau)+4\mu^{-1}\int_U F\).
At fixed \(\tau\) the second term vanishes uniformly by (8), and now \(\tau\) can tend to zero.

### All lags

Conjugating the geometric series in the circle pairing evaluates \(\Theta Q\) at \(1/\bar\beta=e^{-h_\beta}e(\theta_\beta)\), exactly a zero of the corresponding factor.
For fixed input all these series converge absolutely.
For nonzero restriction to \(B\subset[0,CD]\), choose \(q=a|_B/\|a|_B\|_2\) extended by zero.
Then \(\|a|_B\|_2\le\|(1-\Theta)Q\|_2\), uniformly by (7).

The distinct bases give independent sequences by the Vandermonde determinant, so the real Gram matrix \(H\) of v107 is positive definite.
The identity \(THT^{\mathsf T}=H-f_0 f_0^{\mathsf T}\) makes \(H^{-1/2}TH^{1/2}\) a contraction, hence \(p_{l+1}\le p_l\).
Taking the trace gives \(\sum_l p_l=\dim\mathcal V\le d\), and Cauchy–Schwarz in the \(H\) norm gives \(|a_l|^2\le p_l\le d/(l+1)\).
Every lag beyond \(CD\) thus costs at most \(\mu/C\).
The supremum of the total mass in (2) has limit superior at most \(K/C\) for each fixed \(C\), proving (2).

### The pressure deduction

All exterior roots form an admissible nonempty selection in v107, each with multiplicity one, and \(\sigma=\mu\).
Taking determinants in the rank-one identity gives \(p_0=1-e^{-2\mu}\le2\mu\) since \(|\det T|=e^{-\mu}\).
For any unit vector and fixed \(\eta>0\), the set \(E=\{l:|a_l|^2>\eta\mu\}\) has at most \(1/(\eta\mu)\) elements and
\[
 \mu^{-1}\sum_l |a_l|^4\le\eta+2\sum_{l\in E}|a_l|^2 .
\]
Thus (2) gives \(\mathcal K_P\to0\) in v108 by taking the supremum before sending \(\eta\) to zero.
Theorem 1 there needs neither a common controlling probability from v107 nor the separation and counting assumptions of Theorem 2.

I checked the pressure implication in v108 directly.
Write \(p(t)=\lim_n n^{-1}\log Z_n(t)\) for the cosine pressure of v107.
At \(t=\mu\), suppose \(p(t)\ge ct\) on a subsequence for fixed \(0<c<1\) and set \(\epsilon=c/8\).
For nonnegative fields the character expansion gives nonnegative means.
The two-copy substitution \((x,y)\mapsto(x+y,x-y)\) preserves Haar probability and turns the numerator for twice each covariance into a sum of squares upon expanding the tilted density.
Covariances lie in \([0,1]\), and the covariance matrix is positive semidefinite.
The iteration from ones therefore decreases to \(m^I\) and respects interval enlargement.
For \(x\ge m^I\) all iterates after the first are squeezed between \(m^I\) and iterates from ones.
The tangent inequality for the log integral gives an increase of at least \(t\epsilon\|\mathcal T(x)-x\|_2^2/2\) in the penalized function \(J\).
Consequently \(J(x)\le J(m^I)\), giving v108 (4) even for large positive perturbations.

Multiplication by \(X\) has nonzero determinant, so its transpose preserves Haar probability and left enlargement gives a limit \(m_l\) at each fixed lag \(l\).
On adding a right site, the sum of increases at old sites is at most \(A_{n+1}-A_n\) for the total means \(A_n\le n\).
Infinitely many lengths at this fixed \(P\) have that sum at most two.
The entrywise covariance bound then gives \(0\le m_{l+1}-m_l\le t(1+3\epsilon)\) on passage to the limit for every fixed \(l\).
Integrating the last uniform field, then comparing with the larger adjusted fields, gives \(p(t)\le t m_0\), hence \(m_l\ge c\).

The reversed list \(a_{n-1-k}\) extends to the real sequence \(\sum_\beta (u_\beta\beta^{1-n})\beta^k\), since the coefficients respect conjugation.
Its first \(d\) values divided by \(2\pi\) implement the imaginary translation, even for \(n<d\).
The constant coefficient is preserved for each finite translation.
Taking absolute values produces \(e^{-a_j}\) at the observed lag and field increments \(h_{n-1-l}(\cosh a_l-1)\ge0\).
For fixed \(P,a\), the two costs are dominated by constant multiples of the summable sequences \((|a_l|^2)_l\) and \((|a_l|^4)_l\) as length tends to infinity.
For \(G=t\sum_l w_l f_l f_l^{\mathsf T}\), \(w_l=m_l(1+\epsilon m_l)\), one has \(G\ge ctH\).
Writing \(q_j=f_j^{\mathsf T}G^{-1}f_j\) and taking \(a_l=f_l^{\mathsf T}G^{-1}f_j\) gives
\[
 a_j=q_j=t\sum_l w_l a_l^2,\qquad
 |a_l|\le 2/c,\qquad
 t\sum_l |a_l|^4\le t\mu\mathcal K_P\|a\|_2^4\le 4\mathcal K_P/c^4.
\]
Thus the quadratic term leaves \(-q_j/2\) and the higher terms cost \(O_c(\mathcal K_P)\) uniformly in \(j\).

With \(w_{-1}=0\), the increments sum to at most two and are bounded by \(12t\) after lag zero.
In \(G^{-1/2}(G-TGT^{\mathsf T})G^{-1/2}\) the initial term has norm at most \(4t/c\) and the rest at most \(12t/c\).
Subtracting this positive semidefinite matrix from the identity gives determinant \(e^{-2\mu}\).
Summing \((1-16t/c)(-\log(1-x))\le x\) over the eigenvalues for small \(t\) gives
\[
 1-16t/c\le\tfrac12\sum_l (w_l-w_{l-1})q_l
 \le (1+2\epsilon)(1-m_0)+O_c(\mathcal K_P).
\]
The last inequality uses the initial cost \(-m_0\log m_0\) and the right endpoint sum bounded by \(\int_{m_0}^1-\log u\,du\), both with factor \(1+2\epsilon\).
The upper limit is at most \((1+c/4)(1-c)<1\), a contradiction.

Finally, at any intensity \(t>0\) the integral in (3) is \(I_n(t)=e^{-nt}Z_n(t)\) in v107's convention.
Nonnegative absolutely summable character coefficients and concatenation of zero residues give \(I_{n+r}\ge I_n I_r\).
For each fixed \(P,t\) the infimum of \(-n^{-1}\log I_n\) is its limit \(\Psi(P,t)=t-p(t)\).
The limiting rate is nondecreasing and concave by the nonnegative cost and Hölder's inequality, and vanishes at zero.
The chord up to \(\mu\) and monotonicity thereafter give
\[
 \inf_{n\ge1,\ t>0}\frac{-\log I_n(t)}{n\min(t,\mu)}
 =\frac{\Psi(P,\mu)}{\mu}=1-p(\mu)/\mu .
\]
The reverse bound follows by taking \(t=\mu\) and letting \(n\) tend to infinity at this input.
This proves (3) with the lower bound valid at every length, without a bound on the number of exterior roots.

### Sparse matrices and integral quotients

The denominator factors of \(\Theta\) are \(1-z/\beta\).
Subtracting \(b_0\) and dividing by \(z\) gives a strictly proper fraction with simple poles, and conjugation pairs its partial fractions.
Hence \((b_{l+1})_{l\ge0}\in\mathcal V\), with squared norm \(1-e^{-2\mu}\) by boundary modulus one.
Apply (2) after dividing the sequence by \(\sqrt{1-e^{-2\mu}}\) and shifting the positive indices down by one.
Restoring the squared norm \(1-e^{-2\mu}\le2\mu\) gives \(o(\mu)\) squared mass uniformly per row of the strict lower triangle.
Within each row the differences are distinct.
Summing over at most \(K/\mu\) rows gives \(o(1)\) squared Frobenius norm regardless of repeats across rows.
Adding the diagonal error \(1-e^{-\mu}\) proves part 2.

By reciprocity and conjugation invariance the points \(1/\bar\beta\) for exterior \(\beta\) are exactly the interior roots of \(P\).
A monomial shift preserves the boundary norm and divisibility in the Laurent ring.
Since \(P(0)=\pm1\), the regular germ \(R\) after shifting has integral Taylor coefficients, and termination would imply divisibility.
For \(k=\lfloor K/\mu\rfloor\) the first \(k\) occupied positions contain every nonzero input term through the last chosen exponent.
Formal multiplication thus computes exactly the chosen coefficients of \(\Theta R\) from this finite vector.
The zeros of \(\Theta\) cancel every interior pole, and absence of circle roots makes \(\Theta R\) analytic on a neighborhood of the closed disk.
Parseval applies to this product even though the original Taylor germ can have radius less than one.
The boundary norm is unchanged.
The selected input vector has squared norm at least \(k\), and part 2 gives the lower bound \(1-o_K(1)\) on the least singular value uniformly over all positions.
Consequently the limit inferior in (4) is at least \(K\) for each fixed \(K>0\), already after taking the infimum over \(Y\).
No attainment assumption or pressure estimate enters this step.

For a centered solution, \(P(S)x\) is an integer sequence in \(\ell^2\), so its support is finite.
With powers \(X^{-j}\), shifting forward gives multiplication by \(X\).
The reciprocal of \(P\) is analytic in an annulus about the circle, so its absolutely summable Laurent coefficients invert the convolution in \(\ell^2\).
A divisible numerator would give integral coordinates and hence the zero centered solution.
Parseval transfers (4) to every admissible nonzero solution and then to their infimum.

### Evidence and limits

I used the recorded Smy08 height normalization and the accepted one-dimensional statement of Bil97, Theorem 1.1, with its orbit and topology conventions.
The multiplicity question elsewhere in Smy08 does not enter the embedding count.
I checked the disk kernel formulas by their geometric series and used ABR01 for attribution.
For the pressure input, the nonnegative parts on finite tori admit both orders of integration by Tao11, Theorem 1.7.15, and Theorem 1.4.49 applies to the summable majorants on the lags.
The GV14 comparison concerns only the translation method.
I relied on the local source records at these scopes and did not re-audit the external proofs.

The selected input findings agree with the interfaces above.
The earlier universal energy bound has scale \(1/(2\mathrm e\mu)\) and supplies a comparison only.
Under the additional hypotheses of part 3, bounded scaled infima on a shrinking sequence force failure of (1) and thus concentration on a subsequence.
A single expanding root at growing degree carries the entire positive depth and fails (1).
The proof neither constructs a shrinking sequence nor excludes all such sequences.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v110 statement](../../claims/Yin_C_G0933_v110.md#statement) | Full hypotheses and quantifiers, depth equivalence, (2)–(4), matrix norm and centered solutions. |
| [Finding](#finding) | [Orbit frequencies](../../claims/Yin_C_G0933_v110.md#phases) | Powers of either sign, full embedding measure and bounded exceptional count (5). |
| [Finding](#finding) | [Poisson averages](../../claims/Yin_C_G0933_v110.md#smoothing) | Uniform Fourier bounds, mesh for the maximum and ordered limits in (6). |
| [Finding](#finding) | [Full product](../../claims/Yin_C_G0933_v110.md#transfer) | Arc grouping, (8), disjointness in (9), logarithmic derivative, summed errors and (7). |
| [Finding](#finding) | [All lags and pressure](../../claims/Yin_C_G0933_v110.md#lags) | Kernel evaluation, arbitrary sparse restrictions, monotone evaluation bounds and the application of v108 to (3). |
| [Finding](#finding) | [Sparse matrix](../../claims/Yin_C_G0933_v110.md#compression) | Proper fraction, shifted sequence, row estimates and uniform norm convergence. |
| [Finding](#finding) | [Integral quotients](../../claims/Yin_C_G0933_v110.md#quotient) | Pole cancellation, formal coefficients, uniform lower bound, both infima and the centered Fourier convention. |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0933_v110.md#scope) | Concentration consequence under the hypotheses of part 3, single expanding root and limits of the theorem. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-u001) | Edition and scope of the normalization check in the opening sections. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total natural logarithmic measure, field degree and place weights for powers of a unit. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#bil97-u001) | Published pp. 465–467 and acceptance of Theorem 1.1 at statement scope. |
| [Finding](#finding) | [Bilu conventions](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Dimension one, strictness, weak convergence and full orbit with equal extension counts. |
| [Finding](#finding) | [C345 v300 phase argument](../../claims/Yin_C_G0345_v300.md#phase) | Common-field averaging and bounded phase test, used for comparison. |
| [Finding](#finding) | [ABR01 disk kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive normalized kernel on the circle, printed pp. 12–15, for attribution. |
| [Finding](#finding) | [C933 v107 normalization](../../claims/Yin_C_G0933_v107.md#statement) | Power columns, Haar probability, cosine integral and pressure. |
| [Finding](#finding) | [C933 v107 selection](../../claims/Yin_C_G0933_v107.md#distribution) | Real space of all simple exterior modes, selected depth and the first distribution condition alone. |
| [Finding](#finding) | [C933 v107 fields](../../claims/Yin_C_G0933_v107.md#profile) | Two-copy sign, translation of the interval and the uniform endpoint bound. |
| [Finding](#finding) | [C933 v107 coordinates](../../claims/Yin_C_G0933_v107.md#gram) | Independence, shift determinant, positive Gram matrix, evaluation bounds and trace comparison. |
| [Finding](#finding) | [C933 v107 translation](../../claims/Yin_C_G0933_v107.md#shift) | Real recurrence extension and constant coefficient calculation for the imaginary shift. |
| [Finding](#finding) | [C933 v108 Theorem 1](../../claims/Yin_C_G0933_v108.md#statement) | Fourth moment condition, critical intensity and finite-length lower estimate. |
| [Finding](#finding) | [C933 v108 concentration](../../claims/Yin_C_G0933_v108.md#fourth) | From uniform sparse mass control to the normalized fourth moment. |
| [Finding](#finding) | [C933 v108 iteration](../../claims/Yin_C_G0933_v108.md#fields) | Order comparison and the penalized tangent inequality for every nonnegative perturbation. |
| [Finding](#finding) | [C933 v108 limits](../../claims/Yin_C_G0933_v108.md#limit) | Extension at both ends, common subsequence at fixed input and lower bound on means. |
| [Finding](#finding) | [C933 v108 perturbation](../../claims/Yin_C_G0933_v108.md#change) | Unequal fields, summable tails, weighted Gram vector and uniform fourth power error. |
| [Finding](#finding) | [C933 v108 determinant](../../claims/Yin_C_G0933_v108.md#cost) | Increment bounds, trace inequality and strict contradiction at full depth. |
| [Finding](#finding) | [C933 v90 conventions](../../claims/Yin_C_G0933_v90.md#statement) | Normalized integrals and distinction from the fixed exterior count hypothesis. |
| [Finding](#finding) | [C933 v90 rates](../../claims/Yin_C_G0933_v90.md#elementary) | Concatenation, subadditivity, infimum over lengths and concavity at arbitrary exterior count. |
| [Finding](#finding) | [Tao11 U001 product integrals](../literature/Tao11/Yin_U001.md#fubini) | Preliminary Theorem 1.7.15 for the nonnegative parts of finite torus integrands. |
| [Finding](#finding) | [Tao11 U001 dominated convergence](../literature/Tao11/Yin_U001.md#bounded-convergence) | Preliminary Theorem 1.4.49 with integrable domination in the lag sums of v108. |
| [Finding](#finding) | [GV14 translation](../literature/GV14/readme.md#rotation) | Comparison in Section 2.1.1 through (3) for the displacement and changed fields only. |
| [Finding](#finding) | [C345 v620 energy](../../claims/Yin_C_G0345_v620.md#statement) | Hyperbolic unit assumptions and earlier lower bound for comparison. |
| [Finding](#finding) | [C345 v620 occupied positions](../../claims/Yin_C_G0345_v620.md#quotient) | Integral germ, exact finite product coefficients, Parseval and the earlier asymptotic constant. |
| [Finding](#finding) | [C345 v620 centered solutions](../../claims/Yin_C_G0345_v620.md#recurrence) | Finite defect, negative exponents, nondivisibility and equality of energies. |
| [Finding](#finding) | [C933 v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of Theorem 1 and the reviewed pressure argument after the assessment append. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Comparison of the fixed v108 digest and independent coverage of Theorem 1 through its determinant step. |
| [Finding](#finding) | [C933 v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selection of the definitions, coordinates, means and translation used here. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Independent coverage of the v107 setup, endpoint, Gram and translation interfaces. |
| [Finding](#finding) | [C933 v90 decision](../../claims/Yin_C_G0933_v90.md#decision-entropy-at-the-expansion-scale) | Scope of the elementary argument within the bounded-count result. |
| [Finding](#finding) | [R2039](Yin_R_G2039_v1.md#finding) | Comparison at the elementary rate and finite-length reduction only. |
| [Finding](#finding) | [C345 v300 decision](../../claims/Yin_C_G0345_v300.md#decision-sparse-small-height-relations-reviewed) | Selection of the phase Gram argument with one-dimensional Bilu. |
| [Finding](#finding) | [R562 v300](Yin_R_G0562_v300.md#sparse-small-height-relations-review) | Independent check of uniform embedding probabilities and the bounded phase test. |
| [Finding](#finding) | [C345 v620 decision](../../claims/Yin_C_G0345_v620.md#decision-quotient-energy-reviewed) | Selection of the quotient and recurrence arguments. |
| [Finding](#finding) | [R562 v757](Yin_R_G0562_v757.md#finding) | Independent coverage of occupied coefficients, cancellation and the centered recurrence. |
