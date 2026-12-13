---
author: Yin
---

# Independent review of the logarithmic bound for squared radial displacements in C0855 v10

## Finding

At 2026-12-13T14:02 UTC I completed this independent whole-proof review for Yin of [C0855 v10](../../claims/Yin_C_G0855_v10.md), lines 1–312, SHA256 `F5897DC8DFA2C59B7D42863B453F12D7EC0F870FB6F09403DC50A18873E4ED80`.
I was the reviewing agent and took no part in development or repair.
I received the fixed candidate and requested checks without proposer discussion, defense or a prior verdict.
I formed my findings from the statement, argument and actual mathematical inputs before consulting the earlier reviews of those inputs.

**I recommend a proved assessment of (1) and (2) at the stated scope.**
I found no mathematical gap in (3)–(7), their application, the descent or the finite example.
The source qualifications below concern attribution only.
This finding makes no adoption and covers neither later versions nor completion of [G0001](../../tasks/Yin_T_G0001_v1.md#lehmer-entropy-growth) or the [unrestricted question cited in v10](../../tasks/Yin_T_G0002_v1.md#contract).

### Arithmetic and branches

For a monic irreducible reciprocal integer polynomial of positive degree with constant one and no unit-circle roots, odd degree would give \(P(-1)=0\).
Conjugation and reciprocity pair the roots as \(\alpha,1/\bar\alpha\), giving exactly \(h=d/2\ge1\) exterior occurrences.
Thus \(g>0\) and \(m>0\).
The [Den09 convention](../literature/Den09/Yin_U001.md#mahler-measure) gives the sum of positive log radii by the one-variable circle mean, with no division by degree and both conjugates counted.

First assume distinct squares.
The coefficients of every \(P_{[a]}\) are symmetric integral polynomials in the original roots and hence are integers.
Inversion invariance and \(\prod\alpha=1\) in even degree give both product expressions with constant one.
An intersection of the squared and fourth-powered sets would identify two Galois orbits, impossible since \(e^{2g}<e^{4g}\).
Hence \(1/S\) has simple poles at the squared roots and cannot be a rational square.
Neither fourth-power simplicity nor stability of all powered degrees is needed.

For monic integral \(U\) of even degree, the product \(U(z)U(-z)\) gives the polynomial on the squared roots evaluated at \(z^2\) with positive leading sign.
Reduction of \(A(z)^2-zC(z)^2\) modulo two gives \(U(z)\).
The parts for \(P_{[2]}\) and \(P\) therefore differ by multiples of two, so their respective squares differ by multiples of four.
In \(S=P_{[2]}^2(1+4V)\) we have \(V=(P_{[4]}-P_{[2]})/(4P_{[2]})\in z\mathbb Z[[z]]\).
The zero-constant solution of \(L+L^2=V\) has integral coefficients successively, and \(P_{[2]}(1+2L)\) has constant one.
Its reciprocal is the required integral \(T\).

A complementary loop has equal indices at the two ends of each connected pairing, also for repeated occurrences or intersecting cuts.
Thus the winding of \(S\) is even and the square root has trivial sign monodromy on each component.
Given the arithmetic above, (3) uses only the stated branch condition on a compact subset of \(\mathbb C^\times\) containing all roots of \(S\).
Reciprocity of degree \(2d\) gives \(z^{-h}T(1/z)\) at infinity.
The branch at zero gives \(\epsilon z^hT(z)\), with a fixed sign even if the two ends belong to different components.

### Orientation and nonsingular sections

Taking every closed grid square meeting \(K\) puts even grid-edge and vertex contacts in the interior of the union.
A fine mesh keeps it away from zero and its boundary within one mesh diagonal of \(K\).
On summing the complementary regions between the two circles the oriented chain is large circle minus small circle minus \(\Gamma\), both circles taken counterclockwise.
Holes contribute their own boundary edges and vertex contacts cause no extra term.
The coefficient of \(z^{-1}\) in \(fz^{j-1}\) on the large circle is \(b_{j-h}\) for \(j\ge h\) and zero otherwise.
On the small circle it is \(\epsilon b_{-j-h}\) for \(j\le-h\) and zero otherwise.
This proves (4), including \(a_0=0\), \(a_h=1\), \(a_{-h}=-\epsilon\) and \(a_{-j}=-\epsilon a_j\).
The positive series \(z^hT(z)\) is nonrational.

Put \(\delta=-\epsilon\).
When \(\Delta_n\ne0=\Delta_{n+1}\), the two end blocks of size \(n\) force nullity one and both end coefficients of the null polynomial \(p\) nonzero.
Transposition and simultaneous reversal each multiply the matrix by \(\delta\), so the left and right radicals agree and the reverse of \(p\) spans the same line.
For \(k>n\), \(\mathcal B(p,z^k)=\delta\sum_j p_j a_{k-j}\).
If all these values vanished, multiplying the positive series by \(p\) would give a polynomial of degree at most \(n\).
The first nonzero value at \(n+r\) therefore exists, and reversal gives the matching nonzero value at \(-r\) and the full intervening vanishing interval.

In size \(n+2r\) the low and high \(r\) coefficients isolate the first and last \(r\) translates of \(p\) by triangular systems with diagonals \(p_0,p_n\).
The remaining middle monomials give the translated nonsingular block.
Their exponents minus the shifts range within \([1-r,n+r-1]\), so the cross terms vanish.
Within the translate block, displacements of modulus below \(r\) vanish, and displacement \(r\) gives \(p_n\mathcal B(p,z^{n+r})\ne0\).
In the upper right block the displacement in position \((i,j)\) is \(r+j-i\), so this block is upper triangular with that nonzero diagonal.
The lower left block is its \(\delta\)-multiple transpose, and both diagonal blocks vanish.
This proves invertibility of the extension in either sign.
This includes \(n=0,p=1,r=h\) with empty middle block.
An already nonsingular next size needs no construction.
Iteration gives unbounded sizes even though all odd skew sections vanish.

### The two limits

With \(d\mu=f(z)\,dz/(2\pi i z)\), the entries are \(\int z^i z^{-j}\,d\mu\).
Expanding the two determinants and relabeling variables gives \(n!\Delta_n\) under the product integral.
The second Vandermonde uses inverses, giving the factor \(|z_i-z_j|^2/(|z_i||z_j|)\) per unordered pair in absolute value.
Its negative logarithm is twice the kernel of \(W\).
For a nonzero integer determinant the lower bound is one, \(0<A_\Gamma<\infty\), and a maximizing tuple has distinct entries.
Thus the ordered off-diagonal sum divided by \(n^2\) is at most \((n\log A_\Gamma-\log(n!))/n^2=o(1)\) on the fixed contour.

Capping above at \(M>0\) cannot increase this sum and adds exactly \(M/n\) on the empirical diagonal.
Compactness gives a weakly convergent subsequence of the empirical probabilities, and finite sums of products of continuous functions approximate continuous functions uniformly on the compact product.
Thus the product probabilities converge weakly and the continuous capped kernel has nonpositive integral in the limit.
The common lower bound on a compact annulus permits monotone convergence after a constant shift.
Only then need the contours approach \(K\), where the mesh bound forces support of any limit and the same truncation gives (3).
In particular \(\nu\) has finite ordinary energy since \(\log|z|\) is bounded there.
No contour norm uniform in the mesh or in \(P\) is required.

### Equilibrium, inversion and the disk bound

I checked the general compact-set argument in [v7](../../claims/Yin_C_G0855_v7.md#energy) behind [v8 (4)–(6)](../../claims/Yin_C_G0855_v8.md#disk).
The unit circle carries a probability of energy zero, hence \(H\) is nonpolar and \(l\ge0\).
The [Vandermonde expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) bounds each energy below by \(V=-l\), and capped energies of maximizing configurations give the reverse bound for the minimum.
First variation gives mutual energy at least \(V\).
Applying this to normalized restrictions of \(\omega\) gives \(U^\omega=V\) almost everywhere for \(\omega\), then \(U^\omega\le V\) on its support by lower semicontinuity.
For exterior approaches the nearest-support-point comparison bounds the local excess by \(\log 2\) times the mass near the limit point, tending to zero by atomlessness.
Away from that point the log ratio tends uniformly to zero.
The maximum principle gives the global upper bound and therefore equality in every finite-energy pairing on \(H\).

Pairing with normalized area and using the super-mean inequality gives constancy throughout the open disk.
The circular mean minus the central value is \(-\int_{|w|<r}\log(r/|w|)\,d\omega(w)=0\) for \(0<r<1\).
Thus \(|w|\ge1\) on the support and evaluation at zero gives \(\int\log|w|\,d\omega=l\).
The expansion on every smaller disk gives \(\int w^{-j}\,d\omega=0\) for \(j>0\) by uniqueness of the analytic series with constant real part.
In particular the positive analytic moments of \(\iota_*\omega\) are the **conjugates** of these inverse moments.

Inversion adds the two log-radius means to mutual energy and preserves finiteness on compact supports away from zero.
Here \(\iota_*\omega\) is carried by \(D\), while \(\iota_*\nu\) is carried by \(K\) by the assumed symmetry.
Writing \(q=\int\log|z|\,d\nu\), the reflected self-energy is \(-l+2l=l\), the pairing with \(\omega\) is \(-l\), and \(I(\nu,\iota_*\omega)=-l-q+l=-q\).
The common lower kernel bound gives absolute integrability of all the pairings just used.
Consequently \(I(\rho)=-l/2\), \(2I(\nu,\rho)=-l-q\), and
\[
  0\le I(\nu-\rho)=W(\nu)+l/2\le l/2
\]
for the probability from (3).

For \(x=\iota z\) under \(\omega\), the geometric ratio \(\bar c x/(1+t)\) has modulus strictly below one uniformly for fixed \(t>0\).
The mean of \(\Re(t/(1+t-\bar c x))\) is therefore \(t/(1+t)\).
With \(y=(1-\bar c x)/t\), \(\Re y\ge0\) gives positivity, and \(|y|\le1\) gives the lower bound \(1/2\), including equality on the disk boundary.
This bounds the reflected mass.
The distance contraction \(|\iota z-c|=|z-c|/|z|\) bounds the original mass by the reflected one, hence also bounds their average.

### The cover and the constants

The [C0345 v172 identity](../../claims/Yin_C_G0345_v172.md#disk) applies to the real compactly supported mass-zero difference \(\eta=\nu-\rho\) with the absolute integrability just checked.
I checked the smoothing justification at this generality.
For a smooth compactly supported radial probability mollifier, the circle mean bounds the once and twice averaged logarithmic kernels above by the original kernel.
They are uniformly bounded below on the relevant compact difference set and converge off the diagonal, which is null for \(|\eta|\otimes|\eta|\).
Dominated convergence thus applies to the regularized energies, including mixed regularizations.
For smooth charges the potential and gradient are \(O(|z|^{-1})\) and \(O(|z|^{-2})\) at infinity by zero mass.
Integration by parts with \(-\Delta U=2\pi\eta\) therefore gives \(\int|\nabla U|^2=2\pi I(\eta)\) at the smooth level.
The mixed identities make the regularized gradients Cauchy in \(L^2\), with distributional limit \(\nabla U^\eta\).
Testing and applying Cauchy–Schwarz gives precisely the factor \(1/(2\pi)\) in v10.
Mollifying the compact Lipschitz test gives uniform convergence with no increase of its gradient norm.

If \(R=1/(4S_0)\le e\), (7) follows from \(l\ge0\), including \(R\le1\) without forming the cutoffs.
Otherwise each cutoff has normalized gradient cost \(\int_{r_j}^{Rr_j}dt/(t\log^2 R)=1/\log R\).
The finite maximum has an active gradient almost everywhere, including zero on constant regions.
Duplicate disks, overlaps and ties add no cost beyond the sum.
Integrating the ball bound over the layers gives
\[
 \int f\,d\rho\le\frac{1}{\log R}\sum_j\int_{r_j}^{Rr_j}\frac{2\,dt}{1+t}
 \le\frac{2(R-1)S_0}{\log R}<\frac1{2\log R}.
\]
Since \(f=1\) on \(K\), the lower bound on \(\int f\,d\eta\) is positive before squaring.
It follows that \(sl/2\ge\log R-1+1/(4\log R)\), proving (7) also in the nontrivial range.

The two powers of each reflected pair give \(s=2h=d\) radial segments counted with multiplicity.
Reflection exchanges their endpoints, and \(1-e^{-au}\le e^{au}-1\le au e^{4m}\) gives positive covering radii with \(S_0\le6me^{4m}\).
Adjoining \(D\) leaves only the outward slits.
In [v2 SC1–SC2](../../claims/Yin_C_G0855_v2.md#argument) the normalized Joukowski image removes an interval of total length \(2+e^v+e^{-v}\), hence capacity \(\cosh^2(v/2)\).
For the finite slit union the exterior is simply connected on the sphere and each boundary point is regular by comparison with an incident segment.
On the common exterior the sum of the individual disk Green deficits dominates the union deficit at every boundary point, since one slit set is incident and the remaining deficits are nonnegative.
The logarithmic singularities cancel, so the minimum principle includes infinity and yields the required upper bound, also for repeated directions.
Integrating \(\tanh x\le x\) for \(x\ge0\) now gives
\[
 B(m)\le \bigl(\log(1/(4S_0))-1\bigr)_+
 \le dl/2\le \frac d2\,\frac{2^2+4^2}{4}E_2(P)=\frac52dE_2(P).
\]
This accounts for \(24=4\cdot6\), the subtraction \(4m+1\), and the factor \(2/5\) in (1).

### Descent, asymptotics and the sign example

Maximal dyadic substitution preserves monicity, constant one and reciprocity by coefficient comparison.
A factorization of \(P_0\) would lift, as would a circle root.
By separability a square collision gives distinct opposite roots, forcing \(P_0(-z)=(-1)^{\deg P_0}P_0(z)\) by irreducibility.
The constant term forces even degree, hence a further substitution, contradicting maximality as in [C0345 v170](../../claims/Yin_C_G0345_v170.md#dyadic).
Each root has \(k\) distinct lifts since it is nonzero.
The positive log radii divide by \(k\), so \(m,dE_2,dg\) are all invariant, including \(k=1\).
Without the descent the simple-pole argument could fail.
As \(m\to0\), the denominator in (2) is eventually positive and \(B(m)/\log(1/m)\to1\).
Together with \(E_2\le mg\) this gives both liminf inequalities.
The derivation of SC15 in v2 assumes that all positive powers retain the original degree.
For the nontorsion reciprocal units here, v2 Part A also gives \(dE_2\ge1/20\) without that assumption, since the sum of all squared log radii is \(2E_2\).
The new right side improves on \(1/20\) exactly when \(B(m)>1/8\), hence eventually as \(m\to0\).
Since \(d\) is unbounded, (1) alone supplies no uniform positive gap in \(m\).

In the quadratic example the positive reciprocal roots have sums of second and fourth powers \(7,47\).
The negative ray avoids the cuts and the monic square root is positive there near infinity, hence at zero by continuity.
From \(ST^2=1\) one gets \(b_1=27\) and \(2b_2=3\cdot54^2/4-331\), so \(b_2=928\).
The section of size two has determinant \(\epsilon\).
For \(\epsilon=1\) the odd sections vanish and direct expansion gives \((1-27^2+928)^2=40000\) at size four.
Adding the circle separates the two ends and permits the independent sign flip at zero.
For \(\epsilon=-1\) the symmetric section of size three has determinant \(2\cdot27=54\).
Covering that entire circle forces \(S_0\ge1\) by projection onto a diameter, so this test does not use a positive right side in (7).

### Sources and limits of reuse

The [C0917 v58 statement](../../claims/Yin_C_G0917_v58.md#statement) supplies motivation.
Its individual factors under the extra small-measure hypothesis fit v10, which requires no specialization theorem, trace construction or simultaneous bound on their number.
For comparison I consulted [R1086 v1](Yin_R_G1086_v1.md#raw-p2-whole), [R1086 v3](Yin_R_G1086_v3.md#disconnected-salem-cut-whole),
[R1530](Yin_R_G1530_v1.md#finding), [R1533](Yin_R_G1533_v1.md#finding),
[R0562 v170](Yin_R_G0562_v170.md#finding), [R0562 v172](Yin_R_G0562_v172.md#finding) and [R1076 v2](Yin_R_G1076_v2.md#mask-depth-whole).
Their relevant scopes agree with the checks above.
No earlier verdict supplies the new two-ended determinant or the cover estimate.

I verified the explicit attributions at their stated depth.
The [journal record](https://doi.org/10.1016/j.jnt.2021.07.026) agrees with item 74 in the indexed [author list](https://math.okstate.edu/people/igor/papers.html).
In [Pritsker, arXiv:2101.06710v1](https://arxiv.org/pdf/2101.06710v1#page=3), pp. 3–5, Theorem 1 concerns the house, (2.1)–(2.3) give the powered radical and reflected cuts, and (2.4) uses the weight \(|z|^{-1/2}\).
Lemma 4 on pp. 5–6 concerns the radical with its own expansions.
Lemma 5 and (3.7) on pp. 6–7 use two harmonic measures for an empty-interior compact set with connected complement containing zero.
Here the integrand is \(z^h/\sqrt S\), and \(\rho\) uses the equilibrium of \(D\cup K\).
Pritsker's Theorem 3 on p. 4 cites Robinson at p. 533 and reference [13] on p. 12 confirms the bibliographic details.
I checked Robinson's attribution through Pritsker only.
No assertion from Robinson's original proof, no sign from Lemma 4 and no connected-complement restriction enter v10.

I checked [Dimitrov, arXiv:1912.12545v1](https://arxiv.org/pdf/1912.12545v1#page=3), pp. 3–4, against [C0860 v2](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope).
Lemma 2.1 credits Arnold and Smyth and gives the mod-four congruence for every monic integer polynomial.
Proposition 2.2, (4), also identifies the integral radical before inversion.
The local proof supplies both steps.
For capacity I accept the standard normalizations checked in Dimitrov §3, pp. 12–13, and [Saff, arXiv:1010.3760v1](https://arxiv.org/pdf/1010.3760), Theorems 1.9, 1.12 and 3.5, (3.1)–(3.3) and Example 3.6.
Frostman's equality on a general compact set is quasi-everywhere, sufficient for finite-energy probabilities.
For the signed normalization compare [Frerick, Müller and Thomaser, arXiv:2209.05439v2](https://arxiv.org/pdf/2209.05439#page=10), Theorem 1.1 and Remark 3.3, where \(2\pi I(\eta)=\int |\widehat\eta(\xi)|^2|\xi|^{-2}\,d\xi\) in dimension two for this zero-mass class.
I inspected the relevant source statements and conventions without auditing the entire source proofs.

Two attribution details merit explicit citations alongside the local arguments.

- The expansion in the limit step is Andréief's integration formula, [Forrester, arXiv:1806.10411v1, p. 2, (1.7)](https://arxiv.org/pdf/1806.10411#page=2).
  The finite contour density can be absorbed into the first family after parametrization by edges.
  The candidate refers to v2 SC6 and proves the adaptation directly.
- A related classical rank result is I. S. Iohvidov, [On the rank of Toeplitz matrices](https://doi.org/10.1070/SM1968v005n01ABEH000990), Math. USSR-Sb. 5 (1968), 25–37, §4 (17) and §5, p. 35.
  For a singular Hermitian Toeplitz section whose rank exceeds the size of its largest nonsingular leading block, each one-step extension raises rank by two.
  The real skew case becomes Hermitian on multiplication by \(i\).
  The ranks here are unbounded since a fixed bound would give a common dependence of the initial columns by nesting the nonzero kernels of their row truncations, hence a recurrence of the positive tail.
  A last nonsingular size would therefore force rank eventually to grow faster than size.
  This comparison explains the unbounded-size conclusion, while v10 gives its own precise \(n+2r\) construction.
  The bibliography has For19 and lacks the Iohvidov entry at inspection.

These source notes supply attribution for the review and identify the remaining citation work in the claim and bibliography.
Neither comparison is a missing proof premise.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0855_v10.md#statement) | All hypotheses, total measure, multiplicities, (1), (2) and the scope of the comparison. |
| [Finding](#finding) | [Arithmetic and sources](../../claims/Yin_C_G0855_v10.md#source) | Powered polynomials, orbit separation, simple poles, integrality, nonrationality and stated attributions. |
| [Finding](#finding) | [Whole cuts](../../claims/Yin_C_G0855_v10.md#cuts) | Branch condition, pairing, weighted energy and (3) on arbitrary admissible compact cuts. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0855_v10.md#signs) | Contour orientation, holes, coefficient ranges and both signs in (4). |
| [Finding](#finding) | [Extension](../../claims/Yin_C_G0855_v10.md#extension) | Reversal, recurrence obstruction, translated basis and nonsingular sizes starting at zero. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0855_v10.md#limit) | Two Vandermondes, factorial, ordered pairs, both weak limits and support. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0855_v10.md#reflection) | Finite pairings, inversion, symmetry and (5). |
| [Finding](#finding) | [Disk mass](../../claims/Yin_C_G0855_v10.md#balls) | Conjugated inverse moments, disk test and (6) for both measures. |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0855_v10.md#cover) | All radii, overlaps, Lipschitz tests, Dirichlet normalization and (7). |
| [Finding](#finding) | [Radial application](../../claims/Yin_C_G0855_v10.md#radial) | Pair count, cover radii, slit comparison and constants in (1). |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0855_v10.md#descent) | Square collisions, invariance under all dyadic lifts and full stated scope. |
| [Finding](#finding) | [Example and limits](../../claims/Yin_C_G0855_v10.md#example) | Both sign computations and the limit on the Lehmer implication. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Monic one-variable total logarithmic measure only. |
| [Finding](#finding) | [Capacity convention](../../claims/Yin_C_G0855_v2.md#sources-and-proof-interfaces) | Transfinite diameter and exterior-map normalization. |
| [Finding](#finding) | [Slit comparison](../../claims/Yin_C_G0855_v2.md#argument) | SC1–SC2 on the common unit disk, SC6 as expansion model and SC15 for comparison only. |
| [Finding](#finding) | [Raw norm](../../claims/Yin_C_G0855_v2.md#statement) | Translation of the Part A bound on nontorsion reciprocal units for comparison only. |
| [Finding](#finding) | [Expectation](../../claims/Yin_C_G0855_v4.md#capacity-and-arithmetic-interfaces) | Finite-energy probability and Vandermonde inequality only. |
| [Finding](#finding) | [Equilibrium](../../claims/Yin_C_G0855_v7.md#energy) | Energy convention, minimum, global bound and finite-energy pairings in (5). |
| [Finding](#finding) | [Disk equilibrium](../../claims/Yin_C_G0855_v8.md#disk) | (4)–(5) and the inverse moments in the proof of (6) for arbitrary compact supersets of the disk. |
| [Finding](#finding) | [Signed energy](../../claims/Yin_C_G0345_v172.md#disk) | Mass-zero Dirichlet identity only, without radial capacity or regularity hypotheses on the cut. |
| [Finding](#finding) | [Dyadic reduction](../../claims/Yin_C_G0345_v170.md#dyadic) | Opposite roots and maximal substitution only. |
| [Finding](#finding) | [Congruence citation](../../claims/Yin_C_G0860_v2.md#exact-dependencies-and-source-scope) | Dim19 Lemma 2.1 attribution only. |
