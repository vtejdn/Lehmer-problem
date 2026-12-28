---
author: Yin
---

# Independent review of the cost of lifting a trinomial recurrence

<a id="finding"></a>
## Trinomial identities in every positive characteristic

At 2026-12-28T14:23 UTC I found the full argument of [C147 v294](../../claims/Yin_C_G0147_v294.md#statement) valid at its stated scope.
I reviewed the unassessed text with SHA-256 `1787BB1095CED040302195E3FFDD59D25A7C7AE65854697CA56E5ABBD8F525E3` for Sheng Yin as an isolated Codex agent outside proof development.
I formed and reported my initial findings from that text and the relevant mathematical sections of its inputs before consulting their assessments, earlier reviews or source records.
I saw no development discussion, author defenses or prior verdict on the candidate.

### The relative width estimate

The coprimality condition and \(R<H\) give injectivity on the support, including when \(b_0\) is negative.
Orthogonality of the resulting distinct characters gives the sum of squared coefficient moduli as the mean square, at least \(B^2/k\).
At width zero only the map \(z\mapsto z^H\) matters for the modulus, and this map preserves Haar probability.
For \(R>0\) the squared modulus on a fiber has frequencies in \([-R,R]\).
Its derivative either vanishes identically or has at most \(2R\) zeros around the circle.
The truncation has range in \([-T,0]\) and variation at most \(2RT\), also on an identically zero fiber.
The error of the rotated grid is at most this variation divided by \(H\), by comparison on the consecutive arcs.
Equal averaging over the preimages of \(X\) integrates the sampled values against Haar probability in \(z\).
Removing the lower cutoff on \(D\) cannot increase the difference, while removing it on \(P\) costs precisely the stated lower tail.

Both logarithms are integrable by the sublevel estimate after rescaling a nonzero coefficient to modulus one.
For a sublevel set of positive measure the Turán–Nazarov inequality has \(k\ge2\) purely imaginary frequencies and exponential factor one.
The lower bound for the supremum thus gives the stated probability bound, which also holds for a null set.
Its integral above the chosen \(T\) is at most \(C(k-1)\delta/2\).
Together with \(T\ll k\log(2/\delta)\) this proves (4) uniformly in all coefficients and both specialization exponents.

### Simultaneous control of both rows

The joint height is finite and \(h\ge m(G)=0\).
The circle formula and Kronecker's criterion make \(G\) a signed Laurent monomial times a monic cyclotomic product.
In particular a constant quotient is integral and admits the two constant rows in (5).
For any nonconstant quotient the two nonzero differences from the rounding collision share a translated box.
If the image of the box were a singleton their quotient would be constant.
This justifies positive rank even when the quotient has no nontorsion zero or pole.

On the common torus the two residual multiplicities after cancellation are precisely the positive and negative parts of the difference of the original orders.
Each is bounded by the multiplicity in its own row, so the lattice count applies separately with \(\ell=1\).
All factors specialize nontrivially, and at any nontorsion zero the unique divisor specializes simply.
A zero there in the residual denominator would therefore give a pole, impossible for \(F/G\).
Conjugacy leaves complete torsion orbits, so multiplying both rows by a common rational scalar makes the denominator a monomial times a monic cyclotomic product.
The numerator belongs to the rational Laurent ring and is integral by monic division after clearing powers of \(z\).
Retaining both monomial shifts preserves the quotient.

For each allocation of \(t\) summands the two separate counts multiply, including the count one for an empty row.
The logarithm of their total is at most
\[
 \log(t+1)+2\log D_j+2n\log(2tnR_0+1).
\]
The box and degree estimates absorb the fixed parameters into \(\exp(C(1+h))\), proving (5).
After reduction, multiplying (1) by \(\overline B_0\) and cancelling \(\overline G\) is legitimate by primitivity.
The new right side is nonzero even for \(L=0\), so \(\overline A\ne0\).

### Preserving the identity in two variables

Exactly \(\gcd(r,s)\) frequencies satisfy \(ur=0\bmod s\).
Their normalized contribution is at most \(1/q\), so under \(q>2D_t\) the collision bound provides a remaining frequency of the required size.
Reducing its fraction gives \(H\mid s\) and \(H\nmid r\), without assuming \(s\) prime.
The sum of squared phase deviations is at most \(\epsilon^2\).
The zero exponent places each phase within \(2\epsilon\) of one, which implies the claimed centered residue bound.
Writing \(M=A_0K(L+2)\), the elementary count \(D_t\le(t+1)^K\) gives \(\epsilon\ll K\sqrt{\log M}/M^{10}\).
Thus \(A_0\) can enforce the stated bound after choosing any sufficiently small absolute \(c_0\).

Every expanded exponent uses at most \(L+2\) members of \(E\).
Equal original sums have lifted second coordinates congruent modulo \(H\) and differing by strictly less than \(H\).
Equality of the first coordinates follows, and specialization rules out new coincidences of distinct sums.
For the lifted integral denominator the relative width is at most \(2\epsilon\).
If the measure were positive, C345 v196 with its own iteration length and actual number of terms \(k\le K\) would give \(m(B^\#)\gg K^{-3}\) even with cyclotomic factors.
By (4) the upper bound multiplied by \(K^3\) is
\[
 \ll \frac{c_0}{K^3(L+2)}
          \log\!\left(\frac{2K^7(L+2)}{c_0}\right),
\]
which tends uniformly to zero with \(c_0\) for \(K\ge3\) and \(L\ge0\).
The zero width case already gives equality of measures.

### Reduction and the lift bound

Boyd's characterization applies to the nonzero integral \(B^\#\) after clearing Laurent powers.
Each cyclotomic factor has unit constant and leading coefficients, hence splits after reduction into linear factors of its nonconstant character with nonzero roots, allowing inseparability.
The other binomial directions are nonzero since they specialize to \(k_i\ne0\).
The Laurent ring over the algebraic closure is factorial by polynomial factorization and localization.
Completing a primitive direction to a basis reduces each binomial to a univariate polynomial up to a unit.
On the resulting character level set, the exponents of the trinomial have at least two images because \(s/H>0\) and \(y_r\ne0\).
At least one image occurs once and retains a nonzero coefficient in every characteristic.
Thus no irreducible factor of the right side divides this nonunit trinomial, a contradiction.

Choosing the multiplicities of the additional exponents costs at most \((t+1)^{L+4}\) choices, after which (5) bounds the remaining sumset.
Taking \(t=1\) in (5) also gives \(\log K\ll\exp(C(1+h))+\log(2+L)\).
The resulting \(q\le2D_t\) yields (2) since \(1+\log t\ll\exp(C(1+h))+\log(2+L)\) and \(\log(2+L)\ll 1+L\).
The finite quotient ring makes \(z\) a unit because \(V(0)=1\).
Every admissible \(N\) gives (1) with \(r=1,G=1,L=1\), so taking another logarithm proves (3) after an absolute adjustment for small \(s\).
Every representative times \(p\) is again an integral lift, and rescaling costs at most \(\log p\) in the positive logarithm.
For \(p=2\) and \(s=2^j\), Frobenius gives \(V^s+V=z(1+z^{s^2-1})\), with the factor \(z\) coprime to \(V\).

### Sources and limits

I found the source evidence adequate for these uses.
I checked the cited statements and hypotheses against the recorded inspections below, including BS13 Theorem 2.1, Smy08 p. 322 and Boy81 §5, p. 459.
I used the existing reviews for the indicated earlier results and did not recheck their full dependency chains or the original external proofs.
The continuous volume bound concerns all translates in a fixed space, whereas the modular constraint permits new exponents.
No identification with a translate arising from the weighted minimum for shrinking records follows.
This review covers the intermediate Claim and its mathematical comparisons only, without assessing strategy, historical attribution of the work round or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0147_v294.md#origin) | Comparison of translate problems and the roles of the two prior constructions. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0147_v294.md#statement) | (1)–(3) for all stated Laurent pairs, primes, exponents, coefficients and lifts, including the translate and binary example. |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v294.md#variation) | (4), width zero, exceptional fibers, signed comparison, tail and absolute constants. |
| [Finding](#finding) | [Companion](../../claims/Yin_C_G0147_v294.md#companion) | Simultaneous cancellation, integral normalization, (5) for every positive integer and the changed identity. |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0147_v294.md#compression) | Frequency selection, lifted sums and the uniform measure gap including zero width. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0147_v294.md#reduction) | Repeated binomial factors, singleton projection and the final dependence on height and length. |
| [Finding](#finding) | [Volume](../../claims/Yin_C_G0936_v1.md#statement) | Fixed space and covering all translates, for comparison only. |
| [Finding](#finding) | [Finite cost](../../claims/Yin_C_G0933_v213.md#finite) | Feasible weights and the weighted minimum in (7a), for comparison only. |
| [Finding](#finding) | [Record limits](../../claims/Yin_C_G0933_v213.md#limits) | The specific arithmetic translates left open in that comparison. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic convention, probability measure and monomial shifts. |
| [Finding](#finding) | [Cyclic comparison](../../claims/Yin_C_G0345_v161.md#statement) | Sign, coprimality, width and the earlier logarithmic factor in (1). |
| [Finding](#finding) | [Fiber averaging](../../claims/Yin_C_G0345_v161.md#norm) | Grid at each base point and distinct specialized powers. |
| [Finding](#finding) | [Sublevels](../../claims/Yin_C_G0904_v276.md#sublevel) | Integrability after rescaling a largest coefficient. |
| [Finding](#finding) | [Turán–Nazarov](../literature/BS13/Yin_U001.md#bs13-u001) | Measurable-set estimate on a full period with imaginary frequencies and an absolute constant. |
| [Finding](#finding) | [Circle formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Signed monomial, primitivity and cyclotomic multiplicities at measure zero. |
| [Finding](#finding) | [Box presentation](../../claims/Yin_C_G0147_v289.md#layers) | Arbitrary nonconstant unreduced quotient, dimensions, box radius and logarithmic coefficient lengths. |
| [Finding](#finding) | [Selection data](../../claims/Yin_C_G0147_v289.md#selection) | Two rows with separate singleton index sets and order budgets. |
| [Finding](#finding) | [Common torus](../../claims/Yin_C_G0147_v289.md#flag) | Unique divisor and simple specialization at all nontorsion zeros. |
| [Finding](#finding) | [Degree](../../claims/Yin_C_G0147_v289.md#height) | Degree of the same selected torus and absorption of its logarithm. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0147_v289.md#count) | Galois descent, multiplicities and scalar and monomial freedom. |
| [Finding](#finding) | [Sumsets](../../claims/Yin_C_G0147_v290.md#sumsets) | One lattice index for each dilate with a singleton index set. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v203.md#shifts) | Box image and generator count even without a pole. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0147_v203.md#rounding) | Same shifts for the two nonzero differences. |
| [Finding](#finding) | [Common generators](../../claims/Yin_C_G0147_v285.md#box) | Bounds in (B) and the precise use of nonconstancy. |
| [Finding](#finding) | [Collision](../../claims/Yin_C_G0345_v196.md#collision) | Orthogonality, repeated residues and phase deviations adapted to a composite modulus. |
| [Finding](#finding) | [Sumset gap](../../claims/Yin_C_G0345_v196.md#statement) | Whole integral Laurent polynomial and the cubic consequence. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0345_v196.md#descent) | Uniform constants for arbitrary content and support size. |
| [Finding](#finding) | [Several variables](../../claims/Yin_C_G0345_v196.md#variables) | Application to the lifted denominator in two variables. |
| [Finding](#finding) | [Cyclotomic products](../../claims/Yin_C_G0934_v12.md#statement) | Nonzero character directions and repetitions in (1). |
| [Finding](#finding) | [Factorization](../../claims/Yin_C_G0934_v12.md#termination) | Boyd's integral measure-one criterion after a monomial shift. |
| [Finding](#finding) | [Laurent rings](../../claims/Yin_C_G0934_v1.md#identity) | Polynomial unique factorization followed by inversion of variables, here over a field. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Independent coverage of the presentation, common level, degree and selected products. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Independent coverage of the lattice count for all dilates. |
| [Finding](#finding) | [R562 v196](Yin_R_G0562_v196.md#iterated-sumset-gap) | Independent coverage of the whole-polynomial bound in several variables. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Recorded checks of Hun74 III.6.14 and Boy81 §5 in the cited editions. |
| [Finding](#finding) | [R1942](Yin_R_G1942_v1.md#source-completeness-and-scope) | Source locators for the circle formula, boundary zeros and Boyd's theorem. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#source-completeness-and-inspection-limits) | Overall sign in Boyd's measure-one characterization. |
