---
author: Yin
---

# Coefficient rounding and divisors with finite support

<a id="bf26-u001"></a>
## The finite step and its limit

On 29 December 2026 UTC I checked the following points in [Bannon and Feldman, v1](readme.md#edition).
[Lemma 6, p. 4](../../../literature/pdf/BF26--arxiv-v1.pdf#page=4), concerns multiplication of a germ of constant term one by a modified elementary factor of order \(n\) at a nonzero point \(a\).
It changes the coefficient of degree \(n+1\) by \((c-1)/((n+1)a^{n+1})\) and keeps all earlier coefficients fixed.
The calculation follows by expanding the exponential in the definition and cancelling the first \(n\) terms against the logarithm of \(1-z/a\).
[Claim 8, p. 5](../../../literature/pdf/BF26--arxiv-v1.pdf#page=5), uses nearest Gaussian integer rounding with this slope.
I checked the finite induction and the size of the allowed correction for the comparison with a finite prefix.

The paragraph for finite support in the [proof of Theorem 2, p. 4](../../../literature/pdf/BF26--arxiv-v1.pdf#page=4), claims that finitely many stages of this construction suffice to make every coefficient a Gaussian integer.
The finite induction only controls coefficients through the last stage.
In fact the proposed termination cannot work in general.
Take a single zero at the point \(2/3\).
A finite product of these entire factors is entire and has constant term one.
If its coefficients were Gaussian integers, Cauchy's bound on the circle of radius two would make them eventually zero.
Clearing powers of three at \(2/3\) and reducing modulo two would leave just the nonzero constant term modulo two.

This is a defect of the stated termination argument.
The finite support case itself has a short construction.
Take a polynomial \(H\) of constant term one realizing the given nonzero points with their multiplicities.
In \(H(z)\exp(\sum_{j\ge1}e_jz^j)\) the coefficient at index \(j\) is \(e_j\) plus the value from earlier choices.
Round to a nearest Gaussian integer, taking \(|e_j|\le1\).
The exponential then converges and never vanishes in the open unit disk.
Use real rounding for conjugation-invariant data and restore any power of \(z\) at zero afterwards.
The argument uses infinitely many coefficient corrections even for finite support.
I did not review the full infinite-divisor proof or the formalization.
No realization theorem from this paper is needed for the finite polynomial construction.
