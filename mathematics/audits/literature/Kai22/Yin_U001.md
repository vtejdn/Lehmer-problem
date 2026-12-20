---
author: Yin
---

# Prime elements in a convex region at fixed modulus

<a id="kai22-u001"></a>
## Statement used from Kai22

On 2026-12-20 UTC I inspected the [retained author preprint](readme.md#edition) for Sheng Yin.
I accept the classical fixed-field, fixed-modulus formula [Theorem 1.2.1, p. 2](../../../literature/pdf/Kai22.pdf#page=2) at statement and applicability depth for the boxes below.
I compared the numerical specialization of [Theorem 3.1.1, p. 10](../../../literature/pdf/Kai22.pdf#page=10), (3.1)–(3.2), with that formula, subject to the [limitations of the derivation](#limitations).
This uses the original statement, the [prime and congruence conventions on pp. 6–7](../../../literature/pdf/Kai22.pdf#page=7), the [exceptional character on p. 9](../../../literature/pdf/Kai22.pdf#page=9) and [Appendix A.4–A.5, p. 21](../../../literature/pdf/Kai22.pdf#page=21).
I also read the account of the ordinary fixed-modulus estimate and the proof outline in Sections 1.2–1.4.
I did not audit the proof in Sections 2–5 or its analytic inputs.

<a id="elements"></a>
### Prime elements and the ambient region

For a number field \(K\) of degree \(d=r_1+2r_2\), identify \(K\otimes_{\mathbb Q}\mathbb R\) with \(\mathbb R^{r_1}\times\mathbb C^{r_2}\) using the real embeddings and one of each complex pair.
The region of size \(X\) uses the ordinary modulus less than \(X\) in each of these coordinates.
Additive volume is Lebesgue measure using two real axes for a complex coordinate.
The absolute norm of an element is the product of the absolute real coordinates and the squared complex moduli.

For a nonzero fractional ideal \(\mathfrak a\), Kai calls \(z\in\mathfrak a\) a prime element of that ideal when \(z\mathfrak a^{-1}\) is a nonzero prime ideal of the maximal order \(\mathcal O_K\).
Here \(\mathfrak a=\mathcal O_K\) throughout.
An element whose principal ideal is prime need not have rational prime norm.
An estimate counting prime elements counts associates lying in the region separately.

<a id="estimate"></a>
### The fixed-modulus estimate

Fix a nonzero integral ideal \(\mathfrak q\) and an invertible class \(a\in(\mathcal O_K/\mathfrak q)^\times\).
For an open convex \(C\) in the region of size \(X\), [Theorem 1.2.1, p. 2](../../../literature/pdf/Kai22.pdf#page=2) gives
\[
  \sum_{\substack{\pi\in C,\ (\pi)\ {\rm prime}\\
                   \pi\equiv a\bmod\mathfrak q}}
        \log|N_{K/\mathbb Q}\pi|
   =\frac{w_K\,\operatorname{vol}(C)}
    {|(\mathcal O_K/\mathfrak q)^\times|\,2^{r_1}\pi^{r_2}h_K R_K}
    +o_{K,\mathfrak q}(X^d).
\]
Here \(w_K\) counts roots of unity, \(h_K\) is the class number and \(R_K\) the regulator.
The fixed modulus eventually meets (1.2), for example with exponent two.

For the application we take open boxes with all coordinate moduli bounded below by \(cX\) for a fixed \(c>0\).
The estimate on these boxes also follows directly from Kai's Theorem 3.1.1, taking \(N=X^d\), the unit ideal for \(\mathfrak a\) and the given fixed \(\mathfrak q\), which satisfies (3.1) eventually.
The summation letter for elements uses the prime-element convention of p. 7.
If the exceptional term occurs, its character has modulus one and its fixed real exponent \(\beta\) is strictly below one.
The integrand of that term has modulus at most \(((cX)^d)^{\beta-1}\), which tends to zero.
Thus the secondary integral is \(o(X^d)\), and the displayed error in (3.2) is also \(o(X^d)\), uniformly for the indicated regions.
The main term is positive and of order \(X^d\) when the volumes are bounded below by a fixed positive multiple of \(X^d\).
No estimate uniform in varying fields, or for general convex sets at unequal ambient scales, is used.
The use of the theorem over the maximal order requires a separate congruence argument to place a chosen element in any smaller order.

<a id="limitations"></a>
## Limits of the supporting argument

On 2026-12-20 UTC I compared the objections in [R2055](../../reviews/Yin_R_G2055_v1.md#finding) with the original v3 text.
The following issues are local to the stated assertions.

* The [definition on p. 8](../../../literature/pdf/Kai22.pdf#page=8) includes continuous norm twists.
  [Theorem 2.3.2 on p. 9](../../../literature/pdf/Kai22.pdf#page=9) does not give the right main term for every character under that definition.
  The inverse idèle norm to the imaginary power \(i\) gives the values \((\mathrm N\mathfrak p)^i\) on prime ideals.
  It is neither trivial nor a real exceptional character.
  Partial summation from the trivial-character estimate yields \(X^{1+i}/(1+i)+o(X)\), of magnitude comparable to \(X\).
  This contradicts the claimed vanishing after division by \(X\).
  Characters in [formula (4.1), p. 13](../../../literature/pdf/Kai22.pdf#page=13) factor through the quotient by positive real scalars, which excludes this example.
* In [Section 3.3.2, p. 12](../../../literature/pdf/Kai22.pdf#page=12), the factor \(\mathfrak a_\lambda\) in \((\pi)=\mathfrak p\mathfrak a_\lambda\) can contribute valuations away from the modulus and \(\mathfrak p\).
  That particular issue disappears for the unit ideal.
  However [formula (C.7), p. 27](../../../literature/pdf/Kai22.pdf#page=27) records valuations away from the modulus for a residue-class lift.
  Already in the unit ideal the representatives \(-1\) and \(m-1\) agree modulo \(m\mathcal O_K\) for \(m\ge3\), while \(m-1\) has a prime divisor away from \(m\).
  Those valuations cannot be recovered from the residue class.

The numerical comparison with (3.2) is not a verification of its derivation.
Neither objection gives a counterexample to the fixed-modulus estimate (1.3).
The [application to a single prime resultant](../../../claims/Yin_C_G0147_v236.md#prime) requires only many prime ideals in one narrow ray class once units are allowed in representing their generators.
