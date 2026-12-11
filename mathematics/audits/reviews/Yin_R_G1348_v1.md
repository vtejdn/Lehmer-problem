---
author: Yin
---

# Independent review of comparisons at distinct large primes

<a id="finding"></a>
## The first surviving coefficient and the density of exceptions

A separate agent acting for Sheng Yin examined the three sections prepared for G0147 v95 and the fixed inputs bound below on 2026-12-11 at 01:45 UTC.
The reviewer took no part in developing this argument and received the fixed material without development dialogue, author explanations or previous findings on it.
The weighted coefficient bound, the inverse estimate for distinct primes and both assertions in (4) hold with the stated uniformity.

For each constant-one polynomial, reflecting the exterior bases gives \(P_j=B_jO_j\), with the inner rational factor normalized at zero and of constant modulus \(e^{m(P_j)}\) on the circle.
Writing \(B=\prod_jB_j\), the coefficient of order \(g\) in \(Bz(\sum_jw_j\log P_j)'\) is \(gc\) by formal multiplication at zero.
After removing the factor \(g\), the \(j\)-th inner contribution is a convolution of the coefficients of \(B_j\) and \(\prod_{i\ne j}B_i\) with multiplier \(n/g\) for \(0\le n\le g\).
Its modulus is bounded by the product of their boundary \(L^2\) norms, exactly \(e^A\).
The real part of the normalized outer logarithm is \(h-\int h\) since the weights are real.
The reflected factors with bases on the circle have square-summable logarithmic coefficients, which also justifies the Fourier identity there.
In the outer contribution the coefficient of \(B\) at \(j<g\) has multiplier \(1-j/g\).
The resulting polynomial is the convolution of \(B\) with a nonnegative probability Fejér kernel, including the constant kernel for \(g=1\).
Its supremum is at most \(e^A\), giving the factor \(2e^A\) on the centered \(L^1\) norm.
These arguments leave the real weights entirely outside the exponential in (1).

The power congruence applies to the full root lists of every integral factor, and inversion of a constant-one denominator preserves the congruence of formal series.
The Euler exponents \(b_{i,n}\) of \(R_i\) are integers by successive cancellation, also for signed factors.
For \(p_i\nmid n\), all the divisors of \(n\) are coprime to \(p_i\), so the logarithmic derivative identity and induction give \(p_i\mid b_{i,n}\).
Consequently the combined Euler exponents are integral at indices coprime to \(Q\).
For any nonzero \(a\), clear the weights by \(Q\) and take the signed product over rotations corresponding to the factors of \(\mathcal D\).
The largest active prime, largest active row exponent and largest base modulus \(H>1\) are simultaneously necessary to attain \(H^{emp_i}\).
All contributions from the shared \(m\)-th power have smaller base modulus, and cyclotomic corrections have modulus one.
Among the terms attaining the maximum, equality between rotated powers from distinct original roots would give a root-of-unity quotient of those roots.
For a fixed root the subset rotations are distinct by reduction in each prime-order factor, and its repeated copies add with the same nonzero signed multiplicity.
An uncanceled factor therefore survives for any primitive rotations, giving a least nonzero logarithmic coefficient at some \(g\) coprime to \(Q\).
At coprime indices below \(g\), divisor induction kills the combined Euler exponents, so the coefficient at \(g\) is the negative of its integral, nonzero exponent.
One can now select each primitive rotation afresh, since powering by \(g\) permutes the primitive roots of its prime order, and obtain \(\lvert1-\zeta_i^g\rvert\ge1\) even at \(p_i=2\).

Grouping by time and rotation counts two polynomials at each position and costs a total unweighted measure of at most \(2^rWm\mu(1+\sum p_i)\).
The coefficients at the shared time \(m\) add before the absolute value is taken, producing \(\lvert\sum a_i/p_i\rvert Y_m\) in (3).
The remaining weights and centered norms cost at most the stated factors \(2^{r+2}\) and \(2^r\).
Thus \(c_0\) can be fixed independently of the denominators, the row, the correction, the degree and \(m\) for \(x\ge1\).
The hypotheses with \(\gamma\le1\) imply \(x\ge1\), as \(K\ge0\).
The grid side \(A_0\) is below every \(p_i\), so multiplication by \(Q\) and reduction modulo each \(p_i\) distinguishes all grid points.
The interval length divided by \((A_0+1)^r-1\) bounds the smallest strictly positive spacing by \(r/(uxA_0^{r-1})\).
For its difference vector the first sum in (3) is at most \(r\kappa/u<c_0/2\), giving (2) with the asserted parameter dependence.

For prime indices, fixing \(r\) with \(r-\beta(r-1)>D\) excludes \(r\) exceptions once \(X\) is sufficiently large.
For a divisor \(p\ge X^\delta\), take \(m=k/p\).
Uniformly in these \(m\), \(x=X/m\ge X^\delta/v\) ensures \(1+X^\beta\le\gamma x\) eventually when \(\delta>\beta\).
Choosing \(r\) with \(\delta r-\beta(r-1)>D+1\) contradicts \(Y_m\le mY_1\ll X^{D+1}\) if a single \(m\) supports \(r\) exceptions.
Counting pairs gives \(O(X^{1-\delta})\), including indices admitting several such factorizations.
At both endpoints \(bX\), for \(b=u,v\), the parameter \(\log(bX)/\log(X^\delta)\) tends to \(1/\delta\).
Subtracting the two smooth-number asymptotics, dividing by \((v-u)X+O(1)\), and then decreasing \(\delta\) to \(\beta\) yields the Dickman bound.
Division by the relative lower density \(a>0\) gives the conditional estimate, and the Dickman integral identity bounds \(\rho(t)\) by \(1/t\) for \(t\ge1\).
For the fixed-window certificate, its defining denominator gives \(A_q<q/(2\sigma(q))<1\).
Thus \(k_q=1\) suffices for the small \(q\), and \(A_qk_q\le q^2e^{-Wvq}<1\) for large \(q\) on the stated squarefree set.
Exclusion of finitely many primes followed by the summable tail of square divisors gives the positive product density, and every sufficiently large prime meets the same conditions.
The polynomial-cap subsequence argument gives the asserted growth of \(Y_1\) when a fixed positive fraction has uniformly subpolynomial output.
A finite list uses the union bound with fixed size and uniform caps, keeping each row and correction fixed along its orbit.

For the genuine dyadic row, the two inequalities for \(\log\cosh\) and the triangle inequality with mean \(k\mu\) give \(Y_k+2k\mu-\log2\le 2L_k\le Y_k+4k\mu\).
The lower prediction bound \(\log 2+2L_k\) then applies for every \(N\ge0\), including the first section with denominator one.
A degree-preserving reciprocal minimum satisfies the quotient restriction, since a torsion quotient of distinct conjugates would identify their powers at its order.
The descent input supplies such minima for a hypothetical sequence of positive measures tending to zero.
The conclusions about growth retain their stated hypotheses on the proportion of small outputs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Distinct prime comparisons](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Distinct prime comparisons](#finding) | [Weighted coefficient estimate](../../claims/Yin_C_G0147_v95.md#weighted) | Real weights, normalization, derivative convolution, boundary roots and Fejér constant. |
| [Distinct prime comparisons](#finding) | [Distinct prime inverse bound](../../claims/Yin_C_G0147_v95.md#primes) | Euler integrality at coprime indices, survival under angular differences, cost of shared powers, spacing and constants in (2). |
| [Distinct prime comparisons](#finding) | [Conditioned power windows](../../claims/Yin_C_G0147_v95.md#conditioned) | Prime count, smooth-number coverage, conditional fractions, certificate-one set, contrapositive and dyadic transfer. |
| [Distinct prime comparisons](#finding) | [Reflected coefficient estimate](../../claims/Yin_C_G0917_v5.md#coefficient) | Boundary modulus of each rational factor, Fourier identity at circle roots and normalized Fejér kernel. |
| [Distinct prime comparisons](#finding) | [Signed comparison row](../../claims/Yin_C_G0147_v87.md#row) | Multiplicities, cyclotomic correction, centered norm and contraction under powering. |
| [Distinct prime comparisons](#finding) | [Power congruence and descent](../../claims/Yin_C_G0911_v1.md#digits) | Integral full-list congruence for the numerator and denominator, and selection of degree-preserving reciprocal units at small positive measure. |
| [Distinct prime comparisons](#finding) | [Coprime coefficient test](../../claims/Yin_C_G0909_v4.md#mixed) | Primitive rotations, subset products and extraction of the first nonzero coprime logarithmic coefficient. |
| [Distinct prime comparisons](#finding) | [Smooth-number density](../../claims/Yin_C_G0147_v9.md#smooth) | Moving parameters converging to a common limit at the two endpoints, and continuity of the Dickman function. |
| [Distinct prime comparisons](#finding) | [Optimized valuation certificate](../../claims/Yin_C_G0147_v92.md#optimum) | Fixed \(A_q\), squarefree \(q>1\), prime-power part \(k_q\) and the floor of one in \(B(k)\). |
| [Distinct prime comparisons](#finding) | [Squarefree certificate test](../../claims/Yin_C_G0147_v89.md#powers) | Squarefree bound \(k_q\le q\) and summable square-divisor tail on fixed positive windows. |
| [Distinct prime comparisons](#finding) | [Dyadic prediction determinant](../../claims/Yin_C_G0147_v87.md#determinants) | Exact dyadic rate, comparison with centered norms and Jensen bound at every finite prediction degree. |
