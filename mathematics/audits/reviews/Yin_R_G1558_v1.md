---
author: Yin
---

# Independent whole-proof review of Laurent denominators with poles on one vertical line

## Finding

At 2026-12-12T23:21 UTC I found **both assertions proved under their stated hypotheses** in [Yin_C_G0917_v36](../../claims/Yin_C_G0917_v36.md#statement), SHA-256 `8780F8E755BC8C3D3EFEFAE4F73FD8EC9776EC96E7FAD1D66650C124E444B234`.
The [disk consequence](../../claims/Yin_C_G0917_v36.md#test) and the [examples and qualifications](../../claims/Yin_C_G0917_v36.md#limits) also pass.
I recommend acceptance at precisely this scope.
This finding makes no assessment selection and does not establish the [unrestricted Lehmer contract](../../tasks/Yin_T_G0001_v1.md#contract).

I was the independent Codex reviewer for Yin, outside proof development, with the fixed text and review assignment and no proposer discussion or defense.
I checked the obligations against the proof and the required source statements before consulting the corresponding source findings.
I then compared the cited units and the method in [v26](../../claims/Yin_C_G0917_v26.md#shift).
No earlier project verdict supplies a step here.
The review covers the whole mathematical argument by direct reasoning, without a proof assistant.

### Parameters and common zeros

In rank zero the restrictions are nonzero constants and \(Q=\epsilon\), allowing the empty product.
A Laurent monomial never vanishes on the complex torus.
For each fixed pair in positive rank the exceptional set is in \(K\).
On a coordinate polydisk a positive-measure zero set on the arcs would give positive-length last-coordinate fibers over a positive-measure base.
Each such fiber has an accumulation point inside the disk.
The identity theorem and induction at each fixed last coordinate force identical vanishing.
This also gives the null sets for nonzero Laurent polynomials, including at \(s=0\) for the exceptional identically zero restrictions.
The conventions for such restrictions and the value assigned on \(Q=0\) are harmless.

In rank \(r>0\), for two nonmonomials take the functional \((1,t,\ldots,t^{r-1})\) with integer \(t\) outside the finitely many roots obtained from nonzero support differences.
A primitive functional splits off a lattice coordinate, preserving product Haar probability under the resulting change of basis.
Removing powers of \(z\) leaves positive degrees with unit leading and constant coefficients.
The base Laurent ring is a unique factorization domain (UFD), so a common positive-degree factor over its fraction field would descend by primitivity and survive inversion of \(z\).
The nonzero resultant stays nonzero under scalar extension from \(\mathbb Q\) to \(\mathbb C\), and no base nonunit can divide a unit end coefficient.
This checks both versions of coprimality.

In each complex product neighborhood choose \(y'\) with \(R(y')\ne0\).
The possible common-zero times lie among the isolated zeros of the entire resultant along this orbit, nonzero at time zero.
For each such time the last-coordinate equation for \(B\) retains full degree and rules out only finitely many \(z\) when choosing a parameter without common zeros.
This works for arbitrary real weights, even zero, and a constant nonzero resultant in rank one leaves no times.

Density alone would not give the Haar conclusion.
On a rational disk with zero-free \(B_\chi\) boundary the positive minimum gives a complex parameter neighborhood with a fixed finite count \(N\).
At a zero of order \(l\), the logarithmic derivative of \(B_y\) has residue \(l\), so the weighted residues give the power sums with repetitions.
Uniform nonvanishing on the contour locally permits holomorphic parameter integration.
Newton's identities recover the product through order \(N\) over \(\mathbb C\), including collisions, with empty product one.
This holomorphic function is nonzero somewhere in each such neighborhood by the resultant argument.
Its zero set on the arcs is null.
Second countability for each disk and the countable rational disks isolating every possible zero of a restriction that is not identically zero give simultaneous exclusion on \(\mathbb C\).
No intersection over uncountably many times or pairs is needed.

### Order, means and the first assertion

A minimal convex representation of zero by positive elements would be affinely independent, hence rational by solving the integral affine system.
Clearing denominators contradicts positivity of a nonempty sum.
For the nearest point \(v\) of the hull one has \(v\cdot u\ge\|v\|^2>0\) throughout the hull by differentiating along the segment to \(u\).
Rational approximation and scaling therefore suffice, including for all positive differences in any specified finite support.
The empty constraint is vacuous.

With this last coordinate the two end coefficients on every base fiber have constant nonzero moduli.
Jensen on the shifted polynomial and its reversal gives (1), including circle roots.
The bounded positive part and uniform lower bound on the fiber mean control the negative part by Tonelli.
Thus products have additive finite means and integral factors have nonnegative means.
For fixed support the degree stays fixed and locally the leading modulus stays away from zero.
Root multisets vary continuously, as also follows by disjoint small circles about the distinct roots and Rouché with multiplicities.
Compactness of the base gives continuity of the integrated sum of positive log moduli.

Haar translation removes the imaginary shift.
The unchanged initial unit gives \(U(x)\ge0\) even though the dilated coefficients need not be integral.
Every nonzero \(\beta\) maps the torus onto the circle by evaluation, so Jensen gives zero mean for its binomial.
The integral divisibility hypothesis then gives \(m(Q_0)=0\).
Monotonicity puts the weights in \([0,\lambda(\tau)]\) for last exponent \(\tau\).
The finite sum tends uniformly to the entire zero-weight face as \(x\to+\infty\).
For fixed \(L>0\), uniform convergence after truncation gives \(\limsup_{x\to\infty} U(x)\le\int_K\log\max(|Q_0|,e^{-L})\,d\mu\).
The right side decreases to \(m(Q_0)\) as \(L\to\infty\) by subtraction from a common upper bound.
This proves (2) even when the face has zeros.

In part 1 inclusion of zero sets suffices by simultaneous coprimality, irrespective of orders.
For any closed disk in the right half-plane the good restrictions give a harmonic logarithm of the modulus.
Subtracting from a uniform upper bound allows Tonelli on the circle and torus, with finite integral given by the center.
The continuous function \(U(\Re s)\) therefore has the circle mean property and is harmonic, so \(U''=0\) there.
Nonnegativity and (2) force zero, and fixed-support continuity reaches \(x=0\).
Boyd's integral measure-one theorem applies after a monomial shift.
Any nonzero constant factors have modulus one by integrality and additivity.
For each nonconstant cyclotomic factor use its own \(1-X^{n\gamma}\), replacing a negative exponent by its opposite up to a Laurent unit.
This retains multiplicities and proves integral divisibility with a possibly different list.

### Reciprocity, boundary and factors

Exhausting the countable positive cone makes \(h_j(\gamma)\ne0\) eventually for each nonzero \(\gamma\), simultaneously on any finite set.
Thus no bounded nonzero relation persists, and integration on the specialized circles kills each fixed nontrivial character eventually.
Uniform trigonometric approximation gives weak convergence to Haar probability.
Here the continuous truncations are applied to the fixed \(Q\) against varying probabilities.
Removing them after the limsup gives the required upper inequality, with no assertion of lower convergence.
Eventually order is preserved on \(\operatorname{supp}Q\) and the specialization has constant \(\epsilon\) and degree \(h_j(\tau)\).
With \(\theta\) the real root of \(t^3-t-1\), the hypothesis \(m(Q)<\log\theta\) gives \(M(Q^{(j)})<\theta<2\) for all sufficiently large \(j\).
Jensen forces a unit leading coefficient.
Each monic irreducible integral factor then has measure below \(\theta\).
Zero is impossible, \(z-1\) reverses with sign, and Smyth gives exact reciprocity for every other factor.
Injectivity on \(\operatorname{supp}Q\cup(\tau-\operatorname{supp}Q)\) lifts the product identity including the sign in (3).
The inequalities \(2^{1/8}<5/4<\theta<2\) follow from \((5/4)^4>2\) and the increasing cubic on \([1,\infty)\), with value \(-19/64\) at \(5/4\).

In part 2 the right-hand zeros are poles almost surely.
Real coefficients and inversion reflect \(s\) to \(-\bar s\) with the same \(\chi\) and a nowhere-zero prefactor.
Haar invariance and Tonelli give the factor \(2N\) on each time interval.
Intersecting the full-measure sets over positive integers \(N\) and with coprimality rules out any imaginary zero, since an order \(k\) produces a nonintegrable \(|t-t_0|^{-k}\) even after redefining the value at the zero.
This proves (4).
For each factor separately, an isolated zero off both lines would persist inside a disk disjoint from them on a nonempty open set of characters.
That set has positive Haar measure and meets the good set for the product.
Hence the extension to every factor restriction that is not identically zero is valid even if the original product restriction was identically zero.

The order makes both extreme product terms unique, giving the normalized factorization with scalar \(\epsilon\) and weights in \([0,w_i]\).
Zero-weight parts multiply since all weights are nonnegative.
A zero-width irreducible therefore divides a binomial by primality.
Splitting off its primitive direction gives an associate of \(z-\zeta\) with \(\zeta\) a root of unity.
Complex coprimality gives a nonzero Laurent polynomial \(P(y',\zeta)\), and a nonzero coefficient of \(Q\) in \(z\) excludes identically zero denominator fibers almost everywhere.
Outside the union of these two null sets the numerator is nonzero at \(\zeta\) and the absolute quotient has a divergent circle integral by the same order estimate.
Tonelli excludes this case, including a one-point base and \(\lambda=0\).

### Positive width and the constant

For \(w>0\) both face sums survive almost everywhere, so the real-axis limits give finite log modulus at \(+\infty\) and \(-wx+O(1)\) at \(-\infty\).
A zero-free restriction has an entire logarithm by integrating its logarithmic derivative on the plane.
The modulus bound permits \(C=\log\sum_\gamma |a_\gamma|\).
At each frequency \(k>0\) the Fourier coefficient of the nonnegative deficit \(C+wR-\Re g(Re^{it})\) has absolute value \(|d_k|R^k/2\), bounded by the mean \(C+wR-\Re g(0)\).
Letting \(R\to\infty\) gives \(d_k=0\) for \(k\ge2\), incompatible with the two slopes.
Thus a zero exists.

Conjugation, the positive real character scaling and inversion preserve irreducibility and give the stated reflection \(s\mapsto2a-\bar s\).
A disk about a zero on line \(a\) with zero-free boundary and closure disjoint from the other line retains a zero for every nearby character.
The strict boundary comparison excludes an identically zero restriction there, so (4) makes that zero common to both restrictions.
The fixed-pair lemma forces association.
A zero on line \(-a\) would then give one on line \(3a\).
Comparing the ordered endpoints, even for nonsingleton faces, forces the shift \(-\tau_i\) and \(c=\overline{b_i}e^{-2aw_i}\), \(cb_i=1\).
Thus \(|b_i|=e^{aw_i}\) with the sign as in (5).

One order-preserving specialization on the finite union retains every coefficient and adds the factor degrees without cancellation.
The reversal of specialized \(\epsilon Q\) is monic integral since its unreversed constant is one.
Each reversed factor divides this monic integral polynomial, so all its roots are algebraic integers.
The factor itself is monic because its original constant was one, hence all its coefficients are algebraic integers by elementary symmetric functions.
Over a finite normal closure the normalized factors remain irreducible and are permuted with multiplicity by uniqueness.
Each image has unchanged support and width.
Applying (5) separately to these images puts the last coefficients on the two allowed circles without commuting a field automorphism with absolute value.
The nonzero integral norm excludes all conjugates being contracting.

For an expanding conjugate \(\alpha\), every distinct root of its separable minimal polynomial \(f\) occurs as a last coefficient since all embeddings extend to the normal closure.
Distinct values require distinct factor occurrences.
The initial coefficient one makes every unused contribution nonnegative in (1), proving (6) for the **total** logarithmic measure.
Smyth applies again since \(|\alpha|>1\) and \(M(f)<2^{1/8}<\theta\).
There are no circle conjugates, hence inversion pairs all roots without fixed points.
The degree \(d\) of \(f\) is even and at least two, and precisely \(d/2\) roots have modulus \(e^{w_i}\).
The monic integral irreducible \(f\) is noncyclotomic, so Dimitrov yields
\[
 e^{w_i}\ge 2^{1/(4d)},\qquad
 m(Q)\ge m(f)=\tfrac d2 w_i\ge \tfrac18\log 2.
\]
This contradicts the strict hypothesis and leaves only \(Q=\epsilon\).
The degree in the house estimate belongs to \(f\), and the comparison with \(m(Q)\) uses \(d\) times the absolute logarithmic height.

### Persistence and limits

If every coprime good character obeyed the pole condition, part 2 would contradict nonconstancy.
At a violating pole the numerator is nonzero.
A rational disk can contain that point in its interior while its closure stays in the indicated region, avoids all numerator zeros and isolates the denominator zero.
One third of the smaller initial minimum works for \(\eta\) after shrinking the neighborhood so both changes are below \(\eta\) on the respective compact sets.
Rouché first gives a common positive count and then preserves it under the stated holomorphic perturbations.
The numerator stays nonzero throughout the closure.
Pole locations may move or split, and the argument gives no disk or margins uniform across quotients.

For \(1-X/2\), the leading modulus \(1/2\) cancels the root modulus \(2\) in Jensen, the absolute quotient is at most two and the zero line is \(-\log 2\).
Evaluation at \(2\) excludes even rational Laurent divisibility into any allowed binomial product, while the denominator is nonconstant.
For \(1+X\) the zero line is zero and evaluation at \(-1\) excludes divisibility into \(1-X\).
Both examples have zero-weight part one.
The proposed fixed-window application still requires the reduced integral representation, measure control and analytic hypotheses specified in v36.

### Source completeness and inspection limits

I found adequate support for the substantive inputs and accept them at the following statement and application scopes.
I checked the cited passages directly and compared the source units bound below.
I did not re-audit the original arithmetic proofs, recursively audit elementary algebra and integration, or check any claim of priority.

- [Den09 v1, §1](../../literature/pdf/Den09.pdf#page=1) supplies normalized Haar measure and the logarithmic convention.
  [Smy08 v2, pp. 322–323, (1)–(5)](../../literature/pdf/Smy08.pdf#page=1) supplies Jensen including boundary roots and the distinction between measure and height.
  The proof avoids the [degree error in Den09](../literature/Den09/Yin_U001.md#height-normalization-finding).
- [Sha23, May 2023, §§7.2–7.3](../../literature/pdf/Sha23.pdf#page=69), Theorem 7.16, Lemma 7.20 and Corollary 7.26, cover identity, local orders and the finite contour sum.
  I checked [Theorem 7.43 and Corollary 7.44, pp. 81–84](../../literature/pdf/Sha23.pdf#page=81), including the homotopy count with orders.
  Every use of Rouché has holomorphy past the closed disk and strict boundary domination.
  [Mas12, Problem 7(a)](../../literature/pdf/Mas12.pdf#page=2) gives the general Newton recurrence before the modular exercise.
- For the algebraic background I checked [The Stacks Project, Commutative Algebra, ed88ff78, Lemmas 120.7 and 120.10](../../literature/pdf/The26b--algebra-20261002.pdf#page=289).
  Localizing polynomial UFDs at variables gives the Laurent rings, and localizing the base at its primes gives the fraction-field step.
  [ABR01, second edition, 1.4](../../literature/pdf/ABR01.pdf#page=13) and [1.24](../../literature/pdf/ABR01.pdf#page=25) give the spherical mean and continuous converse used in dimension two.
  The density step is the uniform approximation in [Tao10, proof of Proposition 1](../../literature/pdf/Tao10/equidistribution-20100328.html#weyl).
- [Boy81, §3, pp. 456–457](../../literature/pdf/Boy81--published.pdf#page=4) matches both the normalization and (12), proved locally here.
  [Section 5, p. 459](../../literature/pdf/Boy81--published.pdf#page=7) is Boyd's own statement of the measure-one characterization, referring to his earlier work.
  The overall sign is implicit there and immaterial for divisibility.
- [Smy71, p. 169](../../literature/pdf/Smy71.pdf#page=1) gives the strict product threshold and exact reversal with the two exclusions used above.
  [Dim19, arXiv:1912.12545v1, Theorem 1, p. 1](../../literature/pdf/Dim19.pdf#page=1) gives the house estimate directly.
  The [Annals abstract of the revised paper](https://annals.math.princeton.edu/articles/22975) gives the equivalent small root here because \(f(0)=1\) and its roots are closed under inversion.
  I compared that statement only across editions.
  No shifted limit, rationality theorem or denominator construction from v26 enters the proof.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v36 statement](../../claims/Yin_C_G0917_v36.md#statement) | Both implications, exact ordered group, coefficients, exceptional sets, boundary and measure hypotheses. |
| [Finding](#finding) | [v36 argument](../../claims/Yin_C_G0917_v36.md#argument) | Whole proof of both conclusions through the final contradiction, including all intervening lemmas, constants and interfaces. |
| [Finding](#finding) | [Coprime pairs](../../claims/Yin_C_G0917_v36.md#coprime) | Complex and rational versions for arbitrary real additive weights on the whole plane. |
| [Finding](#finding) | [Extremes and means](../../claims/Yin_C_G0917_v36.md#means) | Finite order separation, integrability, continuity, (1) and the limiting face in (2). |
| [Finding](#finding) | [Half-plane](../../claims/Yin_C_G0917_v36.md#half-plane) | Harmonic averaging and integral factorization with repetitions. |
| [Finding](#finding) | [Reciprocity](../../claims/Yin_C_G0917_v36.md#reciprocity) | Specialization limsup, Smyth threshold and lifting (3). |
| [Finding](#finding) | [Pole lines](../../claims/Yin_C_G0917_v36.md#poles) | Almost sure zero locations and extension of (4) to factor restrictions. |
| [Finding](#finding) | [Zero width](../../claims/Yin_C_G0917_v36.md#factors) | Normalization and exclusion by the boundary integral. |
| [Finding](#finding) | [Reflection](../../claims/Yin_C_G0917_v36.md#reflection) | Existence of zeros, association, line choice and (5). |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0917_v36.md#arithmetic) | Integrality, conjugate count, (6), exact degree and final contradiction. |
| [Finding](#finding) | [Disk](../../claims/Yin_C_G0917_v36.md#test) | Existence, uniform margins on the neighborhood and stability with multiplicity. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0917_v36.md#limits) | Both examples, source distinctions and remaining application hypotheses. |
| [Finding](#finding) | [Den09-U001](../literature/Den09/Yin_U001.md#mahler-measure) | Haar logarithm and one-variable Jensen convention. |
| [Finding](#finding) | [Smy08-U001 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total minimal-polynomial measure and degree conversion. |
| [Finding](#finding) | [Sha23-U001](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict disk comparisons and multiplicities throughout. |
| [Finding](#finding) | [Smy71-U001](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Exact theorem at both uses, including excluded roots and sign. |
| [Finding](#finding) | [Smy08-U001 house](../literature/Smy08/Yin_U001.md#smy08-house) | Dim19 v1 Theorem 1 for the noncyclotomic irreducible monic minimal polynomial of degree greater than one. |
