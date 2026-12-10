---
author: Yin
---

# One fixed algebraic denominator and a vanishing exterior measure on a three-dimensional torus

<a id="spectrum"></a>
## A single eigenvalue just above the edge

On \((\mathbb Z/n\mathbb Z)^3\) take the three coordinate shifts \(S_i\) on the standard real coordinate space, with \(n\ge3\), and set
\[
    C_n=\frac13\sum_{i=1}^3(S_i+S_i^{\mathsf t}),\qquad
    H_n=C_n+\tfrac13 e_0e_0^{\mathsf t}.
\]
The spectrum of \(C_n\) has top eigenvalue two with one-dimensional constant eigenspace.
Its eigenvalues are \(c(k/n)\), where \(c(x)=\tfrac23\sum_i\cos(2\pi x_i)\), by finite Fourier diagonalization.
The spectrum of \(H_n\) lies in \([-2,2]\) except for one simple eigenvalue \(t_n=2+\delta_n>2\), and
\[
 n^3\delta_n\ \longrightarrow\ (3-I)^{-1},\qquad
 I=\int_{[-1/2,1/2]^3}\frac{dx}{2-c(x)}<3.                        \tag{1}
\]
In fact \(H_n\succeq C_n\) and the Rayleigh quotient at the constant vector exceeds two.
The perturbation vanishes on a subspace of codimension one, giving at most one eigenvalue greater than two by the min-max principle.
The rank-one determinant identity at \(t>2\) is equivalent at a new eigenvalue to
\[
                  3=\frac1{n^3}\sum_k\frac1{t-c(k/n)} .
\]
All eigenvectors in the Fourier basis have squared coordinate \(n^{-3}\) at zero, giving the displayed normalization.
On the centered cube \(2-c(x)\ge(16/3)|x|^2\), using \(|\sin\pi x_i|\ge2|x_i|\).
Integrating over the enclosing ball gives \(I\le3\pi\sqrt3/8<3\).
At every fixed \(t>2\) the grid sums converge to the corresponding integral, which is at most \(I\).
They decrease strictly in \(t\), so \(t_n\to2\).

After omitting \(k=0\), the grid sums at \(t_n\) tend to \(I\).
Outside any ball of fixed small radius around zero this follows from uniform convergence of the kernels and ordinary Riemann sums.
Inside such a ball of radius \(\epsilon\), the contribution away from zero is bounded by a constant times
\[
            n^{-1}\sum_{0<|k|\le n\epsilon}|k|^{-2}
               \ \ll\ \epsilon+1/n
\]
using centered representatives and counting the \(O((j+1)^2)\) lattice points in each unit-width spherical shell of radius \(j\).
The integral over the ball is \(O(\epsilon)\) as well.
Separating the constant mode \(1/(n^3\delta_n)\) proves (1).

<a id="lift"></a>
## An irreducible reciprocal lift with a bounded algebraic denominator

Put \(y_n=2+(t_n-2)/9\), and let \(\lambda_n>1\) be the outer root of \(z^2-y_nz+1\).
For all sufficiently large \(n\), its monic rational minimum \(P_n\) is reciprocal and irreducible, with this single exterior root, the inverse root and all other conjugates on the unit circle.
All powers retain degree, and the archimedean logarithmic Mahler measure of this monic minimum satisfies
\[
                 m(P_n)=\log\lambda_n
                   \ \sim\ \frac{n^{-3/2}}{3\sqrt{3-I}} .             \tag{2}
\]
Both \(27\lambda_n\) and \(27/\lambda_n\) are algebraic integers.
In contrast, neither \(\lambda_n\) nor its inverse is integral.

Indeed \(3H_n\) has integer entries, so \(3t_n\) and \(27y_n=48+3t_n\) are algebraic integers.
Every conjugate of \(t_n\) occurs as a real eigenvalue of the rational matrix \(H_n\), with all except \(t_n\) between \(-2\) and two.
If the degrees of \(y_n\) were bounded on an infinite subsequence, the uniformly bounded conjugates of the algebraic integers \(27y_n\) would bound all coefficients of their monic minima.
The resulting finite set cannot contain a sequence tending to \(54\) strictly from above.
Thus \(g_n=[\mathbb Q(y_n):\mathbb Q]\to\infty\).
Once \(g_n>1\), its conjugates other than \(y_n\) lie in \([2-4/9,2)\), since a distinct conjugate cannot equal the rational number two.
At any corresponding real embedding \(y_n^2-4\) is negative, so it is not a square in \(\mathbb Q(y_n)\).
The quadratic lift is therefore irreducible of degree \(2g_n\) and has the stated signature.
The unique largest modulus gives preservation of degree at every positive power by Galois transitivity on the fibers.
Equation (2) follows from \(2\cosh(\log\lambda_n)-2=\delta_n/9\).
Each of \(27\lambda_n^{\pm1}\) satisfies the monic equation with coefficients \(-(27y_n),27^2\), so integrality follows by transitivity.
On the other hand all conjugates of the nonzero \(y_n-2\) have modulus strictly below one for large \(n\), which an algebraic integer of nonzero integer norm cannot satisfy.
Reciprocity then excludes integrality of either lifted root.

<a id="cost"></a>
## The leading coefficient required over the integers

Write \(A_nP_n\) for the primitive integer minimum with positive leading coefficient \(A_n\).
Then \(A_n\) is a power of three and
\[
            \frac9{\delta_n}\left(\frac94\right)^{g_n-1}
                     \ \le A_n\ \le 27^{g_n}.                       \tag{3}
\]
Indeed the monic trace minimum becomes integral after multiplication by \(27^{g_n}\), by using the minimum of \(27y_n\).
Lifting gives the upper bound and shows that three is the only possible denominator prime.
At one the absolute value of the monic lift is the product of \(|2-y|\) over the trace conjugates, at most \((\delta_n/9)(4/9)^{g_n-1}\).
The full primitive evaluation at one is a nonzero integer, proving the lower bound.
In particular \(g_n\gg\log n\), and the primitive logarithmic Mahler measures \(\log A_n+\log\lambda_n\) diverge.
The earlier [power-window interpolation](Yin_C_G0910_v10.md#window) realizes the traces of any prescribed finite coefficient prefix in \(\mathbb Z[1/q]\) for a fixed prime \(q\) by increasing the allowed local denominator.
This torus gives the stronger uniform integrality of the two fixed scalar multiples, with a compact trace spectrum restricted to the stated interval.
The construction uses rational edges in three lattice directions, outside the [bounded collection of unit paths](Yin_C_G0918_v4.md#edges).

## Assessment history

### Decision fixed-algebraic-denominator

| Field | Value |
| --- | --- |
| date | 2026-12-10T18:29 |
| status | proved |
| reason | The three-dimensional torus realizes the stated single exterior root asymptotic and degree-preserving reciprocal lift with fixed scalar denominators. Its primitive integer measure diverges. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Rank-one torus spectrum](#spectrum) | Rank-one torus spectrum. |
| argument | [Reciprocal lift](#lift) | Reciprocal lift. |
| argument | [Primitive cost](#cost) | Primitive cost. |
| dependency | [Coefficient interpolation](Yin_C_G0910_v10.md#interpolation) | Coefficient interpolation. |
| dependency | [Power-window preservation](Yin_C_G0910_v10.md#window) | Power-window preservation. |
| dependency | [Fixed-core path model](Yin_C_G0918_v4.md#edges) | Fixed-core path model. |
| review | [Independent review of the torus, reciprocal lift and integral cost](../audits/reviews/Yin_R_G1254_v1.md#finding) | Independent review of the torus, reciprocal lift and integral cost. |

## Current assessment

[Selected decision](#decision-fixed-algebraic-denominator)
