---
author: Yin
---

# Independent review of coupled Chebyshev equations on a cycle

## Finding

At 2027-01-01T02:22 UTC I found no gap in the complete argument of [Yin_C_G1021_v1](../../claims/Yin_C_G1021_v1.md#statement) for the stated two choices at each vertex.
The full measure bounds hold for every \(r\ge 3\) and \(d_*\ge 11\).
The uniform bound for an individual noncyclotomic irreducible factor holds for \(d_*\ge D_0\) with the absolute constants in (12).
This finding concerns the intermediate Claim alone and makes no Task determination.

Sheng Yin is the human record author under the key Yin.
I reviewed the working file as a separate Codex agent in an isolated context with no role in developing the proof.
The SHA-256 digest of the entire file was `EEEFE8063A158B1E53610CC625BB4D0155418314942FF3C9142E778A4FB50814`.
I formed my initial findings from the candidate and the cited mathematical passages with assessment histories withheld, before consulting the source audits.
I checked the cited primary passages directly and compared their scope with the audit records.
I used no proposer discussion, author defense or prior proof verdict.
The historical references in the construction describe its setting and supply no mathematical hypothesis.

### Integral basis and multiplicities

The recurrence gives \(C_2=X^2-2\), and induction preserves integrality, leading coefficient one and \(C_k(T(z))=T(z^k)\).
Every term replacing \(X_i^{d_i}\) has degree strictly below \(d_i\).
For a monomial divisible by two distinct leading powers, the second displayed power survives the first replacement term by term, even if the replacement introduces more of that variable.
Both orders therefore reach \(U B_i B_j\), and induction on total degree identifies the final reductions.
Different copies of a power at the same index give the same first reduction.
The resulting integral linear map kills each monomial multiple of a defining relation and fixes each reduced monomial.
Congruence to the reduction gives spanning, and applying the map to a relation among the reduced monomials gives independence over \(\mathbb Z\).
The rank is exactly \(\prod_i d_i=N\).

Commutativity preserves the successive eigenspaces and the common eigenline used for quotient induction over \(\mathbb C\).
Polynomial evaluation on the common triangular matrices evaluates each diagonal tuple in the same position, giving both identities in (5).
An omitted solution can be separated from each listed tuple by a coordinate difference normalized to one at that solution.
The product gives a strictly triangular multiplication operator whose \(N\)-th power kills the class of one, contradicting evaluation at the omitted solution.
Applying the same interpolation to a distinct listed tuple makes its trace count its repetitions.
This argument includes nilpotents and coincident projections of distinct tuples.

The characteristic polynomial is monic integral, and clearing \(Z^{-1}\) gives (6) with exactly \(N\) reciprocal quadratic factors counted with repetition.
Each quadratic is reciprocal of degree two with both extreme coefficients one, so the product is reciprocal of degree \(2N\) and primitive.
Both lifts are algebraic integers and inverses of each other, hence units.
For a reciprocal pair the two positive parts of the logarithms sum to the absolute value of either logarithm, including zero at repeated lifts over \(2\) and \(-2\).
This gives (7) with every multiplicity retained.

### Existence, size and the fourth moment

On the cube the sums lie in \([4,6]\) and the products in \([4,9]\).
The increasing real branch follows from \(2\cosh(dt)\), and \(C_{d_i}(3)\ge C_3(3)=18\).
The inverse map sends the lower corner strictly upwards and preserves order on the cube, so coordinatewise convergence and continuity give a solution with every coordinate above two.
Its occurrence in (5) gives a real exterior lift at every vertex.

All embeddings of each lift field extend to the common number field.
At a maximizing pair the two moduli in the trace expression are \(e^R,e^{-R}\), in either order.
The reverse triangle inequality and the neighbor bounds give \(e^R-e^{-R}\le 4e^{2R/d_*}\), hence \(R\le (11/9)\log 5<2\).
The partial exponential sum in (8) equals \(4108417/805255>5\), and the majorant in (9) gives \(4(121/117)^2=58564/13689<5\).
Thus (2) holds at every lift, (7) gives the upper bound in (3), and all moduli tend uniformly to one as \(d_*\) tends to infinity.

For the diagonal coefficient at a basis monomial \(U\), the initial excess degree is at most eight.
A single use of any right side costs at least \(11-2=9\) degrees, and later reductions cannot restore the lost degree.
All surviving diagonal contributions agree with those of the uncoupled system.
The latter has \(N\) distinct tuples, each occurring once by (5).
Reflection pairs the odd moments to zero, and the geometric sums at frequencies two and four vanish since \(d_j>2\).
The identities \(4\cos^2\theta=2+2\cos(2\theta)\) and \(16\cos^4\theta=6+8\cos(2\theta)+2\cos(4\theta)\) give the even moments.
Even for \(r=3\) the two neighbor indices are distinct, so the product distribution gives \(6+6\cdot 2^2+6=36\) for the sum and \(6^2=36\) for the product.
The comparison transfers the complex fourth power average, and the triangle inequality bounds its modulus by the absolute fourth moment.
For \(t_s\le b\) the latter summand is at most \((2\cosh b)^4=25\), and elsewhere it is at most \(625\).
Hence \(36\le25+600p\), so (7) gives the lower bound \(11Nb/(600d_i)\).

### Uniformity and character comparison

For units the finite terms vanish, and every embedding of the smaller field occurs equally often in the common field.
The norm has absolute value one, so the positive and negative logarithmic parts have equal sums.
Consequently inversion preserves \(h,H\), integer powers scale both by the absolute exponent and torsion multipliers leave both unchanged.
The local maximum in the tuple height is bounded by the sum of the three positive parts, with complex places counted twice in the embedding sum.

Both Laurent equations define fixed closed subsets of the same three-dimensional torus.
Bilu's Theorem 5.1(b) permits reducible sets and removes every contained torsion translate, including torsion points.
The minimum in (12) stays positive even if one or both complements are empty.
For a violating vertex \(H_i>0\), (8) gives \(d_i h(z_i)<2\kappa\), and both neighbors together contribute less than \(4/d_*\).
Since \(2\kappa=\eta/4\) and \(4/d_*\le\eta/2\), the tuple height is below \(\eta\).
Thus a contained torsion translate passes through this point for either local equation, uniformly in the length, degrees and choices elsewhere.

In torus parameters a nonzero coordinate homomorphism satisfies \(f(st)=f(s)f(t)\).
Comparing mixed monomials in \(s,t\) leaves a single term, and its coefficient is one by evaluation at the identity.
Translation multiplies this character by a root of unity.
On that translate the character of \(A\) is nonconstant because \(H(A)=d_iH_i>0\).
The exponents \(a,-a\) are distinct in the free character lattice, so the coefficient of \(a\) on the left survives.
For the sum at least one of \(\pm b,\pm c\) must equal \(a\), even after collecting coincident terms.
The matching neighbor differs from \(A\) or its inverse by a root of unity and inherits both quantities scaled by \(d_i\).

For the product, independent \(b,c\) give four distinct signed sums with nonzero coefficients, impossible against two terms.
Some signed sum still equals \(a\), forcing rational rank exactly one and giving \(A\) as a torsion multiple of the corresponding signed product.
Taking logarithms at each embedding and then the maximum gives \(H(A)\le H_{i-1}+H_{i+1}\).
A neighbor with the larger maximum satisfies \(H_j\ge d_iH_i/2>0\), and either choice works in a tie.
This forces the selected character to be nonconstant even when the other character is constant.
Rational proportionality of its nonzero exponent to \(a\) yields \(z_j^p=\zeta A^q\) with \(pq\ne0\).
The two scaling identities therefore preserve \(h/H\) exactly for the selected neighbor.
In both cases \(d_i/2>1\) gives a strictly larger violating maximum in the same finite tuple, contradicting maximality.
Every root is covered by (6), and changing any choice of lift preserves these quantities.

### Individual factors and the boundary of the argument

A nontorsion lift is a unit with monic integral noncyclotomic minimal polynomial of degree \(e>1\), since the only rational algebraic units are \(\pm1\).
Dimitrov's Theorem 1 gives a conjugate of modulus at least \(2^{1/(4e)}\).
Its logarithm is bounded above by \(H(z)\), so \(m(p_z)=e h(z)\ge e\kappa H(z)\ge\kappa\log(2)/4\).
The degree cancels for a single copy of that minimal polynomial, independently of tuple multiplicity.
A positive-measure monic rational divisor has at least one such factor by additivity and the zero contribution of cyclotomic factors.
The linear factor over \(\mathbb C\) at the exterior root has measure strictly between zero and \(2/d_i\), verifying the field restriction.

In the last example the terms \(u/v,v/u\) cancel against \(T(-u/v)\), leaving \(T(uv)\).
Projection to \(u,v\) recovers the parameters of this translated subtorus, and the exponent \((1,1)\) is proportional to none of the other three.
This checks the stated limitation of the character argument for the enlarged equation.
The example makes no assertion of a compatible cycle.

### Source completeness and limits

I found the cited sources sufficient at the stated editions and scopes.
Den09 supplies the Haar integral, and the centered formula in Hay59 applies at radius one after removing the power at zero.
Adding the interior corrections to the logarithm of the remaining constant term cancels the interior root logarithms and retains \(\log|a|\).
Circle zeros have integrable logarithmic singularities and zero correction.
Smy08 supplies the degree normalization of the individual height.
I checked the displayed tuple height and exceptional set in the published Bil97 and the house bound in Dim19 v1 directly and accept these results at statement and applicability scope.
I did not audit the original proofs of those external theorems.
The other Claims cited below supply conventions, comparisons and a method whose required steps are verified locally.
The constants are absolute and the proof gives no numerical \(D_0\).
An unrestricted lower bound for integer polynomials lies outside this finding.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Construction](../../claims/Yin_C_G1021_v1.md#origin) | I checked the mathematical comparison and the uniform approach of the moduli to one. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G1021_v1.md#statement) | I checked the normalization, both vertex choices, all cycle lengths and the separate degree conditions for (2) through (4). |
| [Finding](#finding) | [Integral reduction](../../claims/Yin_C_G1021_v1.md#basis) | I checked reduction over the integers, joint triangularization, tuple counts and the reciprocal lift in (5) through (7). |
| [Finding](#finding) | [Moduli](../../claims/Yin_C_G1021_v1.md#moduli) | I checked the real solution, extension of embeddings and both numerical estimates in (8) and (9). |
| [Finding](#finding) | [Fourth moment](../../claims/Yin_C_G1021_v1.md#moment) | I checked the degree loss, the product average, (10) and the conversion to a proportion of lifts. |
| [Finding](#finding) | [Height threshold](../../claims/Yin_C_G1021_v1.md#height) | I checked (11) through (13) for units on both fixed sets, including empty complements. |
| [Finding](#finding) | [Characters](../../claims/Yin_C_G1021_v1.md#characters) | I checked both character comparisons, the scaling of the ratio and maximality in each finite solution. |
| [Finding](#finding) | [Factors](../../claims/Yin_C_G1021_v1.md#factors) | I checked the house bound at the actual degree, additivity for rational divisors and the complex linear factor. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G1021_v1.md#boundary) | I checked the local cancellation and the failure of exponent proportionality in the enlarged equation. |
| [Finding](#finding) | [C1019 v1](../../claims/Yin_C_G1019_v1.md#statement) | I checked the comparison with the full lift of a fixed point equation for two monic maps. |
| [Finding](#finding) | [C345 v952](../../claims/Yin_C_G0345_v952.md#statement) | I matched the recurrence, the reciprocal lift and its quadratic normalization. |
| [Finding](#finding) | [C852 v1](../../claims/Yin_C_G0852_v1.md#fixed-rational-function-height-gap) | I verified the independence hypothesis of this comparison and the need to allow dependent coordinates here. |
| [Finding](#finding) | [C853 v1](../../claims/Yin_C_G0853_v1.md#1-character-blocks-on-a-torsion-translate) | I checked the character restriction method and verified the present comparison allowing coincident characters. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked Haar probability and the natural logarithmic integral. |
| [Finding](#finding) | [Den09 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the derivation with multiplicity and leading coefficient from the centered formula. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the nonzero center hypothesis, signs and treatment of boundary zeros. |
| [Finding](#finding) | [Smy08 U001](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked the absolute logarithmic height of a unit and the field weights. |
| [Finding](#finding) | [Smy08 house comparison](../literature/Smy08/Yin_U001.md#smy08-house) | I checked the identification of Dim19 v1 as the source of the lower bound on the largest modulus. |
| [Finding](#finding) | [Bil97 U001](../literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | I checked the tuple height with its zero entry in the local maximum and its field normalization. |
| [Finding](#finding) | [Bil97 complement](../literature/Bil97/Yin_U001.md#torus-bogomolov-complement) | I checked the scope of Theorem 5.1(b) for arbitrary closed sets and all contained torsion translates. |
| [Finding](#finding) | [Den09 §1](../../literature/pdf/Den09.pdf#page=1) | I verified the defining integral in arXiv:0905.0604v1, pages 1–2. |
| [Finding](#finding) | [Hay59 §1.2](../../literature/pdf/Hay59--tifr17.pdf#page=7) | I checked the boundary argument in the TIFR electronic edition, Part I, pages 3–4. |
| [Finding](#finding) | [Hay59 (1.2)](../../literature/pdf/Hay59--tifr17.pdf#page=8) | I checked the centered Jensen formula on printed page 4. |
| [Finding](#finding) | [Smy08 (5)](../../literature/pdf/Smy08.pdf#page=2) | I verified the division by the minimal degree in arXiv:math/0701397v2, page 323. |
| [Finding](#finding) | [Bil97 (1)](../../literature/pdf/Bil97--published.pdf#page=1) | I checked the local degree weights in the published edition on page 465. |
| [Finding](#finding) | [Bil97 Theorem 5.1(b)](../../literature/pdf/Bil97--published.pdf#page=10) | I verified the positive infimum and the torsion convention in §5 on page 474. |
| [Finding](#finding) | [Dim19 Theorem 1](../../literature/pdf/Dim19.pdf#page=1) | I verified the hypotheses and the exponent for the house in arXiv:1912.12545v1 on page 1. |
