---
author: Yin
---

# Products of modular units when one direction uses boundedly many labels

<a id="origin"></a>
## Which exponents must vary together?

On 31 December 2026 UTC I continued the [prime level construction](../strategies/Yin_S_G0077.md#mechanism) under [Sheng Yin's decision](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The first coordinate in the proposal is a single ratio of elliptic functions.
The [modular curve and the complete fiber product](Yin_C_G1013_v1.md#statement) now allow a direct test of the coefficient lists selected high in the cusps.
I also allow independent products in both coordinates, including powers of unbounded order.

<a id="statement"></a>
## A uniform obstruction in a rational plane of exponents

Use the prime \(p\equiv1\bmod4\), the choice \(k^2=-1\bmod p\), representatives \(T\), compact complex curve \(\mathcal X\) and functions \(H_s\) of [C1013 v1](Yin_C_G1013_v1.md#statement).
For \(x\in\mathbb Z^T\) write
\[
                            h_x=\prod_{s\in T}H_s^{x_s}.
\]
Suppose \(u,v\in\mathbb Z^T\) are linearly independent and \(P\) is any nonzero Laurent polynomial with integer coefficients satisfying
\[
                            P(h_u,h_v)=0 .
\]
Let \(m\) denote total logarithmic Mahler measure with natural logarithms, including the leading coefficient.
For every fixed integer \(r\ge1\) there is \(\eta_r>0\) such that
\[
       \boxed{\quad m(P)\ge\eta_r
           \quad\text{if some nonzero element of }
           \mathbb Q u+\mathbb Q v
           \text{ has support of size at most }r.\quad}             \tag{1}
\]
All prime levels and all choices of \(k,T\) are allowed.
The sizes of the entries in the sparse direction are unrestricted.

In particular for \(f=H_1,\ g=h_c\) with \(c\in\mathbb Z^T,\ c_1=0,\ c\ne0\), use the primitive equation \(F\) and covering degree \(e\) of C1013 v1.
Then
\[
           \boxed{\quad m(F)\gg\frac{p^2}{e}
                           \frac{\sum_s c_s^2}{\sum_s|c_s|}.\quad}    \tag{2}
\]
All implied constants in (2) are absolute.
For every list in the simultaneous selection in [C1013 v1, (6)](Yin_C_G1013_v1.md#statement), the complementary cost satisfies
\[
           I_c(\mathcal X\setminus\Omega_p)
                          \gg \frac{p^3}{e}\gg p                     \tag{3}
\]
for sufficiently large \(p\), with the original height threshold \(p^{2/5}\) and all sheets retained.
Thus a small projected cost on \(\Omega_p\) can occur together with a growing cost on the rest of the same curve.

<a id="cylinders"></a>
## Disjoint source coordinates and repetitions

Write \(n=(p-1)/2\) and \(G=\mathbb F_p^\times/\{\pm1\}\), using the representatives \(d(a)\in\{1,\ldots,n\}\) for nonzero residues.
The [cusp charts of C1013 v1](Yin_C_G1013_v1.md#charts) use the marked point \(\tau/p\) in the lattice \(\mathbb Z\tau+\mathbb Z\).
The \(n\) cusps of width \(p\) correspond to the first rows \((a,0)\), \(a\in G\), up to sign and translation.
Here \(\tau\) denotes the variable before applying the matrix for the chosen cusp.
These coordinates use the convention in [Str23, (1.2)–(1.3)](../audits/literature/Str23/readme.md#marked) and the [quotient construction of Mil97](../audits/literature/Mil97/Yin_U001.md#cusps).

For \(\Im\tau>1\), the coordinate \(t=\exp(2\pi i\tau/p)\) gives a punctured disk \(0<|t|<\exp(-2\pi/p)\) at each such cusp, with no overlapping points between the disks.
Indeed any two parameters before the corresponding matrices must be related by a matrix of \(\mathrm{SL}_2(\mathbb Z)\) if their images agree.
For a lower row \((c',d')\) with \(c'\ne0\), the new imaginary part is
\(\Im\tau/|c'\tau+d'|^2\le1/\Im\tau<1\).
Otherwise the map is an integral translation and the row description requires the same \(a\) and a translation by a multiple of \(p\).
Conversely these translations preserve the image.
In the notation of [C1013 v2, (1)](Yin_C_G1013_v2.md#statement) the real coordinate is \(y=2\pi\Im\tau\), with \(\theta=2\pi\Re\tau/p\) modulo \(2\pi\).
The term \(y\) therefore differs by a factor \(2\pi\) from the height used in the definition of \(\Omega_p\).

For \(x\in\mathbb R^T\) put \(S_a(x)=\sum_{s\in T}x_s(d(ksa)-d(sa))\).
By the [expansion at each cusp](Yin_C_G1013_v1.md#products), the orders of \(h_x\) for integral \(x\) are \(S_a(x)\) at the displayed cusps and zero at all others.
There are no interior zeros or poles.
The relation \(S_{ka}(x)=-S_a(x)\), the [singular value bound in C1013 v1, (9)](Yin_C_G1013_v1.md#matrix) and the [valence formula](Yin_C_G1013_v1.md#degree) give for integral \(x\ne0\)
\[
 \begin{split}
       &\sum_{a\in G}|S_a(x)|^2\asymp p^3\|x\|_2^2,\qquad
                   |S_a(x)|\le p\|x\|_1,\\
       &0<D_x=\deg h_x=\sum_{a\in T}|S_a(x)|\le p^2\|x\|_1 .
 \end{split}                                                       \tag{4}
\]
The norms are the ordinary counting norms.
In particular \(D_x\) bounds repetitions of pairs \((h_x,h_z)\) on these disjoint disks for every integral \(z\).
If \(x\) is the first coordinate vector and \(z=c\) as in (2), we can use \(e\) instead.
For all but finitely many first coordinates the roots of the monic irreducible equation in the second coordinate are distinct.
Indeed its derivative is nonzero and coprime to it over the rational function field in characteristic zero, and clearing a polynomial Bézout identity excludes finitely many specializations.
Then the [complete fiber formula in C1013 v1, (2)](Yin_C_G1013_v1.md#statement) gives at most \(e\) points of the modular curve for each such pair.
The remaining nonzero first coordinates give finitely many exceptional image points by the finite valence.

<a id="arrays"></a>
## The coefficient arrays after rescaling

First take independent \(x,z\in\mathbb Z^T\) with at most \(r\) nonzero entries of \(x\).
Set
\[
        L=\|x\|_1,\qquad \rho=\frac{\langle z,x\rangle}{\|x\|_2^2},
        \qquad z'=z-\rho x .
\]
Thus \(L\ge1,\ z'\ne0,\ z'\perp x\).
The functions here are the original \(h_x,h_z\).
We apply the annulus argument to two real logarithms
\[
             F_a=\frac1L\log|h_x|,\qquad
             B_a=\log|h_z|-\rho\log|h_x|.                          \tag{5}
\]
No single-valued roots of meromorphic functions are required.

For \(b\in\mathbb R^T\) let \(E b\in\mathbb R^G\) have entries \((E b)_s=-b_s,\ (E b)_{ks}=b_s\) for \(s\in T\), and set \((Jq)_s=4q_s-q_{s/2}\).
The [theta product calculation](Yin_C_G1013_v2.md#products) gives the array representation (2) of that claim with
\[
    v_0=J E(x/L),\quad w_0=J E z',\quad
    A_a=S_a(x)/(pL),\quad b_a=S_a(z')/p,\quad H=10\|z'\|_1.           \tag{6}
\]
Indeed [the signs in C1013 v1, (7)](Yin_C_G1013_v1.md#products) have modulus one.
The numerator and denominator theta factors involve respectively the residue classes \(\pm 2as\) and \(\pm as\), so the coefficient rule holds for every linear combination of the logarithms.

In either norm \(J\) increases the norm by a factor between three and five since division of the label by two is a permutation.
The map \(E\) multiplies the Euclidean norm by \(\sqrt2\) and the sum of absolute values by two.
Hence
\[
    \|v_0\|_1\le10,\quad\|v_0\|_2\ge3\sqrt{2/r},\quad
    \|w_0\|_1\le H,\quad
    \inf_\lambda\|w_0-\lambda v_0\|_2\ge(3/5)\|w_0\|_2 .
\]
The last bound uses orthogonality before applying \(J\).
Also \(|b_a|\le H\), \(|A_a|\le1\).
By (4), \(\sum_{a\in G}A_a^2\gg p/r\), so for some \(\gamma_r>0\) at least \(\gamma_r p\) indices have \(|A_a|\ge\gamma_r\).
For instance if the squared sum is at least \(c_r p\) with \(0<c_r<1\), taking \(\gamma_r=c_r/4\) suffices by splitting the sum above and below that value.
There are at most \(4r\) entries in the support of \(v_0\).
For any one of them the number of \(a\in G\) for which \(d(as)<\delta p\) is at most \(\delta p\), including at the smallest primes.
Choosing \(\delta>0\) small in terms of \(r\) gives all of [C1013 v2, (3)](Yin_C_G1013_v2.md#statement) on the remaining labels, for example with \(C=12\) after restricting the disks.

<a id="change"></a>
## Changing the ratio without taking roots

Suppose \(P_0\) is any nonzero integral Laurent equation for \((h_x,h_z)\) and write \(E_0\) for any bound on repetitions off finitely many image points.
In [the monomial chart estimate of C1013 v2, (6)–(7)](Yin_C_G1013_v2.md#chart), use first the actual logs
\(\widetilde F=\log|h_x|,\ \widetilde B=\log|h_z|\).
The estimate
\[
           p\,\widetilde L(\sigma)\le4\pi E_0\,m(P_0)
\]
holds on every fixed finite strip with \(|\widetilde F|\) bounded below, with the angular sum \(\widetilde L\) in that claim.
It uses only the integral equation, the nonvanishing functions, the repetition bound and the strip condition.
[Lower semicontinuity of the crossing sum](Yin_C_G1013_v2.md#clip) gives this for all real \(\sigma\).

On a strip with \(|F_a|\) bounded below, use \(R=B_a/F_a\) as in C1013 v2.
In terms of \(\widetilde R=\widetilde B/\widetilde F\) one has
\[
     R=L(\widetilde R-\rho),\qquad
     F_a^2|\partial_y R|=L^{-1}\widetilde F^2|\partial_y\widetilde R|.
\]
For \(R=\sigma\) the regular crossings are precisely those for \(\widetilde R=\rho+\sigma/L\).
Consequently (7) of that claim holds for (5) with \(E_0\,m(P_0)/L\) in place of its factor \(e\,m(P)\).
The proof from [the clipped variation](Yin_C_G1013_v2.md#clip) through [the Fourier bounds](Yin_C_G1013_v2.md#series), [comparison of slopes](Yin_C_G1013_v2.md#slope) and [inverse sum](Yin_C_G1013_v2.md#invert) now applies literally.
After its (7) the argument only uses the two real arrays of logarithms, their expansions, the uniform conditions and that estimate.
In particular, failure of a fixed lower bound relative to \(p^2\|w_0\|_2^2/H\) for \(E_0\,m(P_0)/L\) gives the same contradiction to array separation.
Using (6) gives
\[
         E_0\,m(P_0)\gg_r p^2 L\frac{\|z'\|_2^2}{\|z'\|_1},
      \qquad
         m(P_0)\gg_r\frac{\|z'\|_2^2}{\|z'\|_1},                     \tag{7}
\]
where the second estimate uses \(E_0=D_x\le p^2 L\).
For \(x\) the first coordinate vector and \(z=c\) as in (2), we have \(z'=c,\ L=1\).
The first estimate with the original \(E_0=e\) proves (2).
For the simultaneous lists, \(\sum c_s^2\gg p^3\) and \(\sum |c_s|\le p^2\).
By [the complete integral](Yin_C_G1013_v1.md#fibers) we subtract from \(m(F)\) only \(I_c(\Omega_p)\ll p^4\exp(-2\pi p^{1/15})/e=o(p^3/e)\), by [the simultaneous bound](Yin_C_G1013_v1.md#cancel).
Since \(e\le p^2\), this proves (3).

<a id="plane"></a>
## Finding a usable basis of the exponents

Every unimodular integral change of the two generating rows \(u,v\) to \(x,z\) changes their products by the corresponding monomial substitution.
Substitution of the inverse in \(P\) gives a nonzero integral Laurent equation \(P_0\) for \(h_x,h_z\), with \(m(P_0)=m(P)\) by the invertible change of angles with determinant of absolute value one, as in [C1012 v4](Yin_C_G1012_v4.md#charts).
Given the rational combination in (1), clear denominators of the two coefficients and divide them by their greatest common divisor.
The resulting primitive row extends to a unimodular matrix by the Euclidean algorithm.
This gives a pair \(x,z\) as in the preceding calculation.

If some entry of \(z\) outside the support of \(x\) is nonzero, every entry of \(z'\) outside that support is integral and \(\|z'\|_2\ge1\).
Summing separately on the two parts gives
\[
                 \|z'\|_1\le\|z'\|_2^2+\sqrt r\,\|z'\|_2
                             \le(1+\sqrt r)\|z'\|_2^2 .
\]
This suffices in (7).
Otherwise the whole plane is supported on at most \(r\) labels.
Choose a shortest nonzero integral combination \(x\) of the original two rows for the Euclidean norm.
The minimum exists by finiteness of integral vectors with bounded norm, and the two coefficients must be relatively prime by minimality.
Extend to a unimodular pair as before, and subtract an integer multiple of \(x\) from \(z\) so that \(|\langle z,x\rangle|\le\|x\|_2^2/2\).
Since \(\|z\|_2\ge\|x\|_2\ge1\), now \(\|z'\|_2^2\ge3\|x\|_2^2/4\ge3/4\).
The inequality \(\|z'\|_1\le\sqrt r\,\|z'\|_2\) and (7) finish the proof of (1).

<a id="limits"></a>
## Scope of the exclusion

Every sequence of such equations with measures tending to zero must have the minimum support over all nonzero rational combinations tending to infinity.
The test does not assert that a family with this property exists at shrinking measure.
The restriction is on the two-dimensional span, even when both specified coordinate lists are long.
The argument supplies no parametrization of an arbitrary reciprocal integer polynomial.

## Assessment history

### Decision sparse-direction

| Field | Value |
| --- | --- |
| date | 2026-12-31T08:07 |
| status | proved |
| reason | I adopt (1) through (3) and their supporting estimates after R3075 and R3076. I checked the disjoint annuli, the factor of 2 pi in the height, the bound for repeated image points, the factor 1/L in the level integral and the replacement by a shortest integral combination when all entries lie in one bounded support. Both reviews accounted for the mathematically unchanged layout in C1013 v2. The simultaneous lists have large cost in the complement on the very same curve. General pairs without a direction of bounded support still require a different estimate. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1013 v3](#statement) | A fixed bound on the number of labels in some rational combination gives a uniform gap for every integral equation in the two products. The single-ratio coordinate gives the stronger coefficient-dependent estimate, and the high-cusp selections have complementary cost at least linear in the level. |
| argument | [Source disks](#cylinders) | Disjointness, scaling and repetition bounds. |
| argument | [Logarithmic arrays](#arrays) | Two norm bounds and enough nonzero first slopes. |
| argument | [Real rescaling](#change) | Change in crossing weight and deduction on the complementary region. |
| argument | [Integral basis](#plane) | The support alternatives and the uniform lower bound. |
| argument | [Scope](#limits) | What a sequence at vanishing measure would still require. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#statement) | Parameters and the restricted integral. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#charts) | Cusp representatives and widths. |
| dependency | [Str23](../audits/literature/Str23/readme.md#marked) | Marked point. |
| dependency | [Mil97](../audits/literature/Mil97/Yin_U001.md#cusps) | Cusp parameters. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#products) | Product expansions. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#matrix) | Both singular value bounds. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#degree) | Valence. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#statement) | Uniform array conditions. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#products) | Two residue classes. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#chart) | Level integral. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#clip) | All real slopes. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#series) | Uniform truncation. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#slope) | Variation at fixed radii. |
| dependency | [C1013 v2](Yin_C_G1013_v2.md#invert) | Inverse divisor estimate. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#fibers) | Equation and full cost. |
| dependency | [C1013 v1](Yin_C_G1013_v1.md#cancel) | Suppression at high cusps. |
| dependency | [C1012 v4](Yin_C_G1012_v4.md#charts) | Unimodular monomial substitution. |
| support | [R3073](../audits/reviews/Yin_R_G3073_v1.md#display-layout) | Original and joined formula. |
| support | [R3074](../audits/reviews/Yin_R_G3074_v1.md#integer-lists) | Integer condition on the immediate gap consequence. |
| review | [R3075](../audits/reviews/Yin_R_G3075_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3076](../audits/reviews/Yin_R_G3076_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-sparse-direction)
