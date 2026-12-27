---
author: Yin
---

# The reciprocal logarithmic slope on every branch of a plane curve

## Finding

I found no gap in the upper estimate (1) of [C944 v17](../../claims/Yin_C_G0944_v17.md#statement), including its uniformity in both integers and the consequence for a prescribed divisor, at the stated scope of Nguyen-Dang's Theorem 2.1.
I completed this independent review for Sheng Yin at 2026-12-27T21:36 UTC as an isolated agent with no role in developing the proof.
I checked the entire working candidate with SHA-256 `270CA23F332D712472A8469BFEFF7E501830130F4A9C89B267B045920568F9A4`.
I first read the candidate and the cited mathematical arguments with assessment histories excluded.
The candidate itself describes the source limitations.
I formed my initial findings before opening the input decisions, source audits or earlier review findings.
I then checked the relevant decisions and the evidence for the inputs below.
This finding covers the intermediate upper bound.
A lower bound at these scales, the content at selected primes and the unrestricted Mahler measure question remain outside the conclusion.

### Components, projection and orders

The distinct normalized conjugates of one geometric factor have rational product dividing \(F\) with rational quotient.
Irreducibility forces the quotient to be constant, so every factor occurs once and has the same support as its conjugates.
A line containing that support would give a parallel line containing the product support.
Thus each factor \(G\) has full rank, both partials survive modulo \(G\), and the common cofactor cancels in the function field.
A constant slope \(c\) would make \(jXG_X+(q-c)YG_Y\) a scalar multiple of \(G\) by total degree.
Its coefficient weights cannot be constant on a full rank support since \(j>0\).

The coprime exponents recover \(\beta=x^\lambda y^\mu\), also for \(j=1\).
Primitivity in \(X\) over \(\mathbb Q[Y]\) prevents \(F(X,y)\) from vanishing identically, giving \(\deg_{\mathbb Q} y\ge d/\deg_X F\).
In each elimination the Sylvester map is injective by coprimality over the fraction field, and its adjugate on the constant column gives an ideal identity even if the second polynomial has degree zero in the eliminated variable.
Consequently the bounded degree resultants with the partials and \(D\) exclude their vanishing at the chosen point eventually.

For \(D-ZA\) the indeterminate \(Z\) and nonzero \(A\) on each component give coprimality.
Substitution of \(D/A\) kills a rational irreducible factor of each resultant in the function field of the curve over \(\mathbb Q\).
Clearing denominators gives identities modulo \(F\), valid on every component and at the chosen point.
Nonconstancy of the coordinates and the slope forces both degrees of each selected factor to be positive.
After clearing denominators and removing contents, products of primitive multivariate polynomials remain nonzero modulo every prime, so Gauss's lemma gives integral cofactors.
Choosing \(b_1\) greater than the coordinate degree of the determinant separates the coefficients of the divisor and cofactor under the univariate substitution.
The bounded univariate degree, multiplicativity of measure and the integral cofactor of measure at least one give logarithmic size \(O(L)\).
Coprime coefficient lists over \(\mathbb Q[Z]\) prevent identically zero specializations.
Adjoining both coordinates thus costs at most \(m_Xm_Y\) over \(\mathbb Q(z)\).
Every nonzero member of \(\mathbb Q(Z)\) of uniformly bounded numerator and denominator degrees therefore avoids zeros and poles at the conjugates of \(z\) eventually, even when its coefficients vary with the input.

The inverse character formulas follow from \(j\lambda+q\mu=1\), and \(jD_SF=\mu D-A\) gives (3).
A retained series pair embeds the function field of its geometric component because its first coordinate is transcendental over \(\overline{\mathbb Q}\) and the component equation stays irreducible over the rational function field in that coordinate.
Thus the chain rule gives \(d\log S=w^M d\log X\) even at a singular center, with division performed in the field of series.
The residue vanishes, so \(q\mid\operatorname{ord}_wY\).
The uniform order bounds below and \(q\to\infty\) force both orders to be zero.
For \(X/a=1+cw^r+\cdots\), the logarithmic derivatives give the respective first terms \(qc w^r/j\) in \(Y/b-1\) and \(rc w^{M+r}/(M+r)\) in \(S/s-1\).
Both coefficients are nonzero in characteristic zero.

### Parametrization and simultaneous matching

The monic transform has integral coefficients and nonzero discriminant by separability.
On the punctured disk of simple roots, the local contour sums give holomorphic labels after lifting to the half-plane.
A finite subdivision of a straight segment persists for nearby endpoints, so its unique local matches give a global labeling there.
The translation permutation is locally constant and the common factorial \(M\) kills both permutations.
Bounded monic roots extend at zero.
Division by the leading coefficient bounds pole orders, and reversing the equation bounds zero orders because the constant coefficient polynomial is nonzero.
A constant root would be algebraic and would give a factor independent of \(Z\).
Thus \(P(w^M,a)\) is nonzero for any finite center \(a\), and divisibility by the displacement bounds \(r\) by \(M\deg_Z P\).

All pairwise separation orders of the monic roots are nonnegative and their doubled sum is the discriminant order.
The choice of \(b_0\) separates every distinct pair, including the vacuous case of one root.
At each successive substitution the first nonzero coefficient polynomial has the required coefficient as a root, so it has positive degree at most \(m\).
The local root bounds after division by its actual leading coefficient propagate heights \(O(L)\) through boundedly many adjunctions.
In the product for \(R_i\) only the selected factor still depends on \(U\) in its first term.
The remaining leading coefficients have nonzero product, giving precisely the linear specialization and the recursion (5) over one field \(E\) of bounded degree.
At finite places the outer \(w\) gives the inductive bound \((R')^k\) for the coefficient of index \(k\).
At infinity the weighted absolute sum through degree \(k\) is at most \(\tau m'R'\) once that through \(k-1\) is at most one, since each power uses only that truncation.

For either test polynomial \(\Psi\), symmetry separately in the complete coordinate lists gives a polynomial in \(V\) over \(\mathbb Q(Z)\) with bounded coefficient degrees.
Its lowest nonzero coefficient is up to sign the product of the nonzero formal test values.
It stays defined and nonzero at every conjugate under consideration.
With one embedding of \(E\) fixed at the place, convergence preserves every formal zero and the specialized factorizations exhaust both root lists.
An extra vanishing pair would raise the multiplicity at \(V=0\).
For a common choice of \(w\), the indices realizing the actual coordinates therefore pass both formal tests simultaneously.
This argument permits several geometric components and several parametrizations of a branch.

### Radii, strict comparison and multiplicity

The centers and leading displacements require only boundedly many terms of (5) after the bounded shifts from the leading polynomials.
For each nonzero datum the leading and constant coefficients of its primitive minimal polynomial control opposite signs of every finite valuation.
Their product costs at most twice the degree times the height in logarithm.
The same height bounds control all complex images and inverses, so the common integer \(W_0\) can also dominate \(q\) with \(\log W_0=O(L)\).
No bound of this size on \(h(s_\alpha)\) is needed.

After extracting the initial monomial, geometric inversion and multiplication involve compositions of the index with at most exponential total count.
The finite bounds use maxima and integral binomial coefficients, including for \(-j\).
At infinity \(\binom{j+l-1}{l}\le j^l\) follows by mapping ordered lists onto multisets, and \(q^l\) bounds the positive power coefficients.
This gives (6) with bounded exponents and also convergence of the inverses on (7) for sufficiently large bounded \(C_1\).
At \(R_p=1\) every positive degree term of a normalized coordinate has modulus less than one there and the leading character coefficient is a unit.

Write \(h=h_\alpha\).
For \(l\ge1\) the stated lower bound on \(C_1\) gives \(C(h+l+2)-C_1l\le-(h_*+6)l\).
At infinity the weighted relative tail is therefore bounded by \(\sum_{l\ge1}2^{-5l}=1/31\).
At a finite place with \(R_p>1\) the same exponent makes the maximum strictly less than one, and for \(R_p=1\) the bound is \(|w|_p\).
The leading term cannot cancel.
The remaining factor \(R_v^C|w|_v^{h-M}\) is strictly below one at finite places and at most \(2^{C-C_1}\) at infinity.
This proves both strict bounds in (8).

The single choice \(N=W_0^{MC_1}\) precedes \(J,B\) and depends only on the indicated polynomial and exponents with the fixed degree bounds.
The strict inequalities for positive contributions in (10) place every \(M\)-th root inside (7), even when \(B=JN\).
At an actual pair the quantity \(1+H_\alpha=1/s_\alpha\) has modulus one at finite places and modulus greater than \(3/4\) at infinity.
Thus \(s_\alpha=1\) is excluded and division yields (9).

At \(h+1\) distinct parameters the divided difference of order \(h\) annihilates the constant target.
The generating function \(t^h/\prod_i(1-tw_i)\) gives a leading contribution \(c_{\alpha,h}\) and at most \(\binom{h+l}{h}\) monomials of degree \(l\) in the contribution of index \(h+l\).
The operation commutes with the convergent sum as a fixed finite linear combination of values.
The preceding tail bounds at the largest parameter modulus exclude cancellation even for arbitrarily close nodes.
A parameter on a fixed pair determines the image of \(\beta\), so the count of embeddings is at most \(h\) per branch and rational place.

### Discriminant and excess

The finite contribution before subtraction in (10) has coefficient \((v_p(B)+v_p(z_\tau)-v_p(J))_+\) on \(\log p\).
Subtracting \(v_p(B)\) gives the claimed inequality for either sign of the slope valuation and allows common factors of \(B,J\).
There are \(ef\) embeddings inducing a given prime and both members of a complex pair count.
For \(0<v_p(z_\tau)<1\) a positive term requires \(p\nmid J\).
The value group in the original completion bounds the valuation by \((e-1)/e\).
The trace dual calculation in C901 v618 gives different exponent at least \(e-1\), since the derivative of the Eisenstein polynomial at the uniformizer has at least that order.
Thus the entire prime costs at most \(f t_{\mathfrak P}\log p\), including wild ramification.
The norm of the different sums these bounds outside \(J\) to \(d(\delta_K-\delta_{p\mid J}(K))\).

All remaining positive finite terms have \(v_p(z_\tau)\ge1\), including every positive term over a divisor of \(J\).
By (9) the normalized valuation of \(s_\alpha-1\) is strictly larger, so the integer order \(k\) in \(E_\alpha\) is at least two even at the endpoint \(v_p(z_\tau)=1\).
The cost per embedding is bounded by \(k\log\mathrm N\mathfrak p\le2(k-1)\log\mathrm N\mathfrak p\).
At infinity \(J/B\le1\) and (9) give the bound \(\log^-|s_\alpha-1|\).
The fixed coefficient embedding selects one prime or complex embedding per branch at each rational place.
After applying the count, extending to all primes and complex embeddings gives upper bounds since each term is nonnegative.
Using \(h(1/(s-1))=h(s-1)\) removes one copy at each finite zero and gives exactly the excess with the degree factor in (11).

The products of successive power bases form a rational basis of \(E_\alpha\) with both exponents below \(d_\alpha\).
The determinant bound accounts for nonintegrality by the fractional ideal generated by the basis, whose finite orders are the minima of the basis orders.
It gives \(\delta_{E_\alpha}=O(L)\).
The support of \(s_\alpha\) lies in the union of the two coordinate supports, where summing absolute orders with norm weights costs at most \(2d_\alpha(h(a_\alpha)+h(b_\alpha))\).
Thus \(\rho=O(L)\) while \(h(s_\alpha)=O(qL)\).
For \(C_*=32^{18}\) the chosen integer \(R\) satisfies \(q^{1/(C_*+1)}\le R\le4q^{1/(C_*+1)}\).
Since \(3\le C_*\) and the degrees are bounded, all three terms are \(O(Lq^{C_*/(C_*+1)})\).
The bounded branch count and orders allow division by \(d\) with the stated uniform constants.
The error is \(o(L)\) by the fixed positive exponent \(1/(C_*+1)\) and \(q=d^{1+o(1)}\).
Taking \(J=J_0N\) and \(B=JN+1\) gives coprimality and the required logarithmic size.

### Source scope

I checked the cited height, content and different inputs in the local source records.
C901 v624 and the contact estimates in ND26 §3 explain the method.
The local estimates here use the normalized slope and the value group of \(K\) directly.
I accept the asymmetric inequality for this use through the recorded inspection of Khai-Hoan Nguyen-Dang, *Schinzel's factorization conjecture*, Hexagon 2612.05226v1, Theorem 2.1 on p. 6 and the exponent on p. 10.
The field can be \(E_\alpha\) itself and \(s_\alpha\) can be any of the remaining nonzero values different from one.
The normalization counts each finite zero once and places the discriminant term inside the factor \(R^{C_*}\).
R2337 covers bounded \(R\) and small or zero height by \(\mathcal E_{E_\alpha}(s_\alpha)\le h(s_\alpha)+\log 2\).
Its covering argument also supplies the bound needed independently of the unverified sharper bibliographic attribution on p. 7.

The SHA-256 values of ND26 U001, Ser26 U001 and R2334 v1 agree with those recorded in R2337 v1.
I relied on the reviewed two-step specialization at Ser26 commit `6b1a33c1a32933e35fb9584b09ac00f74f4eea16`, with the point and valuation sets fixed before the polynomial tests.
The two intermediate declarations lie outside the direct challenge targets.
R2334 compares selected exported expressions and J218 records syntactic reachability without type checking.
This evidence relies on the reported external build and kernel checks, their trusted foundations, export fidelity and correspondence to the pinned source.
I used the cited inspections without rereading the original literature, rebuilding the formal project, checking the export myself or repeating the kernel checks.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C944 v17 motivation](../../claims/Yin_C_G0944_v17.md#origin) | I distinguished the first-order comparison from the new branch argument. |
| [Finding](#finding) | [C944 v17 statement](../../claims/Yin_C_G0944_v17.md#statement) | I checked all sequence assumptions, uniformity, the error and the prescribed divisor. |
| [Finding](#finding) | [C944 v17 components](../../claims/Yin_C_G0944_v17.md#components) | I checked the orbit, rank, nonconstant slope and eventual nonvanishing. |
| [Finding](#finding) | [C944 v17 orders](../../claims/Yin_C_G0944_v17.md#orders) | I checked the character inverses, both derivative identities and the first nonzero term on singular branches. |
| [Finding](#finding) | [C944 v17 projection](../../claims/Yin_C_G0944_v17.md#projection) | I checked elimination, coefficient sizes and the growing degree of the slope. |
| [Finding](#finding) | [C944 v17 branches](../../claims/Yin_C_G0944_v17.md#branches) | I checked continuation, the common parameter and the uniform bounds for zeros, poles and displacements. |
| [Finding](#finding) | [C944 v17 series](../../claims/Yin_C_G0944_v17.md#series) | I checked finite separation, heights, the common field and the local recursion. |
| [Finding](#finding) | [C944 v17 matching](../../claims/Yin_C_G0944_v17.md#pairing) | I checked simultaneous specialization of both tests with a fixed coefficient embedding. |
| [Finding](#finding) | [C944 v17 radii](../../claims/Yin_C_G0944_v17.md#cutoff) | I checked (6) through (9) at every place for one integer chosen before both scales. |
| [Finding](#finding) | [C944 v17 count](../../claims/Yin_C_G0944_v17.md#count) | I checked the divided difference and the injection of assigned embeddings into parameters. |
| [Finding](#finding) | [C944 v17 different](../../claims/Yin_C_G0944_v17.md#different) | I checked (10), both signs of the valuation and removal of every prescribed prime from the discriminant sum. |
| [Finding](#finding) | [C944 v17 excess](../../claims/Yin_C_G0944_v17.md#excess) | I checked integral orders, the strict endpoint, multiplicities and (11). |
| [Finding](#finding) | [C944 v17 critical heights](../../claims/Yin_C_G0944_v17.md#asymmetric) | I checked the determinant, radical, variable parameter and total error. |
| [Finding](#finding) | [C944 v17 scope](../../claims/Yin_C_G0944_v17.md#limits) | I checked the external evidence relied upon and the limits of the upper bound. |
| [Finding](#finding) | [C901 v622 Galois argument](../../claims/Yin_C_G0901_v622.md#cuts) | I checked the normalized orbit product and descent of the quotient. |
| [Finding](#finding) | [C944 v8 elimination](../../claims/Yin_C_G0944_v8.md#kernel) | I checked the Sylvester coefficient map and its adjugate for actual degrees. |
| [Finding](#finding) | [C944 v11 continuation](../../claims/Yin_C_G0944_v11.md#branches) | I checked the local contour formula and persistence of matches along straight segments. |
| [Finding](#finding) | [C901 v624 comparison](../../claims/Yin_C_G0901_v624.md#statement) | I compared the two scales and the discriminant outside the selected primes. |
| [Finding](#finding) | [C901 v624 root bounds](../../claims/Yin_C_G0901_v624.md#fields) | I checked height propagation using the actual leading coefficient. |
| [Finding](#finding) | [C901 v624 valuation bounds](../../claims/Yin_C_G0901_v624.md#cutoffs) | I checked the integer bound from the leading and constant coefficients. |
| [Finding](#finding) | [C901 v624 identity](../../claims/Yin_C_G0901_v624.md#excess) | I checked (7) and the precise normalization of the asymmetric input. |
| [Finding](#finding) | [C901 v624 adoption](../../claims/Yin_C_G0901_v624.md#decision-upper-bound-at-the-chosen-scales) | I checked the recorded acceptance and the retained limits on the Witt evidence. |
| [Finding](#finding) | [C944 v1 local degrees](../../claims/Yin_C_G0944_v1.md#line) | I checked embedding counts and the conversion from discrete orders to height weights. |
| [Finding](#finding) | [C944 v1 determinant](../../claims/Yin_C_G0944_v1.md#fields) | I checked (3) for a rational basis generating a fractional ideal. |
| [Finding](#finding) | [C901 v618 trace dual](../../claims/Yin_C_G0901_v618.md#basis) | I checked the power basis and derivative lower bound in (3) for the original completion. |
| [Finding](#finding) | [Smy08 U001 normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the primitive minimal polynomial formula, absolute local weights, multiplicativity and coefficient inequality. |
| [Finding](#finding) | [Hun74 Gauss lemma](../literature/Hun74/readme.md#primitive-products) | I checked the content argument of Lemma III.6.11 and its application to primitive integral factors. |
| [Finding](#finding) | [Con26g U001 norm](../literature/Con26g/Yin_U001.md#con26g-u001) | I checked Theorem 4.8 and the prime weights in the discriminant, including wild primes. |
| [Finding](#finding) | [ND26 U002 contacts](../literature/ND26/Yin_U002.md#nd26-u002-tame) | I compared the distinction between first and higher orders on pp. 17–18. |
| [Finding](#finding) | [ND26 U002 different](../literature/ND26/Yin_U002.md#nd26-u002-different) | I checked the trace convention and the local lower bound. |
| [Finding](#finding) | [ND26 U002 degrees](../literature/ND26/Yin_U002.md#nd26-u002-base-change) | I checked the local degree and lifting conventions used in the trace calculation. |
| [Finding](#finding) | [ND26 edition](../literature/ND26/readme.md#edition) | I checked the Hexagon version and page correspondence against the source record. |
| [Finding](#finding) | [ND26 U001 Theorem 2.1](../literature/ND26/Yin_U001.md#nd26-u001) | I checked the statement on p. 6, the exponent on p. 10 and the location of the discriminant factor. |
| [Finding](#finding) | [ND26 U001 covering](../literature/ND26/Yin_U001.md#approximation) | I checked the scope of the substitute covering bound and its height cost. |
| [Finding](#finding) | [ND26 U001 two steps](../literature/ND26/Yin_U001.md#witt) | I checked the range and the common point used in the two tests. |
| [Finding](#finding) | [ND26 U001 range](../literature/ND26/Yin_U001.md#conclusion) | I checked the uniform conclusion and the recorded acceptance limits. |
| [Finding](#finding) | [Ser26 edition](../literature/Ser26/readme.md#edition) | I matched the pinned release and the two intermediate declaration names. |
| [Finding](#finding) | [Ser26 U001 range](../literature/Ser26/Yin_U001.md#parameters) | I checked the number field conventions and the threshold with width bound 32. |
| [Finding](#finding) | [Ser26 U001 quantifiers](../literature/Ser26/Yin_U001.md#chain) | I checked when the point and valuation sets are fixed relative to the tests. |
| [Finding](#finding) | [Ser26 U001 evidence](../literature/Ser26/Yin_U001.md#verification) | I checked the stated external verification and the source correspondence assumptions. |
| [Finding](#finding) | [R2337 v1 inputs](Yin_R_G2337_v1.md#finding) | I matched the three local digests to the recorded evidence. |
| [Finding](#finding) | [R2337 v1 normalization](Yin_R_G2337_v1.md#statement-and-local-choices) | I compared the height, radical, finite step and error term. |
| [Finding](#finding) | [R2337 v1 covering](Yin_R_G2337_v1.md#simultaneous-approximation-and-the-covering-constant) | I checked the scope of the covering alternative and its independence of the sharper attribution. |
| [Finding](#finding) | [R2337 v1 uniformity](Yin_R_G2337_v1.md#uniformity-and-evidence-limits) | I checked the small cases, the unrestricted field range and the limits of the deduction. |
| [Finding](#finding) | [R2337 v1 bindings](Yin_R_G2337_v1.md#review-bindings) | I checked which source passages and earlier review support the use of (2.1). |
| [Finding](#finding) | [R2334 v1 export](Yin_R_G2334_v1.md#evidence-for-the-external-theorems) | I checked the status of the intermediate declarations, the selected comparisons and the trust assumptions. |
| [Finding](#finding) | [R2334 v1 bindings](Yin_R_G2334_v1.md#review-bindings) | I checked the scope of the reviewed transcription and export evidence. |
| [Finding](#finding) | [J218 results](../../computations/programs/Yin_J_G0218/readme.md#results) | I checked the reported theorem identifiers and the limits of the reference traversal. |
