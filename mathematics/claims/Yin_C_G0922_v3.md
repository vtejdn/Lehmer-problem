---
author: Yin
---

# Oscillation within the finite rotation fibers of a real integral rational function

<a id="width"></a>
## Geometric mean of the width on one rotation fiber

Let \(A,B\in\mathbb Z[z,z^{-1}]\) be nonzero, let \(T=A/B\) take real values almost everywhere on the unit circle, and put \(b=m(B)\) for logarithmic Mahler measure.
Fix an integer \(n\ge2\), write \(\zeta=e^{2\pi i/n}\), and suppose \(T(\zeta^j z)\ne T(z)\) as rational functions for \(1\le j<n\).
With probability Haar measure \(d\nu\), put
\[
 W_n(z)=\max_{0\le j<n} T(\zeta^jz)-\min_{0\le j<n} T(\zeta^jz).
\]
This width is positive and finite almost everywhere, its logarithm is integrable, and
\[
                 \int\log W_n\,d\nu\ \ge\ \log4-\frac{2\log2}{n}-2b.       \tag{1}
\]
The maximum and minimum are taken separately on each fiber of \(z\mapsto z^n\).
For any stabilizer permitted among the rotations, the same result holds with \(n\) replaced by the number \(m\ge2\) of distinct functions on the fiber.
Indeed if its stabilizer has order \(s\), then \(n=sm\), and invariance under the subgroup of order \(s\) makes \(T\) a rational function of \(z^s\).
To track the cost, first take a reduced integral Laurent presentation \(A_0/B_0\) in the variable \(z^s\).
It exists over \(\mathbb Q\), for multiplying the original denominator over the subgroup clears it and gives rational numerator and denominator invariant under the subgroup.
The substituted pair \(A_0(z^s),B_0(z^s)\) is still coprime over \(\mathbb Q\) by substitution in a Bézout identity, and its coefficient lists still have joint content one.
In the Laurent polynomial unique factorization ring over \(\mathbb Z\), the original pair is therefore this pair times a common integral Laurent factor.
It follows that \(m(B_0)\le b\), and substitution preserves Haar measure.
When there is just one distinct function the width is zero.

<a id="rotations"></a>
## Individual rotations and arithmetic averages by order

For \(\xi\ne1\) of order \(q\mid n\), write \(b_0z^v\) for the lowest nonzero term of \(B\), and let \(\ell\) be the first exponent with \([z^\ell]T=t_\ell\ne0\) and \(\xi^\ell\ne1\) in the Laurent expansion at zero.
Such an exponent exists by noninvariance.
The individual bound is
\[
        m(T(z)-T(\xi z))\ \ge\
          \log\!\big(|b_0|^2|t_\ell|\,|1-\xi^\ell|\big)-2b.              \tag{2}
\]
In fact the initial coefficient after clearing \(B(z)B(\xi z)\) is \(b_0^2\xi^v t_\ell(1-\xi^\ell)\), and Jensen bounds the measure of a Laurent polynomial below by the logarithm of its first coefficient in absolute value.
When \(|b_0|=1\), all coefficients of the Laurent series are integral.
For arbitrary \(B\) the estimate by exact rotation order is
\[
  \sum_{\operatorname{ord}\xi=q}m(T(z)-T(\xi z))
             \ \ge\ \log\Phi_q(1)-2\varphi(q)b,\qquad q>1,\ q\mid n.       \tag{3}
\]
Here \(\log\Phi_q(1)\) is \(\log p\) for a prime power \(q=p^j\) and zero for all other \(q>1\).

In the integral Laurent polynomial ring in \(x,y\), the cross numerator \(A(x)B(y)-A(y)B(x)\) is divisible by \(x-y\).
One may clear equal monomials in both variables before this division and restore them afterwards.
Call the quotient \(C(x,y)\).
The product of \(C(z,\xi z)\) over all primitive \(q\)-th roots is a nonzero Laurent polynomial with integer coefficients, since its coefficients are algebraic integers fixed by all automorphisms of the cyclotomic field.
Each factor is nonzero by the hypothesis on rotations.
Jensen gives nonnegative measure for the product.
The factors \(z-\xi z\) contribute \(\sum\log|1-\xi|=\log\Phi_q(1)\), and each denominator contributes \(2b\).
This proves (3), with no individual lower bound on the measure of a conjugate factor \(C(z,\xi z)\) required.

<a id="determinant"></a>
## The Vandermonde determinant on the moving interval

Write \(\Delta_n(z)=\prod_{0\le i<j<n}|T(\zeta^i z)-T(\zeta^j z)|\).
Each pair has integrable logarithm because it is a nonzero rational Laurent function with at most finitely many circle zeros or poles.
Translation invariance and counting the two orientations of each unordered pair give
\[
 \int\log\Delta_n\,d\nu
   =\frac n2\sum_{\substack{\xi^n=1\\\xi\ne1}}m(T(z)-T(\xi z))
   \ \ge\ \frac n2\log n-n(n-1)b.                                       \tag{4}
\]
Indeed \(\prod_{q\mid n,\ q>1}\Phi_q(1)=n\), by evaluating \((X^n-1)/(X-1)\) at one.
Both the diagonal exclusion and the factor \(n/2\) matter here.

For almost every \(z\) take the interval \([l,u]\) of the \(n\) distinct real values and write \(c=(u-l)/4>0\).
In the Vandermonde matrix change columns to the monic basis \(1,2c^j\mathcal T_j((2x-l-u)/(u-l))\), \(1\le j<n\), where \(\mathcal T_j\) is the Chebyshev polynomial of the first kind.
The determinant is unchanged, the first column has norm \(\sqrt n\), and each remaining column has norm at most \(2\sqrt n\,c^j\).
Hadamard's inequality therefore gives
\[
             \Delta_n(z)\le n^{n/2}2^{n-1}(W_n(z)/4)^{n(n-1)/2}.
\]
The positive log of \(W_n\) is integrable by \(W_n\le2\max_i|T(\zeta^iz)|\).
Its negative log is integrable by \(W_n\ge |T(z)-T(\zeta z)|\) almost everywhere.
Taking logs and using (4) cancels the entire \(n^{n/2}\) factor and proves (1).

<a id="powers"></a>
## Every fold of a powered reciprocal unit

Take a monic irreducible reciprocal unit polynomial \(P\in\mathbb Z[z]\) of logarithmic measure \(\mu>0\) such that every positive power of a root retains its degree.
Let \(a,h\ge1\) be integers, let \(P_{[a]}\) use the full powered root list, and let \(D\) be any signed product of monic cyclotomic polynomials.
For \(F=P_{[a]}^h D\), the two real functions \(T=|F|^2\) and \(T=|F|^{-2}\) satisfy (1) on every \(n\)-fold fiber.
Their respective bounds are
\[
     \int\log W_n(|F|^2)\,d\nu\ge\log4-2\log2/n,\qquad
     \int\log W_n(|F|^{-2})\,d\nu\ge\log4-2\log2/n-4ha\mu.                \tag{5}
\]
Here \(|F|^2\) is the Laurent function \(F(z)F(1/z)\) on the circle.
As in the [same-argument comparison for powered polynomials](Yin_C_G0922_v1.md#shared-angle), the cyclotomic denominators for the first function have measure zero, and the denominator for the second has measure \(2ha\mu\).
For either function, a stabilizing rotation of order \(q>1\) would permute its off-circle zeros or poles.
These locations form exactly the off-circle roots of \(P_{[a]}\) by reciprocity and the support of the cyclotomic correction.
An off-circle root and its nontrivial rotate would then be distinct conjugates with equal \(q\)-th powers, contrary to the preserved degree at \(a q\).
The conclusions allow each exponent its own correction and impose no upper bound on its orders or multiplicities.

For \(D=1,h=1\) let \(d=\deg P\), which is even, and take the signed real function \(T=z^{d/2}/P_{[a]}(z)\).
Its denominator has measure \(a\mu\), its off-circle poles give the same noninvariance, and (1) gives the right side \(\log4-2\log2/n-2a\mu\).
If \(P\) has no circle roots, \(T\) has constant sign there, so the width is exactly that of \(|P_{[a]}|^{-1}\).
This controls the geometric mean of widths over finite fibers in addition to the [full-circle range](Yin_C_G0922_v1.md#range).

For \(T=z+z^{-1}\), one has \(\int\log W_2=\log2\), and \(W_n\) tends uniformly to four as the rotation mesh tends to zero.
Thus the two-point bound and the limiting constant at zero denominator cost are sharp.
For the [positive quadratic family](Yin_C_G0922_v1.md#endpoints), \(T=1/(c+z+z^{-1})\) with integral \(c\ge3\) and denominator measure \(b>0\), the two-point difference has numerator \(-2(z+z^{-1})\) of measure \(\log2\) and denominator of measure \(2b\).
It gives equality in (1) at \(n=2\) including the denominator debit.
The inequalities require no sequence of units of positive measure tending to zero and do not give an upper bound on their folded widths.

## Assessment history

### Decision width-on-rotation-fibers

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:22 |
| status | proved |
| reason | The leading terms of the integral rotated differences pay the cyclotomic norm, and a Chebyshev determinant on each fiber converts their combined integral into the stated width bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Width on each rotation fiber](#width) | Width on each rotation fiber. |
| argument | [Individual rotation differences](#rotations) | Individual rotation differences. |
| argument | [Vandermonde bound on a moving interval](#determinant) | Vandermonde bound on a moving interval. |
| argument | [Actual power orbits and equality examples](#powers) | Actual power orbits and equality examples. |
| dependency | [Global inverse range](Yin_C_G0922_v1.md#range) | Global inverse range. |
| dependency | [Power orbits at a common argument](Yin_C_G0922_v1.md#shared-angle) | Power orbits at a common argument. |
| review | [Dynamic width, stabilizers and constants](../audits/reviews/Yin_R_G1195_v1.md#finding) | Dynamic width, stabilizers and constants. |

## Current assessment

[Selected decision](#decision-width-on-rotation-fibers)
