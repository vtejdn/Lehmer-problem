---
author: Yin
---

# Recovering an integral polynomial from approximate power sums and nearby algebraic points

<a id="origin"></a>
## A test in which the number of roots can grow

I developed this argument on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The [finite recurrence test](Yin_C_G1004_v2.md#shift) uses a shifted determinant to detect denominators.
Here the power sums may have small errors and the number of distinct nearby points may grow.
For the [recovery question](../strategies/Yin_S_G0072.md#mechanism) I first interpolate the multiplicity at each point.
Each test then takes place in the field of a single root, even if the labels of its conjugates have been chosen independently.

<a id="statement"></a>
## Integral recovery with a quantitative tolerance

Use natural logarithms and the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure)
\[
      m\left(a\prod_i(X-\alpha_i)\right)=
                     \log|a|+\sum_i\log\max(1,|\alpha_i|),
\]
with multiplicities.
Let \(n,r\ge1\) be integers, \(H\ge0\), and let \(Q\in\mathbb Z[X]\) have degree between one and \(r\) and \(m(Q)\le H\).
Let \(z_1,\ldots,z_n\in\mathbb C\) have moduli at most two.
Choose for each \(z_i\) any root \(\xi_i\) of \(Q\), allowing repetitions and zeros.
Write
\[
           M=\lceil100 r(r+\log(2n))\rceil,\qquad
                   E=C r(H+r+\log(2n)).
\]
For a sufficiently large absolute constant \(C\), suppose
\[
  \max_i|z_i-\xi_i|\le e^{-E},\qquad
  \left|\sum_i z_i^j-t_j\right|\le e^{-E}
                      \quad(1\le j\le M),\qquad t_j\in\mathbb Z .        \tag{1}
\]
Then
\[
          \boxed{\quad \prod_{i=1}^n(X-\xi_i)\in\mathbb Z[X],\qquad
                  \sum_i\xi_i^j=t_j\quad(1\le j\le M).\quad}           \tag{2}
\]
In particular every nonzero point used is an algebraic integer and all its conjugates occur with the same multiplicity.
The tested integers need not satisfy any extra congruences.
The conclusion includes
\[
       \left|m\left(\prod_i(X-z_i)\right)
                -m\left(\prod_i(X-\xi_i)\right)\right|\le n e^{-E}     \tag{3}
\]
since \(x\mapsto\log\max(1,x)\) is Lipschitz with constant one on the nonnegative axis.
The statement does not require the original points \(z_i\) to be algebraic or distinct.

<a id="interpolation"></a>
## Recovering each multiplicity over its own field

All implicit constants below are absolute and independent of \(C\ge1\).
Write \(B=H+r+\log(2n)\).
Then \(|\xi_i|\le3\), and with \(S_j=\sum_i\xi_i^j\) we have
\[
          |t_j-S_j|\le(1+n j 3^{j-1}) e^{-E}
                      \le \exp(-E+O(rB))\qquad (1\le j\le M).          \tag{4}
\]
This follows from the difference of the two \(j\)-th powers and \(M=O(rB)\).

Let \(D\) be the primitive product of the distinct primitive irreducible factors of \(Q\) other than \(X\), with positive leading coefficients.
By [Gauss's lemma](../audits/literature/Hun74/readme.md#primitive-products) and additivity, \(D\in\mathbb Z[X]\) is squarefree with no zero root and \(m(D)\le H\), using nonnegativity on every nonzero integer factor.
If \(D=1\), every \(\xi_i=0\), and (4) makes every \(t_j\) zero when \(C\) is large, proving the result.
Otherwise let \(s=\deg D\le r\), \(\Omega\) be its full set of roots and \(n_\beta=\#\{i:\xi_i=\beta\}\) for \(\beta\in\Omega\).
Thus \(S_j=\sum_{\beta\in\Omega}n_\beta\beta^j\) for \(j\ge1\).
Use the coefficient length \(\ell(F)\), the sum of absolute coefficients.
By expanding the product on the roots,
\[
                 \ell(D)\le 2^s\exp m(D)\le 2^s e^H .
\]

Define integer polynomials \(d_0(Y),\ldots,d_{s-1}(Y)\) by
\[
           \frac{D(X)-D(Y)}{X-Y}=\sum_{i=0}^{s-1}d_i(Y)X^i .
\]
Each has degree at most \(s-1\) and length at most \(\ell(D)\), by expanding each monomial difference.
For any \(\beta\in\Omega\), that quotient at \(Y=\beta\) takes the value \(D'(\beta)\) at \(X=\beta\) and zero at the other nodes, as in [Lagrange interpolation](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012).
It follows that
\[
                \sum_{i=0}^{s-1}d_i(\beta) S_{i+1}
                             = n_\beta \beta D'(\beta).
\]
For each integer \(0\le a\le n\), form
\[
              V_a(Y)=\sum_{i=0}^{s-1}d_i(Y)t_{i+1}-aY D'(Y).
\]
Then \(\deg V_a\le s\) when nonzero and \(\ell(V_a)\le\exp(O(B))\), since \(|t_j|\le 1+n2^j\) for \(j\le s\).
Each \(\beta\in\Omega\) has \(\log^+|\beta|\le H\).
Thus (4) gives
\[
              |V_{n_\beta}(\beta)|\le \exp(-E+O(rB)) .               \tag{5}
\]

Let \(F\) be the primitive irreducible polynomial of \(\beta\) with positive leading coefficient \(a_F\).
If \(V=V_{n_\beta}\) does not vanish at \(\beta\), the absolute [resultant](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) is a positive integer.
Here one can use the determinant of the Sylvester matrix with integer entries.
In the product formula for that determinant the factor of \(V(\beta)\) is bounded by
\[
    a_F^{\deg V}\prod_{F(\gamma)=0,\ \gamma\ne\beta}|V(\gamma)|
             \le \ell(V)^{\deg F-1}\exp\big((\deg V)m(F)\big)
             \le\exp(O(rB)).
\]
In fact each evaluation is bounded by the coefficient length times \(\max(1,|\gamma|)^{\deg V}\), and \(m(F)\le H\).
With \(C\) large this contradicts (5).
Consequently
\[
                         V_{n_\beta}(\beta)=0\qquad(\beta\in\Omega).   \tag{6}
\]
If \(\gamma\) is conjugate to \(\beta\), integer coefficients give \(V_{n_\beta}(\gamma)=0\).
Subtracting (6) at \(\gamma\) shows \(n_\gamma=n_\beta\), since \(\gamma D'(\gamma)\ne0\).
This also applies to a conjugate that was initially assigned multiplicity zero.

<a id="continuation"></a>
## Recovering the integer moments beyond the first nodes

Subtract from (6) the interpolation identity using \(S_j\).
This gives
\[
           \sum_{i=0}^{s-1} d_i(\beta)(t_{i+1}-S_{i+1})=0
                                      \qquad(\beta\in\Omega).
\]
The polynomials \(D(X)/(X-\beta)\) for \(\beta\in\Omega\) are independent, as seen by evaluating at each node separately.
Their coefficient rows therefore give an invertible matrix.
It follows that \(t_j=S_j\) through \(s\), even in the presence of roots of \(Q\) not used by the list.

Write \(D(X)=\sum_{k=0}^s D_k X^k\).
For \(1\le j\le M-s\), we have \(\sum_k D_k S_{j+k}=0\) by evaluating \(D\) at the nonzero nodes.
The integer \(\sum_k D_k t_{j+k}\) has modulus at most \(\ell(D)\exp(-E+O(rB))<1\) by (4).
Thus the \(t_j\) satisfy the same relation through the required range.
Since \(D_s\ne0\), forward induction from the first \(s\) values proves equality for all \(1\le j\le M\).

<a id="powers"></a>
## Excluding nonintegral conjugate classes

Let \(\Omega_+\subset\Omega\) consist of the nodes with positive multiplicity, and put \(b=|\Omega_+|\).
If \(b=0\) the product in (2) is \(X^n\) and the result follows.
Otherwise (6) and conjugacy give a primitive polynomial
\[
                     F(X)=a\prod_{\beta\in\Omega_+}(X-\beta)
                                      \quad\text{in }\mathbb Z[X]
\]
with \(a>0\), by taking the product of the selected primitive irreducible factors.
We still need \(a=1\).

Take \(u=M-2b\) and for \(j=0,u\) form the \(b\)-by-\(b\) matrices
\[
           B_j=(t_{1+j+i+k})_{0\le i,k<b}
              =V\operatorname{diag}(n_\beta\beta^{1+j})V^{\mathsf T},
                  \qquad V_{i,\beta}=\beta^i\quad(\beta\in\Omega_+).
\]
Here the index is at most \(M-1\).
The matrices have integer entries, \(V\) is invertible by the Vandermonde determinant, and every \(n_\beta\beta\ne0\) on this set.
Consequently
\[
       0\ne\det B_0,\qquad
       \det(Y B_0-B_u)=\det B_0\prod_{\beta\in\Omega_+}(Y-\beta^u)
                                               \quad\text{in }\mathbb Z[Y].
\]
The [primitive powering argument](Yin_C_G1004_v2.md#shift) applied to \(F\) gives that \(a^u\prod_\beta(Y-\beta^u)\) is primitive integral.
That step uses only the integer polynomial \(F\), its primitivity and the positive integer \(u\).
It follows by taking the determinant of multiplication by \(F(X)\) modulo \(X^u-Y\), which remains nonzero modulo every prime over the rational function field in \(Y\).
It does not require distinct powered values or a fixed bound on \(b\).
Thus \(a^u\mid\det B_0\).

On the other hand \(|\det B_0|\le b!(n3^{2b})^b\) using \(S_j=t_j\) and the moduli of the chosen nodes.
Its logarithm is at most
\[
            b\log b+b\log n+2b^2\log 3
                   \le 5r(r+\log(2n)) < u\log2 .
\]
This forces \(a=1\).
Each selected primitive irreducible factor is therefore monic, and (6) permits using its common positive multiplicity.
Restoring the zeros at the origin gives precisely the integral polynomial in (2).

The proof uses the bounds on the degree and measure of the same polynomial \(Q\) which supplies all the approximations.
Without such a choice, near-integrality of the power sums alone has not been used to construct an integral polynomial.

## Assessment history

### Decision recover-nearby-points

| Field | Value |
| --- | --- |
| date | 2026-12-30T23:15 |
| status | proved |
| reason | I adopt (1)–(6) after R2978. I checked the error dependence on all three input bounds, the evaluation at a single conjugate, unused nodes, the continuation of the integer moments and the last shifted determinant. The positive shift detects the leading coefficient without a fixed bound on the number of nodes. The result requires the simultaneous approximations from the indicated common polynomial. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1006 v1](#statement) | Full integral recovery at the selected algebraic points from approximate integer power sums and a common bounded degree and measure input. |
| argument | [Multiplicity](#interpolation) | Recovering the integer assigned to every conjugate. |
| argument | [Moment identities](#continuation) | The exact identities through the requested length. |
| argument | [Denominator](#powers) | Forcing monicity by comparing the primitive powered determinant with the initial Hankel determinant. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Primitive irreducible factors. |
| dependency | [Nat26](../audits/literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Interpolation on distinct nodes. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | Leading coefficient convention for the resultant. |
| dependency | [C1004 v2](Yin_C_G1004_v2.md#shift) | Primitive powering argument for each fixed input with variable degree. |
| review | [R2978](../audits/reviews/Yin_R_G2978_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-recover-nearby-points)
