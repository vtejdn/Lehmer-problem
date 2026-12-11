---
author: Yin
---

# Review of compact integral shifts and orthogonal compression of Boyd trace measures

On 2026-12-11 at 01:08 UTC, a separate agent reviewed the three fixed sections of G0147 v88 for Yin.
The reviewer had previously reviewed the finite-period argument of v83 and had no role in developing v88.
The inputs for this review were the fixed proof and its cited passages, without development notes, author explanations or earlier findings on v88.

<a id="finding"></a>
## Endpoint shifts and orthogonal compression give the stated simultaneous multiples

The exterior root of the matching associate accounts for the reciprocal pair, so v78 gives a pole at its trace and simple circle preimages with cancellation at either endpoint.
For the primitive rational transform the leading term is \(J/y\), and formal division by the monic integral \(B\) gives integral moments even after removing the content.
The positive residues make the transform decrease from zero to minus infinity on the leftmost interval and from plus to minus infinity in each bounded gap.
Placing the extremal solutions to \(R_0=-1/a\) between the endpoints gives both stated weak inequalities, including when the two tests concern the same solution.
At \(-2\), comparison of \(1/(2+u)\) with \(1/(2+H)\) bounds \(aJ\).
At each shifted pole the residue is \(-1/(a^2R'_0)\), the leading term at infinity is unchanged, and the monic lift of the shifted denominator has all roots on the unit circle.
Consequently the lifted measure has finite period and the doubled cosine sequence has Fourier algebra norm exactly \(2J\), also when a shifted pole is \(2\) or \(-2\).
In the v83 presentation of the shifted transform \(P/D\), a common zero of \(P,D-aP\) is a zero of the torsion polynomial \(D\).

The pole evaluations identify the real trace space with a positive definite space of dimension \(\deg B\).
Subtracting \(\sum_i\langle x,u_i\rangle u_i\) from any lattice element \(x\) proves the integral orthogonal splitting, including surjectivity of the projection onto \(\Gamma\).
In coordinates starting with \(e/\sqrt J\), the cofactor of \(yI-X\) gives the characteristic polynomial \(BR_0/J=C_0/J\) on \(e^\perp\).
In the last gap the bound \(R(2)\le 1-n\) uses the original scaling and puts its zero at or below two, including equality.
Thus the Rayleigh quotient on the smaller complement is bounded by the same endpoints, and lattice preservation makes the characteristic polynomial of \(T\) monic integral.
Its reciprocal lift proves torsion of every eigenvalue trace by Kronecker's theorem.
For the mass-two assertion, an integral nonzero pairing with a unit vector has magnitude at most \(\sqrt2\), hence magnitude one, and subtracting the signed vector from \(e\) gives its orthogonal unit partner.

For the spectral projection \(E_v\) of \(T\), summing \(\lvert\langle E_v c_i,E_v c_j\rangle\rvert\) gives at most \(\|c_i\|\|c_j\|\le H^2\).
The moments are integral pairings \(\langle c_i,T^k c_j\rangle\).
The doubled cosine recurrence gives an integer sequence on a common finite cyclic group, with Fourier coefficients the signed weights at both lifts of each atom and both contributions counted at an endpoint.
The sum of their absolute values is at most \(2H^2\).
Sanders then bounds the number of signed congruence indicators, and summing each geometric series gives the integral numerator and constant-one binomial denominator of each entry after including \(1-z^2\).
The term \(z\) in the Cauchy kernel makes each cleared numerator vanish at zero.
Multiplying at most \(r^2\) denominators preserves the coefficient length bounds in \(K,r\) by submultiplicativity, and a zero complement gives the empty resolvent.

For the Schur complement \(S=yI_r-A-L\), the identities \(\det(yI-X)=\det(yI-T)\det S\) and \(R_0=b^{\mathsf T}S^{-1}b\) give the two claimed formulas after using \(M=zDS\).
Here \(\deg B=r+\operatorname{rank}\Gamma\) supplies the precise powers of \(z\).
Since \(M(0)=I_r\), the presented denominator \(Q\) has constant one.
The determinant length and the adjugate term count are bounded for fixed \(K,r\), independently of the sizes of the multipliers in \(b\).
At every nonzero point that is not a root of unity, the cleared determinant identity equates the order of \(Q\) to that of the lifted \(B\), because neither \(D\) nor the lift of the characteristic polynomial of \(T\) vanishes.
At any such zero \(C_0\) is nonzero in the trace variable, so the order equals the pole order of \(R_0\), including at nontorsion circle points.
This rules out any common factor of \(P,Q\) there.

For either presentation \(R=gP/Q\), with \(Q=D-aP\) in the shift case, the inverse seed numerator and denominator are \((n-z)Q+gP\) and \((1-nz)Q-zgP\).
Their combination, denominator plus \(z\) times numerator, equals \((1-z^2)Q\).
A common root away from the endpoints therefore requires \(Q=P=0\), and both presentations already restrict these zeros to torsion.
The constant-one denominator of the reduced seed ratio is \(h^*\), hence its clearing factor is integral with constant one and cyclotomic up to sign.
Reversal bounds the number of terms of the same cyclotomic multiple of \(h\), and the combination bounds the coefficient length of that multiple of \(D_h\).
At \(K=2\) this bounds the support of the output multiple, whose Mahler measure equals the positive exterior root.
The fixed-support theorem gives the gap on this range, with outputs above two covered directly.
The orthogonal criterion gives a uniform gap for each fixed upper bound on \(r\).

For the even example the Gram matrix in \(1,y\) has successive entries \(2,3,8\) from the recurrence modulo \(y^2-2y-1\), so every lattice norm is even.
Direct substitution gives the two positive test quantities \(3,5/7\), and \(z^2[(z+z^{-1})^2-2]=z^4+1\).
For \(y^2-3y+1\) the corresponding entries are \(2,5,13\), giving \(\|y-2\|^2=1\) and \(\langle y-2,1\rangle=1\).
In both v85 realizations the monotone exterior equation has one root beyond the exterior trace pole, no root between one and that pole and none left of minus one by the endpoint signs.
The imaginary-part test excludes nonreal exterior roots, and the only possible circle roots are the two endpoints, where the signs are strict.
The quadratic trace has a conjugate in \((-2,2)\), so its discriminant for the circle lift is negative at that real embedding, proving the degree-four Salem factor for each quintic seed.
The deductions hold under the stated shift or orthonormal-span condition.
The two external theorems were checked at the level of their accepted statements and applicability.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Compact integral shifts](../../claims/Yin_C_G0147_v88.md#shift) | Both endpoint inequalities, one-pole case, equality, integral moments, bounded mass, torsion presentation, simultaneous multiple and output gap. |
| [Finding](#finding) | [Orthogonal summand](../../claims/Yin_C_G0147_v88.md#lattice) | Integral projection, compression spectrum, signed matrix entries, common denominator, determinant orders, cancellation, fixed-rank bounds and mass two. |
| [Finding](#finding) | [Examples at mass two](../../claims/Yin_C_G0147_v88.md#examples) | Both Gram matrices, the compact shift, the reciprocal lift, even norms and the exhibited unit pair. |
| [Finding](#finding) | [Positive trace transform](../../claims/Yin_C_G0147_v78.md#positive) | Trace normalization, monotonicity, positive residues and endpoint cancellation in the presence of an exterior root. |
| [Finding](#finding) | [Compact finite-period presentation](../../claims/Yin_C_G0147_v83.md#period) | Doubled Fourier weights, binomial denominators and uniform coefficient lengths for a positive torsion measure including endpoints. |
| [Finding](#finding) | [Reconstruction of the seed and associate](../../claims/Yin_C_G0147_v83.md#clearing) | Reduced denominator, reversal, extra endpoint cancellations and the same cyclotomic multiplier for both polynomials. |
| [Finding](#finding) | [Bounded-support Mahler gap](../literature/DS17/Yin_U001.md#ds17-u001) | Accepted univariate gap applied to the bounded-support nonzero integral multiple at output measure at most two. |
| [Finding](#finding) | [Inverse endpoint inequality](../../claims/Yin_C_G0147_v82.md#multiples) | Positive exterior branch count for the unscaled transform, independent of the mass-one assumption elsewhere in that section. |
| [Finding](#finding) | [Finite-group Fourier algebra theorem](../literature/San20/Yin_U001.md#finite-abelian-fourier-algebra-norm) | Normalized Fourier coefficients, signed coset decomposition and uniformity in the period for every integral matrix-entry sequence. |
| [Finding](#finding) | [Signed torsion compression](../../claims/Yin_C_G0345_v38.md#sparse) | Signed weights, endpoint doubling and the geometric generating functions that clear each matrix resolvent entry. |
| [Finding](#finding) | [Compressed determinant](../../claims/Yin_C_G0147_v71.md#determinant) | Determinant clearing and coefficient length bounds, with the block identity and the multiplicities in the present decomposition checked directly. |
| [Finding](#finding) | [Irreducible trace examples](../../claims/Yin_C_G0147_v85.md#irreducible) | Two quintic Pisot realizations, endpoint signs, degree-four Salem outputs, parity obstruction and weighted unit norm. |
