---
author: Yin
---

# Angular traces up to the first unequal coefficient and local pair counts of a powered unit

<a id="angular-band"></a>
## A frequency bound without a restriction on the house

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\), with \(|P(0)|=1\) and \(\varepsilon=m(P)>0\).
Fix a prime \(p\) and a positive integer \(a\).
Write \(F,G\) for the reversals of the full power polynomials \(P_{[a]},P_{[pa]}\), and let \(r\) be the first index where their coefficients differ.
Let \(\theta_i\in\mathbb R/\mathbb Z\) be the arguments of the roots of \(P_{[a]}\) in turns, with multiplicities, and put \(s(k)=\sum_i e^{2\pi i k\theta_i}\).
Set
\[
 J=1+v_p(a),\qquad M=(p+1)a\varepsilon,\qquad
 \Lambda=(e^{-M}p^J-1-2M)_+.
\]
Then
\[
 \left(\sum_{k=1}^r |s(pk)-s(k)|^2\right)^{1/2}\ge r\Lambda,\qquad
 \max_{1\le k\le r}|s(pk)-s(k)|\ge\sqrt r\,\Lambda .                 \tag{1}
\]
The traces are real by conjugation.
The range ends at the actual coefficient index \(r\) and permits arbitrarily many exterior roots and collisions of the powered roots.

Use the reflection factors and the polynomial \(T_r\) from the [first unequal coefficient calculation](Yin_C_G0917_v5.md#coefficient).
In its notation \(c=[z^r](G-F)\), \(U=B_F B_G=\sum_{j\ge0}u_jz^j\), and
\[
 T_r(w)=\frac1r\sum_{k=1}^r u_{r-k}w^k,\qquad
 \sum_{j\ge0}|u_j|^2=e^{2M},\qquad \sup_{|w|\le1}|T_r'(w)|\le e^M .
\]
The Parseval identity here follows from \(|U|=e^M\) on the circle.
The coefficient comparison expresses \(c\) as a term of absolute value at most \(e^M\) minus the difference of the sums of \(T_r\) on the two reflected lists.
Each reflected point has the same direction as its original root parameter \(\gamma\), and its distance to that direction is \(1-e^{-|\log|\gamma||}\le|\log|\gamma||\).
For each of the two full lists, the unit constant term makes the sum of the absolute logarithmic radii twice its Mahler measure.
Replacing both reflected lists by their directions consequently changes the difference of the sums by at most \(2Me^M\).
The [power congruence used on the full lists](Yin_C_G0917_v5.md#powers) gives \(|c|\ge p^J\), since the unequal measures guarantee \(F\ne G\).
It follows that
\[
 r e^M\Lambda
 \le\left|\sum_{k=1}^r u_{r-k}\{s(pk)-s(k)\}\right|
 \le e^M\left(\sum_{k=1}^r|s(pk)-s(k)|^2\right)^{1/2}.
\]
Cauchy–Schwarz gives both assertions in (1).

<a id="pair-variance"></a>
## A two-scale excess of angular pairs on the original powered list

For \(0<y\le1/2\), let \(A_y(t)\) count the \(\theta_i\) in the half-open arc \([t,t+y)\), with turns taken modulo one.
Write \(\rho\) for shortest circular distance in turns and integrate against probability Haar measure.
The centered number variance has an exact expression in terms of ordered pairs, including the diagonal.
\[
 V(y)=\int (A_y(t)-dy)^2\,dt
     =\sum_{i,j}(y-\rho(\theta_i,\theta_j))_+-d^2y^2 .
\]
Indeed the common set of starting points whose arc contains both \(\theta_i,\theta_j\) has length \((y-\rho(\theta_i,\theta_j))_+\).
Set \(x=1/(2r)\).
Then
\[
 \sqrt{V(x)}+p\sqrt{V(x/p)}\ge\frac{\sqrt2}{\pi}\Lambda,\qquad
 \max\{V(x),V(x/p)\}\ge\frac{2\Lambda^2}{\pi^2(p+1)^2}.              \tag{2}
\]
Thus at one of these two lengths the weighted pair count is at least \(d^2y^2+2\Lambda^2/(\pi^2(p+1)^2)\).
The contribution of identical indices before centering is \(dy\).

Let \(D_y(t)\) be the difference between the arc counts of the \(\theta_i\) and of the \(p\theta_i\).
Its mean is zero.
The modulus of the \(k\)-th Fourier coefficient for \(k\ne0\) is \(|s(pk)-s(k)||\sin(\pi k y)|/(\pi |k|)\).
For \(0<y\le1/(2r)\) and \(1\le k\le r\), one has \(\sin(\pi k y)\ge2ky\).
Parseval, both frequency signs and (1) yield
\[
                       \|D_y\|_2\ge(2\sqrt2/\pi)\,r y\,\Lambda.
\]
In particular some arc of length \(x\) has an absolute count difference at least \(\sqrt2\Lambda/\pi\).
The second list's count at length \(x\) is \(\sum_{\ell=0}^{p-1} A_{x/p}((t+\ell)/p)\).
After centering, Cauchy–Schwarz on these \(p\) terms and integration give a squared norm at most \(p^2V(x/p)\).
The triangle inequality with the first list's centered count now gives (2).

For example, if \(V(y)\le Cdy\) at both tested lengths, then
\[
                          r\Lambda^2\le
                  \frac{\pi^2}{4}(1+\sqrt p)^2 C d .                  \tag{3}
\]
This follows by inserting \(\sqrt{Cdx}(1+\sqrt p)\) in (2).
If \(a\varepsilon\le v\) and \(J\) is sufficiently large in terms of \(p,v\), such a local variance bound requires the first unequal coefficient to occur by \(O_{p,C,v}(d/p^{2J})\).
All the counts in this test use only the phases of \(P_{[a]}\).

There is also a window consequence for this single-list variance.
Fix \(0<u<v\), let \(I=\{a\ge1:u<a\varepsilon<v\}\), \(N=|I|\), and for each exponent write \(V_a^*=\max\{V(1/(2r)),V(1/(2pr))\}\) with its own \(r\) and list.
After deleting any \(h<N\) indices, the surviving set \(I'\) satisfies
\[
              \frac1N\sum_{a\in I'}\min\{V_a^*,N^2\}
                        \gg_{p,v}\frac{N}{h+1}                         \tag{4}
\]
for \(N/(h+1)\) sufficiently large in terms of \(p,v\).
Choose the largest \(p^j\le N/(8(h+1))\).
Subtracting the counts of multiples of \(p^{j+1}\) from those of \(p^j\) shows that at least \((1-1/p)N/p^j-2-h\ge N/(4p^j)\) surviving exponents have exact valuation \(j\).
At those indices (2) gives \(V_a^*\gg_{p,v}p^{2j}\) because \(M\le(p+1)v\).
Truncation at \(N^2\) preserves this lower bound up to a fixed constant, and \(p^j>N/(8p(h+1))\) proves (4).
The estimate gives a necessary concentration of angular pairs on hypothetical long windows of degree-preserving reciprocal units.
Whether every such unit admits the upper bounds that would exclude long windows remains open.

## Assessment history

### Decision angular-trace-band

| Field | Value |
| --- | --- |
| date | 2026-12-10T12:38 |
| status | proved |
| reason | The first unequal coefficient controls angular traces up to its index and forces a lower bound on the local count variance in a power window. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Angular traces through the first unequal coefficient](#angular-band) | Angular traces through the first unequal coefficient. |
| argument | [Local ordered pairs and deletion in a power window](#pair-variance) | Local ordered pairs and deletion in a power window. |
| dependency | [Disk reflection and Fejér polynomial](Yin_C_G0917_v5.md#coefficient) | Disk reflection and Fejér polynomial. |
| dependency | [Integral power congruence and radial cost](Yin_C_G0917_v5.md#powers) | Integral power congruence and radial cost. |
| review | [Independent review](../audits/reviews/Yin_R_G1173_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-angular-trace-band)
