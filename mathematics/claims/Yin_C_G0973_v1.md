---
author: Yin
---

# Short integral endomorphisms of a lattice carrying a degree record

On 29 December 2026 UTC I tested this approach in draft D172 as a strategy delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
Can a change of lattice, a nonnormal operator or the addition of a finite order action make an inexpensive integral perturbation available?
The main researcher added a comparison using continuous random coefficients to keep the multiplicative constant one in the lower bound.

<a id="test"></a>
## A test allowing all ranks and extra roots of unity

Let \(P\) be a monic irreducible integer polynomial with \(|P(0)|=1\) and \(\mu=m(P)>0\).
Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure), natural logarithms and probability arclength \(\nu\).
Write
\[
 H(D,Q)=\int\log\max(|D|,|Q|)\,d\nu,\qquad
 h_*(P)=\inf_{C,Q} H(PC,Q),
\]
where \(C\) is any monic product of cyclotomic polynomials, including 1, and \(Q\in\mathbb Z[z]\) satisfies \(P\nmid Q\).
The [bound in C147 v290, (3)](Yin_C_G0147_v290.md#partners), checked in [R2519](../audits/reviews/Yin_R_G2519_v1.md#finding), gives \(h_*(P)\ge c\log(1/\mu)-1\) with an absolute \(c>0\).
Indeed the negative orders of \(Q/(PC)\) at nontorsion points select precisely \(P\).

Let \(A,T\) be endomorphisms of the same Euclidean lattice \(L\) with
\[
 D(z)=\det(zI-A)=PC,\qquad R_T(z)=\operatorname{tr}(\operatorname{adj}(zI-A)T).
\]
Require \(P\nmid R_T\).
Equivalently \(\operatorname{tr}(\Pi_x T)\ne0\) for a root \(x\) of \(P\), since the spectral projection \(\Pi_x\) at that simple eigenvalue satisfies \(\operatorname{adj}(xI-A)=D'(x)\Pi_x\).
Define
\[
 E(A)=\sum_j\log^+s_j(A),\quad b=\|T\|_1=\sum_j s_j(T),\qquad
 J(P)=\inf_{L,A,T,C}\big(E(A)+\log(1+b)\big)
\]
using singular values for the same metric and all data above.
Then
\[
                 \frac{h_*(P)-\log 2}{144}\le J(P)\le 2h_*(P)+2\log 3.       \tag{1}
\]
The right side only needs a rank one \(T\).
We also have
\[
           h_*(P)\le J(P)+100\log2 .                                \tag{1a}
\]
The lower estimate for rank one improves to \(h_*(P)\le E(A)+\log(1+b)\).

<a id="lower"></a>
## Averaging real perturbations to obtain an integral polynomial

We adapt the [determinant slices of C926 v51](Yin_C_G0926_v51.md#proof) to the constant and linear coefficients.
For a real rank one map \(S=v\ell\) on the space of \(L\), the determinant of \(zI-A-tS\) equals \(D-tR_S\).
Averaging its logarithmic modulus first on \(|t|=1\) gives \(\log\max(|D|,|R_S|)\) almost everywhere.
The positive part is bounded and the mean in \(z\) for each \(t\) is nonnegative by monicity, giving absolute integrability.
For \(|t|=1\) each positive exterior power of \(A+tS\) has norm at most
\[
      \|\wedge^j A\|+\|v\|\|\ell\|\|\wedge^{j-1}A\|
                   \le e^{E(A)}(1+\|S\|_1).
\]
Indeed the linear term contracts by \(\ell\), acts by \(\wedge^{j-1} A\) and wedges with \(tv\), with higher terms zero.
Contraction and exterior multiplication have the respective vector norms as upper bounds by choosing an adapted orthonormal basis for each.
The product of the moduli of all eigenvalues outside the unit disk is bounded by the maximum exterior norm by triangularization, with the empty product allowed.
Thus
\[
        \mu+\int\log^+|R_S/D|\,d\nu\le E(A)+\log(1+\|S\|_1).             \tag{2}
\]
Here \(\log^+0=0\).
For \(S=T\) of rank one this proves the asserted lower bound.

Write \(T=\sum_{i=1}^r s_i u_i w_i^*\) in a real singular value decomposition with positive \(s_i\).
Take independent uniform signs \(\epsilon_i\) and put
\[
 S=\left(\sum_i\epsilon_i\sqrt{s_i}\,u_i\right)
   \left(\sum_i\epsilon_i\sqrt{s_i}\,w_i\right)^* .
\]
Then \(\mathbb ES=T\) and \(\|S\|_1=b\) identically.
For each fixed \(z\) the random variable \(X=R_S(z)\) is a complex polynomial of degree at most two in the signs, with mean \(R_T(z)\).
We give a direct fourth moment proof of the case of [Boolean hypercontractivity](../audits/literature/ODo07/readme.md#boolean-hypercontractivity-attribution) that we use.
For real functions the corresponding Walsh multiplier bound from \(L^2\) to \(L^4\) is dual to the recorded case \(p=4/3,\ \rho=1/\sqrt3\), since the multiplier is self-adjoint.
Applying it to coefficients \(3^{|I|/2}a_I\) gives the real instance of the inequality below.
For a multilinear polynomial \(f=\sum_I a_I\prod_{i\in I}\epsilon_i\) one has
\[
       (\mathbb E|f|^4)^{1/2}\le\sum_I 3^{|I|}|a_I|^2.
\]
Indeed writing \(f=g+\epsilon_r h\), the last sign average of \(|f|^4\) is bounded by \((|g|^2+3|h|^2)^2\) by expansion.
The triangle inequality in \(L^2\) gives induction from constants.
Consequently \(\mathbb E|X|^4\le81(\mathbb E|X|^2)^2\) by orthogonality.
On \(|X|<|R_T(z)|/2\) at most a quarter of the second moment is spent.
Cauchy–Schwarz on the complement gives probability at least \(1/144\) there, also valid when \(X\) is identically zero.
Therefore
\[
       \log^+|R_T/D|\le\log 2+144\,\mathbb E\log^+|R_S/D|
\]
away from the zeros of \(D\).
Integration and (2) give \(H(D,R_T)\le\log2+144(E(A)+\log(1+b))\).
Only \(R_T\) needs integrality, which follows in a lattice basis.

<a id="continuous"></a>
## A loss independent of the height

The factor 144 in front of the cost can be removed at the expense of an additive constant.
Replace the signs in \(S\) by independent real standard Gaussians \(g_i\), obtaining \(S(g)\).
Now \(\mathbb E S(g)=T\) and \(\mathbb E\|S(g)\|_1=\mathbb E\sum_i s_i g_i^2=b\).
Thus the mean of the right side of (2) is at most \(E(A)+\log(1+b)\), by concavity.

Fix \(z\) away from the zeros of \(D\) and let \(X(g)=R_{S(g)}(z)/D(z)\).
This is a complex homogeneous quadratic in \(g\).
For a real homogeneous quadratic \(Y(g)\), orthogonal diagonalization gives a sum \(\sum_i\lambda_i g_i^2\) in law.
Here we use the density proportional to \(\exp(-\|g\|^2/2)\), which is invariant under orthogonal changes of variable.
A single \(g_i^2-1\) has mean zero, second moment 2 and fourth moment 60, by integration by parts giving the even moments \(1,1,3,15,105\) of \(g_i\) through order eight.
Consequently
\[
  \mathbb E(Y-\mathbb EY)^4
   =60\sum_i\lambda_i^4+24\sum_{i<j}\lambda_i^2\lambda_j^2
   \le15\big(2\sum_i\lambda_i^2\big)^2.
\]
By the triangle and Cauchy–Schwarz inequalities
\[
  \|Y\|_4\le|\mathbb EY|+15^{1/4}\|Y-\mathbb EY\|_2
            \le\sqrt{1+\sqrt{15}}\|Y\|_2.
\]
Applying the triangle inequality to the sum of squares of the real and imaginary parts gives \(\mathbb E|X|^4\le25(\mathbb E|X|^2)^2\).
The same second moment argument as above now gives
\[
            \Pr\big(|X|\ge|\mathbb EX|/2\big)\ge 9/400.
\]

Put \(L(g)=\log^+|X(g)|\) and take an independent copy \(h\) of \(g\).
For fixed \(g,h\) the function of \(\theta\)
\[
                 X(g\cos\theta+h\sin\theta)
\]
is a Laurent polynomial in \(e^{2i\theta}\) with exponents between \(-1\) and 1.
After multiplication by \(e^{2i\theta}\) its degree is at most two.
The root formula bounds the supremum of its modulus on the circle by four times its multiplicative Mahler measure, by bounding each factor separately.
Consequently
\[
 \int_0^{2\pi}L(g\cos\theta+h\sin\theta)\frac{d\theta}{2\pi}
                    \ge\max(L(g),L(h))-2\log2.
\]
This holds also for the zero polynomial.
Averaging and using invariance of the joint density of \(g,h\) under this rotation gives
\[
                    \mathbb E(L(h)-L(g))_+\le2\log2.
\]
All expectations here are finite since \(X\) is a polynomial in the Gaussians.
With probability at least \(9/400\) in \(h\) we have \(L(h)\ge\log^+|\mathbb EX|-\log2\).
Averaging over this event and over the independent \(g\) yields
\[
           \log^+|R_T/D|=\log^+|\mathbb EX|
              \le \mathbb E L(g)+(1+800/9)\log2 .
\]
Indeed the positive part is at least the difference, and if the resulting difference of means is negative the bound already holds.
Integrate in \(z\), interchanging the nonnegative \(L\) with the Gaussian average, then use (2).
It follows that \(H(D,R_T)\le E(A)+\log(1+b)+100\log2\), which proves (1a) by taking the infimum.

<a id="upper"></a>
## Constructing a metric from a partner

For any admissible \(C,Q\), divide out their monic greatest common divisor, preserving the joint height because the divisor has logarithmic measure zero.
Multiply the remaining \(C\) by \(z^k+1\) for a power of two \(k>\deg Q\), using the reduced \(Q\).
This factor is cyclotomic since its roots are precisely the primitive roots of unity of order \(2k\).
Its translate by one reduces to \(z^k\) modulo two and has constant coefficient two, so any factorization into two monic nonconstant integer polynomials would make the constant coefficient divisible by four.
Write \(D\) for the new product with \(P\) and \(H=H(D,Q)\).
Now \(D,Q\) are coprime, \(n=\deg D>\deg Q\) and \(H\) is at most the initial joint height plus \(\log2\).
Use the lattice of integral polynomials \(f\) of degree less than \(n\), with metric
\[
           \|f\|^2=\int |f|^2 W^{-2}\,d\nu,\qquad W=\max(|D|,|Q|).
\]
The weight is continuous and strictly positive.
Let \(\ell(f)=[z^{n-1}]f\), \(Af=zf-\ell(f)D\), \(Tf=\ell(f)Q\).
These are integral maps and \(A+tT\) is the companion of \(D-tQ\), so \(R_T=Q\).
The leading coefficient bound in the root formula and concavity of the logarithm give \(\|\ell\|\le e^H\).
Both \(D\) and \(Q\) have weighted norm at most one using the same integral on all polynomials.
Hence \(\|T\|_1\le e^H\) and \(\|A\|\le1+e^H\).
On \(\ker\ell\) the operator \(A\) preserves the norm, so at most one singular value exceeds one by dimension.
This gives \(E(A)+\log(1+b)\le2\log(1+e^H)\), proving (1).

<a id="lattice"></a>
## What a single irreducible action forces

With \(C=1\) every nonzero integral rank one map \(v\ell\) qualifies.
Take \(v\) generating its image lattice, so \(\ell\) is integral on \(L\).
The vectors \(A^jv\) span by irreducibility, so some \(\ell A^jv\) is nonzero.
These scalar values occur as the coefficients of \(R_{v\ell}/D=\ell(zI-A)^{-1}v\) at infinity, and the numerator has smaller degree than \(P\).
For each fixed \(L\) one has
\[
 \min_{0\ne T\in\operatorname{End}(L)}\|T\|_1
            =\lambda_1(L)\lambda_1(L^*),
\]
where \(\lambda_1\) is shortest nonzero length and \(L^*\) is the dual.
Indeed write a rank \(r\) map using a basis of \(T(L)\) as columns and its coordinate functionals as rows.
The rows generate a rank \(r\) sublattice of \(L^*\).
The product of positive singular values equals the product of the two covolumes by taking the top nonzero exterior power.
By [Minkowski's bound](../audits/literature/Hen02/Yin_U001.md#minima) in each span, the product is at least \((\lambda_1(L)\lambda_1(L^*)/r)^r\).
The arithmetic mean bound proves one direction, and a shortest pair gives equality.
Thus (2) forces \(E(A)+\log(1+\|T\|_1)\ge h_*(P)\) even for a nonzero map with zero spectral traces when \(C=1\).
With extra factors an endomorphism confined to an orthogonal integral cyclotomic summand could have norm one.

<a id="decision"></a>
## Consequence for allocation

The [strict records of C933 v35](Yin_C_G0933_v35.md#records) meet these hypotheses below the stated threshold, with no bound on the number of exterior roots.
The [Toeplitz test in C926 v53](Yin_C_G0926_v53.md#toeplitz) compares prescribed reciprocal spectra of the same degree.
Here an arbitrary integral partner is realized by one lattice action and a rank one map.
The perturbation need not be an [isometry as in S39](../strategies/Yin_S_G0039.md#mechanism) and the test requires no relation between three small polynomials or overlap with earlier record fields.
But (1) shows that the cost has the same order up to additive constants as the [joint height in S48](../strategies/Yin_S_G0048.md#sumsets) with arbitrary cyclotomic factors allowed on the input.
Using Minkowski on the two lattices gives a dimension bound for the product, leaving a logarithmic degree cost.
I would defer this route until an arithmetic construction on every shrinking record sequence supplies a subsequence with \(E(A)+\log(1+b)=o(\log(1/\mu))\), or a new estimate on that same metric and lattice.
Such a construction would contradict (1) and the lower bound on \(h_*(P)\).
The test supplies no such upper estimate and leaves the unrestricted gap open.

## Assessment history

### Decision endomorphisms

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:31 |
| status | proved |
| reason | I accept the comparison in both directions. The Gaussian rotation gives the additive loss in (1a) for arbitrary rank, and the companion lattice realizes the reverse estimate after cyclotomic padding. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Test](#test) | Both infima, admissibility, simple spectral projections, (1), (1a) and the rank one refinement. |
| argument | [Rank one slices and signs](#lower) | Every real rank one map in (2), complex moments, integrability and the all-rank factor 144. |
| argument | [Gaussian comparison](#continuous) | Uniform fourth moment, independent rotations, zero slices, expectation and integration in (1a). |
| argument | [Partner construction](#upper) | Every admissible pair, removal of common factors, degree enlargement, metric, companion and upper constant. |
| argument | [Lattice minimum](#lattice) | Irreducible cyclicity, all ranks, both covolumes, attainment and the extra summand exception. |
| argument | [Consequence](#decision) | Scope of comparisons, dimension estimate and quantifiers of the conditional obstruction. |
| dependency | [C147 v290](Yin_C_G0147_v290.md#partners) | Equation (3) for all allowed integer pairs with the negative order selector. |
| dependency | [C926 v51](Yin_C_G0926_v51.md#proof) | Determinant slices, exterior products and logarithmic integrability as a method. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Equation (9), attainment, strict decreases, irreducibility and unit constant term below the threshold. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, total logarithmic measure, root formula and circle zeros. |
| dependency | [Hen02](../audits/literature/Hen02/Yin_U001.md#minima) | Theorem 1.3 on preprint page 2 for Euclidean balls in each span and the inscribed cube estimate. |
| dependency | [Bel17](../audits/literature/Bel17/Yin_U001.md#bel17-u001) | Primitive roots and the integral irreducible cyclotomic factors on pages 3 and 6–7. |
| review | [R2636](../audits/reviews/Yin_R_G2636_v1.md#finding) | Isolated independent review of the determinant, signs, Gaussian average, companion metric, unrestricted rank, lattice minimum and limitations. |

## Current assessment

[Selected decision](#decision-endomorphisms)
