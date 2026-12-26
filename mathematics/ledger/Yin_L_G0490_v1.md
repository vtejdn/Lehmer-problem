---
author: Yin
---

# Which reflected coefficients survive rotation on the exceptional square?

<a id="question"></a>
## The coefficient field in the totally real case

On 26 December 2026 UTC I asked a strategy delegate for Sheng Yin to test the [totally real alternative](../claims/Yin_C_G0345_v976.md#limits) under the [individual decision](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns), the [common contract](../tasks/Yin_T_G0002_v1.md#contract) and the [arithmetic test in S26](../strategies/Yin_S_G0026.md#arithmetic).
The delegate found an obstruction for an initial interval of the formal reflected quotient and gave the cubic test below.
I include the surviving indices outside that interval and check the independent-variable model at fixed polynomial degree.
This is unreviewed exploration.

Use the [unit hypotheses, weights and common scalar](../claims/Yin_C_G0345_v976.md#statement) for a single square, assuming \(K\) totally real.
Write \(d=d_K\), so \(d\mid g\) and \(a^d=\xi v^g\) for \(v\in K^\times\), \(\xi\in\mu(K)\).
At the chosen embedding take \(B\) real with \(B^d=\pm v\), choosing a sign that makes the right side positive.
Then \(B^g/a\) belongs to \(K\) and its \(d\)-th power is torsion.
Thus \(B^g/a\in\mu(K)\).
For \(s=[K(B):K]\), taking the norm of this equality gives \(a^s\in\mu(K)K^{\times g}\), so \(d\mid s\).
Since \(s\le d\), every rotation by a \(d\)-th root of unity occurs among the embeddings over \(K\).

Use \(r_i=B u_i\) for the \(b\) rows.
The [polynomial with these roots](../claims/Yin_C_G0345_v976.md#polynomial) is monic integral and has average logarithmic measure \(b\rho\).
The corresponding forward and inverse sums are
\[
           X_j=\sum_i r_i^j,\qquad Y_j=\sum_i r_i^{-j},\qquad D_j=X_j-Y_j.
\]
At the chosen embedding the polynomial has real coefficients, since the elementary symmetric functions of the \(u_i\) are in \(K\).
The normalized quotient \(\prod_i(1-r_i z)/(1-r_i^{-1}z)\) has formal logarithm \(-\sum_{j\ge1}D_j z^j/j\).
The [field calculation](../claims/Yin_C_G0345_v976.md#limits) gives \(bd\rho\ge\tfrac12\log((1+\sqrt5)/2)\) whereas \(bA\rho\le bh\to0\).
In particular \(d/A\to\infty\).

<a id="rotation"></a>
## A formal condition on rational expressions

Let \(\zeta\) be a primitive \(d\)-th root of unity.
Regard \(X_j,Y_j\) for \(1\le j\le N\) as independent variables over \(\mathbb C\).
The rotation sends \(D_j\) to \(D'_j=\zeta^j X_j-\zeta^{-j}Y_j\).
For \(d\nmid 2j\) the two linear forms \(D_j,D'_j\) are independent.
For \(d\mid2j\) the second is \(\pm D_j\).
Consequently
\[
 \mathbb C(D_1,\ldots,D_N)\cap\mathbb C(D'_1,\ldots,D'_N)
        =\mathbb C(D_j:1\le j\le N,\ d\mid2j).
\]
Indeed over the field on the right, the remaining two lists together are algebraically independent.
Equality of rational functions in the two disjoint lists forces both constant over that field by clearing denominators and comparing a nonzero coefficient in one list.

This formal identity applies also to generic monic degree \(b\) polynomials with fixed nonzero constant coefficient if \(2N<b\).
In fact the first \(N\) positive power sums depend triangularly on the first \(N\) coefficients after the leading one, with nonzero diagonal multipliers by formal logarithmic differentiation.
The inverse sums use the last \(N\) coefficients before the constant term in the same way after normalizing the reversed polynomial.
These two lists of coefficients are disjoint.
Fixing the constant coefficient therefore preserves independence.
The formal exponential and logarithm similarly give inverse triangular changes between the \(D_j\) and quotient Taylor coefficients.
In particular for \(N<d/\gcd(d,2)\) no nonconstant rational expression in those quotient coefficients can transform by a fixed scalar.
For \(N=O(A)\) both cutoffs hold eventually since \(d\le g\le b\) and \(d/A\to\infty\).
This concerns identities on the ambient coefficient space.
It gives no independence assertion on the arithmetic points of the square.

<a id="test"></a>
## A different invariant on real polynomials

The expression \(I=X_1^2Y_2-Y_1^2X_2\) uses the original sums and is invariant under rotation.
Consider \((T-t)(T^2+t^{-1})(T^2+1)^M\) with real \(t>1\) and \(M\ge0\).
Its logarithmic measure is \(\log t\).
Each added pair of roots \(i,-i\) leaves \(X_1=t,\ Y_1=t^{-1}\) unchanged and decreases both second sums by two.
The change in \(I\) from \(M=0\) is therefore \(-2M(t^2-t^{-2})\).
This excludes a bound depending only on the small measure on this real-polynomial class, even with endpoint moduli one.
It imposes neither the arithmetic field hypotheses nor the full orbit of the square.
The remaining issue is to obtain a comparison using extra relations on the actual forward and inverse sums at an exponent costing \(O(A)\).
