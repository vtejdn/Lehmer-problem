---
author: Yin
---

# Salem power polynomials sampled at roots of unity

An agent outside proof development independently inspected the three sections of \(G0918\), physical version 1, on 2026-12-10T10:36 UTC.
The inputs were the fixed proof, the scope of the assignment and the two cited sections on negative plastic completions.
The reviewer received no proof-development discussion or additional author explanation and consulted no prior finding on this version.

<a id="finding"></a>
## Exact sampled values and common-grid collisions

For every sufficiently large multiple \(d\) of \(60\), the quotient in (1) is the entire Salem minimum of degree \(d\).
Formulas (2)–(4) hold simultaneously for every divisor \(a\) of \(d\).
The common-grid equalities hold even at \(1\), where the shared value for exponents divisible by five is the product of all five exceptional factors.

### Identifying the quotient

With \(n=d+2\), multiplication by \(X^5-1\) gives \(F_n=X^nf-f^*\) because \(X^2f-f^*=X^5-1\).
The geometric quotient is a polynomial, and the leading term of (1) has degree \(d\) and coefficient one.
For the first cited input, \(f\) has just one real root \(\theta>1\) and its other two roots have modulus \(\theta^{-1/2}<1\).
Rouché's theorem applied to \(X^nf-t f^*\), \(0<t<1\), bounds the exterior root count of \(F_n\) by one, with multiplicity, on passage to the limit.
As \(F_n(1)=0,\ F_n'(1)=7-n<0,\ F_n(\theta)>0\), the exterior root \(\beta_n\) exists and is simple.
Reciprocal symmetry up to sign supplies its inverse, and unit constant terms force both roots into the same irreducible factor.
Every other factor is cyclotomic by Kronecker's theorem, and \(2<\beta_n+\beta_n^{-1}<3\) excludes a reciprocal quadratic minimum.
The sign \(F_{n+1}(\beta_n)<0\) gives strict increase, and \(f(\beta_n)=\beta_n^{-n}f^*(\beta_n)\) gives convergence to \(\theta\).

For the second cited input, the primitive conjugates with exponents \(2\), \(1+\operatorname{ord}(\zeta)/2\), or \(2+\operatorname{ord}(\zeta)/2\) in the three parity cases yield the stated eliminants.
Exact polynomial expansion verifies all three factorizations, leaving orders \(1,3,5,12,30\).
Exact division of \(X^j f-f^*\) modulo each corresponding cyclotomic polynomial gives the residue classes \(0,1,2,4,6\), respectively, in their own moduli.
For \(n\equiv2\bmod60\) only orders \(1,5\) remain.
At their five roots the quotient has values \(1+(d/5)z^2f(z)\), all of modulus comparable to \(d\) with absolute constants since \(f\) has no circle root.
These values exclude repeated cyclotomic factors after division for all sufficiently large \(d\).
At other roots of \(X^d-1\) the geometric sum vanishes, giving \(S_d=1\).
This proves (2) and identifies the entire quotient with the Salem minimum.
Its simple unique root of maximum modulus has a singleton fiber under every power on the conjugates, so \([\mathbb Q(\beta_d):\mathbb Q(\beta_d^a)]=1\).

### Products and positive logarithmic means

For \(z\in\mu_{d/a}\), each solution of \(\xi^a=z\) belongs to \(\mu_d\).
For one root \(\alpha\) of \(S_d\), \(\prod_{\xi^a=z}(\xi-\alpha)=(-1)^{a-1}(z-\alpha^a)\).
Multiplication over all \(d\) roots removes the sign since \(d\) is even.
Equation (2) now gives (3), including the empty product.
Each of the five exceptional factors has modulus exceeding one for all sufficiently large \(d\).
Grouping these factors by their images under powering therefore preserves the sum of their positive logarithms, even when all five have the same image.
There are always five contributions of size \(\log d+O(1)\), proving (4) with an error inside the parentheses independent of \(a\).
For \(a=1\) the grid mean tends to zero and the full logarithmic measure tends to \(\log\theta>0\).
For \(a=2^J,\ d=60a^3\), the grid mean is \(O((\log a)/a^2)\), while the integral of the positive log is at least \(a\log\beta_d\), which tends to infinity.

### Shared values and the scope of the examples

If \(5\mid a\) and \(pa\mid d\), the exceptional images for \(a\) and \(pa\) on their common grid are both \(\{1\}\).
At \(1\) both products contain all five exceptional values, and at each other common grid point both products are empty.
The means \(a\log\beta_d\) and \(pa\log\beta_d\) distinguish the minima, while the distinct simple roots of \(X^{d/(pa)}-1\) force this monic polynomial to divide their difference in \(\mathbb Z[X]\).
For fixed \(a=5\) the common grid contributes \(d/(5p)\) distinct collisions along arbitrarily large admissible \(d\).
For finitely many exponents and orders, a multiple of \(60\) and of every exponent times every order places every requested primitive orbit in every needed grid.
When all exponents are multiples of five, agreement then includes the orbit at \(1\).
The exponents can be selected with arbitrarily large \(p\)-adic valuation before choosing \(d\).
For arbitrary exponents the exceptional images have orders only \(1\) or \(5\), so every selected orbit avoiding those orders has constant value one.
Since \(13/10<\theta\) and \(\beta_d\to\theta>1\), eventually \(\beta_d>13/10\) and \(\beta_d^2>\theta\).
Thus only the original measures lie in the indicated interval for all sufficiently large \(d\).
The examples establish exact agreement on finite grids while leaving the boundary integrals of near-zero-measure families open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree grid](../../claims/Yin_C_G0918_v1.md#salem-grid) | Irreducible quotient, powers of full degree and five exceptional values. |
| [Finding](#finding) | [Sampled powers](../../claims/Yin_C_G0918_v1.md#grid-powers) | Product signs, exceptional fibers, uniform mean formula and both limiting examples. |
| [Finding](#finding) | [Common-grid collisions](../../claims/Yin_C_G0918_v1.md#collisions) | Values on common grids and prescribed primitive orbits, integral divisibility and limitations of the example. |
| [Finding](#finding) | [Negative completion](../../claims/Yin_C_G0345_v131.md#minus) | Unique simple exterior Salem root increasing to \(\theta\), its reciprocal, and other factors cyclotomic. |
| [Finding](#finding) | [Conductor test](../../claims/Yin_C_G0345_v131.md#torsion) | Three eliminants, their admissible residue classes and the specialization \(n\equiv2\bmod60\). |
