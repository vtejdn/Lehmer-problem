---
author: Yin
---

# Review of the contracted radial bound, prefix extensions and the sparse powered example

At 2026-12-10T15:47 UTC the reviewer independently examined all six sections of the registered G0917 physical version 8 and their direct source interfaces.
The reviewer previously checked physical version 6 on the angular test and the two arc variances, and did not develop the new contraction, prefix bounds or example.
The present review used the fixed text without its development discussion.
At 2026-12-10T15:48 UTC the reviewer checked the updated physical text, which explicitly requires \(p=2\) and a matching signed cyclotomic extension in the dyadic corollary.

<a id="finding"></a>
## Radial optimization, the extension costs and the dyadic specialization

The six arguments give the asserted estimates with the dyadic extension conclusion specialized to \(p=2\).
For a general prime the extension bound uses the actual \(|c|\), with universal lower estimate \(p^{1+v_p(n)}\).
In the initially inspected text the phrase “At dyadic \(n\)” in the prefix section needed this qualification.
For example take \(p=3\), \(n=2^k\) and \(P=\Phi_3(z)(z^{10}-3z^5+1)\).
The second factor has positive measure, and its two powered polynomials use only powers of \(z^5\), since both \(n\) and \(3n\) are coprime to five.
The first factor gives \(F_n\equiv1+z+z^2\) and \(F_{3n}\equiv(1-z)^2\bmod z^5\).
Thus \(r=1\) and the fixed polynomial \(Q=\Phi_3\) matches through \(pr=3\), with bounded norm and bounded positive-log integral as \(k\) increases.

At contraction \(e^{-s}\), the first difference scales by \(e^{-rs}\) and the pooled Mahler measure is \(M_s=\sum(\lambda_i-s)_+\).
The radial logarithmic maximum has increasing circle averages by subharmonicity.
Minimizing \(rs+M_s\) gives \(E_r\) at \(s=\lambda_r\), including ties and zero entries, with no change in the Taylor index.
This proves (1) with the first-coefficient constant four.
On the full powered lists the congruence divides \(c\) and the logarithmic series gives \(rc=t_{nr}-t_{pnr}\).
For a signed correction with conductors prime to \(p\), multiplication by its numerator preserves \(c,r,E_r\) and clearing its denominator adds zero to the logarithmic maximum integral.
Powering fixes the entire signed correction.
The positive part of the folded logarithm has integral at most \(p\) times the original one, giving precisely \(4(p+1)\) in (2).
For the dyadic example \(E_r\le2nrb\) and \(2^{1+v_2(n)}=2n\).
Jensen's bound on twice the positive logarithm and the two unit endpoints then prove the stated single power norm bound.
For the inverse estimate the choice of the largest dyadic index gives \(2n>k\), and Jensen gives \(\int\log^+|F_n|\le W+(\log2)/2\).

The identity \(Q_{[p]}(z^p)=\prod_{\zeta^p=1}Q(\zeta z)\) uses only coefficients through \(pr\) to recover the powered coefficients through \(r\), also for constant-one rational functions as formal series.
Thus the common prefix forces the given first discrepancy, including its sign.
For a polynomial the pooled measure is \((p+1)m(Q)\), and the sharper exponent is the pooled sum of the largest \(r\) logarithmic radii.
For a signed cyclotomic extension a common cyclotomic denominator gives constant-one polynomials of equal degree, since powering preserves the numerator-minus-denominator degree.
Their radii all give zero and the denominator has zero boundary mean, proving the stronger \(|c|-1\) bound.
At \(p=2\) and dyadic \(n\) it follows that the integral grows at least linearly in \(n\), also for the logarithm of the quadratic norm when the signed cyclotomic extension is a polynomial and \(n\) is sufficiently large.
For \(p=2\), the product \(F_n(z)F_n(-z)\) bounds its coefficient at \(2r\) by the squared length of the initial coefficient vector, by Cauchy–Schwarz against its reversal.
This gives \(D+\sqrt D\ge|c|\) with zero padding as asserted.

At \(v=v_p(r)\) the change in the Ramanujan sum is \(+p^{v+1}c_M(r)\) at conductor \(p^{v+1}M\), and \(-p^{v+1}c_M(r)\) at \(p^{v+2}M\), with \(p\nmid M\).
All other levels cancel in the signed power trace difference \(-rc\).
Dividing by the degrees at the two levels gives the factors \(p/(p-1)\) and \(1/(p-1)\), yielding (4) even when the contributions have opposite signs.
Integer binomial exponents can match one integral Taylor coefficient at a time, so the existence statement covers every finite prescribed prefix.

In the contracted reflected test a root of logarithmic radius \(l\) is projected from \(e^{-|l-s|}\xi\) to \(e^{-s}\xi\).
The Lipschitz bound gives error at most \(|l|\), and summing the original absolute logarithmic radii gives \(2(p+1)n\mu\) by the unit endpoints.
The analytic test and its coefficients contribute a common factor \(e^{M_s}\), and the projected \(j\)-th coefficient has the extra attenuation \(e^{-js}\le1\).
Cauchy–Schwarz and \(rs+M_s=E_r\) give the stated \(rA\) bound.
At \(x=1/(2r)\), both Fourier signs and the two-length variance comparison give the factor \(\sqrt2/\pi\).
For \(p=2\), \(E_r\) bounded and \(\mu\to0\), the term \(6n\mu\) is \(o(n)\), so \(A\gg n\) even when \(n\mu\to\infty\).

For the example, \(h=3^t\equiv3\bmod 2n\) can be taken arbitrarily large along the indicated progression of \(t\).
Modulo three the polynomial is \((z-1)^{2h}\), and \(P_h(1)=-6\) gives Eisenstein after translation.
The logarithmic derivative of \(f(e^b)\) is \(\tanh b-h\coth(hb/2)<0\).
Equality in the two modulus bounds forces \(z^h\) and \(z^2\) both positive real, thus \(z=R\) as \(h\) is odd.
The unique largest root and transitivity give full power degree.
The equation \(\cosh(hb)=1+3\cosh b\) and the bound \(b<3/h\) for large \(h\) give \(hb\to\operatorname{arcosh}4\).
For \(m=n,2n\) the positive degree representatives \(2,3,4,6\) have minimum ratio of exponent to representative \((h+1)/4\), attained only at exponent \(h+1\).
At the first possible multiple \(m(h+1)/4\), only \(m/4\) copies of that term contribute in the logarithm, yielding the trace \((h+1)3^{m/4}\).
This proves the claimed two coefficients and \(r=(h+1)/4>d/8\).
Fixed nonzero angular Fourier means tend to zero by the initial coefficient gap and uniform absolute logarithmic radii \(O(1/h)\).
A positive proportion of arguments therefore have cosine at least \(1/2\), where the real part of the root equation gives absolute logarithmic radius at least \(\operatorname{arcosh}(5/2)/h\).
Consequently the measure stays bounded below and the largest \(r\) of the \(2d\) nonnegative radial entries contain at least a fixed fraction of their sum \(3n m(P_h)\).
The examples concern positive measures bounded away from zero.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Contracted coefficient bound](../../claims/Yin_C_G0917_v8.md#radial) | Radial integral, scaling, ties and optimization. |
| [Finding](#finding) | [One power and a signed correction](../../claims/Yin_C_G0917_v8.md#orbit) | Root multiplicities, exact trace sign, divisibility, fixed conductors, folding and dyadic norm examples. |
| [Finding](#finding) | [Prefix extensions](../../claims/Yin_C_G0917_v8.md#prefix) | Matching length, analytic and signed bounds, \(p=2\) dyadic specialization and counterexample for other primes, finite convolution estimate. |
| [Finding](#finding) | [Two conductor levels](../../claims/Yin_C_G0917_v8.md#layers) | Ramanujan differences, degree weights, signs and existence of a signed extension. |
| [Finding](#finding) | [Contracted angular test](../../claims/Yin_C_G0917_v8.md#angles) | Projection cost, same-band traces, arc variance normalization and variance hypotheses. |
| [Finding](#finding) | [Explicit full-degree family](../../claims/Yin_C_G0917_v8.md#example) | Eisenstein, unique house, all powers, sparse logarithm, angular distribution, positive measure floor and radial sum. |
| [Finding](#finding) | [Original first unequal coefficient](../../claims/Yin_C_G0917_v5.md#coefficient) | Application to the contracted equal-degree pair in the disk. |
| [Finding](#finding) | [Power congruence](../../claims/Yin_C_G0911_v1.md#digits) | Integral divisibility of the first unequal coefficient of the full powered lists. |
| [Finding](#finding) | [Folding signed power lists](../../claims/Yin_C_G0917_v7.md#transfer) | Normalization of the angular fold and the positive-part integral inequality. |
| [Finding](#finding) | [Reflected polynomial test](../../claims/Yin_C_G0917_v6.md#angular-band) | Lipschitz and Parseval bounds used before specializing the contracted polynomials to powered units. |
| [Finding](#finding) | [Two arc variances](../../claims/Yin_C_G0917_v6.md#pair-variance) | Same-band Fourier lower bound at \(x=1/(2r)\) and transfer between the two tested lengths. |
