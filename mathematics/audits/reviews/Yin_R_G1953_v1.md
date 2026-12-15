---
author: Yin
---

# Independent review of the field and matrix bounds in C934 v16

<a id="finding"></a>
## Finding on the complete argument

At 2026-12-15T19:17 UTC I found [C934 v16](../../claims/Yin_C_G0934_v16.md#statement) supported in its stated scope.
The positive total logarithmic measure has a uniform gap at fixed \(B\) under (1) and expansion, or under (1) and \(F(0)=0\).
The real test (3), the matrix consequence without a cycle bound and both obstructions hold.
The estimates supply no uniform choice of the required field element on unrestricted records.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue, development summaries or author defenses.
Before inspection I verified SHA-256 `F17CE2CF1D484A10284A8FB4E77A96C889DEC632A438F9AE5C1BA3F51FFD4718` on the 15,619-byte working file, before any assessment append.
I read the assignment, applicable local rules and Task scope, then the candidate and the relevant mathematical arguments and source conventions.
The assignment singled out (4)–(9), and the supplied texts identified earlier evidence.
I formed my first findings before consulting the prior project verdicts.
I then compared the allocation, dependency decisions, review findings and bindings with the actual uses and checked further source passages.
There was no local `mathematics/erratum.md`.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Finite orders and the translated minimum

At a prime above \(p\) of ramification index \(e\) and residue degree \(f\), the local degree \(ef\) cancels the divisor \(e\) in the normalized logarithm and leaves the weight \(f\log p=\log \mathrm N\mathfrak p\) per unit of order.
Thus the finite term for \(x^{-1}\) counts the positive orders of \(x\).
The primitive reversal of \(P_x\) has leading modulus \(c(x)\).
For \(x\) itself the corresponding term is \(\log a(x)\) in the generating field.
Extension multiplies each total by \([L:\mathbb Q(x)]\) because the relative products \(ef\) over each prime sum to this degree.
Inversion preserves height by the product formula, giving (4) with both complex embeddings counted.

For \(\beta\) in \(E\) this exponent is \(r=[E:\mathbb Q(\beta)]\).
The relative norm to \(K\) instead multiplies the \([E:K]\) conjugates above each embedding of \(K\).
Norming the two integral ideals separately preserves each absolute norm by multiplication of residue degrees.
The quotient is the principal ideal of \(\gamma\).
Cancellation divides both absolute norms by the same positive integer, proving both inequalities and the strict ratio in (5) even with denominators.
For the converse choice \(\beta=\gamma\in K^\times\), one has \(E=K\) and \(r=[K:\mathbb Q(\gamma)]\), possibly greater than one.
Then (4) gives \(c(\beta)^r=C_K(\gamma)\) and \(a(\beta)^r=A_K(\gamma)\).

For a unit \(\alpha\) and any \(j\in\mathbb Z\), put \(x_j=\gamma\alpha^j\) and \(n_j=[K:\mathbb Q(x_j)]\).
The finite orders give
\[
  a(x_j)^{n_j}=A_K(\gamma)<C_K(\gamma)=c(x_j)^{n_j}\le B.
\]
At each fixed \(j\) the polynomial in (6) is the primitive reversal of \(P_{x_j}\) with sign chosen for positive leading coefficient.
Reversal preserves irreducibility because the constant term is nonzero.
The unequal endpoint moduli exclude both reciprocal signs, and the leading coefficient is \(c(x_j)\le B\).
C934 v13, Theorem 1 applies to that individual polynomial in every degree, including degree one.
The exterior sum is \(m(x_j^{-1})-\log c(x_j)\).
Each root occurs \(n_j\) times in the embedding sum over \(K\), so \(F(j)\) is \(n_j\) times this sum and retains the lower bound \(\delta(B)\) whenever positive.
This application uses neither a derivative hypothesis nor a bound on the number of exterior roots.

The positive and negative parts of the logarithms of \(\alpha\) each have total magnitude \(\mu\).
For a positive increment the increasing summands of \(F\) have combined slope at most \(\mu\), and the decreasing ones have combined slope at least \(-\mu\).
Both signs occur for \(\mu>0\), forcing divergence at both ends.
After any integer zero the first positive value at a subsequent integer therefore lies in \([\delta(B),\mu]\).
For \(\mu<\delta(B)\) every integer value is at least \(\delta(B)\), and a nearest integer loses at most \(\mu/2\), including ties.
Expansion forces \(F(0)=0\) by the embedding product.
Units of measure zero already satisfy (2), and a nonunit has at least one endpoint of modulus at least two, giving the other bound by inversion.

In an extension of \(\mathbb Q(\beta)\) of degree at most \(R\) containing \(\alpha\), the intermediate field \(E\) gives \(r\le R\).
For a Garsia number the endpoint moduli are \(1,2\), so \(B=2^R\) suffices.
The monic Eisenstein criterion at two applies to \(X^l-2\) for each \(l\ge1\).
All roots have modulus \(2^{1/l}>1\), and the absolute logarithmic height is \((\log 2)/l\).

### The determinant and the joint orbit

The product of the pairwise coprime powers \((X-\lambda)^D\) is a multiple of the characteristic polynomial.
The corresponding polynomial projections at \(S\) act as the identity on the selected kernel and zero on the others, and their sum is the identity by Cayley–Hamilton.
Nilpotence on each summand gives its exact eigenvalue multiplicity.
Commutation preserves every kernel, and a permutation by \(T\) preserves the dimension \(q\) along a cycle.

In transported bases the last \(l-1\) block rows of \(XI-T\) give \(v_i=X^{1-i}v_1\) in the homogeneous elimination.
Their determinant factor \(X^{(l-1)q}\) cancels exactly the power in \(\det(XI_q-X^{1-l}A)\).
This proves (7) as a polynomial identity, including repeated eigenvalues, with the single block giving \(l=1\) directly.
The return maps on different starting spaces are conjugate by powers of \(T\).
Galois conjugation permutes the cycles and transports their return spectra with multiplicities because both \(S\) and \(T\) are rational.

Each cycle contributes \(q\) copies of its product \(\beta\), so the product of their moduli over the full multiset is \(|\det S|\).
All conjugates of each \(\beta\) are strictly expanding algebraic integers.
Among the distinct conjugates of a fixed pair, each embedding of \(\mathbb Q(\beta)\) occurs \([\mathbb Q(\alpha,\beta):\mathbb Q(\beta)]\) times, since the joint image determines the embedding of the compositum.
The product of the second moduli in this orbit is therefore \(c(\beta)^r\le|\det S|\), with all omitted factors greater than one and \(a(\beta)=1<c(\beta)\).
A nonzero \(\alpha\) contributes \(l\) roots of modulus \(|\alpha|^{1/l}\) per occurrence, giving exactly \(\log^+|\alpha|\) in total.
If the sum is positive, an exterior \(\alpha\) occurs with its full conjugacy class and is a unit by integrality of \(T^l\) and \(T^{-l}\).
That class alone contributes at least \(m(\alpha)\ge b(B)\).
No diagonalizability or common upper bound on \(l\) entered this argument.

### The two obstructions

By (5) the integral numerator ideal in \(K\) has norm in \((1,B]\).
Any prime divisor has norm at most \(B\).
Taking all rational primes \(p\le B\) and cutoff \(B\) in C916 v15 excludes such a divisor, since the residue of the generating unit would lie in a field of degree at most \(B\).
This needs no assertion that the generator gives the full ring of integers.
In the Lehmer family each tested nonzero residue \(\xi\) gives \(L(\xi^M)=L(1)=-1\).
The positive radical has relative degree \(M\) by C901 v413, so the substitution is irreducible and all the roots above each seed root retain its total logarithmic contribution.
In the plastic-limit family division by a degree-six polynomial leaves multiplicity at least \(p^{v_p(N)}-6>0\) at every tested nonzero residue of \(z^N-1\), even at two and five.
The displayed identity in C916 v15 then gives \((F_n/B)(\xi)=\xi^{-3}\) in its notation.
The unique dominant conjugate of the Salem number forces relative degree one over every positive power.
The first family has fixed positive logarithmic measure and the second tends to \(\log\theta>0\).

For the second obstruction, reciprocity gives an automorphism since \(\alpha^{-1}\) is conjugate and generates \(K\).
Nontorsion makes it nontrivial, and the quadratic over the trace field proves \([K:K_0]=2\).
For \(z=ue^{i\vartheta}\) with \(u>0\), the imaginary part of \(z+z^{-1}\) is \((u-u^{-1})\sin\vartheta\).
The two extensions of every embedding give exactly the claimed fraction \(s\).

The product \(w\) lies in \(K_0^\times\) and its absolute norm from \(K\) is the square of the ratio in (5), excluding \(w^2=1\).
The positive part of each sum of two finite orders is bounded by the sum of their positive parts.
The involution preserves prime norms, giving \(\log C_K(w)\le2\log B\).
Pairing \(\sigma\) with \(\sigma\circ\iota\) cancels the real shifts before taking the negative part, and the separate negative parts sum to \(2F(t)\) over all embeddings.
This gives (9) in degree \(d\) for every real \(t\), with no algebraic real power required.

At real places the maximum of \(|x^k(x^2-1)|/\max(1,|x|)^{2k+2}\) is
\(\frac{2}{k+2}(k/(k+2))^{k/2}\), by substituting the smaller of the modulus and its inverse.
Complex embeddings cost at most two each, and the ultrametric bound uses \(\max(1,|w|_v)^{2k+2}\) with constant one, including at denominator primes.
The product formula for the nonzero \(w^k(w^2-1)\), divided in logarithms by \([K_0:\mathbb Q]\), gives
\[
  0\le \log 2-s\log(k+2)+(2k+2)h(w).
\]
Using (9) and taking the infimum gives exactly (8).
For bounded \(B,\inf F\), the added term with \(k=\lfloor\sqrt d\rfloor\) is \(O(d^{-1/2})\) while \(\log(k+2)\) diverges, forcing \(s\to0\).
If \(K_0\) is totally real then \(w\overline w=w^2\ne1\).
In the corrected Schinzel estimate for \(X-w\), clearing the denominator in the height leaves both coprime ideal norms with exponent \((1-1/\sqrt5)/2>0\).
Thus \(h(w)\ge\frac12\log((1+\sqrt5)/2)\) also for nonintegral \(w\).
Combining with (9) gives the stated factor \(d/4\), including for Salem trace fields.
Neither signature estimate requires (6).

### Dependence on earlier results and scope of the conclusion

I checked the argument for the exterior dichotomy in v13 and compared it with R1951.
The bounded pair height is \(m(D)\le\log B+1\) when \(0<e(D)\le1\), since \(D\) and its reversal have equal modulus on the circle and are coprime here.
In C147 v199 the entropy deficit gives two distinct inputs and the restored coefficient error is less than the first possible nonzero coefficient after common analytic division.
This gives a short presentation even before cancellation.
The bounded character at a nontorsion common root restricts both original forms through a primitive quotient of smaller rank.
The finite branching leaves only a shared monomial and a cyclotomic gcd at termination.
Removing signed contents preserves the primitive leading coefficients, the additional step needed beyond the monic conclusion of C147 v154.
For bounded length, stabilizing the integer relations gives a fixed Laurent polynomial and specialization vectors escaping all bounded relations.
If positive exterior sums tended to zero, Lawton's limit would give exactly the logarithm of the exposed leading modulus.
For any one retained vector the twisted means average to this value and are all at least this large.
An exterior zero would persist on an open set by strict disk comparison, a contradiction.
This uses no uniformity of the disk in the vector.
The cutoff at one covers the remaining exterior sums.

The pre-assessment texts of C934 v13, C933 v4, C933 v35 and C910 v16 reproduce the digests in R1951, R1818, R1890 and R1668 respectively.
For C147 v199 the current full digest agrees with R1938.
I checked the present argument through the collision and used R1473 for comparison only, preserving the earlier candidate digest qualification in R1951.
I used C933 v4 for extension weights alone and C933 v35 for strict records alone.
Neither use depends on the higher \(abc\) estimates elsewhere in those proofs.

For \(d=2g\) the last power-basis column is the negative coefficient vector below the monic term.
Its linear part has trivial kernel on the \(g\) free reciprocal coefficients, so its rank is \(g\).
This concerns the full input before forming a scalar ideal norm.
At each bounded degree the coefficient bounds at \(M\le2\) give attainment, so failure of the unrestricted gap would give infinitely many strict decreases tending to zero.
Eventually the minimizers are irreducible units by the endpoint bounds, removal of zero roots and additivity.
For every fixed \(B\), (3) then excludes every \(\gamma\) with absolute norm greater than one, \(C_K(\gamma)\le B\) and \(F(0)=0\) on the tail.
The exact negation of the proposal that some fixed \(B\) works for every record in a specified class is that for every integer \(B\ge2\) there exists a record in that class admitting no such \(\gamma\).
That negation alone imposes no decay of the measures and does not refute G0001.

### Source checks

I found adequate source support at the scopes below.
I checked the finite height formula in Smy08, the ideal norms in Sutherland, the definition in [Brunotte, p. 1](https://math.colgate.edu/~integers/a3num/a3num.pdf#page=1) and the matrix annihilation statement in the Stacks Project.
For the named elementary inputs in v16, the precise references below identify the monic Eisenstein criterion, Cayley–Hamilton and polynomial Bézout.
I reused the recorded source inspections for the other statements, including the 1975 correction to Schinzel's exponents.
I accepted the reported catalogue exhaustion only through degree ten for the Lehmer radical example.
I did not repeat the enumeration or audit the original external proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Field bound and real test](../../claims/Yin_C_G0934_v16.md#statement) | All hypotheses, normalizations, (1)–(3), the Garsia consequence and example, and the stated range of both obstructions. [Bru11, Integers 11B, A3, p. 1](https://math.colgate.edu/~integers/a3num/a3num.pdf#page=1) for the real expanding algebraic integer of absolute norm two, definition only. |
| [Finding](#finding) | [Finite terms](../../claims/Yin_C_G0934_v16.md#norm) | All identities in (4), inversion, extension degrees, principal ideals, relative norms and cancellation in (5). |
| [Finding](#finding) | [Integer translates](../../claims/Yin_C_G0934_v16.md#proof) | Primitive reciprocals, proper subfields, (6), the first positive value, rounding, nonunits and the converse choice of generator. |
| [Finding](#finding) | [Matrix consequence](../../claims/Yin_C_G0934_v16.md#matrix) | Generalized eigenspaces, (7), joint conjugates, determinant budget, unbounded cycle lengths and the positive measure alternative. |
| [Finding](#finding) | [Obstructions](../../claims/Yin_C_G0934_v16.md#limitations) | Both residue examples, trace fraction, (8)–(9), all real shifts, nonintegral generators, asymptotics and the totally real bound. |
| [Finding](#finding) | [Scope and sources](../../claims/Yin_C_G0934_v16.md#origin) | Actual inputs, attribution, full rank, strict records and the quantifiers for failure of the transfer. |
| [Finding](#finding) | [Selection in v13](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Adoption of Theorem 1 and the proof covered by R1951, independent of the open uniform transfer. |
| [Finding](#finding) | [Exterior dichotomy](../../claims/Yin_C_G0934_v13.md#statement) | Equation (1) for primitive nonreciprocal irreducibles with nonzero constant term and positive leading coefficient at most the fixed bound. |
| [Finding](#finding) | [Short multiples](../../claims/Yin_C_G0934_v13.md#proof) | Descent on the pair, common multiplicities and preservation of nonmonic leading coefficients in (5). |
| [Finding](#finding) | [Limiting leading coefficient](../../claims/Yin_C_G0934_v13.md#face) | Separation (6) by stabilization, specialization, twisted integrals and persistence of an exterior root in the argument for (7). |
| [Finding](#finding) | [Reversal and cutoff](../../claims/Yin_C_G0934_v13.md#gap) | Coprimality, pair height and the uniform choice of the gap for all exterior sums. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent coverage of Theorem 1, its actual inputs, the earlier digest qualification and the catalogue check through degree ten. |
| [Finding](#finding) | [Height normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, total measure, leading term, complex weights, finite valuations and inversion. |
| [Finding](#finding) | [Smy08](../../literature/pdf/Smy08.pdf#page=2) | Printed p. 323, (3)–(5) in arXiv:math/0701397v2, with local degree weights and division by absolute degree. |
| [Finding](#finding) | [Selection in C933 v4](../../claims/Yin_C_G0933_v4.md#decision-common-powers-of-conjugates) | Selection of the extension calculation and R1818 only. |
| [Finding](#finding) | [Extension weights](../../claims/Yin_C_G0933_v4.md#weights) | Integer orders, residue degrees, summation over all primes and inverse height before the external inequality. |
| [Finding](#finding) | [R1818](Yin_R_G1818_v1.md#finding) | Independent coverage of the ideal weights and Sutherland formulas only. |
| [Finding](#finding) | [Degree formula](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8 for all primes of a finite separable extension over a localized ring of integers. |
| [Finding](#finding) | [Sutherland on fractional ideals](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, 27 September 2021, Propositions 6.6 and 6.7 for principal ideals, multiplication and quotients. |
| [Finding](#finding) | [Sutherland on primes](../../literature/pdf/Sut21c.pdf#page=5) | Theorem 6.10 and Corollary 6.11 for prime norms, residue degrees and extension. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad, Theorem 4.1, pp. 3–4, monic form at two with constant term minus two. |
| [Finding](#finding) | [Cayley–Hamilton](../../literature/pdf/The26b--algebra-20261002.pdf#page=32) | Commutative Algebra, revision ed88ff78, Lemma 16.1, Tag 00DX, characteristic polynomial over the algebraic closure. |
| [Finding](#finding) | [Polynomial Bézout](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 over a field for projections and univariate coprimality. |
| [Finding](#finding) | [Corrected Schinzel theorem](../literature/Sch73/Yin_U001.md#theorem-2) | The first case on pp. 385–386, conjugate reversal and the corrected exponents in the 1975 corrigenda, p. 331. |
| [Finding](#finding) | [Linear specialization](../literature/Sch73/Yin_U001.md#linear-height) | Nonzero totally real element with square different from one, fractional content and both ideal norms. |
| [Finding](#finding) | [Selection in C916 v15](../../claims/Yin_C_G0916_v15.md#decision-simultaneous-residue-degrees) | Both residue examples with the sieve and the selected independent finding. |
| [Finding](#finding) | [Residue fields](../../claims/Yin_C_G0916_v15.md#sieve) | Finite lists with cutoff B at every rational prime at most B and the implication for absolute ideal norms. |
| [Finding](#finding) | [Lehmer family](../../claims/Yin_C_G0916_v15.md#lehmer) | Irreducible radical substitutions, fixed positive measure and simultaneous exclusions. |
| [Finding](#finding) | [Salem family](../../claims/Yin_C_G0916_v15.md#plastic) | Progression, multiplicity after division, degree at every positive power and positive limit. |
| [Finding](#finding) | [R1228](Yin_R_G1228_v1.md#finding) | Independent evidence for the two families and local degrees, without reliance on the least-degree classification. |
| [Finding](#finding) | [Degree-ten seed](../../claims/Yin_C_G0901_v377.md#statement) | Identification of the polynomial and positive exterior root in the record comparison. |
| [Finding](#finding) | [Degree-ten minimum](../../claims/Yin_C_G0901_v377.md#records) | Reported coverage, cutoff and uniqueness of the exterior conjugate for the degree-ten seed. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent degree-ten catalogue comparison and its external exhaustion boundary. |
| [Finding](#finding) | [Catalogue](../literature/Mos26/readme.md#complete-small-cores) | Reported scope of the May 2026 list restricted here to degree at most ten. |
| [Finding](#finding) | [Degree range](../literature/MRW08/Yin_U001.md#mrw08-u001) | Theorem 1 and the reported enumeration range in the November 2007 author manuscript. |
| [Finding](#finding) | [Positive radicals](../../claims/Yin_C_G0901_v413.md#powers) | Relative norm up to a sign and equality of the relative degree with the root exponent. |
| [Finding](#finding) | [R562 v1530](Yin_R_G0562_v1530.md#finding) | Independent radical degree check for the degree-ten seed only. |
| [Finding](#finding) | [Negative completions](../../claims/Yin_C_G0345_v131.md#minus) | Single exterior root, inverse pairing, monotonicity and limit at the plastic number. |
| [Finding](#finding) | [R562 v131](Yin_R_G0562_v131.md#quadratic-chains-to-lehmer) | Independent count and convergence for the negative completions. |
| [Finding](#finding) | [Selection in C910 v16](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Actual observation convention and independent review selected for that version. |
| [Finding](#finding) | [Reciprocal inputs](../../claims/Yin_C_G0910_v16.md#statement) | Fixed monic degree twice the half-degree and the power-preserving setting. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine observations on the free coefficient space before scalar compression. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation space and the distinction between full and deficient rank. |
| [Finding](#finding) | [Selection in C933 v35](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Strict record argument and R1890 only. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Attainment in (9), all integer competitors, strict decreases, reciprocal units and preservation of degree. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction alone. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict subplastic threshold for the reciprocal tail of the records. |
| [Finding](#finding) | [Earlier comparison](../../claims/Yin_C_G0934_v4.md#statement) | Different positive moment hypothesis for the earlier crossing argument, comparison only. |
| [Finding](#finding) | [Earlier crossing](../../claims/Yin_C_G0934_v4.md#crossing) | The index in the averaged moment argument, with no transfer of its conclusion to (6). |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Bound (2) for arbitrary nonzero integer pairs of bounded height, with no restriction on degrees. |
| [Finding](#finding) | [Analytic division](../../claims/Yin_C_G0147_v199.md#separation) | Disk bounds, energy and separation by the first nonzero integer coefficient. |
| [Finding](#finding) | [Digit estimates](../../claims/Yin_C_G0147_v199.md#entropy) | Both moment bounds, rounding and the order of the parameter choices. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Uniform cardinality, disjoint bands and the cutoff for the discarded terms. |
| [Finding](#finding) | [Exact relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, tail restoration and the two nonzero polynomials. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Comparison of the mathematics of the pair estimate through (7) and the collision, without assuming identical historical bytes. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Current C147 v199 digest and direct independent check through the exact relation. |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Through the terminal residuals and common torsion factors, retaining the monic restriction of the older conclusion. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent coverage of that common-factor argument at its original scope. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components with trivial torsion twists, including the dimension hypothesis. |
| [Finding](#finding) | [Lattice restriction](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, preservation of specialization and finite branching in decreasing rank. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent inspection of geometric coprimality and the integral quotient. |
| [Finding](#finding) | [BMZ07 scope](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Published pp. 2 and 20–21, field of definition, character bound and unrestricted untwisted point. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Integrality and irreducibility for the monic common factor with its multiplicities. |
| [Finding](#finding) | [Torus means](../literature/Den09/Yin_U001.md#mahler-measure) | Logarithmic integrability, normalized measure and roots on the circle. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for the fixed Laurent polynomial as the shortest nonzero integer relation tends to infinity. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicities for exterior persistence and the Salem count. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active task and original scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and total measure, for scope comparison only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted alternative for all nonzero integer polynomials, without a completion finding. |
| [Finding](#finding) | [Research context](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 allocation on exterior separation, trace obstruction and the full coefficient requirement. |
