---
author: Yin
---

# Strict Mahler comparison by orthogonal compression after cyclotomic padding

<a id="origin"></a>
## Which prescribed targets occur?

A strategy delegate for Sheng Yin investigated this question in working draft D43 on 28 December 2026 UTC under [S37](../strategies/Yin_S_G0037.md#mechanisms) and [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I suggested allowing many discarded roots or additional roots of zero measure when seeking a smaller integral competitor.
The delegate replaced the [finite free addition of traces](Yin_C_G0949_v1.md#test) by orthogonal compression on the roots of the original polynomial after a power substitution.
The [compression of the traces](Yin_C_G0904_v122.md#signatures) suggests using the exterior roots directly.
The construction realizes every prescribed nonconstant monic polynomial of smaller total measure with nonzero constant term after another power substitution.
The arithmetic problem of selecting an integral target of positive measure remains open.

<a id="criterion"></a>
## An exact test with prescribed target

Let \(P,K\in\mathbb C[z]\) be monic of positive degrees \(d,h\), with \(K(0)\ne0\).
Use the [total logarithmic Mahler measure](../tasks/Yin_T_G0002_v1.md#contract) given by the same root formula over \(\mathbb C\), and assume \(\mu=m(P)>0\).
For positive integers \(t,r\) let \(D\) be diagonal with the complete root list of
\[
                        P(z^r)(z^r-1)^{3th}.
\]
Write \(E\) for the orthogonal projection onto its coordinates of modulus greater than one.
Use the operator norm for the Euclidean inner product.

Then \(m(K)<\mu\) if and only if for some \(t\) and every sufficiently large \(r\) there is a complex isometry \(U\) with \(trh\) columns such that
\[
         \|EU\|<1,\qquad
         \det(zI-U^*DU)=K(z^{tr}).                                  \tag{1}
\]
One pair \(t,r\) suffices for the implication from (1).
The same equivalence holds with divisibility by \(K(z^{tr})\) and an arbitrary number of columns.
For algebraic input and target coefficients the isometry may be required to have algebraic entries.

<a id="strict"></a>
## Strict decrease under compression

Use the [exterior power comparison for a diagonal root matrix](Yin_C_G0901_v130.md#critical).
Let \(B=U^*DU\) and let \(k\) count its eigenvalues of modulus greater than one, with multiplicity.
If \(k=0\) the characteristic polynomial has measure zero.
Otherwise the product of those eigenvalues occurs in \(\bigwedge^k B\) by triangularization.
Its modulus is bounded above by \(\|(\bigwedge^k D)(\bigwedge^k U)\|\).

The norm of \(\bigwedge^k D\) is at most \(e^\mu\), since substitution by \(z^r\) preserves the total measure and the filling roots are neutral.
Every diagonal entry of modulus \(e^\mu\) uses all exterior coordinates.
If the upper bound is attained after composition with \(\bigwedge^k U\), the image of some unit vector under \(\bigwedge^k U\) is supported entirely on those maximizing coordinate wedges.
Fix any exterior index \(j\) and let \(F_j\) project off that coordinate.
Then \((\bigwedge^k F_j)(\bigwedge^k U)\) annihilates this vector.
Yet \(\|EU\|<1\) makes \(F_jU\) injective, so its exterior power is injective too.
This proves strict decrease for the entire characteristic polynomial.
Each monic factor has nonnegative measure, so divisibility gives \(m(K)=m(K(z^{tr}))<\mu\).

<a id="allocation"></a>
## Assigning all target roots to the exterior roots

Conversely let \(\lambda=m(K)<\mu\).
List the exterior roots of \(P\) as \(\alpha_i=\exp(L_i+\mathrm i\theta_i)\), with \(L_i>0\) and \(\sum_i L_i=\mu\).
Write all the roots of \(K\) as \(\beta_j=\exp(l_j+\mathrm i\phi_j)\), counting repetitions and fixing all angles.
Choose positive integers \(t_i\) with sum \(t\) such that
\[
                        t_i\lambda/t<L_i
\]
for each \(i\).
Indeed the proportions \(L_i/\mu\) satisfy these strict inequalities and can be approximated by positive rational proportions of sum one.
Partition \(0,\ldots,t-1\) into sets \(J_i\) of sizes \(t_i\).

For each \(i\) use the single diagonal entry
\[
         a=\exp((L_i+\mathrm i\theta_i)/r)
\]
to construct a compression of size \(n=t_i h\), with prescribed eigenvalues
\[
          b_{\ell j}=\exp((l_j+\mathrm i(\phi_j+2\pi\ell))/(tr)),
          \qquad \ell\in J_i,\quad 1\le j\le h .
\]
The remaining diagonal entries used here will be \(r\)-th roots of unity.
Subsequent rotation by all \(r\)-th roots of unity will give the entire lists in (1).

<a id="block"></a>
## A triangular matrix from one exterior root and three neutral phases

Fix \(i\) and order these \(n\) target entries as \(b_p\), writing \(j(p)\) for their root index.
Choose positive rational numbers \(c_p\) with
\[
                L_i c_p>\max(l_{j(p)},0)/t,\qquad
                \sum_p c_p<1.
\]
There is room because the sum of the lower bounds for \(c_p\) is \(t_i\lambda/(tL_i)<1\).
Set \(v_p=\sqrt{c_p}\), \(X=vv^*\), so \(\|X\|=\sum_p c_p<1\).
Take the upper triangular matrix \(B_i\) with diagonal \(b_p\) and entries \(2(\Re a-1)X_{pq}\) for \(p<q\).

For a matrix write \(\Re B=(B+B^*)/2\) and \(\Im B=(B-B^*)/(2\mathrm i)\).
Define
\[
           A=I+(\Re a-1)X-\Re B_i,\qquad
           H=\Im B_i-(\Im a)X.
\]
The off-diagonal entries in \(A\) cancel exactly.
Its diagonal satisfies
\[
             r A_{pp}\longrightarrow L_i c_p-l_{j(p)}/t>0 .
\]
Also \(\|H\|=O(1/r)\) since \(n,t\) and the original roots and angles are fixed.
Thus for some constants \(C>c>0\) and all sufficiently large \(r\) we have \(cI/r\le A\le CI/r\).

Take \(\psi=2\pi\lfloor r^{2/3}\rfloor/r\) and put
\[
 W_\pm=\tfrac12\left(\frac{A}{1-\cos\psi}\ \pm\ \frac{H}{\sin\psi}\right),
 \qquad W_0=I-X-W_+-W_- .
\]
For large \(r\) the first term inside the parentheses lies between positive constant multiples of \(r^{-1/3}I\), while the second has norm \(O(r^{-2/3})\).
Both \(W_\pm\) are positive definite.
Their sum tends to zero, so \(W_0\) is positive definite as well.
By construction
\[
                 B_i=aX+W_0+e^{\mathrm i\psi}W_+
                                   +e^{-\mathrm i\psi}W_- .
\]
The isometry obtained by stacking \(v^*,W_0^{1/2},W_+^{1/2},W_-^{1/2}\) therefore compresses the diagonal with entry \(a\) and \(n\) copies of each of \(1,e^{\mathrm i\psi},e^{-\mathrm i\psi}\) to \(B_i\).
Its projection onto the exterior coordinate has norm \(\|v\|<1\).
If \(P,K\) have algebraic coefficients, the chosen roots and all matrix entries before taking square roots are algebraic.
The positive square roots have algebraic entries by interpolation of the positive square root function on the finite set of distinct positive eigenvalues.

<a id="assembly"></a>
## The complete integral filling polynomial and the remaining arithmetic problem

For each \(i\) take the direct sum of these compressions rotated by \(e^{2\pi\mathrm i k/r}\) for \(0\le k<r\), multiplying the ambient diagonal and the compressed matrix by that scalar.
All \(r\)-th roots of \(\alpha_i\) occur once per original occurrence.
Each of the three neutral phases runs through the complete set of \(r\)-th roots of unity and contributes \(n\) copies of each.
Summing over \(i\) gives precisely \(3th\) copies of that set.
Use zero rows in the isometry for the remaining roots of \(P(z^r)\).
The norm of its exterior projection is the maximum of the finitely many block norms and is strictly less than one.
For each \(\beta_j\), the target indices \(\ell+tk\) run through \(0,\ldots,tr-1\) exactly once, proving (1).

For a [strict record](Yin_C_G0933_v35.md#records) with \(\mu<\log 2\), the arithmetic request would be for the compressed characteristic polynomial to contain a monic integral factor supported on powers of \(z^{tr}\), with degree at most \(trd\) and at least one exterior root.
Removing any zero roots preserves its measure.
Reading off coefficients then gives a monic integral \(K\) of degree at most \(d\) and \(0<m(K)<\mu\).
Conversely any integer competitor in this range is monic up to sign by the leading coefficient bound and gives such a compression after removal of zero roots.
The larger matrices therefore introduce no degree allowance for the recovered competitor.

The triangular construction uses the roots of \(K\) to choose the isometry.
It gives no way to force the integral coefficients from \(P\) alone.
In particular, allowing algebraic isometries, all these power substitutions and the indicated integral padding leaves exactly the original search below the degree minimum.
A further test would need independent arithmetic control of the compressed coefficients or of an integral factor.
This equivalence imposes no obstruction on a more structured construction for the specific finite free convolution.

## Assessment history

### Decision strict-comparison

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:17 |
| status | proved |
| reason | I accept the equivalence for prescription of a target after the stated substitutions and padding. Strictness follows at the full exterior product and the triangular blocks realize all smaller targets. The compression uses the target and supplies no independent integer competitor. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion](#criterion) | Equivalence for equality and for divisibility with a suitable number of columns, including algebraic isometries. |
| argument | [Strict decrease](#strict) | Positive exterior contribution and injectivity after deleting an exterior coordinate. |
| argument | [Assigning the roots](#allocation) | Rational proportions, substitution and eigenvalue indices. |
| argument | [Triangular block](#block) | Positive matrix weights, the neutral phases and algebraicity. |
| argument | [Complete diagonal](#assembly) | Rotations, multiplicities and the restriction on the recovered degree. |
| statement | [Arithmetic limit](#assembly) | Integral factors supported on the specified powers for a strict record. |
| dependency | [C901 v130](Yin_C_G0901_v130.md#critical) | Exterior powers of a compression of a diagonal matrix. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Degree minimum and leading coefficient. |
| support | [C904 v122](Yin_C_G0904_v122.md#signatures) | Earlier compression on the trace variables. |
| support | [C949 v1](Yin_C_G0949_v1.md#test) | Comparison with averaging over translations. |
| review | [R2432](../audits/reviews/Yin_R_G2432_v1.md#finding) | Independent review of both implications, the allowed matrices and the arithmetic conclusion. |

## Current assessment

[Selected decision](#decision-strict-comparison)
