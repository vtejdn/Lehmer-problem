---
author: Yin
---

# A reciprocal real pair with a long common prefix and persistent radial height

On 29 December 2026 UTC I investigated the [late cancellation in S1](../strategies/Yin_S_G0001.md#adaptive-allocation) in draft D182 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question is whether a single pair agreeing through order \(q-1\) has to lose most of its height on passing from radius \(e^{-1/q}\) to \(e^{-A/q}\) for large fixed \(A\).
I test this with rational coefficients, retaining reciprocity, the small total logarithmic measure, the common integral prefix and a unit first discrepancy.
The example lacks the full integrality and the second pair of the four-term problem.

<a id="statement"></a>
## A test of the single-pair estimate

Use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m\), natural logarithms and probability arclength \(\nu\).
In particular only the complex circle integral enters \(m\), with no clearing of rational denominators.
For integers \(h\) tending to infinity there are integers \(q=q_h\to\infty\), even degrees \(d=d_h>2q\) and coprime monic reciprocal polynomials \(P,Q\in\mathbb Q[z]\) of degree \(d\) such that
\[
        Q=1+z^d,\qquad P=1+z^q+O(z^{q+1}),\qquad
               0<m(P)+m(Q)\longrightarrow0 .
\]
For \(r=e^{-A/q}\) we have
\[
 \boxed{\quad
       \int\left|\log\left|\frac{P}{Q}(r\zeta)\right|\right|\,d\nu
        \ \asymp\ \int\log\max(|P(r\zeta)|,|Q(r\zeta)|)\,d\nu
        \ \asymp\ \log q
                   \qquad(1/2\le A\le h).\quad}                    \tag{1}
\]
The comparison constants are absolute.
In particular, writing \(J_h(A)\) for the first integral in (1), we have
\[
                \liminf_{A\to\infty}\liminf_{h\to\infty}
                           J_h(A)/J_h(1)>0 .
\]
The height at radius \(e^{-1/q}\) has the order of the [upper estimate of C974](Yin_C_G0974_v1.md#test) when \(p=1\) and the minor is a unit.
The example does not satisfy the four-term hypotheses of that estimate.

The construction prescribes interior roots whose angles have a binomial distribution.
Their power sums give a large Fourier coefficient at a frequency near \(q/h\), with a smooth decrease on both sides.
Cancelling the Taylor coefficients through \(q\) by an exponential retains that Fourier coefficient of the boundary logarithm.
Reciprocity can be imposed after the cancellation.

<a id="roots"></a>
## Interior roots with binomial multiplicities

Take
\[
 K=h^8,\qquad q=\left\lceil 2^K e^{h^2/2}/h^7\right\rceil,\qquad
 \delta=h^3/q,\qquad \theta=1/(h^2 q),\qquad
 \alpha_j=e^{-\delta}e^{i(2j-K)\theta}\quad(0\le j\le K).
\]
Thus \(\log q\sim h^8\log2\), and \(\mu=2^K\delta\sim h^{10}e^{-h^2/2}\to0\).
Consider the product of [constant-one Blaschke factors](Yin_C_G0917_v95.md#cutoff)
\[
                 B(z)=\prod_{j=0}^K
                   \left(\frac{1-z/\alpha_j}{1-\bar\alpha_j z}\right)^{\binom Kj}.
\]
This rational function has real coefficients, is holomorphic near the closed disk and has constant boundary modulus \(e^\mu\).
For all \(0<r\le1\),
\[
          \int\big|\log|B(r\zeta)|\big|\,d\nu\le 2\mu .              \tag{2}
\]
Indeed \(\log|B|\le\mu\) there by the maximum principle and the mean of the logarithm is nonnegative by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001).
By the binomial theorem the formal logarithm at zero is
\[
       -\log B(z)=\sum_{n\ge1}c_n z^n,\qquad
          c_n=2^K \frac{e^{n\delta}-e^{-n\delta}}n\cos(n\theta)^K .  \tag{3}
\]
Only formal agreement is needed because \(B\) has zeros in the disk.

Let \(\chi\) be a fixed even smooth function equal to one on \([-1,1]\) and zero outside \([-2,2]\).
Define
\[
              T(z)=\sum_{n\ge1}\chi(n/q)c_n z^n,\qquad
              F(z)=B(z)\exp T(z).
\]
Then \(F=1+O(z^{q+1})\), and the mean of \(\log|F|\) on the unit circle is \(\mu\).

<a id="size"></a>
## Size of the logarithm on the inner circles

We show that uniformly for \(r=e^{-A/q}\) with \(1/2\le A\le h\),
\[
             \int|\Re T(r\zeta)|\,d\nu\asymp h^8 .                  \tag{4}
\]
Set \(M=q/h^2\) and \(D_h=2^K e^{h^2/2}/q\sim h^7\).
For \(x=n/M\), (3) gives
\[
  \chi(n/q)c_n=D_h b_h(x),\qquad
  b_h(x)=h^2\chi(x/h^2)e^{-h^2/2}
           \cos(x/h^4)^{h^8}\int_{-h}^h e^{sx}\,ds .
\]
In particular \(b_h\) is real and even.
At \(n_0\) a nearest integer to \(q/h\) we have \(x=h+O(1/M)\) and \(b_h(x)\sim h\).
Indeed \(h^8\log\cos(x/h^4)=-x^2/2+O(x^4/h^8)\) there and
\(-h^2/2+hx-x^2/2=-(x-h)^2/2\).
Since \(r^{n_0}\ge e^{-2}\) eventually, the \(n_0\)-th Fourier coefficient of \(\Re T(r\zeta)\) is at least a constant times \(h^8\).
This proves the lower bound.

For the upper bound we use
\[
       \int_{\mathbb R}
          (|b_h(x)|+|b_h'(x)|+|b_h''(x)|)\,dx\ll h .               \tag{5}
\]
It suffices to treat the positive axis.
For \(0\le x\le h/2\), the integrand is bounded by a fixed polynomial in \(h\) times \(e^{-h^2/8}\).
In fact differentiating the integral in \(s\) at most twice costs powers of \(h\), the log derivatives of the cosine power through order two are bounded polynomially there and \(\cos(x/h^4)^{h^8}\le e^{-x^2/2}\) by \(\tan t\ge t\) on this range.
For \(h/2\le x\le2h^2\) write
\[
       b_h(x)=
       \frac{h^2\chi(x/h^2)(1-e^{-2hx})}{x}
                      e^{-h^2/2+hx}\cos(x/h^4)^{h^8}.
\]
The first factor and its derivatives through order two are \(O(h)\).
The product of the other factors is at most \(e^{-(x-h)^2/2}\), and its first two log derivatives are
\[
          h-h^4\tan(x/h^4)=h-x+O(h^{-2}),\qquad
          -\sec^2(x/h^4)=O(1).
\]
Hence the integrand in (5) on this range is \(O(h(1+(x-h)^2)e^{-(x-h)^2/2})\).
This proves (5).

Use the [second-difference argument of C917 v25](Yin_C_G0917_v25.md#interpolation) with the varying symbols in (5).
The sum of \(|b_h(n/M)|\) over all integers is \(O(Mh)\) by comparison with the integral on each mesh interval using \(\int|b_h'|\).
The sum of absolute second differences is \(O(h/M)\) by integrating differences of \(b_h'\).
Thus the trigonometric polynomial with coefficients \(b_h(n/M)\) is bounded at \(e^{it}\), \(|t|\le\pi\), by a constant times \(\min(Mh,h/(Mt^2))\).
Its \(L^1\) norm is \(O(h)\).
After subtracting the constant and multiplying by \(D_h/2\) we get \(\Re T\) on the unit circle.
The [Poisson formula](../audits/literature/ABR01/readme.md#selected-poisson-attribution) contracts this norm on every inner circle, proving the upper bound in (4).
By (2) the same two-sided estimate holds for \(\int|\log|F(r\zeta)||\,d\nu\).

<a id="completion"></a>
## Reciprocal polynomials with the prescribed initial coefficients

For each fixed sufficiently large \(h\), \(F\) is holomorphic near the closed disk and has no zeros on the closed annulus \(e^{-h/q}\le|z|\le1\), since all zeros have depth \(h^3/q\).
Choose a polynomial \(p\in\mathbb Q[z]\) with \(p=1+O(z^{q+1})\) and nonintegral coefficient of degree \(q+1\) such that
\[
              |p/F-1|\le\mu/20
                   \qquad(e^{-h/q}\le|z|\le1).
\]
Indeed the Taylor polynomials of \(F\) converge uniformly on the closed disk, the minimum of \(|F|\) on the annulus is positive, and we may approximate the finitely many real coefficients of a truncation above degree \(q\) by rationals.
Thus \(p\) is zero-free in the annulus and \(|m(p)-\mu|\le\mu/10\).

Use the [Salem–Boyd construction](../audits/literature/Hir06/Yin_U001.md#hir06-u001) in the form
\[
                  p_D(z)=p(z)+z^D p(1/z)
\]
with \(D>2\deg p\).
We verify the required measure control for this varying choice of \(p\) by first fixing \(p\), then taking \(D\) sufficiently large.
Put \(R=e^{-1/(2q)}\).
On \(e^{-h/q}\le|z|\le R\) the second term converges uniformly to zero as \(D\to\infty\), so we can arrange \(|p_D/p-1|\le\mu/20\) there.
By [Rouché's theorem](../audits/literature/Sha23/Yin_U001.md#rouche-disk) on \(|z|=R\), \(p_D\) has the same number \(s\) of zeros in \(|z|<R\) as \(p\), counting multiplicities.
All the zeros of \(p\) in the open unit disk lie in this smaller disk.
For \(0<t<1\), \(p+t z^D p(1/z)\) has exactly \(s\) zeros in \(|z|<1\) by the strict comparison on the unit circle, using that \(p\) is real and nonzero there.
Consequently \(p_D\) has no further zeros in the open unit disk.
Otherwise take a circle of radius less than one enclosing more than \(s\) zeros of \(p_D\) and meeting none of them.
For \(t\) sufficiently close to one, Rouché's theorem on that circle would give more than \(s\) zeros of \(p+t z^D p(1/z)\) in the unit disk.
By Jensen both \(m(p_D)\) and \(m(p)\) are obtained from the corresponding log means on radius \(R\) by adding \(s\log(1/R)\).
It follows that \(|m(p_D)-m(p)|\le\mu/10\), allowing any unit circle zeros of \(p_D\).

Set
\[
                d=D+q,\qquad P=(1+z^q)p_D,\qquad Q=1+z^d.
\]
We can take \(d\) to be any sufficiently large multiple of \(2q\) and of the orders of all roots of unity that are zeros of \(p(z)-z^{-q}p(1/z)\).
This is a nonzero Laurent polynomial since its two supports are disjoint.
For \(\zeta^d=-1\), neither \(1+\zeta^q\) nor \(p_D(\zeta)=p(\zeta)-\zeta^{-q}p(1/\zeta)\) can vanish, by the choice of \(d\).
Thus \(P,Q\) are coprime.
They have the stated degree, reversal and prefix, and the coefficient of degree \(q+1\) in \(P\) is nonintegral.
Their summed measure is \(m(p_D)\asymp\mu\).

On the radii of (1), the logs of the moduli of \(1+z^q\) and \(1+z^d\) are bounded absolutely, since \(|z|^q\le e^{-1/2}\).
The two relative approximations to \(F\) cost \(O(\mu)\) in the log modulus throughout the same closed annulus up to \(R\).
Thus (4) and (2) give the first integral of (1) to within absolute constant factors.
The second follows from \(2\log\max(|P|,|Q|)=\log|P|+\log|Q|+|\log|P/Q||\), since both radial means lie between zero and the respective full measures.
This proves (1).

Any argument excluding this behavior for the original pairs must use information beyond these one-pair assumptions.
In particular the example does not rule out using integrality past the first discrepancy or using the second pair with the same sum.

## Assessment history

### Decision single

| Field | Value |
| --- | --- |
| date | 2026-12-29T11:58 |
| status | proved |
| reason | I accept the two uniform comparisons and the iterated limit. Both approximations are made after fixing the preceding data, and the final degree can satisfy all the divisibilities. The measure here is the complex integral for one rational pair. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Statement](#statement) | All pair hypotheses, uniform comparisons, iterated lower limits and scope of the comparison. |
| argument | [Interior roots](#roots) | Depth, multiplicities, (2)–(3), formal cancellation and full mean. |
| argument | [Size](#size) | Both bounds in (4), derivative estimates (5), sampling, Poisson averaging and transfer to the logarithm. |
| argument | [Completion](#completion) | Approximation, counts, positive small measure, reciprocity, coprimality, prefix and both radial integrals. |
| dependency | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural log integral with probability arclength and unit roots, without denominator clearing. |
| support | [Four-term bound](Yin_C_G0974_v1.md#test) | Order of the right side of (1) at the specified parameters only. |
| dependency | [Constant-one factors](Yin_C_G0917_v95.md#cutoff) | Factor formula and boundary normalization with repeated roots. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, multiplicities and integrable boundary zeros. |
| dependency | [Second differences](Yin_C_G0917_v25.md#interpolation) | Summation by parts with the new derivative bounds proved in (5). |
| dependency | [Poisson](../audits/literature/ABR01/readme.md#selected-poisson-attribution) | Reproduction and positivity with mass one for continuous harmonic data. |
| support | [Salem–Boyd construction](../audits/literature/Hir06/Yin_U001.md#hir06-u001) | Construction attribution and limits on external root results. |
| support | [Seed convention](../audits/literature/Hir06/readme.md#reciprocal-sequence-method-attribution) | Published page 504, equation (4), with reversal as on page 497. |
| dependency | [Rouché](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparisons on the three circles with multiplicities. |
| review | [R2656](../audits/reviews/Yin_R_G2656_v1.md#finding) | Isolated independent review of the full construction, its uniformity and the inputs including the role of the Salem–Boyd formula. |

## Current assessment

[Selected decision](#decision-single)
