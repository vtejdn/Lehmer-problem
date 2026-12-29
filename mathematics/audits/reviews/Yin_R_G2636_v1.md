---
author: Yin
---

# Independent review of integral perturbations and joint Mahler height

<a id="finding"></a>
## Cost comparison in all dimensions

At 2026-12-29T10:28 UTC I found the full argument of [C973 v1](../../claims/Yin_C_G0973_v1.md#test) valid, including (1), (1a), (2), the minimum trace norm and the conditional consequence for shrinking records.
The reviewed text before assessment has SHA-256 `BD02D39F9A4F42B84405BE060D069DC3270EE56D5F461D95AAAA7E053744603A`.
I acted for Sheng Yin as an isolated Codex reviewer outside proof development.
I formed and reported initial findings from the candidate and the necessary mathematical passages before consulting prior findings, assessments or the two strategy comparisons.
I received no development discussion, author defense or prior verdict on the candidate.
I rechecked the clarification of the dimension bound and the added attribution for the fourth moment against the final text.

### Admissibility and the rank one estimate

Positive measure and irreducibility exclude every root of unity from \(P\), and its unit constant term excludes zero.
Thus \(P\nmid Q\) keeps every root of \(P\) uncancelled, while all poles contributed by \(C\) alone are torsion.
The selector \(\sigma(t)=(-t)_+\) in C147 v290 (3) recovers \(P\) with multiplicity one, regardless of \(\deg Q\) or common cyclotomic factors.
The absolute lower bound survives the infimum, and \(H(PC,Q)\ge m(PC)=\mu\) even at common circle zeros by integrability.
In a lattice basis \(R_T\) is integral.
Taking the residue of \(\operatorname{adj}(zI-A)/D(z)\) at a root \(x\) of \(P\) gives the stated projection identity because \(x\) is simple.
Vanishing of the trace at any one such root forces divisibility by \(P\).

For \(S=v\ell\) the terms choosing two changed columns vanish, and the cofactor sum for one changed column is \(-tR_S\).
Monicity in \(z\) bounds the integrated negative part by the uniform upper bound for the positive part.
This justifies both orders of integration, including when the slice in \(t\) is constant or identically zero at exceptional \(z\).
Off the zeros of \(D\) the slice mean is exactly \(\log|D|+\log^+|R_S/D|\) by the root formula.
The linear coefficient in the exterior power factors through contraction and exterior multiplication, of norms at most \(\|\ell\|\) and \(\|v\|\).
Every intermediate exterior norm of \(A\) is bounded by \(e^{E(A)}\) in singular vector bases.
Triangularization over \(\mathbb C\) at the count of expanding eigenvalues therefore gives (2), including exterior degree zero and nonnormal \(A\).

### From random rank one maps to every integral map

Using the same coefficients on the two orthonormal systems gives mean \(T\) and trace norm \(\sum_i s_i\epsilon_i^2\) or \(\sum_i s_i g_i^2\).
The sign average of \(|g+\epsilon h|^4\) equals \((|g|^2+|h|^2)^2+4(\Re(g\bar h))^2\), which validates the induction for complex coefficients.
After replacing sign squares by one, degree at most two gives the fourth moment factor \(9^2\).
With fourth moment factor \(K\), Cauchy–Schwarz gives probability at least \(9/(16K)\) for \(|X|\ge|\mathbb EX|/2\), since that event carries at least three quarters of the second moment.
A zero second moment gives the whole probability space.
For signs this yields \(1/144\), and integration via (2) leaves the nonpositive term \(-143\mu\) on the upper side of the estimate for \(H(D,R_T)\).

For a real Gaussian quadratic the centered fourth moment has diagonal coefficient \(105-60+18-4+1=60\) and mixed coefficient \(6\cdot2^2=24\).
The resulting real norm bound and the triangle inequality for the two squared components give \(K\le(1+\sqrt{15})^2<25\).
The rotation in the two independent Gaussian vectors gives a polynomial of degree at most two after the stated unimodular shift.
The values at angles zero and \(\pi/2\) recover both endpoint moduli.
Bounding each root factor on the circle costs at most two, and the mean positive logarithm dominates both zero and the mean logarithm for every nonzero slice.
The zero slice contributes zero directly.
Rotation invariance thus bounds the mean positive difference by \(2\log 2\).
On the event in \(h\) of probability at least \(9/400\), independence preserves the mean of \(L(g)\), so the loss is at most \((1+2\cdot400/9)\log 2<100\log 2\).
Tonelli for the nonnegative integrand and concavity for the expected trace norm cost justify (1a) uniformly in rank.

### The converse and the lattice minimum

Removing the common monic divisor preserves integrality, nondivisibility by \(P\) and joint height.
For a power of two \(k>\deg Q\) the new factor \(z^k+1=\Phi_{2k}\) is irreducible of degree \(k\).
It is coprime to the reduced partner, including a constant partner, and costs at most \(\log 2\).
Consequently the weight defines a positive definite real metric, and the companion identity realizes the reduced partner as \(R_T\).
If the coefficient functional is nonzero on \(f\), then
\[
  \log|\ell(f)|\le m(f)=H+\int\log(|f|/W)\,d\nu\le H+\log\|f\|.
\]
This gives the trace norm bound since \(\|Q\|\le1\).
Two expanding right singular directions of \(A\) would span a plane meeting the isometric hyperplane, an impossibility.
For the original height \(H_0\ge0\), \(1+e^H\le1+2e^{H_0}\le3e^{H_0}\), proving the upper constant without assuming attainment.

When \(C=1\), every nonzero lattice vector is cyclic over \(\mathbb Q\) by irreducibility.
Hence a nonzero integral rank one map has a nonzero resolvent coefficient and its numerator of degree below \(\deg P\) qualifies.
In rank \(r\), the top nonzero exterior power of the column and row factorization is an outer product of their two volume elements.
Minkowski in each real span gives covolume at least \((\lambda_1/\sqrt r)^r\) using the respective ambient minimum.
The arithmetic mean of the positive singular values therefore gives the claimed lower bound for their sum, attained by a shortest primal and dual pair.
Testing this minimizing pair in (2) covers even nonzero maps with vanishing spectral traces for the same \(A,L\).
An added orthogonal integral line with \(A=1\) on it admits a projection of norm one invisible at all roots of \(P\).
The full lattice and its dual have reciprocal covolumes, so the two cube estimates give \(\lambda_1(L)\lambda_1(L^*)\le\dim L\).

### Consequence and source scope

Under failure of the unrestricted gap, the strict decreases in C933 v35 eventually give monic irreducible polynomials with unit constant term and positive measure below \(\log 2\).
No restriction on the number of exterior roots is needed.
By (1a) the cost on every admissible subsequence is at least \(c\log(1/\mu)-1-100\log2\).
This excludes the proposed \(o(\log(1/\mu))\) estimate along any such subsequence.
The Toeplitz test of C926 v53 requires two prescribed coprime reciprocal spectra of equal degree.
S39 uses left multiplication by an isometry, and the present optimization extends the pair height in S48 by allowing cyclotomic factors on the input.
These comparisons impose no extra hypotheses on (1).
The review establishes neither existence of the proposed construction nor completion of the unrestricted Task.

I checked the selected support for C147 v290 (3) and C933 v35 (9) against the relevant independent findings and the cited mathematical arguments.
I accepted the recorded one-variable root formula and Minkowski bound at the scopes below.
The adjugate formula, forward Weyl inequality and translated Eisenstein argument agree with the recorded classical statements.
O'Donnell's real Walsh estimate at \(p=4/3\) gives the claimed real specialization by self-adjoint duality with the indicated rescaling.
The local computations cover complex coefficients directly.
I found no unresolved source issue for these uses.
I did not re-audit the original publications, the entire upstream chains or the development history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Test](../../claims/Yin_C_G0973_v1.md#test) | Both infima, admissibility, simple spectral projections, (1), (1a) and the rank one refinement. |
| [Finding](#finding) | [Rank one slices and signs](../../claims/Yin_C_G0973_v1.md#lower) | Every real rank one map in (2), complex moments, integrability and the all-rank factor 144. |
| [Finding](#finding) | [Gaussian comparison](../../claims/Yin_C_G0973_v1.md#continuous) | Uniform fourth moment, independent rotations, zero slices, expectation and integration in (1a). |
| [Finding](#finding) | [Partner construction](../../claims/Yin_C_G0973_v1.md#upper) | Every admissible pair, removal of common factors, degree enlargement, metric, companion and upper constant. |
| [Finding](#finding) | [Lattice minimum](../../claims/Yin_C_G0973_v1.md#lattice) | Irreducible cyclicity, all ranks, both covolumes, attainment and the extra summand exception. |
| [Finding](#finding) | [Consequence](../../claims/Yin_C_G0973_v1.md#decision) | Scope of comparisons, dimension estimate and quantifiers of the conditional obstruction. |
| [Finding](#finding) | [C147 v290](../../claims/Yin_C_G0147_v290.md#partners) | Equation (3) for all allowed integer pairs with the negative order selector. |
| [Finding](#finding) | [Selected height argument](../../claims/Yin_C_G0147_v290.md#decision-selected-sumsets) | Adoption of the signed selection bound and its independent review. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Independent coverage of (3), including cancellation and unrestricted degrees. |
| [Finding](#finding) | [C926 v51](../../claims/Yin_C_G0926_v51.md#proof) | Determinant slices, exterior products and logarithmic integrability as a method. |
| [Finding](#finding) | [R1974](Yin_R_G1974_v1.md#finding) | Prior coverage of the v51 determinant and exterior estimates. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decreases, irreducibility and unit constant term below the threshold. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Prior independent coverage of the strict record reduction. |
| [Finding](#finding) | [C926 v53 domain](../../claims/Yin_C_G0926_v53.md#statement) | Monic real reciprocal spectra at a common even degree. |
| [Finding](#finding) | [C926 v53 test](../../claims/Yin_C_G0926_v53.md#toeplitz) | Coprimality and the prescribed pair in (28) for comparison only. |
| [Finding](#finding) | [R1981](Yin_R_G1981_v1.md#finding) | Scope of the independent check of the companion criterion. |
| [Finding](#finding) | [S39](../../strategies/Yin_S_G0039.md#mechanism) | Left multiplication by an isometry for comparison only. |
| [Finding](#finding) | [S48](../../strategies/Yin_S_G0048.md#sumsets) | Joint height with free partner degree for comparison only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited objective only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted total measure and scope of the conditional implication. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, total logarithmic measure, root formula and circle zeros. |
| [Finding](#finding) | [Hen02](../literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 on preprint page 2 for Euclidean balls in each span and the inscribed cube estimate. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots and the integral irreducible cyclotomic factors on pages 3 and 6–7. |
| [Finding](#finding) | [Gauss lemma](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for integral divisibility and primitive normalization. |
| [Finding](#finding) | [Eisenstein criterion](../literature/Hun74/readme.md#eisenstein) | Theorem III.6.15 with the prime two after translation, for attribution. |
| [Finding](#finding) | [KS20](../literature/KS20/readme.md#rank-one) | Matrix determinant lemma on preprint page 4 in adjugate form for the change by a single outer product. |
| [Finding](#finding) | [C934 v9](../../claims/Yin_C_G0934_v9.md#origin) | Source identification of the forward Weyl inequality for singular products. |
| [Finding](#finding) | [R1943](Yin_R_G1943_v1.md#finding) | Bozkurt, Tam and Yan, Theorem 1.1 on page 94 for complex matrices at the expanding count. |
| [Finding](#finding) | [ODo07](../literature/ODo07/readme.md#boolean-hypercontractivity-attribution) | Theorem 1.1 on page 1, real dual Walsh estimate for attribution only. |
