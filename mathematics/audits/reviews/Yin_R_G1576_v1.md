---
author: Yin
---

# Independent review of surviving poles at simultaneous dyadic powers

<a id="finding"></a>
## Whole-proof finding

**I recommend acceptance of [C0917 v53](../../claims/Yin_C_G0917_v53.md#statement) at its stated rational, fixed-degree scope.**
I found no mathematical gap or unresolved necessary input in lines 1–291, including (15), the meromorphic limits and the arithmetic controls.
For each sufficiently large \(a\), one polynomial works at every listed level.
The shifts are prescribed and the actual formal roots already fail integrality in degree one.
This finding makes no Claim assessment or Task decision.

I completed this review at 2026-12-13T00:16 UTC as a separate Codex reviewer for Yin, the human record author.
I took no part in developing or repairing the proof and received no proposer discussion or defense.
I read the fixed candidate, reconstructed the calculations and checked the required dependency premises before consulting the corresponding project review findings.
The inspected file has 17,534 bytes and SHA-256 `747351EA2CC20EA6A7F8115F7F9D0AE01CB9C8F531D6DC36F4F1B465E3594FE4`.
Line numbers below refer to that input.

### Simultaneous levels and the angular variation (lines 10–117)

Here \(Q\) and \(q\) are powers of two, including one.
Rounding to the nearest member of \(1+4Q^2\mathbb Z\) costs at most \(2Q^2U\) in \(NU\), and the result is positive eventually.
Thus \(\Delta\asymp_{Q,U,c}a^{-1/2}\), \(qN_q=N+q-1\), and \(4Q\mid N_q-1\) since \(q\mid Q\).
Every \(N_q\) tends to infinity and \(N_q\Delta\to0\).

There are \(2Q\) distinct exterior points, with distinct arguments in a shrinking interval, and \(2Q\) inverses of smaller modulus.
Replacing \(d\) by \(-d\) conjugates each list.
The exterior log moduli sum to \(QU/a\).
At zero perturbation the shift of \(d\) by the even integer \(2Q/q\) modulo \(4Q\) adds \(\pi\) modulo \(2\pi\) to the upper angle.
For a base of modulus \(e^u\) and argument \(\phi\), reflection gives \((e^{nu}-e^{-nu})e^{\mathrm i n\phi}\).
The two signs therefore multiply the unnegated upper difference by \(1-(-1)^n\) and the lower difference by its negative, exactly the exterior convention in v32 (1) with \(a\) there replaced by \(qa\).
The lower angle and depth are both halved.
This proves the formula at lines 87–96 with the factor \(2/(qan)\) for odd \(n\), and exact cancellation for even \(n\) also on the actual lists.

Summing the odd exponents as a geometric progression gives \(H(x)=\sin(2Qx)/\sin x\) off the removable points.
For odd \(n\), \(2Q/q\) cannot divide \(n\), so the denominator at \(qn x_0\) is nonzero.
Differentiation in radians gives \(2Q(-1)^{qn}/\sin(qn x_0)\) there.
The finite sum bounds \(|H|,|H'|,|H''|\) by \(2Q,2Q^2,2Q(4Q^2-1)/3\), respectively.
In particular
\[
 |r^0_{q,n}|\le 4cQ^2 e^{(qn-N)U}+\frac{4Q}{qan}e^{qnU/2}.
\]
The two sums through \(N_q\) are bounded by \(4cQ^2e^{(q-1)U}/(1-e^{-qU})\) and \(4Qe^{(N+q-1)U/2}/(qa(1-e^{-qU/2}))\).
The latter is \(O_{Q,U}(a^{-1/4})\).

At \(n=N_q+j\) an odd \(j\) gives zero.
For an even fixed \(j\), the linear term contributes
\[
 \frac{2e^{qnU}qn\Delta}{qan}H'(qn x_0)
 =2c e^{(q-1+qj)U}H'\big(q(1+j)x_0\big).
\]
Here the arguments differ by a multiple of \(2\pi\).
The quadratic remainder costs \(O_{Q,U,c,j}(n\Delta)\), the reflected upper term is bounded by \(4Qe^{-qnU}/(qan)\), and the lower terms cost \(O_{Q,U,j}(a^{-1/4}/n)\).
All vanish, with no passage to a limit uniform in \(j\).

### Irreducibility and one approximation for all powers (lines 119–173)

The trace polynomial is real by conjugation and has simple roots since equal traces force equality or inversion and the chosen representatives are all exterior.
In \(T^0(2+t)\) one may prescribe the constant numerator modulo nine to be \(3\cdot5^f\) and the remaining nonleading numerators to be zero modulo nine.
The common mesh \(9/5^f\) tends to zero.
The integral translate after clearing has leading coefficient \(5^f\), so its content is a unit at three.
Its primitive part still has leading coefficient prime to three, lower coefficients divisible by three and constant of valuation exactly one.
A rational splitting would give integral factors of positive degree, reducing modulo three to monomials with unchanged positive degrees.
Their constants would force valuation at least two.
Translation preserves irreducibility over \(\mathbb Q\).

For a trace root \(\xi\), multiplying \((2-\xi)(-2-\xi)=\xi^2-4\) over the \(2Q\) embeddings gives \(T(2)T(-2)\).
The second factor reduces to \((-4)^{2Q}\) modulo three, so the norm has valuation one and cannot be the norm of a square.
The quadratic over \(\mathbb Q(\xi)\) is irreducible and \(\xi=\beta+\beta^{-1}\) belongs to \(\mathbb Q(\beta)\).
This gives degree \(4Q\), exactly the degree of \(z^{2Q}T(z+z^{-1})\), whose two extreme coefficients are one and whose symmetry and coefficient ring follow by expansion.

For each fixed \(a\), choose disjoint disks excluding zero and the unit circle, small enough for the specified logarithmic error.
On their finitely many boundaries the reference modulus has positive minimum and the polynomial difference tends uniformly to zero as the mesh shrinks.
Strict disk comparison gives one root per disk with multiplicity.
Reciprocity pairs the inverses and the total log modulus error is at most \(2Qa^{-5}\).
In a powered term through \(2N_q\) the exponent error, also after conjugation and reflection, is at most \(2qan\,a^{-5}=o(1)\).
Dividing by \(qan\) after the exponential estimate and summing over the \(8Q\) occurrences gives
\[
 \sum_{n\le2N_q}|r_{q,n}-r^0_{q,n}|
 \ll_Q a^{-5}\frac{e^{2(N+q-1)U}}{1-e^{-qU}}
 =O_{Q,U}(a^{-2}).
\]
This covers the whole prefix and eventually every fixed translated index with the same approximation.

The splitting field has degree at most \((4Q)!\) by the faithful permutation action in characteristic zero.
The binomial bounds on the integral minimal polynomials of roots of unity of bounded degree leave only finitely many possibilities.
All pairwise ratios tend uniformly to one and distinct roots never have ratio one.
Eventually no such ratio of distinct roots is torsion, so the \(4Q\) embeddings yield distinct images at every positive power simultaneously.
An opposite upper pair would collide at \(4qa\), and the largest upper modulus exceeds every lower modulus.
Thus a maximal upper factor survives in the quotient.

### Interpolation, analytic numerator and pole limits (lines 175–237)

Write \(b=qa\) and \(M=N_q\).
The depths are \(qU+O_Q(a^{-4})\) and \(qU/2+O_Q(a^{-4})\), giving ratios \(3/2\) and \(3/4\) after multiplication by \(M/\log b\).
All occurrences pass the half-log cutoff.
Each exterior conjugate contributes two labels of each depth, so their unsigned total is \(6b\mu=m(X_q)+m(Y_q)\).
Conjugation makes the signed sums real.
In v34 (1) the angle is that of \(1/\gamma\) in turns, so the Fourier phase is \(e^{\mathrm i n\arg\gamma}\).
The cosine density on \(\mathbb R/\mathbb Z\) has exactly the required coefficients through \(M\) and variation at most \(2\sum_{n\le M}|r_{q,n}|\).
The common powering hypothesis for v34 (2) fails here since a negative label already attains maximal modulus greater than one.

For the translated function the added density instead uses the negatives through \(M-1\) and zero thereafter.
This agrees with the sign and cutoff in v41 (8), as the cutoff is one throughout the support.
Indeed
\[
 D_\gamma=-\gamma^{-1}\frac{1-\gamma z}{1-z/\bar\gamma},
 \qquad
 -\frac{zD_\gamma'}{D_\gamma}
 =\frac{\gamma z}{1-\gamma z}-\frac{z/\bar\gamma}{1-z/\bar\gamma}.
\]
Thus \(U_q\) has zero constant and coefficient \((n/M)r_{q,n}\).
Subtraction cancels precisely the required prefix, so division by \(z^M\) gives \((1+j/M)r_{q,M+j}\), including \(r_{q,M}\) at zero.
There is no second division by \(b\).
The unsigned product cancels all possible interior poles and the reflected poles lie outside the closed disk.
On the circle \(zD_\gamma'/D_\gamma=(1-|z_\gamma|^2)/|z-z_\gamma|^2\) is positive of mean one by geometric expansion.
The product and the shift have unit boundary modulus, hence
\[
 \|B_q^*\mathcal F_q\|_{H^1}
 \le \frac{8Q}{bM}+\sum_{n<M,\ n>0}|r_{q,n}|,
 \qquad |B_q^*(0)|=e^{-6b\mu}\to e^{-6qQU}>0.
\]
For the radial means, Poisson averaging of the real and imaginary parts of the analytic product followed by the triangle inequality gives the same bound.

Summing the two tails gives precisely \(\gamma^M\) and \(-\bar\gamma^{-M}\) over the respective denominators at lines 211–214, with weight \(\epsilon_\gamma/(bM)\).
The unreduced common denominator has degree \(16Q\), constant one and convergent coefficients since the powered log errors tend to zero.
The numerator has degree at most \(16Q-1\).
Its coefficients are therefore obtained by a finite convolution using only the translated orders \(0,\ldots,16Q-1\), where \(1+j/M\to1\).
This gives local uniform convergence off the limiting denominator zeros even when summands diverge separately.
No convergence at a cancelled denominator zero is needed.

After division by \(e^{qUj}\), shifting \(j\) by \(2Q/q\) preserves parity and negates the derivative at the sampled zeros by shifting the angle by \(\pi\).
This also verifies the stated period \(4Q\).
The nonzero constant repeats at multiples of that period in the rescaled list.
Consequently the rational limit with denominator \(1-e^{4QqU}z^{4Q}\) cannot be a polynomial.
All surviving poles are simple and have modulus \(e^{-qU}\).
A small positively oriented circle isolating one of them and avoiding all limiting denominator zeros has limiting integral \(2\pi\mathrm i\) times a nonzero residue.
Uniform boundary convergence forces an actual pole inside eventually.
For \(R_q=M/\log b\to3/(2qU)\) the lift has real part \(-R_q\log|z|\) and imaginary part \(R_q(\theta-\arg z+2\pi k)\).
Taking the disk small puts the real parts in \([5/4,7/4]\) eventually, and choosing \(k\) bounds the imaginary part by \(\pi R_q\).
A fixed sufficiently tall rectangle therefore works for every angle eventually, which implies the claimed probability bound.

At \(q=Q\), \(H'(Q(1+2j)x_0)=2Q(-1)^{Q+j}\).
Summing the even orders gives the denominator \(1+e^{2QU}z^2\).
With \(c=e^{-(Q-1)U}/(4Q)\) the constant is \((-1)^Q\) and the quadratic coefficient is \((-1)^{Q+1}e^{2QU}\), of magnitude strictly between one and two, including for \(Q=1\).
At each upper limiting angle the unnegated list has \(q\) occurrences since \(d\) ranges over the odd classes modulo \(4Q\) projected modulo \(4Q/q\).
Negation gives \(q\) of the opposite sign there.
Order one is compatible with the bound \(q\) from counting one sign of such a balanced cluster.
This comparison uses no conclusion about an integral limit from v51, whose scale is capped by the exterior count and whose orders come from occupied ranks.

### Actual coefficients, costs and scope (lines 239–291)

Put \(L_q=t_{2b}-t_b\).
The coefficients of \(z\) in \(X_q,Y_q\) are \(-L_q,L_q\), respectively.
The difference and quotient both have linear coefficient \(-2L_q\), and the unique constant-one formal root of the quotient has linear coefficient \(-2L_q/b\).
In the full trace inversion adds the opposite radial exponential with the same angular sum by symmetry of \(J\).
This gives the two hyperbolic cosines at lines 249–254, with error \(O_{Q,U}(a^{-4})\) from the root matching.
For \(q=1\), \(H(x_0)=0\) and \(H(x_0/2)=1/\sin(x_0/2)>0\), giving the asserted negative limit.
For even \(q\), both angular sums vanish at \(\Delta=0\).
The derivative ratio is \((-1)^{q/2}\sin(qx_0)/\sin(qx_0/2)=2(-1)^{q/2}\cos(qx_0/2)\).
Thus the linear coefficient in \(\Delta\) is
\[
 2qH'(qx_0)\big(\cosh(qU)-(-1)^{q/2}\cos(qx_0/2)\cosh(qU/2)\big)>0
\]
since \(H'(qx_0)>0\) and \(\cosh(qU)>\cosh(qU/2)\).
The error \(O_{Q,U}(\Delta^2+a^{-4})\) is \(o(\Delta)\).
Consequently the first root coefficient has magnitude comparable to \(a^{-1}\) for \(q=1\) and to \(a^{-3/2}\) otherwise.
It is eventually nonintegral in every case.
Multiplication of the root by a constant-one integral cyclotomic quotient adds an integer there, as happens for corrections \(A^b,B^b\) to the pair.

Each product has \(8Q\) bounded bases, so the sum of the two coefficient lengths is bounded by \(2(1+e^{QU+1})^{8Q}\) eventually.
Its logarithm bounds the difference measure from above.
The finitely many levels admit a common lower bound \(|2L_q|\gg_{Q,U,c}a^{-1/2}\).
Centered Jensen on \((X_q-Y_q)/z\) bounds the measure from below by \(\log|2L_q|\ge-\tfrac12\log a-O_{Q,U,c}(1)\), even with circle zeros.
Dividing by \(b\) proves the limit zero without assuming nonnegativity.

For a prescribed finite family take \(Q\) first.
The limits \(6qQU\) are positive and at most \(6Q^2U\), so the additional strict smallness condition permits one common upper bound below \((\log 2)/8\).
No growing family or growing degree is covered.
All roots tend to one, so bounded denominators on a subsequence would put the coefficients in a fixed discrete lattice converging to those of \((z-1)^{4Q}\), forcing equality and contradicting irreducibility.
The least denominator \(D_a\) is a power of five and tends to infinity.
The cleared polynomial is primitive since any common factor divides its leading coefficient \(D_a\) and would reduce that denominator.
Its logarithmic measure is \(\log D_a+\mu\).
The example rules out pole exclusion from the listed rational tests alone.
It neither supplies the integral Euler data of v41 and v51 nor resolves either alternative of the unrestricted Lehmer problem.

### Source completeness and prior findings

I found no unresolved source issue at the scope used.
I accept the recorded [Den09 v1, §1, pp. 1–2](../literature/Den09/Yin_U001.md#mahler-measure) convention and [Hay59, Part I, §1.2, (1.2), printed pp. 1–4](../literature/Hay59/Yin_U001.md#hay59-u001) for probability arclength, natural logarithms and centered Jensen.
The height wording in Den09 and the defective general display in the electronic Hay59 text play no role.
I used [Sha23, Corollary 7.44, pp. 83–84](../literature/Sha23/Yin_U001.md#rouche-disk) with strict boundary domination and multiplicity.
For the contour step I checked [Sha23, May 14, 2023, p. 73, Corollary 7.26 and (7.6)](../../literature/pdf/Sha23.pdf#page=73) directly for a circle free of poles and a finite interior pole set.
I checked the statements and arguments in Conrad's [Con26d, Appendix A, Theorems A.2 and A.4, pp. 6–8](../../literature/pdf/Con26d--author.pdf#page=6) directly.
The primitive factorization and nonmonic criterion apply after removing content as above.
The [monic source unit](../literature/Con26d/Yin_U001.md#con26d-u001) alone would have insufficient scope.

For the analytic estimates I checked the [Smy71, §3 factor convention](../literature/Smy71/Yin_U001.md#smy71-inner-products), [GMR18, arXiv v2, §7, p. 14, (7.2)–(7.4)](../literature/GMR18/Yin_U001.md#gmr18-u001) through v29 and [ABR01, pp. 12–15](../literature/ABR01/readme.md#selected-poisson-attribution) for the positive disk kernel of mass one reproducing continuous harmonic data.
The factor in v29 is \(-\gamma D_\gamma\), which leaves the logarithmic derivative unchanged.
These checks use the indicated source evidence at statement and application depth except for the direct readings specified above.
I did not re-audit entire source proofs or perform proof-assistant verification.

I compared the applicable bindings and passages in [R1548](Yin_R_G1548_v1.md#finding) for the derivative, [R1550](Yin_R_G1550_v1.md#finding) for the polygon precedent and nonmonic attribution, [R1551](Yin_R_G1551_v1.md#finding) for the signed exterior data and [R1557](Yin_R_G1557_v1.md#finding) for the Fourier premise.
The derivative and Appendix locators discussed there are present in v29 and v31.
I compared [R1563](Yin_R_G1563_v1.md#finding) for the translated normalization and [R1572](Yin_R_G1572_v1.md#finding) for the local order bound strictly above the transition.
No earlier arithmetic conclusion, rank estimate or pole exclusion is a premise of this construction.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v53 statement](../../claims/Yin_C_G0917_v53.md#statement) | Entire fixed statement, simultaneous choices, (15), normalization, limits and both nonintegrality assertions. |
| [Finding](#finding) | [v53 polygon](../../claims/Yin_C_G0917_v53.md#polygon) | Full lists, angle and sign conventions, derivatives, prefix sums, parity and fixed-offset errors. |
| [Finding](#finding) | [v53 realization](../../claims/Yin_C_G0917_v53.md#realization) | One common mesh, valuations, norm, degree, matching, perturbations through twice each endpoint, all powers and survival. |
| [Finding](#finding) | [v53 poles](../../claims/Yin_C_G0917_v53.md#poles) | Both interpolations, exact weighted shift, analytic norms, rational convergence, residues, lifts, probability and top level. |
| [Finding](#finding) | [v53 arithmetic](../../claims/Yin_C_G0917_v53.md#arithmetic) | Full traces, two cases of the first coefficient, cyclotomic corrections and both measure bounds. |
| [Finding](#finding) | [v53 scope](../../claims/Yin_C_G0917_v53.md#scope) | Finite windows, prescribed orders, denominator growth, primitive cost and limits of the example. |
| [Finding](#finding) | [v29 derivative](../../claims/Yin_C_G0917_v29.md#derivative) | Single factor, constant scaling and positive boundary derivative of mean one. |
| [Finding](#finding) | [v31 polygons](../../claims/Yin_C_G0917_v31.md#polygons) | Reference rotation precedent only. |
| [Finding](#finding) | [v31 mesh](../../claims/Yin_C_G0917_v31.md#mesh) | Restricted rational approximation precedent and Appendix A locator only. |
| [Finding](#finding) | [v32 exterior data](../../claims/Yin_C_G0917_v32.md#statement) | Formula (1) for the signed reflected differences only. |
| [Finding](#finding) | [v34 interpolation](../../claims/Yin_C_G0917_v34.md#statement) | Formula (1), inverse angles, variation and distinction from the powering premise of (2). |
| [Finding](#finding) | [v41 indices](../../claims/Yin_C_G0917_v41.md#indices) | Contrast with the integral occupied-rank choice only. |
| [Finding](#finding) | [v41 witness](../../claims/Yin_C_G0917_v41.md#witness) | Factors and normalization in (8), support of the added measure and limits of correspondence with (7)–(9). |
| [Finding](#finding) | [v51 statement](../../claims/Yin_C_G0917_v51.md#statement) | Rotated pair with trivial corrections and small-window comparison only. |
| [Finding](#finding) | [v51 scales](../../claims/Yin_C_G0917_v51.md#scales) | Upper and lower signs, depths, occupied indices and capped scale for comparison. |
| [Finding](#finding) | [v51 multiplicity](../../claims/Yin_C_G0917_v51.md#multiplicity) | Compatibility with the one-sign order bound for balanced clusters only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic polynomial measure including the leading coefficient. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen, interior multiplicities and boundary zeros. |
| [Finding](#finding) | [Con26d Appendix A](../../literature/pdf/Con26d--author.pdf#page=6) | Theorems A.2 and A.4 on pages 6–8 at the primitive nonmonic scope. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 on the disjoint disks at each fixed input. |
| [Finding](#finding) | [Sha23 contour](../../literature/pdf/Sha23.pdf#page=73) | Corollary 7.26 and simple residue formula for pole persistence. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-inner-products) | Finite Blaschke normalization only. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Section 7 attribution for the single logarithmic derivative. |
| [Finding](#finding) | [ABR01](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk Poisson representation and mass one for the radial mean bound. |
| [Finding](#finding) | [G0001](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and comparison only. |
| [Finding](#finding) | [G0002](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer question for scope comparison only, without completion review. |
