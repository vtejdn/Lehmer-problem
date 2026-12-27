---
author: Yin
---

# An integral change that lowers Mahler measure and a restriction on its iteration

<a id="origin"></a>
## Which changes can be combined?

On 27 December 2026 UTC a strategy delegate for Sheng Yin proposed a centered exchange in a negative Salem completion and a grid test for a family of changes all in the same direction.
I developed this argument for [the mixed-sign question](../strategies/Yin_S_G0036.md#mixed) under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) and [common contract](../tasks/Yin_T_G0002_v1.md#contract).
I use the full distribution of each grid summand to give a separate lower bound for each choice of frequencies, and then examine the two signs for arbitrary reciprocal inputs.
The infimum of positive total logarithmic measures over all integer polynomials is the quantity at issue.

<a id="statement"></a>
## A strict decrease and a uniform gap for one direction

Write \(m\) for the [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with probability arclength \(\nu\), natural logarithms and the leading coefficient included.
Let \(q\ge5\) be odd, and write
\[
 P_q(z)=1+z^{2q}-\sum_{j=1}^{q-2}z^{2j+1},\qquad
 X_{q,r}(z)=z^{q-r}(1-z^r)^2\quad(1\le r<q),\qquad
 Q_q=P_q+X_{q,2}.
\]
The polynomials are integral.
The change \(Q_q\mapsto P_q\) restores the coefficients \(-1\) at \(q-2,q+2\) and increases the coefficient at \(q\) by two.
It preserves the degree, the two extreme coefficients, reciprocity and the value at one.
For \(\vartheta>1\) satisfying \(\vartheta^3-\vartheta-1=0\),
\[
 \begin{gathered}
        0<m(P_q)<\log\vartheta,\qquad
        m(P_q)\longrightarrow\log\vartheta,\qquad
        \lim_{q\to\infty}m(Q_q)>\log\vartheta .
 \end{gathered}
 \tag{1}
\]
In particular the change strictly decreases the positive measure for all sufficiently large odd \(q\).
For \(q\equiv5\bmod\operatorname{lcm}(1,\ldots,288)\) the smaller output is an irreducible Salem polynomial.

For nonnegative integers \(b_r\), put
\[
             R=P_q+\sum_{1\le r<q}b_r X_{q,r},\qquad B=\sum_r b_r .
\]
Then \(m(R)\) has a uniform positive lower bound over all these choices.
For \(B\ge1\) the following estimate counts the zeros of individual terms on the grid.
\[
 \begin{gathered}
      \rho_r=q^{-1}\#\{z:z^q=-1,\ z^r=1\},\\
      \boxed{\quad m(R)\ge
       \left(1-\sum_r\frac{b_r}{B}\rho_r\right)\log B-4\log2
                  \ge\tfrac23\log B-4\log2 .\quad}
 \end{gathered}
 \tag{2}
\]
For \(q\) prime one can replace the last coefficient \(2/3\) by \(1-1/q\).
The full polynomial is charged in every case.

<a id="decrease"></a>
## The limit after one change

Set \(f(z)=z^3-z-1\), \(f^*(z)=z^3 f(1/z)=1-z^2-z^3\).
The geometric sum gives
\[
          (z^2-1)P_q=z^{2q-1}f-f^* .
\]
Use [the negative completions of the cubic Pisot polynomial](Yin_C_G0345_v131.md#minus) with exponent \(2q-1\ge9\).
The polynomial on the right has a unique outer root in \((1,\vartheta)\) and these roots increase to \(\vartheta\).
The remaining factors outside its Salem minimum are cyclotomic.
Since \(m(z^2-1)=0\), this proves the first two claims of (1).

For the other polynomial set
\[
           F(z,Y)=z^{-1}f(z)Y^2+z^{-2}(z^2-1)^3 Y-f^*(z).
\]
Then \(F(z,z^q)=(z^2-1)Q_q(z)\).
At \(|z|=1\), the leading and constant coefficients in \(Y\) have the same nonzero modulus, since the cubic has no unit-circle zero.
The middle coefficient at \(z=\mathrm i\) has modulus \(8>2\sqrt5=2|f(\mathrm i)|\).
This strict inequality persists on an open arc.
The sum of two roots of modulus at most one has modulus at most two, so the quadratic has an exterior root on the arc.
By the [root formula in the second variable](../audits/literature/Hay59/Yin_U001.md#hay59-u001), its logarithmic integral there exceeds \(\log|f(z)|\) on this arc and is at least that value everywhere.
Integration gives \(m(F)>m(f)=\log\vartheta\).
By [Lawton's theorem, Den09, Theorem 14](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) applied to the fixed Laurent polynomial and columns \((1,q)^t\), we have \(m(Q_q)\to m(F)\).
This proves (1).

<a id="irreducibility"></a>
## A progression of irreducible smaller outputs

For \(x=z+z^{-1}\) one has
\[
                 z^{-5}P_5(z)=x^5-5x^3-x^2+5x+1 .
\]
The polynomial in \(x\) is irreducible modulo two.
Indeed neither zero nor one is a root, and the remainder modulo \(x^2+x+1\) is \(x\).
These exclude all possible irreducible factors of degrees one and two, one of which would occur in a reducible quintic.
Its integer value at two is \(-1\), so it has a real root above two.
It therefore cannot have a root of the form \(\zeta+\zeta^{-1}\) with \(\zeta\) a root of unity, since all the conjugates of such a trace belong to \([-2,2]\).
Thus \(P_5\) has no torsion zero.

For every root of unity \(\zeta\) occurring in \(z^{2q-1} f-f^*\), the [fixed seed order bound](Yin_C_G0147_v26.md#seed) gives \(\operatorname{ord}\zeta\le32\cdot3^2=288\).
This uses the order calculation at a cyclotomic zero, valid for every exponent, independently of the large-exponent resultant conclusion there.
On the indicated progression \(2q-1\equiv9\bmod\operatorname{ord}\zeta\), so the only possibilities are \(1,-1\) by the case \(q=5\).
But \(P_q(1)=4-q\) and \(P_q(-1)=q\).
Neither vanishes, and the description of the nontorsion factors above proves the claim.

<a id="direction"></a>
## Positive summands on a cyclic grid

Write \(\mathbb E_q\) for the mean over \(\zeta^q=-1\).
For \(\zeta\ne-1\) on this grid one has \(\sum_{j=0}^{q-1}\zeta^{2j+1}=0\).
Removing the first and last terms gives
\[
 P_q(\zeta)=|1+\zeta|^2,\qquad
 X_{q,r}(\zeta)=|1-\zeta^r|^2 .
\]
The second formula holds also at \(-1\), where \(P_q(-1)=q\).
Thus the baseline \(P_q(\zeta)\) is positive everywhere.
The product of \(|1+\zeta|\) over the grid apart from \(-1\) is \(q\), by the derivative of \(z^q+1\) at \(-1\).
For \(x>0\) put \(\log^-x=\max(0,-\log x)\).
We get \(\mathbb E_q\log^- P_q\le 2\log2\), since the mean of the logarithms away from \(-1\) is nonnegative and \(|1+\zeta|\le2\).

Let \(h=\gcd(r,q)\), \(m=q/h\).
The multiset of \(\zeta^r\) on the grid consists of all \(m\)-th roots of \((-1)^{r/h}\), each \(h\) times.
This follows by writing \(\zeta=\exp(\pi\mathrm i/q)\exp(2\pi\mathrm i j/q)\).
If \(r/h\) is odd, \(\rho_r=0\) and \(\prod_\zeta |1-\zeta^r|=2^h\).
If \(r/h\) is even then \(\rho_r=1/m\), and the product excluding zeros is \(m^h\) by evaluating the derivative of \(z^m-1\) at one.
In this second case \(m\ge3\), since \(q\) is odd and \(1\le r<q\).
For prime \(q\) we have \(m=q\).

For each \(r\), on the points where \(X_{q,r}\) is nonzero use \(P_q+B X_{q,r}\ge B X_{q,r}\).
On the other points use the baseline.
The preceding products show
\[
        \mathbb E_q\log(P_q+B X_{q,r})
                           \ge(1-\rho_r)\log B-2\log2 .
\]
Here the extra logarithmic sum on the nonzero part of the grid is nonnegative.
By concavity of the logarithm with weights \(b_r/B\),
\[
         \mathbb E_q\log R\ge
          \sum_r (b_r/B)\mathbb E_q\log(P_q+B X_{q,r}).
\]
Since \(\deg R=2q\), the [grid upper bound](Yin_C_G0147_v202.md#grid) is \(\mathbb E_q\log R\le m(R)+2\log2\).
This proves (2).

The identity \(R(1)=4-q<0\) and the monic leading coefficient give a real zero above one.
If any sequence of these positive measures tended to zero, (2) would bound \(B\).
Then \((z^2-1)R\) has at most \(6+6B\) occupied exponents by the two-row identity and the three terms of each \(X_{q,r}\).
Its measure is \(m(R)\).
The gap in [Dobrowolski, Theorem 1](../audits/literature/Dob06/Yin_U001.md#sparse-measure) at bounded term count excludes that sequence.

<a id="mixed"></a>
## A dyadic comparison for arbitrary shrinking records

Consider [shrinking strict records](Yin_C_G0933_v35.md#records) of degree \(d=2g\) with monic irreducible reciprocal minimum \(P\), \(P(0)=1\) and \(\mu=m(P)\to0^+\).
Let \(n\) be the smallest power of two greater than \(g\).
Then \(g<n\le2g\).
Put
\[
  R(z)=(1-z^{n-g})^2P(z)
      =(1-z^n)^2+\sum_{1\le r<n} c_r z^{n-r}(1-z^r)^2,\qquad
  \Lambda=\ell(R).
\]
Here and below the notation \(R\) refers to this new family.
Indeed \(R\) is monic reciprocal of degree \(2n\) and \(R(1)=0\).
The \(c_r\) are the coefficients at \(n-r\), reciprocity gives their counterparts and the value at one determines the central coefficient.
Conversely all monic reciprocal polynomials of degree \(2n\) with a zero at one have this representation.
The padding leaves \(m(R)=\mu\).

Write \(c_r^\pm=\max(0,\pm c_r)\) and \(B_\pm=\sum_r c_r^\pm\).
Use the uniform mean \(\mathbb E_n\) on \(\zeta^n=-1\), where all points have order \(2n\).
In particular \(R(\zeta)\ne0\) since \(P\) has no torsion root and \(0<n-g<n\).
Define
\[
  A_+(\zeta)=4+\sum_r c_r^+|1-\zeta^r|^2,\qquad
  A_-(\zeta)=\sum_r c_r^-|1-\zeta^r|^2,\qquad
  \Delta(\zeta)=\frac{|A_+(\zeta)-A_-(\zeta)|}{A_+(\zeta)+A_-(\zeta)} .
\]
Then the following estimates hold on the tail, using grid probability for the norms.
\[
 \begin{gathered}
     B_\pm=\Lambda/4+O(\mu^{1/4}\Lambda),\qquad
     \left\|2A_\pm/\Lambda-1\right\|_2\ll\mu^{1/4},\qquad
     \mathbb E_n\left|\log(2A_\pm/\Lambda)\right|\ll\mu^{1/4},\\
     \boxed{\quad
       \mathbb E_n\log(1/\Delta)=\log\Lambda+O(1),\qquad
       \mathbb E_n\big|\log(1/\Delta)-\log\Lambda\big|
                   \gg\mu^{-1/3} .
       \quad}
 \end{gathered}
 \tag{3}
\]
Thus a candidate for a shrinking record must give a large absolute deviation of the logarithmic cancellation from its mean even though the two individual positive sums concentrate after normalization.

<a id="mass"></a>
## Concentration of each positive sum

For the length statement use [C345 v186, (1)](Yin_C_G0345_v186.md#statement) on the multiple \(R\) of width \(2n\le2d\).
The effective support there is \(\Lambda^2/\sum_j |[z^j]R|^2\).
Consequently
\[
             \sum_j |[z^j]R|^2\ll\sqrt\mu\,\Lambda^2 .
 \tag{4}
\]
In particular \(1\ll\mu^{1/4}\Lambda\) by an endpoint.
If \(a\) is the central coefficient then \(|a|\ll\mu^{1/4}\Lambda\),
\(2(B_++B_-)=\Lambda-2-|a|\) and \(2(B_+-B_-)=-2-a\).
These give the first estimate in (3).
In particular both signs occur eventually, so \(A_\pm>0\) at every grid point.

The grid means of \(A_+,A_-\) are \(4+2B_+,2B_-\).
After removing the means the other terms are sums of \(-c_r^\pm(\zeta^r+\zeta^{-r})\).
The powers \(1,\zeta,\ldots,\zeta^{n-1}\) are orthonormal as functions on this grid.
Using \(\zeta^{-r}=-\zeta^{n-r}\), the two lists of powers give a squared norm at most \(4\sum_r(c_r^\pm)^2\).
This and (4) yield the second bound of (3).

For \(r<n\) positive the values of \(\zeta^r\) on the grid run uniformly over the \(m\)-th roots of \(-1\), where \(m=n/\gcd(r,n)\ge2\).
Indeed \(r/\gcd(r,n)\) is odd.
There is an absolute upper bound for
\[
                     \mathbb E_n |1-\zeta^r|^{-1/2}.
\]
Order the angular distances from one in this smaller grid.
The \(j\)-th distance is at least a constant times \(j/m\), and chord length is at least \(2/\pi\) times angular distance up to \(\pi\).
The bound follows by summing \(O(\sqrt{m/j})\) and dividing by \(m\).
Let \(X=2A_+/\Lambda\) or \(X=2A_-/\Lambda\).
Drop the additive four when present and use convexity of \(x^{-1/4}\) with weights \(c_r^\pm/B_\pm\).
Since \(B_\pm\asymp\Lambda\), this gives \(\mathbb E_n X^{-1/4}\ll1\).
Also \(X\) is bounded above.
Thus \(\|\log X\|_2\ll1\) since \(|\log x|^2\ll x^{-1/4}\) on \(0<x\le1\).
On \(X\ge1/2\) use \(|\log X|\le2|X-1|\).
On the complementary event use Cauchy–Schwarz and its probability \(O(\mu^{1/2})\) from the second estimate of (3).
This proves the third estimate there.
In particular
\[
        \mathbb E_n\left|\log\frac{A_++A_-}{\Lambda}\right|
                         \ll\mu^{1/4}
 \tag{5}
\]
since their normalized average lies between the two normalized values at each point.

<a id="cancellation"></a>
## Logarithmic deviation on the whole grid

On this grid \(R(\zeta)=A_+(\zeta)-A_-(\zeta)\).
The integer resultant and [the grid bound](Yin_C_G0147_v202.md#grid) give
\[
                 0\le \mathbb E_n\log|R|\le\mu+2\log2.
\]
Together with (5) this proves the formula for the mean logarithmic cancellation.
To estimate its deviation take \(F=1\) in [C933 v183, (18)](Yin_C_G0933_v183.md#separation).
This gives \(\int\log^-|P|\,d\nu\gg\mu^{-1/3}\), and adding \(\mu\) gives the same lower bound for \(\int\log^+|P|\,d\nu\).
The integral of the absolute logarithm of \(|1-z^{n-g}|\) is bounded by an absolute constant by circle invariance.
Since taking the positive part is Lipschitz, \(\int\log^+|R|\,d\nu\gg\mu^{-1/3}\).
Apply the reverse estimate in [C147 v202, (1)](Yin_C_G0147_v202.md#grid) to \(R,1\) of degrees at most \(2n\).
Both have bounded measure and no grid zeros, so the grid mean of \(\log^+|R|\) differs from its integral by at most an absolute constant.
Thus \(\mathbb E_n\log^-|R|\gg\mu^{-1/3}\) as well.
By the triangle inequality and (5),
\[
 \mathbb E_n|\log(1/\Delta)-\log\Lambda|
   \ge\mathbb E_n|\log|R||-
       \mathbb E_n\left|\log\frac{A_++A_-}{\Lambda}\right|
   \gg\mu^{-1/3}.
\]
This completes (3).

<a id="limits"></a>
## Scope of the test

The decreasing pair in (1) approaches a positive limit on the smaller side.
The obstruction (2) permits arbitrary coefficients of the prescribed sign and controls the entire output.
The necessary conditions in (3) allow both signs on the original records and apply only with the indicated padding and scale.
They supply no sequence with the full measure tending to zero and no upper bound on the logarithmic deviation that would contradict (3).

## Assessment history

### Decision exchange-and-mixed-grid

| Field | Value |
| --- | --- |
| date | 2026-12-27T18:41 |
| status | proved |
| reason | I accept (1) through (5) after R2352. The limit of the smaller outputs stays positive, the nonnegative family has a uniform positive gap, and the mixed estimates retain the actual grid and integer signs. The latter force cancellation on hypothetical records without producing such records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C941 v2](#statement) | A strict decrease, a gap in one direction and the mixed grid comparison. |
| argument | [Exchange](#decrease) | The limits for the two polynomials and the strict decrease. |
| argument | [Progression](#irreducibility) | The trace reduction and the torsion exclusion. |
| argument | [One direction](#direction) | The grid with possible individual zeros and the bounded support reduction. |
| argument | [Both signs](#mixed) | Dyadic padding of every strict record under consideration. |
| argument | [Weights](#mass) | Control of coefficient concentration and inverse moments on the grid. |
| argument | [Logarithms](#cancellation) | Grid averages and the lower bound for the deviation. |
| argument | [Scope](#limits) | The limits of iteration in this family. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure. |
| dependency | [C345 v131](Yin_C_G0345_v131.md#minus) | The negative Salem completion. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen's formula for the limiting comparison. |
| dependency | [Den09 U002](../audits/literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | The fixed Laurent specialization limit. |
| dependency | [C147 v26](Yin_C_G0147_v26.md#seed) | The progression and initial trace polynomial. |
| dependency | [C147 v202](Yin_C_G0147_v202.md#grid) | The grid bound for the full polynomial. |
| dependency | [Dob06](../audits/literature/Dob06/Yin_U001.md#sparse-measure) | The bounded support gap for the whole product. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | The strict record reduction. |
| dependency | [C345 v186](Yin_C_G0345_v186.md#statement) | The width and effective support inequality on a multiple. |
| dependency | [C933 v183](Yin_C_G0933_v183.md#separation) | The growing logarithmic deviation on the padded grid. |
| review | [R2352](../audits/reviews/Yin_R_G2352_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-exchange-and-mixed-grid)
