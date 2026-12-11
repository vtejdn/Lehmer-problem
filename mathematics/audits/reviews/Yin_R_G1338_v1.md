---
author: Yin
---

# Review of exterior components and polynomial weighting of a Boyd trace measure

<a id="finding"></a>
## The two exterior criteria, simultaneous multiplication and the three actual seeds

On 11 December 2026 at 00:59 UTC an independent agent for Yin reviewed the six sections of the candidate for G0147 v85 and checked the interfaces to the cited results.
The reviewer worked from the fixed candidate and its mathematical dependencies and had received neither its development discussion nor prior review findings about it.
The finite-group coset theorem and the fixed-support Mahler gap were used at their accepted statement and applicability scopes.

### Restricting the pole set

The positive measure has nonzero mass for a nonlinear seed, since zero mass would give \(R=0\) and the inversion formula would express the reduced \(S\) as a rational function of degree at most one.
When the matching output has an exterior root, the winding count makes it simple and positive and makes every circle root simple, so neither endpoint contributes a trace pole.
The exterior trace is \(p=\tau+\tau^{-1}\le K+K^{-1}\) because \(1<\tau=M(D_h)\le K\).
A Galois-stable restriction gives a rational Cauchy transform by equivariance of its residues.
Every omitted pole is below two, giving \(R_e(2)\le R(2)\le1-n\).
The integral normalized moments and monic integral denominator give a monic integral numerator by multiplication at infinity.
Between consecutive poles its transform decreases from positive to negative infinity, with one simple zero per gap.
In the last gap its value at two is nonpositive, so its last zero is at most two.
The one-pole case has constant numerator and requires no gap argument.
Thus the zero traces and all their conjugates belong to \([-2,2]\), and the roots of the corresponding reciprocal lift are torsion.

After removing the first Jacobi coefficient, the residues are positive and the mass is the variance, at most \((K+K^{-1})^2\).
The inverse power series after removal has integral moments because its probability input has constant leading moment one.
The finite cyclic compression applies also to torsion endpoints, and zero variance gives the zero remainder.
Its bounds use only the mass bound and its inversion uses only this bound and the bound for the first moment.
In the resulting presentation \(A_e/Q_e\), the roots of \(A_e\) other than zero are torsion and \(Q_e(0)=1\).
The reduced denominator in the disk coordinate is \(B_e^\sharp\), since common nonzero roots of the two lifts would give common roots in the trace variable and \(B_e^\sharp(0)=1\).
Thus \(Q_e/B_e^\sharp\) is an integral polynomial with constant one, all its roots are torsion, and it equals a monic cyclotomic product up to sign.
The two inverse images of each pole in the selected block are roots of \(D_h\), simple in the exterior case, so \(B_e^\sharp\mid D_h\).
The quotient is a squarefree cyclotomic product and divides \(z^N-1\) for a common order of its roots.
Multiplying \(Q_e\) by this binomial absorbs the whole omitted quotient at a length cost of at most two.
In the entirely cyclotomic case the multiplicity bound three gives the asserted length eight directly.
A fixed length bounds the term count, so at \(K=2\) the fixed-support theorem gives a uniform positive-excess gap.

### Component masses and the same multiplier for the seed

Distinct irreducible denominator factors have nonzero integral resultants.
Across components these are units, so the resultant between \(B_s\) and its complement is a unit.
The integral Bézout projector has value exactly one on the selected roots and zero on the others.
Integrating its product with any monomial against the measure of \(C/(gB)\) gives an integer because that measure has integral moments by monic division.
Thus each primitive component has positive integral mass and their sum is \(j/g\).
An exterior component of mass one meets the normalized restriction criterion, including when the number of components equals the total primitive mass.
At mass two, content greater than one forces total primitive mass one, and for content one any disconnected graph consists of two unit-mass components.
The gap is uniform in both alternatives.

The complement of the exterior component is Galois stable with only compact poles, so all of their lifts are torsion by Kronecker's theorem.
Its integral moments and mass at most \(T\) permit direct compression of the remainder without dividing by its mass.
The lifted cosine sequence has integral values and Fourier algebra norm twice that mass on its finite period.
Hence the coefficient bounds for \(A_c,D_c\) are independent of the period.
The zero remainder and the completely compact case give the stated separate choices of rational presentation.
In the combined exterior presentation, \(g,J_e\) scale coefficient sizes but do not enlarge the support of either summand of \(A_R\).
If \(D_c\ne0\) at a common zero of \(A_R,B_R\), then \(Q_e=0\) and \(gJ_e A_eD_c=0\), forcing a torsion zero of \(A_e\) because \(Q_e(0)=1\).
Zeros of \(D_c\) are torsion as well.
The identity \(B_h+zA_h=(1-z^2)B_R\) restricts every remaining cancellation to the two trace endpoints in the disk coordinate.
The reduced denominator \(h^*\) and the presented denominator both have constant one, so the quotient is an integral polynomial with torsion zeros and is cyclotomic up to sign.
Reversing \(B_h\) bounds the number of terms of the seed multiple, and the displayed identity bounds the coefficient length of the output multiple with the same monic cyclotomic factor.

### Weighting the whole measure

For an integral polynomial \(P\), the strictly proper part of \(P^2R\) has precisely the residues \(P(u)^2\rho(\{u\})\).
The surviving poles are Galois stable and have positive residues, their moments are integral, and the condition at \(p\) retains the exterior irreducible factor.
Squared norm one supplies probability normalization.
The inequality \(R_P(2)\le0\) now puts every numerator zero in the compact interval by the same interlacing argument, and the support still gives the same bound on its variance.
Consequently compression and absorption give a coefficient length bound independent of the degree or coefficients of \(P\).
The sufficient pointwise criterion has the required directions because \(2-p<0\) whereas the compact denominators are positive.
For each cosine power sum and each second-kind Chebyshev polynomial the compact bound is attained at two and the value at \(p\) is positive and at least that bound.
The exterior atom gives a positive integral squared norm in each case.
The criterion excludes the value one on a common tail for all indices simultaneously, since the positive Mahler gap is independent of the witness.

### Three exact realizations

For the cubic denominator, direct polynomial arithmetic gives cross-resultant \(-1\), two positive mass-one restrictions, and \(R(2)=R(-2)=-5/3\).
The residue signs of the quadratic fraction follow from its single zero lying strictly between its poles.
I recovered the displayed degree-seven seed from \((z-2)z^3B-z^3C\) in the trace coordinate and obtained exactly the stated cyclotomic factors and quartic in \(zh-h^*\).
Content one and mass two violate full normalized integrality.

For the two irreducible trace denominators, the reconstructed seeds in their stated order are
\[
 z^5-5z^4+7z^3-8z^2+5z-2,
 \qquad z^5-4z^4+3z^3-3z^2+3z-2.
\]
Exact expansion in all three cases gave \(h^*-zh=(1-z^2)B^\sharp\) and recovered the prescribed \(R\) upon substitution in the trace formula.
The quintic examples have \(R(2)=-3\) and \(R(-2)=-5/11,-5/7\), respectively.
For each of the three seeds, the imaginary-part argument excludes nonreal exterior roots, and for real \(|v|>1\) the derivative of \(v-2-R(v+1/v)\) is strictly positive between poles.
Its sign at \(-1\) excludes a negative exterior root and its sign at one excludes a root before the positive pole.
The branch beyond that pole crosses zero exactly once, with positive derivative.
At a zero of \(B\) the term involving \(C\) is nonzero by coprimality, and at every other nonreal circle point the left side of \(z-2=R(z+1/z)\) is nonreal while the right side is real.
Any monic integer factor omitting the sole exterior root would have nonzero integer constant of modulus less than one, establishing irreducibility of each seed.
Each quadratic trace factor is irreducible with one trace above two and one strictly between the endpoints.
The negative value of \(y^2-4\) at the compact real embedding excludes a square in its trace field, proving degree four and the Salem root configuration.

For the first quadratic denominator the reduction of \((y-2)^2(2y-1)\) is \(y-1\).
This gives mass one, endpoint value \(-1\), and a surviving exterior pole.
For the other denominator the mod-two series \(1/(y^2+1)\) has no coefficient at an odd inverse power, hence every even-index moment vanishes modulo two.
In characteristic two a polynomial square contains only even powers, proving the claimed exclusion for every integral polynomial.
This parity calculation concerns the norm-one weighting criterion on that single input.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Exterior pole block](../../claims/Yin_C_G0147_v85.md#exterior) | Galois restriction, endpoint sign, normalization, stripping and compression, root lifts, cyclotomic absorption and the positive gap. |
| [Finding](#finding) | [Resultant components](../../claims/Yin_C_G0147_v85.md#components) | Integral projectors, primitive mass count, unit exterior mass and the mass-two dichotomy. |
| [Finding](#finding) | [Simultaneous multiple](../../claims/Yin_C_G0147_v85.md#seed) | Bounded compact primitive mass, rational recombination, seed support, torsion cancellations and output length with the same multiplier. |
| [Finding](#finding) | [Norm-one polynomial criterion](../../claims/Yin_C_G0147_v85.md#weight) | Weighted residues, endpoint comparison, uniform compression and both Chebyshev families for every index. |
| [Finding](#finding) | [Reducible cubic denominator](../../claims/Yin_C_G0147_v85.md#example) | Resultant, unit masses, endpoints, septic Pisot minimum, recovered trace transform, factorization and quartic Salem output. |
| [Finding](#finding) | [Irreducible denominators](../../claims/Yin_C_G0147_v85.md#irreducible) | Weighted remainder and parity obstruction, both quintic seed realizations, Pisot root counts and Salem output degrees. |
| [Finding](#finding) | [Positive trace law](../../claims/Yin_C_G0147_v78.md#positive) | Residues and masses for both signs, real exterior pole, compact endpoints and circle multiplicities. |
| [Finding](#finding) | [Pisot inverse equation](../../claims/Yin_C_G0147_v82.md#multiples) | The sign at two, the branch count and the monotonicity test at exterior poles. |
| [Finding](#finding) | [Integral trace denominator](../../claims/Yin_C_G0147_v83.md#interval) | Integral moments, content equivalence, variance bound and stripped positive measure. |
| [Finding](#finding) | [Finite cyclic compression](../../claims/Yin_C_G0147_v83.md#period) | Signed cosets, integral periodic cosine sequences and uniform bounds for a rational presentation, including zero mass and endpoints. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0147_v83.md#clearing) | Two inversions, constant-one denominators, torsion common factors and cancellation of the norm from the output. |
| [Finding](#finding) | [Integral normalized gap](../../claims/Yin_C_G0147_v83.md#gap) | The full normalized mass-one case used in the mass-two alternatives. |
| [Finding](#finding) | [Sanders's finite-group theorem](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Accepted finite-group statement with the normalized Fourier algebra norm and degree-independent coset count. |
| [Finding](#finding) | [Fixed-support theorem](../literature/DS17/Yin_U001.md#ds17-u001) | Accepted one-variable logarithmic Mahler gap for nonzero integer polynomials of bounded term count. |
