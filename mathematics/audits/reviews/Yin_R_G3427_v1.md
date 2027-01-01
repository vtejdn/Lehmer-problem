---
author: Yin
---

# Independent review of the product tests in C910 v18

## Finding

I find the full argument of [C910 v18](../../claims/Yin_C_G0910_v18.md#statement) valid at its stated scope.
For fixed \(M\) the estimates are uniform in the allowed prefix length, denominator and choice of tested primes once \(d\) is sufficiently large in terms of \(M\).
The conclusions include both shorter tests, the bounded examples, the exact sampling costs without a measure bound and the comparisons with strict records and rational orbits.
This finding concerns an intermediate claim and makes no adoption or Task decision.

I reviewed the working file for Sheng Yin at 2027-01-01T19:30 UTC as an isolated Codex reviewer with no role in developing the proof.
Its SHA-256 was `0FA8E20E6FF9DE952705E980DD815600535A3C053D471ECE452E8BCBDCF00F2D`.
I formed my initial findings from the candidate and the mathematical inputs available before the assessment histories.
I then checked the relevant decisions, earlier evidence, source units and the proof of the general determinant identity located after the history in C230 v1.
I received no development discussion, author defense or prior verdict on this candidate.

### The circle estimate and primitive factors

Minimality of \(D\) gives content one because a common prime divisor of the coefficients of \(DP\) would also divide its leading coefficient \(D\).
Reciprocity gives constant term one for \(P\), and the root formula gives \(m(DP)=\log D+m(P)\).
The resultant swap has sign \((-1)^{dn}=1\).
The torsion exclusion ensures that every product being valued is nonzero.

The maximum on the circle is at least one by extraction of the leading coefficient.
The maximizing point is distinct from every root, and the discriminant makes the root nodes simple.
In C230 v1 the Taylor coefficients are derivatives divided by factorials, so comparison of the lowest powers in the separated Vandermonde determinants cancels the within-group factors exactly.
Transposing the matrix and using multiplicities \(1,\ldots,1,k\) leaves modulus \(\sqrt{|\operatorname{disc}P|}\,|P(z)|^k\).
The product of root row norms is at most \(N^{d/2}\exp((N-1)m(P))\) and the product for the derivative rows is at most \(N^{k/2+k(k-1)/2}\).
Here the explicit discriminant hypothesis supplies the lower bound used for integral polynomials in C345 v73.
Division by \(k=\lceil\sqrt d\rceil\) gives (4), and a nonzero integer reading gives (5) since \(p^{v_p(B_n)}\le |B_n|\).

The roots of \(X^n+1\) are exactly the primitive roots of orders \(2t\) with \(t\mid n\) and \(n/t\) odd.
These simple factors account for degree \(n\), and monic division makes their multiplication determinants integral for \(F=DP\).
Evaluation gives (6), including the scaling \(D^n\) and the upper bound on each factor.
This also proves the integral direction for every sample.

At \(p\mid D\) the first and last \(j+1\) coefficients of \(F\) vanish on reduction, leaving a nonzero polynomial with at most \(d-2j-2=2h-2\) nonzero roots with multiplicities.
Singularity of the multiplication map gives a common root, whose order is exact when \(p\nmid 2t\) by separability of \(X^{2t}-1\).
For odd \(p\) with \(p\nmid t\), an order \(2t>2\) gives a second root by inversion.
At \(t=1\) in odd characteristic the reciprocal quotient by \((X+1)^b\) has nonzero value at \(-1\), so \(d-b\) is even regardless of the drop in degree.
Thus each such order costs at least two roots.

### Excluding smaller primes and separating a prefix

The central binomial coefficient gives the lower bound for \(\vartheta(u)\) after an \(O(\sqrt u\log^2 u)\) loss from prime powers.
Summing the half-interval upper bounds with the possible extra integer at each endpoint gives \(2u\log 2+O(\log^2(2u))\).
Consequently \(\vartheta(h)-\vartheta(h/3)\ge h(\log 2)/3-o(h)\).
The sets contain enough primes because \(s\log h/h\to0\), and the lower bound at \(J^2\) also gives \(\log L\le 2J\log J=o(\log d)\).

For each fixed denominator prime omit at most its own index among the \(s\) prime tests.
At every remaining \(q\), division by the factor at \(1\) leaves
\[
 v_p(R_q)\ge q-1-A/\log 2>0
\]
uniformly since \(q>h/3\) and \(h\ge d^{3/4}\).
At two the reduction of \(\Phi_{2q}\) is \(\Phi_q\) and its roots have exact order \(q\).
At odd primes their order is \(2q\).
In either case \(q\mid p^f-1\) for the residue degree \(f\) of such a root, and different \(q\) require different irreducible factors.
If \(\log p\le d^{2/3}\), the product \(\prod_{i=1}^T(p^i-1)\) with \(T=\lceil d^{1/40}\rceil\) permits only \(O(d^{43/60}/\log d)=o(s)\) primes \(q\) with \(\operatorname{ord}_q(p)\le T\).
The remaining total degree exceeds \(2h-2\) since \(sT/h\ge d^{1/40}2^{-J/2}\to\infty\).
This proves (7) for every denominator prime, also when the prime sample in (3) was chosen arbitrarily.

For the full prefix, inversion over odd divisors applies both to \(n\) and to the valuations of the product in (6).
All readings needed in (9) are tested.
The absolute error is at most \(nA(1+\log n)/\log p\).
The ordered prime divisors give \(\varphi(b)/b\ge 1/(1+\log_2 b)\), so the relative error against \(\varphi(2n)\) is \(O_M(d^{-1/6}\log^3 d)\) even at the ends of the prefix.
Since \(a=v_p(D)\ge1\) and \(p>2h\), a single prime would need all \(h\) distinct orders, exceeding its capacity \(h-1\).

### Sparse samples with several denominator primes

For each tested \(n\) the sum of the \(W_t\) over \(t\in\mathcal D(n)\) equals \(n\log D+\sum_{p\mid D}v_p(B_n)\log p\).
Each complementary \(W_u\) is at most \(\log R_u\) by integer factorization.
Subtracting the complementary upper bounds therefore leaves (10), with the coefficient of \(\log D\) exactly \(\varphi(2t)\).
For \(n\le h d^{1/8}\) and \(n/t\le d^{1/8}\) the ratio \(nA/\varphi(2t)\) is \(O_M(d^{5/8}\log^2 d)=o(d^{2/3})\).
Thus \(W_t>0\) when \(D>1\), and every prime contributing to it is larger than \(2n\).
The prime may depend on \(t\).

In (2) the two intervals are taken together.
Each small \(t\) is read directly and the largest allowed power of three \(3^i\) places every remaining \(t\) in the upper interval with ratio at most \(d^{1/8}\).
All \(h\) indices would need the sole prime.
The lower interval has size \(o(h)\) and the upper interval has size \(2h/3+O(1)\).
In (3), \(L\) is odd and squarefree, and \(q>J^2\) makes \(q\) the unique prime factor above \(J^2\) in \(bq\) for \(b\mid L\).
Each \(Lq\) forces all \(2^J\) such indices with odd quotient \(L/b\).
Even allowing overlap between primes, the union has capacity at most \((h-1)2^{J/2}<h2^{J/2}\le s2^J\).
This proves the contradiction with \(1+2s=o(h)\) readings of maximum index at most \(hL\).
The argument uses the stated prime counts for the shorter tests and imposes no such bound on (1).

### Short observations at bounded measure

A reciprocal perturbation is \(z^g U(z+z^{-1})\) with \(\deg U<g\).
For C910 v16 take \(k=0\) and multiplicity one at each order \(2t\) in the observation set.
The trace values identify exactly the inverse pairs, with the singleton \(-1\) contributing one condition.
Their monic vanishing polynomial is rational by Galois invariance and has degree \(\ell\).
Divisibility by it gives rank \(\min(g,\ell)\) for the full evaluations over \(\mathbb Q\).
Equality of those evaluations suffices for equality of all the sampled products.
No rank assertion for the nonlinear products is needed.

For \(d=60r\), the delay \(60r+2\) leaves only orders one and five in the negative completion of C345 v286.
I checked the three eliminants and the four residue classes in v131 by polynomial multiplication and division.
The endpoint and fifth-root values in v286 exclude repeated factors there.
Removing \(Z^5-1\) leaves the irreducible Salem polynomial with exterior root in \((1,\theta)\).
Its unique largest modulus forces every embedding fixing a positive power to fix the exterior root.
The phase calculation in v288 leaves \(d-2\) circle roots after division, and the resultant denominator in v287 costs \(5\log d+O(1)\).
Thus the first line of (1) in v288 gives \(\log|\operatorname{disc}P_r|=(d-7)\log d+2d\log\theta+O(1)>0\) eventually.

For \(\ell<g\), C910 v16 applies with modulus one and any prescribed prime.
A primitive kernel direction is coprime to this irreducible center.
On the progression in v16 the breakpoint has reduced denominator equal to the full slope drop.
Only one factor can have this drop, so a complementary factor has bounded denominator and bounded coefficients.
Two different perturbations cannot share such a factor by coprimality, leaving finitely many exceptions.
The resulting sequence retains the exact observations, signature and full degrees at all powers.
At each fixed center both strict measure inequalities and the strict discriminant bound persist by continuity.
The permitted perturbation can depend on the center and on the sample.
For a prefix through \(H\), the divisor union is the prefix itself and \(\ell\le 1/2+H(H+1)/4<g\) for \(H=\lfloor\sqrt d\rfloor\) and large \(d\).
These examples use one fixed upper bound on the measure.

### Sharp cost without the measure bound

For \(n=2^i\) the only factor in (6) is \(R_n\), so integrality implies \(v_p(R_n)\ge an\).
The \(g\) indices exclude any odd denominator prime by the inverse-pair count with \(j=0\).
For \(p=2\), \(n=2^{g-1}>2g-2\) holds from \(g=4\) onward.
Reduction forces \(\zeta\equiv1\) for each root of \(X^n+1\), and the even intermediate coefficients in \((1+Y)^n+1\) give \(v_2(\zeta-1)=1/n\).
The first odd coefficient of \(F(1+Y)\) has index \(b\le2g-2\), including the possibility \(b=0\).
Its valuation after evaluation is \(b/n<1\), strictly below every earlier or later term.
Summing gives \(v_2(R_n)=b<n\), without an archimedean hypothesis.

For a finite set with fewer than \(g\) distinct valuations \(i=v_2(n)\), take an even common multiple \(m\ge2\) of all \(2^{i+1}\).
Since \(\Phi_m(0)=1\) and \(\Phi_m(m)>1\), any prime divisor \(p\) of this value is odd and prime to \(m\), and \(m\bmod p\) has exact order \(m\).
The unit derivative gives unique lifts preserving the orders.
There is room for the pair \(p,p^{-1}\) and one inverse pair of primitive roots of order \(2^{i+1}\) per valuation, counting \(-1\) twice when \(i=0\).
Every selected index is an odd multiple of \(2^i\), giving a zero factor at the local center.
Pairs of ones fill the remaining slots.
The empty sample permits \(m=2\).
A negative-valuation root forces a nonintegral coefficient, and the polynomial determinant for each reading makes the finitely many local integrality constraints open including at zero.

In C910 v8 the residue class away from \(p\) uses an element of order \(\ell^g+1\) over \(\mathbb F_\ell\), too large for any proper subfield of \(\mathbb F_{\ell^{2g}}\).
The trace coordinates and simultaneous congruences allow a polynomial in the chosen local ball with this irreducible reduction.
The growing coefficient leaves \(g-1\) trace roots tending to distinct interior cosine zeros and sends the remaining trace to positive infinity.
The bounded roots of the reciprocal polynomial have distinct limits including zero, so the factors involving the exterior root force the absolute discriminant to infinity.
Irreducibility and the unique exterior root ensure nontorsion and full power degrees.
The readings lie in \(\mathbb Z[1/p]\cap\mathbb Z_p=\mathbb Z\).
Every successful sample therefore needs at least \(g\) indices and largest index at least \(2^{g-1}\), both attained in (11).

For the endpoint example the common multiple now covers all orders \(2t\) through \(2(g-1)\).
Reduction of the scaled exceptional quadratic is \(-X\), so \(p^2P_0\) has nonzero reduction and the denominator exponent is exactly two.
The unit pairs reduce to one double root at \(-1\) and two distinct roots at each higher selected order.
Since \(p>2(g-1)\), the first binomial term for each contributing pair has valuation \(\varphi(2t)\) on each side.
All other unit pairs contribute zero valuation.
Thus \(v_p(B_n)=-2n+2\sum_{t\in\mathcal D(n)}\varphi(2t)=0\) through \(g-1\).
The scaled reduction and the unit conditions persist in an open ball, as required for the same realization.
This proves sharpness of the local count and leaves optimality of the bounded test open.

### Comparisons and limits

For ordinary power sums the cutoff in C910 v7 maximizes \(r(1+v_p(r))\) over \(r\le g\) and primes \(p\).
Taking the largest multiple of \(2^{\lfloor\log_2(g/\log g)\rfloor}\) at most \(g\) matches the elementary upper bound asymptotically.
C910 v8 uses a final block of length \(g\) ending at or beyond this cutoff and gives counterexamples for every smaller prescribed sample.
C910 v15 tests algebraic integrality of individual values through order \(C_*\sqrt d\), where orders coprime to any putative denominator prime supply more than \(d\) distinct reduced zeros for the nonzero reduction of the cleared polynomial.
C345 v284 uses separate primitive norms at \(g-j\) distinct odd primes.
The rational affine maps in C910 v17 each allow their own witness in the region of smaller positive measure.
All products in a given test here use one polynomial.

In C933 v35, (9) includes competitors of the same degree in the minimum over all integer polynomials through degree \(d\).
A proposed rational competitor with strictly smaller positive measure inherits the fixed upper bound \(M\).
If all its readings pass the applicable test, integrality contradicts that minimum.
The shorter conclusions retain their hypotheses on \(j,h\) and the number of denominator primes.

The prefix in C910 v15 has prescribed finite length with power sums equal to two.
Factoring \(\Phi_n(X^a)\) over the orders \(b\) satisfying \(b/\gcd(b,a)=n\) gives the single-product comparison for every power, alongside the paired estimate there.
For C984 v5 write \(s_0\) for its fixed real parameter to distinguish it from the sample size in (3).
At \(u=v=m=1\) its full sum runs over all ordered unequal roots, including opposite members of one inverse pair.
Consequently
\[
 d^{-1}\log|\operatorname{disc}P|=\frac1d\sum_{x\ne y}\log|x-y|\ge B+\log 2+s_0/4.
\]
The restricted sum alone omits the within-pair differences.
The completion of the sum in v5 uses the nonnegative aggregate at exponent two and omits the zero exponent on the diagonal.
Subtracting the two exponents on each pair gives the exponent vector on the representatives.
An individual inversion at a nonzero entry would turn a torsion relation into a torsion power of that representative, impossible by transitivity and the exterior root.
The orbit is reciprocal and nontorsion, has \(m(P)=\sigma=s_0+O(1/d)\) and has exact denominator \(p^{\lceil d^9\rceil}\).
Taking any fixed \(M>s_0\) supplies both archimedean hypotheses for large degrees.
Both shorter tests therefore detect a nonintegral reading on every sufficiently large admissible degree \(d=2nl+2\) of this family with \(j=0\).
Letting the monic measures tend to zero in either comparison requires choosing the degrees after the parameters.
Clearing denominators retains \(\log D\) in the integer measure.
Recovering rationality from real data and proving a uniform positive lower bound for integer records remain outside this result.

### Source completeness and prior evidence

I found the cited evidence sufficient for the uses above.
I used the local source inspections at their recorded editions and did not re-audit the original publications.
Den09 supplies the probability normalization, and Hay59 (1.2) supplies the centered Jensen formula after removal of any factor at zero.
Boundary roots cause integrable logarithmic singularities with zero correction.
Smy08 and the JT26 inspection give the polynomial discriminant and resultant conventions.
Bel17 supplies the cyclotomic factorization and monic integrality, with exact orders after reduction checked separately in the applicable characteristics.

I checked the selected decisions and used earlier findings only for the corresponding fixed inputs.
In particular R2710 checked C984 v5 conditional on v3 and v4.
The decisions for those two inputs select R2708 and R2709, covering the clustered list and the uniform monomial estimate in their respective ranges.
The low range with at most two occupied coordinates uses the list estimates and the transfer in v5.
The mathematical bodies of C984 v3 through v5 and C910 v15 and v16, ending with one newline before appended assessments, match the respective candidate hashes in R2708 through R2710, R1664 and R1668.
I checked the cited applications and did not repeat every proof in the earlier construction chains.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Initial comparisons](../../claims/Yin_C_G0910_v18.md#origin) | The two comparisons use monic measures and different finite conditions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0910_v18.md#statement) | The three samples retain the stated hypotheses and quantifiers. |
| [Finding](#finding) | [Circle bound](../../claims/Yin_C_G0910_v18.md#circle) | The discriminant and row norms yield (4) and (5). |
| [Finding](#finding) | [Primitive factors](../../claims/Yin_C_G0910_v18.md#orders) | Reduction counts nonzero roots with multiplicity at minus one. |
| [Finding](#finding) | [Denominator primes](../../claims/Yin_C_G0910_v18.md#small) | The order count forces (7) for every denominator prime. |
| [Finding](#finding) | [Complete prefix](../../claims/Yin_C_G0910_v18.md#prefix) | Odd-divisor inversion separates every index with a uniform error. |
| [Finding](#finding) | [Sparse tests](../../claims/Yin_C_G0910_v18.md#sparse) | Both coverings respect the bound on the number of primes. |
| [Finding](#finding) | [Bounded examples](../../claims/Yin_C_G0910_v18.md#short) | The preserved primitive evaluations determine the sampled products. |
| [Finding](#finding) | [Dyadic sufficiency](../../claims/Yin_C_G0910_v18.md#unbounded) | The dyadic sample detects odd primes and two from degree eight onward. |
| [Finding](#finding) | [Local realization](../../claims/Yin_C_G0910_v18.md#local) | Simultaneous local conditions give the examples for both lower bounds. |
| [Finding](#finding) | [Endpoint](../../claims/Yin_C_G0910_v18.md#parity) | The scaled reduction and the unit readings persist together. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0910_v18.md#records) | The comparisons retain the full degree and denominator cost. |
| [Finding](#finding) | [C345 v73](../../claims/Yin_C_G0345_v73.md#determinant) | The circle calculation uses a discriminant lower bound. |
| [Finding](#finding) | [C230 v1](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Formula (2) applies to the distinct nodes with normalized derivatives. |
| [Finding](#finding) | [C1036 v3](../../claims/Yin_C_G1036_v3.md#primes) | The two binomial estimates give the needed prime counts. |
| [Finding](#finding) | [C899 v1](../../claims/Yin_C_G0899_v1.md#orders) | The product argument applies to a single fixed base. |
| [Finding](#finding) | [C910 v16 rank](../../claims/Yin_C_G0910_v16.md#rank) | Formula (2) counts one evaluation per primitive root with no prefix. |
| [Finding](#finding) | [C910 v16 perturbation](../../claims/Yin_C_G0910_v16.md#statement) | The Salem center qualifies for (1) with modulus one. |
| [Finding](#finding) | [C910 v16 factors](../../claims/Yin_C_G0910_v16.md#irreducibility) | The large slope drop leaves finitely many exceptional factorizations. |
| [Finding](#finding) | [C910 v16 powers](../../claims/Yin_C_G0910_v16.md#powers) | The perturbation preserves signature and power degrees. |
| [Finding](#finding) | [C345 v286](../../claims/Yin_C_G0345_v286.md#statement) | The parameter \(d/60\) gives the desired degree and measure interval. |
| [Finding](#finding) | [C345 v286 factor](../../claims/Yin_C_G0345_v286.md#salem) | The quotient removes all cyclotomic factors with their multiplicities. |
| [Finding](#finding) | [C345 v131 completion](../../claims/Yin_C_G0345_v131.md#minus) | The unique exterior root has its inverse inside the circle. |
| [Finding](#finding) | [C345 v131 orders](../../claims/Yin_C_G0345_v131.md#torsion) | The eliminants give the residue tests for the selected delay. |
| [Finding](#finding) | [C345 v288](../../claims/Yin_C_G0345_v288.md#statement) | The first line of (1) gives a strict bound for large degrees. |
| [Finding](#finding) | [C345 v288 phase](../../claims/Yin_C_G0345_v288.md#phase) | The phase count controls the smooth circle sum. |
| [Finding](#finding) | [C345 v288 resultant](../../claims/Yin_C_G0345_v288.md#resultant) | The exterior root and its inverse contribute a bounded sum. |
| [Finding](#finding) | [C345 v287](../../claims/Yin_C_G0345_v287.md#discriminant) | The derivative identity gives the denominator in (8). |
| [Finding](#finding) | [C345 v284 valuations](../../claims/Yin_C_G0345_v284.md#ramified) | The least-term argument extends to the specified dyadic orders. |
| [Finding](#finding) | [C345 v284 splitting](../../claims/Yin_C_G0345_v284.md#sharpness) | The prime construction works for the even common multiple. |
| [Finding](#finding) | [C910 v8 realization](../../claims/Yin_C_G0910_v8.md#realization) | The irreducible realization applies to both open sets. |
| [Finding](#finding) | [C910 v7 cutoff](../../claims/Yin_C_G0910_v7.md#cutoff) | The sharp reciprocal prefix has the cited asymptotic length. |
| [Finding](#finding) | [C910 v7 block bound](../../claims/Yin_C_G0910_v7.md#local) | The backward recurrence bounds the minimum valuation in a block. |
| [Finding](#finding) | [C910 v8 sampling](../../claims/Yin_C_G0910_v8.md#block) | A sufficiently late block attains the optimal number of samples. |
| [Finding](#finding) | [C910 v8 lower bound](../../claims/Yin_C_G0910_v8.md#sparse) | Every smaller prescribed trace sample admits a denominator. |
| [Finding](#finding) | [C910 v15 values](../../claims/Yin_C_G0910_v15.md#detection) | Individual values suffice through the stated order cutoff. |
| [Finding](#finding) | [C345 v284 prime test](../../claims/Yin_C_G0345_v284.md#statement) | The comparison uses separate primitive resultants at odd primes. |
| [Finding](#finding) | [C910 v17](../../claims/Yin_C_G0910_v17.md#test) | Each rational affine test allows its own witness. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | The minimum in (9) includes all integer competitors of the same degree. |
| [Finding](#finding) | [C910 v15 orbit](../../claims/Yin_C_G0910_v15.md#statement) | The fixed prefix and simultaneous bounds allow one denominator prime. |
| [Finding](#finding) | [C910 v15 powers](../../claims/Yin_C_G0910_v15.md#consequences) | The factorization gives single products at every power. |
| [Finding](#finding) | [C984 v5 orbit](../../claims/Yin_C_G0984_v5.md#statement) | The full ordered sum in (2) gives the required discriminant. |
| [Finding](#finding) | [C984 v5 denominator](../../claims/Yin_C_G0984_v5.md#approximation) | The approximation retains the exact prime power and signature. |
| [Finding](#finding) | [C984 v5 action](../../claims/Yin_C_G0984_v5.md#group) | Individual inversions exclude nontrivial torsion relations. |
| [Finding](#finding) | [C984 v5 full sum](../../claims/Yin_C_G0984_v5.md#transfer) | The low range includes the restored terms within each pair. |
| [Finding](#finding) | [C984 v3 list](../../claims/Yin_C_G0984_v3.md#statement) | The degree progression and margins apply to the finite range in v5. |
| [Finding](#finding) | [C984 v4 estimate](../../claims/Yin_C_G0984_v4.md#statement) | The monomial estimate applies under the two hypotheses checked in v5. |
| [Finding](#finding) | [Den09 U001 normalization](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of arXiv v1 uses Haar probability and natural logarithms. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | The deduction includes the leading scalar and circle zeros. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | The TIFR electronic edition gives (1.2) in Part I on pages 3–4. |
| [Finding](#finding) | [Smy08 U003](../literature/Smy08/Yin_U003.md#smy08-discriminant-separation) | Section 9 of arXiv v2 gives the polynomial discriminant convention. |
| [Finding](#finding) | [JT26 U001](../literature/JT26/Yin_U001.md#polynomial-conventions) | The inspection makes the Section 2 convention of arXiv v1 explicit. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | The notes of 12 April 2017 give factorization and integrality on pages 3 and 6. |
| [Finding](#finding) | [R1245 v1](Yin_R_G1245_v1.md#finding) | The review covers the trace lower bound and reciprocal realization. |
| [Finding](#finding) | [R1664 v1](Yin_R_G1664_v1.md#finding) | The finding covers the orbit and individual value test of C910 v15. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | The finding covers the perturbation and rank in C910 v16. |
| [Finding](#finding) | [R562 v286](Yin_R_G0562_v286.md#salem-prescribed-finite-tests) | The review checks irreducibility on the selected progression. |
| [Finding](#finding) | [R562 v288](Yin_R_G0562_v288.md#salem-logarithmic-discriminant-deficit) | The review checks the growth of the polynomial discriminant. |
| [Finding](#finding) | [R2708 v1](Yin_R_G2708_v1.md#finding) | The finding covers the clustered list used in C984 v5. |
| [Finding](#finding) | [R2709 v1](Yin_R_G2709_v1.md#finding) | The finding covers the uniform estimate in its stated ranges. |
| [Finding](#finding) | [R2710 v1](Yin_R_G2710_v1.md#finding) | The conditional finding covers both ordered sums and identifies both inputs. |
