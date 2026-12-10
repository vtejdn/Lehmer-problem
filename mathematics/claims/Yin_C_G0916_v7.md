---
author: Yin
---

# The degree of the fixed angular observation needed to detect a denominator

<a id="budget"></a>
## A necessary degree for every integral polynomial test

Let \(P\in\mathbb Q[z]\) be monic of degree \(d\ge1\) with constant term of absolute value one.
Let \(H,J\) be monic products of cyclotomic polynomials, either of which may be one.
Put \(T=2+z+z^{-1}=|1+z|^2\) on the circle and set \(Y=|PH/J|^2\).
For \(G\in\mathbb Z[T,V]\) write \(m(G(T,Y))\) for the Haar integral of the logarithm of the absolute value.
For a nonzero composition of negative logarithmic measure, necessarily
\[
             \deg_T G\ \ge\ |d+\deg H-\deg J|.                            \tag{1}
\]
In particular, with no correction, every test of degree less than \(d\) in the fixed angular observation has nonnegative logarithmic measure, regardless of its coefficients or its degree in the squared modulus.
With arbitrary corrections, a negative test requires \(\deg_T G+\deg J\ge d\).
The [exact cost without a degree bound](Yin_C_G0922_v2.md#cost) can be strictly negative for the same input.

For a rational polynomial with real coefficients its squared boundary modulus is the restriction of \(P(z)P(z^{-1})\).
By symmetry this Laurent polynomial belongs to \(\mathbb Q[T]\), using the monic trace polynomials for \(z^n+z^{-n}\).
Its degree in \(T\) is \(d\) and its leading coefficient is \(P(0)\).
Likewise the squared moduli of \(H,J\) belong to \(\mathbb Z[T]\), of degrees \(\deg H,\deg J\) and leading coefficients of absolute value one.
Write \(Y=B(T)/C(T)\) in this representation, without requiring cancellation.
Then \(\deg B-\deg C=\Delta=d+\deg H-\deg J\), both leading coefficients have modulus one, and \(m(C(T))=0\).
For \(G=\sum_{i=0}^k A_i(T)V^i\ne0\), multiplying its composition by \(C^k\) gives \(\sum_i A_iB^i C^{k-i}\).
When \(\deg_T G<|\Delta|\), the degrees of its nonzero summands,
\[
              k\deg C+i\Delta+\deg A_i,
\]
are pairwise distinct.
The leading coefficient of their sum is a nonzero integer as the unique highest summand has this property.
On substituting \(T=2+z+z^{-1}\), the outermost Laurent coefficient is the same integer.
Jensen's formula gives nonnegative logarithmic measure, proving (1).
This derivation applies directly to the full root list after any positive power, because its constant and leading terms still have absolute value one.

<a id="sharpness"></a>
## Every division of the degree between the test and the correction is attained

Let \(m\ge4\) be a power of two and \(d=2m\).
For any prescribed real \(L>0\), \(\delta>0\) and any finite nonempty set of positive powers \(\mathcal A\) containing one, there exists a single monic reciprocal irreducible \(P\in\mathbb Z[1/3][z]\) of degree \(d\) with constant term one and one positive exterior root.
Its monic logarithmic measure is in \((0,\delta)\), each positive power retains the degree, and every coefficient in degrees \(1,\ldots,m-2\) vanishes.
For each \(a\in\mathcal A\) and each \(0\le s\le d\) there are a monic cyclotomic product \(J\) of degree \(s\) and an integral \(G(T,V)\) of degree one in \(V\) and exactly \(d-s\) in \(T\) such that
\[
                    m(G(T,|P_{[a]}/J|^2))<-L.                           \tag{2}
\]
Thus (1) is sharp at every split with \(H=1\), and in the uncorrected case the first possible degree \(d\) can already give an arbitrarily negative integral.
The finite powers are prescribed before the sample is chosen.

Start with \(P_0(z)=(z^m-1)^2\).
Fix \(\cos(2\pi/m)<c<1\), and for \(0<\lambda<1\) set
\[
   P_\lambda=P_0+\lambda z^{m-1}(2cz-z^2-1).
\]
Its real centered value on the circle after multiplication by \(z^{-m}\) is
\[
                 2\cos(mt)-2+2\lambda(c-\cos t).
\]
It is negative at every intermediate point \(t=(2j+1)\pi/m\).
At the grid \(t=2\pi j/m\), \(0\le j<m\), it is positive except at zero, where it is strictly negative.
The two neighboring intervals of each positive grid point therefore supply \(2m-2\) distinct circle roots.
The signs \(P_\lambda(0)>0,\ P_\lambda(1)<0\) and monicity supply a positive reciprocal pair off the circle.
Degree counts all the listed roots with multiplicity one.

Perturb just the coefficients at \(m-1,m,m+1\), keeping the outer two of these equal and all the preceding strict inequalities.
Use a common denominator \(3^e\) as large as necessary.
Choose the numerator at \(m-1\) even and prime to three, and the central numerator divisible by four.
Each prescribed congruence class has bounded mesh in the numerator and hence permits arbitrarily close approximation.
Modulo two the result is \(1+z^{2m}\), and at one its value is two modulo four in the local ring \(\mathbb Z_{(2)}\).
Translation by one gives an Eisenstein polynomial at two since \(2m\) is a power of two.
This proves irreducibility, and \(3^e\) is the exact scalar denominator.
The unique root of maximal modulus has a singleton fiber under every positive power, so transitivity gives the same fiber size for every root.
As \(\lambda\downarrow0\) and the perturbation tends to zero, the exterior root tends to one by continuity of roots.

For \(a\in\mathcal A\) write \(P_{0,[a]}=(z^{m/g}-1)^{2g}\) with \(g=\gcd(a,m)\).
By coefficient continuity of the full power polynomials we may make
\[
   \sup_{|z|=1}\left||P_{[a]}(z)|^2-|P_{0,[a]}(z)|^2\right|< e^{-L}
\]
for all the prescribed powers while keeping all preceding properties.
The two squared moduli are distinct as rational Laurent functions, since \(P_{[a]}\) has an off-circle root whereas \(P_{0,[a]}\) has only roots of unity.
For a power of two \(n\), the product \(z^n-1\) has monic cyclotomic divisors of every degree from zero to \(n\).
Indeed its factor degrees start at one and then are \(1,2,4,\ldots,n/2\) for \(n\ge2\), and their subset sums cover the interval.
Taking the indicated number of copies yields a divisor \(J\mid P_{0,[a]}\) of each degree \(s\).
The squared modulus of the integral cyclotomic product \(P_{0,[a]}/J\) is an integer polynomial \(A(T)\) of degree \(d-s\), including the constant when \(s=d\).
Take \(G=V-A(T)\).
Its evaluated logarithmic integral equals that of the displayed difference because \(m(|J|^2)=0\).
The strict supremum bound proves (2).

<a id="limits"></a>
## What the comparison detects

The same construction can make the centered boundary logs of \(P_{[a]}\) arbitrarily close in \(L^2\) to those of \(P_{0,[a]}\) on the finite list.
Indeed the reflected linear factors converge in \(L^2\) by dominated convergence of their squared Fourier coefficients, bounded by \(1/(4n^2)\) for each nonzero index of absolute value \(n\).
The exact scalar denominator can grow without bound during this approximation, even in one fixed degree.
Thus the neighborhood excluding zero-cost inputs for an individual positive-cost rational observation in the [fixed-model estimate](Yin_C_G0922_v2.md#neighborhood) cannot have a common positive radius for this family.
For the [separated rational orbits](Yin_C_G0916_v6.md#length), (1) also applies to each individual powered input.
The examples attaining (2) approximate a cyclotomic grid and impose no separation on the signed sums of their distinct powers.
The restricted tests in (1) alone cannot certify global integrality of the unknown polynomial.

## Assessment history

### Decision angular-degree-budget

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:20 |
| status | proved |
| reason | The distinct Laurent leading degrees exclude negative tests below the stated threshold. Perturbed cyclotomic grids attain every split between the angular degree and the correcting denominator. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Necessary degree of the angular observation](#budget) | Necessary degree of the angular observation. |
| argument | [Sharp examples at every split](#sharpness) | Sharp examples at every split. |
| argument | [Approximation by integral squared moduli](#limits) | Approximation by integral squared moduli. |
| dependency | [Unrestricted testing minimum](Yin_C_G0922_v2.md#cost) | Unrestricted testing minimum. |
| dependency | [Fixed-model exclusion neighborhood](Yin_C_G0922_v2.md#neighborhood) | Fixed-model exclusion neighborhood. |
| dependency | [Separate orbit models with a sharp initial segment](Yin_C_G0916_v6.md#length) | Separate orbit models with a sharp initial segment. |
| review | [Degree tradeoff, irreducibility and simultaneous finite powers](../audits/reviews/Yin_R_G1194_v1.md#finding) | Degree tradeoff, irreducibility and simultaneous finite powers. |

## Current assessment

[Selected decision](#decision-angular-degree-budget)
