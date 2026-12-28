---
author: Yin
---

# The cost of the exceptional crossings of a reciprocal sum

<a id="origin"></a>
## How much measure can a reciprocal sum lose?

On 28 December 2026 UTC I investigated [the loss in a reciprocal sum](../strategies/Yin_S_G0042.md#mechanism) for Sheng Yin under [the continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [the joint problem](../tasks/Yin_T_G0002_v1.md#contract).
The [concentric circle argument](Yin_C_G0345_v3.md#statement) tests the exterior mass of the seed.
[Yu's Theorem 1](../audits/literature/Yu26/readme.md#edition) has an absolute error bound with denominator the delay minus the exterior count.
I use the [signed crossings of the output](Yin_C_G0961_v1.md#crossings) instead.
The delegate studying nonintegral multipliers in working draft D84 suggested a product of complements of normalized Fejér kernels.
Here a positive real part argument allows a direct bound for arbitrary real seeds, also at the last delay before unbounded coefficients become possible.
The multiplier will kill the off-circle poles as well as the exceptional crossings.
The argument needs no integrality or restrictions on the number of exterior roots of the output until the arithmetic application.

<a id="statement"></a>
## A majorant for the ratio of the seed to the output

Let \(Q\) be any real monic polynomial and take
\[
  D=z^nQ+\epsilon Q^*,\qquad Q^*(z)=z^{\deg Q}Q(1/z),\qquad
  n\ge1,\qquad \epsilon=\pm1.
\]
Write \(k\) for the number of strictly exterior roots of \(Q\), with multiplicity.
Use circle probability measure \(dm\), natural logarithms and the [logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) \(m(f)=\int\log|f|\,dm\).
First remove the monic product of all unit-circle factors of \(Q\), using both members of conjugate pairs and retaining their multiplicities.
This product is real, its reversal equals itself times its constant coefficient \(\pm1\), and it divides \(D\).
Divide \(Q,D\) by it and adjust the sign accordingly.
This changes neither measure, \(Q/D\), nor \(k\).
All references to roots of \(D\) below use this reduced pair.

Construct a multiset \(E\) of points in the closed disk as follows.

* Include every root of \(D\) inside the open disk with its full multiplicity.
* At a distinct circle root \(\xi\) of \(D\), write \(W=z^nQ/(\epsilon Q^*)\) and
  \[
     W(\xi e^{ix})=-\exp(i(c_\xi x^{m_\xi}+O(x^{m_\xi+1}))),
       \qquad c_\xi\in\mathbb R\setminus\{0\}.
  \]
  Put \(s_\xi=\operatorname{sgn}c_\xi\) when the order \(m_\xi\) is odd and \(s_\xi=0\) otherwise.
  Include \(\xi\) exactly \(b_\xi=(m_\xi-s_\xi)/2\) times.

Then \(|E|=k\).
Indeed if \(N=\deg D\), the numerator and denominator of \(W\) have \(N-k\) and \(k\) zeros in the disk respectively.
The difference counts the winding even for common factors and for \(Q(0)=0\).
The \(s_\xi\) sum to that winding by counting oriented preimages of a regular value near \(-1\).
Even orders give zero total contribution and odd orders contribute their sign.
Since \(D^*=\epsilon D\), the number of circle roots with multiplicity is \(N-2r\) where \(r\) is its number of disk roots.
Thus \(\sum b_\xi=k-r\).

Take an integer \(t\ge0\), and set
\[
   L=n+t,\qquad
   B_t=\left(\sum_{j=0}^{t-1}|[z^j]Q/D|^2\right)^{1/2},\qquad B_0=0.
\]
Take a nonzero Laurent polynomial \(H\) with exponents strictly between \(-L\) and \(L\) such that

* \(0\le H\le1\) on the circle,
* \(H\) vanishes at each interior member of \(E\) to at least its multiplicity in \(E\),
* \(H\) vanishes at each circle member to at least twice its multiplicity in \(E\).

The coefficients of \(H\) may be complex.
Put \(J(H)=-\int\log H\,dm\).
Then
\[
 \begin{split}
   m(Q)-m(D)&\le J(H)+\log(1+B_t) \qquad(t=0,1),\\
   \int\log^+|Q/D|\,dm
            &\le J(H)+\log\big(10(1+B_t)\big) \qquad(t\ge0).          \tag{1}
 \end{split}
\]
Here \(\log^+u=\max(0,\log u)\), with value zero at \(u=0\).
In particular the first estimate has no additive constant at \(t=0\).

<a id="majorant"></a>
## Positive real part after the poles are removed

Put
\[
                         G=H\,z^nQ/D=H W/(1+W).
\]
Its only possible pole in the open disk is at zero.
On the circle away from the poles \(\Re G=H/2\).
Every remaining circle pole is simple and has principal part
\[
                      -a_\xi/(1-z/\xi),\qquad a_\xi>0.
\]
In fact if a pole survives then the order of \(H\) is the even number \(m_\xi-1\) and \(c_\xi>0\).
For \(H(\xi e^{ix})\sim u x^{m_\xi-1}\), \(u>0\), the leading term of \(G\) is \(-iu/(c_\xi x)\).
This proves the assertion, including higher order crossings before multiplication.

Let \(U\) be the strictly negative part of the expansion of \(G\) at zero.
Set \(U^\dagger(z)=\overline{U(1/\bar z)}\) and \(V=G-U+U^\dagger\).
Then \(V\) is holomorphic in the disk, with unchanged real part on the circle and the same circle principal parts.
The strictly negative and constant coefficients of \(G\) depend only on the first \(t\) coefficients of \(Q/D\).
Multiplying the corresponding Taylor polynomial by \(z^n H\) and using Parseval gives
\[
        \int |U|^2\,dm+|V(0)|^2\le B_t^2 .
\]
In particular \(U=0\) when \(t\le1\), and \(V(0)=0\) when \(t=0\).

For every real \(a\ge1\) we have \(\Re(a-V)\ge a-1/2\) throughout the disk.
Indeed subtract the functions
\(a_\xi(1+z/\xi)/(2(1-z/\xi))\)
from \(a-V\).
They have positive real part in the disk, purely imaginary boundary values off their poles and precisely the required principal parts.
The remainder is holomorphic on a neighborhood of the closed disk, with real part at least \(a-1/2\) on its boundary.
The minimum principle proves the assertion.
Thus \(a-V\) has no disk zero or pole and
\[
                 \int\log|a-V|\,dm=\log|a-V(0)|
\]
by the root formula for rational functions, including boundary poles.
On the circle \(|V|\le|a-V|\), by \(2\Re V\le1\).
For \(t\le1\) take \(a=1\) to get \(\int\log|G|\,dm\le\log(1+B_t)\).

In general take \(a=1+B_t\).
Then
\[
 \max(1,|G|)\le |a-V|\left(1+\frac{1+2|U|}{a-1/2}\right)
\]
on the circle off the poles.
The mean of the factor in parentheses is at most three by Cauchy–Schwarz.
Taking logarithms and means gives an upper bound \(\log(3(1+2B_t))\).
Since \(H\le1\) and \(|Q/D|=|G|/H\) almost everywhere, these estimates imply (1).

<a id="universal"></a>
## The range up to the delay

If \(k<L\) there is such an \(H\) with
\[
                 J(H)\ll k^2/L .                                      \tag{2}
\]
For \(k=0\) use \(H=1\).
For \(k>0\) put \(p=1+\lfloor(L-1)/k\rfloor\ge2\).
At a point \(\beta=\rho\xi\) of \(E\), \(0<\rho\le1\), \(|\xi|=1\), take
\[
   S_p(x)=1+x+\cdots+x^{p-1},\qquad
   H_\beta(z)=1-\frac{S_p(z/\xi)S_p(\xi/z)}{S_p(\rho)S_p(1/\rho)} .
\]
There is no zero node since \(D(0)=\epsilon\).
The denominator is at least \(p^2\) by Cauchy–Schwarz, so \(0\le H_\beta\le1\) on the circle.
The zero at \(\beta\) is at least double when \(\rho=1\).
The product over \(E\), with repetitions, has the required zeros and degree at most \(k(p-1)<L\).

For \(z/\xi=e^{ix}\), \(|x|\le\pi\), each factor is at least \(1-|S_p(e^{ix})|^2/p^2\).
When \(|x|\le\pi/p\), this last quantity equals
\(p^{-2}\sum_{a,b=0}^{p-1}(1-\cos((a-b)x))\gg p^2x^2\)
by the chord bound.
Its negative logarithm integrates to \(O(1/p)\) there by scaling.
Elsewhere
\[
  |S_p(e^{ix})|/p\le (p\sin(\pi/(2p)))^{-1}\le1/\sqrt2
\]
by the geometric sum and monotonicity of \(\sin u/u\) on \((0,\pi/2]\).
The remaining integral is at most \(2\int |S_p|^2\,dm/p^2=2/p\).
Adding over factors proves (2).

Hence \(m(Q)-m(D)\ll k^2/n\) for every \(n>k\), including \(n=k+1\).
When \(k=n\), (1) with \(t=1\) still gives a bound \(O(k)+\log(1+|Q(0)|)\).
One can also take \(p=2\) whenever \(k<L\), obtaining \(J(H)\le k\log4\) by integrating \(-\log|1-e^{ix}|^2+\log4\).
In particular \(m(Q)-m(D)\le k\log4\) for \(n>k\).
The [rational seed with exact contact](Yin_C_G0961_v3.md#pade) at \(n=k+1\) has loss \(\log\binom{2k+1}k\), between \(k\log4-O(\log(k+1))\) and \(k\log4+\log2\) by comparison with the sum of that binomial row.
Thus the coefficient \(\log4\) in the linear bound cannot be decreased even asymptotically.

<a id="arithmetic"></a>
## The obstruction at small positive measure

Suppose now that \(D_{\rm in}\) is the original integral output before circle cancellation, \(Q_{\rm in}\) the original monic rational seed and \(bQ_{\rm in}\) integral for some positive integer \(b\).
Suppose \(D_{\rm in}\) has at least one root in the open disk whose multiplicity exceeds its multiplicity in \(Q_{\rm in}\).
Then for any fixed bound on
\[
                       J(H)+\log b+\log(1+B_t)                         \tag{3}
\]
there is a uniform positive lower bound on \(m(D_{\rm in})\).
This concerns the original integral problem with any number of exterior roots, without a degree ratio, fixed padding or restriction on the other coefficients.

Indeed \(bQ_{\rm in}/D_{\rm in}\) has integer Taylor coefficients at zero because \(D_{\rm in}(0)=\pm1\).
Its sum of pole logarithms in the disk is positive and at most \(m(D_{\rm in})\) by reciprocity.
The positive logarithmic integral on radii tending to one tends to the boundary value in (1) after including \(b\).
For a rational function this follows by factoring and taking radial limits of each logarithm in \(L^1\).
At a boundary factor rotated to \(1\), use \(|1-re^{ix}|^2=(1-r)^2+r|1-e^{ix}|^2\) for \(r\ge1/2\) to dominate its negative logarithm by a constant plus the integrable boundary singularity.
Taking the positive part is Lipschitz.
Restrict to \(m(D_{\rm in})\le1\), since the other case needs no argument.
The [integral meromorphic series bound](Yin_C_G0147_v201.md#poles) now applies, with its constant controlled by (3), and gives the required gap.

In particular on a sequence with \(m(D_{\rm in})\to0\), such a visible pole and bounded \(b,B_t\), assume either \(k<n+t\) throughout or \(n+t\to\infty\).
Then
\[
                            k^2/(n+t)\longrightarrow\infty .
\]
On indices with \(k<n+t\) this follows from (2) and (3).
If \(k\ge n+t\) and \(n+t\) tends to infinity it follows directly.

For the [two canonical half-degree seeds](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) of any monic irreducible reciprocal input \(P\) of degree \(2n\ge4\) and positive measure, visibility holds since \(n+1<2n\) and \(P\) is irreducible.
With \(t=1\), both have \(B_1=1\).
Thus the exterior count of each divided by \(\sqrt n\) tends to infinity on any shrinking sequence, as bounded degree and bounded measure would bound all coefficients.
The estimates still allow larger counts and concentrated crossings.
They provide no integral construction or unrestricted gap.

## Assessment history

### Decision crossing-majorant

| Field | Value |
| --- | --- |
| date | 2026-12-28T10:27 |
| status | proved |
| reason | I accept (1)–(3) and their consequences after the isolated review. The introductory reference to unbounded coefficients concerns a fixed output, as specified by the example in R2483. The measure estimate itself is uniform as the output varies. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Cost](#statement) | Defect counts, prefix length and one-sided error. |
| argument | [Majorant](#majorant) | Removal of poles and negative powers, positivity and boundary integrals. |
| argument | [Universal bound](#universal) | Product over nodes, quadratic scale and sharp leading coefficient in the linear bound. |
| argument | [Arithmetic](#arithmetic) | Visible disk poles, integral Taylor series and both half-degree seeds. |
| support | [Scope](#origin) | Comparisons and the onset of unbounded coefficients for a fixed output. |
| support | [C345 v3](Yin_C_G0345_v3.md#statement) | Earlier one-sided bound on changing seeds. |
| support | [Yu26](../audits/literature/Yu26/readme.md#edition) | Comparison with the absolute error estimate. |
| dependency | [C961 v1](Yin_C_G0961_v1.md#crossings) | Signed degree argument, proved here with any number of disk roots. |
| dependency | [C961 v3](Yin_C_G0961_v3.md#pade) | Exact contact at the last delay in the linear bound. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Integral and root formula. |
| dependency | [C147 v201](Yin_C_G0147_v201.md#poles) | Uniform gap for the original Taylor series. |
| dependency | [C345 v1](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Canonical seeds and the prescribed output. |
| review | [R2483](../audits/reviews/Yin_R_G2483_v1.md#finding) | Isolated independent review of all steps, including the boundary signs, sharpness and arithmetic application. |

## Current assessment

[Selected decision](#decision-crossing-majorant)
