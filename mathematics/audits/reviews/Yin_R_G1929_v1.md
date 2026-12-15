---
author: Yin
---

# Independent review of the Mahler gap for binary Construction A lattices

<a id="finding"></a>
## Whole proof of C917 v220

At 2026-12-15T17:09 UTC I found the full [statement](../../claims/Yin_C_G0917_v220.md#statement) and argument supported, including the conditional distance-eight implications and the zero-measure example.
For every \(n\ge1\), binary linear code \(C\subseteq\mathbb F_2^n\) and real symmetric \(A\) preserving \(L_C\), the reciprocal determinant \(P_A\) is monic integral of degree \(2n\) with constant term one.
For \(d(C\cap C^\perp)\ge11\) its positive total logarithmic measure is at least \(1/100\).
The proposed family at distance eight remains undecided.

I worked for Yin as a separate reviewing agent with no part in developing or repairing the proof and no discussion with its developers.
Before reading the candidate I verified the working file's SHA-256 as `15491A768CB9D08EACEF074F513932E0A3B7A0BD1721F9394A4F78EFF40DF86C`.
This finding covers those bytes before any assessment append.
I read the assignment, rules and Task scope, then the candidate with its own source notes and references.
I formed my first findings from the argument and its mathematical inputs before consulting prior findings, including the review cited in the candidate.
I then compared the dependency reviews and checked the selected original passages below.
There was no `mathematics/erratum.md` at inspection.

### Arithmetic and powers

Scaling the lattice commutes with every linear map.
The generators \(2e_i\) and the lifted code basis give both directions of (2), even for an empty basis.
Changing a lift by \(2x\) changes its image by \(Hx\), whose reduction is in \(C\).
The matrix in a full lattice basis is integral, while symmetry is used in the original orthonormal coordinates.
For \(0\le j\le n\), the term \(z^n(z+z^{-1})^j\) has extreme powers \(n-j,n+j\) with coefficient one.
Thus the monic characteristic polynomial gives both extreme coefficients, reciprocity and all the integral coefficients of \(P_A\).
Descending from degree \(2n\) to \(n\) recovers the characteristic coefficients triangularly.
No partial observation of the original determinant is used to infer integrality.

For symmetric \(X\) satisfying (2) with \(H=2X\), the lift test gives \(\bar H C=0\), so the reduced columns belong to \(C^\perp\) as well as \(C\).
Their even weights count the nonintegral entries exactly.
Each such entry costs at least \(1/4\) in squared norm, and applying (2) to \(X^2\) puts the squared column norms in \(\tfrac12\mathbb Z\).
These facts persist for all integral polynomials in \(A\).

For \(u\ne0\) the recurrence gives \(D_r(u+u^{-1})=u^r+u^{-r}\) and hence the composition law by polynomial identity.
In the orthogonal spectral decomposition each quadratic contributes both reciprocal roots, including the double roots at the endpoints.
Even coincident powers count separately, and \(\log^+|\alpha^r|=r\log^+|\alpha|\) gives (4).
Either sign of an exterior eigenvalue \(x\) contributes exactly \(\operatorname{arcosh}(|x|/2)\).
Bounding each contribution by their sum gives (5), also when the sum vanishes.

### Compression and the constant

Set \(\mu=m(P_A)\) and \(B=D_2(A)=A^2-2I\).
For \(0\le\mu<1/100\) the series bound at \(2\mu<1/50\) gives \(\|B\|^2\le4(2500/2499)^2<401/100\).
The half-integral squared norms are therefore four on \(S\) and at most \(7/2\) on \(J\).
For \(i\in S\), the diagonal of \(B^2\) contributes sixteen to \(\|B^2e_i\|^2\).
The remaining sum is at most \(4\|B\|^2-16<1/25\), less than the \(1/4\) required by a single nonzero half-integral entry squared.
Thus \(B^2e_i=4e_i\).

Every exterior eigenvector of \(B\) is orthogonal to these \(e_i\), since its squared eigenvalue exceeds four.
Hence the entire exterior spectral space \(E\) of \(B\) lies in \(V_J\).
The symmetric compression agrees with \(B\) on \(E\) and leaves \(V_J\cap E^\perp\) invariant.
On that complement orthogonal projection gives \(\|B_Jv\|\le\|Bv\|\le2\|v\|\).
This proves (7) with all multiplicities without assuming \(BV_J\subseteq V_J\).
An empty \(J\) forces \(\mu=0\).

Since \(K\subseteq C\), \(d(K)\ge d(C)\), with infinite distance for the zero code.
If \(d(K)\ge11\), each nonempty \(F_i(A)\) or \(F_i(B)\) has at least twelve positions by parity.
A nonintegral column of \(A\) then forces \(B_{ii}\ge3-2=1\).
If the corresponding column of \(B\) is also nonintegral, an integral diagonal costs at least \(1+12/4=4\) in total, and a fractional diagonal costs at least \(9/4+11/4=5\).
Neither is possible on \(J\).
A fractional \(B_{ij}\) within \(J\) would thus have both \(A\)-columns integral, contradicting their inner product minus \(2\delta_{ij}\), including for \(i=j\).

I matched the polynomial defining \(\lambda_0\) in MS12 (1.1) to C227 and checked the trace expansion there.
For its trace polynomial \(F\), \(F(2)=-1\), \(F'(2)=36\), \(F''(2)=138\) and \(F'''>0\) on \([2,\infty)\).
The displayed upper estimate \(5(101/50)^4+4(101/50)^3-76<41\) bounds \(F'\) on \([2,101/50]\).
At \(t=23/20\) the trace is \(2+9/460\), so \(F\le-1+369/460<0\).
The trace increases for \(t>1\), giving \(\lambda_0>23/20\).
For \(0<\mu<1/100\) an integral \(B_J\) would be nonempty and symmetric with
\[
  1<M(P_{B_J})=e^{2\mu}<e^{1/50}\le50/49<23/20<\lambda_0,
\]
contrary to MS12, Corollary 2.
This proves the distance bound and, without a distance hypothesis, forces a nonintegral entry after deletion in this strict positive range.

### Distance eight

Under the first condition each reduced column has weight eight in \(K\), forcing \(d(K)=8\).
An intersection of size \(s\) is even by orthogonality and either the supports agree or \(16-2s\ge8\), giving precisely the stated alternatives for columns and rows.
Under both conditions the single exterior eigenvalue of \(H\), counted with multiplicity, gives \(0<m(P_{H/2})=\operatorname{arcosh}(|h|/4)<1/k\) by the strict positive higher terms in the series for \(\cosh(1/k)\).
All other factors have measure one, including endpoints.
The admissible intervals shrink with \(k\), so unbounded feasible integers suffice for every \(k\) and would give positive measures tending to zero.
The exact negation says that for some integer \(k_0\ge1\) no triple satisfies both conditions, so every \(k\ge k_0\) is infeasible for this mechanism alone.

The column and kernel conditions give \(\bar H^2=0\), and the column weights give \(B_{ii}=8/4-2=0\).
For \(k\ge100\) the surviving fractional entry is therefore off the diagonal.
For each of its two indices \(\ell\), the full column \(Be_\ell\) has an even number of nonintegral entries between eight and fourteen by (3) and the \(7/2\) bound.
A nonintegral entry of magnitude at least \(3/2\) would already force squared norm at least \(9/4+7/4=4\).
The fractional positions are precisely the residues two modulo four in \(H^2\), with absolute value two there as asserted in (9).
For every integer \(r\ge1\) with \(100r\le k\), \(0<r\mu<r/k\le1/100\) permits the same test on \(D_r(A)\), with its own deletion set for \(D_{2r}(A)\).
No row-weight assumption is transferred to these powers.

In the example, \(Q^2=I_4\), \(Qe_1=u/2\) and \(D=I_4-2e_1e_1^{\mathsf T}\) give \(QDQ=I_4-uu^{\mathsf T}/2\).
The three upper blocks \(Q,DQ,QDQ\) give the required eight positions and two full blocks in each reduced column.
Writing \(v=2e_1\) in dimension four, I obtain
\[
 Au_1=(0,v,v-u),\qquad Au_2=(v,0,-u),\qquad Au_3=(-v,-u,0).
\]
Their pairwise sums reduce to codewords, verifying the lift test.
The three nonzero codewords each have weight eight.
Orthogonal conjugation gives eigenvalues \(2,-1\) with multiplicities four and eight, respectively, and hence the displayed determinant and \(D_2(A)=A\).
Squared column norm two precludes deletion at every doubling.
This verifies failure of eventual integrality under the first condition alone, with zero measure.

### Source scope and limitations

I found the sources adequate for the uses below.
I checked the local originals for BV09, Mas05, Smy08, Bin22 and MS12 against their recorded editions and passages.
The zero-code and empty-determinant conventions are local.
For Nat26 I reused the recorded primary reading of DLMF 18.5.1 in C43 v2 for attribution to \(2T_r(x/2)\).
I accept Bin22's finite orthogonal decomposition and MS12's gap at the stated scope.
MS12 uses the whole reciprocal polynomial, and indecomposability enters only in its further equality classification.
I did not re-audit the graph classification or its computations.
R512 is self-review of C227, while R1088 v9 independently checked the coarse endpoints and R1556 v1 identified the polynomial and trace only.
I checked the needed lower bound directly without importing the other results of those reviews.
This is a mathematical review of the fixed claim only.
It establishes neither alternative of the unrestricted Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0917_v220.md#statement) | All lengths, binary linear codes and symmetric lattice endomorphisms, the full polynomial assertion, the distance bound and its corollary. |
| [Finding](#finding) | [Definitions](../../claims/Yin_C_G0917_v220.md#code-lattice) | Scaling, binary orthogonality, distance including zero code, determinant, empty matrix and total measure. |
| [Finding](#finding) | [Lattice arithmetic](../../claims/Yin_C_G0917_v220.md#proof) | Lattice basis integrality, reciprocal substitution and stability under integer polynomials. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0917_v220.md#congruence) | Both directions of (2), arbitrary lifts, symmetry, even weight and (3). |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0917_v220.md#powers) | Recurrence, composition, all multiplicities, endpoints, logarithmic scaling and operator norm in (4) and (5). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0917_v220.md#compression) | Bounds in (6), the two sets of coordinates, half-integrality of the square and deletion without distance assumptions. |
| [Finding](#finding) | [Exterior multiplicities](../../claims/Yin_C_G0917_v220.md#preservation-of-all-exterior-multiplicities) | Orthogonal splitting of the compression, exact (7) and empty compression. |
| [Finding](#finding) | [Integral compression](../../claims/Yin_C_G0917_v220.md#integrality) | Parity threshold, both diagonal cases and the inner-product contradiction on the principal submatrix. |
| [Finding](#finding) | [Gap](../../claims/Yin_C_G0917_v220.md#gap) | Exact exponential comparison, applicability of the integer symmetric gap and necessary nonintegrality at small positive measure. |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G0917_v220.md#construction) | Quantifiers, spectral multiplicity, strict (8), nested intervals, conditional sequence and negation. |
| [Finding](#finding) | [Constraints](../../claims/Yin_C_G0917_v220.md#constraints) | Distance, intersections, residues, both columns in (9) and the full range of the powered test. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0917_v220.md#example) | Block products, lifts, distance, spectrum, determinant and persistence at all doublings. |
| [Finding](#finding) | [Inputs and limits](../../claims/Yin_C_G0917_v220.md#sources) | Source roles, proof boundaries and unresolved existence and general gap questions. |
| [Finding](#finding) | [BV09 U001](../literature/BV09/Yin_U001.md#bv09-u001) | Absolute Hamming distance for linear codes with distinct words. |
| [Finding](#finding) | [BV09 original](../../literature/pdf/BV09.pdf#page=3) | Journal edition, Section 2, printed p. 241, weight, distance and dual code. |
| [Finding](#finding) | [Mas05 attribution](../literature/Mas05/readme.md#construction-a-selected-attribution) | Unscaled inverse image of the binary code. |
| [Finding](#finding) | [Mas05 original](../../literature/pdf/Mas05.pdf#page=1) | MIT Handout 23, 4 May 2005, Problem 10.1(a), exercise statement only. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicities and total natural logarithm. |
| [Finding](#finding) | [Smy08 original](../../literature/pdf/Smy08.pdf#page=1) | arXiv:math/0701397v2, printed p. 322, equation (2), without division by degree. |
| [Finding](#finding) | [Chebyshev attribution](../../claims/Yin_C_G0043_v2.md#chebyshev-damping-reuse-and-source-scope) | Nat26, DLMF 18.5.1, first-kind identity only. |
| [Finding](#finding) | [Bin22 U001](../literature/Bin22/Yin_U001.md#bin22-u001) | Finite real symmetric spectral decomposition and the resulting Euclidean norm bounds. |
| [Finding](#finding) | [Bin22 original](../../literature/pdf/Bin22.pdf#page=1) | Bindel, 27 October 2022, Sections 1 and 2, pp. 1 and 3–4, orthogonal decomposition and Rayleigh extrema. |
| [Finding](#finding) | [MS12 U001](../literature/MS12/Yin_U001.md#ms12-u001) | Accepted integer symmetric matrix gap for the entire determinant, with source proof outside this review. |
| [Finding](#finding) | [MS12 definitions](../../literature/pdf/MS12.pdf#page=1) | arXiv:0907.0371v1, reciprocal polynomial, multiplicative measure and exact polynomial for (1.1). |
| [Finding](#finding) | [MS12 Corollary 2](../../literature/pdf/MS12.pdf#page=3) | First assertion for arbitrary integer symmetric matrices, including decomposable ones. |
| [Finding](#finding) | [C227 statement](../../claims/Yin_C_G0227_v1.md#statement) | Identification of the constant with the MS12 number only. |
| [Finding](#finding) | [C227 argument](../../claims/Yin_C_G0227_v1.md#argument) | Only the elementary coarse lower estimate in the selected argument. |
| [Finding](#finding) | [C227 root bound](../../claims/Yin_C_G0227_v1.md#exact-coarse-bounds-for-the-lehmer-root) | Trace polynomial, derivatives, rational endpoint and strict lower bound \(23/20\). |
| [Finding](#finding) | [C227 decision](../../claims/Yin_C_G0227_v1.md#decision-complete-retained-proof-adoption) | Selected version, argument and review covering the coarse estimate. |
| [Finding](#finding) | [R512 v1](Yin_R_G0512_v1.md#current-matrix-realization-finding) | Selected self-review covering the coarse estimate in C227 v1. |
| [Finding](#finding) | [R1088 v9](Yin_R_G1088_v9.md#basal-raw-separation-whole) | Prior independent check of the C227 derivative and endpoint argument only. |
| [Finding](#finding) | [R1556 v1](Yin_R_G1556_v1.md#finding) | Prior polynomial and trace identification only. |
| [Finding](#finding) | [C917 v212](../../claims/Yin_C_G0917_v212.md#lattice) | Positive lattice and self-adjoint operator as motivation only. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Comparison with deficient rank observations only, with no transfer of its irreducibility assumptions. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | Full arithmetic data requirement of 15 December 2026, for scope only. |
| [Finding](#finding) | [G0001 decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected individual research scope only. |
| [Finding](#finding) | [G0001 contract](../../tasks/Yin_T_G0001_v1.md#contract) | Original total measure and distinction between a construction test and resolution. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternatives for comparison only, without completion review. |
