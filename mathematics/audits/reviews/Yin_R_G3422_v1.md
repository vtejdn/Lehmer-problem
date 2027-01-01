---
author: Yin
---

# Independent review of coefficient denominators from products at successive powers

## Finding

At 2027-01-01T19:20 UTC I found no mathematical gap in the full argument of [C910 v18](../../claims/Yin_C_G0910_v18.md#statement), including the optional integral coefficients, both sparse tests, the examples and the record consequence.
The reviewed working file has SHA-256 `0FA8E20E6FF9DE952705E980DD815600535A3C053D471ECE452E8BCBDCF00F2D`.
I worked for Sheng Yin as an isolated agent in a fresh context and took no part in developing the proof.
I received the fixed input, the scope and the requested checks without proposer discussion or defenses.
I formed my initial findings from the candidate and the mathematical inputs before consulting prior decisions, review findings and source inspections.
For C230 v1 the general determinant identity was visible in the statement on the first pass, and I checked the retained proof following its assessment history on the second pass.
This review concerns the intermediate claim and makes no adoption or Task decision.

### Normalization and reduction

Minimality of \(D\) makes \(DP\) primitive since a common prime divisor of its coefficients would divide its leading coefficient \(D\) and allow cancellation.
Reciprocity fixes the constant coefficient of \(P\) at one.
The root formula gives \(m(DP)=\log D+m(P)\), including when some roots lie on the circle.
The absence of torsion roots ensures that all products used in logarithms or valuations are nonzero.
Interchanging the resultant arguments costs the sign \((-1)^{dn}=1\).

At the maximizing circle point, the leading Fourier coefficient gives \(\exp A\ge1\), so this point is distinct from every root.
The original discriminant ensures simplicity.
In the transpose of the normalized matrix in C230 v1 the determinant has a factor of modulus \(\sqrt{|\operatorname{disc}P|}\) from the differences among the roots, and the cross differences contribute \(|P(z)|^k\).
The within-node factors cancel in the normalized Taylor calculation, with no remaining factorial.
The product of row lengths contributes \(N^{N/2+k(k-1)/2}\exp((N-1)m(P))\).
Dropping the nonnegative half logarithm of the discriminant and dividing by \(k=\lceil\sqrt d\rceil\) gives \(A=O_M(\sqrt d\log d)\).
For each tested integer \(B_n\) we have \(p^{v_p(B_n)}\le |B_n|\le \exp(nA)\).
This step needs no discriminant of a powered list.

The equation \(\zeta^n=-1\) requires order \(2t\) with \(t\mid n\) and \(n/t\) odd, and each such order works.
The determinant of multiplication by \(F\) modulo the monic cyclotomic factor gives the integral resultant with its sign before taking absolute values.
Its reduction detects a common root even if the degree of \(F\) drops.
Multiplicativity and the sum of factor degrees give the exponent \(n\) on \(D\) in (6) and prove integrality when \(D=1\).
At \(p\mid D\) the top and bottom \(j+1\) coefficients vanish modulo \(p\).
Removing \(X^{j+1}\) leaves a nonzero polynomial of degree at most \(d-2j-2=2h-2\).

When \(p\nmid 2t\), separability of \(X^{2t}-1\) gives exact order \(2t\) in the reduced factor.
Reciprocity of formal degree \(d\) retains the inverse of each nonzero root.
For odd \(p\) and \(t=1\), division by \((X+1)^b\) leaves a reciprocal identity of formal degree \(d-b\).
Evaluation at \(-1\) forces \(d-b\) even because the remaining value is nonzero.
Thus each such order uses at least two roots with multiplicity, including the self-inverse case, and distinct orders have disjoint roots.

### The number and degrees of the prime tests

The central binomial lower estimate removes \(O(\sqrt u\log^2 u)\) from higher prime powers.
In the upper estimate with \(m=\lfloor u/2\rfloor\), the interval above \(2m\) up to \(u\) contributes at most \(\log u\).
Dyadic summation gives the constant \(2\log 2\) in the linear upper bound, so \(\vartheta(h)-\vartheta(h/3)\ge h(\log 2)/3-o(h)\).
This supplies \(\gg h/\log h\) primes uniformly for \(d^{3/4}\le h\le d/2\).
Here \(2^{J/2}\) exceeds every fixed power of \(\log d\) eventually and is \(d^{o(1)}\).
Consequently \(s\to\infty\) and \(s=o(h/\log h)\), including the ceiling.
The same lower estimate at \(J^2\) supplies \(J\) odd primes and \(\log L\le 2J\log J=o(\log d)\).

For a fixed denominator prime with \(\log p\le d^{2/3}\), select \(s\) tested primes first and discard \(q=p\) if present.
Even in (3), where only \(s\) interval primes are specified, at least \(s-1\) remain.
For each remaining \(q\), the two factors for \(q\) have indices \(1,q\).
Subtracting the identity at \(1\) gives \(v_p(R_q)\ge a(q-1)-A/\log 2>0\) uniformly since \(q>h/3\).
In characteristic two, \(\Phi_{2q}\) reduces to \(\Phi_q\) and separability of \(X^q-1\) gives order \(q\).
For odd \(p\) the order is \(2q\).
In either case the degree \(f\) of the root satisfies \(q\mid p^f-1\), and different \(q\) require different irreducible factors.

The product through \(T=\lceil d^{1/40}\rceil\) of the integers \(p^i-1\) has logarithm at most \(T(T+1)\log p/2\).
Each remaining \(q\) with \(\operatorname{ord}_q(p)\le T\) divides this product and contributes at least \(\log(h/3)\) to its logarithm.
Their number is therefore \(O(d^{43/60}/\log d)=o(s)\), since \(3/4-43/60=1/30\).
The surviving factors have total degree greater than \((s-1-o(s))T\), and \(sT/h\ge d^{1/40}2^{-J/2}\to\infty\).
This contradicts the bound on the number of nonzero roots and gives (7) for every denominator prime, with no extra prime required in (3).

### The three tests

For the complete prefix all indices \(n/r\) with \(r\mid n\) odd are available.
Inverting on the odd divisors at each fixed power of two takes the degree term \(an\) to \(a\varphi(2n)\).
The error in (9) is at most \(nA(1+\log n)/\log p\).
The \(i\)-th distinct prime factor is at least \(i+1\), so the totient product telescopes from below to \(\varphi(b)/b\ge 1/(1+\log_2 b)\).
The relative error is \(O_M(d^{-1/6}\log^3 d)=o(1)\) even at the endpoints.
Thus every denominator prime divides all \(h\) resultants, and (7) makes it odd and larger than \(2h\).
These orders require \(2h\) nonzero roots, exceeding \(2h-2\).
This includes \(j=0\) for all sufficiently large \(d\).

For a sparse test, summing the valuation identities with weights \(\log p\) over \(p\mid D\) supplies at least \(n\log D\).
Each other term \(W_u\) is at most \(\log R_u\le\varphi(2u)(\log D+A)\).
Subtracting gives (10) with the full \(\log D\), even for many denominator primes with different exponents.
For \(n\le hd^{1/8}\) and \(n/t\le d^{1/8}\), the ratio \(nA/\varphi(2t)\) is \(O_M(d^{5/8}\log^2 d)\).
The exponent gap \(2/3-5/8=1/24\) makes this smaller than \(\log D\) for \(D>1\).
Every detected \(t\) is therefore represented at some denominator prime, which can vary with \(t\).
All such primes exceed \(2hd^{1/8}\), so each can represent at most \(h-1\) different indices.

In (2) the initial interval covers itself.
For every larger \(t\le h\), the largest allowed power of three gives \(h/3<3^it\le h\) and \(3^i\le h/t<d^{1/8}\).
Thus one prime would have to represent all \(h\) indices.
For large \(d\) the two intervals are disjoint and contain \((2/3+o(1))h\) readings in total.
In (3) every \(q>h/3>J^2\) is coprime to \(L\), so the \(s2^J\) distinct indices \(bq\) with \(b\mid L\) all have odd quotients \(L/b\le d^{1/8}\).
Their number is at least \(h2^{J/2}>(h-1)2^{J/2}\), also when the prime count bound is nonintegral.
The \(Lq\) are distinct composite numbers for large \(d\), giving exactly \(1+2s=o(h)\) readings with maximum at most \(hL=hd^{o(1)}\).

### Examples at bounded measure

In the trace variable the perturbation has degree below \(g\).
Vanishing at the selected roots costs one condition per inverse orbit, with the single point \(-1\) contributing one.
The full collection of traces is Galois invariant, so its vanishing polynomial has rational coefficients and the rank is \(\min(g,\ell)\).
This counts complete evaluations, from which the products follow.
For a nonempty prefix the union of divisor sets is that prefix, and \(\varphi(2t)\le t\) gives \(\ell\le 1/2+H(H+1)/4<g\) at \(H=\lfloor\sqrt d\rfloor\) for large \(d\).

The Salem input has degree exactly \(d=60k\) at parameter \(k\).
At delay \(60k+2\) only the simple factors of \(X^5-1\) are removed in [the family calculation](../../claims/Yin_C_G0345_v286.md#salem).
The remaining exterior root lies strictly between one and \(\theta\), and its unique modulus forces every embedding fixing a positive power to fix the root.
The logarithmic discriminant in C345 v288 is \((d-7)\log d+2d\log\theta+O(1)\), hence positive eventually.
I checked the matching center and these strict margins against [the family review](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) and [the discriminant review](Yin_R_G0562_v288.md#salem-logarithmic-discriminant-deficit).

For each fixed admissible center and finite set with \(\ell<g\), C910 v16 gives a primitive integral kernel direction coprime to the center.
In its [irreducibility argument](../../claims/Yin_C_G0910_v16.md#irreducibility) the single large slope drop has size equal to the reduced denominator of its location on the selected progression.
A factor avoiding that drop would have bounded denominator and bounded coefficients, leaving finitely many possibilities, each excluded after at most one occurrence by coprimality.
The [power argument](../../claims/Yin_C_G0910_v16.md#powers) excludes torsion ratios by finiteness in degree at most \(d^2\).
With modulus one, the exact prime power denominator and the preserved evaluations follow from primitivity and linearity.
Convergence at fixed degree preserves the signature and both strict inequalities as in [R1668](Yin_R_G1668_v1.md#finding).
The perturbation size may depend on the observations and the degree.
This supplies one fixed upper bound on the monic measure and entails no limiting assertion at zero.

### Removing the measure bound

For \(n=2^i\), (6) has just the index \(n\), so an integral reading forces \(v_p(R_n)\ge an\).
At odd \(p\) the \(g\) distinct orders exceed the capacity \(g-1\).
At two, \(n=2^{g-1}>2g-2\) starts with \(8>6\) at \(g=4\) and persists by doubling.
Every root of \(X^n+1\) reduces to one, and the even intermediate coefficients in \((1+Y)^n+1\) force \(v_2(\zeta-1)=1/n\).
The least odd coefficient index \(b\) of \(F(1+Y)\) is at most \(2g-2\) by the nonzero root count.
At each such \(\zeta\), the term at \(b\) uniquely minimizes the valuation at \(b/n<1\), also for \(b=0\).
The resulting valuation \(b<n\) contradicts \(an\ge n\).
This use of the local minimum works with repeated roots of \(P\) and uses no discriminant assumption.

For a prescribed finite sample with fewer than \(g\) distinct dyadic valuations, there is room for the pair \(p,p^{-1}\) and one pair per valuation, including a repeated \(-1\) for valuation zero.
A prime divisor of \(\Phi_m(m)>1\) for the indicated even common multiple is prime to \(m\), and the class of \(m\) has exact order \(m\) by separability.
This also covers \(m=2\) and permits the empty sample.
The unit derivative in the lifting congruence gives unique lifts preserving each required order.
For every tested \(n\), the corresponding primitive root raised to \(n\) equals \(-1\), so the local product vanishes.
The root \(p^{-1}\) forces a nonintegral coefficient.
The finitely many product conditions and that coefficient condition persist in an open ball because the products are polynomial functions and \(\mathbb Z_p\) is open and closed.

I checked the realization in C910 v8 and [R1245](Yin_R_G1245_v1.md#finding) for this full reciprocal coefficient space.
An element of order \(\ell^g+1\) in \(\mathbb F_{\ell^{2g}}^\times\) for a prime \(\ell\ne p\) has degree \(2g\) and inverse given by the \(g\)-th Frobenius iterate.
Its irreducible reduction is compatible with the local ball by the integral triangular trace coordinates and simultaneous congruences after clearing powers of \(p\).
The large trace perturbation stays in both classes and makes the bounded trace roots tend to the \(g-1\) distinct zeros of \(2\cos((g-1)t)\) in the parametrization \(X=2\cos t\), \(0<t<\pi\).
The circle roots have distinct nonzero limits.
The contracting root tends to zero, so all differences away from the escaping root have nonzero limits and its \(2g-1\) differences grow without bound.
Thus the discriminant eventually exceeds one in modulus.
Irreducibility and the unique exterior root ensure nontorsion and full degree at every positive power.
Each tested product is nonzero and integral at \(p\), and belongs to \(\mathbb Z[1/p]\), hence is an integer.
A sample of size below \(g\) has fewer than \(g\) distinct valuations.
Every positive index below \(2^{g-1}\) has valuation at most \(g-2\), giving the same obstruction for any sample below that threshold.

In the equality example the scaled first pair has polynomial \(p^2X^2-(p^4+1)X+p^2\), reducing to \(-X\).
The other pairs have unit constant terms, so the exact denominator exponent is two.
The reduced pair at order two gives precisely a double root, and all other selected orders give distinct inverse pairs.
For \(n\le g-1\) we have \(p>2(g-1)\), so the linear binomial term at each contributing pair has valuation \(\varphi(2t)\) on each side.
The total is \(-2n+2\sum_{t\in\mathcal D(n)}\varphi(2t)=0\).
Fixing the scaled coefficients modulo \(p\) and the products in \(\mathbb Z_p^\times\) again gives open conditions.
This proves attainability of the local count with no uniform bound on the measure.

### Comparisons, record consequence and source scope

The trace cutoff of C910 v7 at \(m=g\) is asymptotic to \(g\log_2 g\), and C910 v8 uses \(g\) consecutive sufficiently late traces.
The separate evaluations of C910 v15, the primitive odd prime resultants of C345 v284 and the map-dependent witnesses of C910 v17 involve different data.
In the present tests every reading uses one polynomial.
A strict record minimizes positive total measure through its own degree, so an integral competitor in the stipulated smaller positive interval contradicts (9) of C933 v35.
The shorter conclusions retain their own restrictions on the prefix and denominator.

For C910 v15 the prescribed initial traces and the product bounds hold simultaneously by its [reviewed construction](Yin_R_G1664_v1.md#finding).
Factoring \(\Phi_n(X^a)\) by the orders of its simple preimages gives the single products at every power.
For C984 v5 I checked the conditional scope of [R2710](Yin_R_G2710_v1.md#finding).
The [clustered list](../../claims/Yin_C_G0984_v3.md#statement) at \(s,B+1\) and the [monomial estimate](../../claims/Yin_C_G0984_v4.md#statement) for support at least three or \(m\|a\|_\infty>d^{40}\) have since been adopted with [R2708](Yin_R_G2708_v1.md#finding) and [R2709](Yin_R_G2709_v1.md#finding).
The distinct-pair restriction applies to the two-coordinate estimate.
In the full sum at \(u=v=m=1\) the ordered off-diagonal terms give \(d^{-1}\log|\operatorname{disc}P|\), which is positive by (2) there.
The denominator is \(p^{\lceil d^9\rceil}\), and \(|\sigma-s|<1/d\) bounds the monic measure at fixed \(s\).
Thus both sparse tests with \(j=0\) detect a nonintegral reading in all sufficiently large degrees of that family.
Letting \(s\) decrease requires choosing sufficiently large degrees for each value in the two constructions.
The primitive integer measures retain \(\log D\).

I found the cited source evidence adequate for these uses.
I used the local inspections at the editions bound below, without a new audit of the originals or a recursive review of every predecessor proof.
Den09 supplies the probability normalization on pp. 1–2, and the centered Jensen formula in Hay59 gives the root sum after removal of any monomial at zero.
A zero on the circle produces an integrable logarithmic singularity and contributes no Jensen correction.
The polynomial discriminant and resultant conventions agree with the monic products here.
The cyclotomic factorization and integrality from Bel17 suffice, with the characteristic and separability checks supplied locally.
The proof assumes rational coefficients, leaves optimal sampling under the measure bound open and supplies no uniform positive lower bound for integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0910_v18.md#origin) | The earlier examples concern monic rational measures and real inequalities. |
| [Finding](#finding) | [Tests](../../claims/Yin_C_G0910_v18.md#statement) | I checked the normalization, quantifiers, optional coefficient prefix and both sets of sparse indices. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0910_v18.md#circle) | I checked the determinant, the circle maximum and (4)–(5) for each nonzero integer product. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0910_v18.md#orders) | I checked (6), the loss of degree at both ends and the even multiplicity at minus one. |
| [Finding](#finding) | [Small primes](../../claims/Yin_C_G0910_v18.md#small) | I checked the supply of primes, the possible omitted prime, characteristic two and the uniform degree contradiction. |
| [Finding](#finding) | [Complete prefix](../../claims/Yin_C_G0910_v18.md#prefix) | I checked the odd divisor inversion and the error relative to the totient through the final index. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_G0910_v18.md#sparse) | I checked the sum over denominator primes, both covering arguments and the two counts of readings. |
| [Finding](#finding) | [Bounded examples](../../claims/Yin_C_G0910_v18.md#short) | I checked the rank of the evaluations, the strict bounds at the centers and the square root prefix. |
| [Finding](#finding) | [Dyadic sufficiency](../../claims/Yin_C_G0910_v18.md#unbounded) | I checked both kinds of denominator prime and the strict inequality at the largest power of two. |
| [Finding](#finding) | [Local examples](../../claims/Yin_C_G0910_v18.md#local) | I checked the simultaneous vanishing, the open conditions, global realization and discriminant growth. |
| [Finding](#finding) | [Local equality](../../claims/Yin_C_G0910_v18.md#parity) | I checked the exact denominator exponent, unit readings and multiplicities of the reduced roots. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0910_v18.md#records) | I checked the comparisons, the strict minimum and the application to a single rational orbit. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | The circle calculation uses separability and the explicit discriminant bound in the rational setting. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Formula (2) applies to arbitrary distinct complex nodes with normalized derivatives. |
| [Finding](#finding) | [C1036 v3](../../claims/Yin_C_G1036_v3.md#primes) | The central binomial estimates give the lower constant and the upper bound on a doubled interval. |
| [Finding](#finding) | [C899 v1](../../claims/Yin_C_G0899_v1.md#orders) | The product counting small multiplicative orders is used with one fixed base. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Formula (2) counts one evaluation at every chosen root with no trace prefix. |
| [Finding](#finding) | [C910 v16 perturbation](../../claims/Yin_C_G0910_v16.md#statement) | Formula (1) applies at full power degree with congruence modulus one and any prescribed prime. |
| [Finding](#finding) | [C345 v286](../../claims/Yin_C_G0345_v286.md#statement) | The polynomial at parameter \(d/60\) has an irreducible Salem orbit and exterior root in \((1,\theta)\). |
| [Finding](#finding) | [C345 v288](../../claims/Yin_C_G0345_v288.md#statement) | The first line of (1) gives a strict discriminant margin for that same family. |
| [Finding](#finding) | [C345 v284 valuations](../../claims/Yin_C_G0345_v284.md#ramified) | I checked the least term argument after changing the local polynomial and prime. |
| [Finding](#finding) | [C345 v284 splitting](../../claims/Yin_C_G0345_v284.md#sharpness) | I checked the choice of a splitting prime for a common even order. |
| [Finding](#finding) | [C910 v8 realization](../../claims/Yin_C_G0910_v8.md#realization) | The open set at one prime admits irreducible rational realizations with the stated limiting roots. |
| [Finding](#finding) | [C910 v7](../../claims/Yin_C_G0910_v7.md#cutoff) | The comparison uses the sharp reciprocal trace prefix and its asymptotic length. |
| [Finding](#finding) | [C910 v8 block](../../claims/Yin_C_G0910_v8.md#block) | The comparison uses the minimum cardinality for fixed trace samples and a sufficiently late block. |
| [Finding](#finding) | [C910 v15 values](../../claims/Yin_C_G0910_v15.md#detection) | The comparison uses integrality of individual values at all roots of unity up to the stated order. |
| [Finding](#finding) | [C345 v284 norms](../../claims/Yin_C_G0345_v284.md#statement) | The comparison concerns separate primitive resultants at distinct odd primes. |
| [Finding](#finding) | [C910 v17](../../claims/Yin_C_G0910_v17.md#test) | The rational affine observations allow the witness to depend on the map. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | Definition (9) includes all integer competitors of the same degree. |
| [Finding](#finding) | [C910 v15 examples](../../claims/Yin_C_G0910_v15.md#statement) | The fixed trace prefix and product bounds in (1) hold for the same monic rational orbit. |
| [Finding](#finding) | [C984 v5](../../claims/Yin_C_G0984_v5.md#statement) | I checked the norm comparison, the one prime denominator, the allowed degrees and the discriminant from (2). |
| [Finding](#finding) | [Den09 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv:0905.0604v1 uses natural logarithms and Haar probability. |
| [Finding](#finding) | [Den09 root sum](../literature/Den09/Yin_U001.md#root-formula-scope) | The audit derives the root sum with the leading coefficient from the centered formula. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | The TIFR electronic edition, Part I, Section 1.2, (1.2), pp. 3–4, permits boundary zeros. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 of arXiv:math/0701397v2 gives the polynomial discriminant convention. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | The Section 2 inspection of arXiv:2610.33631v1 makes the resultant normalization explicit. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | The author notes of 12 April 2017, pp. 3 and 6, give the primitive factorization and integrality by Theorem 7. |
