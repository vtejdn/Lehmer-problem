---
author: Yin
---

# Integral traces of cyclic matrix products with small positive measure

On 29 December 2026 UTC the strategy delegate for Sheng Yin proposed [this construction](../strategies/Yin_S_G0061.md#cycle) in draft D212 and checked the first arithmetic test under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [interval bound](Yin_C_G0980_v9.md#interval) from [the study of reciprocal sums](../strategies/Yin_S_G0058.md#intervals) controls the total expansion once a single matrix parameter crosses an endpoint.
The question is whether one can choose the entries before specifying any target polynomial and still make the trace integral.
The reflection congruences below suffice for integrality, but the prime length test rules them out for the proposed limit with nonzero parameters.

<a id="product"></a>
## A bound for the whole trace polynomial

Let \(n\ge3\) be odd, use indices \(I=\mathbb Z/n\mathbb Z\), and take real numbers
\[
        a_0=-1-\varepsilon,\qquad 0<\varepsilon\le1,\qquad
        |a_i|<1\quad(i\ne0).
\]
Define
\[
 L(a,z)=\begin{pmatrix}1&az\\a&z\end{pmatrix},\qquad
 F(z)=\operatorname{tr}\bigl(L(a_0,z)L(a_1,z)\cdots L(a_{n-1},z)\bigr).
\]
Expanding the trace with row \(u_i\) and column \(u_{i+1}\) at position \(i\) gives
\[
 F(z)=\sum_{u\in\{0,1\}^{I}}z^{\sum_i u_i}
                 \prod_{i\,:\,u_i\ne u_{i+1}} a_i .                          \tag{1}
\]
The two constant words give \(F(0)=1\) and leading coefficient one in degree \(n\).
Complementing every bit proves reciprocity, hence also \(F(-1)=0\) in odd degree.
At \(z=1\) the two common eigenvectors \((1,\pm1)^\top\) give
\[
 F(1)=\prod_i(1+a_i)+\prod_i(1-a_i)
     =-\varepsilon\prod_{i\ne0}(1+a_i)+(2+\varepsilon)\prod_{i\ne0}(1-a_i).
\]
Thus \(F(1)<0\) holds exactly when
\[
       \prod_{i\ne0}\frac{1+a_i}{1-a_i}>\frac{2+\varepsilon}{\varepsilon}.    \tag{2}
\]
In this case there is a real root in \((0,1)\) and its inverse is an exterior root.

Replace \(a_0\) by \(a_0+t\), writing the resulting trace as \(F+tV\).
Formula (1) gives \(V(0)=0\) and \(\deg V<n\) when \(V\ne0\).
For \(\varepsilon<t<2+\varepsilon\) every parameter \(a\) in the product has modulus less than one.
At \(0<|z|<1\) each matrix is invertible and acts on vectors \((1,w)^\top\) by the projective map
\[
              w\longmapsto\frac{a+zw}{1+azw}.
\]
This maps the closed unit disk into the open disk since
\[
        |1+azw|^2-|a+zw|^2=(1-a^2)(1-|zw|^2)>0 .
\]
If the matrix product had trace zero, its square would be a nonzero scalar matrix.
The square of its projective action would fix the boundary pointwise, which the disk inclusion forbids.
The constant term excludes a zero at the origin, and reciprocity now puts every root on the unit circle.
The same holds at both endpoints by continuity of the roots of monic polynomials.

Under (2) we have \(V\ne0\) since \(F\) itself has a disk root.
Use the [endpoint ratio bound](Yin_C_G0980_v9.md#slit), [reviewed for the full multiplicities](../audits/reviews/Yin_R_G2690_v1.md#finding), with \(\mu=m(F)\) the total logarithmic Mahler measure.
It gives
\[
       \frac{2+\varepsilon}{\varepsilon}
       \le \frac{\cosh\mu+1}{\cosh\mu-1},
       \qquad 0<\mu\le\operatorname{arcosh}(1+\varepsilon).                   \tag{3}
\]
Consequently integral trace polynomials satisfying (2) for arbitrarily small \(\varepsilon>0\) would give \(L=1\) in the unrestricted problem.
This uses all exterior roots and requires no irreducibility or prescribed count of such roots.

<a id="reflection"></a>
## A sufficient congruence at the denominators

Use either of two choices of coefficient field \(K\).
One can take \(K=\mathbb Q\) with all \(a_i\) rational.
Alternatively take a totally real cyclic extension \(K/\mathbb Q\) of degree \(n\), a generator \(\sigma\) of its Galois group and \(a_i=\sigma^i a_0\) in a fixed real embedding.
In the latter case \(F\) has rational coefficients by invariance of the trace under cyclic shifts.

Write \(\mathcal O_K\) for the ring of integers and
\[
          \mathfrak d_i=\{s\in\mathcal O_K:s a_i\in\mathcal O_K\}.
\]
Assume these denominator ideals are pairwise coprime.
At a prime ideal \(\mathfrak p\mid\mathfrak d_i\), use the valuation \(v_{\mathfrak p}\) normalized to take value one on a uniformizer, with \(v_{\mathfrak p}(0)=+\infty\).
Then \(e=v_{\mathfrak p}(\mathfrak d_i)=-v_{\mathfrak p}(a_i)>0\) and all the other entries are integral there.
Impose, for each such \(i,\mathfrak p\),
\[
        v_{\mathfrak p}(a_{i+j}+a_{i-j})\ge e\qquad(0\ne j\in I).               \tag{4}
\]
In the cyclic field case the conditions follow from those at \(i=0\) by conjugation.
For rational parameters (4) uses the entire prime power in the reduced denominator of \(a_i\).

Let \(D_n\) consist of the \(2n\) maps \(j\mapsto t\pm j\) on \(I\).
For every subset \(S\subseteq I\) of even cardinality put
\[
                   A(S)=\sum_{g\in D_n}\prod_{j\in S}a_{g(j)} .
\]
Under pairwise coprimality and (4) both \(F\in\mathbb Z[z]\) and
\[
                             A(S)\in\mathbb Z                                 \tag{5}
\]
hold, counting each group element in the sum.
Indeed, both \(A(S)\) and each coefficient of (1) are rational and are given by integral polynomials in the parameters invariant under the dihedral action.
For (1), reflection of the edge indices \(j\mapsto 2i-j\) is induced by reflection of the vertex indices \(j\mapsto 2i+1-j\), which preserves the number of ones.
The monomials of \(A(S)\) are squarefree of even degree by construction.
The same holds in the parameters in (1) because each edge occurs once and a closed binary word has an even number of changes.

At \(\mathfrak p\mid\mathfrak d_i\), group the monomials containing \(a_i\) in pairs under the reflection about \(i\).
Their other indices form an odd set, so this set cannot be fixed by the reflection, whose only fixed index is \(i\).
After removing \(a_i\), each reflected product is congruent to the negative of its partner modulo \(\mathfrak p^e\) in the local ring by (4).
Thus their sum remains integral after restoring \(a_i\), including at primes above two.
All other terms are integral at this prime, and the same check at every denominator proves the assertions.

<a id="prime"></a>
## The obstruction at odd prime lengths

Suppose \(n\) ranges over odd primes and all the parameters \(a_i\) are nonzero.
Nonvanishing is automatic in the cyclic field case and is an extra hypothesis for rational lists.
For either choice of \(K\), there is no sequence satisfying (2), pairwise coprimality of the denominators and (4) with \(\varepsilon\to0\).
In fact the argument only uses (5) and \(F(1)\le-1\) from these arithmetic and sign conditions.
Since \(\varepsilon 2^{n-1}\ge1\) by the formula for \(F(1)\), such a sequence would have \(n\to\infty\).

### Products omitting one or three indices

We first show that the sum of squares must be large.
Put
\[
                  \Delta=\sum_{i\ne0}(1-a_i^2).
\]
If \(\Delta>3+2\log(4n)\), every set \(J\subseteq I\) of size one or three satisfies
\[
            |A(I\setminus J)|\le 4n\exp\bigl(-(\Delta-3)/2\bigr)<1 .
\]
Indeed each product loses at most three terms from the sum defining \(\Delta\), the possible exceptional factor has modulus at most two and \(2\log |a_i|\le a_i^2-1\) for \(i\ne0\).
All these orbit sums vanish by (5) since \(n-|J|\) is even.
Divide by \(\prod_i a_i\) and put \(b_i=1/a_i\).
The one-point complements give \(\sum_i b_i=0\), while the three-point complements give
\[
        T(j,k)=\sum_{t\in I} b_t
            (b_{t+j}b_{t+k}+b_{t-j}b_{t-k})=0
                  \quad\text{for distinct }0,j,k .
\]
For fixed \(j\), summing over \(k\) gives zero by \(\sum_i b_i=0\).
For \(j\ne0\) the only remaining terms are equal, \(T(j,0)=T(j,j)\), by shifting \(t\) in the latter sum.
Thus both vanish, and symmetry followed by the sum at \(j=0\) also gives \(T(0,0)=0\).

Write \(\zeta=e^{2\pi i/n}\) and \(B_s=\sum_i b_i\zeta^{-si}\).
Taking the Fourier transform in \(j,k\) gives
\[
        B_uB_vB_{-u-v}+B_{-u}B_{-v}B_{u+v}=0\qquad(u,v\in I).                 \tag{6}
\]
Here \(B_0=0\) and \(B_s\ne0\) for \(s\ne0\).
Indeed \(1+X+\cdots+X^{n-1}\) is irreducible over \(\mathbb Q\) by the Eisenstein test after translation by one.
It stays irreducible over \(K\) since \([K:\mathbb Q]\) is coprime to \(n-1\), so \(n-1\) divides \([K(\zeta):K]\).
Every \(\zeta^{-s}\) with \(s\ne0\) is primitive, so vanishing would force all \(b_i\) equal, impossible for nonzero \(b_i\) of sum zero.

Define \(\chi_0=1\) and \(\chi_s=-B_s/B_{-s}\) for \(s\ne0\).
Equation (6) gives \(\chi_u\chi_v=\chi_{u+v}\) when \(u,v,u+v\) are nonzero.
The other cases follow from \(\chi_s\chi_{-s}=1\).
Hence \(\chi_s=\zeta^{-cs}\) for some \(c\in I\), and \(B_s=-\zeta^{-cs} B_{-s}\) even at zero.
Fourier inversion yields \(b_i=-b_{c-i}\), impossible at the unique index with \(2i=c\).
This proves
\[
              \Delta\le3+2\log(4n),\qquad
              \sum_i a_i^2=n+O(\log n).                                    \tag{7}
\]

### A contradiction from the signs

Set \(\delta=\sum_{i\ne0}(1-|a_i|)\le\Delta\), and let \(h\) count the negative \(a_i\) with \(i\ne0\).
If \(h>0\), the endpoint bound and the arithmetic-geometric mean inequality give
\[
        1\le\varepsilon\prod_{i\ne0}(1+a_i)
           \le 2^{n-1-h}(\delta/h)^h .
\]
Since \(\delta=O(\log n)\), the last expression tends to zero on any subsequence with \(h\ge c n\) for fixed \(c>0\).
Thus \(h=o(n)\).

For \(x\in\{-1,1\}^I\) form the integer
\[
 W(x)=\sum_{g\in D_n}\sum_{\tau=\pm1}\prod_{i\in I}(1+\tau x_i a_{g(i)})
     =2\sum_{\substack{S\subseteq I\\ |S|\ {\rm even}}} A(S)\prod_{i\in S}x_i .
\]
Take \(k=(n-1)/2\) and any \(x\) with exactly \(k\) negative entries.
For every \(g,\tau\) at least \(\ell=k-1-h\) factors have \(\tau x_i=-1\), \(g(i)\ne0\) and \(a_{g(i)}>0\).
For large \(n\) we have \(\ell\sim n/2\), and any \(\ell\) of these factors sum to at most \(\delta\).
Bounding the exceptional factor by three and the remaining factors by two gives
\[
                 |W(x)|\le 4n\cdot3\cdot 2^{n-1-\ell}(\delta/\ell)^\ell=o(1).
\]
It follows that \(W(x)=0\) on this whole set of sign vectors.

Define
\[
            C(t)=\prod_{i\in I}\bigl((1+a_i)+(1-a_i)t\bigr)
                =\sum_{j=0}^{n} C_j t^j .
\]
Summing \(W(x)\) over the same vectors gives \(2n(C_k+C_{n-k})\), since the choice \(\tau=-1\) interchanges the signs.
Both coefficients are strictly positive for large \(n\).
To see this, put \(r_i=(1-a_i)/(1+a_i)\) and let \(e_j\) be the \(j\)-th elementary symmetric sum of the positive numbers \(r_i\) with \(i\ne0\), with \(e_0=1\).
For \(j=k,n-k\),
\[
    C_j=\prod_i(1+a_i)\bigl(e_j+r_0e_{j-1}\bigr),\qquad
    r_0=-(2+\varepsilon)/\varepsilon .
\]
Each product in \(e_j\) contains at least \(j-h\) indices with \(a_i>0\).
Counting these indices gives
\[
      (j-h)e_j\le\left(\sum_{i\,:\,a_i>0} r_i\right)e_{j-1}
                       \le\delta e_{j-1}.
\]
Therefore \(e_j/e_{j-1}=o(1)\), and \(\prod_i(1+a_i)<0\) proves the asserted signs.
This contradicts the vanishing sum of \(W\).

<a id="remaining"></a>
## What integrality still permits

The obstruction uses the individual dihedral sums (5).
Integrality of (1) alone constrains the sums of all words having each fixed number of ones.
With pairwise coprime denominator ideals the exact local condition for \(F\) is that every coefficient of \(\partial F/\partial a_i\) have valuation at least \(e\) at every \(\mathfrak p\mid\mathfrak d_i\) as above.
Here one differentiates the formal expression (1) before specifying the parameters.
Indeed the terms independent of \(a_i\) are locally integral and the remaining part is \(a_i\,\partial F/\partial a_i\).
The next question is whether cancellation in these grouped coefficients can evade (5) and meet (2) at arbitrarily small \(\varepsilon\).
The prime length argument relies on nonzero parameters for the division and on prime length for the Fourier calculation.
It leaves open the construction with only integral trace coefficients, as well as the unrestricted gap.

## Assessment history

### Decision prime

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:00 |
| status | proved |
| reason | I accept the trace estimate and its arithmetic conditions. The prime length obstruction uses nonvanishing of every parameter and integrality of each indicated orbit sum. These are stronger assumptions than integrality of the trace alone. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Trace and measure](#product) | All odd lengths at least three, the stated real parameters, (1)–(3), both endpoints and the implication for arbitrarily small positive parameters, together with the local and prime length assertions below. |
| argument | [Reflection](#reflection) | Both coefficient fields, coprime ideals, all prime powers, and (4) implying integral coefficients and (5) with multiplicities. |
| argument | [Prime obstruction](#prime) | Nonzero parameters in both settings, odd primes, (5) and \(F(1)\le-1\), all frequencies in (6), (7) and the uniform sign contradiction. |
| argument | [Remaining conditions](#remaining) | Exact local derivative condition under coprimality and limits of the obstruction. |
| dependency | [Interval bound](Yin_C_G0980_v9.md#interval) | Upper bound for a real monic reciprocal polynomial of positive total logarithmic measure with arbitrary root multiplicities. |
| dependency | [Disk argument](Yin_C_G0980_v9.md#slit) | Upper bound from the disk map, including the zero orders and normalization used in (3). |
| support | [Measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm and total root product including circle roots. |
| dependency | [Irreducibility](../audits/literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 4.1 applied to the translated prime cyclotomic polynomial over the rationals. |
| review | [R2706](../audits/reviews/Yin_R_G2706_v1.md#finding) | Independent review of the trace construction, both endpoint values, the local criterion, and the full prime length argument including the signs and every Fourier frequency. |

## Current assessment

[Selected decision](#decision-prime)
