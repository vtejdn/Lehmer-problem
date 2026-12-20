---
author: Yin
---

# Independent review of the degree carried by factors with prescribed reductions in C147 v275

## Finding

At 2026-12-20T22:26 UTC I found Theorems 1–3 of [C147 v275](../../claims/Yin_C_G0147_v275.md#statement) mathematically supported under their stated hypotheses.
I found no proof gap or unresolved mathematical premise.
In particular, the lower bound for the limiting dimension per copy retains its dependence on \(s-b_F(W)\).
These necessary conditions supply neither the assumed witnesses on shrinking records nor a resolution of the unrestricted question.

I reviewed for Sheng Yin in a fresh isolated Codex context with no role in developing or repairing the proof.
I checked the entire 480-line working file before any assessment append, of length 28,987 bytes and SHA-256 `64848E5D2927068B99BB42C8D764520D17BECA8640A58FFD13AEEE8EAAF77C76`.
I received the fixed assignment and Task requirements without proposer discussion or defenses.
I formed my initial findings from the candidate and the necessary mathematical bodies before consulting dependency decisions, prior findings or source assessments.
I then compared the relevant arguments with the selected reviews, their relationships and bindings, and the recorded source inspections.
This independent key-step review makes no adoption or completion decision.

### Projective multiplicities and cancellation

A primitive polynomial has nonzero reduction as a form of its original degree.
Each normalized linear factor reduces to a nonzero linear form, and their product has some unit coefficient since the residue polynomial ring is a domain.
The remaining scalar therefore has nonnegative valuation for an integral row and valuation zero for a primitive one.
Roots of valuation zero reduce to finite nonzero residues, while positive and negative valuations give zero and infinity respectively.
Factoring over the algebraic closure identifies the least common multiple by taking the maximum exponent at each point, with the maxima stable under residue Frobenius.
The determinant product includes the two scalar factors raised to the opposite degrees, so discarding any unselected pair or scalar can only decrease the valuation.
In particular the determinant at \(y,-y\) has valuation \(1+v_2(y)\) for \(v_2(y)\ge0\) and \(1-v_2(y)\) otherwise.

The decomposition group lift preserves the chosen valuation and the root multiset of \(G\), and takes the odd-order lift of \(z\) to that of \(z^2\).
This gives equality of the disk counts without a hypothesis on ramification or on the chosen subset of residues.
The identity with \(w(2+w)\) doubles a depth below one, adds one above one for finite depth and gives at least two at equality.
It also preserves infinite depth.
The negative of a unit of depth greater than one has depth exactly one, so at most one square root can lie in the initial disk.
For \(i\ge1\) the strict depth test is equivalent to the test for the square at index \(i-1\), including failure at the lower boundary.
Both square roots have the unique inverse Frobenius residue.

After removal of powers of \(X\), a nonconstant input gives positive residual degree sum since \(q\le B<2\).
Primitive cancellation preserves integrality and removes precisely the common root orders even with nontrivial contents.
The squaring map is unramified at each nonzero root in characteristic zero.
Thus the signed count divided by \(av\) is at least \((q-1)b_0\) initially and equals \(qb_i-2b_{i-1}\) thereafter.
Taking the two signs gives (9), including vanishing counts.

### Variation and the choice of depths

Each ordered pair counted first at \(i_0\) costs a geometric tail of \(2^{-i_0-1}\), less than its valuation by subtraction of the common lift.
Its multiplicity is the product of the two residual orders and it occurs at only one residue.
For the opposite bound I checked C345 v366 (1) with a possible constant row.
The exterior-root factor of the strictly positive Laurent polynomial admits a zero-free analytic \(k\)-th root \(w\) on a neighborhood of the closed disk.
Truncated multiplication by \(1/w\) has determinant \(w(0)^{-N}\) for degree sum \(N\), and the column norms are at most one by the boundary bounds and Parseval.
The determinant estimate and the mean value property of the harmonic function \(\log|w|\) give the asserted coefficient \(N\) with error at most \(N\log(2)/(2k)\) before taking the limit.

Off the common zeros, cancellation subtracts the logarithmic modulus of the integral gcd from the logarithmic maximum.
The subtracted term has nonnegative circle mean and integrable singularities at boundary zeros.
The original mean is at most \(uaC\) since \(u\ge v\) and \(\ell(G)\ge1\).
The degree sum is at most \((q+2)avD\), so division by \((av)^2\) costs at most \(q(q+2)DC\le8DC\).
The nonzero integer resultant converts this to (10) with divisor \(\log 2\).

Only the finite sums of the lower bounds from (9) need continuity in \(q\).
When \(r_i\le c_i<c_{i+1}\le r_{i+1}\), the integral of \((q-c_i)(c_{i+1}-q)\) over the clipped interval is the cube of its length divided by six.
Using \(b_{i+1}\ge b_i\), the factor in (11) is \(8\cdot4\cdot6=192\), and the partial sums increase to the full nonnegative sum.

For any \(b_l>0\), eventual stabilization gives \(r_i=2\) for large \(i\), and \(r_0=1<A\) supplies the other end of the chosen interval.
On \(k\le i<h\), the backward estimate \(b_i\ge(A/2)b_{i+1}\) gives weight \(\lambda^{h-i}\) relative to \(2^{-h}b_h^2\), where \(\lambda=A^2/2>1\).
The positive increments sum to at least \(B-A\).
Hölder with exponents \(3,3/2\) gives the denominator \((\sum_{i=k}^h\lambda^{-(h-i)/2})^2\le(1-\sqrt2/A)^{-2}\).
On \(l\le i<h\) the forward growth factor is at least \(2/B\), and \((2/B)^{2+\gamma}=2\).
Consequently
\[
 2^{-h}b_h^2\ge 2^{-l}b_l^2(2/B)^{-\gamma(h-l)}
              \ge 2^{-l}b_l^{2+\gamma}/T_z^\gamma .
\]
This covers \(k=h\) or \(l=h\) and needs no ordering of \(k\) and \(l\).
One such interval per residue suffices in (11), giving (12) with the claimed denominator.

At depth strictly between zero and \(1/e_z(R)\), the translated term of index \(e_z(R)\) has valuation less than one and strictly below all higher terms.
All lower terms have valuation at least one in the unramified coefficient ring, proving (13) even for a ramified root.
The reciprocal polynomial gives the same test at infinity.
The choice \(e_z<2^{l_z}\le2e_z\) includes equality in (13) in the strict disk.
After omitting zero counts the three Hölder exponents have reciprocal sum one, and their factors raised to \(2+\gamma\) yield (12), at most \(2L\), and at most \(D^\gamma\), respectively.
This gives \(384CD^{1+\gamma}L\) in the numerator.

The normalized factors charge positive root valuations to the constant coefficient and absolute negative valuations to the leading coefficient of the stripped polynomial.
Each integer coefficient here is nonzero and has valuation at most \(aC/\log 2\).
The endpoint contribution is therefore bounded by \(CL/\log 2\) after division by \(a\).
Disjoint simple root lists count each selected factor with its actual order.
For \(CL/D\le1\) the linear term is bounded by the stated fractional power times \(D/\log 2\), and the degree bound always applies.
This yields exactly \(K_\gamma\) for each \(\gamma>0\).
An empty family, a constant after stripping or \(C=0\) gives zero selected degree, since length one forces a signed monomial.

### Dyadic orbits and the separate bound for one factor

Irreducibility gives transitivity on the fiber of \(y^{2^s}\) under its stabilizer, and fixing \(\mu_4\) costs index at most two.
For \(c\equiv1\bmod4\) the exponent sum is odd at odd \(n\), and doubling multiplies it by a number of valuation exactly one, also when \(c=1\).
Thus the period is the order of \(\xi\), and the iterates exhaust \(y\langle\xi\rangle\).
An order at least \(M\) would give \(y\mu_M\), and conjugating would partition the entire root set into full \(M\)-orbits.
The leading scalar leaves the resulting polynomial in \(\mathbb Z[X^M]\), contrary to the exclusion.
All multipliers for the subgroup therefore belong to \(\mu_{M/2}\), proving the bound \(M\) even at \(M=2\).

For positive \(k\), extracting the largest dyadic substitution preserves primitivity and leaves an irreducible \(Q\) outside \(\mathbb Z[X^2]\).
Decomposing the integral quotient by exponents modulo \(e\) proves \(Q^k\mid H_j\) in each nonzero component, with \(n_H\le aD/e\) and \(\ell(H)\le\ell(G)\).
The rotation product in v269 (10) retains the full leading coefficient power and adds multiplicities of coincident images.
Its coefficients are Galois-fixed algebraic integers, and substitution preserves the length, giving \(\log\ell(J_i)\le2^iaC\).

After cancellation each positive imbalance contributes \(\delta_i(y)^2\) from a distinct ordered pair \(y,-y\) of valuation at least one.
A zero root cancels and two constant residual rows give an empty sum.
Otherwise the same circle estimate with degree sum at most \(2n_H\) gives (14).
Every fiber of the \(2^i\)-th power map on roots of \(Q\) has at most two members by the orbit bound.
There are at least \(n_Q/2\) distinct images, and conjugacy makes their imbalances equal.
If the common value is negative, negation gives as many distinct points with positive imbalance.
Using \(n_Q=n_R/e\) gives the claimed factor \(2a\) in the square-root bound.
The two distinct preimages contribute the sum of their multiplicities to the next level.
The terminal term is bounded by \(2^{-i}n_H\to0\), and the absolute increments are bounded by \(a\sqrt{DC/(n_R\log 2)}\,2^{-i/2}\).
This gives (2) with the displayed geometric constant, independently of \(\gamma\), and \(k=0\) is immediate.

### Rational powers and torsion

Fix one representation for each \(R\) being counted and choose one image of it per conjugate.
At a unit the associated base is a unit.
The odd torsion reduces injectively by the geometric sum, and dyadic torsion reduces to one.
Applying inverse Frobenius \(l\) times preserves the phase order \(t\), and the permutation \(\operatorname{Fr}^{i-l}\) preserves the multiplicities of the reduced base.
For this fixed \(P\) at most \(e_z(P)\le E_z\) base conjugates give the prescribed transformed residue.
With the same base conjugate and output residue the ratio of two outputs is torsion reducing to one, hence dyadic.
This proves (15) with the orbit bound even when the choices of phase differ.
The upper bound is independent of \(P,i,l\), so taking a maximum over \(R\) precedes summing over \(w\).
There are \(\varphi(t)\) phase residues and exactly \(v\) solutions for each nonzero right side since \(v\) is odd.

At either endpoint the signs of the two valuations agree by positivity of both exponents.
For a fixed base conjugate and fixed odd phase component, the odd component of the ratio to a chosen solution belongs to \(\mu_v\).
Within each of these at most \(v\) classes all ratios are dyadic.
This proves (16) with no assertion about reducing ratios of nonunits to one.
Summing the projective bounds and then bounding a union by the sum of maxima proves (4), also for empty families and \(t=1\).
The count requires neither coprimality of \(u,b\) nor uniqueness of the associated base and allows unbounded dyadic denominators.
Only finitely many distinct factors occur in each nonzero \(G\).
With base \(X-2\), the example \(X^{2^k}-2\) has a single projective residue of multiplicity \(2^k\) and is irreducible by the stated constant-term argument.
For \(2^k>M\) and the sole triple \((1,1,1)\) it violates (4) without the rotation exclusion.

### Strict witnesses and the tower limits

Full degree makes each powered conjugate list simple and complete.
Inversion permutes the list without fixed points, so \(F\) is monic reciprocal irreducible and \(m(P_i)=2^{i-j}m(F)\).
Thus \(j\) is the first crossing of one, including when \(m(F)=1\).
Here \(1\le m(F)\le b_F(W)\) by the circle mean and nonnegative cofactor measure.
The strict degree bound allows exactly the degrees below \(\lceil aW\rceil\).
A single strict witness bounds the support of \(t\) and gives \(T(\mathcal T)\le\deg H/a<W\).
Removing powers of \(X\) costs nothing and the extra copies of \(F\) in a cofactor are excluded from \(t\), as in v254.
Its dimension limit uses separate approximating witnesses at a common exponent, followed by products and shifts with a strict margin.
It applies at fixed \(F,W,s\) with \(x=1+X_0\), without an interchange of the exponent and tower limits.

Each witness meets (1) and dominates all the \(t_R\) at once without simultaneous attainment.
Rearranging (1) gives (6) for every subset, including the empty one.
With \(c_1j\le X_0\le c_2j\), v266 (1) gives \(T(\mathcal T)\gg dj\gg W\), and \(D/W=1+1/X_0\to1\).
Taking \(\gamma=1\) gives \(L(\mathcal T)\gg W\).
The product of the reductions, one for each distinct member of \(\mathcal T\), is a common multiple of degree \(N_s\) even if some reductions agree.
Thus \(N_s>0\) eventually, as required in v259 (6).
That bound applies to the whole squarefree product at equality \(s=b_F(W)+\varepsilon\), with no constant depending on \(F,W\) in the inequality.
The factor \(\log(2\mathrm e^2D/\varepsilon)\) is positive for large \(j\) since \(0<\varepsilon\le C\) and \(D\to\infty\).
Solving for \(w(s)\) gives (5) with dependence only on \(C,c_1,c_2\), even as \(\varepsilon\) tends to zero.

With \(M>8C\) fixed, (4) and (7) bound the relevant least common multiple by \(o(W)\) independently of the witness.
By (1) the degree divided by \(aD\) is then \(o(1)\), and \(D/W\to1\) gives the uniform bound per copy.
For v269 (2) take \(h_R=t_R\) on \(\mathbb Z[X^M]\) and zero elsewhere.
Its weighted logarithm is invariant almost everywhere under the required rotations.
The conclusion already omits the precise exceptional set of v266.
Removing the remaining factors satisfying (3) costs at most the uniform \(o(W)\) bound, since each positive infimum forces occurrence in every witness.
This leaves \(T(\mathcal U)\gg W\), and (6) gives the second part of (8).
The onset may depend on the rate in (7).
For the last example the least common multiple divides the form of \(P_0\) and \(d/W=1/X_0\to0\).

### Sources and limits of reliance

I found the recorded sources adequate for the substantive uses in this proof.
I checked the cited source units at the indicated passages and relied on their stated inspection limits without a new audit of the original works or their foundational proofs.
The unramified coefficient ring for translation and the possibly ramified splitting field for Frobenius have different roles.
The resultant identity works over the latter by the same algebraic factorization, with integrality over \(\mathbb Z\) from the Sylvester determinant.
The centered circle formula applies after removing any power of \(X\), using the proof and corollary recorded for Hay59.
No normalized height or coefficient-congruence theorem enters the argument.

The mathematical prefixes of v252, v254, v259, v269 and v270 match the selected independent findings through lines 521, 432, 363, 408 and 386 respectively.
The first 391 lines of v266 match R2090 after omitting in memory only the final empty TeX group on line 54 identified in its [decision](../../claims/Yin_C_G0147_v266.md#decision-degree-beyond-the-power-comparisons).
That spacing change preserves the exceptional set.
The attribution questions in R2076 and R2081 concern other steps and are addressed in the [v254 decision](../../claims/Yin_C_G0147_v254.md#decision-rank-and-forced-degree) and the [v259 decision](../../claims/Yin_C_G0147_v259.md#decision-zero-difference-and-unique-test).
I used R2094 only for the earlier local calculations and compared the rotation inference separately with v269 and R2093.
The strategy reference is provenance only.
This review covers the fixed proof and the interfaces below, without a new recursive review of all earlier results or a full-chain review of either Task alternative.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Unrestricted positive total logarithmic gap or arbitrarily small positive values and the separate review requirements. |
| [Finding](#finding) | [Resumption](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Scope of the question about forced factors in a short multiple. |
| [Finding](#finding) | [Common contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials, unbounded degree and coefficients, leading term and multiplicities, without a completion review. |
| [Finding](#finding) | [Question and provenance](../../claims/Yin_C_G0147_v275.md#origin) | Opening claims and comparison of the common threshold and power restrictions with v270. |
| [Finding](#finding) | [Theorem 1](../../claims/Yin_C_G0147_v275.md#statement) | Projective definitions, all degree and length hypotheses, constants, multiplicities and quantifiers in (1)–(2). |
| [Finding](#finding) | [Theorem 2](../../claims/Yin_C_G0147_v275.md#powers) | All bases, denominators, phases and exclusions in (3)–(4) and the finite use for an infinite class. |
| [Finding](#finding) | [Theorem 3](../../claims/Yin_C_G0147_v275.md#tower) | Tower and price hypotheses, separate infima, rank limit, uniformities in (5)–(8), exceptional sets and divisibility example. |
| [Finding](#finding) | [Local rows](../../claims/Yin_C_G0147_v275.md#proof) | Projective normalization, determinant valuations, depth transitions, Frobenius transport and cancellation through (9). |
| [Finding](#finding) | [Variation](../../claims/Yin_C_G0147_v275.md#variation) | Pair weights, circle bound, rational extension, integration, both stopping indices and constants in (10)–(12). |
| [Finding](#finding) | [Choice of depths](../../claims/Yin_C_G0147_v275.md#reduction) | Translation and reciprocal in (13), strict dyadic rounding, Hölder, endpoint coefficients and both ranges of (1). |
| [Finding](#finding) | [Orbits](../../claims/Yin_C_G0147_v275.md#orbits) | Transitivity, index, periods, full rotation orbits, nonmonic case and the bound at every dyadic order. |
| [Finding](#finding) | [Single factor](../../claims/Yin_C_G0147_v275.md#single) | Extraction, all powered rows, sign and zero cases in (14), conjugacy, telescope and constant in (2). |
| [Finding](#finding) | [Unit fibers](../../claims/Yin_C_G0147_v275.md#unit-fibers) | Conjugate choices, inverse Frobenius, multiplicities, fixed-base ratios, common majorant and summation of (15). |
| [Finding](#finding) | [Endpoint fibers](../../claims/Yin_C_G0147_v275.md#endpoints) | Both signs, odd phase and ratio classes in (16), maxima, union over triples and the irreducible example. |
| [Finding](#finding) | [Consequences](../../claims/Yin_C_G0147_v275.md#consequences) | All strict-price inferences, shrinking slack, simultaneous removals, uniform witness estimate and limits for the Task. |
| [Finding](#finding) | [v270 common depth](../../claims/Yin_C_G0147_v270.md#statement) | Comparison with its single threshold for a finite set of residues. |
| [Finding](#finding) | [v270 powers](../../claims/Yin_C_G0147_v270.md#tower) | Comparison with its single tower base, reduced exponents and two denominator regimes only. |
| [Finding](#finding) | [v270 resultant](../../claims/Yin_C_G0147_v270.md#resultant) | Integral scalar and linear factors for arbitrary rows, including negative valuations and contents. |
| [Finding](#finding) | [v270 residues](../../claims/Yin_C_G0147_v270.md#residues) | Inverse Frobenius and odd torsion in (12), without importing the unique-base or degree assumptions. |
| [Finding](#finding) | [v252 local proof](../../claims/Yin_C_G0147_v252.md#proof) | Frobenius transport and the translated coefficient argument, checked here for arbitrary integral inputs at two. |
| [Finding](#finding) | [C345 v366 inequality](../../claims/Yin_C_G0345_v366.md#statement) | Only (1) for coprime complex rows with positive degree sum, applied to both (10) and (14). |
| [Finding](#finding) | [Boundary factor](../../claims/Yin_C_G0345_v366.md#factor) | Strict positivity and the zero-free analytic multiplier for that inequality. |
| [Finding](#finding) | [Sylvester determinant](../../claims/Yin_C_G0345_v366.md#sylvester) | Truncation, column norms, constant-row endpoint and exact limiting coefficient. |
| [Finding](#finding) | [v254 infima](../../claims/Yin_C_G0147_v254.md#statement) | Strict cofactor lattice, separate multiplicity infima and rational rank at the same price. |
| [Finding](#finding) | [v254 rank](../../claims/Yin_C_G0147_v254.md#energy) | Second limit in (3) for fixed data strictly above the infimum. |
| [Finding](#finding) | [v254 dimension proof](../../claims/Yin_C_G0147_v254.md#proof) | Common exponent, finite approximations, product span and order of limits. |
| [Finding](#finding) | [v259 setup](../../claims/Yin_C_G0147_v259.md#statement) | Monic reciprocal input of positive measure and identical strict allowance. |
| [Finding](#finding) | [v259 cutoff](../../claims/Yin_C_G0147_v259.md#rank) | First bound in (6) for the full squarefree product of positive degree at equality in the price condition. |
| [Finding](#finding) | [v259 count tests](../../claims/Yin_C_G0147_v259.md#proof) | Density, active equalities and count identity in (9) used for that finite inequality. |
| [Finding](#finding) | [v259 product](../../claims/Yin_C_G0147_v259.md#product) | Discriminant of the whole product, smoothing error, rank chord and strict logarithmic bound. |
| [Finding](#finding) | [v266 tower](../../claims/Yin_C_G0147_v266.md#statement) | Exact exceptional lists and first lower bound in (1) for comparable allowances and bounded price. |
| [Finding](#finding) | [v266 matrix](../../claims/Yin_C_G0147_v266.md#matrix) | Finite prescriptions in (4) underlying the degree bound and v269. |
| [Finding](#finding) | [v266 penalties](../../claims/Yin_C_G0147_v266.md#proof) | Stationarity and the bounds on total and exceptional degrees used in (4). |
| [Finding](#finding) | [v266 factor tests](../../claims/Yin_C_G0147_v266.md#test) | Predecessor loss for both active and inactive factors. |
| [Finding](#finding) | [v266 preimages](../../claims/Yin_C_G0147_v266.md#pullback) | Multiplicities of the designated factor and the triangular sum bound. |
| [Finding](#finding) | [v266 Gram estimate](../../claims/Yin_C_G0147_v266.md#gram) | Entry sum and the simplified inequality used at the strict threshold. |
| [Finding](#finding) | [v266 thresholds](../../claims/Yin_C_G0147_v266.md#threshold) | Uniform lower bound on compulsory degree after excluding both lists. |
| [Finding](#finding) | [v269 rotation theorem](../../claims/Yin_C_G0147_v269.md#statement) | Theorem 1 (2) for the invariant coordinates at the same strict price and fixed rotation order greater than eight times the price bound. |
| [Finding](#finding) | [v269 list criterion](../../claims/Yin_C_G0147_v269.md#lists) | Signed comparison used for simultaneous removal. |
| [Finding](#finding) | [v269 criterion proof](../../claims/Yin_C_G0147_v269.md#proof) | Variations and the contradiction with v266 (4) used in Theorem 1. |
| [Finding](#finding) | [v269 operators](../../claims/Yin_C_G0147_v269.md#operators) | Power product (10) at every dyadic exponent with leading coefficient, integrality and length, and the rotation estimate (12). |
| [Finding](#finding) | [v269 rotation proof](../../claims/Yin_C_G0147_v269.md#rotation) | Multiplicity control and cancellation of the full invariant sublist for (2). |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1 of v1, total natural logarithm, probability arclength, leading coefficient and multiplicities, excluding the height identification. |
| [Finding](#finding) | [JT26](../literature/JT26/Yin_U001.md#polynomial-conventions) | Section 2 conventions and the unit's explicit resultant normalization with both leading coefficients, independent of the congruence theorem. |
| [Finding](#finding) | [Bui15](../literature/Bui15/Yin_U001.md#bui15-u001) | Section 1, p. 246, unramified coefficient ring with uniformizer two and the odd-order digit qualification. |
| [Finding](#finding) | [The26b](../literature/The26b/Yin_U001.md#the26b-u001) | Tags 09EC and 09ED in the October 15 snapshots, surjection for finite Galois number fields with separable residue extension, including ramification. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, proof and centered corollary (1.2) with integrable circle zeros despite the electronic display issue. |
| [Finding](#finding) | [R0562 v371](Yin_R_G0562_v371.md#sylvester-row-integral-review) | Independent finding on C345 v366 (1), including the exact degree coefficient and constant-row case. |
| [Finding](#finding) | [R2072](Yin_R_G2072_v1.md#finding) | Independent coverage of the v252 local lift and initial depth calculation. |
| [Finding](#finding) | [R2076](Yin_R_G2076_v1.md#finding) | Independent coverage of v254 strict rank and its product argument. |
| [Finding](#finding) | [R2081](Yin_R_G2081_v1.md#finding) | Independent coverage of the full product inequality v259 (6) and its unchanged inputs. |
| [Finding](#finding) | [R2090](Yin_R_G2090_v1.md#finding) | Independent coverage of v266 (1) and (4), with the spacing difference checked above. |
| [Finding](#finding) | [R2093](Yin_R_G2093_v1.md#finding) | Independent coverage of v269 (10) and the invariant removal theorem including its signed criterion. |
| [Finding](#finding) | [R2094](Yin_R_G2094_v1.md#finding) | Independent coverage of v270 normalization and residue calculations only, excluding the conditional reliance on v269. |
