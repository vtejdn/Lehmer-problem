---
author: Yin
---

# Simultaneous attainment of coefficient ideals by a unit of small absolute height

## Finding

I found no mathematical gap in the full statement and proof of [C992 v20](../../claims/Yin_C_G0992_v20.md#statement), including the polynomial corollary.
The ideal equalities and exclusion of torsion hold for every root, and the quantitative height estimate holds for at least one root at each admissible degree.

I performed this initial independent review for Sheng Yin at 2026-12-30T17:49 UTC as an isolated agent with no role in developing the proof.
I checked the entire working file `mathematics/claims/Yin_C_G0992_v20.md` with SHA-256 `AB9AC71B43423DCED037EF3031EFC4B4A58FDBCFD0A71941114DD0054FE1074E`.
The assignment supplied the scope and earlier adoption metadata.
I formed my initial finding from the fixed text and the cited mathematical passages with assessment histories withheld, then checked the relevant input selections and source evidence.
I used no development dialogue, author defense or earlier project review as proof evidence.

### Principalization and evaluation at the nodes

For each nonzero integral ideal the class group gives a principal positive power with a nonzero integral generator.
Adjoining the finitely many indicated radicals gives a single finite extension \(F/K\) fixed before choosing the degree.
At each prime of this field the equality of powers gives \(h_i\operatorname{ord}(d_i)=h_i\operatorname{ord}(\mathfrak a_i\mathcal O_F)\), including at ramified primes.
Thus division by \(d_i\) gives integral coefficients generating the unit ideal.
Scaling one primitive representative to another multiplies the coordinate ideal by the scale, so the scale and its inverse are integral.
Homogeneity therefore preserves the unit condition when duplicates are removed.
Keeping the two specified coordinate representatives fixes the two extreme coefficients exactly.

In a splitting field \(L\) over \(F\), monicity gives \(Q(X,Y)=\prod_l(X-\theta_lY)\), with multiplicities.
Substitution at \((-B_i,A_i)\) gives the sign \((-1)^n\) and covers either zero coordinate.
Each factor of the unit product is integral, hence invertible, and multiplying back by \(d_i\) gives exactly \(\mathfrak a_i\mathcal O_L\) for each root and each form.
Every integral substitution belongs to that extended ideal, which proves minimality at every prime.
The constant coefficient makes the roots units.
For a torsion root, the absolute norm of \(2-\theta_l\) is one and each factor in that norm has modulus at least one, forcing \(\theta_l=1\).
Then \(2+\theta_l=3\) cannot be a unit.
The two auxiliary forms work even for an empty initial list.
Height zero for a unit would put all conjugates on the circle by the norm identity.
The polynomials on their simultaneous positive powers have integer coefficients by Galois invariance and integrality, with fixed degree and binomial coefficient bounds.
Only finitely many powers are then possible, forcing torsion as in C933 v238.

### Integral interpolation and uniformity

Distinct projective points give nonzero determinants in \(F\), so \(D\) is fixed and nonzero.
The count of split monic quadratics includes double roots and leaves \(q(q-1)/2\) irreducibles, including one when \(q=2\).
Their homogenizations have value one at \((1,0)\) and no projective zero.
The Chinese remainder theorem applies to the two free coefficients at the distinct prime divisors of \(D\).
Every primitive vector stays nonzero at each such prime, even if several points coincide after reduction.
Thus the values of \(R\) are units modulo the full ideal \((D)\), including all prime powers.
Take \(m\) twice the least common multiple of their orders in this finite unit group.
For every \(m\mid n\) with \(n\ge k\), each correction has integral scalar since \(\delta_j\mid D\), and degree \((k-1)+(n-k+1)=n\).
The identity \(M_j(u_j,v_j)=1\) follows from the coordinate ideal.
The correction vanishes at every other node and gives exactly the desired difference at its own node.

### The two lattice estimates

A fixed nonzero coordinate has absolute norm at least one, giving \(H_j\ge0\) even if some \(R_{j,\sigma}<1\).
The weights sum to \([F:\mathbb Q]\), so the target with entries \(n e_\sigma(\log R_{j,\sigma}-H_j)\) has sum zero.
The kernel of unit reduction modulo \(D\) has finite index, hence its weighted logarithms have finite index in the full logarithmic lattice of the maximal order.
A fixed covering radius \(B\) bounds the error in each weighted coordinate.
Dividing by \(e_\sigma\) gives (4) with \(C_1=\exp B\), also in rank zero and with the exact choice one at the coordinate points.
At the selected node the power of \(z_{j,\sigma}\) cancels in the interpolation formula.
Every other summand vanishes there.
The scalar bound \(C_1R_{j,\sigma}^{k-1}/|\sigma\delta_j|\) and monomial shifts of the fixed \(L_j^\sigma\) give a common coefficient bound \(C_U\) over all places at infinity and admissible degrees.

Over each completion, vanishing at a point gives divisibility by its linear factor by eliminating the pure power after a change of coordinates.
Distinct linear factors are nonassociate primes, so their product divides the difference, with homogeneous quotient of degree \(n-k\) even when \(n=k\) and with zero quotient allowed.
Real coefficients at real places and conjugate choices at paired places give the required Euclidean vector for each coefficient.
A single element of \(\mathcal O_F\) approximates that vector in all coordinates within a fixed covering radius \(C_2\).
Rounding separately for each monomial preserves every node value after subtracting \(VW\).
Each output coefficient uses at most one error per coefficient of \(V^\sigma\), giving the uniform bound
\[
 C=\max\{1,C_U+C_2\max_\sigma\|V^\sigma\|_1\}.
\]
This bound is independent of the size of \(P_n\) and the number of rounded coefficients.

### Heights and polynomial content

Every embedding of \(F\) extends to exactly \([L:F]\) embeddings of \(L\) into \(\mathbb C\).
The finite contributions vanish for integral roots, so summing their heights with multiplicities gives
\[
 \sum_l h(\theta_l)=\frac{1}{[F:\mathbb Q]}
 \sum_{\sigma:F\hookrightarrow\mathbb C}m(Q_n^\sigma)
 \le \log(C\sqrt{n+1}).
\]
Here the sum includes both members of each complex pair.
The leading term contributes \(\log 1=0\), and the center value one permits the centered circle formula with integrable boundary zeros.
For the roots \(\alpha\) of each embedded polynomial, the product of the moduli is one, so \(\sum_{|\alpha|<1}(-\log|\alpha|)=\sum_{|\alpha|>1}\log|\alpha|\).
Concavity applied to the squared modulus under normalized Haar measure and orthogonality give the logarithm of the Euclidean coefficient norm as the upper bound.
Dividing the bound by \(n\) gives an upper bound for the least height that tends to zero along the fixed progression.
It is strictly below any prescribed \(\varepsilon>0\) for all sufficiently large multiples of \(m\).

For an integral unit of degree \(d\) the total natural logarithmic measure of its minimal polynomial is \(d\,h(\theta)\).
Indeed bounded \(d\) and bounded height give only finitely many such polynomials, since each coefficient is bounded by the corresponding binomial coefficient times \(\exp(dh(\theta))\).
The positive heights tending to zero therefore require unbounded degrees.
This estimate alone does not imply decay of the total measure.
The scope ends with the intermediate lemma and corollary and excludes any trace-lift application or Task verdict.

In one finite splitting field write \(f_i=c_i\prod_r g_{ir}\) with integral linear factors and a nonzero scalar that can have denominators.
A single application to the combined list gives one unit in a common further finite extension.
At any prime there, let \(w(g)\) be the minimum coefficient valuation.
Dividing by a coefficient realizing the minimum gives a polynomial over the local ring with nonzero reduction.
The product of these reductions is nonzero in the residue polynomial ring, so
\[
 \operatorname{ord}(f_i(\theta))
 =\operatorname{ord}(c_i)+\sum_r w(g_{ir})
 =w(f_i).
\]
The first equality uses the simultaneous linear ideal identities and the second includes the scalar even for negative valuation.
The original coefficients generate the extended content ideal, so this calculation proves (5) at all primes, including for repeated factors and constant polynomials.

### Source coverage

I accept the cited established inputs at the statements and conventions recorded in the local source passages below.
Con26 Section 3 counts one coordinate per complex pair with weight two in the logarithmic map, resolving the wording issue on its first page.
Hay59 formula (1.2) and the recorded treatment of boundary zeros supply the needed logarithmic modulus despite the issue in the electronic edition’s general display.
I checked applicability using the cited local evidence without independently auditing the original source proofs.
I checked the principalization and finite power arguments directly.
The earlier residue prescription in C992 v10 supplies context only.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0992_v20.md#origin) | I checked the comparison with single residue adjustment and the role of one common scalar. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0992_v20.md#statement) | I checked the quantifiers for the extension, fixed degree progression, uniform bound, all roots and least height. |
| [Finding](#finding) | [Projective points](../../claims/Yin_C_G0992_v20.md#points) | I checked principalization, primitive representatives, both coordinate values, simultaneous attainment and positive height. |
| [Finding](#finding) | [Finite interpolation](../../claims/Yin_C_G0992_v20.md#finite) | I checked residue fields, prime powers, the common step and integral corrections. |
| [Finding](#finding) | [Archimedean interpolation](../../claims/Yin_C_G0992_v20.md#arch) | I checked the congruence subgroup, weighted targets and bounds at every embedding. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0992_v20.md#round) | I checked exact divisibility and the simultaneous approximation error after multiplication by the fixed form. |
| [Finding](#finding) | [Root selection](../../claims/Yin_C_G0992_v20.md#height) | I checked multiplicities, embedding averages, boundary zeros and the bound for a least height. |
| [Finding](#finding) | [Polynomial content](../../claims/Yin_C_G0992_v20.md#polynomials) | I checked common splitting, scalar denominators, content after extension and the limitation on total measure. |
| [Finding](#finding) | [C992 v10 residue adjustment](../../claims/Yin_C_G0992_v10.md#units) | I checked the contextual comparison with a prescribed class modulo an integer in an extension. |
| [Finding](#finding) | [C992 v10 principalization](../../claims/Yin_C_G0992_v10.md#minimum) | I checked the equality of extended ideals obtained by adjoining roots of generators. |
| [Finding](#finding) | [C933 v238 finite power lists](../../claims/Yin_C_G0933_v238.md#layers) | I checked the zero measure argument on the monic minimal polynomial of a unit. |
| [Finding](#finding) | [Sut18](../literature/Sut18/readme.md#discriminant) | I used only class group finiteness in Corollary 14.18 on page 8 of the 24 October 2018 lecture. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | I checked integer prime exponents and the absolute logarithmic height convention in version 5, Section 2, page 4. |
| [Finding](#finding) | [Con26](../literature/Con26/Yin_U002.md#con26-u002) | I checked the Euclidean order lattice and the weighted logarithmic unit lattice for the maximal order in Section 3, pages 4–7. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | I checked normalized Haar measure and the leading coefficient in the one-variable formula in version 1, Section 1. |
| [Finding](#finding) | [Hay59](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and boundary integrability in the TIFR electronic edition, Part I, Section 1.2. |
