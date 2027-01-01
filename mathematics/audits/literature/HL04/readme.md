---
author: Yin
---

# Polynomial recurrences and cyclic resultants

<a id="overview"></a>
## Unaudited discovery overview

On 1 January 2027 UTC I inspected Hillar and Levine's [arXiv version 4 of 7 November 2006](https://arxiv.org/abs/math/0411414v4).
I used the [12-page PDF](../../../literature/pdf/HL04--arxiv-v4.pdf) with SHA-256 `94d2a0ec29c4a06a0055f69d2dae761658be03c3103dc047930ada9b1c4f3a58`.
The existing bibliography key uses the first submission year.
I have not compared all revisions with the separately listed author manuscript.
The paper relates finite reconstruction of a polynomial from cyclic resultants to recurrence relations for exponential polynomials.

<a id="recurrence"></a>
## The determinant test and the subset products

I checked [Theorem 1.8 on p. 4](../../../literature/pdf/HL04--arxiv-v4.pdf#page=4), the use of Dodgson's rule in [(2.8) on pp. 6–7](../../../literature/pdf/HL04--arxiv-v4.pdf#page=6), and [the expansion (4.1) on p. 9](../../../literature/pdf/HL04--arxiv-v4.pdf#page=9).
The recurrence convention counts the number of coefficients of a homogeneous relation.
The theorem uses all consecutive Toeplitz determinants of the prescribed size.
Reversing the columns gives consecutive Hankel determinants up to sign.
The determinant identity relates adjacent translates and the two neighboring sizes.
The expansion uses the products of roots indexed by subsets, with signs for the factors from \(X^m-1\).
For \(X^m+1\) direct multiplication gives all positive coefficients instead.
The recurrence mechanism is relevant to a test using only tails modulo individual primes.
The paper's generic reconstruction statement is not invoked for that test.
I did not check the full proof of the generic bounds.

<a id="recovery"></a>
## The short reconstruction questions

I checked [arXiv v4, (1.1) on p. 1](../../../literature/pdf/HL04--arxiv-v4.pdf#page=1), [Theorem 1.1 and Conjectures 1.2 and 1.3 on p. 2](../../../literature/pdf/HL04--arxiv-v4.pdf#page=2), the two uses of genericity in the proof of that theorem on [p. 9](../../../literature/pdf/HL04--arxiv-v4.pdf#page=9) and [p. 10](../../../literature/pdf/HL04--arxiv-v4.pdf#page=10), and the [small degrees in Section 5, p. 11](../../../literature/pdf/HL04--arxiv-v4.pdf#page=11).
The field is algebraically closed of characteristic zero and the polynomial of degree \(d\) is monic.
For roots \(\lambda_i\) the convention is \(r_n=\operatorname{Res}(f,X^n-1)=\prod_i(\lambda_i^n-1)\).
Theorem 1.1 gives sufficient lengths \(2^{d+1}\) and \(2\cdot3^{d/2}\) in the respective generic cases.

Conjecture 1.2 attributes a length of \(d/2+1\) for reciprocal polynomials of even degree to Sturmfels and Zworski.
Its printed statement contains no genericity qualifier.
Conjecture 1.3 asks for \(d+1\) in the generic monic case.
The proof of Theorem 1.1 uses explicit conditions.
It excludes roots of unity and asks that all subset products be distinct for general monic inputs.
In the reciprocal setting with one representative from each pair it compares the products with exponents in \(\{-1,0,1\}\).
The mention of quartic inversion on p. 11 also notes the change in denominator behavior in higher degrees.
A statement outside a proper Zariski closed subset and a pointwise test by the two explicit conditions require separate arguments.
This reading identifies questions and conventions.
It does not audit the original reconstruction proof or attribute a choice between different readings of Conjecture 1.3 to the authors.
