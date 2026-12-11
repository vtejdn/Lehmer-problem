---
author: Yin
---

# Independent review of sparse equations for several reciprocal Frobenius quotients

<a id="finding"></a>
## Prime selection, coordinate lines and repeated differences

At 2026-12-11 09:41 UTC an agent for Yin independently reviewed the four sections of the proposed G0147 v171.
The reviewer received the fixed candidate and review scope without proof-development discussion, author explanations or an earlier finding on this argument, and took no part in its development.
The estimates for selected primes and arbitrary primes, including the latter estimate for the signed product, follow with absolute constants.

Writing \(h=m/d>0\), every root of \(P(z^p)\) has height \(h/p\), distinguishing its root set from the roots of \(P\) and from those belonging to each other prime.
All \(pd\) roots are simple and nonzero.
Only one summand has a pole at each of them, and its residue cannot vanish for any allowed \(c_i\).
There is no pole at infinity, even if \(\sum_i c_i=0\).
Hence the degree is the sum \(D=d\sum_i p_i\) of the finite pole orders and the count \(N\) of distinct nonzero finite zeros and poles is at most \(2D\).
In particular the sum is nonconstant for every choice of the coefficients.
The compressed denominator or highest coefficient from G0147 v158 supplies one nonzero complex Laurent polynomial \(L\) vanishing at all these points, with the stated bounds on its number of terms and span.
Each \(P(z^p)\) divides it by simplicity of all its roots.

The direct sum of the residue classes of Laurent exponents modulo \(p\) works over \(\mathbb C[z^p,z^{-p}]\), including negative exponents.
Decomposing the Laurent polynomial quotient by \(P(z^p)\) proves divisibility by \(P\) on each separate occupied class after removing its residue and dividing exponents by \(p\).
Each resulting polynomial has span at most \(T/p\) and vanishes on the entire conjugate orbit.
In equation (2) of G0345 v186 a single such complex polynomial has squared-modulus Fourier coefficient sum, normalized by the mean, at most \(s_a\) by Cauchy–Schwarz on its coefficients.
Its width bound thus gives \(s_a\ge c\sqrt{dp/(Tm)}\).
For a binomial, dividing out one monomial would make a positive power common to all conjugates of \(\alpha\).
Its value is fixed by the Galois group of the normal closure and is an algebraic unit, hence equals \(1\) or \(-1\), which contradicts nontorsion.
A monomial also cannot vanish there, so every occupied class has at least the claimed \(b\) elements.

The choices \(K=\lceil3^r+1/m\rceil\) and \(H>4drK^2(2K+1)\) depend only on the original polynomial and \(r\).
There are arbitrarily late dyadic intervals with more than \(r+(2H+1)^r\) primes.
Indeed a bounded count on a tail would give a convergent geometric majorant for the sum of prime reciprocals there, whereas the finite Euler product over the primes at most \(y\) dominates \(\sum_{n\le y}1/n\) and its logarithm is at most \(\sum_{p\le y}1/p+O(1)\).
At a greedy choice with nonzero coefficient on the new prime each bounded integer vector rules out at most one candidate.
Vectors with zero new coefficient are covered by the previous choice.
Excluding the already chosen primes too leaves the required \(r\)-tuple, simultaneously for both types of equation and all the nonzero coefficients.

For a support component with at most \(s\le k\le K\) vertices, the assigned paths each use at most \(s-1\) edges.
The prime-weighted sum of the coordinates of a lifted path is its actual exponent displacement.
For each edge and each of its possible labels, the two endpoint paths and the edge give a vector with weighted sum zero and sup norm at most \((2s-1)T/X<H\).
The defining relation bound forces this vector to be zero.
Thus the lifts of the endpoints differ by the required signed vector in the labeled coordinate, regardless of path choice, and comparison of weighted sums proves injectivity inside the component.
The entire occupied class of any point for any selected prime belongs to the same component by the edge definition.
It lies on one coordinate line there, and conversely a difference along that line is divisible by the corresponding prime.
These assertions require no comparison of lifts from different components.
Under projection dropping one coordinate, each nonempty fiber contains at least \(b\) elements.
For a point on a remaining occupied line, choose a lift and follow the coordinate line in that direction through it.
Projection is injective on that line and therefore gives at least \(b\) points on the projected line.
Induction gives at least \(b^r\) points in one component, also for a nonintegral lower bound \(b\).

It follows that \(k\ge3^r\) and \(k^{2/r}\ge c^2 dX/(Tm)\).
With \(T\le4drXk^j\) this gives \(mrk^{j+2/r}\ge c^2/4\), independent of \(r\).
If \(k>K\) then both \(k>3^r\) and \(mk>1\), giving the same assertion with an absolute constant at most one.
The budget therefore restricts only the intermediate construction.
Solving for \(k\) at fixed \(r\) yields the stated exponents, including \(1/2\) and \(1/3\) for \(r=2\).

For arbitrary distinct primes the sum of \(s_a(s_a-1)\) over occupied classes of a single prime is at least \(sb/2\).
Counting ordered pairs of distinct points permits comparison with \(s(s-1)\).
For each pair, the product of the distinct primes that counted it divides a nonzero integer of magnitude at most \(T\), so the pair is counted at most \((\log T)/\log X\) times.
Putting \(C_X=1+\log(4drk^j)/\log X\), we have \(rb/2\le k C_X\) and \(b\ge c/(2\sqrt{r k^j m})\).
Squaring gives \(m k^{j+2} C_X^2\gg r\), without any restriction on additive relations among the primes.

For the product, inversion changes every exponent sign and preserves the term count by interchanging the two presentation polynomials or substituting \(y^{-1}\) for \(y\) in a Laurent equation.
In one orientation at least \(r/2\) of the prime root sets are poles.
They remain simple because every other factor is a unit there.
Each oriented factor has rational degree \(dp_i\), and subadditivity of pole degree bounds the product degree by \(d\sum_i p_i\).
Using this same global span bound and \(r/2\) in place of \(r\) in the lower pair count only changes the absolute constant.
At a root of \(P\) the original product has order \(-\sum_i\epsilon_i p_i\), so cancellation at all those roots in the zero-sum case leaves the selected prime root sets available.
Finally both sides of the commutation identity equal \(P(z^{pq})/P(z)^{pq}\), involving the substituted arguments indicated in the candidate.
The review used the previously established width and annihilator results at the scopes below, without a new audit of their foundational proofs or formal verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Term bounds at several primes](../../claims/Yin_C_G0147_v171.md#bounds) | Both types of equation, choices independent of the complex coefficients, fixed-\(r\) exponents, quantitative \(r\)-dependence and estimates for arbitrary primes. |
| [Finding](#finding) | [Poles and congruence fibers](../../claims/Yin_C_G0147_v171.md#fibers) | Height separation, simple poles with arbitrary nonzero weights, global degree, Laurent divisibility on each class, its relative span and exclusion of fibers with fewer than three points. |
| [Finding](#finding) | [Coordinate lifting](../../claims/Yin_C_G0147_v171.md#product) | Dyadic choices, forbidden integer vectors, bounded path comparisons for every label, full coordinate fibers, projection induction, absolute constants and removal of the finite budget. |
| [Finding](#finding) | [Collision count and signed products](../../claims/Yin_C_G0147_v171.md#collisions) | Ordered pairs, multiplicity of prime divisibility, logarithmic loss, orientation of the product, original-root cancellation and identity at substituted arguments. |
| [Finding](#finding) | [Rational presentation compression](../../claims/Yin_C_G0147_v158.md#linear) | One compressed denominator divisible by the reduced denominator, with at most \(k\) terms and span at most \((k-1)D\). |
| [Finding](#finding) | [Highest coefficient in an implicit equation](../../claims/Yin_C_G0147_v158.md#implicit) | Common annihilator of all nonzero finite poles with at most \(k\) terms and span at most \(\binom{k-1}{2}N\). |
| [Finding](#finding) | [Complex orbit width](../../claims/Yin_C_G0345_v186.md#statement) | Equation (2) applied separately to the shifted polynomial of each occupied fiber at the full unit orbit, with normalized Fourier coefficient sum at most its term count. |
| [Finding](#finding) | [Single-prime comparison](../../claims/Yin_C_G0147_v167.md#bounds) | Bounds for one arithmetic differential using the multiplicity of its conjugate poles, and scope of the comparison with several simple pole sets. |
