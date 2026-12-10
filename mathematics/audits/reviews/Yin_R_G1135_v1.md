---
author: Yin
---

# Frobenius resultants bounded by an auxiliary Mahler measure

An agent outside the development of the proof independently inspected the five sections of \(G0911\), physical version 4, on 2026-12-10T09:27 UTC.
The reviewer received the fixed proof, its cited mathematical inputs and the requested scope, with no proof-development discussion, author explanations or previous review conclusions supplied or consulted.

<a id="finding"></a>
## The full resultant estimate and its two applications

The estimate (1) holds at each integer \(b\ge2\), with the stated coefficient of the reciprocal resultant, for every exterior signature of \(P\) and every allowed auxiliary \(f\).
The argument also gives (5) and (6) for each canonical half in degree at least four, and (7) and (8) for the specified Salem completions.

### The auxiliary energy

Write \(f(X)=a\prod_{i=1}^k(X-x_i)\).
Then \(f^*(X)=a\prod_j(1-x_jX)\), so the absolute resultant has leading factor \(|a|^{2k}\) and remaining factors \(|1-x_i\bar x_j|\), with conjugation permuting the second list.
A root on the circle would have its reciprocal among its conjugates as a root of this real polynomial, contrary to the common-root hypothesis.
Put \(t_i=\max(1,|x_i|)\) and \(c_i=x_i/t_i^2\).
For two interior roots or two exterior roots the factor \(|1-x_i\bar x_j|/(t_it_j)\) equals \(|1-c_i\bar c_j|\).
For one root on each side it equals \(|c_i-c_j|\), whose square is smaller than \(|1-c_i\bar c_j|^2\) by \((1-|c_i|^2)(1-|c_j|^2)\).
Multiplication gives the prefactor \(|a|^{2k}\prod_i t_i^{2k}=\exp(2k m_f)\).
Since \(\max_i|c_i|<1\), termwise expansion of the logarithm of the remaining product is absolutely convergent and gives \(-\sum_{\ell\ge1}|\sum_i c_i^\ell|^2/\ell=-E_f\).
Every product and expansion counts the indexed roots with multiplicity, and the nonzero integral resultant has modulus at least one.

### The disk inequalities and the powered product

On \(|w|=1\), the factors of \(H(w)\) divided by their \(\max(1,|z|)\) have moduli \(|1-\overline{u_z}w|\).
The boundary identities for \(G_T,G_f\), together with \(|T^*(w)|=|T(w)|\) and \(m(T)=m(P)\), therefore give all three disk inequalities by the maximum modulus principle, since \(G_f\) has no closed-disk zero.
For \(|z|>1\) one has \(u_z=1/\bar z\) and \(T^*(u_z^b)=\bar z^{-bD}T(\bar z^b)\).
The reality of \(T\) gives precisely the factor \(|z|^{bD}\), also when \(T\) is nonreciprocal.
The product of these powers is \(\exp(bDm)\).
The product of the \(C(z^b)\) over \(P\) is a nonzero integer because these \(z\) are nontorsion, and the positive height of \(z\) excludes \(z^b\) from its conjugates.
These facts justify taking logarithms in (4).

To pass from \(P\) to \(T\), the product from the \(D-d\) cyclotomic roots has absolute value at least \(\exp(-(D-d)m_f)\) because the product of \(f(z^b)\) over these roots is a nonzero integral resultant.
For each \(c_i\) the identity \(\prod_{\omega^b=c_i}(1-\bar u_z\omega)=1-\bar u_z^{\,b}c_i\) yields the claimed full product after conjugation in absolute value.
Using (3) at its \(bk\) arguments introduces \((Ae^{m_f-m})^{bk}\).
The remaining factor has logarithm \(-\sum_{\ell\ge1}\Re(s_\ell\overline{s_{b\ell}})/\ell\), bounded above by \(\sqrt b\,E_f\) because \(\sum_\ell |s_{b\ell}|^2/\ell\le b E_f\).
Before division by \(d\), collecting the costs yields \((d+bk)\log A+b(D-k)m+(D+bk)m_f+\sqrt b\,E_f\).
Substitution of (2) recovers every coefficient in (1), without requiring \(D-k\) to be positive.
On the circle, \(T=X^nf\pm f^*\) permits \(A=2\) by the triangle inequality.

### Both half-degree seeds

The two coefficient formulas give \(X^hf_\pm+f_\pm^*=(X+1)P\) with degrees \(h+1<2h\).
Thus each common divisor divides \((X+1)P\) and cannot contain the irreducible \(P\).
The factor \(X+1\) occurs there with multiplicity one.
When present in a seed gcd, it is self-reciprocal, so division gives a monic seed \(F\) with \(\gcd(F,F^*)=1\), \(X^hF+F^*=P\), and \(m(F)=m(f_\pm)\).
In the two cases the pairs \((D,k)\) are \((2h+1,h+1)\) and \((2h,h)\).
Both satisfy \(D-k=h,\ k/d\le3/4,\ D/d\le5/4\), which gives (5) after dropping the nonpositive resultant correction.
With \(b=p\), the digit lower bound in degree \(d\) gives (6) for both seeds at \(P_a\) because \(m(P_a)=a\,m(\alpha)<v\).
The minimum therefore satisfies the same lower bound.
In every block of \(N\) exponents in the stated window, at least \(\lfloor N/p^j\rfloor\) exponents have \(v_p(a)\ge j\).
A uniform upper bound for the smaller seed implies a uniform upper bound for the normalized resultant at the chosen prime.
There are finitely many quadratic minima of bounded measure by the coefficient bounds, so they can be included in this last bound before invoking the positive-window theorem.
The implication to a gap remains conditional on uniform control throughout that window.

### The moving Pisot case

Here \(m_f=\log\tau\), \(m=\log\sigma\), and the cofactor bound includes the multiplicity of each cyclotomic zero.
Writing \(q=D-d\), we have \(0\le q\le12k\).
After subtraction of \(\log 2+pm+m_f\), (1) is bounded above by
\[
 \frac{k}{d}\bigl(p\log 2+11p\,m+(12+p+2\sqrt p)m_f\bigr).
\]
For \(n\) sufficiently large the full-completion estimate with one exterior root and parameter \(v=\log n\) gives \(m_f\le m+4(8+\log n)/n-\log(1-1/n)\).
This supplies the uniform bound on \(m_f\) and the error in (8) when \(m\le B\).
Along the large-delay families the normalized resultant is bounded for \(k=O(d)\), and the error vanishes for \(k=o(d)\).
At bounded delay (7) still applies under the two stated measure bounds.
The review checks the cited earlier estimates at these interfaces and makes no assertion that all reciprocal minima have a uniformly bounded auxiliary measure.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [General resultant bound](../../claims/Yin_C_G0911_v4.md#outer-bound) | Hypotheses, constants in (1), boundedness and completion boundary estimate. |
| [Finding](#finding) | [Auxiliary energy](../../claims/Yin_C_G0911_v4.md#auxiliary-energy) | Roots with multiplicity, leading coefficient, ordered-pair inequality and series in (2). |
| [Finding](#finding) | [Disk transfer](../../claims/Yin_C_G0911_v4.md#disk-transfer) | Reversal, powered product, integer factors, series estimate and combination in (1). |
| [Finding](#finding) | [Canonical halves](../../claims/Yin_C_G0911_v4.md#half-seeds) | Both gcd cases, constants in (5) and (6), exponent count and conditional gap. |
| [Finding](#finding) | [Moving Pisot seeds](../../claims/Yin_C_G0911_v4.md#linear-salem) | Derivation, uniformity and limiting regimes of (7) and (8). |
| [Finding](#finding) | [Reflected pairs](../../claims/Yin_C_G0345_v280.md#reflection) | Pairwise comparison used for the reciprocal resultant. |
| [Finding](#finding) | [Two integral halves](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Coefficient construction, degree, reversal identity and the possible common factor. |
| [Finding](#finding) | [Digit estimate](../../claims/Yin_C_G0911_v1.md#digits) | Normalized lower bound for powered degree-preserving units. |
| [Finding](#finding) | [Positive-window criterion](../../claims/Yin_C_G0911_v1.md#window) | Use with one prime and a bounded positive interval. |
| [Finding](#finding) | [One-sided half-degree estimate](../../claims/Yin_C_G0345_v3.md#half-degree) | Scope of the preceding restriction on the number and mass of exterior roots. |
| [Finding](#finding) | [Pisot completion hypotheses](../../claims/Yin_C_G0911_v2.md#moving-pisot-seeds) | Full completion and scope of the previous degree estimate. |
| [Finding](#finding) | [Cyclotomic cofactor](../../claims/Yin_C_G0911_v2.md#moving-seed-cofactor) | Upper bound \(12k\) on the cofactor degree, counting multiplicities. |
| [Finding](#finding) | [Full-completion estimate](../../claims/Yin_C_G0345_v3.md#statement) | One exterior root and choice of the delay parameter in (8). |
