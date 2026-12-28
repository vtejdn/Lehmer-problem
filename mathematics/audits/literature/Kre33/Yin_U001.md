---
author: Yin
---

# Counting distinct exterior roots by a power sum matrix

<a id="powers"></a>
## Theorem 1 in the English translation

Let a degree \(n\) polynomial with nonzero constant term have its roots paired with equal multiplicity by \(z\mapsto1/\bar z\).
Set \(s_j=\sum_\alpha\alpha^j\) for integral \(j\), counting the roots with multiplicity.
Then the negative index of the Hermitian matrix \((s_{i-j})_{0\le i,j<n}\) is the number of distinct exterior roots.
Repeated roots contribute their multiplicity to the entries, but just one pair of opposite signs per distinct inverse conjugate pair off the circle.

I accept [Theorem 1, p. 2](../../../literature/pdf/Kre33--translation-v2.pdf#page=2) in [the recorded translation](readme.md#edition).
The symmetry condition used there can be imposed by multiplying the polynomial by a nonzero constant, which leaves all the \(s_j\) unchanged.
Indeed the polynomial obtained by conjugating and reversing the coefficients has the same roots and differs by a scalar of absolute value one, and a phase adjustment absorbs this scalar.
For a real monic polynomial with constant term \(-1\) and this symmetry, multiplication by \(i\) suffices.

I checked the statement and the [evaluation argument on p. 3](../../../literature/pdf/Kre33--translation-v2.pdf#page=3).
At each distinct root on the circle the contribution is a positive multiple of a squared absolute value.
The two evaluations at an inverse conjugate pair off the circle have a positive common weight on the two mixed products.
This gives one positive and one negative direction.
Evaluation at the distinct roots is onto by interpolation since their number is at most \(n\).
The matrix convention in the form can exchange \(i,j\), which conjugates the matrix and leaves its inertia unchanged.
The check uses no later result in the paper.
