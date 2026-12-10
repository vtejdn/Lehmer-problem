---
author: Yin
---

# The size of the deficit when the angular degree is restricted

<a id="deficit"></a>
## A uniform lower bound on a family of separated rational orbits

Put \(T=2+z+z^{-1}\) on the unit circle and write \(m_T(C)=m(C(T(z)))\) for the logarithmic Mahler measure of a nonzero composition.
Let \(P\in\mathbb Q[z]\) be monic reciprocal of degree \(d\ge1\), with constant term one and least positive clearing denominator \(q\).
Write \(Y=|P|^2=H(T)/q^2\), where \(H\in\mathbb Z[T]\) has degree \(d\).
For \(k\ge1\) and an integer \(D\ge d\), let
\[
 E_k(P,D)=\inf_G m_T\!\left(q^{2k}G(T,Y)\right),\qquad
 \delta_D(P)=\inf_{k\ge1} E_k(P,D)/k .
\]
The tests are \(G\in\mathbb Z[T,V]\) with \(\deg_VG=k\), \(\deg_TG\le kD\) and nonzero composition.
The cleared composition is integral, so each \(E_k\) is nonnegative.
It measures the excess over the [unrestricted minimum](Yin_C_G0922_v2.md#cost) of \(-2k\log q\).
Products of admissible tests are admissible with the summed degrees, hence \(E_k\) is subadditive and \(\delta_D(P)=\lim_{k\to\infty}E_k(P,D)/k\).

At any stage of the [separated rational orbit construction](Yin_C_G0916_v8.md#reduction), fix its degree \(d\), initial zero-coefficient length \(K\), and \(h=2t=d-2K-2\ge d/2\) as there.
After fixing any integer \(D\ge d\) and any \(0<\eta<1\), the sample can be chosen with arbitrarily large denominator \(q=3^e\) so that, simultaneously for every \(k\ge1\),
\[
        \frac{E_k(P,D)}{k}\ \ge\
           (1-\eta)\frac{h}{h+2(D+d)}\log q .                           \tag{1}
\]
All the [initial coefficient, signed orbit and window conclusions](Yin_C_G0916_v6.md#length) and the [large residue order](Yin_C_G0916_v8.md#price) continue to hold.
The parameters \(D,\eta\) may be prescribed separately at each stage, including as functions of the selected degree and the earlier samples.
In particular the right side of (1) may exceed any prescribed finite positive deficit per unit of \(V\)-degree at that stage.

For every sample, independently of the construction, there is also the upper bound
\[
       E_k(P,D)\le
        \frac{dk(k+1)}{kD+1}\log q+\log\bigl(2(kD+1)\bigr),\qquad
       \delta_D(P)\le \frac dD\log q .                                  \tag{2}
\]
Since \(h\ge d/2\) and \(D\ge d\), the models selected for \(D\) attain \(\delta_D(P)\ge(1-\eta)(d/(9D))\log q\).
Thus the order \(d/D\) in the universal normalized upper bound is necessary when the sample may be selected for the budget.

<a id="lift"></a>
## Prescribing a deeper congruence while approximating the real sample

Retain the irreducible reciprocal polynomial \(\Psi\in\mathbb F_3[z]\) of degree \(h=2t\) used to specify the residue of the primitive numerator in the preceding construction.
Fix a monic reciprocal integral lift \(B\) of \(\Psi\), with constant term one.
It is irreducible over \(\mathbb Q\) by reduction modulo three.
We will vary its central coefficient, always in its prescribed residue class.
For \(E=e\log3\) and \(\theta=h/(h+2(D+d))\), choose that coefficient within three of \(\exp(\theta E)\), with the other coefficients fixed.
Then
\[
                              m(B)=\theta E+O_h(1).                      \tag{3}
\]
Indeed we may choose the other nonleading coefficients from \(\{-1,0,1\}\) according to their residues.
The logarithm of the sum of the absolute coefficients bounds \(m(B)\) above, and \(|B(1)|\le 2^h\exp(m(B))\) gives the lower bound for all sufficiently large \(e\).

Let \(A=qP\) be the integer numerator to be chosen.
For \(L=e-c\ge1\) prescribe
\[
                          A(z)\equiv z^{K+1}B(z)\pmod{3^L}.              \tag{4}
\]
Here \(c\) is chosen first, using only the required approximation accuracy at this stage.
The right side has reciprocal coefficient symmetry in degree \(d\) and is zero at both ends through the prescribed initial segment and its reflection.
The leading and constant terms of \(A\) are \(3^e\), satisfying (4).
On the free positions the [conditions modulo two and four](Yin_C_G0916_v5.md#realization) coexist with (4) by the Chinese remainder theorem.
After division by \(q\), the permissible coefficients there have mesh at most \(4\cdot 3^{-c}\), independently of \(e\) and of the chosen lift.
Choosing \(c\) large enough therefore preserves every required strict tolerance, including the [accuracy of the exterior root](Yin_C_G0916_v6.md#realization), while \(e\) is still arbitrarily large.
The coefficient at \(K+1\) is a unit modulo three by (4), so \(q\) is the exact denominator.
The reduction modulo three remains the one with the prescribed large-order root.

<a id="resultant"></a>
## A lower bound from divisibility and one resultant

Write \(A=z^{d/2}a(T)\), \(B=z^t b(T)\).
The trace polynomials \(z^j+z^{-j}\) are monic integral polynomials of degree \(j\) in \(T\) for \(j\ge1\).
Consequently \(a,b\in\mathbb Z[T]\), \(b\) is monic of degree \(t\), \(H=a^2\), and (4) gives \(a\equiv b\bmod 3^L\) since \(d/2=t+K+1\).
The polynomial \(b\) is irreducible over \(\mathbb Q\) because a proper factorization would lift to a proper factorization of \(B\).

For any admissible \(G=\sum_{i=0}^k G_i(T)V^i\), the nonzero cleared polynomial is
\[
           C=\sum_{i=0}^k q^{2(k-i)}G_i a^{2i}
             \ \in\ (3^L,b)^{2k},\qquad \deg C\le k(D+d).               \tag{5}
\]
Indeed both \(q\) and \(a\) belong to \((3^L,b)\).
Write \(C=b^u R\) in \(\mathbb Z[T]\) with \(b\nmid R\).
If \(u\ge k\), Jensen gives \(m_T(R)\ge0\), whence \(m_T(C)\ge k\,m(B)\).

Suppose \(u<k\).
Since \(b\) is monic, successive division gives a unique finite expansion \(C=\sum_j c_j b^j\) with \(\deg c_j<t\) for nonzero \(c_j\).
For \(j<2k\), all coefficients of \(c_j\) are divisible by \(3^{(2k-j)L}\).
To see this, expand the multiplier of each ideal generator \(3^{(2k-i)L}b^i\) in the same basis.
Only \(i\le j\) contribute to \(c_j\), and addition of the resulting remainders, all of degree less than \(t\), does not introduce a carry.
In particular \(R\bmod b=c_u\) is divisible coefficientwise by \(3^{(2k-u)L}\).

Let \(r=\deg R\), \(R^\#(z)=z^rR(T(z))\), and let \(\alpha\) be a root of \(B\).
Both \(\alpha\) and its inverse are algebraic integers, so \(R^\#(\alpha)\) is divisible by \(3^{(2k-u)L}\) in the ring of integers of \(\mathbb Q(\alpha)\).
It is nonzero because \(b\) is the minimal polynomial of \(T(\alpha)\) and \(b\nmid R\).
Taking its norm gives a nonzero integer resultant satisfying
\[
 h(2k-u)L\log3\ \le\ \log|\operatorname{Res}(B,R^\#)|
        \ \le\ h\,m_T(R)+2r\,m(B)+2hr\log2 .                            \tag{6}
\]
For the upper bound use \(|x-y|\le2\max(1,|x|)\max(1,|y|)\) for each root pair and include the leading coefficient of \(R^\#\).
The shifted polynomial has degree \(2r\) and measure \(m_T(R)\), including the constant case.
Since \(r\le k(D+d)\) and \(u<k\), (6) gives
\[
     m_T(C)\ge m_T(R)\ge
       k\left(L\log3-2(D+d)\bigl(m(B)/h+\log2\bigr)\right).
\]
By (3), \(L\log3=E-c\log3\) and \(1-2(D+d)\theta/h=\theta\), both cases give \(m_T(C)\ge k(\theta E-O_{d,D,c}(1))\).
The error is independent of \(k\) and of the test.
Taking \(e\) sufficiently large proves (1) on the same sample for all \(k\).

<a id="lattice"></a>
## A finite-index coefficient lattice supplies the upper bound

Write \(\mathcal P_j=\mathbb Z[T]_{\le j}\), let \(n=kD\), and consider the full-rank sublattice
\[
       \Lambda=\sum_{i=0}^k q^{2(k-i)} H^i \mathcal P_{n-id}
                     \ \subseteq\ \mathcal P_n .
\]
All the degree bounds are nonnegative, and the summand \(i=0\) is \(q^{2k}\mathcal P_n\).
For every prime \(p\mid q\), \(A=qP\) has nonzero reduction by minimality of \(q\).
So does \(A(z)A(z^{-1})\) in the Laurent polynomial domain over \(\mathbb F_p\), hence \(H(T)\) has nonzero reduction.
Multiplication by \(H^i\) on polynomials modulo \(q^2\) is injective.
Indeed, for each prime power dividing \(q^2\), reduction modulo \(p\) and successive division by \(p\) show that divisibility of \(H^i U\) by that prime power forces the same divisibility of \(U\).

For each \(1\le i\le k\), choose the coefficient vector of \(U_i\in\mathcal P_{n-id}\) independently from representatives modulo \(q^2\).
The resulting sums \(\sum_{i=1}^k q^{2(k-i)}H^iU_i\) are distinct modulo \(q^{2k}\mathcal P_n\).
Reducing two equal sums modulo \(q^2\) first gives equality of the representatives \(U_k\) by injectivity.
Cancel their equal terms and divide by \(q^2\), repeating until \(U_1\) has also been recovered.
Dividing the ambient cardinality by this lower bound for the image gives
\[
        [\mathcal P_n:\Lambda]\le
            q^{2k(n+1)-2\sum_{i=1}^k(n-id+1)}=q^{dk(k+1)} .            \tag{7}
\]
For \(q=1\) the lattice is the full coefficient lattice and (7) also holds.

Use the integral monic basis \(1,D_1(T-2),\ldots,D_n(T-2)\) with \(D_j(z+z^{-1})=z^j+z^{-j}\).
It preserves the coefficient lattice and each nonconstant basis function has absolute value at most two on the circle.
For \(I=[\mathcal P_n:\Lambda]\), the coefficient cube \(\{0,\ldots,\lfloor I^{1/(n+1)}\rfloor\}^{n+1}\) contains more than \(I\) points.
Two points in one coset give a nonzero \(C\in\Lambda\) of supremum norm at most \(2(n+1)I^{1/(n+1)}\) after substituting \(T=T(z)\).
In its displayed lattice representation the coefficient of \(V^i\) in the corresponding test has degree at most \(n-id\).
If that test has \(V\)-degree less than \(k\), add \(V^{k-1}(q^2 V-H)\).
This keeps its value, gives exact \(V\)-degree \(k\), and respects the angular budget since \(d\le n\).
Taking logarithms of the supremum bound and using (7) gives (2).

The deeper congruence restricts which samples can model near attainment at a prescribed angular budget.
It leaves the unrestricted denominator formula in force and gives no absolute lower bound on positive Mahler measures of arbitrary integer polynomials.

## Assessment history

### Decision deep-congruence-budget

| Field | Value |
| --- | --- |
| date | 2026-12-10T14:51 |
| status | proved |
| reason | A prescribed congruence and a resultant give the lower bound on one sample at every observation degree. Counting a coefficient lattice gives the matching order of the universal upper bound. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Finite and stable restriction costs](#deficit) | Finite and stable restriction costs. |
| argument | [A deep congruence at the bad prime](#lift) | A deep congruence at the bad prime. |
| argument | [Norm divisibility and the degree cost](#resultant) | Norm divisibility and the degree cost. |
| argument | [The upper bound from the coefficient lattice](#lattice) | The upper bound from the coefficient lattice. |
| dependency | [Unrestricted minimum](Yin_C_G0922_v2.md#cost) | Unrestricted minimum. |
| dependency | [Large residue order](Yin_C_G0916_v8.md#price) | Large residue order. |
| dependency | [Fixed-prime realization](Yin_C_G0916_v8.md#reduction) | Fixed-prime realization. |
| dependency | [Prescribed zero coefficients and signed separation](Yin_C_G0916_v6.md#length) | Prescribed zero coefficients and signed separation. |
| dependency | [Accuracy of the exterior measure](Yin_C_G0916_v6.md#realization) | Accuracy of the exterior measure. |
| dependency | [Admissible coefficient congruences](Yin_C_G0916_v5.md#realization) | Admissible coefficient congruences. |
| review | [Independent verification of the two bounds](../audits/reviews/Yin_R_G1199_v1.md#finding) | Independent verification of the two bounds. |

## Current assessment

[Selected decision](#decision-deep-congruence-budget)
