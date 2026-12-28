---
author: Yin
---

# Independent review of separation by singular values and polar spectra

<a id="finding"></a>
## Finding on the whole argument

At 2026-12-28T04:51 UTC I checked the complete [claim](../../claims/Yin_C_G0950_v1.md#origin) at SHA-256 `BB50BB2A0C28EF01548348853680225C2005B21CF01136DC50519D5CE6016403`, before its assessment.
As an isolated reviewer for Sheng Yin, I took no part in developing the argument and formed and reported the initial findings from the fixed text and its mathematical inputs before inspecting dependency decisions or source records.
No development dialogue, draft, strategy or earlier assessment of this proof was supplied.
The argument establishes (1)–(6), including the singular case of (4) and (5).
This is an intermediate result excluding a perturbation construction.
It leaves open the possibility of small expansion with polar spectrum far from every signed cyclotomic comparison.

### Polar factors and determinant comparison

In the triangular example the proposed unitary gives \(U^*A=5^{-1/2}\begin{pmatrix}2&1\\1&3\end{pmatrix}>0\).
Thus its nonreal eigenvalues genuinely differ from the two original directions.
The signed matching model in C942 controls the expansion of a summand, whereas the hypothesis here concerns the entire matrix.

Multiplying \((I-zU)(I+HT)(I+S)/2\) in order gives \(I-zUS\).
At admissible circle points a unitary eigenbasis of \(U\) diagonalizes \(H\) with imaginary diagonal entries.
Thus \(X\) is skew-Hermitian even when some entries of \(|T|\) vanish.
Cyclic permutation of determinant factors requires no inverse of \(|T|\).
The mixed columns of \((I+X)^{-1}(I+XJ)\) have norm one, and \(|\det(I+X)|\ge1\) follows eigenvalue by eigenvalue.
The ratio \(c_S/c_R\) is the product of \(\max(1,s_i)\).
Only the simultaneous bound for \(F_U\) uses \(c_S\ge1\).
The scalar examples at \(1/2\) and zero both violate it in the integrated maximum, since the competing moduli have log mean zero and differ on an open arc.

I used Hay59, Part I, §1.2, printed pp. 1–4, centered formula (1.2), at the scope of the recorded inspection.
Each determinant has constant term one and each boundary zero contributes an integrable logarithm.
This gives the zero log means for contractions, and the pointwise maximum identity gives the upper bound \(2E(A)-\mu_A\) on the integral of the absolute log difference.
For (2), both integral polynomials have constant term one, and reversal up to sign preserves measure, so the positive measure excludes the exceptional equality in C345.
Its separated blocks force a nonreciprocal factor in the monic case and its specialization has just one parameter tending to infinity.
The nonzero constant term excludes a zero root and the nonreciprocal factor excludes the root one.
I checked the recorded statements of Smy71 and Luc22 at these uses without reauditing the original proofs.

### First unequal coefficient and both trace comparisons

Equal size and invertibility give equal degrees for C917 v5.
Its analytic logarithm contributes twice the positive Fourier coefficient of the boundary log modulus, including for circle roots.
In particular the replacement by the unitary determinants gives \(\operatorname{tr} T_r(U)-\operatorname{tr} T_r(V)\), with \(1/r\) already included in \(T_r\).
The two log errors in (1) sum to at most \(2E-M\) before multiplication by \(2e^M\).
The identity \(T_r'(w)=w^{r-1}K_r(1/w)\) on the circle transfers the Fejér bound to the whole disk.

Exactly \(2j\) of the \(2r\) signs change under a shift by \(j\) for \(0\le j\le r\).
Their correlation is therefore \(1-2j/r\), including both endpoints and \(r=1\).
Parseval makes the squared Fourier coefficients probability weights.
After rotating the first factor, averaging the product over the \(r\)-th roots selects the coefficient at \(r\) as the linear coefficient in \(z^r\).
The normalized function has constant \(e^{-M}\), so Schwarz–Pick gives the unnormalized bound \(e^M(1-e^{-2M})\).
At \(M=0\) the maximum principle makes the function constant.
C917 v15 gives the same one-input lower bound with \(|c|\) replaced by one and the earlier two-input bound \(1-6M\).
For normal matrices \(E=M\) gives the asserted \(1-5M\).

The first \(r\) powers of the displayed unitary extension compress correctly because before each of those steps the last coordinate is zero.
The dilation thus applies to \(T_r'\), of degree at most \(r-1\).
Cyclicity gives the trace derivative even without commutativity, and the singular vector expansion bounds its modulus by the operator norm of the derivative times the trace norm of the increment.
Both this segment estimate and the scalar chord estimate apply to contractions.
Dividing by \(e^M\) leaves the inner loss \(1-e^{-2M}\), giving (3) and its linear consequence.
Unitary blocks preserve both sums and require a fresh first unequal coefficient after adjoining them.

### Folding, powers and the perturbation bound

The single determinant bound survives \(s_i=0\), with the folded matrix independent of the polar extension.
At any boundary zero of the denominator the circle inequality forces at least equal vanishing order in the numerator.
The resulting quotients are analytic near the closed disk and have constant term one.
Even if the degrees drop, the full matrix size fixes the reversal length, so distinct characteristic polynomials still give a first unequal index.
The logarithmic derivative starts with \(rcz^r\) after multiplication by \(z\).
The two derivative terms give the same weights \(1-2j/r\), and the rest gives the trace difference on the folded matrices.
This uses no equal-degree assertion from C917 v5 in the singular case.
The coefficient estimate applies with \(E\) in place of \(M\), including zero.
Triangularization counts all eigenvalues for the spectral bound.
The two trace norm costs of folding sum to at most \(2\sinh E\) by superadditivity.
On \([0,1/5]\) the second derivative \(2e^{-E}+4e^{-2E}-e^E\) is positive, which validates the tangent bound in (4).
Above that interval nonnegativity suffices.

The full power polynomials are integral by symmetry and retain repeated and zero roots.
Their distinct positive measures guarantee a nonzero difference.
The coefficient contraction in C911 gives divisibility by \(p^{1+v_p(a)}\) without any unit or degree-preservation hypothesis.
Wedging complex orthonormal singular bases gives the same norm formula as for the real maps of C926, including degree zero.
Submultiplicativity and unitary invariance give the upper bound \(L\) on the sum of expansions.
The lower bound decreases in that sum, and after division by \(p^{1+v_p(a)}\ge2\) the error tends uniformly to zero with \(L\).
The angular comparison in C917 v6 uses a unit constant coefficient and concerns traces of directions.

For \(\delta<1\) invertibility follows from operator norm control.
The right singular subspace restriction gives \(E(A)\le\delta\), hence \(\mu_A\le\delta\), as required for the proposed construction.
The determinant bound gives \(\sum_{s_i<1}(1-s_i)\le E(A)\), hence the preliminary \(1/8\) estimate.
For the stronger estimate each signed rank-one update moves ordered Hermitian eigenvalues monotonically and costs exactly its trace norm in total absolute movement.
The block embedding doubles both sums, including any zeros.
If the determinant modulus exceeds one, integrality makes it at least two.
Otherwise the deficient singular values have product \(e^{-E(A)}\).
At \(E(A)\ge1/6\) the two contributions give \(1/6+1/7\) or more.
Below that threshold, combining \(\delta\ge13E(A)/7\) with \(\delta\ge1-5E(A)\) gives \(\delta\ge13/48\), stronger than (6).
Positive measure prevents equality of the corrected characteristic polynomials for every signed cyclotomic comparison, so (3) applies uniformly.
The trace norm is at most rank times operator norm, as needed for the rank-dependent exclusion.

### Source scope

Two standard estimates are proved locally in the reviewed text.
I checked the following attributions directly in the indicated arXiv editions.
[Levy and Shalit, LS14, arXiv:1012.4514v2](https://arxiv.org/pdf/1012.4514v2), §1, p. 1, (1) states von Neumann's inequality for polynomial evaluation on a contraction.
Page 2, Definition 1.2, Theorem 1.3 and the paragraph after Remark 1.4 give the finite dilation and compression argument.
The local proof needs only the first \(r\) powers and makes no minimality claim.
[Audenaert, Aud14, arXiv:1410.4941v1](https://arxiv.org/pdf/1410.4941v1), p. 1, Theorem 1, (1) gives the trace norm case of Mirsky's inequality with \(f(t)=t\), \(m=n\), \(i_k=k\), \(X=A\) and \(Y=V\).
I verified these statements and their specializations without auditing the full papers.

The review covers the cited comparisons and direct mathematical interfaces.
It does not establish priority, independently authenticate the draft history, recheck unrelated parts of the cited claims or assess completion of the general problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Perturbation question](../../claims/Yin_C_G0950_v1.md#origin) | Construction, implication for measure, comparison with lattice summands and triangular example. |
| [Finding](#finding) | [Polar factor](../../claims/Yin_C_G0950_v1.md#polar) | All hypotheses and proofs of (1) and (2), including the determinant exceptions. |
| [Finding](#finding) | [Polar spectra](../../claims/Yin_C_G0950_v1.md#distance) | Statement and proof of (3), both costs, unitary blocks and normal comparisons. |
| [Finding](#finding) | [Folding](../../claims/Yin_C_G0950_v1.md#folding) | All three estimates in (4), singular inputs, quotient regularity and constants. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0950_v1.md#powers) | Statement, proof and uniform asymptotic form of (5). |
| [Finding](#finding) | [Perturbation bound](../../claims/Yin_C_G0950_v1.md#construction) | Both bounds, proof of (6), signed comparisons, rank consequence and limits. |
| [Finding](#finding) | [C942](../../claims/Yin_C_G0942_v1.md#statement) | Comparison with expansion of the second summand of the finite model. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula and circle zeros in the electronic edition. |
| [Finding](#finding) | [C345 v615](../../claims/Yin_C_G0345_v615.md#linear) | Integral logarithmic maximum, excluded reversal, separated blocks and specialization. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Nonreciprocal monic factor in the separated blocks. |
| [Finding](#finding) | [Luc22](../literature/Luc22/Yin_U002.md#luc22-abelian-matrix-approximation) | Remark 8.1 and (8.2) with two variables only. |
| [Finding](#finding) | [C917 v5](../../claims/Yin_C_G0917_v5.md#coefficient) | Inner normalization, signs, boundary Fourier identity and Fejér estimates. |
| [Finding](#finding) | [C917 v15](../../claims/Yin_C_G0917_v15.md#comparison) | Rotation averaging and comparison with one positive-measure unit input. |
| [Finding](#finding) | [C917 v15](../../claims/Yin_C_G0917_v15.md#powers) | Earlier two-input bound for signed cyclotomic corrections. |
| [Finding](#finding) | [C917 v6](../../claims/Yin_C_G0917_v6.md#angular-band) | Scope of the earlier powered angular trace comparison. |
| [Finding](#finding) | [C911](../../claims/Yin_C_G0911_v1.md#digits) | Full power congruence (3) for arbitrary monic integral polynomials. |
| [Finding](#finding) | [C926](../../claims/Yin_C_G0926_v1.md#statement) | Singular basis formula for the maximum exterior norm and its complex analogue. |
