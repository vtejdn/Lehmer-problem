---
author: Yin
---

# Rational signed sections through the two degree records at eight and ten

<a id="angles"></a>
## Certified bounds for the original exponents

The [native verifier](record_salem_incidence.py) uses the degree-ten Lehmer minimum and the degree-eight minimum in their [positive Salem orientations](../../../claims/Yin_C_G0901_v377.md#records).
The [initial bound and reduction](../../../claims/Yin_C_G0901_v413.md#bounds) use \(x>7/6\) for either exterior root, and begin with \(V<10^{65}\).
The chosen neutral root \(\mu\) has positive imaginary part and \(0<\Re\mu<1/2\).
It is the unique root in this region; its isolated ball is also the only one intersecting the enclosure for \(1/\bar\mu\).
Put \(\gamma=\arg(\mu)/\pi\), using the principal argument, and
\[
 e_U=\frac2\pi\arctan\frac{\Im(\mu^U)}{x^U-\Re(\mu^U)}.
\]
All roots and subsequent real and complex expressions are enclosed at 2048-bit precision.
The floor of \(2^{1700}\gamma\) is isolated as one integer.
Apply the ordinary Euclidean continued fraction to this integer divided by \(2^{1700}\); take the first denominators above \(10^{68}\) and \(10^{155}\) and their numerators.
The truncation selects proposed rational approximants.
The verifier then checks \(\gcd(P_0,Q_0)=1\) and, using the original enclosure of \(\gamma\),
\[
 |Q_0\gamma-P_0|<10^{-67},\qquad |Q_1\gamma-P_1|<10^{-150}.
\]
For each \(1\le U\le1150\) the denominator in the arctangent is certified positive.
For \(t=Q_1e_U\), its integer part \(a\) is uniquely determined by the interval and the smaller of \(t-a,\ a+1-t\) is certified greater than \(10^{-4}\).
Here are the denominator digit lengths and the smallest distance rounded down in millionths.

| Degree | Digits in \(Q_0,Q_1\) | Millionths | \(U\) |
| ---: | --- | ---: | ---: |
| 10 | 69, 156 | 103 | 522 |
| 8 | 70, 157 | 138 | 751 |

Two final integer checks give \(110Q_0<(7/6)^{1150}\) and \(14{,}300{,}000Q_1<(7/6)^{2700}\) for each seed.

<a id="enumeration"></a>
## Modular elimination and exact proportionality in the number field

For each \(1\le U\le1150,\ U<V\le2700\) and \(\varepsilon=\pm1\), put \(N(X)=X^{U+V}-\varepsilon,\ D(X)=X^V-\varepsilon X^U\).
If \(N(x)/D(x)\) is rational, then for any two roots \(r,s\) of its monic input minimum modulo a common integer \(l\) one has
\[
                 N(r)D(s)-N(s)D(r)\equiv0\pmod l .
\]
Indeed if \(a,b\) are the coprime numerator and denominator of the ratio, then \(bN-aD\) vanishes in \(\mathbb Z[X]/(\min x)\).
The two evaluations therefore annihilate the unimodular vector \((b,-a)\) modulo \(l\), forcing their determinant to vanish.
The verifier checks both modular roots and uses this determinant without taking any modular inverse of \(D\).
The following are all the triples surviving its first modulus for each seed.

| Degree | \(l\) | \(r,s\) | Survivors \((U,V,\varepsilon)\) |
| ---: | ---: | --- | --- |
| 10 | 1000039 | 163021, 661264 | \((614,1233,+1)\) |
| 8 | 1000003 | 107507, 455249 | \((3,14,-1),(434,2434,+1),(565,1949,-1),(779,1622,-1)\) |

The powers up to \(3850=1150+2700\) are computed by repeated multiplication by \(X\) modulo the indicated monic minimum.
At each surviving triple the vector \(D\) in the power basis is nonzero.
For a nonzero coordinate \(D_i\), the program tests \(D_iN=N_iD\) over the integers and recovers \(N_i/D_i\) as a reduced fraction on equality.
The only equality is the degree-eight triple \((3,14,-1)\), with ratio \(2\).
No coprimality condition is put on \(U,V\).

Run from the repository root with Python and python-flint.

~~~text
python -B mathematics/computations/programs/Yin_J_G0185/record_salem_incidence.py
~~~

The executed environment used CPython 3.14.3, python-flint 0.9.0 and FLINT 3.6.0.
