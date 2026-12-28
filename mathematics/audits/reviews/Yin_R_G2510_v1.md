---
author: Yin
---

# Independent review of reverse prediction in coefficient classes

<a id="finding"></a>
## Scope and verdict

At 2026-12-28T13:02 UTC I found the full [statement and argument](../../claims/Yin_C_G0345_v1021.md#statement) sound at the stated scope, including the two cyclotomic conclusions.
The reviewed text before assessment had SHA-256 `5A991B351E014F625D23217E6DC403D248034EF5A252CF1D926439436F3549E4`.
I was a separate reviewing agent for Sheng Yin and had no role in developing the proof.
I formed and reported my initial findings from the candidate and the mathematical passages of its five direct inputs before reading any assessments or earlier reviews.
I received no proof-development discussion or author defense.
This finding covers an intermediate claim and leaves both its adoption and the common Lehmer problem undecided.

### The two prediction inequalities

Fix \(T\ge1\), \(A>0\) and \(0<\varepsilon<1/2\).
The coefficient bound follows by expanding the elementary symmetric functions, so the uniform law exists for every nonempty family in the statement.
For all positive integers \(d,M\), the identity \(X^2=d/(M\varphi(M))\) gives \(1\le N\le\sqrt d\) and \(1\le H\le d\).
The monic specialization of [version 1020, (2)](../../claims/Yin_C_G0345_v1020.md#statement) applies to that law even when members share factors or have a zero root.
Its conditioning is on the exact preceding coefficients, as required in (3).
With \(b=T\) in that proof, the two terms in the determinant have direct-sum norms at most \(b\|Y\|_2\) and \(2b\|Y\|_2\) by orthogonality and the first-crossing estimates.
The common lower trace coefficients cancel in the determinant, leaving the coefficient innovation multiplied by \(-i\) at leading coefficient one.
Truncation before Parseval permits unit roots, and the exterior factor contributes at most \(T^2d\) to its derivative sum with weights \(1/i\).
The damped discriminant bound costs a factor \(\mathrm e\) through \(d\).
Thus the bound has the stated prefactor \(18T^4\), and discarding the initial nonnegative terms gives (3).

For (5)–(8) any finitely supported law in the monic integral class suffices.
Successive removal of Euler factors gives integral exponents even when the reciprocal polynomial has degree below \(d\).
Formal logarithmic differentiation gives the divisor sums, and inversion on the part prime to \(M\) proves (5) and (6) in both directions.
Only primes dividing \(M\) can occur in the denominator of \(u_j\).
At each such \(p\), \(v_p(k)\le k-1\) gives \(v_p(M^k/k)\ge v_p(M)\), including \(p=k=2\).
The logarithm of the quotient therefore supplies divisibility by \(M\) locally, preserved by the multipliers \(-\mu(a)/a\).
Together these conditions put every difference in \(M\mathbb Z\), with integrality alone sufficient for \(M=1\).

For \((m,jM)=1\), splitting each divisor into its \(j\)-part \(c\) and \(m\)-part \(b\) leaves a zero coefficient unless \(j/c\) is prime to \(M\).
In that case the Möbius sum vanishes unless \(c=j\).
After conditioning in decreasing order, only \(j\Delta_j u_j\) survives on the right of (7).
Bounding \(j^2|\Delta_j u_j|^2\) by Cauchy–Schwarz costs at most \(\sum_{a\mid j}jm/a=jm\sigma_{-1}(j)\) times the weighted sum of squares in the proof.
For fixed \(j\), the index \(n\) recovers \(j/a=\gcd(n,j)\) and then \(m\).
Across different \(j\) the increments of the same \(s_n\) are orthogonal, so their squared norms sum to at most \(\mathbb E|s_n|^2\).

### Decoding and uniformity

Rounding in a fixed lattice translate costs at most twice the distance from the realized value to its conditional mean.
The reverse digits recover \(u_H,\ldots,u_1\) and hence the coefficient prefix by the formal logarithm and exponential.
The forward steps then use precisely the conditioning in (3).
This gives an injection and an expected weighted absolute cost \(O_{T,A}(X^2)\) by integrality and (8).

Factoring each positive integer into its part prime to \(jM\) and its complementary part bounds the harmonic sum through \(H/j\) by \(jM/\varphi(jM)\) times the restricted sum.
For \(j\le J\) the harmonic sum is at least \(\max(1,(\varepsilon/4)\log d)\), enough to cancel \(\ell\) up to a constant depending on \(\varepsilon\).
Using \(\sigma_{-1}(j)\le j/\varphi(j)\) and \(\varphi(jM)/(jM)\ge\varphi(j)/(jR)\) gives \(w_j\gg_\varepsilon g(j)\).
The fourth moment product converges since its local excess is \(O(p^{-2})\).
On \(2^h y<j\le2^{h+1}y\), \(g(j)\le y\) forces \((j/\varphi(j))^4>2^{2h}\), giving the claimed summable \(O(2^{-h}y)\) count even for \(0<y<1\).
Integration gives the exponential sum bound \(O_\varepsilon(X/k)\).
For \(j>J\), \(w_j\gg j/\ell^2\) and \(J/X\ge d^{\varepsilon/4}/2\) also hold when the first range is empty.
Splitting the exponent in half gives the same bound since \(\ell^2\exp(-c d^{\varepsilon/4}/\ell^2)\) is bounded for fixed \(\varepsilon\) and \(c>0\).
These arguments include \(d=1\), \(X<1\) and the alternative \(H=d\) under a full ordinary energy bound.
For \(x=e^{-w_j/X}\), the signed generating factor \((1+x)/(1-x)\le(1-x)^{-2}\) works for each positive real weight.
Jensen's inequality uses the mean cost, and summing \(O_\varepsilon(X/k^2)\) gives (2).
For \(M=1\) one has \(R=1\), and for every prime power \(R\le2\).

### Reflected and ordinary sums

The [damped series in version 704](../../claims/Yin_C_G0345_v704.md#energy) bounds all reflected roots together before subtraction of the exterior contributions.
The pair inequality includes zero and mixed pairs, and the absolute discriminant is at least one by integrality and squarefreeness.
Damping costs at most \(e^4\) through \(2H\), even when \(2H>d\).
The boundary square and harmonic minimum principle give \(K\ge0\) throughout the disk.
The reflected energy and \(\sum_{n<2H}n=O(H^2)\) bound the kernel row sums by \(O_T(D)\).
Expansion of the weighted quadratic form gives coefficients at least one through \(H\), and nonnegative kernel entries bound the form by the largest row sum times \((\max b_\alpha)\sum b_\alpha\).
For \(b_\alpha=a_\alpha^r\) this product is at most \(a_*^{2r-1}\log T\).
The triangle inequality in the finite weighted norm sums an absolutely convergent exponential series.
For \(0<Ha_*\le A\) its squared scalar factor is \(O_A(Ha_*)\).
Since \(H^2a_*\le AN\le A\sqrt d\), the two terms in \(DHa_*\) cost \(O_A(d+d\sqrt\ell)\).
The case \(a_*=0\) gives equality of the two sequences, covering \(T=1\).
This proves (4) without any bound on the number of exterior roots beyond the degree.
The radius restriction matters for this estimate, and reflection alone can destroy the lattice even at index one, as \(t-2\) and \(t-4\) modulo two give reflected sums \(1/2\) and \(1/4\).

### The cyclotomic assertions

For odd \(n\) the two choices have equal degree and reduction modulo two, and all selected orders are distinct.
The fourth moment estimate gives a positive proportion of the odd indices in \([L,2L]\) with \(\varphi(n)\gg L\), hence \(d\asymp L^2\).
The independent signs give the uniform law on \(2^{|\mathcal A|}\) distinct products.
At odd multiples \(m=nh\) the contribution of the \(n\)-th choice to the variance is \(\varphi(n)^2\).
Independence permits adding contributions even for coincident multiples.
For fixed \(0<\delta\le1/2\) the odd harmonic sum through \(d^{1/2+\delta}/n\) is \(\gg_\delta\log L\), proving the lower bound along this sequence.
Longer intervals inherit it by nonnegativity.
The example attains the counting order at \(M=2\) with reducible polynomials.

For each prime \(p\), separability at orders prime to \(p\) separates the reduced factors by order.
Frobenius records at each such order the sum of the selected weights \(1,p-1,p(p-1),\ldots\).
For odd \(p\) the largest differing weight dominates all smaller ones.
At \(p=2\), after monic cancellation, equality forces a single top weight against all smaller weights within each differing block.
For \(r=2^{k-1}\) the two blocks have the specified forms by root orders and monicity.
At a primitive \(n\)-th root \(\beta\) in characteristic two with \(n\) odd, their half-difference reduces to \(\beta^r\overline{\Phi_n}'(\beta^r)\).
The possible sign correction vanishes there, including for \(n=1\), where the half-difference is a unit.
The derivative is nonzero by separability, and every other block is nonzero at \(\beta\).
In the full half-difference the term from the other blocks vanishes there, ruling out congruence modulo four.
Every \(M\ge3\) has an odd prime divisor or is divisible by four, and multiplication by a fixed monic factor preserves injectivity over \(\mathbb Z/M\mathbb Z\).

### Sources and limits

The cited mathematical passages supply the stated inputs.
After the initial finding I checked the relevant coverage in [R2509](Yin_R_G2509_v1.md#finding), [R1522](Yin_R_G1522_v1.md#finding), [R562 v822](Yin_R_G0562_v822.md#finding), [R562 v841](Yin_R_G0562_v841.md#finding) and [R1124](Yin_R_G1124_v1.md#finding).
The forward estimate and the reflected energy are used at their proved mathematical scopes.
The Euler recursion, signed product and primitive-root sums are checked directly at the uses below.
I found no unresolved source premise or attribution issue in these uses.
I did not audit unrelated conclusions in those inputs, the external preprint compared in version 1020, development chronology or priority.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0345_v1021.md#origin) | Roles of the two prediction orders, exterior-root count and radius limitation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1021.md#statement) | All parameters, nonempty squarefree monic classes, (1)–(4), prime powers, modulus one and the full energy alternative. |
| [Finding](#finding) | [Reverse prediction](../../claims/Yin_C_G0345_v1021.md#reverse) | Equations (5)–(8), integer translates, divisor cancellation and orthogonality for arbitrary finite laws. |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0345_v1021.md#count) | Recovery, (9), both ranges of weights, uniform exponential sums and Jensen's inequality. |
| [Finding](#finding) | [Comparison](../../claims/Yin_C_G0345_v1021.md#comparison) | Damping, kernel positivity, weighted expansion, radius hypothesis, zero roots and lattice limitation. |
| [Finding](#finding) | [Obstruction](../../claims/Yin_C_G0345_v1021.md#obstruction) | Degree and cardinality along the constructed sequence, odd frequencies and variance lower bound. |
| [Finding](#finding) | [Cyclotomic uniqueness](../../claims/Yin_C_G0345_v1021.md#cyclotomic) | Odd prime divisors, modulo four including order one, and cancellation for all larger moduli. |
| [Finding](#finding) | [Forward estimate](../../claims/Yin_C_G0345_v1020.md#statement) | Equation (2) with leading coefficient one for the uniform law and its restriction to the suffix. |
| [Finding](#finding) | [Forward martingale](../../claims/Yin_C_G0345_v1020.md#martingale) | Conditional orthogonality and the two norm bounds in (5). |
| [Finding](#finding) | [Forward cancellation](../../claims/Yin_C_G0345_v1020.md#cancellation) | Determinant coefficient, truncation and the weights \(1/i\) in (1). |
| [Finding](#finding) | [Forward energy](../../claims/Yin_C_G0345_v1020.md#energy) | Exterior derivative and discriminant estimates through \(d\) at leading coefficient one. |
| [Finding](#finding) | [Euler expansion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral exponents for constant-one integral series. |
| [Finding](#finding) | [Signed partitions](../../claims/Yin_C_G0345_v685.md#count) | One-coordinate product inequality and its extension to the real weights in this proof. |
| [Finding](#finding) | [Reflected series](../../claims/Yin_C_G0345_v704.md#energy) | Infinite damped estimate before removing any reflected exterior contributions. |
| [Finding](#finding) | [Ramanujan sums](../../claims/Yin_C_G0910_v1.md#signed-blocks) | Primitive-root normalization and value at a multiple of the order. |
