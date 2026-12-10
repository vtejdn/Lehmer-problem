---
author: Yin
---

# The angular degree of an exact denominator certificate on the separated rational orbits

<a id="price"></a>
## Exponential cost per degree in the squared modulus

The [rational power-orbit models with a sharp initial zero segment](Yin_C_G0916_v6.md#length) may be chosen so that detecting their entire denominator cost requires exponential angular degree.
Write \(d\) for the degree of a sample \(P\), \(K\) for the length prescribed in that construction, \(q=3^e\) for its exact scalar denominator and \(Y=|P(z)|^2\) for its boundary observation.
Put \(T=2+z+z^{-1}\), \(t=d/2-K-1\) and \(N=3^t+1\).
The construction permits \(t\ge d/4\).
For every \(G\in\mathbb Z[T,V]\) with \(k=\deg_V G\ge1\) and nonzero composition, attainment of the [exact minimum](Yin_C_G0922_v2.md#cost) implies
\[
  m(G(T,Y))=-2k\log q\quad\Longrightarrow\quad
             \deg_T G\ \ge\ k\bigl(\varphi(N)-d\bigr).
 \tag{1}
\]
In particular \(\deg_T G/k\ge 3^{d/8}/\sqrt2-d\), using \(\varphi(n)\ge\sqrt{n/2}\).
Thus increasing the degree in \(Y\) also increases the necessary angular degree for recovering its full proportional cost.
The estimate concerns exact attainment; the [degree threshold for any negative value](Yin_C_G0916_v7.md#budget) has a different conclusion.

<a id="reduction"></a>
## An exterior-root model with a prescribed reduction at its bad prime

At a fixed stage of the construction choose its power-of-two degree \(d\) large enough that \(t=d/2-K-1\ge d/4\), as well as meeting the real approximation and frequency requirements.
In the cyclic group of \(\mathbb F_{3^{2t}}^\times\) take \(w\) of order \(N=3^t+1\).
The order of three modulo \(N\) is exactly \(2t\), since it divides \(2t\) and every proper divisor of \(2t\) is at most \(t\), with \(3^j-1<N\) there.
Thus the minimum \(\Psi\) of \(w\) over \(\mathbb F_3\) is monic of degree \(2t\), with distinct roots permuted by inversion because \(w^{3^t}=w^{-1}\).
Its constant coefficient is one by pairing the inverses, and it is reciprocal.
Require the primitive numerator \(A=qP\) to satisfy
\[
                      A(z)\equiv z^{K+1}\Psi(z)\pmod3.
\]
This coefficient array is reciprocal in degree \(d\), vanishes at both ends through the prescribed zero segment, and is nonzero at index \(K+1\).
The numerator entries on free positions in the [irreducible approximation](Yin_C_G0916_v5.md#realization) already occupy classes modulo two or four, which are compatible with every prescribed class modulo three.
Choosing those entries in the combined classes approximates the real coefficients to arbitrary accuracy by increasing \(e\).
The numerator at \(K+1\) is prime to three, so the exact denominator is still \(3^e\).
This approximation preserves the [required measure accuracy](Yin_C_G0916_v6.md#realization), all finite Fourier tests, and hence all the signed separation and power-window properties at that stage.

<a id="certificate"></a>
## What a zero-measure cleared certificate must contain

Let \(H(T)=A(z)A(z^{-1})\), an integer polynomial in \(T\) of degree \(d\), so \(Y=H/q^2\).
Write \(G(T,V)=\sum_{i=0}^k G_i(T)V^i\), \(G_k\ne0\).
Clearing the denominator gives
\[
 C(T)=q^{2k}G(T,Y)=\sum_{i=0}^k q^{2(k-i)}G_i(T)H(T)^i
 \in\mathbb Z[T],\qquad \deg C\le\deg_T G+kd .
\]
If the minimum is attained, \(m(C(T(z)))=0\).
Write \(D=\deg C\).
The polynomial \(L(z)=z^D C(2+z+z^{-1})\) has exact degree \(2D\), nonzero constant coefficient and zero logarithmic measure.
By Kronecker's theorem it is a signed monic cyclotomic product, so its reduction modulo three is nonzero.
In the Laurent polynomial ring in characteristic three, \(C(T(z))\) reduces to \(G_k(T(z))H(T(z))^k\).
At \(w\), the reductions of both \(A(z)\) and \(A(z^{-1})\) have a simple zero because \(w,w^{-1}\) are simple roots of \(\Psi\).
Consequently the reduction of \(L\) has a zero of multiplicity at least \(2k\) at \(w\).

For \(3\nmid M\), the roots of \(\overline{\Phi_M}\) in characteristic three have exact order \(M\) and are simple, by separability and factorization of \(z^M-1\).
For \(j\ge1\) one has \(\overline{\Phi_{3^j M}}=\overline{\Phi_M}^{\,\varphi(3^j)}\), by the usual quotient of \(\Phi_M(z^{3^j})\) by \(\Phi_M(z^{3^{j-1}})\).
Hence every individual cyclotomic factor in \(L\) whose reduction vanishes at \(w\) vanishes to the same multiplicity at *every* element of order \(N\).
There are \(\varphi(N)\) such elements.
Thus \(2D\ge2k\varphi(N)\), proving (1).

For any test below the degree threshold in (1), the same nonzero cleared \(L\) has strictly positive logarithmic measure
\[
                       m(L)=m(G(T,Y))+2k\log q .
\]
An absolute approach to the minimum from within that degree restriction on a sequence of samples and tests would therefore give actual integer polynomials of positive logarithmic measure tending to zero.
The constructed rational samples guarantee exact attainment at unrestricted degrees, but do not supply this required sequence of restricted tests.

## Assessment history

### Decision residue-order-certificate-degree

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:22 |
| status | proved |
| reason | The prescribed reciprocal reduction forces the cleared zero-measure polynomial to vanish with the required multiplicity at every residue of the chosen large order. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Exponential angular degree per observed degree](#price) | Exponential angular degree per observed degree. |
| argument | [A prescribed reduction on the existing rational model](#reduction) | A prescribed reduction on the existing rational model. |
| argument | [Cyclotomic conductors and the restricted-test deficit](#certificate) | Cyclotomic conductors and the restricted-test deficit. |
| dependency | [Sharp initial segment model](Yin_C_G0916_v6.md#length) | Sharp initial segment model. |
| dependency | [Real approximation and irreducibility](Yin_C_G0916_v5.md#realization) | Real approximation and irreducibility. |
| dependency | [Exact unrestricted minimum](Yin_C_G0922_v2.md#cost) | Exact unrestricted minimum. |
| dependency | [Degree threshold for a negative value](Yin_C_G0916_v7.md#budget) | Degree threshold for a negative value. |
| review | [Residue polynomial, multiplicities and restricted-test condition](../audits/reviews/Yin_R_G1198_v1.md#finding) | Residue polynomial, multiplicities and restricted-test condition. |

## Current assessment

[Selected decision](#decision-residue-order-certificate-degree)
