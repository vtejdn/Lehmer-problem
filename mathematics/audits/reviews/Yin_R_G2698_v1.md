---
author: Yin
---

# Power sums in an imbalanced half and two blocks without neutral roots

<a id="finding"></a>
## Independent review of the four assertions

At 2026-12-29T16:16 UTC I found the full argument of [C982 v1](../../claims/Yin_C_G0982_v1.md#count) valid under its stated hypotheses.
I reviewed the 29 December text before adoption, with SHA-256 digest 74C0A980810B4C1083F29DAAC1EC099A38FE0031F444044DC3057729A873F5A4.
I worked for Sheng Yin as an isolated agent outside proof development.
I read the fixed argument and the necessary mathematical inputs, then reported my initial findings before consulting the input decisions and their selected reviews.
I received no development discussion, author defense or earlier verdict on this claim.

### The first difference at every power

The degree descent applies to a strict record because the product of a half has degree at most \(2u<d\) and logarithmic measure at most \(\mu\).
Any positive value would contradict the minimum in smaller degree.
Conjugating a neutral root determines the entire image half, so an imbalance excludes neutral roots and a torsion product forces both sides to occur.
For every positive integer \(h\), compression separates the powered root sets of the two distinct halves.
Writing \(F=F_{I,h}\), \(G=F_{I^\dagger,h}\) and \(c_0=F(0)=G(0)\), one has \(G(X)=c_0 X^b\overline{F(1/\bar X)}\) and \(|c_0|=1\).
This operation is an involution, so it negates \(F-G\) and pairs the first nonzero coefficient at degree \(b-j\) with the last at degree \(j\).
The logarithmic derivative of the quotient of the reversed polynomials gives \(w_h=-[X^{b-j}](F-G)\), proving integrality and the equality of the first indices.

Counting multiplicity, \(F-G\) has \(b-2j\) roots away from zero.
The quotient \(F/G\) has \(n\) zeros and \(p\) poles inside the disk and none on the boundary, giving degree \(n-p\) on the circle.
An argument lift over one turn crosses at least \(|n-p|\) different multiples of \(2\pi\) when one endpoint is excluded.
This proves \(j\le n\) and the upper bound \(2(n-j)\) off the circle.
The coefficient index is preserved by every field automorphism, whereas reflection need only hold at the pairs specified in the claim.
At each such pair the same inequality gives \(j\) at most the smaller count, including a tie where \(2j\le b\) follows from the degree and order alone.

### Denominator estimates

Each projection from the ordered orbit is uniform on the \(2u\) halves, giving \(\rho\ge1-2a/u\) by the union bound.
The initial pair itself gives \(\rho>0\).
The integer \(Q_h\) exists since \(b\) clears the denominator, and conjugation shows it works on both coordinates throughout the orbit.
Its product with each difference \(Z_{AB}\) is nonzero and integral, and the product over the orbit is fixed over \(\mathbb Q\).

For \(k=hj\), the general coefficient estimate on the \(h\)-th powers cancels the factor \(j/b\) and gives \(2e\) when \(h\mu\le1\), since \(A,B\) are disjoint.
On reflected pairs the local measures agree, and \(4j\sinh(hm_A)/b\ll km_A/b\).
The sum of squares on reflected pairs divided by the full orbit size is at most a constant times \(k^2\sum_A m_A^2/(2ub^2)\), which is \(O(k\mu/(ub))\) since \(k\mu\le b\).

For the \(k\)-th powers, compression and integral coefficients give a nonzero integer product of the discriminants by Galois invariance.
Thus the sum of the reflected energies at \(s=e^{-1/b}\) is at most
\[
 2(b-1)k\mu+2u\bigl(b-1+b\log(1/(1-s^2))\bigr)
 \ll b(k\mu+u\log(2b)).
\]
On an entirely neutral half the first harmonic is \(s^2|T_k(A)|^2\), with \(s^{-2}\) bounded absolutely.
The two marginals and the factor \(b^{-2}\) give the asserted mean square on neutral pairs with the full orbit denominator.
Restricting the mean to the fraction \(\rho\) divides it by \(\rho\) once, and taking the geometric mean in the integer product gives (2).
Mixed halves enter the total energy but need no individual bound on their ordinary power sums here.

For (2a), the opposite half has the same measure, giving \(m_A\le\mu/2\).
The condition \(nh\mu\le\log b\) alone bounds the reflection error by \(2\sinh(km_A)\le\sqrt b-1/\sqrt b\).
The total squared error is therefore \(O(ub)\), and applying the energy bound to all halves gives the claimed lower bound independently of \(\rho\).
When \(n=1\), \(j_h=1\) for every \(h\), including the full range in (2a).

### Opposite halves and the fields they generate

If all other blocks are neutral, conjugation fixes the exceptional block and its halves separately, so the ordered orbit consists of opposite pairs.
More generally, over a totally real block field a split place gives a reflected opposite pair and a nonsplit place qualifies if its block is entirely neutral.
For \(\rho=1\), (2) gives (3) by \(j\le n\).
Since \(Q_h\le D\) at the selected index, \(D^2\log(2b)=o(b)\) absorbs the logarithmic term and yields (4).
The proportional bound and the contradiction with \(n<b/2\) follow under the respective additional assumptions on \(D^2h\mu/u\).
As \(b\to\infty\), either \(h\mu\to0\) or the joint conditions \(h\mu\le1\) and \(n=o(b)\) give \((\log(2b)+k\mu/u)/b\to0\).
Thus (2) still forces \(Q_h\to\infty\) when \(\rho\) is bounded away from zero.

For (5) one neutral root per other block suffices to exchange its halves and fix its block.
The remaining block is fixed, and its imbalance prevents exchange.
This gives precisely two real embeddings of \(K\) and a totally real \(E\).
Both proposed generators differ from their images under \(\tau\), by (1) and \(\tau w_h=-w_h\).
At every nonsplit place the two images are distinct complex conjugates, hence neither is real.
Each marked real value occurs once, forcing index one by the number of extensions of an embedding.
Now \(w_h^2\in E\) and \([K:\mathbb Q(w_h^2)]\le2\), giving equality with \(E\) for the generated subfield.
The conclusion for all positive power sums when \(n=1\) uses this same signature hypothesis.

### The family with no neutral roots

For any finite list of primes, choose an odd \(t\) divisible by every odd prime on the list.
The integer \(2t^2+1\) has only prime factors congruent to one or three modulo eight and must have a factor congruent to three, necessarily outside the list.
The coefficient involution exchanges \(a,a'\) since \(1-\sqrt2=-1/A\), and the four monic factors are paired by normalized reversal.
On the unit circle \(|X-a|\) attains its minimum only at \(\zeta\), where \(|1-a'X|<1+1/A=A-1\).
On a fixed sufficiently small circle about \(a\), the minimum of \(|X|^{b-1}|X-a|\) tends to infinity.
The two disk comparisons therefore give the unique simple exterior zero and exponential convergence to \(a\).
For \(b\equiv3\bmod8\), \((1-i)\zeta^{-b}=-\sqrt2\), so the real leading correction to \(r/a\) gives \(|r|<A\) eventually.
The proposed substitution \(r=\zeta y\) with real \(y\) forces \(y=A\) by the real and imaginary parts and then contradicts the equation.

The trace and norm congruences force both doubled coordinates of \(\eta\bar\eta\) to be even.
Total positivity gives norm one, and \(y=1\) in \(x^2-2y^2=1\) would give \(x^2=3\).
Thus \(|\eta|>1\) forces \(y\ge2\) and \(x\ge3\), giving \(|\eta|\ge A\).
A nonconstant monic factor of \(f_b\) over \(K\) missing \(r\) has integral coefficients by integrality of the roots, and its constant is a unit dividing \(-1\).
The inverse of that constant would have modulus in \((1,|r|]\), contradicting the unit bound.
The four distinct conjugate irreducibles over the Galois field \(K\) form a single orbit, proving rational irreducibility.
The two conjugate halves with one exterior root give the inverse halves with \(b-1\) exterior roots by inversion.
Each factor contributes \(|r|\) to the multiplicative measure, so \(M(P_b)=|r|^4\to A^4\), and their constant terms give sign products.

In \(f_b\) every interior modulus exceeds the product \(1/|r|\) of all interior moduli since there are at least two of them.
Hence only \(r,\bar r\) can be the transported pair of largest modulus.
The quotient \(r/(i\bar r)\) differs from one but is within \(O(A^{-b})\) of it.
If torsion of order \(m\), it would have \(\sqrt{m/2}\le\varphi(m)\le2(4b)^2\) and distance at least \(2\sin(\pi/m)\ge4/m\) from one.
This contradicts exponential proximity for large \(b\).
Compression, bounded logarithmic measure and prime block size now give the canonical partition, since a smaller nontrivial block would partition a prime number of labels into equal proper parts.
A double flip cannot preserve the marked partition into halves, and each supported alternating group fixes both halves by perfectness and acts transitively on their labels.
Finally the reversed polynomial agrees with \(1-aX\) through degree \(b-2\), so the first \(b-2\) power sums are powers of a unit at every embedding.
Multiplication by its inverse reduces the denominator test to rational integrality of the multiplier divided by \(b\).

### Scope of the evidence

I checked the cited project results against their selected proofs and review coverage at the interfaces below.
I used the recorded source evidence for the argument principle and Rouché's theorem in Sha23, Theorem 7.43 and Corollary 7.44, and the cyclotomic degree in Bel17, page 7.
I did not re-audit the original source proofs or the entire earlier chains establishing the block theorem and the comparison family.
The two families obstruct a proportional count under a fixed measure ceiling.
Neither supplies shrinking records, and the denominator hypothesis in (4) remains additional.
This review covers the intermediate claim only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Imbalance](../../claims/Yin_C_G0982_v1.md#count) | Full hypotheses, statement and proof of (1) at every positive power, reflected orbit counts and residual zeros. |
| [Finding](#finding) | [Denominators](../../claims/Yin_C_G0982_v1.md#denominator) | Both estimates (2) and (2a), their separate ranges, orbit normalization and powered discriminants. |
| [Finding](#finding) | [One active block](../../claims/Yin_C_G0982_v1.md#single) | Statements and proofs of (3)–(5), limiting implications, field hypotheses and comparison with one neutral block. |
| [Finding](#finding) | [Two active blocks](../../claims/Yin_C_G0982_v1.md#example) | Entire construction for sufficiently large primes in the specified class, including compression, canonical halves, measure and every stated denominator. |
| [Finding](#finding) | [Oriented alternative](../../claims/Yin_C_G0345_v274.md#statement) | Compressed reciprocal units, transitivity, inverse halves and the alternative of supported even sign changes. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Canonical halves as the two orbits of the supported alternating group. |
| [Finding](#finding) | [Fields and descent](../../claims/Yin_C_G0345_v274.md#fields) | Block and half stabilizers, quadratic involution, product degree and measure. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Degree minimum over all integer polynomials and the strict decrease in (9). |
| [Finding](#finding) | [Neutral roots](../../claims/Yin_C_G0901_v98.md#mass) | Conjugation of one neutral root determines the opposite half. |
| [Finding](#finding) | [Signed moments](../../claims/Yin_C_G0345_v624.md#moments) | First nonzero moment estimate underlying the arbitrary embedding bound. |
| [Finding](#finding) | [Coefficient difference](../../claims/Yin_C_G0345_v624.md#coefficient) | Sign, factor \(j\), earlier vanishing and the bound \(2b/j\) times the two measures in multiplicative form. |
| [Finding](#finding) | [Circle comparison](../../claims/Yin_C_G0901_v146.md#circle) | Argument lift in the one-exception calculation and its extension to either sign of the winding number. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0345_v616.md#reflection) | First coefficient bound at conjugate reciprocal pairs with equal local measures. |
| [Finding](#finding) | [Reflected energy](../../claims/Yin_C_G0345_v628.md#energy) | Local simple-root estimate, summed discriminant term and first harmonic after powering. |
| [Finding](#finding) | [Earlier two-block family](../../claims/Yin_C_G0901_v128.md#statement) | Comparison at bounded measure with an entirely neutral second block. |
| [Finding](#finding) | [Delayed polynomial](../../claims/Yin_C_G0901_v128.md#roots) | Earlier construction and the prime block argument reused after changing coefficient fields. |
| [Finding](#finding) | [Square endpoint test](../../claims/Yin_C_G0901_v128.md#moments) | Comparison with the nonzero integral normalized power sum hypothesis. |
| [Finding](#finding) | [Prime selection](../../claims/Yin_C_G0345_v446.md#dyadic) | Primes congruent to three modulo eight outside any finite list. |
| [Finding](#finding) | [Disk theorem](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict comparison on both circles and the argument principle with multiplicities. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Bel17/Yin_U001.md#bel17-u001) | Degree of a primitive root of its exact order. |
| [Finding](#finding) | [Totient bound](../../claims/Yin_C_G0904_v251.md#records) | Prime-power proof of \(\varphi(m)\ge\sqrt{m/2}\) only. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Bounded positive logarithmic measure and sufficiently large compressed degree. |
| [Finding](#finding) | [Canonical partition](../../claims/Yin_C_G0345_v270.md#partition) | Uniqueness of the minimal nontrivial block partition and independent alternating actions. |
