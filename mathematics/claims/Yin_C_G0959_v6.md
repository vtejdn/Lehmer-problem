---
author: Yin
---

# Four powers on the negative directions and the unrestricted infimum

<a id="origin"></a>
## Recovering the whole measure

On 28 December 2026 UTC I investigated [the several-root test in S41](../strategies/Yin_S_G0041.md#several) for Sheng Yin under [the continuation decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the joint problem](../tasks/Yin_T_G0002_v1.md#contract).
The sharp [single-pair presentation](Yin_C_G0959_v3.md#cost) uses the displacement of one negative vector.
For a complex expanding pair the argument of the eigenvalue matters even when its modulus is close to one.
I choose a power separately on each real invariant summand to make a preimage negative definite.
The [integral realizations with least negative index](Yin_C_G0959_v5.md#statement) then allow a test that retains the logarithms of all exterior moduli, with arbitrarily many exterior roots.

<a id="statement"></a>
## The finite test

Take an integral unimodular matrix \(K\) of order \(n\), of either determinant sign.
Require
\[
  G=K+K^\top=\operatorname{diag}(G_+,-2I_r),\qquad G_+>0,\quad
  1\le r\le n/2,\qquad M=-K^{-1}K^\top .
\]
Thus \(M\) is integral and invertible over \(\mathbb Z\), \(G=K(I-M)\), and \(M^\top GM=G\) by [the identities in C959 v3](Yin_C_G0959_v3.md#splitting).
Use \(e_1,\ldots,e_r\) for the **last** \(r\) basis vectors.
For powers \(j_i\in\{1,2,3,4\}\) put
\[
 W=[(I+M)^{j_i}e_i]_{i=1}^r,\qquad
 D=-W^\top G W,\qquad L=-W^\top G M W .
\]
Here the notation for \(W\) lists its columns.
The two tests on integer matrices are
\[
  D>0,\qquad
  \operatorname{ind}_-\big(\operatorname{tr}(M^{a-b})\big)_{0\le a,b<n}=r.      \tag{1}
\]
The negative index \(\operatorname{ind}_-\) counts negative eigenvalues with multiplicity.
The second matrix is real symmetric by \(M^{-1}=G^{-1}M^\top G\).
It uses traces up to exponent \(n-1\).
The two smaller matrices \(D,L\) use the chosen columns and their images by one further step.
Define
\[
    C=D^{-1/2}L D^{-1/2},\qquad
    c=\sum_{i=1}^r\operatorname{arcosh}\sigma_i(C),
\]
where \(\sigma_i\) are the singular values and \(\operatorname{arcosh}\) is nonnegative.

* All the \(\sigma_i(C)\) are at least one.
  For every input passing (1), the characteristic polynomial has exactly \(r\) exterior roots, all simple, and
  \[
                   0<m(\chi_M)\le c .                                  \tag{2}
  \]
* For every monic irreducible reciprocal integer polynomial \(P\) of positive logarithmic measure with constant term one, take \(r\) equal to its number of exterior roots.
  There is a sequence passing (1) with
  \[
        \chi_M=P C_0 (z+1)^{4r},\qquad
        c\longrightarrow m(P),                                          \tag{3}
  \]
  where \(C_0=\Phi_2^b\) for \(0\le b\le4\) or \(C_0=\Phi_q\) for one odd prime \(q\).
  The sequence for each \(P\) can have fixed \(C_0,G_+\) and fixed \(j_i\), with all the \(K\) integrally congruent.
* The infimum of \(c\) in (1) equals the infimum of positive total logarithmic Mahler measures over all nonzero integer polynomials.
  In particular one may ask for a sequence passing (1) for which the sum of the nonnegative numbers \(\sqrt{\sigma_i(C)^2-1}\) tends to zero.
  Its existence is equivalent to failure of a uniform gap.

<a id="signature"></a>
## Certifying the exterior roots

In the [power sum criterion of Krein](../audits/literature/Kre33/Yin_U001.md#powers), apply the theorem to \(\chi_M\).
Its multiset of roots is stable under inversion and conjugation, and its power sums are \(\operatorname{tr}M^j\) also for negative \(j\), by triangularization.
The second test in (1) therefore gives exactly \(r\) distinct exterior roots.
Their number counted with multiplicity is at most \(r\), since the real expanding subspace is totally isotropic, as in [C959 v5](Yin_C_G0959_v5.md#index).
This proves simplicity.

The real expanding and contracting spaces have dimension \(r\) each.
Both are totally isotropic, and they pair nondegenerately.
Indeed an eigenvector at an exterior root \(\alpha\) pairs to zero with every generalized eigenspace except the one at \(1/\alpha\).
This follows by moving \((M-\beta I)^k\) across the pairing as \((M^{-1}-\beta I)^k\) with \(k\) sufficiently large.
The form is nondegenerate, so the pairing with the reciprocal eigenline is nonzero.
The sum of these spaces has signature \((r,r)\), leaving a positive definite invariant orthogonal complement.
In particular \(M\) is semisimple.

<a id="bound"></a>
## How the compression pays for all expansion

The columns of \(W D^{-1/2}\) are an orthonormal basis for \(-G\) on their span.
Use these columns first, followed by an orthonormal basis for \(G\) on the positive orthogonal complement.
Then \(M\) preserves \(\operatorname{diag}(-I_r,I_{n-r})\), and its upper left block is exactly \(C\).
The [hyperbolic cosine-sine decomposition in Higham](../audits/literature/Hig03/Yin_U001.md#compression) applies since \(n-r\ge r\).
It gives the lower bound one for the singular values of \(C\), and \(c\) is the sum of the positive logarithms of the singular values of \(M\) in these coordinates.
By [the exterior norm formula](Yin_C_G0926_v1.md#statement) this bounds the logarithm of the spectral radius on every exterior power.
The product of the expanding eigenvalues belongs to the spectrum on the \(r\)-th exterior power, proving (2).
This calculation applies to any real basis of the same negative space, since orthonormalizing two such bases changes \(C\) by orthogonal similarity.

A useful arithmetic consequence holds even if one replaces the columns by a basis of the saturated lattice in their span and recomputes \(D,L\).
Put \(t_i=\operatorname{arcosh}\sigma_i(C)\), \(h=\#\{i:t_i>0\}\).
Then \(h\ge1\), and
\[
       \det D\ \ge\
       \max\left\{ \frac1{\cosh c-1},
                          \left(\frac1{\sinh(c/h)}\right)^h\right\}.    \tag{4}
\]
Indeed \(1<|\det L|/\det D=\prod_i\cosh t_i\le\cosh c\), and both determinants are integers.
For the other bound the polynomial
\[
        \det\begin{pmatrix}D&L\\L^\top&(1+x)D\end{pmatrix}
              =(\det D)^2\prod_i(x-\sinh^2 t_i)
\]
has integral coefficients by its left side and the displayed factorization by the Schur complement.
Its first nonzero coefficient at zero has absolute value at least one.
Hence \(\det D\ge\prod_{t_i>0}(\sinh t_i)^{-1}\), which gives (4) by concavity of \(\log\sinh t\) on \(t>0\).
The number \(h\) is the rank of the part of \(M\) mapping the negative space into the positive complement by projection.
In fact the lower left block \(B\) in the orthonormal coordinates satisfies \(B^\top B=C^\top C-I\).

<a id="planes"></a>
## A negative space giving equality over the reals

For the polynomial \(P\) of (3), take an initial integral unimodular bilinear form \(K_0\) supplied by [C959 v5](Yin_C_G0959_v5.md#statement), with \(\chi_{M_0}=PC_0\) and negative index \(r\).
Here \(G_0=K_0+K_0^\top\) and \(M_0=-K_0^{-1}K_0^\top\).
The negative directions need not yet split off integrally.
The argument in [the signature calculation](#signature) applies, giving paired expanding and contracting spaces and a positive complement.

Choose a real basis on the expanding space separately for each real eigenvalue or pair of complex conjugate eigenvalues.
The matrix on a block of size \(p=1\) or \(2\) is \(A=\rho O\), where \(\rho>1\) and \(O\) is a sign or a two-dimensional rotation.
Choose the dual basis on the contracting space for the pairing of \(G_0\), so the contracting block is \(A^{-\top}=\rho^{-1}O\).
The form and operator on the combined block have matrices
\[
          \begin{pmatrix}0&I_p\\I_p&0\end{pmatrix},\qquad
          \operatorname{diag}(\rho O,\rho^{-1}O).
\]
Distinct combined blocks are mutually orthogonal.
The vectors \(v(u)=2^{-1/2}(u,-u)\) for \(u\) in the standard basis of \(\mathbb R^p\) form a negative orthonormal list.
In that basis the compression is \(\tfrac12(\rho+\rho^{-1})O\), with contribution \(p\log\rho\) to \(c\).
Thus the union of the lists spans a negative space giving exactly \(m(P)\).

<a id="powers"></a>
## Why four powers suffice

We need preimages of this list that are mutually orthogonal and negative.
Write \(\alpha\) for the real expanding eigenvalue or either member of a conjugate pair and put
\[
                       z=2+\alpha+\alpha^{-1}\ne0.
\]
There is a \(j\in\{1,2,3,4\}\) with \(\Re(z^{-j})>0\).
Indeed the five arguments of \(1,z,\ldots,z^4\) on the circle have two at circular distance at most \(2\pi/5\), including the case of coincidence.

On this combined block let \(x(u)=(I+M_0)^{-j}v(u)\).
The inverse exists on the block, irrespective of any eigenvalue \(-1\) on the complement.
By adjunction,
\[
 \begin{aligned}
  G_0(x(u),x(w))
     &=G_0\big(v(u),(2I+M_0+M_0^{-1})^{-j}v(w)\big)\\
     &=-\Re(z^{-j})\,u^\top w .
 \end{aligned}
\]
Indeed on the two halves of the block \(2I+M_0+M_0^{-1}\) acts by a matrix and its transpose, with the first matrix scalar \(z\) in the real case or complex multiplication by \(z\) up to conjugation in the rotation case.
The average of their inverse \(j\)-th powers is \(\Re(z^{-j})I\).
Write the resulting list across all blocks as \(x_i^*\) with its choices \(j_i\).
This list is negative and orthogonal for \(G_0\).

<a id="integral"></a>
## Splitting off the negative directions together

Approximate the \(x_i^*\) by rational vectors and apply Gram–Schmidt with the rational form \(G_0\), omitting length normalization.
The operations are continuous at the orthogonal list with strictly negative squares, and produce rational orthogonal negative vectors approaching that list.
Clear denominators separately to get integral vectors \(x_i\) with \(G_0(x_i,x_i)=-2m_i\), \(m_i\in\mathbb Z_{>0}\).
This uses evenness of \(G_0\), and the approximation of each direction remains valid after the separate scalings.

Adjoin exactly \(4r\) orthogonal copies of \([1]\) to \(K_0\), with four basis vectors \(f_{ia}\) for each \(i\).
The operator on them is \(-I\).
As in [the negative line construction](Yin_C_G0959_v3.md#splitting), choose integers \(a_{i1},\ldots,a_{i4}\) with sum of squares \(4m_i-1\).
For the enlarged symmetric form \(G\),
\[
         e_i=2x_i+\sum_{a=1}^4 a_{ia}f_{ia},\qquad
         G(e_i,e_h)=-2\,1_{i=h},\qquad G(e_i,y)\in2\mathbb Z
\]
for every lattice vector \(y\).
The integral functionals \(-G(e_i,\cdot)/2\) split off their span, leaving a positive definite integral lattice.
Taking a basis of that complement first gives \(K\) of the required shape.
These changes of basis preserve the integral congruence class of the enlarged bilinear form.
The positive Gram determinant is \(|\det G|/2^r\) and the rank is fixed for this \(P\).
The [reduced basis argument of C959 v3](Yin_C_G0959_v3.md#cost) therefore lets us fix \(G_+\) along a subsequence.

The filtered vectors \((I+M)^{j_i}e_i=2(I+M_0)^{j_i}x_i\) have lost every added component, since \(j_i\ge1\).
After separate rescalings they tend to the original \(v(u)\) in the fixed ambient space.
Thus \(D>0\) eventually, and the cost tends to \(m(P)\) by continuity of the normalized compression and its singular values.
The second test in (1) holds since \(\chi_M=PC_0(z+1)^{4r}\) has precisely the \(r\) distinct exterior roots of \(P\).
This proves (3).

<a id="scope"></a>
## The infimum and two boundary tests

The [reduction below the reciprocal threshold](Yin_C_G0958_v1.md#contract) gives the same infimum of positive logarithmic measures over the \(P\) of (3) as over the unrestricted contract.
Combining (2) and (3) proves the equality of infima.
Also
\[
             c=\sum_i t_i\le\sum_i\sinh t_i\le\sinh c
\]
by nonnegativity and the addition formula, so the two tests for convergence to zero agree even when \(r\) grows.
Both use the full sum.

For \(r=1\), negative entry \(-1\) and \(j_1=1\) in [the one-root construction](Yin_C_G0959_v1.md#construction), the [two displacement identities](Yin_C_G0959_v3.md#cost) give \(D=8(d+1)\) and \(L=D+4\ell\).
Thus the bound reads \(\lambda+\lambda^{-1}-2\le\ell/(d+1)\), consistent with the earlier exact error.
In a real block with \(\alpha<-1\), \(2+\alpha+\alpha^{-1}<0\), so using only the first power on that block would give a positive preimage for \(v(u)\).
This is why the construction allows different powers.

Without the second test, even strictly positive costs tending to zero can come from zero measure.
Let
\[
           A=\begin{pmatrix}1&-1\\0&1\end{pmatrix},
               \qquad K_0=\operatorname{diag}(-A,A).
\]
Its operator acts on both planes with characteristic polynomial \(z^2+z+1\).
The symmetric form is negative definite on the first plane and positive definite on the second.
For integers \(t>1\) take
\[
                 x_1=(t,0,1,0)^\top,\qquad x_2=(1,2,0,0)^\top .
\]
They are orthogonal with squares \(-2(t^2-1)\) and \(-6\).
Apply the [same integral splitting](#integral) with \(r=2\), eight added lines and \(j_1=j_2=1\).
After rescaling the first column by \(1/t\), the filtered spans tend to the first plane, since \(I+M_0\) is invertible there.
Thus \(D>0\) eventually and \(c\to0\).
Yet every filtered span projects onto a one-dimensional subspace of the second plane, which has no real invariant line.
It follows that the filtered span is not invariant, so the off-diagonal block in [the compression argument](#bound) is nonzero and \(c>0\).
All roots are on the circle.
The example fails the trace condition, as required.

The realization in (3) starts with the polynomial and can use unbounded entries of the integral basis changes.
It does not give a new sequence of positive measures tending to zero or a lower bound independent of the negative lattice determinant.

## Assessment history

### Decision four-powers

| Field | Value |
| --- | --- |
| date | 2026-12-28T09:15 |
| status | proved |
| reason | I accept the proof and the independent review of the clarified text. The trace condition supplies positivity and counts distinct exterior roots. The upper estimate uses all their moduli, and the negative basis construction approaches equality at each fixed input. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cost and realization](#statement) | Two integer tests, all exterior roots, sharp infimum and criterion with variable rank. |
| argument | [Power sums](#signature) | Distinct roots counted with their locations and simplicity outside the circle. |
| argument | [Compression](#bound) | Hyperbolic singular values, exterior powers and the determinant of a saturated negative lattice. |
| argument | [Negative space](#planes) | The exact real cost with both real and complex expanding pairs. |
| argument | [Inverse images](#powers) | Selection of one of four exponents on each block. |
| argument | [Integral directions](#integral) | Joint splitting by four added lines per negative direction and limiting cost. |
| argument | [Full range](#scope) | Infimum, changing rank, comparison in rank one and zero measure without the trace test. |
| dependency | [C959 v1](Yin_C_G0959_v1.md#construction) | Border equations for the one-dimensional comparison. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#splitting) | Bilinear identities and negative line splitting. |
| dependency | [C959 v3](Yin_C_G0959_v3.md#cost) | Displacements and finitely many reduced positive forms. |
| dependency | [C959 v5](Yin_C_G0959_v5.md#statement) | Integral realization with one copy and least negative index. |
| dependency | [C959 v5](Yin_C_G0959_v5.md#index) | Dimension bound for an expanding space. |
| dependency | [C926 v1](Yin_C_G0926_v1.md#statement) | Euclidean exterior norms. |
| dependency | [C958 v1](Yin_C_G0958_v1.md#contract) | Reduction of the infimum to irreducible reciprocal units. |
| support | [Kre33](../audits/literature/Kre33/Yin_U001.md#powers) | Negative index of the matrix of power sums. |
| support | [Hig03](../audits/literature/Hig03/Yin_U001.md#compression) | Singular values from a diagonal block. |
| review | [R2471](../audits/reviews/Yin_R_G2471_v1.md#finding) | Isolated independent review of the full criterion, arithmetic bounds, constructions and boundary tests. |

## Current assessment

[Selected decision](#decision-four-powers)
