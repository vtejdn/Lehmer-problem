---
author: Yin
---

# Independent review of the minimum leading coefficient with cyclotomic padding

<a id="finding"></a>
## Finding on the whole proof

At 2026-12-15T19:34 UTC I found [C934 v17](../../claims/Yin_C_G0934_v17.md#statement) mathematically supported in its stated scope.
With arbitrary positive repetitions of the original polynomial, ordinary differentiation attains the least total primitive leading coefficient over all the admissible rational directions.
The largest reduced denominator is exactly \(\Gamma\), and (5) computes the minimum including every padding multiplicity.
These are different optimization statements.
The uniform bound on strict records remains open.

Sheng Yin is the human author of this record.
I worked as a separate Codex reviewer outside proof development and repair, with no collaborator dialogue, development summary or author defense.
I verified SHA-256 `270F5ADB3AF0A160A73E4B08D86614E7DE7813EA7DBBB52E8F63946FFC725C04` before opening the 28,996-byte working file, prior to any decision append.
I read the assignment, current rules and Task scope, then the candidate, its mathematical inputs and the source passages needed for my first findings.
The candidate identifies earlier reviews and the uses intended for them.
I formed my own findings, including the trace and factor calculations, before consulting prior project verdicts, selections and review bindings.
I then compared the applicable evidence with the actual dependencies and checked the separate catalogue comparison.
No local `mathematics/erratum.md` was present.
This review makes no Claim or Task decision and does not constitute proof-assistant verification.

### From a rational direction to ordinary differentiation

The reciprocal sign gives \(P(0)=\pm1\), and inversion preserves each cyclotomic root set with multiplicity.
Thus \(H\) has the required symmetry, \(m(H)=r m(P)>0\) and \(|T_1|\le rd+\deg C=N\), even if some factors coincide.
The coefficient of degree \(N-1\) in \(NH-zH'\) is \(-T_1\).
Consequently \(aN-bT_1\ge(a-|b|)N>0\), including equality in the trace bound.
The monic integral \(G\) divides both terms of \(W\) and removing it preserves content, as in v13 (11).

At infinity a monic divisor has integral inverse after its leading power is removed.
Multiplying back gives the converse divisibility test, including the coefficient \(T_0(F)=\deg F\) for the derivative.
Coefficient comparison yields (7) with the term \(n f_n\), also at \(n=D\).
Reversing \(W\) at grade \(N-1\) exchanges \(a,b\) up to the sign of \(H\).
In \(W/H\) the constant terms cancel and the coefficient at \(z^{-n-1}\) is \(aT_n-bT_{n+1}\).
In the two congruences, \(aT_{n+2}\) and \(aT_n\) both equal \(bT_{n+1}\) modulo \(u\), and the exchanged equations give the other multiplier.
Coprimality gives (8) even when neither multiplier is a unit modulo \(u\).

The two added multiplicities are nonnegative because \(a\pm b\ge1\) and \(N\pm T_1\ge0\).
Doubling the traces before adding these terms gives the two residues \(2(aN-bT_1)\) and \(2(aT_1-bN)\), both zero modulo \(2u\).
Thus the new derivative content is \(2u h\) for a positive integer \(h\) and divides the new degree \(2u q_t(H)\).
Its primitive cost is \(q_t(H)/h\), proving divisibility without cancellation modulo two.
The admissible costs are positive integers and include the ordinary choices for every allowed radius, including zero.
The construction uses the permission to change \(r\) to \(2r\).

### Trace moduli and effective periods

Partitioning all roots of unity of order dividing \(j\) by exact order proves (9), including at zero.
Induction gives integer values constant on gcd classes, and multiplication of primitive roots at coprime orders gives multiplicativity.
With two included in \(J\), equal gcds with \(J\) give the same parity and the same padding contribution.
The precise cancellation is \(u\mid r(s_n-s_{n'})\) if and only if \(M\mid s_n-s_{n'}\).
This gives a gcd class function modulo \(M\) without dividing by \(r\) in the residue ring.

The unit constant term makes the transition on the finite set of \(d\)-term states invertible, so periodicity begins at zero.
Division with remainder shows that \(L_m\) divides every period.
For indices with common gcd \(g\) with \(L_m\), the prescribed multiplier modulo \(L_m/g\) is a unit.
The remaining prime conditions are pairwise coprime and avoid that modulus, so the Chinese remainder theorem supplies a positive lift prime to \(J'L_m\).
For \(g=L_m\) only the additional prime conditions remain.
This proves descent to \(L_m\) and also handles the zero class and modulus one.

For \(p^e\parallel L_m\), minimality makes the shift by \(L_m/p\) detectable at some \(n_0\).
With stride \(R=L_m/p^e\), the difference sequence repeats after \(p^e\) steps.
Its two possible support classes are \(-n_0R^{-1}\) and \(-n_0R^{-1}-p^{e-1}\) modulo \(p^e\), since the shift preserves the gcd with \(R\) and can change the other gcd only at the two indicated endpoints.
The longer cyclic interval has \(\varphi(p^e)-1\) interior zeros, with equal lengths at \(p=2\).
The triangular basis for multiplication by \(z\) remains a basis with repeated roots, and taking the matrix power retains every diagonal occurrence.
Both progressions obey the same integral monic recurrence of degree \(d\), even if some powered roots coincide.
Their difference therefore cannot have \(d\) successive zeros, since forward propagation would contradict the periodic return of \(D_0\ne0\).
This proves the prime power bound over composite moduli as well.

For any prime \(\ell>d+1\), equality of the first \(d\) positive traces over the integers would identify \(P_{[\ell]}\) with \(P\) by (7).
The maximum root modulus is greater than one and increases on powering, so the initial gcd for that prime is positive.
The product recurrence of degree \(2d\) propagates the tested differences from \(n=1\), with zero already settled.
Iteration uses every positive multiplier coprime to \(B_d\), since \(B_d\) contains precisely the primes up to \(d+1\).
Taking \(J'=B_d\) in the lift gives the gcd property at the least period without assuming that period divides \(B_d\) in advance.
The bound just proved then gives that divisibility, and multiplication by any tested prime preserves the gcd with \(B_d\) in the converse direction.

The first \(d\) differences at shift \(B_d\) test the entire period by recurrence.
The indices \(1,\ldots,B_d\) then test every gcd class, including zero represented by \(B_d\).
Hence (10) has exactly the positive divisors of \(\Gamma\).
One prime supplies a positive multiple of \(\Gamma\) for the modular computation, and testing the divisors of \(B_d\) on the initial state finds the least period.
This is a finite procedure without a complexity bound.
In (3), \(M\mid\Gamma\) and the reduced numerator of \(r/u\) is at least one, giving the full factor \((a-|b|)d/M\).

### Nonnegative weights, repetitions and exact attainment

In (12), the condition at zero makes \(q\) integral and \(x>0\) makes it positive.
Clearing a common denominator \(v\) gives a positive integral repetition \(vx\), nonnegative integer multiplicities \(v y_j\) and degree \(vq\).
Every trace is divisible by \(v\), so the content is \(vh\) for some positive integer \(h\mid q\).
The resulting cost is \(q/h\).
In the other direction the actual content supplies a feasible rational tuple of exactly the ordinary cost.
These two inequalities establish equality of the minima without requiring equality for each tuple.
An ordinary minimizer exists by integrality and has \(dx\le q\le d\) by comparison with \(H=P\).
Its reduced denominator divides \(\Gamma\), so \(x=k/\Gamma\) with \(1\le k\le\Gamma\).

For (13), the replacement preserves nonnegativity and the value at zero by the totient sum.
When \(p^{e-1}\nmid n\), both contributions vanish.
Otherwise a single \(n'\) works for all terms at the highest power of \(p\), since \(p^e\) and \(R\) are coprime.
It agrees with \(n\) modulo \(J/p\), which is a multiple of \(L\) and of every unchanged order.
The new sum at \(n\) is the old sum at \(n'\), and only the sum needs to be periodic modulo integers.
Each step reduces the common multiple, so one ends with orders dividing \(L\) and the original cost.

At that point the rational value of \(F\) itself depends only on the gcd class.
For a frequency of order \(j\), grouping by \(h=\gcd(n,L)\) gives the Fourier coefficient before normalization as \(\sum_{h\mid L}F(h)c_{L/h}(L/j)\).
The negative sign in the exponential permutes the primitive roots by inversion.
Finite character orthogonality recovers each coefficient uniquely with divisor \(L\), including the constant frequency \(j=1\).
Thus \(\Gamma F\) integral gives \(V y_j\) integral with \(V=L\Gamma\).
Integrality of the unscaled expansion coefficients is unnecessary.
Reducing each \(V y_j\) modulo \(V\) subtracts a nonnegative integer multiple of the corresponding orbit sum and cannot increase the cost.

In (6) replacing \(n\) by \(h=\gcd(n,L)\) changes the trace term by a multiple of \(Lk\Gamma\) and leaves the orbit sums unchanged.
This checks all \(n\), including zero.
The tuple \(k=\Gamma\) with no padding is feasible.
Every feasible tuple clears at \(V\) to \(r=Lk\) and the multiplicities \(b_j\), giving ordinary cost at most the displayed quotient.
Conversely a minimizing ordinary input yields such a tuple at no greater cost.
Equality of the minima follows and forces every minimizing tuple to attain it, with \(b_j<V\), \(r\le V\) and degree \(Vq_{\min}\le Vd\).
These bounds apply to the constructed representatives.

For maximum denominator, the expansion of \(-s_{\gcd(n,L)}/\Gamma\) gives integral coefficients after multiplication by \(V\).
Taking fractional parts preserves the required congruences because all \(c_j(n)\) are integers.
With \(r=L\) the resulting derivative content is a multiple of \(V\), so \(M=u/L\) is a multiple of \(\Gamma\).
The reverse divisibility in (3) forces \(M=\Gamma\) and \(u=V\).
This includes \(L=1\) and \(\Gamma=1\) and makes no assertion that these particular weights minimize the cost.

### Degree ten and the unrestricted question

I computed the traces of powers \(0\) through \(17\) of multiplication by \(z\) in the power basis modulo the displayed degree-ten polynomial, using integer matrix multiplication.
The results agree entry by entry with both displayed lists.
In particular \(s_1=-1\), \(s_{13}=12\), \(s_{17}=16\), so two tested differences already have gcd one.
The sign at one gives a real exterior root, and the constant coefficient of \(P'\) gives content one.
Thus (3) gives \(q_t(P^r C)\ge10(a-|b|)\), and \(H=P\) at \(t=0\) attains ten.

For the stated direction I obtained \(\gcd(a,b)=1\), \(4a-5b=17270928\) and content one from the ten coefficients of \(W\).
The scaled evaluations \(6^9 A(7/6),6^9 B(7/6)\) are \(b,-a\).
Exact division by \(6z-7\) leaves zero remainder and leading coefficient \(497297961\), giving the total \(2983787766\).
The four disjoint trace intervals in v13 and the real inverse pair account for ten distinct roots, so \(G=1\).
This gives an upper bound of six for a single exterior factor at radius \(4/5\).

Only the strict record identification uses reported catalogue completeness.
I reflected the coefficient halves on line 152 and lines 154–160 of the full table and compared each measure with \(6/5\) by integer root squaring.
After \(k\) squarings the coefficient bounds \(\max_i |a_i|/\binom di\) and \(\sum_i|a_i|\) bracket the powered measure, with the upper bound from the circle supremum.
Comparing with \((6/5)^{2^k}\) separated the eight rows at \(k=5,8,8,7,6,7,6,5\) respectively, with only line 154 below.
Sign and power substitutions preserve measure, and a positive-measure product has a positive-measure factor of no larger measure or degree.
I used the reported exhaustion only through degree ten and did not rerun the source enumeration or the J194 verifier.

The coefficient bound \(2\binom ji\) at multiplicative measure at most two gives attainment in each bounded degree, including the constant two.
For \(0<m(f)\le1/5\) a polynomial of least degree attaining \(\mathfrak m_{\deg f}\) gives a strict record after normalization of the sign.
Either extreme coefficient of modulus greater than one would force multiplicative measure at least two.
A zero root is removable, and a proper factorization would contradict the strict decrease.
Smyth applies since \(e^{1/5}<5/4<\theta_0\) for the real root \(\theta_0\) of \(z^3-z-1\).
The absence of the fixed roots \(1,-1\) gives even degree.
The sum of exterior radial excesses is at most \(e^{m(P)}-1<1\), so the integral first trace has modulus at most \(d\) before repetition.

The exact first \(d\) traces recover the successive coefficients by (7), with the divisibility test at each step.
For records, the distinct part of \(H\) is \(PJ\), where \(J\) is the product of the distinct cyclotomic factors of \(C\).
The two reversed combinations in v13 (14) give \(PJ\) times the nonzero scalar \((a^2-b^2)N/u\).
Normalizing and removing the known \(J\) recovers \(P\).
This uses the entire primitive polynomial with direction and padding.
Neither \(\Gamma\) nor the modular traces alone certify the original integer coefficients.
The deficient rank comparison concerns rational affine observations on the \(d/2\) reciprocal directions and supplies no bound on (5).

For an ordinary minimizing input, v13 gives an exterior root of \(H'/G\) by disk comparison.
Normalized differentiation and subtraction of \(m(G)=(r-1)m(P)\) bound the exterior sum of \(H'/G\) by \(m(P)\).
An irreducible exterior factor is nonreciprocal with nonzero constant term and its primitive leading coefficient divides \(q_{\min}\).
Thus a uniform bound \(K\) on (5) gives the v13 bound at \(\rho=0\) and hence \(\min\{1/5,\delta(K)\}\) on every positive total logarithmic measure.
The exact negation requires for each \(K\) a single record defeating every repetition, padding and admissible rational direction.
Equality of the minima makes this independent of the chosen radius.
Unbounded \(d/\Gamma\) would suffice since \(a-|b|\ge1\).
This would leave the individual factor and stopped derivative tests open and would give no sequence of positive measures tending to zero.

### Dependency and source limits

The mathematical prefixes of C934 v13, C933 v35 and C910 v16 match the respective digests in R1951, R1890 and R1668.
I reused their independent coverage only at the interfaces below.
In particular the record reduction uses the bounded-degree minimum and Smyth, independently of the dyadic code estimates.
In v13 the short presentation applies to the pair formed by a nonreciprocal irreducible factor and its reversal.
The descent preserves the primitive leading coefficient after removing signed contents.
For the resulting bounded lengths, the stabilized exponents expose the leading term, and the specialization limit and phase average both equal the logarithm of its modulus in a putative countersequence.
An exterior zero would persist on an open set of phases for any one fixed specialization, contradicting that average.
This gives a positive separation at fixed \(K\) without an effective numerical value.
For the short presentation I checked the current v199 argument through the collision and its full file digest against R1938, without assuming identity with the earlier R1473 candidate.

I found the source evidence adequate for these uses.
I checked the retained pages of Hun74 and Mas12 and [Tóth and Haukkanen, arXiv:1009.5281v1, §2.3, pp. 3–4](https://arxiv.org/pdf/1009.5281#page=3).
The two Chinese remainder applications use pairwise comaximal ideals in \(\mathbb Z\), which has an identity.
The Newton and Ramanujan formulas are derived locally and the citations identify the conventions.
The other established inputs use the recorded inspections below at statement and applicability depth.
I did not re-audit the external proofs or make a priority claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C934 v17 theorem](../../claims/Yin_C_G0934_v17.md#statement) | All hypotheses, positive total cost, (1)–(6), both extrema and the degree bound. |
| [Finding](#finding) | [Change of direction](../../claims/Yin_C_G0934_v17.md#proof) | Laurent divisibility, (7)–(8), reversal, the two nonnegative exponents, the factor two and all radii. |
| [Finding](#finding) | [Trace moduli](../../claims/Yin_C_G0934_v17.md#periods) | Primitive sums (9), multiplicativity, parity, overlapping factors and reduction from \(u\) to \(M\). |
| [Finding](#finding) | [Least period](../../claims/Yin_C_G0934_v17.md#passage-to-the-least-period) | Initial state, unit lift for arbitrary auxiliary modulus, zero class and period descent. |
| [Finding](#finding) | [Prime powers](../../claims/Yin_C_G0934_v17.md#prime-powers) | Integral powered recurrence with multiplicities, two support classes, cyclic gaps and (4). |
| [Finding](#finding) | [Finite gcd](../../claims/Yin_C_G0934_v17.md#gamma) | Positivity, (10)–(11) in both directions, modular computation, least period and (3). |
| [Finding](#finding) | [Padding orders](../../claims/Yin_C_G0934_v17.md#padding) | Both directions of (12), degree cost, common denominator and simultaneous replacement (13). |
| [Finding](#finding) | [Integer multiplicities](../../claims/Yin_C_G0934_v17.md#weights) | Inversion (14), scaling by \(V\), exact extrema, feasible and minimizing tuples, both unit cases and effectiveness. |
| [Finding](#finding) | [Degree ten](../../claims/Yin_C_G0934_v17.md#ten) | All traces through 17, gcd one, total minimum, proper factor and separate catalogue qualification. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0934_v17.md#limits) | Full coefficient observation, transfer at zero, quantifier order, sufficient obstruction and limits for G0001. |
| [Finding](#finding) | [Source roles](../../claims/Yin_C_G0934_v17.md#origin) | Direct inputs, comparison only with fixed precision, source attributions and the [TH11 formulas](https://arxiv.org/pdf/1009.5281#page=3) in the preprint. |
| [Finding](#finding) | [C934 v13 selection](../../claims/Yin_C_G0934_v13.md#decision-exterior-separation) | Selected proof and R1951 at the interfaces used by v17. |
| [Finding](#finding) | [Exterior separation](../../claims/Yin_C_G0934_v13.md#statement) | Total exterior sum and (1) for irreducible nonreciprocal factors with bounded positive leading coefficient. |
| [Finding](#finding) | [Polar derivative](../../claims/Yin_C_G0934_v13.md#polar) | Hypotheses and (2)–(4) at zero, including existence and cost of an irreducible exterior factor over \(\mathbb Q\). |
| [Finding](#finding) | [Short presentations](../../claims/Yin_C_G0934_v13.md#proof) | Passage to (5), removal of common factors and primitive nonmonic normalization. |
| [Finding](#finding) | [Leading term and limit](../../claims/Yin_C_G0934_v13.md#face) | Bounded length, fixed exponent relations, (6)–(7), phase average and persistence of exterior roots. |
| [Finding](#finding) | [Irreducible case](../../claims/Yin_C_G0934_v13.md#gap) | Height of the pair with its reversal and dependence of \(\delta\) on \(K\). |
| [Finding](#finding) | [Ordinary derivative](../../claims/Yin_C_G0934_v13.md#harmonicity) | Removal of \(G\), disk comparison, (8) and reversal in (10) at zero. |
| [Finding](#finding) | [Primitive cost](../../claims/Yin_C_G0934_v13.md#valuations) | Content after monic division, leading sign and (11) with multiplicity. |
| [Finding](#finding) | [Repeated records](../../claims/Yin_C_G0934_v13.md#records) | Record class, trace bound, (12)–(13) for all repetitions and padding. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0934_v13.md#recovery) | Equation (14) with direction and padding known, and rank before content removal. |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0934_v13.md#transfer) | The polar alternative of (18)–(20) at radius zero and scope of the separate stopped test. |
| [Finding](#finding) | [Polynomial](../../claims/Yin_C_G0934_v13.md#calibration) | Coefficient vector, trace intervals, exterior inverse pair and squarefreeness. |
| [Finding](#finding) | [Strict direction](../../claims/Yin_C_G0934_v13.md#direction) | Reduced fraction, evaluation, content, linear factor and entire leading coefficient. |
| [Finding](#finding) | [Earlier sources](../../claims/Yin_C_G0934_v13.md#origin) | Roles and limits of the separation, derivative and record inputs. |
| [Finding](#finding) | [R1951](Yin_R_G1951_v1.md#finding) | Independent coverage of those v13 inputs, including the distinction between costs and record identification. |
| [Finding](#finding) | [C933 v35 selection](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | Adoption of the strict minimum argument and R1890 only. |
| [Finding](#finding) | [Degree records](../../claims/Yin_C_G0933_v35.md#records) | Equation (9), finiteness, all competitors, reciprocal units and preservation of degree under powers. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent coverage of the record reduction, including the norm descent for the observation comparison. |
| [Finding](#finding) | [C910 v16 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Observation comparison and selected R1668. |
| [Finding](#finding) | [Deficient observations](../../claims/Yin_C_G0910_v16.md#statement) | Hypotheses on the integral center and limits of the comparison. |
| [Finding](#finding) | [Observation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank, common kernel and recovery at full rank. |
| [Finding](#finding) | [Exact prefixes](../../claims/Yin_C_G0910_v16.md#rank) | Equivalence of equality of traces and coefficients through saturation. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation threshold and exact trace prefixes. |
| [Finding](#finding) | [C147 v7 selection](../../claims/Yin_C_G0147_v7.md#decision-toric-cyclotomic-limits) | Ramanujan convention in the sampling calculation only. |
| [Finding](#finding) | [Ramanujan sums](../../claims/Yin_C_G0147_v7.md#sampling) | Primitive orbit and divisor formula, including the zero argument. |
| [Finding](#finding) | [R1257](Yin_R_G1257_v1.md#finding) | Primitive sums in the earlier character calculation only. |
| [Finding](#finding) | [C147 v195 selection](../../claims/Yin_C_G0147_v195.md#decision-finite-support-at-all-precisions) | Identification of the comparison problem only. |
| [Finding](#finding) | [Support comparison](../../claims/Yin_C_G0147_v195.md#minimum) | Prescribed prime power and number of atoms, without use of its optimum. |
| [Finding](#finding) | [R1469](Yin_R_G1469_v1.md#finding) | Earlier fixed precision and support scope only. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selection of finite record evidence only. |
| [Finding](#finding) | [Record polynomial](../../claims/Yin_C_G0901_v377.md#statement) | Identity of the degree-ten input. |
| [Finding](#finding) | [Record identification](../../claims/Yin_C_G0901_v377.md#records) | Cutoff, sign and power substitutions and catalogue scope through degree ten. |
| [Finding](#finding) | [Competitors](../../claims/Yin_C_G0901_v163.md#rows) | Subplastic reduction to irreducible reciprocal units only. |
| [Finding](#finding) | [R562 v1494](Yin_R_G0562_v1494.md#finding) | Independent check of the record pair, reported exhaustion and the comparison with \(6/5\). |
| [Finding](#finding) | [J194 inputs](../../computations/programs/Yin_J_G0194/readme.md#records) | Identity of table and cutoff for the finite check. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Read the row selection and comparison in the record function only. |
| [Finding](#finding) | [Catalogue coverage](../literature/Mos26/readme.md#complete-small-cores) | Full list and reported completeness restricted to degrees through ten. |
| [Finding](#finding) | [Catalogue data](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and coefficient halves on line 152 and lines 154–160, recomputed at the rational cutoff. |
| [Finding](#finding) | [Published range](../literature/MRW08/Yin_U001.md#mrw08-u001) | Primitivity convention and enumeration range in §3, used through degree ten. |
| [Finding](#finding) | [Total measure](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable root formula, multiplicities and unit-circle zeros. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Pages 3 and 6–7, primitive roots, degrees, integrality, divisor factorization and irreducibility. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict multiplicative threshold on p. 169 for the monic irreducible input. |
| [Finding](#finding) | [Newton attribution](../literature/Mas12/readme.md#newton-identity-selected-attribution) | Coefficient signs and general variables in Problem 7(a). |
| [Finding](#finding) | [Newton formula](../../literature/pdf/Mas12.pdf#page=2) | Direct check of the general identity through the degree before the finite field application. |
| [Finding](#finding) | [Chinese remainder theorem](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, printed p. 131, both integer congruence systems and the unit ring hypothesis. |
| [Finding](#finding) | [Bibliographic identities](../../literature/references.bib) | TH11, [arXiv:1009.5281v1](https://arxiv.org/abs/1009.5281v1), §2.3 (9)–(12), pp. 3–4, and identification of the cited local sources. |
| [Finding](#finding) | [Pair selection](../../claims/Yin_C_G0147_v199.md#decision-bounded-pair-height) | Selection of (2) and the historical review. |
| [Finding](#finding) | [Pair estimate](../../claims/Yin_C_G0147_v199.md#height) | Bounded pair height gives a bounded integral presentation with no degree bound. |
| [Finding](#finding) | [Analytic denominator](../../claims/Yin_C_G0147_v199.md#separation) | Combined energy and separation at the first nonzero coefficient. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v199.md#entropy) | Moment bounds and choice of mesh, digit range and tolerance. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v199.md#supports) | Bounded sumset growth and selection of the small intermediate band. |
| [Finding](#finding) | [Short relation](../../claims/Yin_C_G0147_v199.md#collision) | Entropy deficit, restored tails and nonzero numerator and denominator. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Earlier statement, analytic estimates and binding scope, without a claim of byte identity. |
| [Finding](#finding) | [R1938](Yin_R_G1938_v1.md#finding) | Independent coverage and matching digest of the current pair argument through (2). |
| [Finding](#finding) | [Common factors](../../claims/Yin_C_G0147_v154.md#descent) | Restriction of the original pair through terminal specialization, before the v13 normalization. |
| [Finding](#finding) | [R1408](Yin_R_G1408_v1.md#finding) | Independent descent check with the earlier monic qualification. |
| [Finding](#finding) | [Bounded character](../../claims/Yin_C_G0345_v236.md#source) | BMZ07 Theorem 4.1 on geometric components with all twists one. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0345_v236.md#descent) | Geometric coprimality, primitive quotient and finite branching. |
| [Finding](#finding) | [BMZ07 source check](Yin_R_G0562_v236.md#scope-of-the-bounded-character-theorem) | Field, codimension and uniform character bound in the untwisted case. |
| [Finding](#finding) | [R562 v236](Yin_R_G0562_v236.md#finding) | Independent arrangement and binding for the bounded character input. |
| [Finding](#finding) | [Lawton specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for the fixed Laurent polynomial and growing minimum relation norm in v13. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequalities, counting multiplicities in the two v13 applications. |
| [Finding](#finding) | [Normalized derivative](../../ledger/Yin_L_G0461_v1.md#normalized-derivative-descent) | Mahler inequality with division by the degree of \(H\), including the Pri08 source account on lines 14–21 of this ledger for printed pp. 255–256. |
| [Finding](#finding) | [Pri08 inspection](../literature/Pri08/readme.md) | Corollary 1.2 as retained from the online reading. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected unrestricted objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Normalization, original alternatives and completion limits only. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer domain, positive total logarithm and the two alternatives only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | The 2026-12-15 question on arbitrary cyclotomic padding and the full coefficient requirement only. |
