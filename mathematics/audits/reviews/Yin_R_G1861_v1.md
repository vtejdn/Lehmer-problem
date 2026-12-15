---
author: Yin
---

# The independent threshold and the degree-ten exception in C933 v16

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T11:40 UTC I found the full [comparison in C933 v16](../../claims/Yin_C_G0933_v16.md#statement) supported, including (1)–(6).
The almost sure lower bound holds simultaneously for all the stated data and sequences.
For any deterministic prescription of one label per prime made before sampling, almost sure attainment holds with that prescription.
For the actual Lehmer polynomial the upper limit is at most \(4\log\beta<\log 2\).
I found no blocking mathematical defect and make no Claim or Task decision.

Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the scope, fixed locations and digests, including notice that v15 was under separate review.
I verified the working files by SHA-256 before inspecting their mathematics.

| Input before any subsequent assessment | Bytes | SHA-256 |
| --- | --- | --- |
| C933 v16, lines 1–253 | 14505 | `524DE6775B8E150691087440A37937A71FFB2EB03A9FEE8903747F40939DFDFE` |
| C933 v15, lines 1–214 | 11213 | `9DE11140D4F17B93F041268CD9FCBBC375EE61001C35FFCAC9882BFC9EB372C4` |

I read the rules and Task context, examined the statement, proofs and necessary mathematical inputs, and checked the cited prime theorem and the historical polynomial directly.
I formed my first findings before consulting prior verdicts.
I then compared the applicable decisions, review bindings and source evidence, including the subsequently available R1859 for v15.
The later v15 assessment selects R1859 and leaves the identified mathematical prefix unchanged.
There was no local `mathematics/erratum.md`.

### One rational prime at all its levels

For odd \(p\) at most one of \(p-1,p+1\) is divisible by 32.
Its finite dyadic valuation gives the top allowed level whenever one exists.
With half-conductor \(N/2\), the cyclotomic basis and conjugation give \(\mathcal O_{K_N}=\mathbb Z[t_N]\) and degree \(D=N/4\).
The \(D\) inverse pairs of primitive roots remain distinct in odd characteristic.
Frobenius fixes each pair for \(p\equiv\pm1\bmod N\), giving \(D\) degree-one primes with simply transitive action.
The order of \(3\) modulo signs is \(D\) by successive squaring from \(3^2=9\) and reduction modulo eight.
Restriction therefore reduces the label exponent modulo the lower degree.

The norm of \(u_{N,a}\) is \(-1\) at eight and stays \(-1\) by the even lower degree and the relative norm formula.
This gives odd row sum for \(S_N\), so its rows in power order are translates of a unit modulo \((T+1)^D\).
Invertibility persists on returning to angular order.
The same norm gives the character parity \(e_p\).
At label \(i\), applying the inverse automorphism sends coordinate \(j\) to \(j-i\), giving multiplication by \(T^i\).
These calculations in v9 precede any use of its restricted constant-signature comparison.

The two lifts have opposite traces and indices \(i,i+D\).
Their units multiply to \(1-(\zeta_{2N}^a+\zeta_{2N}^{-a})^2=-u_{N,a}\).
All restrictions identify the residual copies of \(\mathbb F_p\), so reduction of the upper vector adds the two bits and the minus sign adds \(e_p\) in each lower coordinate.
Translation fixes \(\Omega_D\) and commutes with reduction.
For a product, coincident restricted labels contribute modulo two, as required by the ideal projection.

Reduction is surjective even between the specified parity classes, since padding the lower coefficients with zeros gives a lift.
All fibers have equal size and \(D\) even gives \(\Omega_D(1)=0\), including \(D=2\).
Thus the law at each level is uniform on the prescribed coset for either parity.
Disjoint finite blocks of free binary digits realize independence across rational primes by dyadic interval lengths, with ambiguous expansions a null set.
At a fixed prime the lower vectors are determined by the upper one.

### Simultaneous lower bound

The chosen \(L\) tends to infinity, \(M=N/L\) is dyadic and tends to infinity, and \(\log L=o(\log N)\).
Consequently \(L\le\sqrt{\log M}\) eventually, so condition 3 at \(M\) applies to the whole layer \(J_N\) and \(B=D/L=o(D)\).
At any one prime of a fixed nonempty separated support the selected exponents remain distinct modulo \(B\).
Thus \(A_p\) survives modulo \(u^B\) for \(u=T+1\), even if its augmentation vanishes.
Its \(u\)-order \(r\) is at most \(B-1\).
Conditioning on the other prime vectors leaves a translate of the uniform law on \(uR_D\).
Multiplication gives the uniform part \(u^{r+1}R_D\) of dimension \(D-r-1\ge D-B\).
This proves (5) after the invertible change to signatures, including products with many labels over one prime.

For \(\sigma=1+D^{-1/2}\) the \(D\) possible ideal factors over each split prime give the counting factor \((1+p^{-\sigma})^D\).
The logarithm of the product is at most \(2D(2N)^{-\sigma}(1+\sqrt D)=O(\sqrt D)\) by \(4Nj\pm1\ge2Nj\) and integration.
The norm cutoff contributes \(\sigma cD=cD+O_c(\sqrt D)\).
For \(1\le g\le G\) there are \(2^g\) choices of \(q\), one deterministic dyadic vector for each choice, and at most \(2D^g\) sampled real vectors by padding the ordered list of changes.
Here \(G<D\) eventually and \(G\log D=o(D)\).
The finite list covers every placement of the nondyadic jumps.

For fixed \(0<c<\log2\), multiplying the counts by (5) gives (6) for nontrivial products with the indicated separation and the sign equation at \(j=0\).
Each event depends on finitely many prime vectors.
Its bound is summable since \(D\) doubles and the exponential rate is strictly negative.
The tail union has probability tending to zero without any assumption of independence between levels.
Intersecting these full-measure events for countably many \(c\uparrow\log2\) gives one event on which every fixed \(g\) eventually lies in the range and every admissible sequence eventually avoids each cutoff.
Thus (2) also covers data and sequences selected after the sample is known.

### Prime supply and attainment

I checked [TZ24, arXiv:2108.10878v2, Theorem 1.1 and the preceding region, p. 1](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1).
At modulus \(8N\) an exceptional zero would be positive and real for a nonprincipal real character.
All residues \(1\bmod8\) are squares there, since adding \(2^{l-1}\) to an odd root toggles the next bit of its square modulo \(2^{l+1}\) for \(l\ge3\).
Hence the three nontrivial sign lists in v15 exhaust the real possibilities.
For \(s>0\) each full block has positive sum by decrease for the first two lists and strict convexity for the last.
Subtracting the common term at \(8m\) for \(m\ge1\) gives a locally summable majorant \(O_C(m^{-1-\inf_C\Re s})\) on compact subsets of \(\Re s>0\).
The grouped series continues the defining series and excludes that zero.

Thus \(\lambda=1,\theta=7/12\), and \(\varepsilon=1/12\) is permitted.
The residue \(4N-1\) is coprime to \(8N\), \(H=x/2\ge4\) eventually, and \(H/\varphi(8N)=x/(8N)\ge x^{2/3}\) for \(x=\exp((\log N)^2)\) eventually.
The interval term in the error denominator vanishes since \(\log^+\log 2=0\).
The rest is \(\log(8N)+W^{2/5}(\log W)^{1/5}=o(W)\), where \(W=\log x\).
The relative error tends to zero here, and division by \(W\) in the weighted lower bound yields \(m\gg x/(NW)\).
This verifies the needed specialization directly.

Now \(\rho_N\to1\), \(W=o(D)\), \(h\sim D\log 2/W\) with rounding error below two in the defining formula, and \(m/h\gg x/N^2\to\infty\).
At each prescribed label the vector is uniform on the odd-parity class because \(p\equiv-1\bmod4N\).
For a fixed even \(h\)-subset, conditioning on all but one vector leaves one specified odd vector to hit, with probability \(2^{1-D}\).
For two distinct subsets of the same size, each contains a prime outside the other.
Conditioning on every other vector gives two independent hits of these same probabilities, even when the subsets overlap.
This gives pairwise independence and \(\operatorname{Var}Z\le\mathbb EZ\).

The product formula for the binomial coefficient gives \(\binom mh\ge(m/h)^h\).
Since \(\log(m/h)\ge\rho_N W-O(1)>0\) eventually, the unrounded lower bound on \(h\) gives
\[
  \log\mathbb EZ\ge (1-D)\log 2+
        \frac{D}{W}\left(\frac{\log 2}{\rho_N}+W^{-1/2}\right)
                     \big(\rho_N W-O(1)\big)
        \ge D\big(\rho_N W^{-1/2}-O(W^{-1})\big).
\]
On \(Z=0\) the squared deviation is \((\mathbb E Z)^2\), so the failure probability is at most \(1/(\mathbb E Z)\), summable since \(D/\sqrt W=N/(4\log N)\).
Almost surely every sufficiently large pool then admits a choice.
This argument gives a full-measure event for each prior label prescription without intersecting over all prescriptions.

The exact valuation of \(p+1\) distinguishes the pools and makes \(N\) the top level for each of their primes.
Distinct rational primes stay distinct under every restriction, preserving the even cardinality, squarefreeness, norm and global budget one.
In (1) the \(h\) copies of \(\Omega_D\) cancel at each step, so the zero sum projects to zero at every depth.
For \(q=X^2\), \(C_4(0)=2\) gives the nonzero square \((t_N-2)^2\), and the even recursion preserves \(f_j=0\).
All three conditions hold simultaneously for the chosen tail.
Finally \(hW/D\to\log2\), the possible discrepancy is at most \(h\log2/D=o(1)\), and every selected \(\log p\le W=o(D)\).
This proves (3).

### The actual polynomial and the limit of the comparison

I matched the coefficients to [Leh33, §13, p. 477](../../literature/pdf/Leh33.pdf#page=17) and checked that
\[
 (X-1)P=X^8(X^3-X-1)-(1-X^2-X^3).
\]
In C905 v2 this is \(h=0\).
The negative completion has at most one exterior root by the strict circle comparison before taking the parameter to one.
The sign change supplies that root and reciprocity supplies its inverse.
They lie in the same irreducible factor since the product of the root moduli of each monic unit factor is one.
The remaining possible cyclotomic orders after removing the simple root at one are \(3,5,12,30\).
The exponent eight avoids the respective exceptional classes \(1,2,4,6\).
This gives irreducibility, degree ten and \(m(P)=\log\beta\).
A collision of positive powers could be carried by a splitting-field automorphism to a collision involving \(\beta\) and a different conjugate of modulus \(\beta\), impossible by uniqueness.
Exact rational evaluation gives \(P(1)=-1\), \(P(59/50)=9247445562263351/97656250000000000\) and \((59/50)^4=12117361/6250000<2\).
Thus \(1<\beta<59/50\) and the strict interval in the theorem is nonempty.

I checked the following interfaces of v11 for this fixed input.

* Class group finiteness and finite generation of units leave finitely many square classes with even orders outside the fixed exclusions.
  If infinitely many exponents had even orders outside those exclusions, one square class would recur infinitely often.
  In one fixed quadratic or trivial extension the square roots of \(1+(\beta^4)^n\) would give unit pairs \(z_n+1,z_n-1\) solving the nondegenerate equation with coefficients \(1/2,-1/2\).
  Their distinct products and the finite rank of the tuple group allow only finitely many such \(n\) by ESS02.
  At \(n=N/2\), outside two and the derivative divisors, the simple lift of the order-\(N\) residue has unit divided differences for both polynomials in v11.
  Restriction multiplies the integer valuation by a positive integer, so oddness survives and \(J_N\) is nontrivial on a tail.
* Each ideal factor comes from an inverse pair of residue roots of order \(4N\).
  The finite discriminant bound of v6 at power two excludes \(p\not\equiv\pm1\bmod4N\) eventually, since each exceptional ideal has just one order and positive weight at least \(\log2\).
  A pair specifies both the conductor and the trace label, giving the budget five even with repeated reductions.
  For \(e,e'\le4\sqrt{\log N}\) in the projection window, a collision forces divisibility by \(p\) of a nonzero resultant for different exponents or a nonzero discriminant for distinct upper labels at equal exponents.
  Their logarithms are \(O_P(1+\sqrt{\log N})<\log(4N-1)\) eventually.
* Multiplication at \(z,-z\) gives the sign \((-1)^5\) in the trace norm.
  Relative residue degrees one make the parity projection agree with odd support of \(Q_{4\cdot2^j}(t_N)\) for every \(j\), including beyond the separation range.
  Two gains of precision on squaring and the consecutive power congruences give the same trace polynomial modulo eight for the local calculation.
  Since \(v_2(t_N)=1/D\), distinct valuation fractions bound the least valuation by \(5/D<1\).
  The quotients differ from one by valuation greater than two and are local squares.
  Thus \(q=Q_1\bmod2\) determines the common dyadic contribution.
  The odd unit characters and real signs in the product formula then give the stated inverse-matrix equation.
  The initial sign function has at most five jumps, none dyadic by nontorsion, and the two opposite traces give exactly the recursion in v11 at every depth.

For the cost, the squared trace norm is bounded by \(2^{10}\exp(2N\log\beta)\) by the full root product.
Taking half its logarithm and retaining the odd support gives \(b_N\le4\log\beta+5\log2/D\).
For any fixed \(4\log\beta<c<\log2\) this falls below \(c\) eventually, with \(g=5\le G\) and the required separation at \(M\).
This gives an actual candidate satisfying the requirements of (6) at every sufficiently large level.
The full observation \(Q_1(t_N)\) retains all five free coordinates since \(D>5\).
No recovery from the resulting bits alone is assumed.

The fixed-conductor law of v10 concerns sampling primes with uniform labels in a density limit.
It supplies neither independence nor a growing-conductor estimate for actual residues.
The positive upper bound in (4) excludes the model constant for the arithmetic test.
Negating v11 (6) requires for every \(\varepsilon>0\) fixed data and a sequence costing less than \(\varepsilon\) in normalized units throughout a tail, with data allowed to depend on \(\varepsilon\).
The converse from eventual bounds to a strict upper-limit bound uses \(\varepsilon/2\).
Even this negation alone would give no polynomial realization and would settle neither alternative of G0001.

### Evidence and limits

I accepted the TZ24 theorem and its exceptional-character alternative at statement and applicability depth.
I reused the established field, unit, valuation, norm and symbol inputs at the scopes recorded below.
The mathematical prefixes of C933 v6, v8, v9, v10, v11 and v15 match R1817, R1822, R1848, R1853, R1855 and R1859 respectively.
The mathematical prefixes of C147 v215, C910 v16 and C917 v42 and v49 match the digests in R1816, R1668, R1571 and R1573 respectively.
I used the field check of R1573 with the v42 prefix in R1571.
The restriction in R1853 on a separate cost minimization does not enter (5).
Neither the higher \(abc\) estimates nor the deterministic subset count of v15 enters this proof.
I did not re-audit the external proofs or perform proof-assistant verification.

For attribution, I checked Terence Tao, *An Introduction to Measure Theory*, author's preliminary edition, Exercises 1.4.36(vi) and 1.4.44 and [their probability formulations on p. 235](../../literature/pdf/Tao11--author-preliminary.pdf#page=251).
These are the nonnegative Markov bound applied to the squared deviation and the first Borel–Cantelli lemma for summable events.
The proof in v16 gives both arguments directly.
The fixed text omits this attribution, and I found no bibliography entry or searchable contents file for this local edition.
These are source registration matters without an unresolved mathematical premise.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v16 fixed revision](../../claims/Yin_C_G0933_v16.md) | All 253 lines of the working input identified above. |
| [Finding](#finding) | [C933 v16 comparison](../../claims/Yin_C_G0933_v16.md#statement) | Definitions, normalizations and both assignments with the entire theorem. |
| [Finding](#finding) | [C933 v16 assignments](../../claims/Yin_C_G0933_v16.md#model) | Allowed levels, compatible bases, both equations in (1), admissibility and independence. |
| [Finding](#finding) | [C933 v16 thresholds](../../claims/Yin_C_G0933_v16.md#threshold) | All quantifiers of (2)–(4), prescribed labels and the single-level contrast. |
| [Finding](#finding) | [C933 v16 projection](../../claims/Yin_C_G0933_v16.md#projection) | Unit identity, parity correction, conditional laws, probability space and summable tails. |
| [Finding](#finding) | [C933 v16 separated support](../../claims/Yin_C_G0933_v16.md#rank) | Choice of the lower level, distinct residues, affine image and (5) for both parities. |
| [Finding](#finding) | [C933 v16 counting](../../claims/Yin_C_G0933_v16.md#entropy) | Ideal and step counts, (6), measurable simultaneous event and liminf. |
| [Finding](#finding) | [C933 v16 attainment](../../claims/Yin_C_G0933_v16.md#attainment) | Pool estimate, exact size, pairwise independence, variance, summability, every projection and both size limits. |
| [Finding](#finding) | [C933 v16 degree-ten example](../../claims/Yin_C_G0933_v16.md#arithmetic) | Polynomial, power degrees, rational evaluations, v11 hypotheses, limsup and eventual candidates. |
| [Finding](#finding) | [C933 v16 scope](../../claims/Yin_C_G0933_v16.md#scope) | Arithmetic observation, density restriction and outstanding alternatives. |
| [Finding](#finding) | [C933 v15 pool input](../../claims/Yin_C_G0933_v15.md) | Fixed mathematical prefix of 214 lines, separately identified above. |
| [Finding](#finding) | [C933 v15 pool definition](../../claims/Yin_C_G0933_v15.md#statement) | Half-open interval, exact progression, growth assumptions and one label per prime. |
| [Finding](#finding) | [C933 v15 prime estimate](../../claims/Yin_C_G0933_v15.md#primes) | Real characters, analytic continuation, exclusion of a real zero and (5) at the growth used in v16. |
| [Finding](#finding) | [C933 v15 projected zero sums](../../claims/Yin_C_G0933_v15.md#levels) | Disjointness, parity correction, fourth trace of the double zero and all sign levels. |
| [Finding](#finding) | [C933 v15 deterministic count](../../claims/Yin_C_G0933_v15.md#count) | Identification of the separate counting argument only. |
| [Finding](#finding) | [C933 v15 deterministic cost](../../claims/Yin_C_G0933_v15.md#cost) | Distinction from the independent endpoint only. |
| [Finding](#finding) | [C933 v15 earlier scope](../../claims/Yin_C_G0933_v15.md#scope) | Distinction between ideal data and polynomial realization. |
| [Finding](#finding) | [C933 v15 decision](../../claims/Yin_C_G0933_v15.md#decision-prescribed-zero-signature-cost) | Later selection of the prime and projection arguments with R1859. |
| [Finding](#finding) | [C933 v11 trace coordinates](../../claims/Yin_C_G0933_v11.md#statement) | Fields, angular order, characters, ideal norms and projection modulo two. |
| [Finding](#finding) | [C933 v11 sign data](../../claims/Yin_C_G0933_v11.md#signs) | Monic lifts, local bit, nondyadic jumps and recursion. |
| [Finding](#finding) | [C933 v11 tower conditions](../../claims/Yin_C_G0933_v11.md#chains) | All three conditions, all positive powers, common tail and transfer (3)–(5). |
| [Finding](#finding) | [C933 v11 sequence test](../../claims/Yin_C_G0933_v11.md#criterion) | The absolute limsup assertion (6) and its conditional role. |
| [Finding](#finding) | [C933 v11 unit equation](../../claims/Yin_C_G0933_v11.md#unit-equation) | Fixed square class, finite tuple rank and nondegeneracy. |
| [Finding](#finding) | [C933 v11 odd support](../../claims/Yin_C_G0933_v11.md#support) | Fixed exclusions, simple lift, divided differences and odd valuation on restriction. |
| [Finding](#finding) | [C933 v11 budget and cost](../../claims/Yin_C_G0933_v11.md#prime-budget) | Original order, degree-one primes, all conductors and the factor of two in (8). |
| [Finding](#finding) | [C933 v11 relative norm](../../claims/Yin_C_G0933_v11.md#norm) | Sign in (9), iteration and parity with possible collisions. |
| [Finding](#finding) | [C933 v11 growing range](../../claims/Yin_C_G0933_v11.md#separation) | Cross and same-level collisions, uniform bounds at fixed polynomial. |
| [Finding](#finding) | [C933 v11 local square class](../../claims/Yin_C_G0933_v11.md#dyadic) | Arbitrary multiplicities, precision modulo eight and strict Hensel test. |
| [Finding](#finding) | [C933 v11 sign equation](../../claims/Yin_C_G0933_v11.md#reciprocity) | All places and the angular recursion for every depth. |
| [Finding](#finding) | [C933 v11 logical scope](../../claims/Yin_C_G0933_v11.md#implications) | Exact negation of the sequence test and sufficiency only. |
| [Finding](#finding) | [C933 v11 retained input](../../claims/Yin_C_G0933_v11.md#scope) | Full observation and independence from the weight asymptotic. |
| [Finding](#finding) | [C933 v11 decision](../../claims/Yin_C_G0933_v11.md#decision-compatible-ideal-towers) | Selection of the fixed-polynomial argument and R1855. |
| [Finding](#finding) | [C933 v10 fixed-conductor law](../../claims/Yin_C_G0933_v10.md#characters) | Uniform labels in the negative progression, parity and order of limits for comparison. |
| [Finding](#finding) | [C933 v10 product law](../../claims/Yin_C_G0933_v10.md#law) | Equations (12)–(13) and the image of the uniform zero-parity part. |
| [Finding](#finding) | [C933 v10 decision](../../claims/Yin_C_G0933_v10.md#decision-joint-character-cancellation) | Selection with R1853 and separate minimization qualification. |
| [Finding](#finding) | [C933 v9 character convention](../../claims/Yin_C_G0933_v9.md#statement) | Quadratic characters, norm and orientation of the matrix. |
| [Finding](#finding) | [C933 v9 trace grid](../../claims/Yin_C_G0933_v9.md#proof) | Complete splitting, simple transitivity, unit norm, generator and inverse sign matrix. |
| [Finding](#finding) | [C933 v9 translation](../../claims/Yin_C_G0933_v9.md#fibers) | Inverse action, augmentation and restriction of labels without the constant-signature hypothesis. |
| [Finding](#finding) | [C933 v9 original input](../../claims/Yin_C_G0933_v9.md#transfer) | Original degree and exact trace observation only. |
| [Finding](#finding) | [C933 v9 original order](../../claims/Yin_C_G0933_v9.md#support) | Exponent four, resultant transfer and eventual progression. |
| [Finding](#finding) | [C933 v9 Hensel threshold](../../claims/Yin_C_G0933_v9.md#dyadic) | Distinct valuation fractions and the strict square criterion. |
| [Finding](#finding) | [C933 v9 quadratic symbols](../../claims/Yin_C_G0933_v9.md#symbols) | Local norms, odd valuation bit and real signs. |
| [Finding](#finding) | [C933 v9 decision](../../claims/Yin_C_G0933_v9.md#decision-dyadic-signatures) | Selected field, support, symbol and translation arguments with R1848. |
| [Finding](#finding) | [C905 v2 Salem family](../../claims/Yin_C_G0905_v2.md#statement) | Only \(h=0,\ n=8\), degree, irreducibility, reciprocity, exterior root and total measure. |
| [Finding](#finding) | [C905 v2 endpoint proof](../../claims/Yin_C_G0905_v2.md#family) | Simple division at one, root count and excluded congruences. |
| [Finding](#finding) | [C905 v2 family decision](../../claims/Yin_C_G0905_v2.md#decision-primitive-profile) | Selection of the family argument with R1123. |
| [Finding](#finding) | [C345 v131 negative completion](../../claims/Yin_C_G0345_v131.md#statement) | Identification of the endpoint \(B_8\). |
| [Finding](#finding) | [C345 v131 exterior pair](../../claims/Yin_C_G0345_v131.md#minus) | Circle comparison, signs, reciprocal factors and division at eight. |
| [Finding](#finding) | [C345 v131 torsion exclusions](../../claims/Yin_C_G0345_v131.md#torsion) | Possible primitive orders and residue classes at eight. |
| [Finding](#finding) | [C345 v131 endpoint decision](../../claims/Yin_C_G0345_v131.md#decision-quadratic-chains-to-lehmer-reviewed) | Selection of the preceding two passages. |
| [Finding](#finding) | [C933 v6 exceptional orders](../../claims/Yin_C_G0933_v6.md#statement) | Only the first inequality of (2) at prime two and \(b=1\). |
| [Finding](#finding) | [C933 v6 discriminant bound](../../claims/Yin_C_G0933_v6.md#collision) | Frobenius lift, conjugate squares and disjoint derivative charges. |
| [Finding](#finding) | [C933 v6 decision](../../claims/Yin_C_G0933_v6.md#decision-one-order-trace-reconstruction) | Selection of the finite bound with R1817. |
| [Finding](#finding) | [C933 v8 power notation](../../claims/Yin_C_G0933_v8.md#statement) | Full powers and the earlier measure ceiling. |
| [Finding](#finding) | [C933 v8 trace conversion](../../claims/Yin_C_G0933_v8.md#powers) | Distinct inverse pairs, triangular integrality and measure scaling. |
| [Finding](#finding) | [C933 v8 decision](../../claims/Yin_C_G0933_v8.md#decision-selection-on-trace-labels) | Selection of the power argument with R1822. |
| [Finding](#finding) | [C147 v215 full list](../../claims/Yin_C_G0147_v215.md#statement) | Product over two preimages without the recovery hypothesis. |
| [Finding](#finding) | [C147 v215 product decision](../../claims/Yin_C_G0147_v215.md#decision-compatible-cyclic-units) | Separation of the product law from conditional recovery. |
| [Finding](#finding) | [C904 v244 coefficient map](../../claims/Yin_C_G0904_v244.md#digits) | Gain of one binary digit for arbitrary multiplicities. |
| [Finding](#finding) | [C904 v244 contraction decision](../../claims/Yin_C_G0904_v244.md#decision-frobenius-digits-adopted) | Selected contraction and review. |
| [Finding](#finding) | [C911 v1 successive powers](../../claims/Yin_C_G0911_v1.md#digits) | Equation (3) starting at exponent four and prime two. |
| [Finding](#finding) | [C911 v1 iteration decision](../../claims/Yin_C_G0911_v1.md#decision-prescribed-window) | Selected power congruence and review. |
| [Finding](#finding) | [C917 v42 full field convention](../../claims/Yin_C_G0917_v42.md#statement) | Order \(2n=N\) and valuation normalization. |
| [Finding](#finding) | [C917 v42 cyclotomic basis](../../claims/Yin_C_G0917_v42.md#field) | Eisenstein translate, integral basis, ramification and conjugation. |
| [Finding](#finding) | [C917 v42 field decision](../../claims/Yin_C_G0917_v42.md#decision-relative-logarithms) | Identification of the selected field passage only. |
| [Finding](#finding) | [C917 v49 real field convention](../../claims/Yin_C_G0917_v49.md#statement) | Half-conductor starting at four. |
| [Finding](#finding) | [C917 v49 real basis](../../claims/Yin_C_G0917_v49.md#field) | Conjugation invariants and integral trace generator. |
| [Finding](#finding) | [C917 v49 basis decision](../../claims/Yin_C_G0917_v49.md#decision-simultaneous-small-finite-divisors) | Selection with R1573. |
| [Finding](#finding) | [C910 v16 observation setting](../../claims/Yin_C_G0910_v16.md#statement) | Fixed reciprocal degree, integrality and power assumptions. |
| [Finding](#finding) | [C910 v16 observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on five free coefficients, retaining all field coordinates. |
| [Finding](#finding) | [C910 v16 primitive evaluation](../../claims/Yin_C_G0910_v16.md#rank) | One primitive orbit, no prefix and full rank at \(D>5\). |
| [Finding](#finding) | [C910 v16 rank decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection with R1668. |
| [Finding](#finding) | [TZ24 v2](../../literature/pdf/TZ24--arxiv-v2.pdf#page=1) | Direct reading of Theorem 1.1 and the preceding region, all hypotheses and the error for \(H=x/2\). |
| [Finding](#finding) | [TZ24 error](../../literature/pdf/TZ24--arxiv-v2.pdf#page=2) | Equations (1.3)–(1.4), relative normalization and asymptotic range. |
| [Finding](#finding) | [Leh33 edition](../literature/Leh33/readme.md#yin) | Source identification and mapping of printed p. 477 to PDF p. 17. |
| [Finding](#finding) | [Leh33 example](../../literature/pdf/Leh33.pdf#page=17) | Direct check of the polynomial in §13, without any optimality claim. |
| [Finding](#finding) | [Tao preliminary edition](../../literature/pdf/Tao11--author-preliminary.pdf#page=1) | Title, author and edition for attribution. |
| [Finding](#finding) | [Tao contents](../../literature/pdf/Tao11--author-preliminary.pdf#page=5) | Presence of the supplied contents and chapter structure. |
| [Finding](#finding) | [Markov bound](../../literature/pdf/Tao11--author-preliminary.pdf#page=116) | Exercise 1.4.36(vi), p. 100, for the nonnegative squared deviation. |
| [Finding](#finding) | [Summable events](../../literature/pdf/Tao11--author-preliminary.pdf#page=125) | Exercise 1.4.44, p. 109, without independence. |
| [Finding](#finding) | [Probability formulations](../../literature/pdf/Tao11--author-preliminary.pdf#page=251) | Page 235, both statements for attribution only. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Registration of TZ24 and Leh33 and missing entry for Tao's book. |
| [Finding](#finding) | [ESS02 edition](../literature/ESS02/Yin_U001.md#ess02-u001) | Theorem 1.1 on pp. 807–808 and tuple rank on p. 810. |
| [Finding](#finding) | [Unit equations](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Two fixed nonzero coefficients and a fixed finite-rank pair group in characteristic zero. |
| [Finding](#finding) | [Dirichlet units](../literature/Con26/Yin_U002.md#con26-u002) | Finite kernel and finite rank in the two number fields. |
| [Finding](#finding) | [Ordinary class group](../literature/Mil96/Yin_U003.md#mil96-u003) | Modulus one and no marked places for the finiteness input. |
| [Finding](#finding) | [Hilbert symbols](../literature/Mil96/Yin_U002.md#mil96-u002) | Quadratic local norm criterion, symmetry and global product. |
| [Finding](#finding) | [Hensel lifting](../literature/Con26e/Yin_U001.md#con26e-u001) | Theorem 9.1 for simple roots and the strict derivative test. |
| [Finding](#finding) | [Prime ideals](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Monogenic quotient, linear factors and residue degrees. |
| [Finding](#finding) | [Norm convention](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 as checked in R1855 for principal ideals and multiplicativity. |
| [Finding](#finding) | [Relative exponents](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 as checked in R1855 for degree-one ideal norms. |
| [Finding](#finding) | [Frobenius lift](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09ED in the dyadic order argument, including ramification. |
| [Finding](#finding) | [Measure-one factors](../literature/Smy08/Yin_U001.md#smy08-u001) | Scope of the Kronecker identification in the family proof. |
| [Finding](#finding) | [Total measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product with multiplicities and the p. 322 qualification. |
| [Finding](#finding) | [Fixed-field density](../literature/KW22/Yin_U001.md#kw22-u001) | Counting by conjugacy classes at fixed field only, for the v10 comparison. |
| [Finding](#finding) | [R1859](Yin_R_G1859_v1.md#finding) | Independent v15 check of the same pools, TZ24 estimate, splitting and projections. |
| [Finding](#finding) | [R1855](Yin_R_G1855_v1.md#finding) | Independent v11 argument, source interfaces, common tail, budget, signs and cost. |
| [Finding](#finding) | [R1853](Yin_R_G1853_v1.md#finding) | Independent v10 fixed-conductor law, convolution and separate cost qualification. |
| [Finding](#finding) | [R1848](Yin_R_G1848_v1.md#finding) | Independent v9 field, splitting, norm, translation, local symbols and observation. |
| [Finding](#finding) | [R1123](Yin_R_G1123_v1.md#finding) | Independent family and endpoint checks in C905 v2 only. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent negative-completion and cyclotomic checks at eight. |
| [Finding](#finding) | [R1817](Yin_R_G1817_v1.md#finding) | Finite exceptional-order argument and residue lift. |
| [Finding](#finding) | [R1822](Yin_R_G1822_v1.md#finding) | Inverse pairs, trace recurrence and full powers. |
| [Finding](#finding) | [R1816](Yin_R_G1816_v1.md#finding) | Product identity for full reciprocal conjugate lists. |
| [Finding](#finding) | [R562 v1967](Yin_R_G0562_v1967.md#finding) | Integral coefficient map and digit gain. |
| [Finding](#finding) | [R1126](Yin_R_G1126_v1.md#finding) | Iteration of the coefficient congruence. |
| [Finding](#finding) | [R1571](Yin_R_G1571_v1.md#finding) | Identification of the 12,017-byte v42 prefix and field binding. |
| [Finding](#finding) | [R1573](Yin_R_G1573_v1.md#finding) | Field and basis arguments for C917 v42 and v49 including the lowest conductor. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Observation rank and primitive trace evaluation. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected problem for context only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial domain and the two alternatives. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adopted common question only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 scope, full arithmetic observation and fixed-conductor warning. |
| [Finding](#finding) | [Sequence test](../../strategies/Yin_S_G0020.md#tower) | Comparison with the common sign data and outstanding estimate. |
