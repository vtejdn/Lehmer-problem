---
author: Yin
---

# Independent review of factor selection before a second monomial substitution

<a id="finding"></a>
## Selection, support and the denominator bound

At 2026-12-28T14:04 UTC I found the full argument of [C147 v292](../../claims/Yin_C_G0147_v292.md#statement) valid, including (1)–(4) and the finite minima and moment applications.
I reviewed this intermediate Claim for Sheng Yin as an isolated Codex agent outside proof development.
The candidate before assessment had SHA-256 `CB53B032EB6F29368F906FCBA2F8A10D7CB9B0D946FC6428C39832E71C4C1CE7`.
I formed and reported my first findings from the candidate and the requisite mathematical passages before consulting prior assessments, reviews or source records.
I received no development discussion, author defenses or prior verdict on the candidate.

### A single intermediate torus

The nonzero input images have only finitely many primitive nonunit irreducible factors up to associates, and the budget forces \(w(0)=0\).
For \(\varphi=0\) the images are nonzero constants and both selections are empty.
Otherwise the projection can satisfy three conditions simultaneously.
It keeps \(a_k\) nonzero and separates the terms of each image and each relevant factor.
It also gives \(e(k)\cdot\varphi(v)\ne0\) for every \(v\) outside \(\ker\varphi\) in the ball of radius \(\exp(C_1B)\), since each forbidden equality is a nontrivial polynomial equation in \(k\).
Finally, the least norm of a nonzero relation on \(e(k)\) tends to infinity by this same finite-set argument, and for \(r=1\) the projection is the identity.
Lawton's limit thus gives positive measure eventually for each fixed positive-measure factor, including factors with torus zeros.
Term separation preserves primitivity, so after shifting the least exponent to zero the univariate factor must have a nontorsion root.
Otherwise its monic cyclotomic part and primitivity would force measure zero.

The level in v289 tests all \(L\) equations, including zero entries in their order vectors.
The bound on the last minimum controls all earlier relation lengths at the selected level, independently of \(k\).
All those relations therefore lie in \(\ker\varphi\), as does their saturation because the target lattice is torsion-free.
This proves factorization through the selected character lattice even though the level itself may depend on \(k\).
The full torus covers \(j=0\), including \(n=1\).
There is no need for a quantitative rate in Lawton's theorem or a choice of projection depending on the second map.

### Orders on a geometric component

The normalized equations of the divisors are permuted by Galois conjugacy with the same order vectors.
The budget makes \(W\) a rational divisor of the indicated product, and no individual equation becomes identically zero on the intermediate image or on the chosen curve.
A rational irreducible has distinct conjugate factors over the algebraic closure in characteristic zero.
Thus the order of a rational polynomial along any one of these components is its rational order, giving both identities in (3).

For \(m(p)>0\) pick a component through the projected nontorsion point.
At least one \(d_X\) is positive since \(s_p\ne0\).
The equation of that component specializes nontrivially and vanishes at the chosen root, so each \(d_X>0\) contributes at least \(d_X\) to the order there of the corresponding specialized divisor equation.
The unique divisor and simple zero property at level \(j\) forces exactly one positive \(d_X\), equal to one.
Consequently \(w\) acts on the entire vector \(s_p\) without any additivity assumption.
For \(m(p)=0\), repeated subadditivity gives \(w(s_p)\le\sum_Xd_Xw(r(X))\) when the full selection is required in (2).
No further irreducibles can occur outside the list since the images preserve divisibility.
After removing a rational scalar and a monomial from \(W_Y/Q\), the remaining integral primitive product has measure zero, so Boyd's factorization supplies a single \(C\) before \(\pi\) is chosen.

### Uniformity under the second substitution

The index of the maximal determinant basis is at most \(D_j\).
Each coset contributes at most \((2t\ell nR+1)^{n-j}\) points to the dilated translate for every \(t\), and a lattice image or subset cannot increase this sumset count.
For the perturbation, choose \(b\) outside finitely many proper hyperplanes.
Only factors with \(\pi(v)=0\) and \(l=1\) have positive order in \(x\), each with first coefficient \(b\cdot v\ne0\), including for negative exponents.
Every other killed factor contributes the nonzero integer \(\Phi_l(1)\).
Since \(Q_*\ne0\), multiplication of initial terms in the Laurent domain gives \(c_1Q_*C_*\), with repetitions counted and a possibly nonunit scalar.
At each order in \(x\) only projected exponents of \(QC\) can occur.
This proves (2) also when the ordinary image of the product vanishes.

Put \(B'=B+\log\ell\).
The case \(t=1\) yields \(\log(2k_*)\ll nB'\), hence \(\log\lceil(Ak_*)^{20}\rceil\ll nB'\).
The second use of (2) costs \(O(n^2B')=O(Z)\).
The iterated sumset theorem applies to the whole integral \(Q_*C_*\) with \(m(C_*)=0\), and \(\log(2+x)/x\) decreases for \(x>0\).
For unrestricted \(w\), a nonzero image of \(\widetilde P\) requires a nonzero image of \(P\).
The extra cyclotomic factors then add zero or at least \(\log 2\) in total.
The same dichotomy covers nonzero integer content, monomials and constant outputs, including \(s=0\).
The positive part of a signed order difference is subadditive, so the complete primitive denominator qualifies for (2).

### Height and finite minima

I checked the box presentation directly in the pre-assessment text of v291, whose SHA-256 agrees with R2521.
The logarithmic height is finite by integrability and nonnegative by the integer leading coefficient bound.
The regularized logarithm has mean at most \(h+1\) for sufficiently small regularization, since its limiting excess over \(\log\max(|U|,|V|)\) is at most \(\tfrac12\log 2\).
In the notation of v291 the smooth, real, even logarithm \(w\) has absolutely summable Fourier coefficients.
The exponential using lexicographically positive frequencies has modulus \(e^{-w}\) and constant coefficient at least \(e^{-h-1}\), since sums of strictly positive indices remain strictly positive.
Parseval bounds the combined squared norm of the two arrays by one.
A nonzero integral combination has a first index in its finite support and its coefficient there after multiplication has modulus at least \(e^{-h-1}\).
Thus the digit collision with mesh \(e^{-h-1}/4\) forces the exact relation.
Both differences are nonzero since the pair has nonzero rows and the input pairs differ.
Each coefficient is a difference of two digits of absolute value at most \(M\), so the bound \(2M\le\exp(C(1+h))\) holds on the group itself.

For both box constructions the number of generators is at most \(D_1\) and the radius has logarithm \(O(D_1\log(2+D_1))\).
A zero generator suffices for a singleton.
Removing the common translation and choosing one lift per occupied point keeps the coefficient bound and uses at most \((2R+1)^n\) terms per row.
Hence \(\log S,H\ll n\log(2+R)+1+h\) and \(Z\le\exp(C'(1+h))\).
Since \(0\le\sigma(e_1-e_2)\le e_1+e_2\), (1) gives (4) for the signed orders fixed in the intermediate variables.
No upper bound on the measure after substitution, or survival of the other row, is required.

For the minima, the factor \(1/2\) is exactly the conversion from the squared minimum to \(\log E_N\).
The short pair uses finitely many variables even for a countable original list.
Adjoining independent Laurent variables preserves primality and inverting \(z\) can remove only powers of \(z\) up to units.
The normalization \(D(0,X)=1\) excludes these and nonunit content.
Thus the negative part of the signed order gives precisely \(D\) up to a signed monomial.
For each prescribed map one may choose the extension sending all extra variables of the pair to one.
Discarding correction arguments killed by the projection to the original variables gives a fixed correction in the smaller lattice.
Discarding further arguments killed by the prescribed map then gives exactly the factors retained under the composite.
The bound in (2) then gives the claimed \(\exp(C(1+h))(1+\log t)\) uniformly.

For the finite-variable moment application the exterior bases must be distinct and visible, with the measurability and finiteness hypotheses of v7.
For \(0<\bar G\le1\) the transform bound gives a budget at most \(1+J+O(1)\), and \(m(D)=\bar G\) by the pole formula and almost-everywhere coprimality.
The identity substitution gives the asserted gap, while \(\bar G>1\) needs no finite budget estimate.

### Sources and limits

I checked the applicable prior findings and the cited mathematical passages at the scopes below.
I accept the fixed-polynomial limit in Den09, Theorem 14, and the integral measure-one factorization in Boy81, §5, p. 459, using the recorded statement checks in Den09 and R1948.
The circle formula includes boundary roots as recorded in Smy08.
I used R2521 for the comparison with Ringer, §IV.3, p. 97, and checked the analytic argument in v291 itself.
I found no unresolved source issue affecting these deductions.
I did not re-audit the original publications, all upstream proofs, development history or Task completion.
The initial quotient in v291 tests orders after cancellation, whereas the present selection precedes the second map.
The estimate controls the whole surviving polynomial and supplies neither a bound on a prescribed positive-measure factor alone nor a uniform realization for the unrestricted problem.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Scope](../../claims/Yin_C_G0147_v292.md#origin) | Timing of the selection compared with the quotient and denominator results. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0147_v292.md#statement) | All list data, both products, order budget, content, quantifiers and conclusions (1) and (2). |
| [Finding](#finding) | [Projection](../../claims/Yin_C_G0147_v292.md#projection) | Zero map, simultaneous avoidance, primitive specialization and the saturated relation lattice. |
| [Finding](#finding) | [Divisors](../../claims/Yin_C_G0147_v292.md#orders) | Geometric and rational multiplicities in (3), simplicity at one point and the subadditive case. |
| [Finding](#finding) | [Sumsets](../../claims/Yin_C_G0147_v292.md#support) | All dilates, singular substitutions, initial coefficient, absolute gap, constants and arbitrary full selection. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v292.md#height) | Both reduced rows, arbitrary signed order functions, coefficient budget and (4). |
| [Finding](#finding) | [Minima](../../claims/Yin_C_G0147_v292.md#minima) | Rational reduction, all surviving substitutions including the series variable, uniform support, moments and limitations. |
| [Finding](#finding) | [Flag data](../../claims/Yin_C_G0147_v289.md#selection) | All simultaneous specialization hypotheses and the size parameter. |
| [Finding](#finding) | [Last increase](../../claims/Yin_C_G0147_v289.md#flag) | Common nonexceptional level for every nontorsion root and its uniqueness and simplicity property. |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0147_v289.md#derivative) | Choice of tangent direction in the bound for an exceptional level. |
| [Finding](#finding) | [Minimum and degree](../../claims/Yin_C_G0147_v289.md#height) | Absolute bound on the last relation length and the logarithmic degree. |
| [Finding](#finding) | [Divisor product](../../claims/Yin_C_G0147_v289.md#count) | Rational normalization, divisibility, translated box and index in the character lattice. |
| [Finding](#finding) | [Scalar selection](../../claims/Yin_C_G0147_v290.md#selection) | Comparison of hypotheses, parameters and dependence on the budget. |
| [Finding](#finding) | [Lattice count](../../claims/Yin_C_G0147_v290.md#sumsets) | Index common to all dilates, counting translates and the growing summand count. |
| [Finding](#finding) | [Initial orders](../../claims/Yin_C_G0147_v291.md#box) | Meaning of the reduced univariate selection for the comparison only. |
| [Finding](#finding) | [Box presentation](../../claims/Yin_C_G0147_v291.md#presentation) | Relation (3), analytic factor, digit differences, radius and absolute coefficient bound. |
| [Finding](#finding) | [Initial quotient](../../claims/Yin_C_G0147_v291.md#specialization) | Comparison with testing the signed orders surviving in the initial quotient. |
| [Finding](#finding) | [Iterated sumset theorem](../../claims/Yin_C_G0345_v196.md#statement) | Absolute ceiling and total logarithmic measure for integral Laurent polynomials. |
| [Finding](#finding) | [Dimension](../../claims/Yin_C_G0345_v196.md#variables) | Passage to several variables for the same two finite sets and summand count. |
| [Finding](#finding) | [Earlier denominator result](../../claims/Yin_C_G0934_v12.md#statement) | Common correction and the range of surviving monomial maps for comparison. |
| [Finding](#finding) | [Laurent extension](../../claims/Yin_C_G0934_v12.md#proof) | Preservation of coprimality upon adjoining independent variables and inverting the series variable. |
| [Finding](#finding) | [Finite projection](../../claims/Yin_C_G0934_v12.md#projection) | Relation minimum, Lawton limit, separation of terms and nontorsion root. |
| [Finding](#finding) | [Cyclotomic remainder](../../claims/Yin_C_G0934_v12.md#termination) | Boyd factorization after removing content and Laurent units. |
| [Finding](#finding) | [First coefficient](../../claims/Yin_C_G0934_v12.md#specialization) | Equation (7), repeated collapses, negative powers, scalar and projected support. |
| [Finding](#finding) | [Finite minima data](../../claims/Yin_C_G0934_v7.md#statement) | Definition (1), countable coefficient list, bounded pair and finite dependence. |
| [Finding](#finding) | [Group digits](../../claims/Yin_C_G0934_v7.md#digits) | Translate selection, entropy collision, radius, number of generators and digit differences. |
| [Finding](#finding) | [Normalization](../../claims/Yin_C_G0934_v7.md#reduction) | Finite ring, coprime numerator and denominator, constant coefficient one. |
| [Finding](#finding) | [Moment conditions](../../claims/Yin_C_G0934_v7.md#moments) | Distinct exterior bases, nonzero weights, disk measure and logarithmic variation budget. |
| [Finding](#finding) | [Moment estimate](../../claims/Yin_C_G0934_v7.md#transform) | Budget uniform in the truncation and the identity of mean expansion with denominator measure. |
| [Finding](#finding) | [Logarithmic integrability](../../claims/Yin_C_G0904_v276.md#sublevel) | Torus integrability of the joint logarithm used in the box presentation. |
| [Finding](#finding) | [Leading coefficient](../../claims/Yin_C_G0904_v279.md#volume) | Iterated circle lower bound for a nonzero integral row. |
| [Finding](#finding) | [Measure convention](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, normalized Haar integral and integrability. |
| [Finding](#finding) | [Lawton limit](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials and the maximum norm of relations. |
| [Finding](#finding) | [Circle formula](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficient, multiplicities and unit-circle roots. |
| [Finding](#finding) | [Ringer comparison](../literature/Rin26/readme.md#completion) | Identity of the construction on pages 96–97 and the distinction from the full completion theorem. |
| [Finding](#finding) | [R2495](Yin_R_G2495_v1.md#finding) | Prior independent checks of the common flag, degree and selected product. |
| [Finding](#finding) | [R2519](Yin_R_G2519_v1.md#finding) | Prior independent check of the lattice count on one flag. |
| [Finding](#finding) | [R2521](Yin_R_G2521_v1.md#finding) | Matching v291 text, analytic factor, digit construction and Ringer source comparison. |
| [Finding](#finding) | [R562 v196](Yin_R_G0562_v196.md#iterated-sumset-gap) | Prior independent coverage of the summed support bound in arbitrary finite dimension. |
| [Finding](#finding) | [R1948](Yin_R_G1948_v1.md#finding) | Prior independent coverage of projection, Boyd factorization, first coefficients and source scope. |
| [Finding](#finding) | [R1939](Yin_R_G1939_v1.md#finding) | Prior independent coverage of the finite pair, reduction, size estimates and moment transform. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Comparison with the unrestricted positive gap only. |
