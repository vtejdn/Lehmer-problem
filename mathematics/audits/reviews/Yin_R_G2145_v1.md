---
author: Yin
---

# Independent review of the Bohr neighborhood forced by a large past fourth moment

## Finding

At 2026-12-26T09:37 UTC I found the full [inverse theorem](../../claims/Yin_C_G0933_v129.md#statement), its proof and the simultaneous shift estimates supported as stated.
I found no unresolved mathematical step at this scope.
The lower size constant \(c_1\) may depend on the fixed widths, while the rank bound, \(c\) and \(C\) depend only on \(\kappa\).

Sheng Yin is the human record author.
I worked as an isolated Codex reviewer in a fresh context with no role in developing or repairing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0933_v129.md`, lines 1–374, 19,939 bytes, SHA-256 `FC03673DE6EF48D941D871C15AE26B95A68FCC1FDC6069AD5E5F6304D57D930C`.
I received the fixed input, scope, startup facts and original objective.
I formed my initial findings from the candidate and the cited local mathematical arguments before consulting the source inspections, selected input decisions and earlier findings at the interfaces below.
I used no development dialogue or author defense.
I checked the external statements against the retained source evidence and their hypotheses against the actual uses, without reopening the originals or auditing the external proofs.

### Projection and the size of the spectrum

The positive lower bound excludes the empty multiset.
The factor two in (1) allows the choice with fourth moment at least \(\kappa\mu\) even without attainment.
At each input the finitely many positive depths give convergence on some disk of radius greater than one, with no uniform radius required.
The zero of the factor for \(\beta\) is \(e^{-d_\beta}e(\theta_\beta)=1/\bar\beta\).
Its denominator is nonzero there, and the full product has a zero there of order \(b_\beta\).
Thus evaluation of \((z\,d/dz)^j(\Theta Q)\) vanishes for every required \(j\), including \(j=0\) with the constant coefficient retained.
Conjugating the past coefficients in the pairing gives exactly this evaluation.
This proves (4) also for repeated points, extending the geometric series calculation in v110.

The unit boundary modulus and the real constant term \(e^{-\sigma}\) give \(\int |1-\Theta|^2=2(1-e^{-\sigma})\).
Consequently \(w\le\sigma/\mu\le1\), \(f\le2/\mu\), and (4) with a monomial gives \(|u_\ell|^2\le2\mu w\).
This suffices without the alternative Gram bound of v107.
In particular \(\kappa=1\) makes (1) impossible since \(w<1\).
The terms outside \(B\) contribute at most \(\kappa\mu/2\) to the fourth moment and those inside at most \(2\mu p\).
Hence \(p\ge\kappa/4\) and the threshold gives \(|B|\le2/(\kappa\mu)\).

The normalized restriction has squared pairing \(p\) and circle norm one.
Cauchy–Schwarz in (4) gives \(\int |Q|^2\,d\omega\ge\kappa/(8\mu)\).
The coefficients of \(|Q|^2\) have supremum at most one by integration and absolute sum at most \(|B|\) by the autocorrelation formula.
Thus the contribution with \(-k\notin H\) is at most \(\eta |B|\le\kappa/(16\mu)\).
Each remaining term has modulus at most \(w\le1\), while Bessel's inequality on finite subsets gives \(\eta^2 |H|\le\int f^2\le2/\mu\), including finiteness.
These are both bounds in (7) for arbitrary lag locations.

### Energy, properness and the widths

With the indicated phases, \(\int T\,d\omega=\sum_{k\in H}|\widehat\omega(k)|\).
Hölder for a measure of mass \(w\) gives the factor \(w^3\) in the fourth power.
The Haar integral of \(|T|^4\) counts only ordered equal sums with weights of modulus one, so
\[
 \mathcal E(H)\ge \tfrac12\mu\eta^4 M^4
 \ge (\kappa\eta^4/32) M^3.
\]
Only this expansion from C147 v208 is used.
There is no gap condition on the smaller coefficients.

For Tao08 take both sets equal to \(H\) in discrete \(\mathbb Z\), with energy fraction \(\kappa\eta^4/32\).
The intersection \(S\) of \(H\) with the supplied translate of an approximate group \(\mathcal D\) has size \(\gg_\kappa M\).
Its double sum lies in a translate of \(\mathcal D+\mathcal D\), of size \(O_\kappa(|\mathcal D|)=O_\kappa(M)\).
This supplies precisely the doubling hypothesis for Tao10b with enlargement function one.
The finite subgroup is trivial in \(\mathbb Z\).
Flooring the widths preserves the integer labels, and each width is at least one.
Properness precludes zero steps and allows each negative step to be reflected with its coordinate.

Write \(s_0=s_0(\kappa)\) for a rank bound.
After fixing \(s\), pass to successive subsequences in each of the finitely many coordinates.
Keep a width occurring infinitely often if possible, since otherwise each bounded range occurs only finitely often and the width diverges.
Since \(WV=|P|\asymp_\kappa 1/\mu\), some width diverges.
Restriction to zero in the fixed coordinates preserves injectivity and gives \(V\le 2rL+1\).
Also
\[
 3^{-s_0} V\le\prod_{i\le r}N_i\le V,\qquad
 V\asymp_\kappa (W\mu)^{-1}.
\]
Thus only the lower size bound needs a factor \(1/W\), since \(W\ge1\).
For the spectral estimate the most populated slice contains at least \(|S|/W\) points, a fraction at least \(|S|/(WV)=|S|/|P|\ge\delta(\kappa)>0\).
The finitely many fixed-coordinate labels allow a further subsequence, but their shift \(a\) can vary without restriction.
The case with no fixed widths has \(W=1\) and \(a=0\).

### A common translate

Dividing the cited Fejér kernel by \(R\) gives value one at zero and the weights in (11).
The expansion pairs each character with its conjugate under the two integrations because \(\omega\) is real.
The shift \(a\) is included in both factors, and even repeated frequencies outside the proper box contribute nonnegative terms.
With \(R_i=2N_i+1\) every selected tuple has weight at least \(2^{-r}/V\).
One can therefore take \(b=\delta(\kappa)2^{-s_0}\eta^2\) before removing the phase by the triangle inequality.

The geometric sum gives \(K\le1/(16A^2)\) off \(\mathcal B_A\) using any violated coordinate.
Since the pair measure has mass \(w^2\le1\), the choice of \(A\) leaves pair mass at least \(b/2\) on the closed difference condition.
The indicator is product measurable on the two Borel circles, and the measures are finite.
Tonelli gives measurable sections and hence some translate with mass at least \(\lambda=b/4\), since \(w\le1\).
This argument uses neither the Lipschitz approximation rate flagged in Tao10 nor the repeated integral order in Tao11, Theorem 1.7.21(iii).

### Transfer for arbitrary multiplicities

For fixed \(\tau\) the total initial length is \(\sigma/\tau\le\mu/\tau<1/100\) eventually.
Two meeting arcs can be lifted to overlapping intervals of combined span at most their summed length.
Each merger decreases the number of arcs and preserves the assigned lists and their total depth per unit length.
Thus even coincident occurrences are counted once each, and a final arc of length \(a_J\) carries exactly \(\tau a_J\).

The real constant term and positive nonconstant frequencies give
\[
 2\int(\Re G)^2=\int |G|^2+\Big(\sum_J a_J\Big)^2.
\]
The cross integral of the real kernels is \(P_{a_I+a_J}(x_I-x_J)\) by their absolutely convergent Fourier series.
For \(a_J\le a_I\), the two-sided Poisson estimate applies since \(a_I+a_J<1\).
The scale increases by at most two and moving the center to \(y\in J\) changes the distance by at most \(a_I/2\).
Consequently
\[
 \sum_{a_J\le a_I} a_J P_{a_I+a_J}(x_I-x_J)
 \ll \sum_{a_J\le a_I}\int_J P_{a_I}(x_I-y)\,dy \le 1 .
\]
This includes the diagonal.
Weighting by \(a_I\) and reversing the unequal pairs proves (14) using disjointness only before enlargement.

Off \(U_4\), \(\|x-y\|_{\mathbb T}\ge s_J-a_J/2\ge3s_J/4\).
The two denominators in \(q'/q\) have equal modulus \(\gg s_J\) all along the path.
Writing \(v=e^{-u}\), differentiation of the displayed logarithmic derivative gives
\[
 -\frac{vz}{(v-z)^2}+\frac{vz}{(1-vz)^2}=O(s_J^{-2}).
\]
The logarithmic derivative at \(u=0\) is \(-(1+z)/(1-z)\).
Replacing \(z\) there by \(e^{-a_J}e(x-x_J)\) changes the input by \(O(a_J)\) and the fraction by \(O(a_J/s_J^2)\).
Integration gives error \(O((d^2+da_J)/s_J^2)\) for that occurrence.
Since \(d\le\tau a_J\) and the assigned depths sum to \(\tau a_J\), the combined error is \(O(\tau\sum_J a_J^2/s_J^2)=O(\tau\Re G)\).
Each integrated logarithm is imaginary and exponentiates to its factor starting at one, so their sum \(\ell\) satisfies \(|1-\Theta|\le|\ell|\) regardless of winding.
By (14) the squared integral off \(U_4\) is \(O(\tau^2\sum_J a_J)=O(\tau\sigma)\).
Division by \(2\mu\) proves (13) with an absolute constant, without a complete orbit, separation, or any lower bound on individual depths.

### Short arcs, multiplicities and shifts

Fix \(\tau\) using \(C_0\tau\le\lambda/4\) and \(0<\tau<1/10\).
Every maximizing coordinate \(j\) eventually has \(A/N_j<1/2\) by divergence of the minimum width.
Centers of the lifted intervals meeting \(4J\) belong to an interval of length \(4a_J+2A/L\) on a mesh of step \(1/h_j\).
Their number is at most \(4h_j a_J+2A/N_j+1\le4h_j a_J+2\), including arcs crossing zero.
Multiplying by \(2A/L\), summing over \(a_J>T_0/L\) and applying the density bound \(2/\mu\) gives
\[
 \frac{16A}{\tau N_j}+\frac{8A}{\tau T_0}.
\]
It suffices to take \(T_0\ge\max(1,64A/(\tau\lambda))\) and then \(\min_i N_i\ge128A/(\tau\lambda)\) on a tail.
All choices through \(T_0\) depend only on \(\kappa\).

Subtracting the two losses of at most \(\lambda/4\) each yields
\[
 \lambda/2\le\omega\Big(\mathcal B\cap\bigcup_{J\in\mathcal J}4J\Big)
 \le (8/\mu)\sum_{J\in\mathcal J}a_J
\]
by the union bound and (5).
Thus \(D(F)=\tau\sum_{J\in\mathcal J}a_J\ge\tau\lambda\mu/16\).
A single point in \(4J\cap\mathcal B\) works for every coordinate of every occurrence assigned to \(J\).
The distance cost is at most \(5a_J/2\), so \(h_i N_i\le L\) gives the common radius parameter \(A+5T_0/2\).
For a test arc of length \(1/L\) all selected original arcs meeting it fit in its \(T_0/L\) neighborhood.
Their disjoint lengths sum to at most \((1+2T_0)/L\).

Taking the maximum of the two reflected multiplicities preserves \(F\) and stays within \(E\), including at real points.
Conjugation preserves depth, so summing the estimates for \(I\) and \(-I\) costs at most a factor two even on overlaps.
This proves (2)–(3) with \(c=\tau\lambda/16\) and a single \(C(\kappa)\) covering the upper size bound, the radius and \(2\tau(1+2T_0)\).
An arc through one selected angle bounds each individual depth by \(C/L\).
Fixing its sign once, the triangle inequalities for the integer shift and the torus distance give respectively \(r\rho L\) and \(rC\rho\), and multiplying the first by the depth gives \(rC\rho\) as well.

This is an intermediate inverse implication along a subsequence.
The earlier rounding and partition in v120 and v121 serve only as comparisons.
Recovery from shifted measurements, addition across different groups and the original Lehmer alternative remain outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v129 theorem](../../claims/Yin_C_G0933_v129.md#statement) | Full hypotheses, real past with multiplicities, subsequence, properness, depth, angular and local bounds and dependence of constants. |
| [Finding](#finding) | [C933 v129 scope](../../claims/Yin_C_G0933_v129.md#origin) | Distinction between the two earlier angular constructions and the present argument on integer frequencies. |
| [Finding](#finding) | [C933 v129 projection](../../claims/Yin_C_G0933_v129.md#projection) | Repeated zeros, pairing, normalization, sparse restriction and both spectral bounds (4)–(7). |
| [Finding](#finding) | [C933 v129 energy](../../claims/Yin_C_G0933_v129.md#energy) | Ordered quadruples, both structure theorems and the integer progression in (8). |
| [Finding](#finding) | [C933 v129 widths](../../claims/Yin_C_G0933_v129.md#slice) | Subsequence, injectivity, the loss in (9) and the uniform density in (10). |
| [Finding](#finding) | [C933 v129 translate](../../claims/Yin_C_G0933_v129.md#bohr) | Shifted product expansion, repetitions, tail and measurable sections in (11)–(12). |
| [Finding](#finding) | [C933 v129 arc estimate](../../claims/Yin_C_G0933_v129.md#transfer) | Assigned depths, Poisson cross terms, logarithm and uniform estimates (13)–(14). |
| [Finding](#finding) | [C933 v129 selection](../../claims/Yin_C_G0933_v129.md#selection) | Long-arc count, retained depth, common sign, local packing and reflected multiplicities. |
| [Finding](#finding) | [C933 v129 shifts](../../claims/Yin_C_G0933_v129.md#limits) | Simultaneous bounds for all reduced boxes and the limits of the implication. |
| [Finding](#finding) | [C933 v107 setting](../../claims/Yin_C_G0933_v107.md#statement) | Natural logarithms and the original polynomial setting of the past. |
| [Finding](#finding) | [C933 v107 past](../../claims/Yin_C_G0933_v107.md#distribution) | Real conjugate coefficients, all multiplicity indices and the zeroth lag. |
| [Finding](#finding) | [C933 v107 evaluation](../../claims/Yin_C_G0933_v107.md#gram) | Unweighted evaluation bound only, also derived from (4). |
| [Finding](#finding) | [C933 v108 Theorem 1](../../claims/Yin_C_G0933_v108.md#statement) | Fourth moment normalization and distinction from the full-depth pressure hypothesis. |
| [Finding](#finding) | [C933 v108 concentration](../../claims/Yin_C_G0933_v108.md#fourth) | Fixed-threshold mass estimate applied quantitatively. |
| [Finding](#finding) | [C933 v110 setting](../../claims/Yin_C_G0933_v110.md#statement) | Original simple modes and complete orbit assumptions excluded from the present inference. |
| [Finding](#finding) | [C933 v110 orthogonality](../../claims/Yin_C_G0933_v110.md#lags) | Geometric series pairing and normalized restriction, extended here by differentiated evaluation. |
| [Finding](#finding) | [C933 v110 arcs](../../claims/Yin_C_G0933_v110.md#transfer) | Merging, (9) and the unweighted complement estimate with total depth replaced by the selected sum. |
| [Finding](#finding) | [C147 v208 conventions](../../claims/Yin_C_G0147_v208.md#statement) | Haar and ordered energy conventions, with no use of the Fourier gap conclusion. |
| [Finding](#finding) | [C147 v208 fourth power](../../claims/Yin_C_G0147_v208.md#energy) | Phase alignment and equal-sum expansion only. |
| [Finding](#finding) | [C933 v120 comparison](../../claims/Yin_C_G0933_v120.md#extraction) | Rounded angular residues and separation for the comparison only. |
| [Finding](#finding) | [C933 v121 comparison](../../claims/Yin_C_G0933_v121.md#partition) | Partition of angular labels at comparable depths for the comparison only. |
| [Finding](#finding) | [Tao08 U001](../literature/Tao08/Yin_U001.md#energy) | Counting energy and Theorem 5.4 (i) to (iv) for two copies of a finite subset of the integers. |
| [Finding](#finding) | [Tao08 edition](../literature/Tao08/readme.md#edition) | Revised preprint v3, definitions on pp. 7 and 9 and theorem on pp. 17–18. |
| [Finding](#finding) | [Tao10b U001 definitions](../literature/Tao10b/Yin_U001.md#properness) | A.7 and A.9, positive widths and injective symmetric labels at dilation one. |
| [Finding](#finding) | [Tao10b U001 theorem](../literature/Tao10b/Yin_U001.md#proper-progression) | A.10 with constant enlargement one, uniform size and rank. |
| [Finding](#finding) | [Tao10b edition](../literature/Tao10b/readme.md#edition) | Journal p. 173 for the two definitions and the theorem. |
| [Finding](#finding) | [Tao10 U001](../literature/Tao10/Yin_U001.md#fejer-rate) | Finite kernel in the HTML proof of Proposition 9, normalized at zero, excluding the approximation rate. |
| [Finding](#finding) | [Tao11 U001](../literature/Tao11/Yin_U001.md#fubini) | Theorem 1.7.15 for the nonnegative indicator on the product of finite measure spaces. |
| [Finding](#finding) | [Tao11 edition](../literature/Tao11/readme.md#edition) | Preliminary text, printed pp. 200–201 and the page offset for section 1.7. |
| [Finding](#finding) | [ABR01 kernel](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel and mass attribution on pp. 12–15, with the estimates checked directly. |
| [Finding](#finding) | [C933 v107 decision](../../claims/Yin_C_G0933_v107.md#decision-determinant-of-cosine-means) | Selection of the distribution and Gram passages and R2122. |
| [Finding](#finding) | [R2122](Yin_R_G2122_v1.md#finding) | Earlier review of the real modes, multiplicities and unweighted bound in v107. |
| [Finding](#finding) | [C933 v108 decision](../../claims/Yin_C_G0933_v108.md#decision-adjusted-fields-and-angle-count) | Selection of the fourth moment passage and R2123. |
| [Finding](#finding) | [R2123](Yin_R_G2123_v1.md#finding) | Earlier review of the threshold estimate in v108. |
| [Finding](#finding) | [C933 v110 decision](../../claims/Yin_C_G0933_v110.md#decision-equidistribution-and-sparse-compressions) | Selection of the product and lag passages and R2125. |
| [Finding](#finding) | [R2125](Yin_R_G2125_v1.md#finding) | Earlier review of the cluster estimate and simple-zero pairing in v110. |
| [Finding](#finding) | [C147 v208 decision](../../claims/Yin_C_G0147_v208.md#decision-level-set-gap) | Selection of the energy passage and R1516. |
| [Finding](#finding) | [R1516](Yin_R_G1516_v1.md#finding) | Earlier review of the fourth power expansion in v208. |
