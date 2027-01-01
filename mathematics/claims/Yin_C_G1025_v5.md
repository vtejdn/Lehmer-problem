---
author: Yin
---

# Integer completion from the roots inside the unit disk

<a id="origin"></a>
## Pricing the two end blocks before choosing the middle

On 1 January 2027 UTC I developed this estimate for Sheng Yin in [S91](../strategies/Yin_S_G0091.md#mechanism) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
I wanted a test using only the given coefficients and the polynomial.
The growth of the volumes in [C1025 v4](Yin_C_G1025_v4.md#growth) separates one scalar cost at each prescribed position.
Removing a finite Blaschke product before prescribing the coefficients makes that scalar cancel exactly.

<a id="statement"></a>
## Two finite lists of Taylor coefficients

Let \(P\in\mathbb Z[X]\) be monic, irreducible and reciprocal of sufficiently large degree \(d\), with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Use natural logarithms and the [circle integral and root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) with multiplicities and leading coefficients, using probability arclength.
Take integers \(a,b\ge1,\ L\ge d^5\) and \(N=L+a+b\).
Prescribe the first \(a\) coefficients in ascending order by \(A\in\mathbb Z[X]_{<a}\), and the last \(b\) in descending order by \(B\in\mathbb Z[X]_{<b}\), padding with zeros.
Thus the requirements on a polynomial \(F\) of degree \(<N\) are
\[
  P\mid F,\qquad
  F(X)\equiv A(X)\pmod{X^a},\qquad
  X^{N-1}F(1/X)\equiv B(X)\pmod{X^b}.                                \tag{1}
\]
Assume at least one prescribed coefficient is nonzero.
Let \(M_{\mathbb R},M_{\mathbb Z}\) be the minimum Euclidean coefficient norms for real and integer solutions respectively.

Use the [finite Blaschke product convention](Yin_C_G0933_v172.md#statement) for the open disk roots of \(P\),
\[
 I(X)=\prod_{\substack{P(z)=0\\ |z|<1}}
          \frac{X-z}{1-\bar z X},
 \qquad
 \lambda=\max_{P(z)=0}\log|z|>0 .
\]
For \(t=a,b\), denote by \([\,\cdot\,]_{<t}\) the initial \(t\) Taylor coefficients at zero.
Put
\[
 T_a=\left\|\left[\frac A I\right]_{<a}\right\|_2,\qquad
 T_b'=\left\|\left[\frac B I\right]_{<b}\right\|_2,\qquad
 E_t=\frac{2d^2 t\log L}{L-2d} .
\]
The two norms refer to their displayed inputs even when \(a=b\).
Then
\[
 \boxed{
 \begin{aligned}
 \max(T_a,T_b')\le M_{\mathbb R}\le M_{\mathbb Z}
       &\le e^{E_a}T_a+e^{E_b}T_b'+2L^2,\\
 T_a&\le\|A\|_2 e^{U_a},\qquad T_b'\le\|B\|_2 e^{U_b},\\
 U_t&=\min\{t\mu,\ t\lambda+\mu+2\sqrt{2t\mu}\}.
 \end{aligned}}                                                     \tag{2}
\]
In particular when \(q=\max(a,b)\le L/d^2\),
\[
 \boxed{\quad \log M_{\mathbb Z}
      =\log\max(T_a,T_b')+O(\log L) .\quad}                           \tag{3}
\]
If also \(L\le d^K\) and all prescribed coefficients have modulus at most \(d^K\) for a fixed \(K\), then
\[
             q\lambda=O(\log d),\qquad q\mu=O((\log d)^2)              \tag{4}
\]
suffice for an integer completion with coefficient sum in absolute value at most \(d^{O(1)}\).
For \(A=B=1\) and the same length restrictions, without assuming (4), we have
\[
 0\le \log\min_{F\in\mathbb Z[X]\ \mathrm{satisfying}\ (1)}
                    \|F\|_1-q\lambda
                          \ll_K \log d+\sqrt{q\mu}.                   \tag{5}
\]
The subscript on the norm here denotes the sum of absolute coefficients.

<a id="factor"></a>
## Removing the interior factors

The polynomial has a root inside and a root outside the unit circle by reciprocity and positive measure.
The interior list is closed under conjugation, so \(I\) has real coefficients.
Its modulus on the unit circle is one by inspection, and
\[
             |I(0)|=\prod_{|z|<1}|z|=e^{-\mu}.
\]
The polynomial \(P/I\) has real coefficients and degree \(d\), since each removed linear factor is replaced by \(1-\bar z X\) with \(z\ne0\).
For a real multiple \(F\) of \(P\), \(F/I\) is a polynomial with the same Euclidean coefficient norm as \(F\), by the integral of the squared modulus in the [circle Fourier convention](../audits/literature/Sha23/readme.md#fourier-scope).
Its first \(a\) coefficients are \([A/I]_{<a}\).
The reversed list \(X^{N-1}F(1/X)\) is also divisible by \(P\) by reciprocity.
Thus both \(T_a\) and \(T_b'\) are lower bounds.
Each is at least the coefficient norm of the corresponding prescribed block, because multiplication by \(I\) preserves the circle norm and truncation can only decrease it.
Indeed \(I\) is analytic on a neighborhood of the closed disk and has a uniformly convergent Taylor series on the unit circle by the geometric series for each denominator.
Integrating the squared modulus of its partial sums times a polynomial proves the asserted contraction on initial coefficients.

<a id="projection"></a>
## A prescribed initial block for the reflected polynomial

Choose the integer polynomial \(C\) supplied by [C986 v25](Yin_C_G0986_v25.md#statement) at length \(L\) and threshold \(d^2\).
It is a product of cyclotomic polynomials, with \(C=1\) allowed.
Put \(D=PC,\ h=\deg D<2d,\ O=D/I\).
The polynomial \(O\) has degree \(h\) and \(|O(0)|=e^\mu\), since \(|C(0)|=1\).
Multiplication by \(O\) and by \(D\) give the same coefficient inner products on polynomial inputs by integration on the circle, since their moduli agree there.

Fix \(t\ge1\).
On the real space of multiples of \(O\) of length \(L+t\) take the projection onto the first \(t\) coefficients.
This is onto because the first \(t\) shifts of \(O\) have a triangular matrix there with diagonal \(O(0)\).
The kernel is spanned by the remaining shifts \(X^t O,\ldots,X^{L+t-h-1}O\).
It is isometric to the space of multiples of \(O\) of length \(L\).
Use \(b_s(D)\) for the logarithmic volume of the \(s-h\) consecutive shifts in length \(s\) as in [C1025 v4](Yin_C_G1025_v4.md#growth).
The first \(t\) shifts, projected perpendicular to the kernel, have volume
\[
                      \exp(b_{L+t}(D)-b_L(D)).
\]
Indeed adjoining a basis of the kernel multiplies this volume by \(\exp b_L(D)\) when that basis consists of the remaining shifts.
The image volume in the first \(t\) positions is \(|O(0)|^t\).
Consequently the restriction of the projection to the perpendicular complement is a bijective contraction with volume ratio
\[
        \exp\big(t\mu-b_{L+t}(D)+b_L(D)\big)
          \ge \exp\left(-\frac{t h^2\log L}{2(L-h)}\right)
          \ge e^{-E_t} .                                             \tag{6}
\]
Here (4) of v4 applies to \(D\), including repeated factors, with \(m(D)=\mu\).
For any direction the contraction ratio is at least this volume ratio, by completing a unit vector in the direction to an orthonormal basis and bounding the image volume by the product of lengths.

Taking \(t=a\) gives a multiple \(G\) of \(O\) of length \(L+a\) with first \(a\) coefficients \([A/I]_{<a}\) and norm at most \(e^{E_a}T_a\).
The polynomial \(I G\) is a multiple of \(D\) of the same length and norm and has the prescribed low block.
Use the same construction at \(b\) for the other block.
Reverse that solution in length \(L+b\) and shift it by \(a\).
It remains a multiple of \(D\) since the reciprocal of each cyclotomic factor agrees up to sign, by inversion on its roots.
The first solution occupies positions \(0,\ldots,L+a-1\).
The second occupies \(a,\ldots,N-1\).
Their sum is a real multiple of \(D\) satisfying both prescriptions with norm at most \(e^{E_a}T_a+e^{E_b}T_b'\).

<a id="integer"></a>
## Passing to integers in the same interval

Use the [rounding argument in C1025 v4](Yin_C_G1025_v4.md#basis) on this sum.
More explicitly, a reference integer multiple of \(D\) with the same prescriptions exists by [C1025 v3](Yin_C_G1025_v3.md#division), since \(L\ge h\).
The difference from it is \(X^a\) times a real multiple of \(D\) of length \(L\).
The [integral basis at that length](Yin_C_G0986_v25.md#basis) has elements of norm at most \(4L\sqrt d\,d^2\).
They span the real space since the integer shifts already span it.
Round the real basis coefficients independently to adjacent integers preserving their means.
Each error has variance at most \(1/4\).
The expected squared norm of the change is thus at most \(4L^3 d^5\le4L^4\).
Some choice costs at most \(2L^2\) in norm, proving the upper bound in the first line of (2).
This also proves feasibility for both minima, which are attained by compactness on bounded norm sets.

<a id="taylor"></a>
## Explicit upper bounds for the Taylor coefficients

For a polynomial \(A\) of degree \(<t\), multiplication by \(I\) on the first \(t\) Taylor coefficients is a contraction, as proved above.
Its triangular matrix has determinant of modulus \(|I(0)|^t=e^{-t\mu}\).
The volume argument used in (6) bounds the norm of the inverse by \(e^{t\mu}\).
This gives the first choice in \(U_t\).

For the other choice, let \(s>\lambda\) and take \(|X|=e^{-s}\).
For each open disk root \(z\) put \(r=-\log|z|\), so that \(0<r\le\lambda\) by reciprocity and the sum of the \(r\)'s is \(\mu\).
The ratio \(|1-\bar z X|/|X-z|\) is largest when \(X,z\) have the same phase.
Indeed the difference of the squares of the numerator and denominator is \((1-|X|^2)(1-|z|^2)>0\), independent of phase.
At this maximum
\[
  \log\frac{1-e^{-(s+r)}}{e^{-r}-e^{-s}}
   = r+\log\left(1+\frac{1-e^{-2r}}{e^{s-r}-1}\right)
   \le r+\frac{2r}{s-\lambda}.
\]
Thus \(\sup_{|X|=e^{-s}}|1/I(X)|\le \exp(\mu+2\mu/(s-\lambda))\).
Integrate the squared absolute value of \(A/I\) on this circle, where the Taylor series converges uniformly by \(s>\lambda\).
Its first \(t\) coefficients receive weights at least \(\exp(-2ts)\) in the squared norm, while the mean square of \(A\) is at most \(\|A\|_2^2\).
It follows that
\[
     \|[A/I]_{<t}\|_2
             \le \exp(ts+\mu+2\mu/(s-\lambda))\,\|A\|_2 .
\]
Taking \(s=\lambda+\sqrt{2\mu/t}\) gives the other bound.
Apply these estimates to both lists to finish (2).

<a id="cost"></a>
## The coefficient cost of two empty intervals

For \(q\le L/d^2\) the larger of \(E_a,E_b\) is at most \(3\log L\) on the stated range of \(d\).
At least one Taylor list has norm at least one, since the corresponding integer list is nonzero.
Thus (3) follows.
Under the additional hypotheses for (4), \(N\le2L\), the two input norms are polynomially bounded in \(d\), and \(U_q=O(\log d)\).
Cauchy–Schwarz bounds the sum of absolute coefficients by \(\sqrt N\) times the Euclidean norm.
This gives the assertion for (4) and the upper bound in (5), using \(U_q\le q\lambda+\mu+2\sqrt{2q\mu}\) there.

For the lower bound in (5) take a root \(z\) of modulus \(e^{-\lambda}\).
For \(A=1\) every solution has \(f_0=1,\ f_j=0\) for \(0<j<a\), hence
\[
              1=\left|\sum_{j\ge a} f_j z^j\right|
                      \le e^{-a\lambda}\|F\|_1 .
\]
Apply this also to the reversal for \(B=1\).
The resulting lower bound is \(e^{q\lambda}\) in norm.
If \(\lambda=\mu\), the first choice of \(U_q\) in (2) gives the sharper equality up to \(O_K(\log d)\) in logarithms, even as the polynomial varies.

In particular for \(a=b\) with \(a\mu\le\log d\), polynomially long admissible windows and \(A=B=1\), one obtains monic integer multiples with constant term one and both prescribed gaps at polynomial coefficient cost.
Each of the end blocks of length one just prescribes a single coefficient and requires no gap.
The construction allows a growing number of coefficients of polynomial size.
It gives no bounded joint Mahler height for a prescribed nonzero remainder, and a polynomial multiple alone gives no positive lower bound for \(\mu\).

## Assessment history

### Decision two-taylor-lists-for-integer-completion

| Field | Value |
| --- | --- |
| date | 2027-01-01T10:38 |
| status | proved |
| reason | I accept (1) through (5) after R3276 and R3277. The inner factor is computed from all open disk roots, and reciprocity makes the same product work for the reversed list. Its removal gives a constant term with logarithm equal to the volume growth rate. The two real solutions can be placed in the original window because each of them uses only its own prescribed block and the common free interval. The simultaneous rounding leaves both blocks unchanged. The polynomial coefficient bound retains the long interval and end length assumptions. It gives no bounded joint Mahler height for a nonzero prescribed remainder. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1025 v5](#statement) | Upper and lower bounds from two finite Taylor lists, a sufficient range for polynomial coefficient cost and the logarithmic price of two empty gaps. |
| argument | [Inner factor](#factor) | Reflected polynomial, the two lower bounds and contraction on Taylor coefficients. |
| argument | [Initial block](#projection) | Cancellation of the main volume increment after reflecting the interior roots. |
| argument | [Simultaneous integrality](#integer) | Common divisor, fixed supports and rounding inside the given interval. |
| argument | [Explicit bounds](#taylor) | Determinant and smaller circle estimates on the two initial lists. |
| argument | [Two gaps](#cost) | Dependence on the growth of the window, measure and largest radial displacement. |
| dependency | [C1025 v4](Yin_C_G1025_v4.md#growth) | Finite volume increment for monic polynomials with possible repeated factors. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure and root product. |
| dependency | [C933 v172](Yin_C_G0933_v172.md#statement) | Finite Blaschke product convention. |
| dependency | [../audits/literature/Sha23/readme.md](../audits/literature/Sha23/readme.md#fourier-scope) | Integration of the squared modulus. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#statement) | Selection of the cyclotomic cofactor. |
| dependency | [C1025 v4](Yin_C_G1025_v4.md#basis) | Real difference supported in the same interval and basis rounding. |
| dependency | [C1025 v3](Yin_C_G1025_v3.md#division) | Existence of an integral reference completion. |
| dependency | [C986 v25](Yin_C_G0986_v25.md#basis) | Integral basis at the assigned length. |
| review | [R3276](../audits/reviews/Yin_R_G3276_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3277](../audits/reviews/Yin_R_G3277_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-taylor-lists-for-integer-completion)
