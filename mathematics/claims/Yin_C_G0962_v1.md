---
author: Yin
---

# Integer squares below a positive reciprocal polynomial

<a id="question"></a>
## Which arithmetic condition does the pole bound need?

On 28 December 2026 UTC I investigated the [supply question](../strategies/Yin_S_G0042.md#supply) in working draft D90 as a delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
Let \(P=z^{-g}P_0\) be strictly positive on the unit circle, with \(P_0\in\mathbb Z[z]\) monic, irreducible, reciprocal of degree \(2g>0\) and \(P_0(0)=1\).
Can one find a nonzero \(A\in\mathbb Z[z,z^{-1}]\) with \(P_0\nmid A\) and \(|A|^2\le bP\) pointwise at a cost \(b\) bounded independently of the input?
The stronger test asks for an identity \(bP=\sum_j|A_j|^2\) with integral Laurent polynomials of arbitrary finite span and any finite number of rows.

Put \(\mu=m(P_0)>0\), the total logarithmic Mahler measure.
Given the single inequality, shift \(A\) by a monomial to obtain a polynomial and apply the [pole bound](Yin_C_G0147_v288.md#poles) to \(A^2/P_0\).
Its Taylor series at zero is integral and coprimality retains all the poles in the disk, of total weight \(\mu\) by reciprocity.
The function is continuous near the circle and has boundary modulus at most \(b\), so any \(H_*>\mu+\log^+ b\) suffices there.
Consequently \(b\ge(\log(1/\mu))^c\) for some absolute \(c>0\) when \(\mu\) is sufficiently small.
An exact decomposition of \(bP\) with \(b>0\) supplies such a row, since divisibility of all the rows by \(P_0\) would give \(P_0^2\mid bP\) in the Laurent ring.
Here \(b\) is an integer by the extremal coefficient.

The [quartic example](Yin_C_G0868_v6.md#doubled-quartic-minimum-rank) needs doubling and has a decomposition after doubling.
The [rational Gram construction](Yin_C_G0868_v6.md#finite-sos-feasibility-and-source-limits) gives an input-dependent integer multiplier for every strictly positive symbol.
The new obstruction below concerns arbitrary degrees and all bounded scalar multipliers.
It also applies to polynomial multipliers of bounded positive logarithmic integral.
The examples themselves have a single dominated integer square even at \(b=1\).

<a id="example"></a>
## Positive specializations with an irreducible numerator

Use the [Motzkin form](../audits/literature/AP09/readme.md#edition), Example 2.1, equation (3), for which the elementary verification is given below.
Put
\[
\begin{aligned}
 M(X,Y,Z)&=X^4Y^2+X^2Y^4+Z^6-3X^2Y^2Z^2,\\
 H(X,Y,Z)&=Z^8+2M(X,Y,Z)+2X^8 .
\end{aligned}
\]
The arithmetic-geometric mean inequality on the three positive-sign monomials gives \(M\ge0\) over the reals.
In each independent block of three circle variables \(u,v,w\), substitute
\[
 X=u+u^{-1}-1,\qquad Y=v+v^{-1},\qquad Z=w+w^{-1}.
\]
Write \(H_i\) for \(H\) on block \(i\) and define
\[
 F_1=H_1,\qquad
 F_r=\prod_{i=1}^r H_i+2\prod_{i=1}^r X_i^8\qquad(r\ge2).
\]
For a power of two \(n>16\) put \(a=(1,n,\ldots,n^{3r-1})\) and \(P(z)=F_r(z^a)\), in the indicated order of the variables.
On the circle, \(X_i=0\) would make \(u_i\) a primitive sixth root, while \(Z_i=0\) would make \(w_i=u_i^{n^2}\) a primitive fourth root.
These requirements are incompatible, so every \(H_i>0\) there.

The top exponent in each specialized \(H_i\) comes uniquely from \(Z_i^8\).
Thus \(g=8\sum_{i=1}^r n^{3i-1}\) and \(P_0=z^gP\) is monic reciprocal of degree \(2g\) with constant term one.
Modulo two it is
\[
             \prod_{i=1}^r (z^{2n^{3i-1}}+1)^8=(z+1)^{2g}.
\]
At \(z=1\) we have \((X_i,Y_i,Z_i)=(1,2,2)\) and \(H_i\equiv2\bmod4\).
It follows in both cases of the definition that \(P_0(1)\equiv2\bmod4\).
The [monic Eisenstein criterion](../audits/literature/Con26d/Yin_U001.md#con26d-u001) at two applied to \(P_0(z+1)\) proves irreducibility.

Write \(\ell\) for the sum of absolute coefficients, in any number of variables.
An absolute \(K>1\) satisfies \(\ell(P)\le\ell(F_r)\le K^r\) by submultiplicativity.
On the circle,
\[
                    P\ge 2^r\left|\prod_i X_i^4\right|^2.
\]
The displayed row has span less than \(2g\) and logarithmic measure zero since the \(X_i\) have only roots of unity after removing monomials.
By the [circle formula](../audits/literature/Den09/Yin_U001.md#mahler-measure) we get
\[
                 r\log2\le m(P_0)\le r\log K.                         \tag{1}
\]
The single-block family has bounded total logarithmic measure separated from zero.

<a id="lifting"></a>
## Lifting all exponent coincidences in an exact identity

Suppose \(0\ne T\in\mathbb Z[z,z^{-1}]\) and
\[
                     TP=\sum_j |A_j|^2,\qquad
                     A_j\in\mathbb Z[z,z^{-1}].                       \tag{2}
\]
Let \(s=\#\operatorname{supp}T\) and \(q=s+\sum_j\#\operatorname{supp}A_j\).
We claim
\[
                     n\le 20^{q+1}\qquad\text{or}\qquad s\ge2^r.    \tag{3}
\]

Assign one unknown exponent to every term of \(T\) and of the rows, collecting equal exponents within each polynomial first.
Let \(x\in\mathbb Z^q\) list their actual values.
Expand both sides of (2) before collecting, with a term \(c_\alpha z^{\alpha\cdot a}\) for each monomial of \(F_r\).
The exponents in this list are of the forms \(x_i+\alpha\cdot a\) and \(x_j-x_k\), with \(\|\alpha\|_\infty\le8\).
For every pair that agrees at the actual exponents, impose equality.
The resulting system is
\[
                                D x=B a,
\]
where \(D\) has integer rows of length at most four in the sum norm and \(B\) has integer entries of modulus at most sixteen.

If \(n>20^{q+1}\), every column of \(B\) lies in the rational column space of \(D\).
Indeed, for \(h=\operatorname{rank}D\), append \(Ba\) to any \(h\) independent columns and take any minor of size \(h+1\).
It vanishes and is a sum \(\sum_{j=0}^{3r-1} d_j n^j\) by linearity in the last column.
Each \(d_j\) is an integer of modulus at most \(20^{h+1}\) by the row bound and Hadamard's inequality.
Reduction modulo \(n\), followed by division by \(n\) and repetition, gives \(d_j=0\) for every \(j\).
This proves the assertion, including the case of full row rank.

Choose a rational matrix \(U\) with \(DU=B\), and set \(v=x-Ua\).
For \(\theta\in\mathbb R^{3r}\) and \(\psi\in\mathbb R\) replace each \(z^{x_k}\) by
\(\exp(i((U\theta)_k+v_k\psi))\).
Denote the corresponding finite exponential sums by \(\widetilde T,\widetilde A_j\).
Since \(Dv=0\), every required equality of exponents persists.
The original exponents are recovered at \((\theta,\psi)=(at,t)\), so distinct terms within each original polynomial remain distinct.
The cancellation in (2) gives the identity
\[
             \widetilde T(\theta,\psi)F_r(e^{i\theta})
                          =\sum_j |\widetilde A_j(\theta,\psi)|^2.   \tag{4}
\]
This step uses exact equality of the original Laurent polynomials.

<a id="singularity"></a>
## Vanishing forced on the multiplier

In any one block set the three angles to \((\pi/3,\pi/2,\pi/2)\).
Then \(X=Y=Z=0\) and the derivatives of the three real coordinate functions are nonzero.
Fix all other angles with \(H_i>0\) on the other blocks, and fix \(\psi\).
The first nonzero homogeneous Taylor term of \(F_r\) in the varying block is a positive multiple of \(M\) after an invertible linear change of coordinates.
The product of the eighth powers makes no contribution in degree six.

If \(\widetilde T\) had a nonzero value there, it would be positive by (4) and continuity from nearby points with \(F_r>0\).
In a sum of squares of real analytic functions, the first nonzero homogeneous term is the sum of the squares of the lowest nonzero homogeneous terms of minimal degree.
This follows by taking that degree in each function and observing that a sum of real polynomial squares cannot vanish identically unless all vanish.
Apply it to the real and imaginary parts on the right of (4).
It would express \(M\) as a sum of squares of real cubics.

In any such expression the coefficients of \(X^6,Y^6\) exclude \(X^3,Y^3\) from all cubics.
The coefficients of \(X^4Z^2,Y^4Z^2\) then exclude \(X^2Z,Y^2Z\).
Next the coefficients of \(X^2Z^4,Y^2Z^4\) exclude \(XZ^2,YZ^2\).
Among the remaining monomials \(X^2Y,XY^2,Z^3,XYZ\), only the square of \(XYZ\) contributes to \(X^2Y^2Z^2\), contradicting its coefficient \(-3\).
Hence \(\widetilde T\) vanishes on the selected block slice, for every choice of the other angles and of \(\psi\), by density and continuity.

For each block, group the frequencies of \(\widetilde T\) by all the coordinates outside that block, including the last coordinate belonging to \(\psi\).
Distinct remaining frequencies give independent exponentials, for example by clearing a common denominator and using Fourier orthogonality.
Thus no nonempty group can be a singleton, since the coefficient of a single term stays nonzero at the selected block angles.
It follows that there are at least \(2^r\) frequencies.
Indeed projection away from the first block loses a factor of at least two in cardinality and preserves the same property for each remaining block.
Iterating proves (3).

<a id="cost"></a>
## Scalar and polynomial multipliers

The constant Fourier coefficient of (2) is the sum of the squares of all row coefficients.
Hence
\[
          q\le s+[z^0](TP)\le (1+K^r)\ell(T).                        \tag{5}
\]
For \(r=1\) and \(T=b\) constant the second alternative of (3) fails.
Thus \(b\gg\log n\), or equivalently \(b\gg\log\deg P_0\) for large \(n\).
In particular there is no fixed doubling theorem even with arbitrary row degrees.

For general \(r\) take the power of two \(n\) so large that
\[
                     n>20^{1+(1+K^r)2^r}.
\]
Equations (3) and (5) imply \(\ell(T)\ge2^r\) for every integral multiplier in (2).
In fact, writing \(d\omega\) for normalized arclength, we have
\[
                    h(T)=\int\log^+|T|\,d\omega\gg\log r
                              \qquad(r\longrightarrow\infty).        \tag{6}
\]
To see this, represent \(T=U_0/V_0\) with nonzero integer polynomials of lengths at most
\(\exp\exp(C(1+h(T)))\) by the [short quotient bound](Yin_C_G0147_v203.md#estimate) applied after clearing a Laurent monomial in numerator and denominator together.
Multiplying (2) by \(|V_0|^2\) replaces \(T\) by \(U_0(z)V_0(z^{-1})\) and keeps all rows integral.
Its length is at least \(2^r\) and at most the product of those two bounds, proving (6).
This also rules out uniformly bounded \(h(D)\) for common integral polynomial denominators \(D\) in rational sums of squares for this family, by taking \(T=|D|^2\).

<a id="contrast"></a>
## What survives for one block?

The restriction to constant multipliers matters for the one-block example.
Put \(L=X^2+Y^2+Z^2\), \(A=X^3Y-XYZ^2\) and \(B=XY^3-XYZ^2\).
Expansion gives
\[
\begin{aligned}
 2LM={}&A^2+B^2+(A+B)^2+2(X^2Y^2-Z^4)^2\\
       &+2(X^2YZ-YZ^3)^2+2(XY^2Z-XZ^3)^2 .
\end{aligned}
\]
This verifies the multiplier mentioned after equation (3) in [Example 2.1](../audits/literature/AP09/readme.md#edition) with integral coefficients after doubling.
The remaining term \(L(Z^8+2X^8)\) is a product of sums of integer squares.
Consequently \(LH\) has an integral decomposition, with \(0<L\le17\) on every specialized circle.
This example separates the scalar obstruction from the more general question in (6).
By (1) neither family approaches zero total logarithmic measure, and both retain a single dominated square.
The obstruction concerns the proposed exact decomposition for general positive inputs.

## Assessment history

### Decision exact-squares

| Field | Value |
| --- | --- |
| date | 2026-12-28T11:20 |
| status | proved |
| reason | I accept the review of the single-square implication and the counterexamples to bounded multipliers for exact decompositions. The examples have measure bounded away from zero. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Question and test](#question) | Single integer square, necessity for exact decompositions and the lower bound with proof. Construction, irreducibility, positivity, measure and a dominated square. Constant and variable multipliers, including common denominators. |
| argument | [Family](#example) | Construction, irreducibility, positivity, measure and a dominated square. |
| argument | [Lifting](#lifting) | Returning a short integer identity to independent variables. |
| argument | [Singularity](#singularity) | Local obstruction and forced vanishing of the multiplier. |
| argument | [Cost](#cost) | Constant and variable multipliers, including common denominators, with proofs. |
| argument | [One block](#contrast) | Explicit integral decomposition after multiplication. |
| dependency | [C147 v288](Yin_C_G0147_v288.md#poles) | Bound with integral Taylor coefficients. |
| support | [C868 v6](Yin_C_G0868_v6.md#doubled-quartic-minimum-rank) | Earlier quartic comparison. |
| support | [C868 v6](Yin_C_G0868_v6.md#finite-sos-feasibility-and-source-limits) | Existence of an input-dependent multiplier. |
| support | [AP09](../audits/literature/AP09/readme.md#edition) | Motzkin polynomial and the one-block multiplier. |
| dependency | [Con26d](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Shifted Eisenstein criterion. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle and root formulas. |
| dependency | [C147 v203](Yin_C_G0147_v203.md#estimate) | Short quotient bound for an integral multiplier. |
| review | [R2491](../audits/reviews/Yin_R_G2491_v1.md#finding) | Isolated independent review of both families, the arithmetic implication, the comparisons and their sources. |

## Current assessment

[Selected decision](#decision-exact-squares)
