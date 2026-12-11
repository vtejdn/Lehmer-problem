---
author: Yin
---

# Review of the phase determinant, short translations and mixed pencils

At 2026-12-11T00:05 UTC a reviewing agent for Yin checked the first three sections of the candidate for G0147 v74 and at 2026-12-11T00:08 UTC checked the fourth section of the expanded fixed text.
The reviewer took no part in developing its proof and received the candidate without development discussion, author explanations or prior findings on this result.
The inspection covered the determinant, its equality and strictness assertions, divisibility, the two estimates for oscillation, the finite and distributed choices of mixed pencils, the irreducibility specialization, and the stated uses of the five direct references.

<a id="finding"></a>
## The determinant identity, the radial equality case, oscillation and circle roots

The identity (1) and bounds (3)–(5) hold with the stated constants, including for repeated interior roots.
For the square-power input, a common root would force the monic degree-\(d\) polynomial \(G\) to equal the irreducible \(F\), contradicting \(m(G)=2m(F)>m(F)\) even when the list of powered roots repeats.
On the unit circle \(z^{-d}(F^2+G^2)=|F|^2+|G|^2>0\), so the cited dyadic rate is \(L=\tfrac12(m(F^2+G^2)-\log2)\).
The \(d\) interior roots give the monic real factor \(O^*\), and the factorization \(F^2+G^2=K^2O^*O\) identifies the leading coefficient of \(O\) as \(\delta=2/K^2=e^{-2L}\).
The product of the interior root moduli is strictly less than one, and their product is nonzero.

### Two Gram determinants

Reciprocity makes \(F\overline G\) real on the circle, so \(|F+iG|=|F-iG|=K|O|\).
The two blocks of shifts of \(u,v\) therefore have identity Gram matrices, and \(\overline v u=h\) gives the cross block with index \(i-j\).
The determinant of their combined Gram matrix is \(\det(I-T^*T)\).
In the polynomial basis divided by \(O\), the determinant of the coefficient change has modulus \(K^{-2d}2^dR\) because the two rows at each shift undergo a linear change of determinant of modulus two.
The determinant is nonzero by coprimality, proving positive definiteness of the combined Gram matrix and its Schur complement.
Taking the squared modulus of the coefficient determinant gives \(\det H=e^{-4dL}R^2D_{2d}\).
The same change of rows and the common boundary modulus give precisely \(\log R\le 2dL\) from the cited Sylvester bound.

For \(j\ge d\), subtracting \(z^{j-d}O^*/O\) from \(z^j/O\) leaves a numerator of degree less than \(j\).
The proposed residual has norm one, and its inner product with each earlier vector vanishes by the zero constant coefficient of \(z^{j-k}/O\).
This gives \(D_{2d}=D_d\).
For distinct interior roots, the Cauchy Gram determinant of the geometric kernels has numerator \(\prod_{i<j}|\beta_i-\beta_j|^2\).
Evaluation of the reversed complementary products at the \(\bar\beta_i\) gives a diagonal determinant of modulus \(\prod_{i<j}|\beta_i-\beta_j|^2\).
Dividing by the evaluation Vandermonde leaves one Vandermonde factor in the change of basis, whose squared modulus cancels the numerator in the Gram determinant.
The denominators stay nonzero on a neighborhood of every fixed interior multiset, giving continuity through collisions.
Expanding the finite product of denominators by the logarithm series gives \(\log D_d=\sum_{k\ge1}|\sum_j\beta_j^k|^2/k\), with absolute convergence by the maximal interior modulus.
Substitution gives (1) including the factors of one half.

### Equality in the radial estimate and strict phase loss

For \(\deg p<d\), the product \((p/O)\overline B=z^{-d}p/\bar O\) has only strictly negative frequencies.
Thus evaluation at zero on this space is represented by \(1-\bar\delta B\), whose squared norm is \(1-\delta^2\).
At each of the first \(d\) Gram–Schmidt steps, reversing a monic numerator gives constant term one and leaves its boundary modulus unchanged.
The evaluation bound gives the lower bound \((1-\delta^2)^{-1}\) for each squared residual norm.
Equality in their product forces equality at the first step \(p=1\), so \(O-\delta O^*\) is constant.
Opposite real interior coefficients consequently satisfy \(o_j=\delta o_{d-j}=\delta^2o_j\) and vanish.
Conversely, \(O=1+\delta z^d\) makes the first \(d\) basis vectors orthogonal because the weight has period \(1/d\), and its geometric expansion gives squared norm \((1-\delta^2)^{-1}\) for each.
For the displayed quadratic example \(G-F=2X\) gives \(R=4\), while the constant and middle coefficients of \(F^2+G^2\) give \(\delta+\delta^{-1}=3\) and \(L=\log((1+\sqrt5)/2)\).

If \(\det H=1\), positivity and \(H\le I\) force \(T=0\).
For \(1\le k<d\) every index of \(\widehat h\) used in the coefficient of \(z^k\) in \(h(F-iG)\) then lies in \([1-d,d-1]\) and vanishes.
The equality to \(F+iG\) forces all interior coefficients of both real polynomials to vanish.
Their matching endpoints would imply \(F=G\), impossible for coprime polynomials of positive degree.
Thus the phase contribution is strictly positive.

### Arithmetic and a shift of length at most \(2/(cd)\)

There are \(d-|n|\) entries on each retained Toeplitz diagonal, giving \(d^{-1}\operatorname{tr}H=\Omega_d\) by Parseval.
This number is positive by definiteness and less than one because \(T\ne0\).
The determinant–trace inequality has equality precisely when \(T^*T\) is scalar.
Equation (2) and the radial inequality then give \(R^{2/d}\le e^{4L}\Omega_d(1-\delta^2)=(e^{4L}-1)\Omega_d\).
When \(G-F=\lambda J\) is integral coefficientwise after division by \(\lambda\), evaluation on the full root list gives the factor \(\lambda^d\) times an integer resultant.
The square-power congruence gives the advertised divisor two.
The cited Schur estimate is stated for a dyadic divisor in its source application.
Its coefficient argument extends to a general admissible \(\lambda\) because the normalized pencils have constant one and their difference is \(i(G-F)\).
Its first nonzero coefficient has modulus at least \(\lambda\), the sole divisibility input to that argument.

On \(L\le A\) it follows that \(0<c\le\Omega_d<1\).
The frequencies below \(cd/2\) contribute at most \(c/2\) to \(\Omega_d\), giving the first estimate in (5).
The Fejér average of the translation integral is \(2\Omega_d\).
For \(a/d<1/2\), integrating \(1/(4d\|s\|^2)\) on both tails gives at most \(1/(2a)\) of the probability mass, and for \(a/d\ge1/2\) the tail is empty.
Because the translation integral is at most four, \(a=2/c\) leaves weighted integral at least \(2\Omega_d-2/a\ge c\) on the indicated interval.
Its maximum there is at least \(c\).
Dropping terms from the weighted Parseval sum or retaining selected nonnegative terms in (1) gives the two partial-data tests.
For algebraic input, contour integration of \(h(z)z^{-n-1}\) uses only residues at algebraic poles strictly inside the circle, with the pole at zero included whenever present.
These are fixed-input restrictions, and a uniform upper bound on \(L\) on the prescribed interval remains open.

### Mixed pencils with distinct circle roots

For \((a,b)\ne(0,0)\), subtracting \((F-iG)(b-ia)\) from \((F+iG)(b+ia)\) gives \(2i(aF+bG)\).
The denominator of the phase never vanishes on the circle and the pencil is a nonzero polynomial because \(F,G\) are linearly independent.
Thus the preimages of \((b-ia)/(b+ia)\) are exactly the distinct circle roots to be counted, and there are at most \(d\).
Rounding the coordinates of a long real vector to \(0,1\bmod m\) changes each coordinate by a bounded amount.
The resulting projective directions are dense even after a finite list is excluded, and their images on the circle admit a finite mesh of maximal arc length less than \(\sqrt{c/2}\).

For the shift in (5), write \(E\) for the set where the squared chord is at least \(c/2\).
Its mean is at most \(c/2+4|E|\), hence \(|E|\ge c/8\).
A connected image avoiding all the mesh points lies in one complementary arc, which makes the chord between its endpoints shorter than \(\sqrt{c/2}\).
For either sign of the shift, the set of starting points whose segment passes a specified preimage has measure \(|s|\).
The union bound gives \(c/8\le |s|\sum_jN_j\), hence \(\max_jN_j\ge c^2d/(16J)\).
The same finite list works on an entire subsequence with a common upper bound for \(L\) and divisor two, proving the contrapositive for genuine mixed pencils.

If \(\ell\) is the length of the phase curve, integrating segment length over all starting points gives \(|s|\ell\).
Each chord is at most two, so the mean squared chord is at most \(2|s|\ell\), and \(\ell\ge c^2d/4\).
The phase is a nonconstant rational map analytic near the circle, so it has only finitely many critical points there.
Changing variables along the intervening monotone arcs gives mean preimage count \(\ell/(2\pi)\) with respect to uniform target angle.
Put \(u=c^2/(16\pi)\).
The mean count is at least \(2ud\), whereas it is at most \(ud+d\Pr(N\ge ud)\), giving the claimed fraction \(u\).

With modulus \(\operatorname{lcm}(2,m)\), the chosen mixed pencil has odd leading coefficient \(a+b\) and reduces coefficientwise to \(F\bmod2\).
Its positive content is odd, so dividing by that content leaves the same full-degree irreducible reduction.
Any factorization of the primitive part would retain both factor degrees modulo two because their leading coefficients are odd, contradicting that reduction.
The circle roots and reciprocity survive division, and pointwise Cauchy–Schwarz gives \(m(aF+bG)\le\log K+\tfrac12\log(a^2+b^2)\).
Subtracting the logarithm of the positive content and using \(L\le A\) proves the stated measure bound for the primitive irreducible polynomial, with its leading coefficient allowed to be nonunit.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Phase determinant](../../claims/Yin_C_G0147_v74.md#determinant) | Hypotheses, square-power applicability, the Gram and Sylvester changes of basis, positivity and (1)–(2). |
| [Finding](#finding) | [Covariance determinant](../../claims/Yin_C_G0147_v74.md#covariance) | Residuals, Cauchy determinant including repeated roots, sharp radial estimate and example, and strict phase loss. |
| [Finding](#finding) | [Short translations](../../claims/Yin_C_G0147_v74.md#phase) | Trace and its equality case, divisibility, frequency cutoff, both Fejér tails, selected coefficients and algebraic computation. |
| [Finding](#finding) | [Mixed directions](../../claims/Yin_C_G0147_v74.md#directions) | Admissible finite mesh, distinct circle roots in (6), real-direction distribution and constants, subsequence implication, mod-two irreducibility and primitive-part measure. |
| [Finding](#finding) | [Reciprocal spectral factor](../../claims/Yin_C_G0147_v72.md#minimum) | Interior roots, real reversal, \(K\) and \(\delta\). |
| [Finding](#finding) | [Dyadic rate](../../claims/Yin_C_G0147_v58.md#limit) | Identification of \(L\) with the original fixed-input rate. |
| [Finding](#finding) | [Sylvester bound](../../claims/Yin_C_G0345_v366.md#statement) | Degree and resultant normalizations for \(F+iG,F-iG\). |
| [Finding](#finding) | [Square-power congruence](../../claims/Yin_C_G0147_v56.md#gram) | Admissibility of the common coefficient divisor two. |
| [Finding](#finding) | [Schur coefficient estimate](../../claims/Yin_C_G0147_v61.md#factors) | Dyadic measure floor and applicability of the first-coefficient argument to an admissible divisor. |
