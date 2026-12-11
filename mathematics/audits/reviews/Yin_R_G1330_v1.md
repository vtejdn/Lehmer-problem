---
author: Yin
---

# Review of finite prediction for the circle weight of a powered pair

<a id="finding"></a>
## Finite sections, sharpness and the dyadic determinant condition

On 11 December 2026 at 00:13 UTC an agent for Yin independently reviewed the four sections of the candidate for G0147 v77.
The reviewer had no role in their development and received the candidate without its development discussion or prior conclusions about it.
The reviewer consulted the earlier G0147 v72 review as a table-format example and checked the mathematical inputs in the cited claims.

For complex coefficients the given convention makes the energy exactly \(v^*T_Nv\).
A nonzero nonnegative trigonometric polynomial has only finitely many circle zeros, so the energy is positive for each nonzero vector.
The proposed predictor has first coordinate one and its image under \(T_N\) is proportional to \(e_0\).
Orthogonality to perturbations with first coordinate zero gives uniqueness, and the complementary cofactor gives the ratio in (1).
At \(N=0\) this yields \(V=1\) and \(E_0=\int W\), as required by \(\Delta_{-1}=1\).
Rational real Fourier coefficients give a rational linear system with nonzero determinant, and coefficient autocorrelation gives the Fourier data of the specified sums of squares.

The normalized outer polynomial has constant term one, including when the weight vanishes on the circle, because each factor \(1-\beta z\) for \(|\beta|\le1\) has mean logarithm of its modulus equal to zero.
Parseval retains the squared constant coefficient one in \(OV\), giving the lower bound for every predictor.
Probability Haar measure bounds the minimum squared integral above by the minimum squared supremum norm.
For \(N\ge6d\), each polynomial \(v_k=f_k/(1-u)\) has constant one and degree at most \(k-2\).
With \(k=\lfloor N/d\rfloor+2\), the product has degree at most \(d\lfloor N/d\rfloor\le N\), and \(k\ge N/d+1\).
These inequalities include \(N=6d\), where the single-factor construction first applies with \(k=8\).
Multiplying by the outer polynomial restores the \(f_k\) factors, whose disk bounds apply also to interior \(\beta\) and to repeated factors.
Squaring costs the constant \(2C_1\) in the exponent.
For \(N<6d\), the bound \(4^d\) on the squared supremum norm of the outer polynomial is covered by choosing \(C\ge7\log4\).
For constant weights the empty product attains both minima with value \(K^2\) at every degree.
The finite-dimensional norm has compact bounded sublevel sets, and for even weights the conjugate-reflected predictor has the same weighted norm, so coefficient averaging preserves the bound and the constant term.
Thus (2) provides a single witness for both upper bounds, while (1) determines the minimizing vector for the integral.

For the repeated zero model, diagonal sign conjugation gives the positive-sign binomial entries in (3).
After rescaling each row, the entries are evaluations of the displayed polynomials of degree at most \(N\), including the zeros at both edges of the binomial range.
Translation of all the nodes by \(-d\) preserves the Vandermonde determinant, and at nodes \(0,\ldots,N\) the evaluation matrix is lower triangular.
Its diagonal product divided by the row factors is \(\prod_{i=0}^N i!(2d+i)!/(d+i)!^2\), since reversing the index preserves the product of the shifted factorials.
Successive ratios give (3) also at \(N=0\).
Direct integer determinants agreed with the formula for \(d=1,2,3,5,8\) and \(0\le N\le11\).
The logarithm of the ratio is at least \(\sum_{k=1}^d d/(N+k+d)\ge d^2/(N+2d)\).
For \(N/d\to\infty\), each logarithmic summand is \((d/N)(1+O(d/N))\) uniformly in \(k\).
Thus a fixed multiplicative bound forces degrees of order at least \(d^2\) as \(d\) grows, for both norms.
For fixed \(d,N\), the strictly positive rational radial approximations have geometric mean one, and their Toeplitz matrices converge entrywise to a matrix with positive complementary determinant.
Ratio continuity transfers the lower bound on the worst-case error to strictly positive rational weights.
The optimal degree order for the restricted irreducible powered pairs remains open.

For the powered pair, irreducibility, equal degrees and the strict change in Mahler measure give coprimality even with repetitions in the powered root list.
On the circle reciprocity gives \(W=z^{-d}(F^2+G^2)>0\), hence \(K^2=2e^{2L}\), and at \(N=d^2\) the exponent in (2) is bounded by \(C\).
In the quadratic example the sum of the squares of the two roots is \(3^2-2=7\), and \(2t^2-20t+58\) has central Fourier coefficient \(62\).
Exact matrix evaluation gave \(\Delta_0=62\), \(\Delta_1=3444\), \(\Delta_2=190080\), the normalized first inverse column \((1,100/287,23/287)^{\mathsf T}\), and its weighted energy \(15840/287\).

For \(b=\operatorname{lc}(G-F)\) the interpolation minimum yields \(K-2/K\ge |b|/\sqrt2\).
The function \(x-2/x\) is increasing on the positive axis.
At \(x=\sqrt{E_N}\ge K\) both sides of its lower bound are nonnegative, so squaring and clearing the positive determinant denominators gives (4), including \(N=0\).
For \(F=H_{[2^j]}\) the full-power coefficient congruence yields \(|b|\ge2^{j+1}\), since the monic polynomials differ and the divisibility covers every coefficient.
Solving the resulting quadratic in \(\sqrt{E_N/2}\) gives precisely the stated floor.
All Toeplitz entries are integer autocorrelations in this domain, so every determinant is a positive integer.
Under gap failure the fixed-interval construction preserves all power degrees and supplies \(j\to\infty\) in the same interval.
The seed degrees tend to infinity because bounded degree and bounded measure permit only finitely many monic integer polynomials.
The floor therefore contradicts any uniform upper bound on the determinant ratios there at \(N=d^2\).
Establishing that upper bound for an interval remains the mathematical condition in the final implication.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite prediction](../../claims/Yin_C_G0147_v77.md#determinant) | Toeplitz conventions, positivity, normalized inverse column, rationality and the degree-zero endpoint of (1). |
| [Finding](#finding) | [Uniform approximation](../../claims/Yin_C_G0147_v77.md#uniform) | Both norm inequalities, outer normalization, simultaneous witness, complete degree ranges, existence and real symmetrization in (2). |
| [Finding](#finding) | [Repeated zero](../../claims/Yin_C_G0147_v77.md#sharp) | Binomial determinant, asymptotic and uniform lower bounds for both norms, and transfer to strictly positive rational weights. |
| [Finding](#finding) | [Powered pair](../../claims/Yin_C_G0147_v77.md#powers) | Powered multiplicities, normalization, exact quadratic example, all-section determinant inequality, dyadic floor and conditional fixed-interval test. |
| [Finding](#finding) | [Toeplitz minimization](../../claims/Yin_C_F0006_v1.md#scalar-capacity-prediction) | Complementary principal minor and the minimizing constant-one predictor. |
| [Finding](#finding) | [Outer normalization](../../claims/Yin_C_F0006_v1.md#scalar-capacity-normalization) | Positive constant coefficient, disk parameters, and repeated circle zeros. |
| [Finding](#finding) | [Real prediction](../../claims/Yin_C_G0912_v10.md#prediction) | The constant-one convention and factor normalization at circle zeros. |
| [Finding](#finding) | [Single circle zero](../../claims/Yin_C_G0345_v627.md#circle-zero) | Degree, values at zero and one, and the closed-disk bound for each integer index at least eight. |
| [Finding](#finding) | [Paired minimum](../../claims/Yin_C_G0147_v72.md#minimum) | Positivity, reciprocity, and the relation among the minimum, geometric mean and rate. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0147_v72.md#digit) | Interpolation floor and its dyadic specialization. |
| [Finding](#finding) | [Full-power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Coefficientwise modulus at adjacent dyadic powers with their full multiplicities. |
| [Finding](#finding) | [Fixed interval](../../claims/Yin_C_G0147_v62.md#depth) | Divergent dyadic depth on all-power-degree-preserving minima in a specified positive interval under gap failure. |
