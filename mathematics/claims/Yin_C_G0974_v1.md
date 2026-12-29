---
author: Yin
---

# Four small polynomials on concentric disks

<a id="test"></a>
## The radial estimate

On 29 December 2026 UTC I tested [the four terms in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) in draft D173 as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether the radial bound used at [the first scale for three terms](Yin_C_G0345_v1027.md#euler) survives when the span has dimension three.
The estimate below works at comparable, separated orders.
On a fixed smaller disk one can also bound each entry relative to an entry nonzero at the origin unless the first two rows split into two cancelling pairs.
The [case of monomial shifts](#shifts) distinguishes this conclusion from estimates after removing all shifts.

Take nonzero \(f_1,\ldots,f_4\in\mathbb Z[z]\) with sum zero, any three linearly independent over \(\mathbb Q\), and at least one nonzero constant term.
One may first divide out their common polynomial gcd, which only decreases the sum \(\mu=\sum_i m(f_i)\) of the [total logarithmic Mahler measures](../audits/literature/Den09/Yin_U001.md#mahler-measure).
Write \(f_i=z^{a_i}c_i P_i\) with \(P_i(0)=1\) and \(c_i\) a nonzero integer.
Use probability arclength \(\nu\), natural logarithms and
\[
 m_r(F)=\int\log|F(r\zeta)|\,d\nu(\zeta),\qquad
 h(r)=\int\log\max_i|f_i(r\zeta)|\,d\nu(\zeta).
\]
Put \(r_N=e^{-1/N}\) and \(H_N=h(r_N)\) for \(N\ge1\).

The coefficient rows \(([z^k]f_i)_i\) increase in rank at precisely three orders \(0,p,q\) with \(0<p<q\).
On these rows all three-column minors have the same absolute value \(\Delta\ge1\), by the sum relation and integrality.
In particular \(a_i\le q\).
With an absolute constant,
\[
 \boxed{\quad H_N\ll 1+\mu+\log^+(N/q)
             +\log^+\frac{q^2}{\Delta p(q-p)}.\quad}                 \tag{1}
\]
Here \(\log^+ x=\log\max(1,x)\).
Replacing the entries by \(P_i\) in the left side costs at most one more on the right, by using \(\max(N,q)\) for the comparison radius.
Indeed the mean log maximum of finitely many polynomials is nondecreasing with the radius, by applying the [Poisson majorant](Yin_C_G0147_v199.md#separation) to every entry and taking the maximum.
At radius \(r_M\) for \(M\ge q\), removing the monomials adds at most \(q/M\) and removing the \(c_i\) cannot increase any modulus.

<a id="determinant"></a>
## The derivative calculation

The [unreviewed calculation in L486](../ledger/Yin_L_G0486_v1.md#question) motivates the choice of derivative scales.
We give the estimates here independently.
Use the [omitted-column Wronskians](../audits/literature/BM86/Yin_U001.md#minimal-relation) and the [coefficient calculation of L486](../ledger/Yin_L_G0486_v1.md#minor).
For \(\theta=z\,d/dz\) let \(W\) be the determinant on any three columns with rows \(f_i,\theta f_i,\theta^2 f_i\).
Changing the omitted column only changes a sign.
Expanding in increasing triples of exponents gives the corresponding coefficient minor times their Vandermonde determinant.
A nonzero minor requires its indices to be at least \(0,p,q\) respectively, so
\[
                 W=\pm\Delta pq(q-p)z^{p+q}+O(z^{p+q+1}).          \tag{2}
\]

Suppose \(N\ge q\).
Divide each column by its function and the last two rows by \(N,N^2\), respectively.
Let \(L\) be the maximum of one and the moduli of all four resulting determinants.
The entries needed to bound \(L\) are differences of logarithmic derivatives.
In fact, writing \(u_i=\theta\log(f_i/f_1)/N\) and \(v_i=\theta^2\log(f_i/f_1)/N^2\), row operations give rows \(1,u_i,u_i^2+v_i\).
The identity follows by subtracting the first logarithmic derivative of \(f_1\) in the second row, then removing the constant and linear terms from the last row, with the same scaling.

We have
\[
       \int\log L(r_N\zeta)\,d\nu
                  \ll 1+\mu+\log(1+H_{2N}).                        \tag{3}
\]
Here are details of the [dilation estimate](Yin_C_G0917_v100.md#dilation) for these two derivative orders, as in [L486](../ledger/Yin_L_G0486_v1.md#estimate).
On the larger circle of radius \(r_{2N}\), the mean absolute log modulus of \(c_iP_i/(c_1P_1)\) is at most \(2(H_{2N}+1)\).
This follows by subtracting each log modulus from their common maximum, since the individual means after removing monomials are nonnegative by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
After scaling this circle to the unit circle, reflect the interior zeros of both polynomials using the [finite Blaschke factors and Poisson formula](Yin_C_G0917_v86.md#outer).
On \(|w|=e^{-1/(2N)}\), the \(j\)-th Euler derivative of the analytic kernel \((\zeta+w)/(\zeta-w)\) has angular mean absolute value \(O_j(N^j)\) for \(j=1,2\).
Indeed the modulus is \(O_j(|\zeta-w|^{-j-1})\), whose integral has this bound by comparison with \((N^{-2}+t^2)^{-(j+1)/2}\) in angular distance \(t\).
Thus the reflected logarithm contributes \(O(1+H_{2N})\) in mean absolute value after scaling the derivatives.
For each removed Blaschke product \(B\), Cauchy's estimate on the disk of radius \((1-|w|)/2\) gives \(|\theta^j B|\ll N^j\).
Consequently \(|\theta^j\log B|/N^j\ll |B|^{-j}\) and the mean of \(-\log|B|\) is at most \(-\log|B(0)|\le m(f_i)\) for the corresponding entry.
Monomial shifts contribute at most one after division by \(N\).
Expansion of the determinants and concavity of \(\log(1+x)\) now give (3).

Omit a largest entry at each point.
Off a null set this gives
\[
           |W|\max_i|f_i|\le N^3 L\prod_i|f_i|.
\]
Since \(m_{r_N}(f_i)\le m(f_i)\), (2), (3) and Jensen give
\[
 H_N\le \mu+(p+q)/N+\log\frac{N^3}{\Delta pq(q-p)}
                     +C(1+\mu+\log(1+H_{2N})).
\]
Bound the last logarithmic term with its coefficient by \(H_{2N}/2+O(1)\) and iterate.
The remainder tends to zero since the tuple is fixed during iteration and its polynomials are bounded on the closed unit disk.
Summing the geometric series and its first moment proves (1) for \(N\ge q\), and monotonicity gives the rest.

For instance, take \(\mu\to0\) with all \(a_i=0\) and both \(p,q-p\ge\delta q\) for a fixed \(\delta>0\).
Eventually all \(c_i=\pm1\), by Jensen after removing monomials.
For any \(i,j\), the integral series \(P_i/P_j\) is one modulo \(z^p\), and on \(r_{Lp}\) its mean absolute log modulus is \(O_\delta(\log(2L))\) for \(L\ge1\).
Thus the [Euler exponent estimate (4) of C345 v1027](Yin_C_G0345_v1027.md#euler) applies to \(P_i/P_j\) through \(Lp\) with constant depending on \(\delta\), for each fixed integer \(L\ge2\) and all sufficiently late inputs.
In that calculation use \(p\) as the lower cutoff and these two polynomials as numerator and denominator.
The logarithmic height bound used there is supplied by (1), the reflection cost is at most \(\mu\), and the rest of the calculation through (4) only needs integrality and vanishing below the cutoff.
This gives no omission for \(1-P_i/P_j\) and no assertion about the later steps of the three-term proof.

<a id="fixed"></a>
## Fixed disks and a third direction at order \(p\)

Assume henceforth \(\mu\to0\).
On every closed disk of radius less than one, eventually all \(P_i\) are zero-free, since any interior root \(\alpha\) costs \(\log(1/|\alpha|)\le\mu\) by Jensen.
All \(c_i\) are eventually signs.
For \(0<r<R<1\) and a quotient \(P_i/P_j=1+O(z^b)\) with \(b\ge1\), take its logarithm vanishing at zero.
We have
\[
  \sup_{|z|\le r}|\log(P_i/P_j)|
      \ll_{r,R}(r/R)^b
             \left(1+\log^+\frac{q^2}{\Delta p(q-p)}\right).        \tag{4}
\]
Indeed the mean absolute value of the real part on \(R\) is at most twice the mean log maximum of the \(P_i\), bounded by (1) with \(N\ge1\) fixed so that \(r_N\ge R\).
Each Taylor coefficient of the logarithm in positive degree \(k\) is bounded by twice that mean absolute value times \(R^{-k}\), by the Fourier coefficients of its real part.
Sum from \(b\) onwards.
In particular, on each fixed smaller disk all the quotients and their inverses are \(O_r(q^{C_r})\).

Suppose all four \(a_i=0\).
If the integers \([z^p]P_i\) take at least three distinct values, all quotients \(P_i/P_j\) and their inverses are uniformly bounded on each fixed smaller disk, independently of \(p,q\).
For bounded \(q\) this follows from (4), so take \(q\to\infty\).

Choose \(P,Q\) attaining the minimum and maximum of these coefficients, and put \(a=[z^p](Q-P)>0\).
For each \(P_i\) there is a \(t_i\in[0,1]\cap a^{-1}\mathbb Z\) with
\[
                 P_i=(1-t_i)P+t_iQ+O(z^q).                         \tag{5}
\]
Indeed the rows through order \(q-1\) are spanned by the rows at \(0,p\), even after dividing each column by its sign.
On every fixed smaller disk, \(((1-t_i)P+t_iQ)/P_i\) tends uniformly to one.
The difference from one vanishes through degree \(q-1\) and is bounded by a fixed power of \(q\) on a slightly larger disk by (4).
Apply the maximum modulus principle after dividing by \(z^q\).
Therefore, for \(t=t_i\) strictly between zero and one, \(T=(1-t)P+tQ\) is zero-free on any prescribed disk \(|z|\le R<1\) eventually.

For \(0<x<y\le R\) write
\[
             K(x)=\int\log\max(|P|,|Q|)\,d\nu
\]
with the arguments on \(|z|=x\).
On the triple \(U=(1-t)P,\ V=tQ,\ T=U+V\) the two-column Euler determinant is, up to sign,
\[
                 U\theta V-V\theta U
                    =t(1-t)ap z^p+O(z^{p+1}).
\]
Omit a largest entry as before.
The remaining normalized determinant is a difference of logarithmic derivatives, of modulus at most \(C(1+K(y))/(y-x)^2\).
Indeed the logarithms of \(Q/P,T/P\) have real parts with mean absolute value at most \(2K(y)\), by \(|T|\le\max(|P|,|Q|)\) and their zero means.
Differentiating their series using the coefficient bound in (4) proves the estimate.
The sum of the three logarithmic means is \(\log(t(1-t))\).
Passing from the weighted maximum to \(\max(|P|,|Q|)\) costs at most \(\log a\), because \(t,1-t\ge1/a\).
Both costs cancel against the first determinant coefficient in Jensen, giving
\[
       K(x)\le p\log(1/x)-\log p
                     +\log\frac{C(1+K(y))}{(y-x)^2}.               \tag{6}
\]
Iterate with successive radii \(R-(R-x)2^{-j}\), bounding \(\log(1+K(y))\le K(y)/2+O(1)\).
This gives \(K(x)\ll_{x,R}1+p\), since \(K(R)\) is finite for each tuple.
Now \(\log(Q/P)\) vanishes to order \(p\), so on \(|z|\le r<x\) the supremum of its modulus is \(O_{r,x,R}((1+p)(r/x)^p)\).
By (5) and the uniform relative errors above, \(P_i/P\) are uniformly bounded on each such disk.
Their inverses are bounded on slightly smaller disks by applying the same real-part coefficient estimate to \(\log(P_i/P)\), since its real part has zero mean and a bounded positive part.
The radii were arbitrary.

If the four coefficients take only two distinct values, the two columns at each value have opposite signs \(c_i\).
In fact the signs have sum zero and the signed sum of the four coefficients is also zero.
After ordering the columns there is a common nonzero polynomial
\[
                f_1+f_2=-(f_3+f_4)=S,\qquad
                            \operatorname{ord}_0 S=q.             \tag{7}
\]
Its order follows from cancellation through the first two independent rows and independence on all three.
Within each pair (4) gives convergence of the normalized quotient to one on fixed smaller disks when \(q\to\infty\).
Between pairs it gives the factor \((r/R)^p\), which suffices for example if \(p/\log\log q\to\infty\).
For arbitrarily late \(q\) relative to \(p\), the estimate still allows growth between pairs.

<a id="shifts"></a>
## What changes with monomial shifts

When a constant vanishes, exactly two of the four do, since the nonzero constants are signs with sum zero.
Reorder to have \(a_1=a_2=0\), \(0<a_3\le a_4\).
Then \(p=a_3\), since all rows before that are proportional and the row at \(a_3\) has a new nonzero entry.
If \(a_4>p\), then \(q=a_4\), since all earlier rows lie in the two-dimensional subspace cut out by zero sum and a zero fourth coordinate.
If \(a_3=a_4=p\), the third and fourth normalized polynomials agree modulo \(z^{q-p}\), by the span of the first two independent rows before order \(q\).

The ratios \(f_i/f_1\) with the shifts retained are uniformly bounded on fixed smaller disks if \(a_4>p\) or if \(a_4=p\) and \(c_3=c_4\).
This assertion includes the reciprocal \(f_1/f_2\) by interchanging the first two indices.
For bounded \(q\) use (4).
For \(q\to\infty\) and \(p\ge q/2\), the positive powers \(z^{a_i}\) dominate the polynomial growth in \(q\) from (4) and \(f_2/f_1\to-1\) by the sum relation.

Otherwise \(q-p>q/2\).
For \(a_4>p\), (4) gives \(f_4/f_3\to0\) on fixed smaller disks after extension at zero, whereas for \(a_4=p\) and \(c_3=c_4\) it gives \(f_4/f_3\to1\).
Thus \(S=f_1+f_2=-(f_3+f_4)\) has \(S/z^p\) zero-free there, with constant of modulus \(d=1\) or \(2\).
Use the triple \(f_1,f_2,S\) on \(|z|\le R\) and let \(K(x)\) be the mean log maximum of all three at radius \(x\).
The sum of their means is \(\log d+p\log x\), and their two-column determinant starts with modulus \(pd\) at order \(p\).
On radii \(r\le x<y\le R\) the differences of logarithmic derivatives have modulus at most \(C_r(p+K(y))/(y-x)^2\).
Indeed remove \(z^p\) from \(S\) first, adding at most \(p\log(1/r)\) to the mean log maximum and then restoring \(p\) in the derivative.
The real parts of logarithms of the ratios of the three zero-free entries have mean absolute value bounded by twice this enlarged mean, by nonnegativity of the individual means.
The calculation of (6) now gives
\[
                   K(x)\le \log\frac{C_r(p+K(y))}{p(y-x)^2}.
\]
Iteration bounds \(K(r)\) uniformly.
The log of \(-f_2/f_1\) gives uniform bounds for this ratio and its inverse on smaller disks as above.
The assertions for the last two entries follow from the sum relation and the limit of \(f_4/f_3\).

For equal shifts with \(c_3=-c_4\) the order in (7) is again \(q\), and the previous triple argument loses its zero-free third entry after removing \(z^p\).
The bounds with shifts retained do not imply uniform upper and lower bounds after division by the shifts.
For those normalized ratios the general estimate here is (4).

<a id="loss"></a>
## Two tests of the remaining obstruction

The loss in using only (2) in Jensen can diverge even on tuples of measure zero.
For arbitrary \(0<p<q\), take
\[
 \begin{aligned}
 f_1&=(1-z^p)(1-z^q),       &f_2&=-(1-z^p)(1-z^{2q}),\\
 f_3&=(1-z^{2q})(1-z^{p+q}),&f_4&=-(1-z^q)(1-z^{p+2q}).
 \end{aligned}
\]
The two pair sums are opposite, with the first equal to \((1-z^p)(z^{2q}-z^q)\).
The first three columns on rows \(0,p,q\) have determinant of modulus one, and all intervening rows vanish.
Thus the hypotheses hold after division by the total gcd with constant one.
This operation preserves the rank increases and \(\Delta\) by triangular row operations, and all four measures remain zero.

Before division the highest degrees of the first three entries are \(p+q,p+2q,p+3q\).
Their pairwise differences give a highest Wronskian coefficient of modulus \(2q^3\), with degree \(3p+6q\).
The product rule shows that division by the gcd divides \(W\) by its cube, leaving its mean logarithm unchanged on \(r_q\) since all roots of the gcd are on the unit circle.
By the leading coefficient and the circle formula for linear factors,
\[
                     m_{r_q}(W)\ge\log(2q^3)-(3p+6q)/q.
\]
At either \(p=1\) or \(q-p=1\), the lower bound from (2) is only \(2\log q+O(1)\).
This is a loss of at least \(\log q-O(1)\) in this proof, even though all the ratios have uniform bounds on fixed smaller disks.

Conversely, zero-freeness on every fixed smaller disk eventually, even with integrality and rank three, cannot replace small measure.
For \(n\ge2\) take
\[
       f_1=(1-z)^n,\qquad f_2=-f_1+z^{n^2},\qquad
       f_3=-1,\qquad f_4=1-z^{n^2}.
\]
The gcd is one and the span has basis \(1,(1-z)^n,z^{n^2}\), hence the sole relation up to scaling is the given sum.
On \(|z|\le r<1\) the inequality \(r^{n^2}<(1-r)^n\) holds eventually, so all four entries are zero-free there.
Yet \(|f_1/f_3|=(1+r)^n\) at \(-r\).
Here \(p=1,\ q=n^2\) and \(H_q\gg n\), by the constant entry and a fixed arc about \(-1\) on which \(|1-r_q\zeta|\ge3/2\).
Thus (1) forces \(\mu\gg n\), and this example cannot disprove the proposed small-measure bound.

The unresolved issue is the size of the ratios between the two pairs in (7) when their common sum first appears much later than \(p\).
On radii approaching one there is also the loss in (1) from nearby orders, even when fixed-disk bounds hold.
A uniform estimate there would still require further arguments for the successive scales of [C345 v1031](Yin_C_G0345_v1031.md#first) and for the existence of a suitable relation starting from a single polynomial.

## Assessment history

### Decision pivots

| Field | Value |
| --- | --- |
| date | 2026-12-29T10:42 |
| status | proved |
| reason | I accept the radial and fixed disk estimates in the specified cases, including the examples quantifying the loss. Two pairs with much later cancellation still require a bound between the pairs. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Radial estimate](#test) | Full hypotheses, normalization, ranks, (1) for every \(N\ge1\) and comparison without shifts. |
| argument | [Derivative calculation](#determinant) | Both derivative orders, (2)–(3), Jensen, iteration and the eventual Euler bound on each fixed range. |
| argument | [Fixed disks](#fixed) | All fixed radii, (4)–(7), interpolation, inverse bounds and the two-value case. |
| argument | [Shifts](#shifts) | Both orders, all sign branches and precise ratios controlled with shifts retained. |
| argument | [Examples](#loss) | Both families, gcd, leading and trailing terms, radial loss and remaining limitations. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, natural logarithm, linear factors and monomial invariance. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula after initial powers are removed, with boundary zeros. |
| dependency | [Omitted columns](../audits/literature/BM86/Yin_U001.md#minimal-relation) | Wronskian method for a minimal relation only. |
| dependency | [Poisson majorant](Yin_C_G0147_v199.md#separation) | Entrywise polynomial majorization including common boundary roots. |
| dependency | [First derivative](Yin_C_G0917_v100.md#dilation) | Radius rescaling, Cauchy estimate and logarithmic cost. |
| dependency | [Reflection](Yin_C_G0917_v86.md#reflection) | Finite disk products, center values and scaled zeros. |
| dependency | [Outer logarithm](Yin_C_G0917_v86.md#outer) | Poisson representation including boundary roots. |
| dependency | [Euler bound](Yin_C_G0345_v1027.md#euler) | Calculation through (4) with lower cutoff \(p\) and the new input height. |
| review | [R2640](../audits/reviews/Yin_R_G2640_v1.md#finding) | Isolated independent review of the derivative estimates, fixed disks, monomial shifts and the examples at both ends of the pivot range. |

## Current assessment

[Selected decision](#decision-pivots)
