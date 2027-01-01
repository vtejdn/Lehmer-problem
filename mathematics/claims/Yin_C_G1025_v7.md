---
author: Yin
---

# Limits of coefficients of polynomials of bounded joint height

<a id="origin"></a>
## Rounding a real correction on a growing interval

On 1 January 2027 UTC I developed this test for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#completion) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
Translations of a bounded list of exponents can merge when we rescale the index of a coefficient.
I retain the first nonzero combination of all the resulting derivatives.
This lets us test the shape of the coefficients in the interior of a long interval even when there is no useful limit at its first nonzero index.

<a id="statement"></a>
## A necessary regularity condition

Let \(S\to\infty\) through positive real scales indexing a sequence.
Fix \(A>0\).
For each index let
\[
           F(X)=\sum_{|j|\le AS} f_j X^j
\]
be a nonzero Laurent polynomial with algebraic integer coefficients in a number field \(K\), which may vary.
Use natural logarithms and probability arclength \(\nu\).
Write
\[
   T(F,1)=\mathbb E_\sigma\int_{\mathbb T}\log\max(1,|F^\sigma(z)|)\,d\nu(z)
\]
for the [joint torus height](Yin_C_G0904_v284.md#statement), whose finite terms vanish here.
The expectation counts every embedding of \(K\) equally.
Select any one embedding \(\iota\) at each index, and suppose
\[
                  S^{-1}\sum_j |\iota(f_j)|=O(1).                   \tag{1}
\]
Choose a fixed integer \(m\ge1\) and fixed complex numbers \(b_1,\ldots,b_m\).
The phases \(\zeta_1,\ldots,\zeta_m\) of modulus one may vary at each index.
Suppose that, for every continuous compactly supported test function \(\varphi\) on the real line,
\[
   \frac1S\sum_j \iota(f_j)\left(\sum_{i=1}^m b_i\zeta_i^j\right)
                                \varphi(j/S)
       \longrightarrow \int_{\mathbb R} f(x)\varphi(x)\,dx ,           \tag{2}
\]
where \(f\) is bounded, compactly supported and continuous except at finitely many points.

If \(T(F,1)\) stays bounded, there is a finite partition by points of the real line such that on each open interval of the partition \(f\) is smooth and every derivative, including order zero, has finite one-sided limits at its finite endpoints.
Values at partition points are immaterial.
Thus if \(f\) has an unbounded derivative of some fixed order on a bounded open interval where it is smooth, then \(T(F,1)\to\infty\).
Indeed any subsequence with a fixed bound would have the same limit (2).

The proof also gives this necessary condition whenever the modulated polynomial
\[
        D(X)=\sum_{i=1}^m b_i F^\iota(\zeta_i X)
\]
admits a representation
\[
        V(X)D(X)=U(X),\qquad V\ne0,                                 \tag{3}
\]
in which \(U,V\) have a bounded number of terms and all their exponents have absolute value \(O(S)\).
Their coefficients may be arbitrary complex numbers.
In this formulation the only requirements on \(D\) in addition to (3) are bounded support after rescaling, \(O(S)\) for its sum of absolute coefficients, and convergence in (2) for its coefficients.

<a id="sparse"></a>
## A common denominator after the modulations

Apply [C904 v284, (2)–(3)](Yin_C_G0904_v284.md#statement) to \(F,1\) at the given bound on \(T(F,1)\).
The support union lies in \([-AS,AS]\), including the exponent zero.
The result gives \(F V_0=U_0\) over \(K\) with \(V_0\ne0\), bounded term counts and all exponents of size \(O(S)\) by its bound on sums of differences.
Applying \(\iota\), substituting \(\zeta_i X\) and putting the resulting expressions for \(D\) over the product of those \(m\) denominators yields (3).
Since \(m\) is fixed the required bounds persist.
We do not need a lower bound for any of the new coefficients.

<a id="translations"></a>
## A finite sum of translated derivatives

In the rest of the proof write \(d_j\) for the coefficients of \(D\).
We pass to a subsequence on which the numbers of terms of \(U,V\) are fixed, and the exponents in each ordered list divided by \(S\) have individual limits.
Let \(E\) be the finite set of limiting positions for \(U\).
If \(U=0\) take \(E\) empty.
Partition the terms of \(V\) by their limiting positions \(\tau\).
In such a group let the number of terms be \(m_\tau\), their coefficients \(v_i\) and their integer exponents \(n_i\).
Put
\[
 z_i=n_i/S-\tau,\qquad
 M_{\tau,r}=\sum_{i\text{ in the group}}v_i z_i^r
                 \quad(0\le r<m_\tau),\qquad
 \rho=\max_{\tau,r}|M_{\tau,r}|.
\]
At each index \(\rho>0\) by the Vandermonde determinant on the distinct nodes of any nonempty group.
Take another subsequence so that \(M_{\tau,r}/\rho\) converge simultaneously to \(a_{\tau,r}\), with at least one of modulus one.

For a smooth compactly supported function \(\varphi\) we have, uniformly for \(x\) in compact sets,
\[
   \rho^{-1}\sum_{i\text{ in the group}}v_i\varphi(x+n_i/S)
     \longrightarrow
              \sum_{r=0}^{m_\tau-1}\frac{a_{\tau,r}}{r!}
                                         \varphi^{(r)}(x+\tau).      \tag{4}
\]
Here is a direct interpolation argument at the real nodes.
Interpolate \(z\mapsto\varphi(x+\tau+z)\) by a polynomial of degree \(<m_\tau\) at \(z_i\), taking the nodes successively.
After the first \(r\) nodes, add a scalar multiple of \(\prod_{i=1}^r(z-z_i)\) to fit the next one.
For a real function this scalar is the \(r\)-th derivative at an intermediate point divided by \(r!\).
For \(r=0\) this just means evaluation at the first node.
For \(r>0\) subtract the updated polynomial and apply Rolle's theorem \(r\) times to its \(r+1\) zeros.
Apply the argument separately to the real and imaginary parts.
Since the nodes tend to zero the scalar tends uniformly to \(\varphi^{(r)}(x+\tau)/r!\).
The product used for the update tends coefficientwise to \(z^r\).
Thus the coefficients of the full interpolating polynomial have the stated derivative limits.
The sum on the left of (4) is exactly the sum of those coefficients times \(M_{\tau,r}/\rho\), proving (4) with no condition on the relative distances of the nodes.
This is the use of [ordered divided differences](../audits/literature/EP17/readme.md#edition) here.

If the support of \(\varphi\) is disjoint from \(E\), the sum of the coefficients of \(U\) tested at their rescaled positions with \(\varphi\) is eventually zero.
Expand the same sum using (3) and divide by \(S\rho\).
The uniform convergence (4) and \(\sum_j|d_j|/S=O(1)\) allow replacement of the inner sums of translates by their limits before applying (2).
It follows that
\[
           \sum_{\tau,r}\frac{a_{\tau,r}}{r!}
                 \int f(x)\varphi^{(r)}(x+\tau)\,dx=0
               \qquad(\operatorname{supp}\varphi\cap E=\varnothing).
                                                                         \tag{5}
\]
The right hand side of (3) can have very large coefficients, but the support condition makes their size irrelevant.

<a id="local"></a>
## Regularity on one interval

Use the following elementary observation on a bounded open interval \(J\).
Let \(h\) be bounded and continuous there, and suppose that for all smooth tests \(\psi\) compactly supported in \(J\),
\[
       \int_J h\sum_{r=0}^k c_r\psi^{(r)}
                          =\int_J G\psi,\qquad c_k\ne0,              \tag{6}
\]
where \(G\) is smooth and every derivative has finite limits at both ends.
Then \(h\) has the same regularity up to both ends.
For \(k=0\) the identity gives \(h=G/c_0\) by continuity.
For \(k>0\) fix \(x_0\in J\) and denote integration from \(x_0\) by \(I\), using \(I^0 h=h\).
By integrating by parts, the continuous function
\[
           H=\sum_{r=0}^k(-1)^{k-r}c_r I^{k-r}h-(-1)^k I^kG
\]
satisfies \(\int_J H\psi^{(k)}=0\) for all these tests.

For completeness this implies \(H\) is a polynomial of degree \(<k\).
Every smooth test \(\omega\) of compact support in \(J\) whose first \(k\) moments of orders zero through \(k-1\) vanish is a \(k\)-th derivative of a smooth compactly supported test.
Indeed integrate \(k\) times from the left endpoint.
To the right of the support the integral is zero by expanding \((x-t)^{k-1}\) in the formula for repeated integration.
Choose a smooth nonnegative bump \(\chi\) compactly supported in \(J\), positive on a smaller interval.
One may translate and rescale the function \(\exp(-1/(1-x^2))\) on \((-1,1)\) extended by zero, since every derivative tends to zero at the two ends.
The first \(k\) moment vectors of \(x^r\chi,\ 0\le r<k\), form an invertible matrix by positivity of the integral of each nonzero real polynomial square against \(\chi\).
Thus the functional \(\omega\mapsto\int_J H\omega\) is a linear combination of the first \(k\) moments, by subtracting a test with matching moments.
Its difference from integration against the corresponding polynomial vanishes on all tests, which implies pointwise equality by continuity and testing near any point of disagreement.

In the identity for \(H\), the term \(c_k h\) is now the difference of a polynomial and terms containing positive orders of integration.
All these integrals have finite limits because \(h\) is bounded.
Consequently \(h\) extends continuously up to the ends.
The same identity improves this conclusion by one derivative at each step, proving the observation.

<a id="intervals"></a>
## Starting with the earliest translate

Drop any \(\tau\) in (5) with all \(a_{\tau,r}\) zero and let \(\tau_0\) be the smallest remaining one.
Substitute \(\varphi(y)=\psi(y-\tau_0)\), and write \(s=\tau-\tau_0\).
The resulting equation away from \(E-\tau_0\) is
\[
        \sum_{s,r} c_{s,r}\int f(x-s)\psi^{(r)}(x)\,dx=0 ,
       \qquad c_{s,r}=a_{\tau_0+s,r}/r! .
\]
All \(s\) are nonnegative, and at least one coefficient for \(s=0\) is nonzero.
Choose a bounded interval containing the support of \(f\) strictly in its interior and start to its left, where \(f=0\).
Divide this interval into finitely many pieces shorter than every strictly positive \(s\), or use one piece if there is no such \(s\).

Proceed in increasing order.
Within a piece, subdivide at the points of \(E-\tau_0\), the exceptional continuity points of \(f\), and the shifts by each positive \(s\) of all previous partition points, including the initial left endpoint.
For each resulting open interval the functions \(f(x-s)\) for positive \(s\) are already smooth with finite one-sided derivative limits of every order by induction, because each lies entirely in an earlier open interval or in the initial zero region.
Integrate their terms by parts onto these functions, leaving (6) for the unshifted \(f\).
The observation proves the required conclusion on the new interval.
Only finitely many subdivisions occur, and outside the chosen interval \(f\) vanishes.
This proves the assertion.

<a id="limits"></a>
## A test and its limits

For \(F_n=1+X+\cdots+X^{n-1}\), \(S=n\) and no modulation, the limit density is the indicator of \([0,1]\) by ordinary Riemann sums.
The height stays bounded since \(F_n=(1-X^n)/(1-X)\) and the circle logarithmic singularity of the denominator is integrable.
Thus changes between two one-sided limits are possible.
The argument supplies no bound on the number of intervals independent of both the term counts and the limiting positions.
In particular, it does not yield a uniform rate of height growth from an unbounded derivative.
Applying the test to a rounding problem requires a proof of (1) and (2) for the actual rounded coefficients.

## Assessment history

### Decision regularity-of-coefficient-limits

| Field | Value |
| --- | --- |
| date | 2027-01-01T11:10 |
| status | proved |
| reason | I accept the necessary regularity statement under (1) and (2) and its direct form under (3) after R3282 and R3284. The moment normalization at each limiting translate uses a single common maximum. Interpolating on the actual nodes permits arbitrarily close positions and coefficients of unbounded magnitude in that relation. The earliest nonzero translate yields a differential equation on each successive interval. The conclusion concerns finite one-sided derivative limits within a partition, allowing jumps between pieces. An application must still supply the actual coefficient limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v7](#statement) | Piecewise smoothness of the rescaled coefficient density under bounded joint height, with moving phases, or under a bounded sparse presentation. |
| argument | [Common denominator](#sparse) | Bounded term count and support width after fixed many modulations. |
| argument | [Coalescing translates](#translations) | Normalized moments, interpolation on real nodes and the weak equation. |
| argument | [One interval](#local) | Recovery of one-sided regularity by integration and moment tests. |
| argument | [Induction](#intervals) | Use of the smallest nonzero translate and all previously established endpoints. |
| argument | [Scope](#limits) | Discontinuous example and the need for an actual coefficient limit. |
| dependency | [C904 v284](Yin_C_G0904_v284.md#statement) | Sparse quotient and the bound on sums of differences of support positions. |
| support | [../audits/literature/EP17/readme.md](../audits/literature/EP17/readme.md#edition) | Ordered differences for comparison with the local interpolation argument. |
| review | [R3282](../audits/reviews/Yin_R_G3282_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3284](../audits/reviews/Yin_R_G3284_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-regularity-of-coefficient-limits)
