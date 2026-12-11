---
author: Yin
---

# Review of the first linear window at the constant-density unit-seed limit

<a id="finding"></a>
## An extreme coefficient anywhere in the window forces a forbidden recurrence

At 2026-12-11T09:40 an agent for Yin independently reviewed all five sections of G0147 v170.
The reviewer took no part in developing this proof and received the fixed text and review assignment without development discussion, author explanations or a previous finding on v170.
The bound of two holds simultaneously through each fixed multiple of the first discrepancy, including arbitrary moving test indices.

The inverse transform sends \(K=2\) to \((1+z)/(1-3z)\), and its doubled measure is \(4m\).
The actual germ has a genuine pole at \(s_i=1/\tau_i<1\), since \(1+s_iF_i(s_i)=0\) and \((1-s_i)(1+F_i(s_i))\ne0\).
Convergence and integrality give \(n_i\to\infty\).
The first-window comparison has no limiting atoms to remove, and its mass tends to four.
If a product of a fixed number of signed binomials of total degree \(O(s)\) has squared integral tending to zero at a scale with integer approximation on all fixed multiples of \(s\), Cauchy–Schwarz gives uniform convergence to zero for its shifted moments.
The bounded coefficient length and the enlarged comparison window make the integer convolutions exactly zero.
Both end coefficients are units, and reciprocity extends the bilateral integer data symmetrically.
Taking half the zeroth moment as Taylor constant gives the antisymmetric rational comparison with denominator supported on circle roots.
The delay-one inverse and finite Blaschke uniqueness force its equality with \(K_i^0\) after transforming back, contradicting the genuine pole.
This excludes saturation at four, and mass and integrality exclude larger magnitudes.

For the longer prefix, \(A(j)=2j+\sum_{l=1}^{j-1}(j-l)e_l\) uses only moments strictly below \(j\), including at \(j=N\).
The exact correction to a positive-index moment below \(N\) is \(t_i(1-A(j))\).
Expansion of the squared geometric sum against the true measure gives \(2A(N)+t_i(N^2-2B_N)\ge0\), with the zeroth-moment correction \(Nt_i\) included.
Splitting \(D_N\) into two geometric sums, squaring the triangle inequality and integrating against \(\eta_i\) gives \(A(N)\le2A(j)+2A(N-j)\).
Summing over the middle third of the indices gives \(B_N\gg N^2A(N)\).
Off any fixed neighborhood of one, a weighted geometric sum divided by \(N^2\) tends uniformly to zero, so the kernel with numerator \(\sum_{j<N}(N-j)|D_j(v)|^2\) and denominator \(N^2\) tends there to \(|1-v|^{-2}\).
Cutoffs against the varying measures followed by monotone exhaustion give \(B_N/N^2\to\infty\).
Combining the estimates yields \(t_iN^2=O(1)\).
The Abel bound for the true transform is \(o_C(N^2)\) because the weak limit has no atom at one.
It supplies uniform integer approximation on each larger window without any Fourier support condition on the comparison measures.

Any failure at magnitude three yields indices \(n\le L=O(n)\) and a fixed sign after extraction.
The power marginal has mass four and all its moments are integers by the comparisons at every fixed multiple of \(n\).
Weighting it by \(|1-\epsilon x|^2\) gives a symmetric integral measure of mass two.
If it were supported on finitely many torsion points, the original marginal could add only the torsion point \(\epsilon\), forcing the first-window concentration of \(1-v^{hL}\) for a fixed \(h\).
The integer transform decomposition therefore leaves positive continuous mass.
The two constant density alternatives of the mass-two classification are not integrable after division near \(\epsilon\).
The remaining squared binomial has mean two and must vanish at \(\epsilon\).
Division gives exactly \(W_b\), of mean \(b\), hence the remaining mass \(4-b\) is at \(\epsilon\) and \(1\le b\le4\).

For arbitrary \(j=O(n)\) outside \(L\mathbb Z\), all moments \(\int x^l y\) of a joint limit are integers, including at negative shifts.
Fourier decay along the even shifts isolates the atomic weighted moment \(A\) as an integer.
The continuous weighted density \(Q\) then has integer Fourier coefficients tending to zero at both ends and is a Laurent polynomial.
The pointwise bound by \(W_b\) enforces the full order at every circle zero of \(W_b\).
After shifting and monic division the quotient is integral Laurent with modulus at most one.
Parseval leaves zero or a single monomial with coefficient \(\pm1\), including when \(W_b=1\).
The monomial case makes \(y=cx^h\) on the continuous marginal by equality in the conditional triangle inequality.
The atom satisfies \(x=\epsilon\), so a product of two signed binomials has squared integral tending to zero.
Its second exponent \(j-hL\) is nonzero, and either sign of an exponent gives the same modulus.
The recurrence exclusion leaves only the atomic contribution at nonmultiple test indices.
Extraction of any countersequence of residues, with its bounded shift fixed, upgrades this conclusion to exact uniform agreement on each first-scale window.

The Gram matrix of seventeen occupied residues in any block of length \(n\) has limiting diagonal four and off-diagonal zero, since their nonzero pairwise differences have magnitude below \(n\).
Including the constant character bounds the sum of the seventeen squared integer moments by sixteen.
Thus \(L=O(n)\) gives a bounded number of occupied residues even when the scan position varies.
The relation \(c_{L-r}=\epsilon c_r\) gives a real \(P_i\) on the root coset, and extraction fixes a single polynomial \(P\) in the coordinates of the occupied residues.
Each character of the uniform image coset has moment zero or a sign.
After diagonal stabilization the characters with nonzero limiting moment form a subgroup of \(\mathbb Z^k\) with a sign homomorphism.
Compactness gives consistency of the common character equations, and finitely many generators suffice to place every sufficiently late image coset inside their solution coset \(E\).
Character orthogonality identifies the limiting uniform probability as Haar probability on \(E\).
The assertion includes \(k=0\).

In the joint limit with first coordinate \(x=v^L\), restrict to the atom \(x=\epsilon\).
For a fixed test character of the occupied coordinates, its exponent \(j=\sum h_a r_a\) is \(O(n)\).
When \(j=lL\) its moment on the atom is \(\epsilon^l(4-b)\).
Otherwise division with remainder gives \(j=a+lL\) with \(0<a<L\) and \(l\) bounded, even for negative \(j\).
The conditional calculation identifies its atomic moment as the limit of \(\epsilon^l c_a\), including an unoccupied residue.
Both formulas agree with the root-coset moments of \(P_i\), by orthogonality.
Further subsequences used for one tested character preserve the fixed joint limit.
Fourier uniqueness identifies the projected positive atomic restriction with \(P\,dm_E\).
Continuity and full support give pointwise nonnegativity on \(E\), hence on the actual image cosets by eventual inclusion.
This proves positivity of the moving-grid model even if the atomic part has mass zero.
The resulting measures are symmetric, have mass four, and have integral moments matching the actual germ on every fixed multiple of \(n\).
Their finite Fourier density and finite atomic support give a rational Herglotz transform without a disk pole.
The first discrepancy \(N\) therefore exists, \(N/n\to\infty\), and the longer-prefix comparison and recurrence exclusion apply at this new scale.

At every fixed negative shift \(l\), the index \(N+lL\) lies strictly below \(N\) and above \((b-1)L\) eventually.
Thus its model moment is entirely atomic and equals \(\epsilon^l c\), with \(c=\widehat\eta_i(N)\) fixed after extraction.
The moment at \(N\) instead stabilizes to the distinct integer \(e_N\).
In the second joint limit the negative even tail gives \(A=c\), and its continuous weighted density now has nonzero constant coefficient \(e_N-c\).
All its coefficients are again integral by the comparison on fixed multiples of \(N\).
The division and Parseval argument consequently forces a signed monomial multiplier of \(W_b\).
Together the continuous relation and the atomic equation give a product with exponents \(L,N-hL\), both positive eventually and of total degree \(O(N)\).
The vanishing squared integral contradicts the recurrence at the second scale.
This excludes every possible countersequence at magnitude three and proves the asserted moving-index bound.
The underlying integer-transform theorem was used at its recorded statement and application depth.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Absolute first-window bound](../../claims/Yin_C_G0147_v170.md#window) | Entire statement, identification of the Haar limit, genuine pole, arbitrary scanning index on each fixed linear window, and product recurrence. |
| [Finding](#finding) | [Longer positive comparison](../../claims/Yin_C_G0147_v170.md#prefix) | Exact prefix correction, Fejér test, middle-third bound, divergent normalized kernel integral, scale estimate and Abel approximation. |
| [Finding](#finding) | [Extreme marginal](../../claims/Yin_C_G0147_v170.md#extreme) | Nonzero continuous part, mass-two classification, division at the atom, all four possible masses, conditional density and signed binomial exclusions. |
| [Finding](#finding) | [Positive moving-grid model](../../claims/Yin_C_G0147_v170.md#model) | Uniform residue comparisons, Gram bound, image cosets and their eventual containment, test-character identification, positivity on each actual grid, exact matching and existence of the second discrepancy. |
| [Finding](#finding) | [Second-window contradiction](../../claims/Yin_C_G0147_v170.md#second) | Negative mixed-moment tail entirely from the atom, nonzero constant coefficient of the continuous weighted density, eventual positive exponents and recurrence contradiction. |
| [Finding](#finding) | [Inverse parametrization](../../claims/Yin_C_G0147_v160.md#parametrization) | Unit norm, mass four, constant germ two and pole parameter three. |
| [Finding](#finding) | [Actual moments on a first window](../../claims/Yin_C_G0147_v164.md#window) | Germ identity, true mass, real disk pole and uniform integer approximation for the Haar limit without atoms. |
| [Finding](#finding) | [Abel kernel bound](../../claims/Yin_C_G0147_v161.md#prefix) | Uniform small correction at any scale with bounded \(t_iN^2\) and a weak limit without an atom at one. |
| [Finding](#finding) | [Delay-one recurrence and inverse](../../claims/Yin_C_G0147_v161.md#recurrence) | Bilateral extension with half-mass constant, rational comparison, common-prefix uniqueness and genuine pole contradiction at both scales. |
| [Finding](#finding) | [Bilateral annihilator construction](../../ledger/Yin_L_G0462_v127.md#annihilator) | Unit end coefficients and reciprocity in the construction of the antisymmetric rational germ. |
| [Finding](#finding) | [Finite Blaschke uniqueness](../../ledger/Yin_L_G0462_v121.md#unique) | Matching sufficiently many Taylor coefficients after clearing disk poles. |
| [Finding](#finding) | [Integer measures at mass two](../../claims/Yin_C_G0345_v11.md#classification) | Integral Laurent density and finite torsion support on the circle, and the three continuous alternatives after weighting. |
| [Finding](#finding) | [Integer mean-two classification](../../claims/Yin_C_G0403_v1.md#integer-mean-two-classification) | Nonconstant finite symmetric nonnegative integral symbols at mean two are squared binomials. |
| [Finding](#finding) | [Integer Fourier–Stieltjes decomposition](../literature/San20/Yin_U001.md#fourier-stieltjes) | Cosets on the discrete integers give an integral Laurent density plus finite torsion support. |
