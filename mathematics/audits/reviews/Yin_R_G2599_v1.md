---
author: Yin
---

# Independent review of the degree bound from three fibers

<a id="finding"></a>
## Finding on C147 v317

At 2026-12-29T06:46 UTC I found the full argument of [C147 v317](../../claims/Yin_C_G0147_v317.md#statement) valid for every permitted column, matrix and triple of rows with a nonempty set of nontorsion factors.
Both estimates have absolute constants, including when the joint height is replaced by its infimum.
I reviewed this as a separate Codex agent for Sheng Yin with no part in developing the proof.
I formed and reported my initial findings from the supplied text and its mathematical inputs before consulting prior assessments or reviews.
The initial SHA-256 was F421463B5B6D19ED7BF40DE973E314A2624E374115CEE9BA46DBFF76C0B5DE0A.
I checked the clarified text with SHA-256 3DD4244F9E1C904B8D7223004FF036397D96921115CE08FA4E57E33B24E7BE51.
Its only change makes explicit the restoration of the three integer contents already accounted for in my initial check.

### A single choice of exponents

A common shift to minimum exponent zero preserves the height and gives coprime ordinary polynomials since at least one constant term is nonzero.
The presentation applies even if some forms vanish at zero.
The bound on the number of terms and the coefficient bound at the individual measure cost give logarithmic length \(O(k^2+L)\) with one integral multiplier.
Nonconstancy makes each form nonzero, and pairwise independence forces all three coefficients in a nontrivial rational dependence to be nonzero.
It also excludes common nonconstant Laurent primes in any pair of forms by inversion of the corresponding two rows over \(\mathbb Q\).
Removing each content preserves the relation after rescaling its coefficients and removes all prime integers.
Each common multiplier order adds a diagonal vector, so exactly the factors in \(\mathcal P\) contribute to \(m_0\).

Using the same representative for an exponent in all three rows preserves all coefficient cancellations.
The logarithms of \(2nW\) and \(1+J\) are respectively \(O(k)\) and \(O(k+\log(2+L))\).
The factor \(1/\epsilon\) and the fourth power of the logarithm in the finite test therefore give (3) uniformly for \(a\ge2\).
For a basis of \(V\) of size \(r\), the pivot determinant is a nonzero integer and every needed minor is bounded in modulus by \(R_*^n\) by the row norms.
The pivot solution for \(w_0\) thus costs at most \(r^{3/2}R_*^nT\) in norm, with zero solution for \(r=0\).
The strict diameter inequality follows by taking \(C_2\) above the absolute constant in the bound for \(\log(W n^{3/2}R_*^n)/(aZ)\).
Outside \(V\) each difference excludes at most \((K+1)^{n-r-1}\) tuples if \(r<n\).
The chosen vector has norm at most \(n^{3/2}K R_*^n\), giving the asserted width bound since \(\log K=O(n\log(2R))\).
For \(r=n\) all differences are in \(V\), so the assertion with \(v=0\) also follows.

### Which factors survive

On the test ball a zero of \(w\) belongs to \(V\), and the reverse kernel inclusion is automatic.
Both maps preserve every row and its length.
The finite test thus applies to the indicator of nondiagonal order vectors, with distinct factors counted once.
Additivity and nonnegativity in the original forms give \(0<m_0\le3L\).
For a cut of size \(g>T\), a nonzero common value up to sign would have normalized sum of local logarithms at most \(J-g\lambda(p)<0\) when \(T\lambda(p)>J\).
Including the finite places gives the contradiction to the product formula even for a nonmonic \(p\).
Taking differences of vanishing prefixes gives vanishing blocks, each with a single new exponent because consecutive differences lie in \(V\).
The case of no cut uses the whole row.
The factor \(p(z)\) remains irreducible by additivity of widths and has unchanged measure.
Its parent specializes to a multiple of \(p\) at \(y=1\) since the full row specializes to a nonzero polynomial.
Uniqueness and simplicity in both maps give the same entire order vector even if the common multiplier contains \(p\).
This use of v316 requires neither a prescribed contact nor nonzero constant terms.

### The two remaining rows

After dividing by the common gcd, a prime dividing two rows would divide the third by the relation, since no prime integer divides any row.
At least one positive measure prime remains by (5).
If every selected prime has zero \(y\)-width, this prime depends only on \(z\) up to a unit.
After renumbering, its nonzero nontorsion root \(\alpha\) makes the first row vanish identically in \(y\).
Neither of the other rows can vanish identically there, since then the primitive minimal polynomial of \(\alpha\) would divide all its coefficients in \(y\).

Every remaining prime of positive \(y\)-width would have measure zero.
The positive directional bound excludes support rank two.
In rank one the primitive direction with \(t>0\) gives a univariate irreducible with nonzero constant term and equal measure by Haar invariance.
Voutier's Corollary 2 for degree at least two and the elementary degree one case exclude every nontorsion root, so this polynomial is cyclotomic.
Its binomials retain their positive width at every \(\alpha\ne0\).
Proportionality forces any resulting nonzero root to occur in both rows.
Eliminating \(y\) makes \(\alpha^{st'-s't}\) torsion, so the determinant vanishes.
The oriented primitive directions must agree, forcing equality of the roots of unity.
The same cyclotomic polynomial in this monomial therefore divides both rows.
This contradicts coprimality.

Consequently the last two rows each have one \(y\)-exponent and these exponents agree by nonzero proportionality at \(\alpha\).
The relation forces the first row to have that same exponent.
Taking the lowest coefficient of the common gcd or its value at one multiplies this column by a nonzero scalar in \(\mathbb Q(z)\).
Restoring each content keeps the support and produces a Laurent vector proportional to the original forms.
Their gcd over \(\mathbb Q[z^{\pm1}]\) is a unit, so the reduced denominator of the scalar is a unit.
The matrix has rank two, so both extreme coefficient columns stay nonzero and multiplication by the scalar adds its width to \(d\).
This contradicts (4) and proves that a selected factor has positive \(y\)-width.

### Mass, degree and endpoints

That factor lies outside the retained set of vertical primes.
Using only its \(y\)-width in (6) of v306 gives mass at least \(c_4/(aZ)^3\), independently of the original degree.
Subtracting the retained sum from \(m_1\le e^\epsilon m_0\) leaves the claimed lower bound for the complementary mass in \(m_0\), including equality at the cutoff.
For \(q=2+k+3L\ge3\), the scaled loss \(6\epsilon L(aZ)^3\) is \(O(a^3q^{7-a})\), uniformly small for a fixed sufficiently large \(a\).
Now \(\log J=O(Z)\), so (1) follows.
Each contributing \(m(p)\) is at most \(\deg(p)e^{CZ}/d\), and \(Z\ge1\) absorbs the remaining polynomial loss in (2).
Separability and pairwise disjointness give exactly the distinct points on the nonzero finite domain.
Along a minimizing sequence every factor strictly outside the limiting cutoff is eventually absent.
The weak cutoff therefore gives (1) at the infimum, with (2) following as before.

For \(M=I\) the sum of the entries costs at most \(\log 2\) extra pointwise and \(Z=O(e^{8H})\) for the stated choice of \(L\).
The power example has empty selection.
The two-row example has degree \(l+1\) at fixed height with one counted point, and the final substitution has degree \(l\) and exactly \(l\) counted points at fixed height.

### Sources and limits

I checked the selected decisions and applicable findings below for the unchanged inputs and verified their use in this proof.
I found the recorded source evidence adequate for these uses, including the normalization at finite places and the attribution of the gap estimate to Lenstra.
I used the prior source inspections without rereading the external proofs or reauditing the entire chains behind the accepted inputs.
The comparison with v316 concerns its ramification estimate and the specialization argument alone.
This review establishes no construction at prescribed joint height and no Task completion.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0147_v317.md#origin) | Scope of the ramification comparison and the new degree question. |
| [Finding](#finding) | [Three fibers](../../claims/Yin_C_G0147_v317.md#statement) | All row, height and measure hypotheses, (1) and (2), infimum and examples. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v317.md#presentation) | Common multiplier, contents, linear relation, representatives and (3). |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0147_v317.md#weights) | Both minor estimates, grid avoidance, extreme ranks, (4) and the width bound. |
| [Finding](#finding) | [Vertical factors](../../claims/Yin_C_G0147_v317.md#vertical) | Both kernels, (5), gap threshold, specialization and full order vectors. |
| [Finding](#finding) | [Intersection](../../claims/Yin_C_G0147_v317.md#intersection) | Gcd, rank one, common root, restoration of contents and the strict diameter contradiction. |
| [Finding](#finding) | [Mass](../../claims/Yin_C_G0147_v317.md#charge) | Contribution from a distinct factor, error uniform in all parameters and conversion to (1). |
| [Finding](#finding) | [Ramification](../../claims/Yin_C_G0147_v316.md#statement) | Comparison with (1) and (2) for the contact at zero. |
| [Finding](#finding) | [Specialization](../../claims/Yin_C_G0147_v316.md#orders) | Retention by cuts and the order comparison for the same parent. |
| [Finding](#finding) | [Common presentation](../../claims/Yin_C_G0147_v312.md#presentation) | Single multiplier and length cost for all eligible forms. |
| [Finding](#finding) | [Improved box](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with integrality and coefficient conclusions. |
| [Finding](#finding) | [Height and coefficients](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity and (5) for complex determinant-one matrices. |
| [Finding](#finding) | [Recovery](../../claims/Yin_C_G0147_v293.md#recover) | Dependence of the coefficient bound on the measure of the individual combination. |
| [Finding](#finding) | [Finite test](../../claims/Yin_C_G0147_v308.md#statement) | Radius, maps to both free groups, uniqueness, simplicity and sums over order classes. |
| [Finding](#finding) | [Short relations](../../claims/Yin_C_G0147_v308.md#greedy) | The common saturated lattice and unchanged lists of image coefficients. |
| [Finding](#finding) | [Relative comparison](../../claims/Yin_C_G0147_v308.md#relative) | Uniform comparison with the same quotient and composition of the order assertions. |
| [Finding](#finding) | [Single cut](../../claims/Yin_C_G0147_v311.md#gaps) | All-place bound at an arbitrary gap without a degree or multiplicity cutoff. |
| [Finding](#finding) | [One width](../../claims/Yin_C_G0147_v306.md#lower) | Positivity in rank one and (6) with no bound on the other width. |
| [Finding](#finding) | [Directional estimates](../../claims/Yin_C_G0955_v1.md#statement) | Equations (2) and (3) for primitive rationally irreducible factors of rank at least two. |
| [Finding](#finding) | [Polynomial height](../../claims/Yin_C_G0955_v1.md#height) | Integrability and additivity for primitive integral factors. |
| [Finding](#finding) | [Geometric factors](../../claims/Yin_C_G0955_v1.md#rates) | Identical support up to translation and the positive lower bound after descent. |
| [Finding](#finding) | [Iterated Jensen](../../claims/Yin_C_G0345_v331.md#pair) | Integrability and nonnegativity for nonzero integral Laurent polynomials after a monomial shift. |
| [Finding](#finding) | [Gap attribution](../../claims/Yin_C_G0345_v250.md#cuts) | Lenstra’s Proposition 2.3 and the scope of the unit calculation. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0345_v929.md#gap) | Coefficient bounds at all places in the product formula. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithms, probability Haar measure and Jensen’s formula. |
| [Finding](#finding) | [Absolute height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Leading coefficients, finite places and primitive minimal polynomials. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for arbitrary nonzero nontorsion algebraic numbers of degree at least two. |
| [Finding](#finding) | [Prime interval](../literature/Erd32/Yin_U001.md#erd32-u001) | Endpoints for the rank at least two estimate in v306. |
| [Finding](#finding) | [Gauss’s lemma](../literature/Hun74/readme.md#primitive-products) | Primitive products and divisibility upon clearing denominators. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Coverage of the common multiplier and coefficient bound in v293. |
| [Finding](#finding) | [R2549](Yin_R_G2549_v1.md#finding) | Coverage of both rank cases for (6) in v306. |
| [Finding](#finding) | [R2552](Yin_R_G2552_v1.md#finding) | Coverage of the simultaneous finite test and the order vectors in v308. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Coverage of the improved presentation in v310. |
| [Finding](#finding) | [R2555](Yin_R_G2555_v1.md#finding) | Coverage of the individual cut and all places in v311. |
| [Finding](#finding) | [R2556](Yin_R_G2556_v1.md#finding) | Coverage of the simultaneous length bound in v312. |
| [Finding](#finding) | [R2594](Yin_R_G2594_v1.md#finding) | Coverage of the contact comparison and specialization in v316. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Coverage of the directional lower bound and descent in C955 v1. |
| [Finding](#finding) | [R562 v591](Yin_R_G0562_v591.md#finding) | Source inspection of Lenstra’s Proposition 2.3 on printed pages 270–271. |
