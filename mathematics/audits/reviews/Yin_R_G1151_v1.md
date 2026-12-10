---
author: Yin
---

# Heights of sparse complete multiples at torsion samples

An agent outside proof development independently reviewed the three sections of \(G0918\), physical version 2, on 2026-12-10T10:55 UTC.
The inputs were the fixed proof, its cited interfaces and the requested review scope.
The reviewer received no proof-development discussion or additional author explanation and consulted no earlier finding on this version.

<a id="finding"></a>
## Values off the cyclotomic roots and the three cases at order five

Estimates (1) and (2) hold with an exceptional set consisting of the distinct roots of the complete cyclotomic factor.
For the subplastic Salem family, the three residue-class cases exhaust all primes and give the stated heights at orders \(1\) and \(5\).

### What the torsion-coset theorem supplies

Scalar and Laurent monomial normalization preserve the number of nonzero terms and all nonzero root multiplicities.
Under the complete-factor hypothesis this gives the monic integer polynomial \(T=CF^e\), hence \(m(T)=e\mu>0\).
For a rational polynomial with at most \(s\) terms the cited cosets theorem gives an exact union of at most \(T_s\) binomial root sets for its torsion zero set.
Every consistent system defining a retained coset forces its block sums to vanish, so every point of that coset is a zero.
Each nonempty intersection of such cosets is a translate of the group of roots of unity of order given by the gcd of the defining exponents.
Applying this to the simultaneous vanishing of the first \(r\) Euler derivatives, starting with \(T\) itself, gives at most \(T_s^r\) cosets for the roots of multiplicity at least \(r\).
The Vandermonde matrix on the distinct exponents implies that each nonzero root has multiplicity at most \(s-1\).

For each layer, inclusion–exclusion gives its indicator on geometric roots as a signed sum of at most \(2^{T_s^r}-1\) binomial-root indicators.
The corresponding signed product of monic binomials has exactly the same root divisor as the squarefree layer polynomial and leading scalar one.
Their equality is therefore a rational-function identity, including at the level of multiplicities after all layers are multiplied.
One may take \(N_s=\sum_{r=1}^{s-1}(2^{T_s^r}-1)\) when \(s\ge2\).
Every nonempty intersection is contained in its layer and hence in \(E\), so each evaluated binomial is nonzero at \(\xi\notin E\), including denominators.
It is an algebraic integer with modulus at most two at every complex embedding, which bounds its absolute height by \(\log2\).
The height of an inverse equals the original height, so \(h(C(\xi))\le N_s\log2\).
The indexed coefficient inequality summed over the support gives \(\|T\|_1\le2^{s-1}\exp(e\mu)\).
The same archimedean and integral-place argument gives \(h(T(\xi))\le e\mu+(s-1)\log2\).
Subadditivity for quotients and \(h(F(\xi)^e)=e h(F(\xi))\) now prove (1).

### Powering and the range of the uniform bounds

Factoring \(Z^a-\zeta\) at each root of \(F\) gives \(F_{[a]}(\zeta)=(-1)^{(a-1)\deg F}\prod_{\xi^a=\zeta}F(\xi)\).
All values are nonzero because irreducibility and positive measure exclude a torsion root of \(F\).
After removing the exceptional factors, at most \(ap+a\) factors in the quotient remain, all of height at most \(K\).
Signs have height zero, and \(|h(xy)-h(x)|\le h(y)\) therefore gives (2) even when several exceptional roots have the same power.
Outside \(E^a\cup E^{ap}\) the exceptional quotient is one.
This union is Galois invariant and has at most \(2\deg C\) distinct elements, precisely the sum of the totients of its distinct orders.
The positive quadratic main term of the coprime totient sum supplies more than \(3d+2\deg C\) total weight up to a sufficiently large constant times \(\sqrt{d+\deg C+1}\).
Removing the exceptional orders leaves more than \(3d\) weight.
Even without a degree estimate for \(C\), only finitely many orders are removed for each polynomial.

At \(a=1\) the upper bound is uniform for fixed \(s,p\) and bounded \(\mu\).
For \(a\mu<v\), the bounded-support gap applies to the normalized integral \(T\), giving \(e\mu\ge\eta_s>0\), and the same Vandermonde bound gives \(e\le s-1\).
Thus both \(a<v(s-1)/\eta_s\) and \(\mu<v\) hold uniformly.
When a reciprocal unit preserves degree under powers, these are bounds for the sampled quotient of its actual minimum in the prescribed-interval criterion.
For Salem–Boyd completions the application requires a sparse complete multiple whose only noncyclotomic factor is the chosen minimum up to multiplicity.
The cited three interlacing classes provide this property with a term bound depending on the upper bound for the Salem number and with their stated endpoint hypotheses.
Its availability for unrestricted type IV witnesses remains open.

If the prime acts as identity or inversion on each exceptional order, its action permutes \(E\) and bijects the two exceptional fibers via \(\xi\mapsto\xi^p\).
Reciprocity gives \(F(\xi^{-1})=\xi^{-d}F(\xi)\), so the exceptional quotient is a root of unity even when the sign of the action depends on the order.
For the cited sequence with \((X^2-1)F=T\), the bound \(\|T\|_1\le8\) and the denominator height at most \(\log2\) give \(K=\log16\) off \(\{1,-1\}\).
Every odd prime fixes those two points, and the positive infimum of the base measures bounds exponents in a bounded measure window.

### The plastic family at its two exceptional orders

The cited construction gives \(E=\mu_5\), a reciprocal Salem minimum of full power degree, and \(\|(X^5-1)F_d\|_1\le6\).
Thus \(K=\log12\) is available off \(E\).
For \(a=1\) all orders other than \(1,5\) satisfy the claimed bound, and for \(p\equiv\pm1\bmod5\) the preceding permutation argument covers every order.
For \(p\ne5\) the sole exceptional preimage of \(1\) is \(1\), and its value cancels there.
At a primitive fifth root, \(\xi^2f(\xi)=1-\xi^2-\xi^{-2}\) takes the two values \((3\pm\sqrt5)/2\), whose trace is three and norm is one.
For \(p\equiv\pm2\bmod5\), powering interchanges the two pairs of primitive roots distinguished by these values.
Consequently the exceptional quotient is \(x/y\) up to inversion, with \(x=1+Nu,\ y=1+Nu'\), \(N=d/5\).
The ideal \(I=(x,y)\) contains \(u'x-uy=u'-u\), of field norm \(-5\).
Hence \(1\le\mathrm N(I)\le5\).
In the projective height, the sum of the two archimedean logarithmic maxima is \(2\log N+O(1)\), the finite contribution is \(-\log\mathrm N(I)\), and normalization divides by two.
This yields \(\log d+O(1)\) before incorporating the other preimages, whose total height cost is \(O_p(1)\).

For \(p=5\) all five exceptional points map to \(1\), and cancellation there leaves \((N^2+3N+1)^2\), a positive integer of height \(4\log d+O(1)\).
At a primitive fifth root all the fifth preimages have order \(25\), so the values of \(F_d\) there have heights at most \(\log12\), while the exceptional denominator \(1+Nu\) has height \(\log d+O(1)\) from its two positive growing conjugates.
Thus the full quotient there has height \(\log d+O(1)\).
Only order one enters the coprime-order test when \(p=5\).
These family bounds leave the upper hypothesis for the unrestricted prescribed interval open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sparse values](../../claims/Yin_C_G0918_v2.md#sparse-values) | Signed binomial identity, complete factorization, evaluation outside \(E\) and (1). |
| [Finding](#finding) | [Sampling orders](../../claims/Yin_C_G0918_v2.md#sampling) | Exceptional quotients, order weights, exponent uniformity, family applications and reciprocity. |
| [Finding](#finding) | [Plastic family](../../claims/Yin_C_G0918_v2.md#plastic-orders) | All prime classes and both exceptional orders, including the quadratic ideal and the exact product at \(1\). |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Rational sparse inputs, exact binomial cosets, intersections and support-dependent count. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Layer decomposition, inclusion–exclusion on roots and Vandermonde multiplicity bound. |
| [Finding](#finding) | [Indexed sparse bounds](../../claims/Yin_C_G0912_v2.md#centered-logs) | Sum of coefficient bounds in terms of total logarithmic measure. |
| [Finding](#finding) | [Coprime totient sum](../../claims/Yin_C_G0911_v10.md#single-order) | Positive quadratic main term and sufficient order cutoff. |
| [Finding](#finding) | [Prescribed-interval test](../../claims/Yin_C_G0911_v10.md#interval-test) | Degree preservation, eligible reciprocal units and weight greater than \(3d\). |
| [Finding](#finding) | [Bounded-support gap](../literature/DS17/Yin_U001.md#ds17-u001) | Positive total measure gap for the normalized sparse integral polynomial. |
| [Finding](#finding) | [Interlacing classes](../../claims/Yin_C_G0914_v3.md#interlacing-boundary) | Complete sparse multiples and measure-dependent support bound for the three stated classes. |
| [Finding](#finding) | [Golden-ratio family](../../claims/Yin_C_G0911_v3.md#critical-salem) | Two exceptional roots, coefficient sum at most eight and positive lower bound for base measures. |
| [Finding](#finding) | [Subplastic Salem grid](../../claims/Yin_C_G0918_v1.md#salem-grid) | Explicit complete multiple, full power degree and the five exceptional evaluations. |
