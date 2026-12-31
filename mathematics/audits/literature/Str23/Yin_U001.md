---
author: Yin
---

<a id="units"></a>
# Integral exponent lists for rational modular units and their cusp expansions

On 31 December 2026 UTC I extended [the coordinate check](readme.md#marked) for Sheng Yin.
I used [Streng's published article](../../../literature/pdf/Str23.pdf#page=1) in Annales Henri Lebesgue 6 (2023), pp. 95–116, DOI [10.5802/ahl.160](https://doi.org/10.5802/ahl.160).
The printed page number is the PDF position plus 94.
I checked the following statements against the text and rendered formulas.
The application here is at a prime \(p\ge5\).
The coordinates are Streng's \(\Gamma^1(p)\), with upper right entry zero and both diagonal entries one modulo \(p\), and the point is \(\tau/p\).
In particular, the convention with the point \(1/p\) in [Remark 2.14, p. 104](../../../literature/pdf/Str23.pdf#page=10) requires a simultaneous change of cusp.

Use \(n=(p-1)/2,\ q=\exp(2\pi i\tau),\ B_2(x)=x^2-x+1/6\).
Denote the source's \(H_s\) by \(S_s\) in this record to distinguish it from a ratio of Weierstrass derivatives.
For \(1\le s\le n\), [formula (1.4) and Theorem 1.2 on p. 97](../../../literature/pdf/Str23.pdf#page=3) give
\[
 S_s(\tau)=i q^{B_2(s/p)/2}(1-q^{s/p})
                \prod_{j\ge1}(1-q^{j+s/p})(1-q^{j-s/p}) .
\]
Here \(q^\alpha=\exp(2\pi i\alpha\tau)\).
By [the moduli and unit description on pp. 96–97](../../../literature/pdf/Str23.pdf#page=2) and [Theorem 4.8 on p. 112](../../../literature/pdf/Str23.pdf#page=18), every unit of \(\mathcal O(Y^1(p))\) over \(\mathbb Q\) is uniquely
\[
              C\prod_{s=1}^n S_s^{x_s},
 \qquad C\in\mathbb Q^\times,\quad x_s\in\mathbb Z,\quad
      \sum_s x_s\in12\mathbb Z,\qquad
      \sum_s s^2x_s\in p\mathbb Z .
\]
These units are rational functions defined over \(\mathbb Q\) on the compactification with divisor supported on the cusps.
In the given analytic convention one may use rational expansions in \(q^{1/p}\) at infinity.
In particular, multiplicative independence modulo constants is linear independence over \(\mathbb Q\) of the integer exponent lists.

<a id="expansion"></a>
## Moving the expansion to a different first row

On [pp. 102–103, Section 2.2.2 and Lemma 2.13](../../../literature/pdf/Str23.pdf#page=9) the Siegel function \(h_b\) is indexed by a nonintegral rational row \(b\in\mathbb Q^2\setminus\mathbb Z^2\).
Use the domain in the definition on p. 102.
For the rows here the first coordinate always remains nonintegral modulo one.
By [equation (2.7), p. 104](../../../literature/pdf/Str23.pdf#page=10), \(S_s=h_{(s/p,0)}\).
Parts (2), (3), (5), (6) and (7) of the lemma allow changing a row by sign and integral translation at the cost of a root of unity, and give
\[
          h_b(M\tau)=\epsilon(M)h_{bM}(\tau),\qquad
                 \epsilon(M)^{12}=1\quad(M\in\mathrm{SL}_2(\mathbb Z)).
\]
I use the transformation only up to roots of unity.
The proof of part (7) on p. 104 gives the twelfth power condition from the weight of the discriminant and uses numerical evaluation for one particular value.
No particular choice of the phase is needed here.

Take a representative matrix with first row \((a,0)\bmod p\) and \(a\ne0\bmod p\).
The transformed row of \(S_s\) is equivalent up to sign and integral translation to \((d(as)/p,0)\), where \(d\) is the smallest absolute value of a representative.
Using (1.4) with \(t=\exp(2\pi i\tau/p)\), the transformed unit has the expansion
\[
 C\,\xi\,t^{A_a(x)}
         \prod_{\substack{l\ge1\\p\nmid l}}(1-t^l)^{x_{d(l/a)}},
 \qquad
 A_a(x)=\frac p2\sum_{s=1}^n x_s B_2\left(\frac{d(as)}p\right).
\]
Here \(l/a\) is a residue, and \(\xi\) is a root of unity independent of \(t\).
Each positive power index \(l\) not divisible by \(p\) occurs for just one label because the two progression classes are \(\pm as\).
By the displayed congruences \(A_a(x)\) is integral.
Indeed it is
\(\sum_s x_s(d(as)^2-pd(as))/(2p)+p\sum_s x_s/12\).
Each numerator in the first sum is even and their weighted sum is divisible by \(p\).
Absolute local convergence of the Euler products follows by the geometric series on \(|t|<1\).

<a id="scope"></a>
## Scope of verification

I accept the published unit theorem and transformation properties at statement and applicability depth.
I also inspected the proof passages concerning integral powers and the leading constant in [Section 4, pp. 109–113](../../../literature/pdf/Str23.pdf#page=15).
For odd \(p\) the distinct first terms in the reduced series, (4.1)–(4.2), give independence and identify each successive exponent.
The finite index assertion in Corollary 4.2 first supplies rational powers.
Reduced rational expansions with bounded denominators and with an integral positive power have integral coefficients, by applying the power-series primitivity argument of Lemma 4.4 and Corollary 4.5.
For the lowest remaining label \(s\) the coefficient at \(q^{s/p}\) is \(-x_s\).
There is no index \(2s=p\).
This explains the integral exponents in Proposition 4.7 in the range used here.
I have not re-audited the finite index and bounded denominator inputs to that proof or the full generation argument.

In the proof of Theorem 4.8 on p. 112, the sentence about the leading term following translation by \(N\) prints a factor \(-i\).
The definition (1.4) on p. 97, the constant in (2.4) on p. 103 at second coordinate zero and the proof of Proposition 3.6 on p. 109 all give \(i\).
The argument at that point uses the exponent of \(q\), which is the same in both expressions.
Also \(\sum_s x_s\) is a multiple of twelve, so either sign gives the same factor in the product.
The displayed order and the root-of-unity qualification used here are unaffected.
No assertion here extends the generation result to arbitrary complex modular units or to a different rational model without transporting the parameter.
