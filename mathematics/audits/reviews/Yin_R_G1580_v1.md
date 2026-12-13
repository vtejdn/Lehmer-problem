---
author: Yin
---

# Independent review of moving and constant real parts of zeros for the rotated difference

<a id="finding"></a>
## Independent whole-proof finding

**I recommend acceptance of [C0917 v56](../../claims/Yin_C_G0917_v56.md#statement) for the stated alternative, (15)–(17), the divergence criterion and the examples.**
I found no mathematical gap or unresolved source premise at this scope.
The finding applies to the 14,313-byte text, lines 1–208, SHA-256 `A17645497A056C3326AEC6A8FB2A7F3277B4B13F22FA65FE3A05997F5DEBF8ED`.
It makes no assessment selection or adoption.

There is one locator issue for any later selection.
The explicit `scope` anchor and the heading `## Scope` on lines 202–203 both resolve to `#scope` under the repository checker.
The whole-file binding below includes lines 202–208 at the stated digest.
The [statement](../../claims/Yin_C_G0917_v56.md#statement) already contains the divergence implication and examples.
The duplicate locator has no effect on their mathematical validity.

At 2026-12-13T00:41 UTC I reached this finding as an independent Codex reviewer for Yin, the human record author.
I took no part in developing or repairing the argument and received no proposer discussion, defense or earlier verdict on v56.
I worked from the fixed text, the stated review questions and the mathematical inputs, forming my findings on the proof and its dependency premises before consulting the earlier project reviews.
I then compared the selected findings and their bindings at the scopes indicated below.

### The subsequence and the circle comparison

The full lists, signs, independent corrections and scale in lines 10–29 agree with [v51](../../claims/Yin_C_G0917_v51.md#statement).
For house \(H_P>1\), bases of modulus \(H_P^{2a}\) cannot be supplied by the lower power or the corrections.
Opposite bases at the upper power would collide at \(4a\), contrary to degree preservation.
Thus each difference is nonzero and integral, with nonnegative logarithmic measure.
The choice \(A=B=1\) gives finiteness.
On a bounded-cost subsequence, choosing within one of each infimum gives a common linear bound without requiring attainment.

The mass is at most \(2a_i\mu_i\le M_0/3\).
Extracting the masses and, for a positive limiting mass, applying [compactness for probabilities](../literature/Wal18/Yin_U001.md#wal18-u001) after normalization suffices on the compactification.
A vanishing mass gives the zero limit.
The bound \(\eta_i([0,t])\le t\) follows from at most \(k_i\) terms of weight at most \(t/k_i\).
Continuous cutoffs there and in the tails using (8) exclude both endpoint atoms.
Consequently \(\pi_*\eta\) is defined without choosing values at the endpoints or passing a discontinuous projection through weak convergence.
The eventual inclusion for each fixed \(\delta\) and (8) persist on every further extraction.

I checked the [intermediate assertion of v51](../../claims/Yin_C_G0917_v51.md#tightness) for this same prescribed limit.
At \(R=\min(N/\log a,k)\) the [fixed-rank spacing](../../claims/Yin_C_G0917_v51.md#scales) is \(O_T(R)\) and the horizon satisfies \(h/R\to\infty\), \(h/N\to0\).
Using the same bijection throughout each [balanced component](../../claims/Yin_C_G0917_v51.md#matching) at a given step gives [injectivity for each fixed stopping step](../../claims/Yin_C_G0917_v51.md#iteration).
The relative errors bounded by a constant times \(a^{-2\delta}(3/8)^j\) are summable, preserving the depth comparison.
At any smaller scale \(1\le S'=o(R)\), a hit in a fixed positive-depth rectangle requires a terminal depth \(\gg1/S'\) outside the discarded angles.
Since \(k/S'\to\infty\), (8) makes the [smaller-scale probability](../../claims/Yin_C_G0917_v51.md#smaller) tend to zero after the exceptional angle bound is sent to zero.
This uses the local contour estimates before any global powering condition on negative occurrences.
The short presentation and zero-face divisibility yield the ordered integral pair, with the [original witnesses](../../claims/Yin_C_G0917_v51.md#witness) giving \(m(Q')\le M_0\) and an integrable absolute quotient.
A constant denominator would give a uniform bound on numerator length.
Choosing a fixed rank \(T\) beyond that bound plus the deleted ranks places too many nonzero integer coefficients within the agreement horizon, since \(O_T(R)=o(l_i)\).
The [specialization argument](../../claims/Yin_C_G0917_v36.md#reciprocity) gives reciprocity up to sign since \(M_0\) is below the logarithm of the plastic number.
The zero face, coprimality and integrability exclude zero-width factors and almost surely exclude axis zeros, as required in lines 79–80.

The local singularity of order \(n\) contributes \(2\pi n\) to the plane Laplacian.
The bounded-interval logarithmic square estimate, Haar translation in imaginary time and \(\int\psi''=0\) give (18) with that factor.
Local finiteness by smooth majorants and the Borel extension in [v51](../../claims/Yin_C_G0917_v51.md#moments) cover singletons as well as intervals.
Reciprocity adds only a linear term under \(v\mapsto-v\), so \(U''\) is symmetric.
The axis has zero mass.

In [v51 (12)](../../claims/Yin_C_G0917_v51.md#transfer) the restriction to \(v>\rho\) is essential.
On a sufficiently small disk there, \(v_+-2v_-+\rho<0\) makes the linearization error tend to zero.
Testing the principal part after multiplication by the polynomial of negative lifts bounds its order by their number.
[Truncation](../../claims/Yin_C_G0917_v51.md#probability) precedes sending the angle error to zero, and [averaging all lifts](../../claims/Yin_C_G0917_v51.md#charges) gives \(1/(2\pi R)\) per occurrence.
The two negative depths are \(u_\beta,u_\beta/2\), with a summable \(O(2^{-j})\) tail over stopping steps.
This gives the two lists of dilations without a multiplicity loss.
If \(\tau=0\), the strict upper region is empty of mass by tightness.
There is no mass in \((0,\rho)\), and \(b_0=\omega((0,\infty))>0\).
Concentration at a positive transition would give \(b_0\int v^2\,d\omega=m(Q')^2\le M_0^2<1/40\), contradicting v51 (11).
Thus \(0<\tau\le1\), including when \(\rho=0\).

For dilation by \(b\), weighting its pushforward of \(\sigma\) by \(v\) gives \(b(T_b)_*(v\,d\sigma)\).
Here \(v\,d\sigma=(T_\tau)_*\eta\) is finite even if \(\int x\,d\eta=\infty\).
Enlarging the right side to all positive depths and projecting gives the translation by \(+\log_2\tau\), since both dyadic lists project without further shift.
Their weights sum to \(2+1=3\).
This verifies (19) with the transition excluded on the left.

### Simple zeros, variation and reflection

The derivative of the restriction is \(-(D_\lambda H)_\chi\).
The positive last weight keeps the last term of \(D_\lambda H\) while the initial term disappears.
Additivity of ordered exponent ranges precludes divisibility by the irreducible \(H\), even with ties among weights.
The [complex coprime-pair assertion](../../claims/Yin_C_G0917_v36.md#coprime) applies on the whole plane, so almost every restriction has only simple zeros.
Its resultant argument uses a separating coordinate with unit end coefficients.
The holomorphic product over zeros on a disk with zero-free boundary detects common zeros on a null set, and countably many disks suffice.
This gives simultaneous simplicity without taking a union of null sets over individual zeros.
It is simplicity for \(H\), allowing repeated factors in \(Q'\).

Almost surely both extreme weight sums survive.
A zero-free restriction would have an entire logarithm whose real part has a linear upper bound.
The Fourier coefficient bound on circles in [v36](../../claims/Yin_C_G0917_v36.md#reflection) kills all terms of degree at least two, incompatible with slopes \(0,-w_H\) at the two ends.
Hence each factor has a simple zero for some character.

For any such local zero the positive boundary minimum gives strict [Rouché comparison](../literature/Sha23/Yin_U001.md#rouche-disk) under small phase changes.
The count stays one with multiplicity, and the contour integral in line 122 gives the unique zero analytically in the angles.
If its real part varies, a nonzero partial derivative persists on a neighborhood.
Even if the real part vanishes at the first point, motion in that coordinate supplies a point with nonzero real part and nonzero derivative.
On a smaller box the absolute real part \(x\) has derivative of fixed sign with \(0<c_1\le|\partial x|\le C\) in that coordinate.
An interval strictly between the two slice endpoint values at the central parameters remains covered for a positive volume of transverse parameters, also in dimension one with empty transverse coordinates.

For Borel \(B\subset J\) the slice preimage has length at least \(|B|/C\).
The disk admits a normalized \(\psi\) with positive minimum on its imaginary projection.
The branch contributes at least once to the count for \(Q'\) outside the null set of identically zero restrictions.
Thus (18) and the product Haar measure give \(\omega(B)\ge c_2|B|\) for a fixed \(c_2>0\), using symmetry on the negative side.
This forces a subinterval above \(\rho\).
On a smaller such interval with lower endpoint \(l>0\) and injective \(\pi\), the derivative is at most \(1/(l\log 2)\).
The weighted projected measure therefore dominates \(c_2 l^2\log 2\) times length on its image.
Equation (19) gives the arc condition after dividing by three and undoing the translation.

If that condition fails, each simple branch has constant real part \(c\).
Its open phase box gives positive probability and, by (18), an atom at \(c\ne0\).
For this fixed \(c\) the reflected restriction is \(\overline{H_\chi(2c-\bar s)}\).
The common zero on a positive-measure set forces association of the two irreducibles by the same coprimality lemma.
The shift is \(-\gamma_H\) and the scalar is both \(\overline{b_H}e^{-2cw_H}\) and \(1/b_H\).
Thus \(c=\log|b_H|/w_H\) is unique for this factor without any countability premise on allowed lines.
By symmetry \(|c|\) is an atom at the positive transition or strictly above it.
In the latter case the unprojected comparison on that singleton forces a positive summand, hence \(|c|=\tau 2^{-j}v\) with \(v\in A_\eta\) and \(j\ge0\).
This uses actual atoms, even for dense carriers or additional diffuse mass.

A single late specialization preserves the order on the finite union of the supports of \(Q'\) and all its normalized factors.
The normalized factors reverse to monic divisors of a monic integral polynomial, making all their coefficients algebraic integers.
Galois permutes normalized factors by unique factorization and preserves each conjugated support, hence the width.
Applying the preceding argument separately to each image excludes every neutral conjugate of \(b_H\).
The absolute norm forces an expanding conjugate \(\alpha\).
Selecting distinct factor occurrences for the distinct conjugates and using the [two-end Jensen bound](../../claims/Yin_C_G0917_v36.md#means) on every factor gives \(0<m(\alpha)\le m(Q')\).
The integral constant term has absolute value one since \(e^{M_0}<2\).
Also \(M_0<1/8<\log(5/4)\) and the plastic number exceeds \(5/4\).
Thus [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) applies to \(\alpha\ne0,1\) and proves reciprocity.
This verifies (15) with one common width for the chosen orbit.

### Algebraic ratios and the strict class bound

I checked the typeset statement of [Wal21, §5.2, Theorem 5.3, p. 29, update of 26 April 2021](https://webusers.imj-prg.fr/~michel.waldschmidt/articles/pdf/IntroductionTranscendentalNumbers.pdf#page=29).
It gives independence over \(\overline{\mathbb Q}\) even with \(1\) adjoined to the rationally independent logarithms.
I also checked the exact homogeneous statement and the notation \(\mathcal L\) in [Wal92, IMSc Report 116, Theorem 1.1, PDF p. 4, file dated 29 August 2016](../../literature/pdf/Wal92--2016.pdf#page=4).
I accept Baker's theorem at this explicit statement level only.
I inspected no proof of it.

For an algebraic conjugate \(z\ne0\), \(|z|=\sqrt{z\bar z}\) is positive algebraic.
Two positive logs of such moduli with algebraic ratio are dependent over \(\overline{\mathbb Q}\), hence over \(\mathbb Q\) by Baker, giving rational ratio.
Within each class of atoms in (15) the scale \(w_H\tau\) cancels, leaving an algebraic ratio of atom locations times a rational power-of-two factor.
There are at most \(s+1\) rational classes of positive logs including the possible transition.
This argument applies Baker only to the actual logs.

For clarity, let \(n=\deg\alpha\), \(\mu=m(\alpha)\).
I checked [C0345 v916 (3)](../../claims/Yin_C_G0345_v916.md#statement) before compression.
Within one nonempty rational class of \(\ell\) exterior roots write the logs as \(h w_j\) with positive integers \(w_j\).
Pairing with complex conjugates gives exact products \((e^{2h})^{w_j}\) and both coordinate lists are injective, including real roots.
The generator \(e^{2h}>1\) is an algebraic unit since a positive power is an algebraic unit.

In v916 write \(S=\sum w_j\), \(H_1=\sum 1/w_j\), \(W=\max w_j\) and \(D=\deg e^{2h}\).
The sign sums bound each generator log in absolute value by \(2\mu/S\), and averaging the largest weight bounds their absolute sum by \(4D\mu/(nW)\).
The [quadratic lower bound](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) therefore gives \(1/10\le 8D^2\mu^2/(nSW)\), or \(D\ge\sqrt{nSW}/(\sqrt{80}\mu)\).
A pair fixes its exponent by the maximum conjugate modulus, and at most \(w_j\) generator images give the same power.
The reciprocal weights consequently bound each matrix entry by one.
Its row sum \(r=DH_1/n\) is at least \(\ell^{3/2}/(\sqrt{80n}\mu)\) by \(SH_1\ge\ell^2\) and \(W\ge S/\ell\).
Cancellation of the weights in the product logs and the opposite sign mass at most \(\mu\) give the row bound \(2\mu/\ell+\mu/r\) for each absolute root log.
Applying the same quadratic lower bound to \(\alpha\) gives \(1/10\le2t^2(2+\sqrt{80}\,t)\) for \(t=\mu\sqrt{n/\ell}\).
At \(t=1/8\) the right side is \((4+\sqrt5)/64<1/10\).
Hence \(n/(2(s+1))\le\ell<64n\mu^2\) for a largest class, proving the strict (16) since \(\mu\le M_0\).

### Compression, independent roots and (17)

The [class products in v61](../../claims/Yin_C_G0345_v61.md#fibers) apply to any positive exterior count.
The common class size \(f\) follows from Galois transitivity.
Each product equals the \(f\)-th power of a representative times a root of unity.
Two products with torsion quotient would identify their classes.
They form a single inverse-stable orbit of degree \(d=n/f\), without neutral roots, preserving the total positive log sum and multiplying distinct positive logs by \(f\).
This includes \(f=1\).
Write \(\gamma\) for the compressed unit.
In the [label convention of v264](../../claims/Yin_C_G0345_v264.md#labels) each label is exactly an inverse pair, since a torsion product with a different partner would give a torsion quotient with the inverse.
There are \(d/2\) labels with one exterior choice each.

For finite \(r_\eta\), all compressed positive logs lie in
\[
 f w_H\tau\,\operatorname{span}_{\overline{\mathbb Q}} A_\eta
       +\overline{\mathbb Q}\,f w_H\rho .
\]
Multiplication by any nonzero complex scalar is an invertible \(\overline{\mathbb Q}\)-linear map on \(\mathbb C\).
A rationally independent sublist of these actual logarithms remains independent over \(\overline{\mathbb Q}\) by Baker.
Its size is therefore at most \(r_\eta+1\) even if the atoms and scales are transcendental.

At bounded degree and measure at most one, the monic integral coefficients are bounded by the binomial coefficients times \(e\).
The resulting finite list has a positive minimum among its positive measures whenever that subset is nonempty.
Thus \(d\to\infty\) uniformly as \(M_0\downarrow0\).
The fixed bound \(M=1\) in [v270](../../claims/Yin_C_G0345_v270.md#statement) applies at this compressed degree.
Distinct labels give independent roots since any equality of nonzero powers would force equal absolute exponents by equality of their positive heights.
The first image fixes the translated block and leaves at most \(2b\) choices for the second root image.
The [height product estimate](../literature/AD99/Yin_U001.md#ad99-u001) thus uses joint degree at most \(2db\), individual heights \(m(\gamma)/d\) and logarithmic exponent \(2(3(3!)^2-2)=212\).
This gives \(b\gg d/(\log(3d))^{212}\) for each nonsingleton block, so \(u\ll(\log(3d))^{212}=o(d)\).

I checked that the omission conclusion is global.
The [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) concern the same compressed labels at fixed \(M\).
In [v270](../../claims/Yin_C_G0345_v270.md#partition), \(b!/2>u!\) forces the block kernel to project onto at least \(A_b\) in each block.
Diagonally linked commutator factors would yield equal-stabilizer blocks of size between two and \(u\) by the natural point matching for \(b\ge9\), violating the size bound.
The independent alternating actions yield uniform independence of subsets of basis size in each block.
An intermediate rank from \(2\) to \(b-2\) would give a projective frame in the columns or their dual fixed pointwise by a three-cycle moving another point, which is impossible.
The perfect lift for a single block fixes the roots outside it since the permutations within their two-element fibers form an abelian group.
Thus the contribution of the block to a global relation is fixed, being the negative of the sum outside.
The internal relation space has dimension at most one and, if a line, is fixed pointwise by perfectness.
By transitivity a signed fixed vector is determined by one coordinate, so this line would exhaust the fixed space.
Averaging over the lift then shows that the quotient has no nonzero invariant image in this case.
With zero internal kernel the coefficient vector itself must be invariant.
In both cases the absolute coefficients are constant within each block.
One omitted coordinate per block kills every such relation, including relations across blocks.

The \(d/2\) exterior roots form at least \(d/4\) groups of size one or two under complex conjugation.
Removing every group hit by one of the \(u\) omissions loses at most \(u\) groups, even if a pair crosses blocks.
Clearing denominators, doubling and exponentiating a relation on the remaining logs gives a product of integer powers of real squares and nonreal conjugate products equal to one.
Disjointness and independence of the surviving roots force all coefficients to vanish.
Thus \(r_\eta\ge d/4-u-1\), in particular \(r_\eta\ge d/8\) for all sufficiently large \(d\).

The [unnumbered theorem of Vou96](../literature/Vou96/Yin_U001.md#height) gives \(M_0\ge m(\gamma)=m(\alpha)>\tfrac14(\log y/y)^3\) at the compressed unit, with \(y=\log d\).
For \(y>e\) this gives \(y>A\log y>A\) where \(A=(4M_0)^{-1/3}\).
Consequently
\[
 \log r_\eta\ge y-\log 8>A\log A-\log 8
 =\frac{M_0^{-1/3}}{3\sqrt[3]{4}}
    \big(\log(1/M_0)-\log4\big)-\log8 .
\]
This proves (17) for each strictly smaller positive coefficient with a threshold depending only on \(\theta\).
Infinite rank satisfies it immediately.
No endpoint estimate at equality is needed.

### Measure types and limits of the finding

On compact dyadic annuli \(\pi\) is Lipschitz into the circle.
A null carrier therefore maps into a null set by countable union.
A singular projected measure cannot dominate length on an arc, as seen by removing that carrier from the arc.
For an atomless singular limit, including zero, (16) would require \(M_0>1/(8\sqrt2)>(\log2)/8\).
This exclusion concerns limits along bounded-cost subsequences.
Singular measures with atoms still require the arithmetic tests.
Failure of arc domination also permits absolutely continuous mass, for example a density supported on a positive-length nowhere dense compact set inside \((1,2)\).
Its projection misses an open subarc of every arc.
This illustration concerns the test alone and asserts no realization by conjugates.
The proof also handles mixtures, and gives no arithmetic conclusion from this alternative when arc domination holds.

Failure of divergence produces a bounded-cost subsequence and then a limit as above.
The stated exclusion for every subsequential limit contradicts this, with (17) used only inside its asymptotic range.
There is no general tightness assertion, exclusion of arcs, bound on the number of rational classes or resolution of [G0001](../../tasks/Yin_T_G0001_v1.md#contract).

### Evidence and source limits

I checked mathematical applicability against the current fixed passages, including the explicit zero-endpoint clarifications in v51 and v52 and the scope clarification in v916.
I use earlier independent evidence only for the corresponding unchanged reasoning, without assuming that files with appended decisions have the original review digests.
The hypothesis of carriage by finitely many rational classes in [v52](../../claims/Yin_C_G0917_v52.md#lines) serves only for comparison.
Here the local box supplies the event for reflection directly.
The definition reference from v916 to v52 creates no reverse dependence on the new conclusion.

I found the sources adequate at the identified statement and application scopes.
I used [Den09](../literature/Den09/Yin_U001.md#mahler-measure) for the Haar and Jensen conventions, always retaining total logarithmic measure.
For the earlier interpolation, localization, capacity and permutation group inputs I relied on the fixed reviews below within their recorded limits.
I checked the interfaces used here without repeating every upstream proof or auditing external proofs.
This is a mathematical review without proof-assistant verification.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C0917 v56 statement](../../claims/Yin_C_G0917_v56.md#statement) | Entire fixed alternative, hypotheses, definitions, (15)–(17), all quantifiers, examples and divergence implication. |
| [Finding](#finding) | [v56 projection](../../claims/Yin_C_G0917_v56.md#projection) | Prescribed limit, denominator, Borel identity (18), transition, two dilations and finite comparison (19). |
| [Finding](#finding) | [v56 variation](../../claims/Yin_C_G0917_v56.md#variation) | Factorwise simplicity and existence, local branches, uniform interval, Borel lower bound and projection of both signs. |
| [Finding](#finding) | [v56 fixed lines](../../claims/Yin_C_G0917_v56.md#fixed) | Positive probability, reflection, singleton transfer, extreme coefficients, common width, integrality, measure, unit and reciprocity in (15). |
| [Finding](#finding) | [v56 arithmetic](../../claims/Yin_C_G0917_v56.md#rank) | Both Baker applications, (16), compression, global omissions, independent logs, degree uniformity and all constants in (17). |
| [Finding](#finding) | [v56 whole text](../../claims/Yin_C_G0917_v56.md) | Entire hashed proof including Scope, lines 202–208, covering the subsequence contradiction, strict ranges, mass types and limits. |
| [Finding](#finding) | [v51 data](../../claims/Yin_C_G0917_v51.md#statement) | Original full powers, signs, corrections, window, exterior weights and exceptional sets. |
| [Finding](#finding) | [v51 tightness](../../claims/Yin_C_G0917_v51.md#tightness) | Conditional result for each prescribed limit under (8) alone, including endpoint control. |
| [Finding](#finding) | [v51 denominator](../../claims/Yin_C_G0917_v51.md#denominator) | Ordered group, limiting weights, reduced integral pair, nonconstancy, measure, reciprocity, axis exclusion and positive widths. |
| [Finding](#finding) | [v51 orders](../../claims/Yin_C_G0917_v51.md#multiplicity) | Original witness normalization and order controlled by negative lifts above the transition. |
| [Finding](#finding) | [v51 moments](../../claims/Yin_C_G0917_v51.md#moments) | Entire real line in (18), symmetry, local finiteness, (10)–(11) for positivity of the scale. |
| [Finding](#finding) | [v51 transfer](../../claims/Yin_C_G0917_v51.md#transfer) | (12) on its open domain, both negative depths, truncation and summation over stopping steps. |
| [Finding](#finding) | [v51 transition](../../claims/Yin_C_G0917_v51.md#conclusion) | Exclusion of zero dilation, no domination assumed at the transition. |
| [Finding](#finding) | [v36 coprimality](../../claims/Yin_C_G0917_v36.md#coprime) | Complex coefficients, simultaneous whole-plane null set and analytic contour dependence. |
| [Finding](#finding) | [v36 means](../../claims/Yin_C_G0917_v36.md#means) | Two-end estimate (1), integrability and additivity over all occurrences. |
| [Finding](#finding) | [v36 existence](../../claims/Yin_C_G0917_v36.md#reflection) | Extreme weight sums and impossibility of a zero-free restriction. |
| [Finding](#finding) | [v52 reflection](../../claims/Yin_C_G0917_v52.md#reflection) | Positive-probability line event onward, with the event supplied locally in v56. |
| [Finding](#finding) | [v52 coefficients](../../claims/Yin_C_G0917_v52.md#arithmetic) | Common specialization, Galois orbit, norm and measure through reciprocity only. |
| [Finding](#finding) | [C0345 v916](../../claims/Yin_C_G0345_v916.md#statement) | Strict (3) for the original reciprocal unit without neutral roots, allowing torsion quotients. |
| [Finding](#finding) | [v916 degree](../../claims/Yin_C_G0345_v916.md#degree) | Generated unit and the two logarithm estimates in (4). |
| [Finding](#finding) | [v916 rows](../../claims/Yin_C_G0345_v916.md#rows) | Row estimates (5)–(6), power collisions and strict constant. |
| [Finding](#finding) | [v916 application](../../claims/Yin_C_G0345_v916.md#applications) | Conjugate pairing and largest rational class. |
| [Finding](#finding) | [C0855 v2](../../claims/Yin_C_G0855_v2.md#raw-p-two-norm-descent) | (SC17)–(SC20) for nontorsion units at actual degree in v51 and v916. |
| [Finding](#finding) | [C0345 v61](../../claims/Yin_C_G0345_v61.md#fibers) | Class products at arbitrary positive exterior count, equal sizes, preserved orbit properties and exact measure. |
| [Finding](#finding) | [v264 labels](../../claims/Yin_C_G0345_v264.md#labels) | Compressed degree, multiplicative labels and inverse pairs. |
| [Finding](#finding) | [v264 blocks](../../claims/Yin_C_G0345_v264.md#block) | Joint degree and exponent 212 for every nonsingleton block. |
| [Finding](#finding) | [v270 statement](../../claims/Yin_C_G0345_v270.md#statement) | Uniform fixed bound one, block count and arbitrary representative choices after omission. |
| [Finding](#finding) | [v270 partition](../../claims/Yin_C_G0345_v270.md#partition) | Independent alternating factors on the compressed labels. |
| [Finding](#finding) | [v270 independence](../../claims/Yin_C_G0345_v270.md#rank) | Signed action, projective ranks, perfect lifts and simultaneous independence across blocks. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms and probability normalization. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Proposition 7.2.4 for compact probability limits. |
| [Finding](#finding) | [Sha23](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 on a strictly controlled disk boundary with multiplicity. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Printed p. 169, algebraic integer exclusions and strict product threshold. |
| [Finding](#finding) | [Wal21](../../literature/pdf/Wal21.pdf#page=29) | Theorem 5.3, explicit independence statement only. |
| [Finding](#finding) | [Wal92](../../literature/pdf/Wal92--2016.pdf#page=4) | Theorem 1.1 and its notation only, homogeneous independence over the algebraic numbers. |
| [Finding](#finding) | [AD99](../literature/AD99/Yin_U001.md#ad99-u001) | Theorem 1.6 for two independent conjugates in the block bound. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Author version v1, pp. 1 and 3, total logarithmic measure and strict coefficient one quarter. |
| [Finding](#finding) | [R1572](Yin_R_G1572_v1.md#finding) | Earlier independent coverage of v51 under (8), its analytical inputs, moments and strict-region comparison. |
| [Finding](#finding) | [R1558](Yin_R_G1558_v1.md#finding) | v36 on the complex coprime lemma, means, zero existence and coefficient argument. |
| [Finding](#finding) | [R1575](Yin_R_G1575_v1.md#finding) | v52 reflection and arithmetic at the unchanged intermediate scope. |
| [Finding](#finding) | [R1579](Yin_R_G1579_v1.md#finding) | v916 through the strict rational-class application. |
| [Finding](#finding) | [R1086](Yin_R_G1086_v1.md#raw-p2-whole) | C0855 v2 part A, including its underlying reciprocal estimate and descent. |
| [Finding](#finding) | [R0562 v61](Yin_R_G0562_v61.md#four-exterior-radii) | General class-product argument only. |
| [Finding](#finding) | [R0562 v264](Yin_R_G0562_v264.md#finding) | Compression, labels and two-point estimate. |
| [Finding](#finding) | [R0562 v268](Yin_R_G0562_v268.md#finding) | Uniform alternatives for the induced primitive action and subdirect argument. |
| [Finding](#finding) | [R0562 v269](Yin_R_G0562_v269.md#finding) | Exclusion of the three classical subspace types at fixed measure bound. |
| [Finding](#finding) | [R0562 v270](Yin_R_G0562_v270.md#finding) | Block partition, independent factors and relation criterion, with the classical exclusion checked separately in R0562 v269. |
