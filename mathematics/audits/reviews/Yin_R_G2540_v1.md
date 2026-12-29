---
author: Yin
---

# Independent review of the order bound for nontorsion zeros

<a id="finding"></a>
## Finding on C963 v5

At 2026-12-29T01:08 UTC I found the full argument of [C963 v5](../../claims/Yin_C_G0963_v5.md#statement) valid, including the two simultaneous projection bounds, the face argument with parallel frequencies and the absolute constants in (1).
I was an isolated reviewing agent for Sheng Yin and took no part in developing the proof.
I formed and reported my first findings from the unassessed claim and the relevant mathematical passages of v1 and v4 before consulting prior assessments, reviews or strategy references.
I then checked the applicable source evidence and the scope of the earlier reviews.
I used no development discussions, drafts or author defenses.

The initial text had SHA-256 FBE9C93517BB46ED6C713EEB52A310147BCF480128152AAE33A9DFB045257E04.
Its reference to Corollary 2 alone in (5) was too narrow for the factor involving the iterated logarithm.
The same cited source unit already included the required Theorem.
I verified the corrected text with SHA-256 7A4AB4CBF127A587C89142F82C327C1384CD1850671927EB83171D5ECBE60110 and checked that only the identification of the two bounds and their degree ranges changed.
The mathematical checks below apply to both texts and the corrected citation resolves the source issue.

### Projection with a singular matrix

The empty collection gives both inequalities immediately.
For a selected point, divisibility of \(\Delta Q\) by \(Q\) would force a single weight even if \(\Delta Q=0\).
Vanishing at the point would then force identically zero specialization.
If \(Q\) occurs \(e\le b\) times, differentiating each copy once gives the only surviving term of \(\Theta^e f\) modulo \(Q\), with nonzero coefficient \(e!\).
The independent powers of \(T\) keep that term from cancellation in \(G\).
This argument also handles \(X-x\) when the fiber of \(f\) vanishes identically.
The primitive factorization over \(\mathbb C[X]\) persists over the transcendental extension by clearing denominators and comparing degrees in \(T\).
Thus the primitive gcd \(H\), formed from common factors of positive \(Y\)-degree and possibly equal to one, never vanishes at a selected point.

Over \(K(X)\), coprimality after division by \(H\) gives the stated syzygies with multiplier of degree below \(h\) because \(f\) has full \(Y\)-degree \(m\).
The image has dimension \(q=2m-h\) and exhausts the multiples of \(H\) in the target.
Its saturation therefore contains \(HY^j\) for \(0\le j<q\).
Clearing denominators identifies the quotient by the original image with the torsion of the cokernel.
Euclidean diagonalization over \(K[X]\) gives the characteristic polynomial of multiplication by \(X\) on this torsion as the product of the monic associates of the nonzero diagonal entries.
Multilinearity under invertible row and column operations gives divisibility of every minor of size \(q\) by this polynomial.

The operator on specialization loses at most one copy per differentiation, also for negative \(a\), since \(t\) is invertible at every selected root.
Evaluation thus kills \(I\) in \(R\).
Reduction modulo \(X-x\) leaves simple evaluations because \(x\ne0\).
Coprimality separates their \(Y\)-values, and one nonzero specialized polynomial of degree at most \(m\) bounds their number.
The nonzero values of \(H\) make interpolation with \(HY^j\), \(0\le j<m\le q\), surjective on each fiber.
Any residual quotient would have an eigenvalue \(x\) of \(X\) since the characteristic polynomial on \(R\) splits over \(K\), contradicting this fiberwise surjectivity.
The filtration by powers of \(t-\beta\) contributes \(k_P-b\) copies of \(\beta^g\) for each root, including coincident powers.
This proves (3) by multiplicativity of characteristic polynomials in an exact sequence.

The divisor is monic and rational by conjugacy, so division commutes with extraction of coefficients in \(T\).
Some coefficient in \(T\) of a minor of size \(q\) is a nonzero polynomial in \(\mathbb Z[X]\).
Its degree is at most \(ql\) and its length is at most \(q![b(1+D)^b\ell(f)]^q\), since shifted weights lie in \([0,D]\).
If \(d'=[\mathbb Q(\beta^g):\mathbb Q]\), each conjugate of \(\beta^g\) occurs \(\deg P/d'\) times for this \(P\).
The primitive normalization therefore contributes \(\deg P\cdot h_{\rm abs}(\beta^g)=g\,m(P)\), including the finite places.
Primitive products, integral divisibility and the circle bound by log length give (2) using \(q\le2m\).

### Lift and multiplicity

The first nonconstant coefficient at zero survives since \(n_1\) is unique.
Subset sums of the exponents bound the two coordinate widths and weight range, and each summand contributes length at most \(2^s|c_i|\).
The Laurent shift preserves these widths and every relevant multiplicity.
All denominators are units at the selected points.

A collinear irreducible factor becomes a coordinate line in monomial coordinates.
Its constant must be a nontorsion power of the selected root, since exponent zero would annihilate the entire specialization.
Two nonconstant denominators there with a common root would force that constant raised to the determinant of their vectors to be a sign.
Thus poles from different directions cannot coincide.
Within a direction the original positive frequencies orient all multiples consistently, and the least positive exponent gives a nonconstant rational sum regular at zero and infinity.
It has a nonzero finite pole attained on the line.
Rank two supplies such a direction, contradicting identically zero restriction.
In particular a relevant factor forces positive \(Y\)-degree.

For an inward normal, \(Z\partial_Z\mathcal J\) has order at least \(e-1\) along the factor.
Inverting negatively oriented monomials changes just the corresponding signs of the weights.
After omission of the zero derivatives, each squared denominator has constant coefficient one in \(Z\).
The least coefficient at \(Z^p\) has distinct exponents because opposite vectors are excluded.
It is divisible by the \((e-1)\)-st power of the edge coefficient, which has a nonzero root.
The Euler derivatives at that root give an invertible Vandermonde matrix on the distinct exponents up to nonzero column scalings.
Hence \(e\le |I(b')|\).
The two independent absolute scalar products leave at most two opposite pairs of vectors, so the two index sets intersect in at most two places.
This proves \(e\le r\) and gives (4) for all selected factors together.

### Uniformity and source scope

Removing the frequency gcd preserves orders on the nonzero nontorsion locus by the nonvanishing derivative of the power map.
The half-open cubes give strict errors even for \(L=1\).
After dividing by \(d_0\), the congruence for \(a\) makes all coordinates integral.
If all residuals vanished, \(g>1\) would divide every reduced frequency.
Together with \(w_s=(d_0,0)\) this gives rank two and \(1\le V\le sg/L\).

I checked the height convention and both bounds in [Voutier's author edition](https://arxiv.org/pdf/1211.3110#page=3), arXiv:1211.3110v1, pp. 1, 3 and 4.
They apply to nonzero nontorsion algebraic numbers of degree \(d\ge2\) without an integrality hypothesis.
For \(y=\log d\ge3\), the Theorem gives \(m(P)^{-1}<4(y/\log y)^3\).
Since \(y\le x\) and \(y/\log y\) increases there, this implies (5).
Corollary 2 bounds the inverse measure absolutely for the remaining \(d\ge2\), and the primitive linear case gives \(m(P)\ge\log 2\).

For \(k>r\), using \(V/g\le s/L\) in (4) gives \(L\ll s(A+sx)x^3\) since \(r\le s\), \(k-r\ge1\) and \(V\le sN\).
Taking logarithms of \(N\le1+(L+1)^{s-1}\) gives the displayed inequality for \(x/s\), whose last logarithm is sublinear with an absolute constant.
When \(k>r+\log(2B)\), the resulting \(x\ll s\log(2s)\) gives \(x/\log(2+x)\ll s\) by monotonicity.
I checked the v4 cost estimate directly from v1, including the half moment \(\sqrt2\) obtained by \(y=u-1/u\), integral clearing and the coefficient bound \(3B\) from \(2W_{2n}-W_n\).
Combining it with (5) proves the first inequality, with the complementary range immediate.
For the sequence assertion, bounded \(s\) on a subsequence contradicts the first inequality and \(\log B=o(k)\).
Even at \(k-r=1\), the bound \(k/(k-r)\le1+r\) gives \(A=o(s)\) along the indicated subsequence, so the reduced frequency conclusion holds eventually.

I accept the recorded Hungerford content lemma and Smyth normalization at their cited scopes and the two Voutier inequalities at statement scope.
I found no remaining source issue for these uses.
I did not re-audit the original external proofs, the development history or unrelated results of v1 and v4.
This review establishes neither the existence of the proposed sequence nor completion of Lehmer's problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0963_v5.md#origin) | Comparison to the progression estimate and the scope of the lift with parallel frequencies. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0963_v5.md#statement) | All finite supports of size at least two, signs, nonzero integer weights and nonzero nontorsion zeros, both inequalities and the sequence consequences. |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0963_v5.md#projection) | Every indicated subcollection, coprime exponents with positive first coordinate, multiplicity hypothesis, operator and gcd. |
| [Finding](#finding) | [Minor](../../claims/Yin_C_G0963_v5.md#minor) | Saturation, interpolation, repeated powered roots, divisibility, length and height in (2) and (3). |
| [Finding](#finding) | [Faces](../../claims/Yin_C_G0963_v5.md#faces) | Every rank-two lift, parallel groups, collinear exclusion, normal derivatives and (4). |
| [Finding](#finding) | [Approximation](../../claims/Yin_C_G0963_v5.md#approximation) | Both inspected texts, the citation correction, all degree ranges in (5), absolute estimates and the split at small excess. |
| [Finding](#finding) | [Progression](../../claims/Yin_C_G0963_v4.md#progression) | Reduced orders, degree comparison, diagonalization and interpolation in the earlier full-rank case. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0963_v4.md#cost) | Both signed expansions and total logarithmic measure per copy after reduction. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0963_v1.md#criterion) | Integral clearing, half moment and sufficient direction for failure of a gap. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the coefficient domains used for primitive products and divisibility. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive integral normalization, local heights, circle formula and positivity for nontorsion factors. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Theorem for large degrees and Corollary 2 for bounded degrees at least two. |
| [Finding](#finding) | [R2533](Yin_R_G2533_v1.md#finding) | Earlier independent coverage of the v1 criterion only. |
| [Finding](#finding) | [R2538](Yin_R_G2538_v1.md#finding) | Earlier independent coverage of the v4 progression and cost passages only. |
| [Finding](#finding) | [Construction question](../../strategies/Yin_S_G0049.md#poles) | Identification of the multiplicity question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Lehmer question](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and interpretation of the sufficient criterion only. |
