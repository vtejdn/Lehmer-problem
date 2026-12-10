---
author: Yin
---

# Review of the smallest comparison degree at a prescribed prime

On 2026-12-10T15:44 UTC a reviewer outside the development of G0916 physical version 12 independently examined its five fixed sections and the signed-deficit convention from the preceding version.
The reviewer had also seen a separate prepared quartic-only argument for the case of a local root, using a different construction.
No exploration notes, proposed proof dialogue, author explanations or previous review conclusions for the present five-section result were consulted.

<a id="finding"></a>
## The minimal degree is twice one plus the smallest local factor degree

The local necessity, construction at every sufficiently large precision, irreducibility, cutoff and sharp examples hold with their stated quantifiers.
The lower bound requires the diverging cyclotomic cutoff, which excludes a unit ideal even when the seed itself can be recovered.

Exact scalar denominator is equivalent to \(\bar a\ne0\), since the centered pullback preserves the first nonzero coefficient on reduction modulo \(p\) by its triangular leading degrees.
If \(\bar a\) is constant, the nonconstant part is nilpotent modulo \(p^e\) and the constant is invertible, so the ideal contains the zero-deficit numerator \(1\).
Otherwise \(1\le b=\deg\bar a<n\) because the original leading coefficient equals \(p^e\).
To lift the monic associate over \(\mathbb Z/p^e\mathbb Z\), the discrepancy at step \(i\) is corrected modulo \(p^{i+1}\) by the two linear terms \(\bar B_1 Q+\bar H_1 v^{-1}R\), with \(\bar H_1=v\).
The product of corrections is a multiple of \(p^{2i}\), negligible at that step.
The degree of the remainder is below \(b\), so the lifted divisor stays monic of degree \(b\), and the other factor stays a unit.
Taking a subsequence with \(b\) fixed is legitimate for any attempt at bounded comparison degree.
The coefficient vectors of monic lifts form a compact \(p\)-adic family, and monic division uses only integer polynomial operations.
Since all remainders for \(S\) vanish at the growing precisions, the limiting polynomial divides \(S\) in \(\mathbb Z_p[T]\).
Every such positive-degree divisor has degree at least \(h\), proving \(n\ge h+1\) without any separability condition modulo \(p\).

A monic irreducible factor \(D\) of the minimum local degree has integral coefficients by integrality of its roots.
The integer relations among these coefficients form a saturated sublattice \(J\).
The real rational subspace \(W=J^\perp\) consequently maps to a closed subtorus with integer annihilator \(J\).
For a fixed character outside \(J\), its nonzero \(p\)-adic scalar product with the coefficient vector has a fixed finite valuation.
At \(e\) above this valuation plus one, both the complete character sum and the sum restricted to multiples of \(p\) vanish by finite geometric summation.
Their difference gives zero on the units, including at \(p=2\).
The characters in \(J\) all have value one.
This proves weak convergence to the asserted Haar measure by approximation by trigonometric polynomials, and every open set meeting its support with relative interior is visited at every sufficiently large exponent.

The shifted Chebyshev polynomial has the claimed simple interior roots by the sine formula, and its value before multiplying by \(T-4\) at four is \(h+1>0\).
Thus a sufficiently small perturbation negative at four keeps the interior roots and moves the last zero to its right.
The polynomial evaluations at four and at each of the finitely many torsion traces under consideration are nonzero functionals on \(W\).
Indeed a rational basis for \(W\) spans its \(p\)-adic extension containing the coefficient vector of \(D\).
If evaluation vanished on that basis, the minimal rational polynomial of the specified trace would divide \(D\) over \(\mathbb Q_p\), hence would share a root with \(S\); since both rational polynomials have zero resultant, the seed would have a torsion preimage.
The same conclusion at four follows immediately from \(D(4)\ne0\).
Avoiding finitely many proper affine hyperplanes is possible in any small relatively open part of the negative half-space.
The degree cutoff for torsion is sufficient because any torsion zero of the rational comparison has minimal degree at most \(2n\).
Lifting a torus point near the chosen perturbation to its ordinary Euclidean neighborhood amounts to adjusting each residue representative by a multiple of \(q\).
The leading residue \(c_h\) is a unit, so the resulting \(P\) has exact denominator.
For each prescribed \(\eta\) a fixed neighborhood with strictly positive measure below \(\eta\) can be chosen first, and only then is the lower threshold on \(e\) imposed.

The primitive centered numerator \(A\) has endpoint coefficients \(q\) and reduction with a simple zero at zero, because a term of trace degree \(n-1\) contributes the lowest nonzero exponent one.
Primitivity follows since its content divides \(q\) and its reduction is nonzero.
The rational root test allows only signed powers of \(p\), excluding both the exterior root in \((1,2)\) and its reciprocal.
A primitive rational factor containing just one of this pair would have absolute endpoint ratio equal to that positive root or its reciprocal, since all other factors in the root product have modulus one.
Thus one factor carries both, and every factor has equal absolute endpoint coefficients.
At fixed degree, the monic integral polynomials of positive measure below \(\log2\) have bounded coefficient length by the elementary symmetric bounds; their positive measures have a strictly positive lower bound whenever this finite set is nonempty.
Choosing the exterior logarithm smaller excludes a monic factor carrying the pair.
Every possible other monic factor would be cyclotomic, already excluded by the torsion avoidance.
The equal absolute endpoints of every primitive factor are therefore both divisible by \(p\), since their absolute products are \(p^e\).
Each nonzero factor reduction would then contribute at least one zero at zero; the simple zero forces a single factor.
A collision of powers transports by Galois transitivity to a fiber containing the unique exterior root, where comparison of moduli forbids any second member.

Modulo \(q\), \(a=uD\); the complementary integral \(p\)-adic monic factor gives a nonzero representative for \(V\) of degree \(g-h\).
The exact difference \(S-aV\) is coefficientwise divisible by \(q\) and has degree at most \(g+1\).
For any zero-deficit numerator \(C\), the monic-up-to-sign cyclotomic pullback places all its trace roots in \([0,4]\).
Its resultant with \(S\) is a nonzero integer since the seed has no torsion root.
At each of the \(h\) roots of \(D\), evaluation of \(C=qU+aV\) lies in \(p^e\) times the valuation ring, also in a ramified splitting field with \(v_p(p)=1\).
All remaining evaluations are integral, giving the exponent \(he\).
On the complex side choose one representative of each reciprocal pair of \(L\) with modulus at least one.
Their product of moduli is \(e^{m(L)}\); each trace difference factors as \((\alpha-\zeta)(\alpha-\zeta^{-1})/\alpha\) and is at most \(4|\alpha|\).
The resultant bound yields (1), so the fixed recovered degree is a vanishing fraction of any finite cutoff as \(e\) grows, with an infinite cutoff allowed in the statement.

Finally a degree-\(g\) irreducible reduction exists over each \(\mathbb F_p\).
A positive constant lift and subtraction of a large multiple of \(pT\) preserve monicity for \(g\ge2\) and give the three stated real signs.
Irreducibility of the reduction forces irreducibility over both \(\mathbb Q\) and \(\mathbb Q_p\), so \(h=g\).
At the real trace conjugate in \((0,1)\), the discriminant \(T(T-4)\) is negative and hence is not a square in the trace field.
The quadratic lift thus has full degree \(2g\), is reciprocal and integral, and the trace conjugate above four excludes torsion.
This verifies sharpness for each prime and each \(g\ge2\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Least degree](../../claims/Yin_C_G0916_v12.md#minimum) | Exact denominator, arbitrary attaining precision, optimum degree, power fibers and degree-cutoff claims. |
| [Finding](#finding) | [Local necessity](../../claims/Yin_C_G0916_v12.md#necessity) | Constant reduction, monic lifting, compactness and degree of a limiting local divisor. |
| [Finding](#finding) | [Real perturbation](../../claims/Yin_C_G0916_v12.md#torus) | Torus character sums, rational subspace, torsion avoidance and the prescribed open root pattern. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0916_v12.md#irreducible) | Primitive reductions, simple root at zero, pair allocation, monic exclusion and singleton fibers. |
| [Finding](#finding) | [Cyclotomic cutoff](../../claims/Yin_C_G0916_v12.md#cutoff) | Integral recovery, ramified local valuations, archimedean resultant and sharp seeds at each prime. |
| [Finding](#finding) | [Fixed-prime deficit](../../claims/Yin_C_G0916_v11.md#fixed-prime) | Signed affine deficit as the logarithmic measure of its exact cleared integral numerator. |
