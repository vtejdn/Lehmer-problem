---
author: Yin
---

# The exact Lehmer infimum for the signed trace of a rational quartic

<a id="spectrum"></a>
## Affine tests of one signed observation

For a reciprocal quartic \(P\) define its real signed trace on the circle by \(X(z)=z^{-2}P(z)\).
On the [irreducible quartics with prime denominator](Yin_C_G0916_v10.md#encoding) this is \(a(T)/p\), where \(T=2+z+z^{-1}\); in particular \(X^2=|P|^2\).
Fix \(\eta>0\), \(0<\theta\le1\), and \(s\ge1\) an integer.
Use the same quartics of monic measure \(0<m(P)<\eta\), residue orders \(N>2\), and odd primes \(p\).
For \(U,V\in\mathbb Z[T]\), \(V\ne0\), \(U+VX^s\ne0\), impose
\[
                \max(\deg U,\deg V)+2s<\theta s\varphi(N)/2 .
\]
Let \(b_s(\eta,\theta)\) be the infimum over these choices of \(m_T(U+VX^s)+s\log p\).
The [unrestricted minimum](Yin_C_G0922_v2.md#cost) is \(-s\log p\) because \(a^s/p^s\) is reduced.
Write \(\Lambda\) for the infimum of positive logarithmic Mahler measures over integer polynomials.
Then
\[
             \Lambda\le b_s(\eta,\theta)
                         \le (2s-\lceil\theta s\rceil)\Lambda,\qquad
                      b_1(\eta,\theta)=\Lambda .
\]
In the signed case every reciprocal irreducible monic unit of positive measure and degree greater than two occurs with its own measure as an actual deficit.
The quartic can be chosen with arbitrarily large prime denominator and with monic measure at most \((2/p)^{1/4}\).
In particular, the full unrestricted gap is equivalent to a uniform positive lower bound on the signed affine deficits for any single prescribed pair \(\eta,\theta\).
The squared observation corresponds to \(s=2\).

<a id="positive"></a>
## Multiplicity forced by the power of the observation

The cleared polynomial \(C=p^sU+a^s V\) is nonzero and integral of degree \(D\le\max(\deg U,\deg V)+2s\).
Its pullback \(z^D C(T(z))\) has measure equal to the deficit and nonzero constant coefficient.
If that measure were zero, Kronecker's theorem would make the pullback a signed monic cyclotomic product with nonzero reduction modulo \(p\).
At the chosen residue \(w\) of order \(N\), \(\bar a(T(w))=0\) and the reduction of the pullback has a zero of multiplicity at least \(s\).
The [cyclotomic reduction argument](Yin_C_G0916_v10.md#positivity) gives the same multiplicity at every residue of order \(N\), so \(2D\ge s\varphi(N)\).
This contradicts the strict degree condition and proves the lower bound.

<a id="product"></a>
## Encoding a reciprocal seed with trace polynomials

Fix any monic irreducible reciprocal integer unit \(L\) of degree \(2g>2\) with \(m(L)>0\).
Write \(S(T(z))=z^{-g}L(z)\), so \(m_T(S)=m(L)\).
Use [prime divisors of the trace values](Yin_C_G0916_v10.md#primes) to choose arbitrarily large primes with \(r\) a root of \(\bar S\) and \(\varphi(N)\) arbitrarily large, and the [explicit lifting formula](Yin_C_G0916_v10.md#endpoint) to form a quartic over each such prime.
Then \(S=aW+pE\) for integral \(W,E\).
For \(s=1\), take \(V=W,\ U=E\); the cleared numerator is exactly \(S\).
Here \(\deg W\le g-1,\ \deg E\le g+1\), independently of the prime.
The nonzero reduction of \(S\) ensures \(V\ne0\).
Thus the signed test gives the stated individual measure, even when the relative angular budget and quartic monic measure are required to be arbitrarily small.

For general \(s\) take \(j=\lceil\theta s\rceil-1\), so \(0\le j\le s-1\) and \(j<\theta s\).
Let \(J_N(T(z))=z^{-\varphi(N)/2}\Phi_N(z)\), of measure zero.
The [trace-factor calculation](Yin_C_G0916_v10.md#reciprocal-gap) gives \(J_N(r)=0\bmod p\).
Put \(C=S^{2s-1-j}J_N^j\).
Each factor \(F\) of this product, counted as one copy of \(S\) or \(J_N\), has a representation \(aW_F+pE_F\) with \(\deg W_F\le\deg F-1,\ \deg E_F\le\deg F+1\).
Indeed reduce modulo \(p\), divide by the unit multiple of \(T-r\), then lift the quotient to \(\mathbb Z[T]\).
In the expansion of \(2s-1\) factors, every term contains either \(s\) factors \(a\) or \(s\) factors \(p\).
Consequently \(C=p^sU+a^sV\) with \(U,V\in\mathbb Z[T]\), \(V\ne0\) by reduction, and
\[
          \max(\deg U,\deg V)\le
                 (2s-1-j)g+j\varphi(N)/2+2s-1 .
\]
Since \(j<\theta s\), every sufficiently large supporting prime meets the strict angular budget.
The deficit is \((2s-1-j)m(L)\).
The [restriction of the absolute infimum to reciprocal irreducible units](Yin_C_G0916_v10.md#reciprocal-gap) gives the upper bound.
If an integer polynomial realizes the positive absolute infimum, its least positive-measure irreducible factor also realizes it and is reciprocal by the same restriction and strict nonreciprocal lower bound.
Its signed test then realizes the infimum, and conversely a minimizing signed test gives an integer polynomial of that measure by clearing.


<a id="example"></a>
## A signed test attaining the measure of Lehmer's degree-ten example

For \(L=z^{10}+z^9-z^7-z^6-z^5-z^4-z^3+z+1\) the trace polynomial is
\[
                     S=T^5-9T^4+27T^3-31T^2+12T-1 .
\]
Take \(p=167,\ r=41,\ u=-1020,\ v=1406\).
The residue \(w=70\) satisfies \(2+w+w^{-1}=41\bmod167\) and has order \(166\): repeated squaring gives \(70^{83}=-1\bmod167\), while \(70^2\ne1\bmod167\) and \(83\) is prime.
Then \(\varphi(N)=82\).
For \(a=167T^2-1020T+1406\), take
\[
\begin{split}
 V={}&102T^4+91T^3+139T^2+32T+31,\\
 U={}&-102T^6+532T^5-442T^4+51T^3-1006T^2-80T-261.
\end{split}
\]
Direct multiplication gives \(S=167U+aV\).
Here \(a(4)=-2\), the CRT conditions of the explicit lift hold, and the angular cost is \(6+2=8<\tfrac15\cdot82/2\).
Thus this signed affine test on an irreducible quartic returns \(m(L)\) at relative budget \(1/5\).
It is a single positive value of the deficit.

## Assessment history

### Decision signed-quartic-infimum

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:57 |
| status | proved |
| reason | The signed affine numerator reproduces every reciprocal seed. Clearing powers gives cyclotomic multiplicity and the stated two-sided bounds, with a verified example at prime 167. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Absolute infimum of the signed quartic tests](#spectrum) | Absolute infimum of the signed quartic tests. |
| argument | [Positivity under the strict angular budget](#positive) | Positivity under the strict angular budget. |
| argument | [Exact seed and higher-power constructions](#product) | Exact seed and higher-power constructions. |
| argument | [The degree-ten example at prime 167](#example) | The degree-ten example at prime 167. |
| dependency | [Unrestricted denominator cost](Yin_C_G0922_v2.md#cost) | Unrestricted denominator cost. |
| dependency | [Admissible quartics](Yin_C_G0916_v10.md#encoding) | Admissible quartics. |
| dependency | [Multiplicity at primitive residues](Yin_C_G0916_v10.md#positivity) | Multiplicity at primitive residues. |
| dependency | [Prime selection and residue orders](Yin_C_G0916_v10.md#primes) | Prime selection and residue orders. |
| dependency | [Explicit small quartic](Yin_C_G0916_v10.md#endpoint) | Explicit small quartic. |
| dependency | [Reciprocal seed infimum and cyclotomic trace factor](Yin_C_G0916_v10.md#reciprocal-gap) | Reciprocal seed infimum and cyclotomic trace factor. |
| review | [Independent proof review and exact arithmetic for the example](../audits/reviews/Yin_R_G1206_v1.md#finding) | Independent proof review and exact arithmetic for the example. |

## Current assessment

[Selected decision](#decision-signed-quartic-infimum)
