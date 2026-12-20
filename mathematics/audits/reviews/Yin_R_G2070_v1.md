---
author: Yin
---

# Independent review of the simultaneous prime and unit resultants in C147 v251

## Finding

At 2026-12-20T19:59 UTC I found the identity (2), its prime count and the root estimates (3)–(4) supported in the order of choices used in [the limiting argument](../../claims/Yin_C_G0147_v251.md#cost).
I found one ambiguity of mathematical consequence in [the root statement](../../claims/Yin_C_G0147_v251.md#locations), line 61.
The interpretation that every fixed expanding comparison polynomial gives the prime count above every score threshold \(\delta<B_\lambda(F)\) of line 53 is false.
The count of primes for each fixed comparison and the existence of a comparison for each requested score are both supported.
I found no other gap.

I reviewed for Sheng Yin as a separate Codex agent in an isolated context, outside the development and repair of the proof.
I checked the entire supplied working file [C147 v251](../../claims/Yin_C_G0147_v251.md#statement), lines 1–401 before any later decision, with SHA-256 `60208FA87F7EDD714DA587FAE4BA7167FC59F26F407B139B10352153C92C96AD`.
I received the fixed input, Task requirements and review instructions without proposer dialogue or defenses.
I formed my initial findings from the mathematics before consulting earlier review conclusions, then checked the relevant source records, decisions, findings, relationships and bindings.
This is a key-step proof review with no adoption or completion decision.

### Which scores a fixed comparison can supply

For fixed \(Q\), (3) forces the score to converge to \(A/(n+d\log q/\lambda)\) along every sequence with these asymptotics.
For example, take \(F=X^2-3X+1\), \(J=1\), \(M_0=1\), \(Q=X-2\), \(\lambda=4\) and \(\delta=3\).
The discriminant is five, and the roots of the reciprocal irreducible \(F\) are \(r=(3+\sqrt5)/2>1\) and \(1/r\).
Since \(Q^*=1-2X\), the two maxima have product \((2r-1)(2-1/r)=r^2\).
Consequently the limit is \(2\log r/(1+\tfrac12\log 2)<2\log 3<3\), whereas \(\deg G\ge ad\) gives \(B_4(F)\ge4\).
Thus even one unbounded sequence satisfying (3) and beating that threshold is impossible for this \(Q\).
This is a negative finding on the reading of “such a supply” that carries over the score requirement independently of \(Q\).
It does not contradict the quantified assertion preceding the root description.

### Arithmetic and choice of scale

Irreducibility and \(d\ge2\) exclude both real circle roots, so reciprocity gives inverse pairs, \(F(0)=1\) and even degree.
Positive measure gives an exterior root.
Each factor of \(J\) has unit constant term, and adjoining monic reversals to the given list cannot introduce \(F\).
The empty list gives \(J=1\).
The distinct factors of \(U\) give the rational product by coprimality, and the integral power bases give finite index \(I\) with \(I\prod O_i\subseteq O'\).

The residue \(-\alpha_0\) is a unit at every prime of the finite modulus.
Adding \(m_1l\) makes the representative positive at every real place without changing these residues.
For this fixed modulus the ray class specifies a singleton in an abelian Galois group of order \(h\).
Subtracting the two counting asymptotics gives \(T/(h\log T)+o(T/\log T)\), with at most \(2d\) endpoint ideals.
Residue degree at least two forces the rational prime below \(\sqrt{2T}\).
The degree sum discards at most \(d\sqrt{2T}\) such ideals and bounds the remaining multiplicity by \(d\).
The ray quotient gives a generator with the required signs and local residues, integral because the ideal is integral.
The index of \(O_0\) in the maximal order sends the congruence into \(M O_0\).
The degree-one ideal norm and the real signs give field norm \(p\), and the multiplication determinant gives \(p\equiv F(0)\pmod M\).

The unit multipliers have norm one and form finite-index subgroups by the finite residue and sign maps.
For \(N\equiv1\bmod s_0\) the desired values minus those of \(X^N+2X+2U\) are congruent to \((-4\alpha_i)_i\) modulo \(M\prod O_i\).
This vector and that subgroup lie in \(4O'\), so a correction of degree below \(m\) preserves the leading term and both required congruences, including \(2U(0)=\pm2\).

Neither \(Q\) nor \(Q^*\) can contain an irreducible unit factor since all its conjugates would have to be strictly on the same side of the circle.
The disk factor identity gives the indicated maximum at each root, also with repeated factors of \(Q\).
The integral nonzero resultant gives \(A_i\ge0\), strictly for \(F\) by exterior domination.
The next permitted multiple of \(4s_0\) increases the left side of the scale inequality by \(4s_0A+12d\log(1+4s_0/k)\).
Hence \(k\to\infty\), \(12\log k\le\log L\le12\log k+O(1)\), and the first two estimates of (3) hold uniformly.

The logarithms in (6) sum to \(d\log L+kA+(b-2D-1)m(F)+r\log\delta_0=\log p\), where \(r\) now counts the exterior roots.
The other target logarithms sum to zero separately on each factor.
Subtracting the starting logarithms therefore gives vectors in the respective unit hyperplanes, counting complex pairs twice.
Rounding in the finite-index lattices costs a bounded additive error independent of \(b,\delta_0,p\), including in rank zero.
This proves the two-sided bounds for \(F\) and (7), even when \(A_i=0\).

### Interpolation and integral coefficients

The exterior prescriptions for \(D_B\) use the interior inverse nodes.
The signs at real nodes follow from total positivity, the square of \(J\), even \(k\) and even \(N-2D-1\).
On the circle the inverse node has \(D_B=1\) and the subtracted term for \(D_A\) has modulus \(\delta_0\).
The uniform lower bound for the first term thus survives for all sufficiently small \(\delta_0\).
The fixed factor removed in the interpolation is positive on the real segment and supplies exactly the required exterior zeros by conjugation and inversion.
All remaining prescribed values, including one at zero, admit bounded logarithms respecting conjugation.
If the logarithmic interpolant is bounded by \(H\) on the disk, the exponential tail times one plus the sum of the fixed basis norms can be made smaller than \(e^{-H}/2\) at a common truncation order.
This gives bounded degrees and coefficients and a uniform positive minimum modulus after restoring the factor.
The bounds permit the strict one-tenth comparison before fixing the large shift \(b\).

At each interior or exterior root of \(F\) the unwanted summand vanishes by the imposed zeros.
At a circle root the subtracted term cancels the reflected contribution exactly.
The last term in (8) vanishes there and supplies the unique degree-\(N\) monic term.
The other degrees are below \(N\), with nonnegative exponents since \(b'>\deg D_A,\deg D_B\) for \(b'=b-2D-1\).
The real Lagrange sum restores the values at \(J\) without changing the others, with multipliers bounded by (7).

The quotient by \(4U\) has degree at most \(kn+b-m-1\).
Reduction modulo \(Q\) and cancellation give \(n(k+1)\) independent terms for \(j<n\), since \(Q^*\) is invertible modulo \(Q\).
Their shifts fill the stated range, including for \(n=1\).
Integral rounding retains all evaluations and residues, so monic Eisenstein at two applies.
The signed root product gives \(p\) at \(F\) and absolute value one at \(J\).
The constant term has absolute value at least two, ruling out proportional reversal and hence any circle root by irreducibility and conjugation.

There are \(O(k)\) error terms with bounded multipliers of degree at most \(b\), including the correction at \(J\).
Grade-\(N\) reversal swaps the two powers and reverses the multipliers through \(b\).
For \(T=Q^*/Q\) the powers through \(k\) are bounded on the unit disk and remain \(O_{C_0}(1)\) out to \(\exp(C_0/k)\) by the bounded logarithmic radial derivative near the circle.
Division by \(L\) gives (9) in both directions, including at zero.

### Counting and locating the roots

In the reversed quotient in (10), the squared reciprocal factor contributes \(z^{-2D}\), leaving \(\delta_0 zD_B\) from the reflected term and \(L^{-1}FT^k\) from the monic term.
All apparent singularities at zero are removable and \(Q\) is zero-free on the comparison disks for large \(k\).
Differentiating a disk factor at \(|z|=1\) gives angular derivative \((1-|w|^2)/|z-w|^2\).
Summation with multiplicity and the Cauchy–Riemann equations give the logarithmic radial derivative \(n\rho_Q\), bounded away from zero for fixed \(Q\).
The fixed annular bounds \(a_0,a_1\) follow by continuity.
Uniform degree and coefficient bounds extend the positive minimum moduli of the interpolants to a common slightly larger disk.

At radius \(\exp(c/k)\) the reflected term costs at most the small circle ratio times \(e^{a_1c}(1+o(1))\) relative to \(D_A\).
At radius \(\exp(-C/k)\) the competing term relative to \(\delta_0 zD_B\) is \(O(e^{-a_0C}/\delta_0)\).
Small \(c\) and large \(C\) leave strict margins of order at least \(k^{-2}\) after multiplication by \(J^2\), using simplicity and fixed separation.
The \(L^{-1}\) and \(O(k^{-11})\) errors are smaller.
Rouché's theorem therefore counts \(2(D_i+D_c)\) zeros of \(W\) inside the first circle and \(2D_i+1\) zeros of \(W^*\) inside the second.

On the small circles of radius \(c'k^{-3}\) about interior and circle nodes the squared factor costs only order \(k^{-6}\).
There \(|T|^k\) is exponentially small at interior nodes and at most \(1+o(1)\) at circle nodes.
This gives two zeros of \(W\) per such node and two of \(W^*\) per interior node since each interior node is nonzero.
Inversion has bounded derivative near each fixed interior node, so a sufficiently small \(c'\) puts the latter pairs within \(k^{-3}\) of the exterior nodes.
The disks are eventually disjoint and the two global counts leave no extra roots in them.

A fixed small disk about zero excludes \(J\)'s roots and has \(\sup|T|<1\).
The reversed comparison gives one zero \(z_0\to0\), real by uniqueness.
The quotient has constant term \(1/(Lq^k)\) by monicity and parity, linear coefficient \(\delta_0+o(1)\) by the fixed-circle estimate and remainder \(O(|z_0|^2)\) at that zero.
Thus \(z_0\sim-1/(\delta_0Lq^k)\), giving the asserted sign and logarithmic size after inversion.
Since \(2D_i+D_c=D\), the two global counts leave exactly \(N-2D-1\) roots in the open annulus.
The nearby pairs cost \(O(1)\) in total logarithmic measure and the annulus costs at most \(NC/k=O(1)\).
This proves (3), the disk restriction and expansion for \(J=1\).

### The cyclic gaps

The wider strip in (11) keeps \(|J|\gg1/k\) even at the angles of its circle roots.
Thus \(E_k=O(k^{-9})\) there, and disks of radius proportional to \(1/k\) give \(E_k'=O(k^{-8})\) on the original strip.
The denominator stays uniformly away from zero and all numerator factors are nonzero there.
In logarithmic coordinates the radial derivative of \(\log|T|\) differs from its circle value by \(O(1/k)\), and the angular derivative is \(O(1/k)\) because the boundary modulus is constant.
The other logarithmic derivatives are bounded, proving both estimates in (12).

After fixing sufficiently small \(c\) and large \(C\), the two boundary signs are strict, using \(e^{a_0C}\) for the outer lower bound.
The radial derivative is positive of order \(k\), so the unique periodic zero graph has \(u'=O(1/k)\).
The lifted argument along it has derivative \(kn\rho_Q+O(1)\) uniformly, including across a choice of angular origin.
Each crossing of an odd multiple of \(\pi\) gives a root and every annular root occurs this way.
Consecutive crossings differ by \(2\pi\) in the lift, so the input gaps are \(O(1/k)\).
Uniform continuity and the positive minimum of \(\rho_Q\) allow evaluation at the left endpoint, and \(N-2D-1=kn+O(1)\) gives precisely (4).

### The supremum and the tower

Every admissible \(W\) falls under the individual nonreciprocal upper bound of v229.
Its proof uses the common reflected probability for \(W,W^*\) and chooses a coprime reversal separately for each test factor, so it also covers mixed root locations.
For the other direction v229 supplies a monic expanding irreducible \(Q\) after \(\delta<B_\lambda(F)\) is fixed.
In that realization the isolated degree charge and the circle measure give the dual optimizer.
The added outer mass offsets the logarithmic test deficit since \(t\log R=a\lambda/d+\epsilon\) in the notation of v229.
The union of the two circles is conjugation invariant and has transfinite diameter at least \(R>1\) by inclusion of the outer circle.
The orbit theorem supplies eventual containment in neighborhoods avoiding the zeros of \(F\) and lying outside the unit circle.
Distinct orbits in a bounded region force growing degrees, and the two tested logarithms are continuous on the chosen bands.
The order of taking the orbit limit, removing the radial shift, removing smoothing and then enlarging the band needs no estimate uniform in \(F\).

With this \(Q\), \(A>\log|\operatorname{Res}(F,Q)|\) and \(m(Q)=\log q\) give a strict margin over \(\delta\).
The estimates in (3) are uniform over the chosen prime generators, so every sufficiently large interval supplies the stated count past any fixed degree threshold.
This gives the lower bound for each degree tail and proves (2) also under the disk restriction.

The tower minima are distinct by their measures, have unit constant terms and are coprime to all cyclotomic factors.
The earlier product is empty for \(j=0\).
An absolute resultant of one forces every factor's absolute resultant to be one by integrality and multiplicativity.
The multiplication matrix on each power order is then unimodular, and the same product argument applies to every prescribed positive period, including shared factors among periods.

On shrinking strict records the endpoint and content bounds, additivity and Smyth's strict threshold give reciprocal irreducible units eventually.
A drop of degree under powering would give a lower-degree relative norm of positive total measure at most the record value because extensions over each embedding have equal moduli.
Thus the first crossing has \(1\le 2^j m(P_0)<2\) and all power degrees are preserved.
The dyadic bound \(D(6H+\log 2)\ge(j+1)\log 2\) in the triple notation of v225 uses \(H\ge1\) here.
For the triple with rows \(G,1\) and multiplicity \(a\), we have \(H\le\log\ell(G)/a\) and \(D=\deg G/(ad)\).
Thus \((6+\log 2)DH\ge D(6H+\log 2)\) gives v229 (8), hence \(B_1(F)^2\ge(j+1)\log 2/(6+\log 2)\) by the squared maximum.
The tests in (2) recover this cost for each fixed record and list.
The proportion \(2D/N\) in the notation of v251 tends to zero with that list fixed.
An interior node forces interior roots, so the construction gives no general expanding version for arbitrary lists.

### Evidence limits

I found adequate recorded source support for the mathematical uses above.
I relied on the identified source inspections and checked applicability without newly auditing the original external proofs.
The predecision texts of C147 v225, v226, v229, v232, v236, v238 and v242 and C933 v35 match the respective review digests with LF endings and one final newline.
For C933 v67 the digest in R2011 matches after omitting the later line 605 attributing a discriminant bound, outside the number-field input used here.
The degree sum uses the maximal order and requires no residue-field scalar action on a higher prime-power quotient.
The earlier checks of the disk formulas concern their original inputs, and the factorwise calculations above allow multiplicities directly.
I used neither a prime-element estimate in boxes nor a torsion-fiber irreducibility theorem.
This review establishes no uniformity across changing lists, no formal verification and no resolution of either alternative for all nonzero integer polynomials.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total logarithm, unrestricted alternatives and separate review obligations. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Active scope for the individual Task only. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the distinction between this test and a full resolution. |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0147_v251.md#origin) | Opening claims, earlier prime tests and the restriction at a preceding minimum as motivation. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v251.md#statement) | All hypotheses, finite lists, signed and absolute resultants, (1)–(2), thresholds, distinct-prime count and disk restriction. |
| [Finding](#finding) | [Locations](../../claims/Yin_C_G0147_v251.md#locations) | All of (3)–(4), the complete root list and the counterexample to the threshold interpretation of line 61. |
| [Finding](#finding) | [Orders and primes](../../claims/Yin_C_G0147_v251.md#proof) | Indices, signs, ray class, degree-one sieve, norm congruence, (5) and the monic representative. |
| [Finding](#finding) | [Balancing](../../claims/Yin_C_G0147_v251.md#balance) | Maximum, positivity, scale and progression, norm products, unit rounding and uniformity in (6)–(7). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0147_v251.md#interpolation) | Both prescriptions, signs, minimum moduli, order of choices, degrees and evaluations in (8). |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v251.md#rounding) | All evaluations, real span, residues, irreducibility, resultant signs and both estimates in (9). |
| [Finding](#finding) | [Zeros](../../claims/Yin_C_G0147_v251.md#zeros) | Both formulas (10), all global and local comparisons, inversion, negative root and total measure. |
| [Finding](#finding) | [Gaps](../../claims/Yin_C_G0147_v251.md#gaps) | Denominator, errors, derivatives, periodic graph, lifted argument and uniform cyclic normalization in (11)–(12) and (4). |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0147_v251.md#cost) | Individual upper estimate and the lower limit with the comparison chosen for the threshold. |
| [Finding](#finding) | [Tower](../../claims/Yin_C_G0147_v251.md#tower) | Each earlier order, periods, conditional record obstruction and the order of the list and degree limits. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Recorded one-variable formula including the leading scalar, multiplicity and circle roots. |
| [Finding](#finding) | [Resultants](../literature/JT26/Yin_U001.md#polynomial-conventions) | Recorded root product in the stated argument order and coefficient length only. |
| [Finding](#finding) | [Earlier prime test](../../claims/Yin_C_G0147_v236.md#tests) | Comparison only with the expanding single-prime restriction. |
| [Finding](#finding) | [Earlier tower restriction](../../claims/Yin_C_G0147_v242.md#tower) | Preceding minimum and the congruence at two as motivation only. |
| [Finding](#finding) | [Prime generators](../../claims/Yin_C_G0147_v238.md#prime) | Fixed-modulus counting and index descent, with the new nonscalar residue checked here. |
| [Finding](#finding) | [Ray class](../literature/Mil96/Yin_U003.md#mil96-u003) | Version 4.03, Chapter V, marked real places, local quotient and Artin isomorphism at statement depth. |
| [Finding](#finding) | [Chebotarev](../literature/KW22/Yin_U001.md#kw22-u001) | Section 1, first display, prime-ideal asymptotic for one class in a fixed Galois extension. |
| [Finding](#finding) | [Degree and norm](../../claims/Yin_C_G0933_v67.md#sources) | Sutherland, Lectures 5–6, degree sum including ramification and absolute ideal and principal norms in the maximal order. |
| [Finding](#finding) | [Disk comparison](../../claims/Yin_C_G0147_v236.md#proof) | Squared-distance identity and strict domination off the circle, rechecked with multiplicities. |
| [Finding](#finding) | [Unit lattice](../literature/Con26/Yin_U002.md#con26-u002) | Recorded full-order theorem in every signature, weighted complex places and rank zero. |
| [Finding](#finding) | [Exponential interpolation](../../claims/Yin_C_G0147_v238.md#interpolation) | Exterior zeros, logarithms, uniform truncation and exact nodal correction only. |
| [Finding](#finding) | [Spanning list](../../claims/Yin_C_G0147_v242.md#proof) | Formula (10) with upper shift \(b-m-1\), including nonsimple comparison roots. |
| [Finding](#finding) | [Eisenstein](../literature/Con26d/Yin_U001.md#con26d-u001) | Conrad, Theorem 4.1 in the recorded monic case at two. |
| [Finding](#finding) | [Angular formula](../../claims/Yin_C_G0147_v232.md#fibers) | Differentiation of each disk factor only, including the normalization of the sum. |
| [Finding](#finding) | [Rouché](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 for holomorphic functions, strict boundary inequality and open-disk counts with multiplicity. |
| [Finding](#finding) | [Cost and comparison](../../claims/Yin_C_G0147_v229.md#statement) | Exact cost (1), nonreciprocal class, expanding degree tail in (2) and normalization of the score. |
| [Finding](#finding) | [Dual optimizer](../../claims/Yin_C_G0147_v229.md#dual) | Cofactor inequality, degree charge, truncated separation and passage to all tests in (3). |
| [Finding](#finding) | [Individual estimate](../../claims/Yin_C_G0147_v229.md#upper) | Reflected probability, coprime choice per factor and normalization for an irreducible nonreciprocal \(W\). |
| [Finding](#finding) | [Growing degrees](../../claims/Yin_C_G0147_v229.md#source) | Two-circle tests, avoidance, complete orbits, degree growth and ordered limits supplying the comparison. |
| [Finding](#finding) | [Orbit theorem](../literature/OS23/readme.md#realization) | Orloski and Sardari v2, Definition 1.1, condition (3) and Theorem 1.2 via the recorded statement and applicability checks only. |
| [Finding](#finding) | [Dyadic tower](../../claims/Yin_C_G0147_v225.md#tower) | Degree-preserving powers of a nontorsion unit and the prime-two specialization of Theorem 1. |
| [Finding](#finding) | [Tower proof](../../claims/Yin_C_G0147_v225.md#proof) | Distinctness by total logarithm, power congruences, signed multiplicities and the two resultant bounds giving six. |
| [Finding](#finding) | [Record obstruction](../../claims/Yin_C_G0147_v229.md#records) | Inequality (8) for every multiple and its consequence for the squared cost at unit price. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Unrestricted competitors, strict decrease, eventual irreducibility, reciprocity and relative norm descent. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Recorded strict multiplicative threshold on monic irreducibles excluding zero and one, for late records only. |
| [Finding](#finding) | [First crossing](../../claims/Yin_C_G0147_v226.md#records) | Least dyadic exponent, full power degree and reciprocity, without the later conditional upper bound. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Independent check of C933 v35 on strict records and the relative norm identity. |
| [Finding](#finding) | [R2011](Yin_R_G2011_v1.md#finding) | Independent source check for C933 v67 including the qualification on the quotient in Lecture 5, page 11. |
| [Finding](#finding) | [R2033](Yin_R_G2033_v1.md#finding) | Independent check of v225 on power lists, cancellation, determinant bounds and constants. |
| [Finding](#finding) | [R2040](Yin_R_G2040_v1.md#finding) | Independent check of the first dyadic entry of v226 under gap failure. |
| [Finding](#finding) | [R2046](Yin_R_G2046_v1.md#finding) | Independent v229 coverage of the duality, upper bound, realization including OS23 v2 pages 1–3, and record obstruction. |
| [Finding](#finding) | [R2050](Yin_R_G2050_v1.md#finding) | Independent v232 verification of the angular derivative on the original input only. |
| [Finding](#finding) | [R2055](Yin_R_G2055_v1.md#finding) | Independent v236 disk comparison and scope of the earlier prime test only. |
| [Finding](#finding) | [R2058](Yin_R_G2058_v1.md#finding) | Independent v238 interpolation and fixed ray class count with the recorded Milne and Kadiri–Wong statement checks. |
| [Finding](#finding) | [R2061](Yin_R_G2061_v1.md#finding) | Independent v242 real spanning and rounding check and scope of the preceding-minimum comparison. |
