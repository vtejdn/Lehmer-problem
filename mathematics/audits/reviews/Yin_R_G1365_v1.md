---
author: Yin
---

# Independent review of rational critical interlacers in half dimension

At 2026-12-11T03:23 UTC an agent for Yin independently reviewed the three sections of G0147 v112 and the cited interfaces in v105, v109 and v111.
The reviewer received the fixed mathematical texts separately from proof development and independently derived the identities and recomputed the examples.

<a id="finding"></a>
## Rationality, the sextic examples and integer realization

For \(d=2r\) and an interior minimum of value one, the minimizing polynomial is rational and the kernel of the endpoint form supplies a cyclic direction rational in the Krylov basis.
The stated converse holds on the entire closed cell.
Both sextics satisfy the hypotheses and give Pisot minima at every positive even norm.

The strict inequalities defining the cell leave a neighborhood of \(Q_*\) in the affine space of monic polynomials of degree \(r-1\).
Differentiation there gives \(\sum_f w_f p(f)=0\) for every \(p\) of degree at most \(r-2\), with \(w_f=c_f/Q_*(f)^2\).
Since \(\sum_f w_f Q_*(f)=1\), this functional extracts the coefficient of \(y^{r-1}\) on all polynomials of degree less than \(r\).
Applying it to the Lagrange basis gives \(w_f=1/F'(f)\), and therefore \(Q_*(f)^2=-B(f)/(4-f^2)\).
The numbers \(\lambda_f=Q_*(f)/F'(f)=c_f/Q_*(f)\) are positive, sum to one and have squares rational in \(f\).
Every automorphism of a common normal closure acts on them by a signed permutation.
A negative sign would strictly reduce the sum in the chosen real embedding.
Thus \(Q_*(f)\) transforms with \(f\), and interpolation fixes the coefficients of \(Q_*\) over \(\mathbb Q\).
Conversely, for a strict solution of the square identities the quantities \(Q(f)/F'(f)\) stay positive throughout the closed cell, since none of its root intervals contains \(f\).
Their sum is one for every monic \(Q\) by the leading coefficient identity.
Cauchy–Schwarz gives the claimed lower bound, with equality precisely when the two positive weight vectors are proportional.
Their sums fix the proportionality constant at one, and their \(r\) entries determine the polynomial.

I expanded each sextic and obtained the stated values at the seven ordered test points.
In the second example \(6-4\sqrt2>0\), so in both examples the first six points enclose five distinct zeros and the interval above \(2\) supplies a sixth.
The intervening roots of \(FQ_t\) consequently interlace strictly.
Successive cubing modulo each displayed \(P_t\) reproduced the table, and the two gcds with \(y^9-y\) and \(y^{27}-y\) were both one in each example.
Each \(P_t\) divides \(y^{729}-y\), hence is squarefree with factor degrees dividing six, leaving degree six as the only possibility.
Irreducibility over \(\mathbb Q\) follows, and the negative image of \(y^2-4\) at a compact real embedding makes the equation \(z^2-yz+1=0\) irreducible over the trace field.
Since \(y=z+z^{-1}\), the reciprocal lift has the full degree twelve, and its exterior root is a Salem number.
The defining identity for \(B_t\) at the roots of \(F\) then certifies both minimizing polynomials, including \(Q_2\) with its two irrational roots.

For the realization, the interlacing construction gives the Krylov plane and positive squared coordinates \(u_i\).
Normalizing the complementary compression of \(M=4I-X^2\) by its positive diagonal gives \(I-aa^{\mathsf T}\) with \(\|a\|^2=1\), so the compression has a one-dimensional kernel.
For \(v\in W^\perp\) in that kernel, \(Mv\in W\), and \(M^{-1}\) gives the inverse correspondence with the kernel of the compressed inverse on \(W\).
This argument applies in every dimension used here.
Each entry of the endpoint bilinear form in the Krylov basis is rational, since it sums the values of a single rational function over all conjugates \(x_i\).
Its rational null vector gives a polynomial \(b\ne0\) of degree less than \(r\), hence \(b(x_i)\ne0\) at every root of the irreducible \(B\).
The residues of \(C/B\) are \(u_i b(x_i)^2>0\) before clearing denominators, and positive scaling preserves the plane and endpoint equality.
At \(-2\) each partial fraction is negative, giving the positive rational \(\alpha\) in the norm progression.
For \(n=g\alpha\), the real branch function \(z-n-gC(z+z^{-1})/B(z+z^{-1})\) takes values \(1,-1\) at \(1,-1\), respectively.
Its strictly increasing exterior branches and positive residues yield just one simple positive exterior root, with nonreal exterior and circle roots excluded by the imaginary part and coprimality tests.
A monic integral factor omitting this root would have nonzero constant term of absolute value less than one.

For each sextic I independently checked \(C_tQ_t-q^2F\equiv0\pmod{B_t}\), \(\deg C_t=5\), and both endpoint quotients equal \(-2\).
Irreducibility of \(B_t\) excludes shared zeros with \(q\) and \(Q_t\).
Expanding the two reciprocal expressions with \(g\) indeterminate gives constant coefficient \(-2g\) in \(h_{t,g}\) and \(zh_{t,g}-h_{t,g}^*=(z^2-1)z^6B_t(z+z^{-1})\).
The general rationality and norm conclusions use interior criticality.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational critical interlacer](../../claims/Yin_C_G0147_v112.md#statement) | Half-dimension and interior hypotheses, stationarity, Galois descent and the closed-cell converse with its equality case. |
| [Finding](#finding) | [Sextic examples](../../claims/Yin_C_G0147_v112.md#example) | Nodal signs, interlacing, finite-field irreducibility, Salem lift and the unique minimizers. |
| [Finding](#finding) | [Integer realizations](../../claims/Yin_C_G0147_v112.md#seeds) | One-dimensional rational kernel, cyclicity, norm progression, integer numerators, branch signs and complete matching identity for both sextics. |
| [Finding](#finding) | [Interlacer construction](../../claims/Yin_C_G0147_v105.md#interlacer) | Positive squared coordinates, the complementary characteristic polynomial and the cyclic direction's residues. |
| [Finding](#finding) | [Inverse equation](../../claims/Yin_C_G0147_v105.md#realizations) | Strict branch signs and positive residues for the chosen integer scaling, root count, irreducibility and matching. |
| [Finding](#finding) | [Interlacing cell and compression](../../claims/Yin_C_G0147_v109.md#arrow) | Coefficient inequalities, signs throughout the closed cell, the rank-one complementary form and its Krylov presentation. |
| [Finding](#finding) | [Critical kernel correspondence](../../claims/Yin_C_G0147_v111.md#norms) | Complementary kernel mapping and the endpoint-equality scaling used at arbitrary \(r\). |
