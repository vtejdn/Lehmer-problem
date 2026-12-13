---
author: Yin
---

# Independent whole-proof review of the inverse Hankel and residue comparisons in C917 v170

## Finding

**I recommend acceptance of (1)–(7) at the stated scopes.**
I found no mathematical gap, circular dependence or unresolved necessary premise in the [fixed candidate](../../claims/Yin_C_G0917_v170.md#statement).
In (7) the residue test implies the joint inverse and energy test, and the converse fails for general real pairs.
Neither test supplies the missing upper bounds on shrinking families.

At 2026-12-13T13:28 UTC I completed this review as a separate Codex reviewer for Sheng Yin, the human record author.
I took no part in proof development or repair.
I received the fixed input and the review questions without proposer discussion, defense or a prior verdict on v170.
I formed my findings from the candidate and the relevant mathematical arguments before consulting the earlier R findings.
The reviewed working file has 213 lines and 12,207 bytes, SHA-256 `23C9D303C5F280CA099EE3EF95EA97046B5E165621D45AC446C40311B0FEB5AB`.
The supplied integrated base is `8196dd7cdcf9fcaafd216f5902d4206947414ea6`.
The digest identifies the actual candidate independently of that base.
This is a mathematical review without proof-assistant verification, adoption or a Task completion decision.

### The two Fourier signs and the finite lower bound

Reciprocity and the unit endpoints identify the bases of the linear factors with the root lists.
An odd common degree would force a common root at \(-1\).
Folding replaces an exterior base \(\gamma\) by \(1/\bar\gamma\), counts every occurrence and commutes with positive integral powers.
All logarithms of the reflected germs are normalized at zero.
Their series converge locally absolutely in the disk, giving the indicated sign of \(Z_n\).
In particular \(|S_n(B)|\le d\), so the energies and their derivatives converge locally uniformly at positive depths.

For \(r>0\), \(g=f(e^{-r}z)\) is zero-free and analytic on \(|z|<e^r\) with \(g(0)=1\).
Its boundary log modulus \(u\) has mean zero and \(\widehat u(n)=-e^{-rn}Z_n/(2n)\) for \(n>0\).
Thus the analytic extension with this real part and real constant is \(\log g\).
The Laurent extension of \(1+e^{2u}\) stays in the right half-plane on a sufficiently thin annulus, so \(F\) also has exponential Fourier decay.
This verifies the smooth hypotheses of [v87 (5)](../../claims/Yin_C_G0917_v87.md#smooth) with \(p=u\) and its second log equal to zero.

I checked the direction and value of that limit in [the commutator proof](../../claims/Yin_C_G0917_v87.md#commutator).
Write \(a=\exp\mathcal H(-F)\), \(b=ga\).
The row of analytic multipliers is contractive since \(|a|^2+|b|^2=1\), and \(a\) has a bounded analytic inverse.
The positive row product \(\mathcal Z=T(a)T(a)^*+T(b)T(b)^*\) has leading determinant
\[
 \det\mathcal Z_N=\exp\!\left(2\Gamma(T_N(g))-2N\int F\,d\nu\right)
\]
by triangularity, with successive ratios in \((0,1]\) by the Schur complement.
On the full nonnegative modes \(a/b+\overline{b/a}=1/(\bar a b)\) gives the ordered factorization \(T(b)T(1/a)^*T(1/b)T(a)^*\).
For \(L=T(\log b)\), \(V=-T(\log a)^*\), the missing negative modes contribute with positive sign to \(LV-VL\).
The diagonal sum counts frequency \(n>0\) exactly \(n\) times.
The entries decay exponentially in the sum of indices, and conjugation by the exponential factors preserves this decay uniformly along the fixed path in v87.
Thus the tails of the differentiated path and of the path minus identity vanish in absolute entry sum.
Uniformly bounded inverses of the full products give convergence of the inverses of the identity-extended compressions by the geometric series.
Integration of the real logarithmic determinant derivative therefore gives the limit
\[
 \Re\sum_{n>0}n[z^n]\log b\,\overline{[z^n]\log a}=2[u-F,-F]
\]
for \(\log\det\mathcal Z_N\).
Consequently at \(N=d\) the error in \(\Gamma\) is at least
\[
 [u-F,-F]=\mathcal D(F-u/2)-\mathcal D(u)/4
            \ge -E_-(2r)/8 .
\]
Both Fourier signs enter \(\mathcal D(u)=E_-(2r)/2\).
The limit is only for fixed damped data.
Using \(F\ge u_+\) and \(0\le\Gamma-\Lambda\le(d/2)\log 2\) gives the claimed finite loss.

### Removal of damping and proof of (1)

At exterior order \(h\) the entries for \(T_d(f(wz))\) are polynomial minors in \(w\).
On the boundary, conjugation by the exterior power of \(\operatorname{diag}(w^i)\) preserves the norm.
Poisson reproduction of a scalar matrix element uses the same positive probability kernel for its two components, so its modulus is bounded by the boundary norm with factor one.
Taking the supremum over unit vectors and the maximum over \(0\le h\le d\) bounds the damped expansion by the undamped one.
The exterior norm identity and product bound follow from singular vector bases.
No boundary value of a matrix symbol at a pole is needed.

For \(s=e^{-r}\), the difference \(|1-sw|^2-s|1-w|^2=(1-s)(1-s|w|^2)\) is nonnegative on the closed disk.
Each change of log modulus has zero mean by the centered root formula, and its negative part is at most \(r/2\) almost everywhere.
This gives \(L^1\) cost \(r\) per factor, including a circle zero.
For each mean-zero logarithm \(u,\log|f|\), the integral of its positive part equals half its \(L^1\) norm.
Thus the \(2d\) factors cost at most \(dr\) in the positive integral.
The constant shift from \(f\) to \(R\) is \(m(Q)-m(P)\), costing at most \(M\).

The analytic hypothesis of [v86 (9)](../../claims/Yin_C_G0917_v86.md#outer) holds factor by factor.
At a circle zero, radial approximation with \(1/2\le s<1\) gives an integrable majorant for the negative log by the same squared identity, with positive log bounded by \(\log 2\).
The kernel is bounded at each fixed interior point.
The analytic multiplier with log modulus the negative Poisson extension of \(\log^+|f|\) makes both itself and its product with \(f\) contractions after truncation, by coefficient orthogonality.
Its triangular determinant has modulus \(\exp(-d\int\log^+|f|\,d\nu)\), giving the asserted upper estimate for \(T_d(f)\).

After cancellation \(B/B^\flat\) has constant one and boundary modulus \(e^{m(B)}\).
Its length-\(n\) multiplier has norm at most this modulus, so its expansion and that of its inverse are at most \(nm(B)\) by the unit determinant.
The inverse germ need not be bounded on the disk.
At \(n=d\), restoring the matrices costs \(dM\) in either direction, in addition to the \(dM\) from restoring the mean.
The lower bound alone pays \(rd^2\), \(E_-(2r)/8\) and the graph loss.
This proves both sides of (1) for every \(r>0\) without a resultant lower bound.

### The two inverse matrices and the constants in (2)

The polynomial part of \(R\) at infinity is one.
Reciprocity identifies its coefficient at \(z^{-n}\) there with the Taylor coefficient at \(z^n\) for \(n>0\), giving \(\sum_x w_x x^{n-1}\) with a plus sign.
Taking \(n=i+l+1\) yields the transpose Vandermonde factorization, and interchanging the polynomials gives the other one.
Simplicity and disjointness make all factors invertible.
In modulus the squared Vandermonde cancels \(\prod_x|P'(x)|\), leaving \(|\operatorname{Res}(P,Q)|/q^d=e^\tau\) in each orientation.
The unit diagonal of \(A\) gives the same absolute determinant for \(K\).

With reversal \(J\), the lower left block of \(T_{2d}(R)\) has entry \([z^{d+i-l}]R\) and equals \(qH_+J\).
Block inversion gives \(qH_-J=-qA^{-1}H_+JA^{-1}\).
Since \(JA^{-1}J=A^{-t}\), we have \(H_-A^t=-K\) and \(AH_-=-K^t\).
Thus \(A^{-1}=K H_+^{-1}\) and \(A=-K^tH_-^{-1}\).
Writing \(h_\pm=\Lambda(H_\pm^{-1})\), subadditivity in both directions gives
\[
 -\Lambda(K)\le h_\pm-\Lambda(A)\le\Lambda(K)-\tau .
\]
Here ordinary transpose preserves singular values, and inversion subtracts the log absolute determinant from the expansion.
The estimate by \(\Lambda(K)\) in absolute value uses \(\tau\ge0\).
Indeed for a fixed admissible pair of polynomials, letting \(q\) grow without that constraint scales both inverses by \(q\) while the right side of (2) stays fixed.

Right multiplication of the first \(d\) columns of \(T_{2d}(1/R)\) by \(A\) preserves volume and gives the stack of \(I,-qKJ\).
Its log volume is \(\Gamma(qK)\ge\Lambda(K)\) since \(q\ge1\).
The reflection cost is now \(2dM\) by commuting the factors before selecting columns.
In any minor of these columns, the sum of row indices minus the sum of column indices is at most \(d^2\).
Undoing damping therefore costs at most \(rd^2\) by summing squared minors and taking a square root.

For the single interval, projection cannot increase the full volume of the \(d\) shifts of \(1/g\).
The full Gram determinant has symbol \(e^\ell=|1/g|^2\) with \(\widehat\ell(0)=0\) and \(\widehat\ell(n)=e^{-rn}Z_n/n\) for \(n>0\).
Reversing and conjugating the monic polynomial in each residual preserves boundary modulus and gives a product with constant one.
The residual norm is at least one, so the determinants increase weakly to the fixed-symbol limit in [C926 v12 (8)](../../claims/Yin_C_G0926_v12.md#analytic-factor).
Both the log weight and the weight are continuous.
The determinant of size \(d\) has Simon index \(d-1\).
Taking half the log gives at most \(E_-(2r)/2\).
I also checked the polynomial proof there.
For a degree-\(l\) polynomial with constant one and no zeros in the closed disk, the leading Gram minor in size \(d+l\) equals the complementary inverse minor.
Completing the last \(l\) inverse rows adds positive semidefinite outer products.
The geometric kernel determinant of the completed Gram matrix loses its Vandermonde numerator under the reversed basis change, including coincident nodes by continuity.
Its logarithm is the weighted square sum of the analytic log coefficients.
Taylor approximation of \(1/g\) on a slightly larger closed disk preserves nonvanishing eventually and gives a common geometric majorant for the normalized log coefficients.

Thus \(\Gamma(qK)\le2dM+rd^2+E_-(2r)/2\) uses only one interval and no integrality.
Combining with (1), I obtain explicitly
\[
 \begin{aligned}
 dt_R-h_\pm&\le4dM+2rd^2+\tfrac58 E_-(2r)+\tfrac d2\log2,\\
 h_\pm-dt_R&\le4dM+rd^2+\tfrac12 E_-(2r)-\tau .
 \end{aligned}
\]
This proves (2) with absolute constants even at \(\tau=0\).

### Residue signs and the reciprocal degree scale

The two factors \(d^{-1/2}\) in \(U^tDU\) require \(D_{xx}=dw_x/q\).
Each squared row norm of \(U\) is at most \(\max(1,|x|)^{2(d-1)}\), so bounding \(\det(I+UU^*)\) by its diagonal product gives \(2\Lambda(U)\le c_P\).
Inverting \(H_+=U^tDU\) gives \(D^{-1}=UH_+^{-1}U^t\), with no conjugation on the two outer factors.
Consequently \(h_+\le W^+-\tau+c_P\) and \(W^-\le h_++c_P\).
The product of the diagonal moduli is \(d^d e^\tau/|\operatorname{disc}P|\).
This proves (3) for either sign of \(\tau\).
In particular both \(W^-\) and \(W^+-\tau\) are within \(D_P^++c_P\) of \(h_+\).
No sign of \(D_P\) was assumed.

Write \(a_x=\max(1,|x|)\), \(u_x=x/a_x^2\).
For a pair of roots on the same side of the circle, \(|x-y|/(a_xa_y)=|u_x-u_y|\le|1-u_x\bar u_y|\) by subtraction of squares.
On opposite sides the normalized distance equals the latter modulus.
Damping costs at most \(t/2\) per negative logarithm by the squared identity above.
For one simple list the ordered off-diagonal distances multiply to the absolute discriminant, and each diagonal costs at most \(-\log(1-e^{-t})\).
Since \(1-e^{-t}\ge te^{-t/2}\), this yields
\[
 E_B(1/d)\le D_B+2(d-1)m(B)+d/2 .
\]
The unnormalized Vandermonde row bound also gives \(D_B\ge-2(d-1)m(B)\).
These estimates allow negative deficits and repeated folded points.
For \(D_Q\le D_P\), the termwise squared difference gives
\[
 E_-(1/d)\le4D_P^++4(d-1)M+2d .
\]
At \(r=1/(2d)\) the depth is exactly \(1/d\) and \(2rd^2=d\).
Using the two bounds for \(h_+\) and adding the two residue errors gives, for example, the upper bound
\[
 7D_P^++17dM+(9/2+3\log2)d
\]
for the left side of (4) under \(\tau\ge0\).

### Signed energy, squaring and depth changes

Expanding the real inner product in (5) gives the sum of \(-\log|1-e^{-t}u_x\bar u_y|\) over all \(d^2\) mixed pairs by absolute convergence.
The distance inequality bounds this by \(dM+td^2/2-\log|\operatorname{Res}(P,Q)|\).
The last logarithm is \(\tau+d\log q\ge0\).
Subtracting twice the inner product in the squared difference yields the first inequality of (5).
The second follows frequency by frequency without the product condition.

In the squaring case the \(d\) squares are distinct because \(Y\) has size \(d\).
Factoring \(1-z^2\) at \(z=e^{-t/2}u_x\bar u_{x'}\) gives \(E_P(t/2)\) and a second sum for \(-x,x'\).
The diagonal product of \(|x+x'|\) is \(2^d\) since \(|P(0)|=1\).
Off the diagonal the ordered product is \(|\operatorname{disc}Q|/|\operatorname{disc}P|\ge1\) by divided differences and the assumed order of the deficits.
Thus the second sum costs at most \(-d\log2+2dm(P)+td^2/4\).
The damping cost uses half the initial depth.
These products justify the real version of [C926 v18 (5)](../../claims/Yin_C_G0926_v18.md#rotations).

For \(h=-\log|u_xu_{x'}|\ge0\) each summand of \(d^2+2L_v\) is
\(\sinh(v+h)/(\cosh(v+h)-\cos\theta)\), where \(\theta=\arg(u_x\bar u_{x'})\).
For \(0<v\le s\) its ratio to the summand at \(s\) is largest at \(\cos\theta=1\).
There the ratio is \(\tanh((s+h)/2)/\tanh((v+h)/2)\le(s+h)/(v+h)\le s/v\) by concavity.
This argument applies at all positive depths even though the final estimate (2) of C926 v18 is stated over a shorter interval.
Use \(s=2t\), \(L_{2t}\le E_P(t)/(et)\) by maximizing \(x e^{-tx}\), and integrate \(-E_P'(v)=L_v\).
For \(0<\lambda\le1\) one gets
\[
 E_P(\lambda t)-E_P(t)
 \le \log(1/\lambda)\big(td^2+2E_P(t)/e\big)-(1-\lambda)td^2/2 .
\]
At \(\lambda=1/2\) the last term cancels the rotation cost \(td^2/4\), giving
\[
 E_Q(t)\le(1+2\log(2)/e)E_P(t)+(\log2)td^2+2dm(P)-d\log2 .
\]
This verifies (6) with no small-depth restriction.

### Both tests on the same inputs

Assume \(j\ge1\), \(M=O(j)\), \(\tau\ge0\) and \(D_Q\le D_P\).
Then \(d(1+M)=O(dj)\).
From (3), \(D_P\le W^+-\tau\) and \(W^+-\tau\ge-2(d-1)m(P)\).
Thus even a one-sided upper bound of order \(dj\) on the excess bounds \(D_P^+\) on the same inputs.
Equation (4) then gives \(t_R=O(j)\), and conversely these two bounds give the first line of (7).

Put \(t=2j/d\), so \(r=t/2=j/d\), \(rd^2=dj\) and \(td^2=2dj\).
By (5), \(E_-(t)=O(dj)\) is equivalent to \(E_P(t)+E_Q(t)=O(dj)\).
For squares it is equivalent to \(E_P(t)=O(dj)\) by (6).
Under that energy condition, (1) and (2) put \(\Lambda(A)\) and **both** \(h_\pm\) within \(O(dj)\) of \(dt_R\).
All three terms \(h_+,h_-,E_-(t)\) are nonnegative.
This proves both directions of the second line of (7), even with a minimizing sign varying by input, either fixed sign or the maximum.
The half-energy of [v148 (9)](../../claims/Yin_C_G0917_v148.md#unrestricted) gives the same test.
Any fixed positive multiple of the depth also gives the same boundedness condition by (5), monotonicity and the preceding depth comparison on each unsigned list.
This reasoning allows constants depending on the fixed multiple and the family.
It gives no uniform comparison for arbitrary varying multiples or for a sharp frequency cutoff.

The first line implies the second because \(2j/d\ge1/d\) and the energy estimate used in (4) applies already at \(1/d\).
Replacing the energy in the joint test by \(2D_P^+\) gives a condition equivalent to the residue test.
Indeed, once \(D_P^+=O(dj)\), the signed energy is \(O(dj)\), so (2) makes the remaining inverse bound equivalent to \(t_R=O(j)\).
The two lines of (7) do not assert equivalence to one another.
As a boundary check take \(d=2,\ q=1,\ P=z^2-az+1,\ Q=z^2+1,\ a=2-2^{-j^2}\) for positive integral \(j\).
These simple disjoint rational pairs have circle roots, \(M=0,\ \tau=2\log a\ge0,\ D_Q=0\) and \(D_P=\log(4/(4-a^2))\ge j^2\log 2\).
Here \(t_R\le\log 2+\log 4\) by the zero mean of \(\log|P|\) and \(|P|\le4\), and \(E_-(j)\le16\sum_{n\ge1}e^{-n}/n\).
The joint test holds while \(W^+-\tau\ge D_P\) violates the residue bound.
This example concerns the general real class only.

### Prime powers and the scope of the application

Let \(k=j/p=p^{u-1}\) in [v148](../../claims/Yin_C_G0917_v148.md#powers).
The full degree assumption gives distinct powered conjugates, paired by inversion without fixed points since the unit is nontorsion.
Thus \(F_k,F_j\) are the monic integral reciprocal minima, disjoint by irreducibility and their different largest root moduli.
In the power map on monic coefficient vectors, the coordinate at \(i\) is \(c_i^p+pG_i(c)\) with \(G_i\) integral.
Indeed the difference in formal roots vanishes modulo \(p\) by Frobenius, including the signs at two, and division by \(p\) leaves a symmetric integer polynomial.
The first application fixes integral coefficients modulo \(p\).
The binomial expansion raises each positive congruence precision by one, so \(u-1\) further applications give \(Q\equiv P\bmod j\), including \(u=1\).
Evaluating \((Q-P)/j\) on the roots of \(P\) gives a nonzero integral norm, hence \(\tau\ge0\).

For [C231 v1 (3)](../../claims/Yin_C_G0231_v1.md#powered-order-index) use \(\alpha=\beta_1^k,\ n=p\).
The fields coincide by inclusion and equal degree.
Evaluation of the integral change of power basis gives a Vandermonde quotient of absolute value \(I=[\mathbb Z[\beta_1^k]:\mathbb Z[\beta_1^j]]\).
Thus \(D_Q=D_P-2\log I\le D_P\).
The measures give \(M=(j+k)\mu\), and the maximal modulus shows that squaring here means exactly \(p=2\).

In the application of v148 (9), \(\mu\to0^+\), \(j\to\infty\) and \(M\le M_0<(\log2)/8\).
The largest dyadic choice in its criterion satisfies \(M_0/(3\mu)<j\le2M_0/(3\mu)\) eventually.
Any proposed simultaneous estimates must hold along one subsequence of each hypothetical family with the same power at each input.
The divergence theorem of v148 is context for sufficiency.
No divergence theorem is needed to prove (1)–(7), and the bound \(t_R=O(j)\) is still a requirement in these tests.
There is no assertion of a shrinking family, an upper bound producing a contradiction or a resolution of the unrestricted integer-polynomial question.

### Dependency coverage and source completeness

After the direct checks I compared the findings and bindings in [R1744](Yin_R_G1744_v1.md#finding), [R1745](Yin_R_G1745_v1.md#finding) and [R1746](Yin_R_G1746_v1.md#finding) for the matrix, column, residue and prime-power interfaces.
The v147 and v148 texts through lines 281 and 266 respectively match the candidate digests in those findings.
For v170 the [v169 review](Yin_R_G1765_v1.md#finding) covers only a comparison with the lower bound of (1).
It supplies no whole-proof review of v170.

I also compared [R1628](Yin_R_G1628_v1.md#finding), [R1626](Yin_R_G1626_v1.md#finding), [R1625](Yin_R_G1625_v1.md#finding) and [R1642](Yin_R_G1642_v1.md#finding) on the smooth limit, multiplier, analytic Gram and distance estimates.
The first 347 lines of C926 v12 match the R1625 digest.
The present proof texts of v146, v86, v87 and C926 v18 before their assessments differ in bytes from the earlier review inputs.
For these I rely on my checks of the present passages above, including the extension to real pairs and arbitrary positive depths.
I compared the coefficient steps with [R1126](Yin_R_G1126_v1.md#finding) and [R562 v1967](Yin_R_G0562_v1967.md#finding).
[R515](Yin_R_G0515_v1.md#current-arithmetic-norm-finding) is a self-review of C231.
The index identity was checked independently here.
No proof of the unrestricted reduction or of the earlier divergence results is selected anew.

I found adequate source support at the scopes used.
I checked the following statements against the local editions and accept their indicated uses.

* [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) supplies the total logarithmic integral for Haar probability.
  The normalized-height sentence plays no role.
  [Hay59, Part I, §1.2, pp. 1–4, (1.2)](../literature/Hay59/Yin_U001.md#hay59-u001) covers the centered formula with nonzero constant and boundary zeros.
  The defective general display identified in the unit is unnecessary.
* [ABR01, pp. 12–15, 1.15–1.17 and 1.20–1.21](../literature/ABR01/readme.md#selected-poisson-attribution) gives positivity, mass one and harmonic reproduction for continuous data in dimension two.
  [Smy08, §9.1, p. 336, (33)](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) applies to complex polynomials with multiplicative measure \(e^{m(B)}\).
* For the symmetric polynomial step in C904 v244, I checked J. S. Milne, [*Fields and Galois Theory*, Kea Books, 2022, Chapter 5, Theorem 5.36, pp. 99–101](../../literature/pdf/Mil22.pdf#page=110) with coefficient ring \(\mathbb Z\).
  The locator is for the retained book edition, distinct from the version 5.10 course notes named in the `Mil22` bibliography entry.

For the other classical identifications I used the recorded source inspections.
[R1622](Yin_R_G1622_v1.md#finding) and R1745 identify the positive definite diagonal Gram bound in Nay18 Theorem 1.1, the square singular products in Tro22 Proposition 2.36 and the fixed-order inequality in KT18 Theorem 6.1.
R1744 identifies the Hankel generating convention in HR08 §7.1, p. 39.
R1628 checks DIK13 §3 through (81) for commutator attribution, with the finite limit proved locally.
R1625 and R1745 check Sim05b, arXiv:math/0402110v1, Theorem 1.1 (1.5), p. 3 for the integrable real log weight and its integrable exponential.
The complementary minor and covariance calculations also agree with [R1337](Yin_R_G1337_v1.md#finding) and [R1327](Yin_R_G1327_v1.md#finding).
I did not re-audit entire external proofs or assess priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v170 data](../../claims/Yin_C_G0917_v170.md#data) | All real pair hypotheses, Taylor dimensions, residues, reflection, measures, energies and signed deficits. |
| [Finding](#finding) | [C917 v170 statement](../../claims/Yin_C_G0917_v170.md#statement) | Entire fixed candidate through line 213, all assertions (1)–(7), constants, hypotheses, quantifiers and limits. |
| [Finding](#finding) | [C917 v170 smooth proof](../../claims/Yin_C_G0917_v170.md#smooth) | Finite determinant bound, coefficient \(1/8\) on the energy loss, graph loss and removal of matrix damping at every exterior order. |
| [Finding](#finding) | [C917 v170 boundary](../../claims/Yin_C_G0917_v170.md#boundary) | Completion of (1), integrals of positive parts, circle singularities, reflection and both costs in the upper and lower bounds. |
| [Finding](#finding) | [C917 v170 inverses](../../claims/Yin_C_G0917_v170.md#inverse) | Full proof of (2), determinants, transpose, both factorizations, one interval and absolute constants. |
| [Finding](#finding) | [C917 v170 residues](../../claims/Yin_C_G0917_v170.md#residues) | Full proofs of (3) and (4), scaling, both inequalities, either sign of the deficit and depth reciprocal to the degree. |
| [Finding](#finding) | [C917 v170 unsigned energies](../../claims/Yin_C_G0917_v170.md#unsigned) | Full proofs of (5) and (6), mixed product, squaring, positive kernel and all positive depths. |
| [Finding](#finding) | [C917 v170 tests](../../claims/Yin_C_G0917_v170.md#criteria) | Full proof of (7), same-input quantifiers, every orientation, dyadic simplification, powered inputs and unresolved upper bounds. |
| [Finding](#finding) | [C917 v146 forms](../../claims/Yin_C_G0917_v146.md#forms) | Taylor convention, Hankel shift, residues and normalized determinant. |
| [Finding](#finding) | [C917 v146 statement](../../claims/Yin_C_G0917_v146.md#statement) | Single-list formulas of (1) and matrix identities of (2) at the stated real scope. |
| [Finding](#finding) | [C917 v146 trace](../../claims/Yin_C_G0917_v146.md#trace) | Partial fractions at infinity and determinant by simple root evaluation. |
| [Finding](#finding) | [C917 v146 mixed](../../claims/Yin_C_G0917_v146.md#mixed) | Lower left blocks, reversal and signs only. |
| [Finding](#finding) | [C917 v146 powers](../../claims/Yin_C_G0917_v146.md#powers) | Full-degree unrotated minima, disjointness and congruence. |
| [Finding](#finding) | [C917 v147 data](../../claims/Yin_C_G0917_v147.md#data) | Singular and graph expansions, probability mean and total measures. |
| [Finding](#finding) | [C917 v147 energy](../../claims/Yin_C_G0917_v147.md#energy) | Folded root convention, logarithmic coefficients and all three energies. |
| [Finding](#finding) | [C917 v147 statement](../../claims/Yin_C_G0917_v147.md#statement) | Mixed estimate (2) and the one-interval case of (3) only. |
| [Finding](#finding) | [C917 v147 blocks](../../claims/Yin_C_G0917_v147.md#blocks) | Exterior norms, first inverse block and determinant-one right factor. |
| [Finding](#finding) | [C917 v147 columns](../../claims/Yin_C_G0917_v147.md#columns) | Both reflection directions, damping and the consecutive shifts at doubled length. |
| [Finding](#finding) | [C917 v148 data](../../claims/Yin_C_G0917_v148.md#data) | Discriminant and determinant normalizations. |
| [Finding](#finding) | [C917 v148 sums](../../claims/Yin_C_G0917_v148.md#sums) | Positive and negative logarithms of all scaled residues. |
| [Finding](#finding) | [C917 v148 residues](../../claims/Yin_C_G0917_v148.md#residues) | Product, augmented row estimate (5) and simple-list calculation (6). |
| [Finding](#finding) | [C917 v148 powers](../../claims/Yin_C_G0917_v148.md#powers) | Power lists, order index and total measure in lines 131–141. |
| [Finding](#finding) | [C917 v148 unrestricted](../../claims/Yin_C_G0917_v148.md#unrestricted) | Input range and normalization of the tests in (9), including the half-energy term and depth multiples. |
| [Finding](#finding) | [C917 v148 criterion](../../claims/Yin_C_G0917_v148.md#criterion) | Comparison with the two sufficient upper bounds and common dyadic choice only. |
| [Finding](#finding) | [C917 v87 energy](../../claims/Yin_C_G0917_v87.md#energy) | Two-sided Fourier energy and graph determinant convention. |
| [Finding](#finding) | [C917 v87 smooth](../../claims/Yin_C_G0917_v87.md#smooth) | Equation (5) at smooth data, normalization, factor order and monotone compressions. |
| [Finding](#finding) | [C917 v87 commutator](../../claims/Yin_C_G0917_v87.md#commutator) | Trace sign, decay, finite inverse convergence and determinant limit. |
| [Finding](#finding) | [C917 v86 outer](../../claims/Yin_C_G0917_v86.md#outer) | Poisson extension at boundary singularities and upper bound (9) for the normalized reflected quotient. |
| [Finding](#finding) | [C917 v83 matrix sums](../../claims/Yin_C_G0917_v83.md#matrix-sums) | Singular products, subadditivity and diagonal Gram bound. |
| [Finding](#finding) | [C926 v12 analytic factor](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Projection and full analytic Gram estimate in (8), both determinant arguments. |
| [Finding](#finding) | [C147 v84 section](../../claims/Yin_C_G0147_v84.md#section) | Complementary inverse minor and positive completion for polynomial weights. |
| [Finding](#finding) | [C147 v74 covariance](../../claims/Yin_C_G0147_v74.md#covariance) | Geometric determinant and change of basis through repeated nodes. |
| [Finding](#finding) | [C926 v18 energy](../../claims/Yin_C_G0926_v18.md#energy) | Damped series and ordered logarithmic sum with multiplicities. |
| [Finding](#finding) | [C926 v18 distances](../../claims/Yin_C_G0926_v18.md#distances) | Pairwise calculation in (3)–(4) for disjoint lists and one simple list without integrality. |
| [Finding](#finding) | [C926 v18 rotations](../../claims/Yin_C_G0926_v18.md#rotations) | Identity underlying (5) at two, with the discriminant ratio verified separately. |
| [Finding](#finding) | [C926 v18 scales](../../claims/Yin_C_G0926_v18.md#scales) | Positive kernel ratio in the proof of (2) for arbitrary ordered positive depths. |
| [Finding](#finding) | [C911 v1 digits](../../claims/Yin_C_G0911_v1.md#digits) | Congruence (3) at the preceding prime power. |
| [Finding](#finding) | [C904 v244 digits](../../claims/Yin_C_G0904_v244.md#digits) | Universal integer coefficient map and gain of one digit at positive precision. |
| [Finding](#finding) | [C231 v1 powered order index](../../claims/Yin_C_G0231_v1.md#powered-order-index) | Equation (3) for the two consecutive power orders in the same field. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and total circle measure. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, unit mass and continuous harmonic reproduction. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered log mean and integrable boundary singularities. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Complex discriminant inequality (33) and its logarithmic sign. |
| [Finding](#finding) | [G0002 contract](../../tasks/Yin_T_G0002_v1.md#contract) | Scope of the unrestricted question for comparison only. |
