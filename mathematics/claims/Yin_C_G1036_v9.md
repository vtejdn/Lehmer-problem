---
author: Yin
---

# Discriminants at every power still permit a bounded coefficient sum and an unbounded loss in the integral

<a id="origin"></a>
## Which properties of the conjugates require an arithmetic input?

I developed this test for Sheng Yin on 1 January 2027 UTC in [S100](../strategies/Yin_S_G0100.md#integral) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
A strategy delegate proposed placing a polynomial with value one at every root in the presence of a short empty arc, using a local Taylor inverse and a concentrated trigonometric kernel.
The delegate asked whether the energy bounds of the power polynomials already preclude the required concentration.
I use a stratified choice of angles to meet the actual discriminant inequalities simultaneously at every power.
For the resulting gap at one, a single Taylor polynomial suffices.
A trapezoid obtained from two intervals gives a sum of absolute coefficients tending to two.

<a id="statement"></a>
## A test over the real numbers

Use natural logarithms and the [circle integral of Den09, arXiv v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(m\) for the total logarithmic Mahler measure, so
\[
           m(c\prod_j(X-z_j))=\log|c|+\sum_j\log\max(1,|z_j|)
\]
by the [one variable root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, (1.2), pp. 3–4](../audits/literature/Hay59/Yin_U001.md#hay59-u001), including multiplicities and circle zeros.
A Laurent monomial shift preserves the integral.

There is a sequence of real monic reciprocal polynomials \(P\), of degree \(d=2b^2+2\) for integers \(b\to\infty\), with one positive exterior root and
\[
                  m(P)=\mu=(\log d)^{-2}.
\]
All roots are nontorsion, and the quotient of any two distinct roots is nontorsion.
Set \(P_{[k]}(X)=\prod_{P(x)=0}(X-x^k)\), so this polynomial is squarefree of degree \(d\) at every positive integer \(k\).
One has, uniformly for **all** such \(k\),
\[
 \boxed{\quad
     \log|\operatorname{disc}P_{[k]}|
       =(2d-2)k\mu+(d-2)\log^+(b/k)
                         +o\big(d(\log d+k\mu)\big).
       \quad}                                                        \tag{1}
\]
Here \(\log^+t=\log\max(1,t)\).
In particular eventually all the discriminants have absolute value at least one.
For \(k\mu\le1\) we have
\[
           \log d-d^{-1}\log|\operatorname{disc}P_{[k]}|
                  =(1/2+o(1))\log d .                               \tag{2}
\]
Using \(w(z)=z/\max(1,|z|)^2\), the same sequence satisfies
\[
      E_d(P_{[k]})=
        \sum_{j\ge1}\frac{e^{-2j/d}}{j}
                \left|\sum_{P(x)=0}w(x^k)^j\right|^2
             \le d\big(2k\mu+1+\log(2d)\big)
                   \qquad(k\ge1).                                  \tag{3}
\]
For \(P(x)=0\) the first inequality below holds at every root, and there are real Laurent polynomials \(F\) of exponent span \(D\) with all the further properties
\[
 \boxed{\quad
     |1-x|\ge 8a,\qquad
     a=(d\log d)^{-1/2},\qquad
     F(x)=1,\qquad \|F\|_1=2+o(1),\qquad
     D\mu/d\to0,\qquad m(F)\to-\infty .
       \quad}                                                        \tag{4}
\]
Here \(\|F\|_1\) denotes the sum of absolute coefficients.
In fact \(D=O(d(\log d)^{7/4})\).

The polynomials \(P\) can be required to have nonintegral trace of their roots.
They are real models for testing consequences of (1)–(3).
They give no examples among the [strict records](Yin_C_G0933_v35.md#records) and no integer polynomials of small positive measure.
The [coefficient threshold](Yin_C_G1036_v5.md#statement) for the arithmetic comparison is smaller than the limiting ratio two in (4).

<a id="angles"></a>
## A stratified choice of conjugate pairs

Use turns for angles and write \(e(t)=\exp(2\pi\mathrm i t)\), \(L_d=\log d\), \(n=b^2\).
Divide \(I=[3a,1/2]\) into \(b\) consecutive intervals of equal length.
In each interval independently sample \(b\) uniform points, all \(n\) samples being independent.
Call them \(t_i\), with individual laws \(\tau_i\).
Their average law \(\tau=n^{-1}\sum_i\tau_i\) is uniform on \(I\) with density bounded by three for large \(b\).
Each \(\tau_i\) has density bounded by \(3b\).
Use the roots
\[
                      e(t_i),\ e(-t_i)\quad(1\le i\le n),
                              \qquad e^\mu,\ e^{-\mu}.
\]
They give the stated degree, reciprocal symmetry and measure.
Almost surely no unit circle root or quotient of distinct roots is torsion by continuity, independence and countability of rational angles.
The trace avoids the integers almost surely by conditioning on all but one sample and using strict monotonicity of the cosine on the open half circle.
The distance from one is at least \(8a\) eventually, since \(2\sin(\pi t)\ge4t\) on this half circle and \(\mu/a\to\infty\).

For every positive integer \(k\) put
\[
     U_k(t)=\log|1-e(kt)|,\quad
     V_k(t)=\log|1-e^{-k\mu}e(kt)|,\quad
     L_k(t,u)=U_k(t-u)+U_k(t+u).
\]
The following identities hold almost surely, ignoring the null sets of logarithmic singularities.
Writing \(\mathscr D_k=\log|\operatorname{disc}P_{[k]}|\), the product over ordered pairs gives
\[
 \begin{split}
 \mathscr D_k={}&
   2\sum_{i\ne j}L_k(t_i,t_j)
      +2\sum_i U_{2k}(t_i)
      +4nk\mu+8\sum_i V_k(t_i)\\
    &+2k\mu+2\log(1-e^{-2k\mu}).                                    \tag{5}
 \end{split}
\]
For distinct indices the four ordered choices of signs for a fixed ordered pair of indices give twice each of the two logarithms.
Within one pair there are two orders.
The sum of distances in logarithms from a single circle root of the powered polynomial to the two real roots is \(k\mu+2V_k(t_i)\).
Both conjugate roots and both orders give the factor four multiplying this last expression.

<a id="average"></a>
## Mean of the discriminant

All \(U_k,V_k\) have uniformly bounded fourth moments on the circle.
Indeed multiplication by \(k\) preserves the uniform law.
For \(0\le r\le1\) the positive part of \(\log|1-r e(t)|\) is bounded by \(\log2\).
For \(r\le1/2\) the negative part is also bounded by \(\log 2\), and otherwise
\[
            |1-r e(t)|^2=(1-r)^2+r|1-e(t)|^2
\]
gives the integrable fourth power bound by a constant times \(1+|\log\|t\||^4\), where \(\|t\|\) is distance to the nearest integer.
The mean of \(U_k\) is zero by the root formula.
For a measurable set \(J\) of length \(0<\lambda\le1\),
\[
             \int_J |U_k(t)|\,dt\ll \lambda(1+\log(1/\lambda)).
                                                                    \tag{6}
\]
Indeed the set where \(|U_k|>s\) has length \(O(e^{-s})\) for \(s>\log2\) by the same distance estimate.
Integrate the smaller of this bound and \(\lambda\) over \(s\), also accounting for \(0\le s\le\log 2\).

Let \(w_0\) be the probability density of the equal mixture of \(\tau\) and its reflection on the circle.
It is constant \(1/(1-6a)\) off \([-3a,3a]\) and vanishes on that arc, up to endpoints.
Then \(H_k(t)=\int L_k(t,u)\,d\tau(u)=2\int U_k(t-u)w_0(u)\,du\).
Since \(H_k\) is even, (6) and the zero mean give
\[
 \begin{aligned}
      \left|\int H_k\,d\tau\right|
       &=2\left|\iint U_k(t-u)w_0(t)w_0(u)\,dt\,du\right|
                   \ll a^2(1+\log(1/a)),\\
      \left(\int|H_k|^4\,dt\right)^{1/4}&\ll a.                      \tag{7}
 \end{aligned}
\]
For the first line the constant and both mixed terms vanish on expanding the two densities as multiples of one minus the indicator of the missing arc.
The second line follows by the same expansion of one density and the integral triangle inequality in \(L^4\) for translates of \(U_k\).

Summing the off-diagonal expectation in (5) uses the identity
\[
   \sum_{i\ne j}\mathbb E L_k(t_i,t_j)
      =n^2\int H_k\,d\tau
               -\sum_i \mathbb E L_k(t_i,t'_i)
\]
for independent copies \(t'_i\) of the respective variables.
The first term is \(O(n)\) by the choice of \(a\).
If \(k\le b\), then \(|k(t_i-t'_i)|\le 1/2\), so
\[
                    \mathbb E U_k(t_i-t'_i)=\log(k/b)+O(1).
\]
In fact the two sine bounds by constant multiples of distance reduce the error to the mean of the logarithm of the distance of two independent uniform points on a unit interval, plus the bounded log of the rescaled interval length.
If \(k>b\) the fractional part of \(kt_i\) has bounded density by summing the densities over the at most \(k|I|/b+2\) inverse intervals.
Thus \(\mathbb E|U_k(t_i-t'_i)|=O(1)\) in this case.
The average distribution of \(t_i+t'_i\) has bounded density on the circle, since the sums for the \(b\) strata are supported on their doubled intervals with disjoint interiors, each with mixture weight \(1/b\) and density at most \(3b\) before mixing.
Consequently \(\sum_i\mathbb E|U_k(t_i+t'_i)|=O(n)\).
The single sums in (5) have expectation \(O(n)\) by the bounded density of \(\tau\).
The final logarithm in (5) is \(O(1+|\log\mu|)\).
Collecting terms gives
\[
          \mathbb E\mathscr D_k
             =(2d-2)k\mu+(d-2)\log^+(b/k)+O(d)                       \tag{8}
\]
with absolute error constant for all \(k\).

<a id="moments"></a>
## Fourth moments for all the powers

We prove
\[
                  \mathbb E|\mathscr D_k-\mathbb E\mathscr D_k|^4
                              \ll n^4                               \tag{9}
\]
uniformly in \(k\).
In this calculation fix \(k\), writing \(L=L_k\),
\(h_j(t)=\int L(t,u)\,d\tau_j(u)\) and \(c_{ij}=\mathbb E L(t_i,t_j)\) for \(i\ne j\).
Subtract the two conditional expectations by using
\[
       R_{ij}=L(t_i,t_j)-h_j(t_i)-h_i(t_j)+c_{ij}.
\]
It has conditional mean zero given either endpoint.
By convexity and the fourth moment of \(U_k\),
\[
             \sum_{i\ne j}\mathbb E|R_{ij}|^4
                 \ll\sum_{i\ne j}\mathbb E|L(t_i,t_j)|^4\ll n^2 .
\]
The last bound follows by adding the terms with independent copies on the diagonal and using the product of the two bounded average densities.
In the expansion of the fourth power of \(\sum_{i\ne j}R_{ij}\), any term with an index appearing just once vanishes in expectation by conditioning on the other variables.
At most four different indices are therefore involved in a contributing term.
Bound the absolute product of four factors by the mean of their fourth powers.
With a factor \(R_{ij}\) fixed in one of the four slots, there are \(O(n^2)\) ways to fill the others with at most two further distinct indices.
This proves an \(O(n^4)\) fourth moment for the sum of residual terms.

The rest of the centered sum of \(L(t_i,t_j)\) is twice the sum of the independent centered variables obtained from
\[
                         n H_k(t_i)-h_i(t_i).
\]
The sum of their fourth moments is \(O(n^5 a^4+n^2)=O(n^3)\).
For the first part use (7) and the bounded density of \(\tau\).
For the second use
\[
        \sum_i\mathbb E|h_i(t_i)|^4
           \le\sum_i\mathbb E|L(t_i,t'_i)|^4
           \le n^2\iint |L(t,u)|^4\,d\tau(t)\,d\tau(u)=O(n^2).
\]
Centering costs only a constant factor.
For independent centered real variables the fourth moment of the sum is at most the sum of fourth moments plus three times the square of the sum of second moments, by direct expansion.
The latter square is at most \(n\) times the sum of fourth moments by Cauchy–Schwarz.
This proves the required bound for the linear terms, and the same calculation with sum of fourth moments \(O(n)\) handles the two single sums in (5).
This gives (9).

With \(\eta=L_d^{-1/8}\), the probability of any failure over positive integers \(k\) of
\[
             |\mathscr D_k-\mathbb E\mathscr D_k|
                       \le\eta\,d(L_d+k\mu)
\]
is at most
\[
         O\left(\eta^{-4}\sum_{k\ge1}(L_d+k\mu)^{-4}\right)
                 \ll \frac{\eta^{-4}}{\mu L_d^3}=o(1).
\]
Here the sum is bounded by the integral starting at zero.
Choose one realization for each large \(b\), also avoiding the null events above.
Equation (8) gives (1).
For \(k\le d^{1/4}\) the second main term is at least \((1/4-o(1))d\log d\), while for \(k>d^{1/4}\) we have \(k\mu/\log d\to\infty\) uniformly.
Thus \(\mathscr D_k>0\) at every power.
For \(k\mu\le1\) we have \(\log k\le 2\log L_d\), which gives (2).
This size is compatible even with the [lower bound for the discriminant deficit in C933 v245](Yin_C_G0933_v245.md#statement), since \(s^{-1/3}\log(1/s)=o(\log d)\) uniformly for \(\mu\le s\le1\).

<a id="energy"></a>
## Folded energies and a bound for the logarithm near the gap

The [folded distance argument of C345 v987](Yin_C_G0345_v987.md#layers) gives (3).
In that proof the squarefree estimate uses integrality only to lower bound the absolute discriminant by one.
Indeed for \(0<\rho=e^{-1/d}<1\) and distinct roots \(z,w'\) of \(P_{[k]}\) it uses
\[
 \frac{|z-w'|}{\max(1,|z|)\max(1,|w'|)}
     \le \rho^{-1}|1-\rho^2\overline{w(z)}w(w')|.
\]
Summing the logarithms over ordered distinct pairs and adding the diagonal contribution to the logarithm series gives
\[
  E_d(P_{[k]})\le
      2(d-1)k\mu+(d-1)+d\log(1/(1-\rho^2))-\mathscr D_k .
\]
The positive discriminant logarithm and \(1/(1-\rho^2)\le 2d\) suffice.

Write \(M=\sqrt d\log d\).
On \(|z|=1\) consider
\[
           V(z)=\mu+\sum_{P(x)=0}\log|1-\rho^2 w(x)/z| .
\]
By expanding the logarithm and using Cauchy–Schwarz with (3) at \(k=1\),
\[
         |V(z)-\mu|
              \le \sqrt{E_d(P)}
                   \left(\sum_{j\ge1}\rho^{2j}/j\right)^{1/2}
              \ll M .
\]
For \(|z|=1\) we have \(|z-x|=\max(1,|x|)|1-w(x)/z|\).
The inequality \(|1-u|\le\rho^{-1}|1-\rho^2 u|\) for \(|u|\le1\) follows on squaring, so \(\log|P(z)|\le 1+V(z)\).
At \(z=1\), every \(|1-w(x)|\) is at least \(4a\), since \(|x|\le2\) eventually.
Changing \(w(x)\) to \(\rho^2w(x)\) changes each logarithm by \(O(1/(da))\) by the triangle inequality and \(1-\rho^2\le2/d\).
In particular \(\log|P(1)|\ge -O(M)\).

The maximum modulus principle applied inside the unit disk to \(P\) and its reversed polynomial gives \(\log|P(z)|\le O(M)+4da=O(M)\) on \(|z-1|\le4a\).
That disk contains no root.
For a sufficiently large absolute constant \(C\), the nonnegative harmonic function \(CM-\log|P|\) there has value \(O(M)\) at one.
On \(|z-1|\le2a\) it is bounded by four times that central value, by comparing its mean over the radius \(2a\) disk centered at \(z\) with the mean on the radius \(4a\) disk centered at one.
We have proved
\[
               \max_{|z|=1}|P(z)|\le e^{O(M)},\qquad
               \max_{|z-1|\le2a}|1/P(z)|\le e^{O(M)} .             \tag{10}
\]

<a id="plateau"></a>
## A polynomial nearly equal to one on a short arc

Use normalized Haar measure \(dt\) in turns on the circle, and normalized convolution on this group.
Fix \(0<\eta<1/2\) for the moment.
Take \(B=a/100\), \(A=(1+\eta)B\) and let
\[
             \phi=\frac{\mathbf 1_{[-A,A]}*\mathbf 1_{[-B,B]}}{2B}.
\]
It takes values in \([0,1]\), equals one on \(|t|\le\eta B\), vanishes off \(|t|\le A+B\) and has integral \(2A\).
Here and below intervals near zero are taken modulo one.
The sum of absolute Fourier coefficients of \(\phi\) is at most \(\sqrt{A/B}=\sqrt{1+\eta}\), by the convolution formula and Cauchy–Schwarz for the two coefficient lists.
For each indicator the sum of squares is bounded by its integral by orthogonal projection onto finite sets of exponentials and passage to the supremum.
The support satisfies \(|e(t)-1|\le 2\pi(A+B)<a/5\).

Take
\[
       s=\lceil \sqrt d(\log d)^{5/4}\rceil,\qquad
       p=\lceil 1000/a\rceil,\qquad
       R(z)=p^{-1}\sum_{j=0}^{p-1}z^j .
\]
Use the nonnegative kernel
\[
           K(z)=\frac{R(z)^s R(z^{-1})^s}
                         {\int_{\mathbb T}|R|^{2s}\,d\nu}
              \quad (|z|=1),\qquad d\nu(e(t))=dt .
\]
It has integral one and largest absolute exponent at most \(s(p-1)\).
The denominator is the sum of squares of the coefficients of \(R^s\).
There are at most \(sp\) coefficients and their sum is one.
By Cauchy–Schwarz and the geometric sum,
\[
              K(z)\le sp\,\min(1,2/(p|1-z|))^{2s}.                 \tag{11}
\]

For fixed \(\eta>0\) the mass of \(K\) on \(\|t\|\ge\eta B/2\) is at most \(e^{-c_\eta s}\) eventually for some \(c_\eta>0\).
To verify this stronger statement, on \(\|t\|\ge 1/p\) use \(|1-e(t)|\ge4\|t\|\) in (11).
In the remaining region set \(v=p\|t\|\).
Then \(\eta Bp/2\le v\le1\), so \(v\ge5\eta\) when the region is nonempty.
The modulus of \(R(e(t))\) is \(|\sin(\pi v)|/(p|\sin(\pi v/p)|)\).
It converges uniformly on \([5\eta,1]\) when nonempty to \(|\sin(\pi v)|/(\pi v)\), whose supremum there is strictly less than one.
The factor \(sp\) has logarithm \(o(s)\).
Thus \(J=\phi*K\), regarded as a Laurent polynomial on the circle, satisfies
\[
       0\le J\le1,\quad \|J\|_1\le\sqrt{1+\eta},\quad [X^0]J=2A,
       \qquad |1-J(e(t))|\le e^{-c_\eta s}\quad(|t|\le\eta B/2).      \tag{12}
\]
The coefficient bound uses \(|\widehat K(j)|\le1\).
The coefficients are real by evenness and reality.
For \(r=|z-1|/a\ge1/2,\ |z|=1\), every \(y\) on the support of \(\phi\) satisfies \(|z-y|\ge 3ra/5\).
Hence
\[
                           |J(z)|\le sp\, (1/(200r))^{2s}            \tag{13}
\]
by (11).

<a id="inverse"></a>
## Preserving the values at every root

Let \(T\) be the Taylor polynomial of \(1/P\) at one through degree \(s-1\).
It has real coefficients.
By the Cauchy coefficient estimate on \(|z-1|=2a\) and (10), the coefficient at \((X-1)^j\) is bounded by \(e^{O(M)}(2a)^{-j}\).
Define
\[
                              F=1-PTJ .
\]
It satisfies \(F(x)=1\) at every root since they are all nonzero.
For \(|z|=1,\ |z-1|\le a/2\), the Taylor remainder and \(M=o(s)\) give
\[
                   |1-P(z)T(z)|\le e^{O(M)}\tfrac43 4^{-s}.
\]
For \(r=|z-1|/a\ge1/2\), we have
\[
             |1-P(z)T(z)|\le 1+s e^{O(M)}\max(1,r/2)^s.
\]
Use (13) in this second range.
The quantity \(\max(1,r/2)/(200r)^2\) is bounded strictly below one there.
Together with \(J\le1\) in the first range these inequalities give, for an absolute \(c>0\),
\[
                       \|F-(1-J)\|_\infty\le e^{-cs}                 \tag{14}
\]
on the circle for all sufficiently large \(d\).
The span of the combined supports is \(O(d+sp)=O(d(\log d)^{7/4})\) with absolute implied constant.
In particular \(D\mu/d\to0\).
Every coefficient of the error is bounded by (14), by integrating against the corresponding exponential.
Thus \(\|F-(1-J)\|_1=o(1)\).
We have
\[
          \|F\|_1\le1+\sqrt{1+\eta}+o(1),\qquad
          \|F\|_1\ge 2|[X^0]F|-|F(1)|=2-o(1).
\]
The last equality follows from (12) and (14).
The same estimates give \(|F(e(t))|\le 2e^{-\min(c,c_\eta)s}\) on \(|t|\le\eta B/2\), with \(|F|\le1+e^{-cs}\) everywhere else.
For fixed \(\eta>0\) this gives \(m(F)\to-\infty\) since \(as\to\infty\).
By first taking each fixed \(\eta=1/j\), \(j\ge3\), and then increasing \(j\) sufficiently slowly with \(b\), one obtains (4) with the same absolute span bound.
For instance choose increasing thresholds so that for all \(b\) past the threshold for \(j\), the fixed choice \(1/j\) gives \(m(F)<-j\) and the two errors in the coefficient bounds have magnitude below \(1/j\).

<a id="limits"></a>
## Scope of the test

The failure of integrality is explicit in the trace and the construction of the real evaluation kernel uses the actual real coefficients of \(P\).
The [integral rounding on a Galois orbit](Yin_C_G1036_v6.md#approximation) requires the rational structure of that kernel and does not apply to this model.
Consequently (1)–(4) rule out an inference from the displayed analytic data and power discriminant bounds alone, leaving the corresponding question about algebraic units open.

## Assessment history

### Decision a-real-model-for-all-the-power-discriminants

| Field | Value |
| --- | --- |
| date | 2027-01-01T18:32 |
| status | proved |
| reason | I accept (1) through (4) and the limitations after R3404 and R3405. The same choice of stratified samples satisfies every power inequality because the fourth moment gives a summable union bound at the prescribed measure. The ordered pair formula includes both real roots and both orientations of each conjugate pair. The Taylor inverse and the convolution produce bounded coefficient sum with a loss on a short arc, while the power discriminants remain large. The trace is allowed to be nonintegral. This identifies a missing arithmetic restriction in arguments using these inequalities alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1036 v9](#statement) | A real reciprocal example testing simultaneous power discriminants, folded energies and bounded coefficient cost. |
| argument | [Angles](#angles) | Independent samples in each interval. |
| argument | [Discriminants](#average) | Diagonal terms and expectation. |
| argument | [All powers](#moments) | Conditional centering and the countable union. |
| argument | [Gap](#energy) | Smoothing and control near one. |
| argument | [Cutoff](#plateau) | Convolution and coefficient sum. |
| argument | [Interpolation](#inverse) | Exact values and unbounded loss. |
| argument | [Integrality](#limits) | Absent arithmetic input. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Strict record and degree hypotheses. |
| dependency | [C1036 v5](Yin_C_G1036_v5.md#statement) | Dominant coefficient threshold. |
| dependency | [C933 v245](Yin_C_G0933_v245.md#statement) | Discriminant deficit for comparison only. |
| dependency | [C345 v987](Yin_C_G0345_v987.md#layers) | Folded energy estimate using the discriminant. |
| dependency | [C1036 v6](Yin_C_G1036_v6.md#approximation) | Limits on integral rounding. |
| review | [R3404](../audits/reviews/Yin_R_G3404_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3405](../audits/reviews/Yin_R_G3405_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-a-real-model-for-all-the-power-discriminants)
