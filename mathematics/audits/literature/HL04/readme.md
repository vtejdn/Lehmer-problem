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
