---
author: Yin
---

# Independent review of prescribed exterior factors under cyclotomic padding

<a id="finding"></a>
## Finding on C934 v18

At 2026-12-15T19:48 UTC I found the full [statement and argument](../../claims/Yin_C_G0934_v18.md#statement) mathematically supported at the stated scope.
For each admissible fixed \(D\) an effectively computable finite set generates the hull, and the test for a rational direction is exact.
For the degree-ten input the least linear cost is six, and the least number of copies realizing \(6z-7\) at \(t=0\) is \(13481789\).
The proof gives neither a uniform supply of bounded-cost factors on strict records nor a resolution of Lehmer's problem.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, proposer discussion or defense.
I received the fixed path, digest, scope and requested checks and verified SHA-256 `0EAAE63F668FEE3198059C0D95EEAD048E20AB436F3D0FC83779C3A6BFD72B27` before inspecting the 30,916-byte working file, prior to any assessment append.
I read the applicable rules and Task scope, the candidate, the mathematical inputs and the relevant source passages.
The candidate identifies earlier reviews and their intended uses.
A status row for the unrelated comparison in C147 v180 was visible with its text.
I formed my own first findings on v18, including the arithmetic checks, before opening those reviews and comparing their evidence, bindings and selected decisions.
No local erratum file was present.
This is a mathematical review without proof-assistant verification or a Claim or Task decision.

### Real span, interior and effectivity

Irreducibility and the exterior root exclude zero.
An inverse pair would force proportionality to the reversal and then proportionality factor \(\pm1\), also excluding circle roots by conjugation.
Thus the \(x_i\) are distinct nonzero nodes inside the disk, even across the two choices of sign.
The conjugation conditions leave one real coordinate per real root and two per nonreal pair, giving dimension \(n\).
The two real roots of \(z^2-z-1\) lie on opposite sides of the circle, so injectivity of each embedding rules out a field element for that limit tuple.

The exterior geometric expansion has constant one and positive powers of \(\zeta/z_i\).
The interior expansion has no constant and the opposite sign on powers of \(z_i/\zeta\).
Inversion of the primitive orbit and finite divisor inversion give (3), including \(m=1\).
Bounding the divisor sum by \(\sum_{a=1}^k a\) gives the sum \(q/(1-q)^3\) before division by \(\varphi(m)\).
The prime-power product for \(\varphi(m)^2/m\) has at most one factor below one, equal to \(1/2\), and the empty product is one.
Thus (4) holds at each order and forces convergence as \(m\to\infty\).

The full-grid identity uses \(\sum_{m\mid a}\varphi(m)=a\) also for the subtracted vector.
For (5) the absolute double sum is at most \(q^a/(1-q^a)^2\), so grouping by \(k\) leaves just \(k=1\).
All finite sums belong to the same closed real span.
Factoring \(s_i x_i\) out of each row leaves evaluation at distinct complex nodes of polynomials of degree below \(n\).
The kernel over \(\mathbb C\) is zero, hence the \(n\) columns in \(V\) give a real basis.
Equal moduli cause no degeneracy.

The prime substitution in (6) has the two stated orbits with no repeated root.
The factor \(\ell-1\) comes from the ratio of the two totients, and centering commutes with the substitution since powering preserves the side of the circle.
The geometric remainder multiplied by \(\ell\) tends to zero.
After \(T^{-1}\) and averaging, each coordinate of \((\ell-1)u\) differs from \(1/n\) by at most \(1/(2n)\).
This gives the two bounds on \(u_i\).
For the proposed cube one has \(a_0\ge(15/16)/(11/8)=15/22\) and \(a_0u_i\ge\eta\).
The weights sum to one and reconstruct \(y\).
The negative vertex is itself an average of actual centered generators.
Thus the radius \(\eta/L\) in the original coordinates and (4) give (7) and interior in all of \(V\), without passing to a closed hull.

The algebraic procedure in v15 permits enumeration of real and imaginary parts with exact equality, including dependent coordinates.
An annihilator with its zero power removed separates nonzero values from zero, with a constant remainder allowing only zero.
Root counting with multiplicity terminates, and rank, inverse row sums, a rational \(q\) and a rational upper bound \(L\) are decidable.
Spanning ensures the column scan terminates, and exponential decay and unbounded primes ensure the prime search terminates.
No complexity or uniform cutoff in the leading coefficient follows.

### Interpolation, certificates and fixed repetitions

Different reversal behavior excludes a common factor with \(P\), and exteriority excludes each cyclotomic factor.
Neither \(H\) nor \(G\) vanishes at any \(z_i\).
Reciprocity up to sign, \(m(H)=r m(P)>0\) and the root-sum bound \(rd+\deg C=N\) meet v13's hypotheses even at equality.
The leading coefficient \(N+t[z^{N-1}]H\) cannot vanish.
For rational \(t\), a pole at any embedding forces \(\beta=1/t\) and thus the linear case, with numerator \(tNH(\beta)\ne0\).
Off the poles the minimal polynomial test and logarithmic differentiation give (8) with the actual degrees as weights.
Reduction to the finite hull preserves the coefficient of \(v_P\).

The circle equation gives center \(c\) and radius \(b\) as stated.
For real \(t\), \(|R^2-tz_i|=R|z_i-t|\).
Using \(|1-tz_i|\le1+\rho R\) and \(1-t^2\ge1-\rho^2\) gives the ratio bound in (9).
Subtracting \(b\) leaves the positive lower bound there, and convexity gives the upper bound with the same \(\lambda\).
This forces positive weight on \(P\) in every representation, including after any support reduction.
At \(h_t=v_P\), any remaining positive total weight would express that exterior point as a cyclotomic average.
This verifies the empty-padding case and its converse.

Evaluation at the distinct \(z_i\) makes the power basis a real basis of \(V\).
All rational nonpole data have rational coordinates by polynomial division and inversion modulo \(D\).
An occupied column relation sums to zero, so the minimum-ratio subtraction preserves feasibility and removes at least one column.
A minimal support therefore has at most \(n+1\) columns including \(P\), and an invertible minor gives rational weights.
Clearing denominators after division by \(d,\varphi(m)\) yields \(N=M\), positive integral \(r\) and nonnegative integral exponents.
Monic division by \(G\) preserves the content of \(a_0 G U_t\) by Gauss's lemma.
Primitivity then gives \(D^j\mid Q\) over the integers and \(c(D)^j\mid\operatorname{lc}Q\).
At a nonpole, infeasibility puts the target outside the compact convex hull of all \(B+1\) columns in power coordinates.
The one-sided derivative at its closest point gives the sign in (10) with margin at least the squared distance.
Finiteness preserves strictness under rational approximation, so enumeration terminates after infeasibility is decided.

For variable real \(t\), evaluation diagonalizes multiplication by \(\beta\).
The adjugate times \(tZe\) and the augmented constant numerator \(\Delta\) have degree at most \(n\).
Full affine dimension permits zero-weight extensions to bases containing \(P\).
The signs of the resulting quotients cover every feasible support, allowing identically zero numerators and deleting all determinant zeros.
Cutting also at algebraic endpoints leaves open intervals searchable by rational density and isolated algebraic points testable by rational roots after clearing denominators and treating zero separately.
This includes \(\rho=0\).
For arbitrary real cutoffs the comparison qualification is necessary.

For fixed \(r\), substituting \(rd/N\) into (9) gives exactly (11), independently of the reduction of support.
A bound below \(rd\) excludes a witness, and equality allows only \(C=1\).
The nonnegative integral degree budget bounds each exponent and totient separately, hence every order by \(2J_0^2\).
The final equation is linear over \(K\) and simultaneous vanishing of both coefficients would imply \(NH(\beta)=0\).
The zero-slope case fails and the remaining quotient has an exact rationality and range test.
This avoids assuming that clearing weights preserves the prescribed repetition count.

### Linear factors and the least number of copies

I recomputed the displayed finite identities by integer, rational and modular arithmetic in memory.
The real section of the disk is the interval with endpoints given by orders one and two, interchanged for negative \(\beta\).
The trace expansion gives the displayed \(P\), with \(S\) taking values \(-1,3/32,-1,3,-1\) at \(-2,-3/2,-1,0,1\).
The signs \(P(1)=-1\) and \(5^{10}P(6/5)=6762031\) supply the exterior root.
Over \(\mathbb F_2\) both linear evaluations of \(S\) equal one and the remainder modulo the only irreducible quadratic is \(y\).
A reducible quintic would have a factor of degree at most two.
The quadratic over the real trace field has negative discriminant and each of its roots recovers the trace, giving degree ten.

Expanding \(\epsilon S(\epsilon(u+2))\) reproduces both coefficient lists.
With positive denominator, comparison to the two endpoints uses \((x+1)^2/x=u+4\) and \((x-1)^2/x=u\).
I obtained both first lists in the text, the second minus list \((5,48,93,54,9)\) and the displayed second plus polynomial.
The last takes value \(26891/810000\) at \(1/30\) and increases thereafter.
This excludes every negative exterior rational and every positive one at least \(6/5\), including equality.
In lowest terms only \(7/6\) remains through cost six.

I obtained \(-13481789\) and \(217822996\) for the scaled value and derivative at \(7/6\).
The logarithmic derivatives cancel for the exhibited \(p_0\) copies and \(k\) copies of \(z-1\).
For \(-1<t<6/7\) the decreasing branch from \(7/13\) down to \(-\infty\) reaches \(v_P\) at \(217822996/276596477\), with the endpoint attained unpadded.
On the other side of the pole \(h_t>7\).
This gives exactly the claimed rational directions.

At zero the positive lower endpoint gives (12).
For \(1\le r<p_0\), \(\gcd(p_0,42k)=1\) leaves a denominator prime, which must divide some occupied cyclotomic value locally.
I checked \(6a-7=p_0\), \(h=4\cdot379\cdot8893\), trial divisors through \(19,94\) for the odd factors and the residues \(1,13481788,9670980,1837519\) at the four listed exponents modulo \(p_0\).
The last three residues minus one each have gcd one with \(p_0\).
Thus the order modulo every possible surviving prime divides \(h\) and no maximal proper divisor, forcing \(h\) without presuming primality of \(p_0\).

The greatest occupied order \(s\) need only satisfy \(s\ge h\), giving \(\varphi(s)\ge\sqrt{h/2}>2500\).
Monicity and the constant term exclude \(2,3,7\) from \(A_s\).
At \(\ell\nmid s\) dividing \(A_s\), separability gives exact order \(s\), unit derivative and no lower-order denominator.
Multiplying (12) by \(p_0\) therefore forces the full valuation into \(p_0 k_s\).
At \(\ell\mid s\) dividing \(A_s\), the \(\ell\)-th root of one in the residue field is one.
The geometric quotient has valuation exactly one by expansion modulo \(\ell^2\) for odd \(\ell\), and its other factors are integral there.
This proves (13).
Since \(13k=2831698948\), the upper bound is below \(2p_0(3\cdot10^9)^2<10^{27}\).
The primitive real-part sum \(\mu(s)\le1\) forces at least \((\varphi(s)-2)/3>40\) factors of modulus at least \(\sqrt{43}>6\), with all others at least one.
Conjugate pairing gives \(A_s>6^{40}>10^{27}\).
The contradiction proves minimality for arbitrary padding and in particular rules out the doubled input of v17 for this prescribed factor.
That comparison uses only the explicit copy count in v17.

### Recovery and quantifiers

With \(J\) squarefree, formal division by \(P^{r-1}C/J\) yields the indicated linear expression since \(JC'/C\) is polynomial.
The reversal sign after division is \(J(0)\), and elimination at grade \(d+\deg J-1\) gives the nonzero scalar \((a_0^2-b_0^2)N/u_0\) times \(PJ\).
Monic normalization and division by known \(J\) recover the entire input.
Before content removal the fixed grade and formal divisor still give a linear left inverse on the image when the top coefficient drops or the actual gcd increases.
The map therefore has rank \(g\) on the \(g\) disjoint reciprocal coefficient directions.
Only the space and rank convention of C910 v16 enter here, so no hypothesis about the degree of powers is required for this calculation.
No rank or recovery assertion is needed or established for the single value \(v_P\), the selected factor or its cost.

At each bounded degree the coefficient bounds \(2\binom ji\) at \(M\le2\) ensure attainment.
At a strict improvement through \(1/5\), lower-degree positive factors and removable zeros are excluded, both extreme coefficients have modulus one and Smyth's strict threshold gives reciprocity.
There are no fixed roots of inversion and the trace bound follows from \(e^{m(P)}-1<1\) and integrality.
The v13 exterior factors are nonreciprocal and \(e(PJ)=m(P)\), so (2) characterizes the repeated minimum test and its success gives \(\delta(K_0)(1-\rho)/(1+\rho)\) as a lower bound.
Choosing the least degree attaining the bounded-degree minimum would extend a uniform success estimate to arbitrary integer inputs with positive total log measure, retaining the cutoff \(1/5\).
The exact negation of uniform success requires, for every \(0\le\rho<1\) and integer \(K_0\ge1\), one record excluding every admissible \(D\) with \(c(D)\le K_0\) and every rational \(|t|\le\rho\) by a pole or (10).
For the negation of the combined assertion the same record must also satisfy \(W_{\mathrm{last}}(P)>K_0\).
Neither failure forces measures tending to zero.
There is no degree cutoff from \(c(D)\) here and no conclusion about the minimum cost among higher-degree factors.

### Source completeness and prior evidence

I verified the cited attributions at their stated scopes.
BV04 §2.5.1 starts with weak separation on p. 46.
The attained positive-distance construction on pp. 48–49 differentiates squared distance along a segment, and Example 2.20 on p. 49 gives strict separation of an exterior point from a closed convex set.
The compact finite hull and singleton satisfy the stronger construction's hypotheses.
The rational approximation in (10) is local to v18.
In [Ber15, Appendix B, p. 472](https://www.mit.edu/~dimitrib/Appendix_B__NEW_ALG.pdf#page=6), Proposition 1.2.1(a) applies to the nonzero augmented vector and (b) gives the convex count in the original dimension.
The [author's book description](https://web.mit.edu/dimitrib/www/Convex_Alg_Chapters.html) and the appendix identify this as a statement without proof.
The support reduction and separation are both proved in v18.

I checked Bel17 Lemmas 12 and 15 and the interior expansion in the proof of Theorem 16 directly.
Lemma 12 applies to an integer representative only in the prime-to-order case used here.
The direct derivative handles order one separately from Theorem 16.
I compared [TH11, arXiv v1, pp. 3–4](https://arxiv.org/pdf/1009.5281v1#page=3) and [the journal text, pp. 8–9](https://emis.de/ft/40430#page=4).
In §2.3, (9) and (12) agree with (3) after the stated substitutions.
The expansion (10)–(11) there concerns one fixed modulus and has no convexity requirement.
The Nat26 interpolation statement allows distinct complex nodes.
I used the remaining source inspections at statement and applicability depth without re-auditing external proofs or making a priority claim.

I matched the pre-assessment bytes of C934 v13 and v15, C910 v16 and C933 v35 to the digests in R1951, R1954, R1668 and R1890 respectively.
I checked the interfaces and used R1951's independent coverage of the v13 exterior gap and polar estimates, including the underlying height, specialization and analytic inputs.
I did not repeat those upstream reviews or use a catalogue identification of the example.
The other reviews below supply only the stated scopes.
I also checked the totient bound directly.
The C147 comparisons and the v17 construction supply no premise for the finite hull or the minimum.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0934_v18.md#statement) | All hypotheses, the space of embeddings, (1)–(2), poles, witness and decision claims, costs and example. |
| [Finding](#finding) | [Limit](../../claims/Yin_C_G0934_v18.md#estimate) | Both geometric expansions, primitive sums, order one, totients and the uniform estimate in (3)–(4). |
| [Finding](#finding) | [Real span](../../claims/Yin_C_G0934_v18.md#span) | Complete grids, absolute rearrangement in (5), closed real span and independence at distinct complex nodes. |
| [Finding](#finding) | [Finite cutoff](../../claims/Yin_C_G0934_v18.md#cutoff) | Effective rank search, prime substitution, scaled average, simplex coefficients, genuine interior and (6)–(7). |
| [Finding](#finding) | [Exterior disk](../../claims/Yin_C_G0934_v18.md#interpolation) | Coprimality, degree, every embedding, pole exclusion, (8)–(9), forced positive weight and pure repetition. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0934_v18.md#realization) | Power coordinates, support reduction, multiplicities, primitive content, strict rational alternative (10) and termination. |
| [Finding](#finding) | [Variable direction](../../claims/Yin_C_G0934_v18.md#directions) | Common determinant, degrees, completed bases, all sign cells, isolated points, endpoint and rationality tests. |
| [Finding](#finding) | [Fixed repetitions](../../claims/Yin_C_G0934_v18.md#fixed) | Bound (11), integer order and multiplicity budgets, empty product and the exact field equation. |
| [Finding](#finding) | [Linear factors](../../claims/Yin_C_G0934_v18.md#linear) | Interval, trace polynomial, irreducibility, both sign calculations, least cost, witness and complete rational direction range. |
| [Finding](#finding) | [Minimum copies](../../claims/Yin_C_G0934_v18.md#multiplicity) | All of (12)–(13), modular certificate, both valuation cases, contradictory bounds and the doubled input. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0934_v18.md#recovery) | Fixed-grade inverse, rank, record class, exact repeated test, conditional transfer, both negations and missing uniformity. |
| [Finding](#finding) | [Sources and comparisons](../../claims/Yin_C_G0934_v18.md#origin) | Attribution, dependency roles, comparison scopes and limits of the search claim. |
| [Finding](#finding) | [Exterior gap](../../claims/Yin_C_G0934_v13.md#statement) | Exterior sum, primitive convention, nonzero constant term and positive constant at fixed cost in Theorem 1. |
| [Finding](#finding) | [Polar theorem](../../claims/Yin_C_G0934_v13.md#polar) | Normalization, hypotheses, degree, exclusion of reciprocal exterior factors and (2)–(4). |
| [Finding](#finding) | [Short presentations](../../claims/Yin_C_G0934_v13.md#proof) | Role of (5), specialization and primitive nonmonic normalization in the reused theorem. |
| [Finding](#finding) | [Leading term](../../claims/Yin_C_G0934_v13.md#face) | Role of (6)–(7), fixed leading modulus and the twist argument in the reused gap. |
| [Finding](#finding) | [Gap specialization](../../claims/Yin_C_G0934_v13.md#gap) | Reversal pair, bounded height and the positive dichotomy for the selected factor. |
| [Finding](#finding) | [Polar proof](../../claims/Yin_C_G0934_v13.md#harmonicity) | Multiplicity removal, reversal signs, degree, positivity, harmonic bound and coprimality in (8)–(10). |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0934_v13.md#valuations) | Content of the undivided polynomial, monic division, Gauss's lemma and factor powers in (11). |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0934_v13.md#records) | Exact class, trace bound and (12)–(13) for arbitrary repetitions and padding. |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0934_v13.md#recovery) | Formula (14), linear left inverse with formal divisor, scalar and grade on perturbations. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0934_v13.md#transfer) | Repeated and stopped minima, quantifiers and conditional passage (18)–(20) to all degrees. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0934_v13.md#calibration) | Polynomial, trace identity, root intervals and positive measure only. |
| [Finding](#finding) | [Strict polar direction](../../claims/Yin_C_G0934_v13.md#direction) | Unpadded rational direction and scaled evaluations at 7/6. |
| [Finding](#finding) | [v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selection of the preceding interfaces and R1951. |
| [Finding](#finding) | [Algebraic arithmetic](../../claims/Yin_C_G0934_v15.md#decisions) | Root enumeration, annihilators, equality and sign tests including repeated roots. |
| [Finding](#finding) | [v15 selection](../../claims/Yin_C_G0934_v15.md#decision-projected-angles) | Selection of the exact comparison procedure and R1954 only. |
| [Finding](#finding) | [Rank hypotheses](../../claims/Yin_C_G0910_v16.md#statement) | Distinction between the hypotheses on powers in the perturbation theorem and the affine space used here. |
| [Finding](#finding) | [Reciprocal observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine domain, perturbation dimension and full rank. |
| [Finding](#finding) | [Rank selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selection of the rank convention and R1668. |
| [Finding](#finding) | [Strict minima](../../claims/Yin_C_G0933_v35.md#records) | Attainment under the full competitor set, strict decrease, irreducibility and reciprocal units in (9). |
| [Finding](#finding) | [Minima selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Selection of the record argument and R1890. |
| [Finding](#finding) | [Totient bound](../../claims/Yin_C_G0147_v99.md#sieve) | Prime-power inequality for every positive order. |
| [Finding](#finding) | [Sieve selection](../../claims/Yin_C_G0147_v99.md#decision-moving-trace-planes) | Selection of the order estimate and R1352. |
| [Finding](#finding) | [Total cost](../../claims/Yin_C_G0934_v17.md#statement) | Comparison with the cost of the entire primitive polynomial only. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0934_v17.md#proof) | The explicit doubling of copies in the change to direction zero only. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0147_v7.md#sampling) | Ramanujan sum with averaging over orders for comparison. |
| [Finding](#finding) | [Euler indices](../../claims/Yin_C_G0147_v180.md#last) | Finite divisor inversion in (3) for comparison. |
| [Finding](#finding) | [Signed corrections](../../claims/Yin_C_G0147_v180.md#traces) | Signed multiplicities and changed trace window for comparison. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent evidence for v13 at the gap, polar, content, recovery, record, transfer and degree-ten interfaces above. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Independent evidence for exact algebraic decisions only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for rational affine observation rank only. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent evidence for strict minima through the even reciprocal reduction. |
| [Finding](#finding) | [R1352](Yin_R_G1352_v1.md#finding) | Independent evidence for the totient cutoff only. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Bel17, pp. 3 and 6–7, primitive roots, degree, monic integral factorization and irreducibility. |
| [Finding](#finding) | [Order modulo a prime](../../literature/pdf/Bel17--author-2017.pdf#page=11) | Bel17, Lemma 12, p. 11, exact order for primes not dividing the order parameter. |
| [Finding](#finding) | [Ramanujan sums](../../literature/pdf/Bel17--author-2017.pdf#page=13) | Bel17, Lemma 15, p. 13, primitive sum and divisor formula. |
| [Finding](#finding) | [Interior series](../../literature/pdf/Bel17--author-2017.pdf#page=14) | Bel17, proof of Theorem 16, p. 14, logarithmic derivative and restriction on the exponential identity. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Den09 v1, total logarithm, leading coefficient, multiplicities and circle roots. |
| [Finding](#finding) | [Polynomial division](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | Hun74, III.3.9 and III.3.11, pp. 139–140, Euclidean gcd and Bézout inversion over the rational field. |
| [Finding](#finding) | [Content](../../literature/pdf/Hun74.pdf#page=188) | Hun74, III.6.11–14, pp. 162–164, primitive products and divisibility through the v13 inspection in R1951. |
| [Finding](#finding) | [Smyth threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Smy71, p. 169, reciprocity below the strict threshold at a monic irreducible minimizer. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Nat26 §3.3(i), (3.3.1)–(3.3.2), uniqueness at distinct complex nodes with degree below their count. |
| [Finding](#finding) | [Separation inspection](../literature/BV04/Yin_U001.md#bv04-u001) | BV04 §2.5.1, positive attained distance and strict point separation. |
| [Finding](#finding) | [Separation text](../../literature/pdf/BV04.pdf#page=60) | BV04, printed pp. 46–49, PDF pp. 60–63, nearest-point argument and Example 2.20 checked directly. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Identities of the cited works, including [Ber15, Appendix B, Proposition 1.2.1, p. 472](https://www.mit.edu/~dimitrib/Appendix_B__NEW_ALG.pdf#page=6) and [TH11 v1, §2.3, (9)–(12)](https://arxiv.org/pdf/1009.5281v1#page=3) with the [journal parallel, pp. 8–9](https://emis.de/ft/40430#page=4). |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected objective and authority for scope only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted total logarithmic measure and distinction between a test and completion. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Both alternatives for all nonzero integer polynomials, as scope only. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Active common contract for comparison only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 2026-12-15 polar question and full coefficient requirement only. |
