---
author: Yin
---

# Review of signed-cycle costs below every prescribed sublinear padding budget

At 2026-12-10T22:54 UTC I reviewed the whole four-section G0147 version 64 candidate.
I received the fixed proof and its assigned scope without a development summary, an author explanation or a prior verdict.
I did not participate in its proof, prime selection or sine-sum bound.
I had previously reviewed the version 63 fixed-prime padding result and developed the general fixed-seed torsion-order bound; here I checked the changed quantifiers and the use of those inputs when the prime itself varies.

<a id="finding"></a>
## The logarithmic lower bound is uniform in the prime, the multiplier and the sign

Putting \(Y=1\) in \(J_K\) gives \(K(x+x^{-1}-2)=2\), impossible for a point on the circle.
When \(Y\) is fixed at another root of unity the polynomial in \(X\) cannot vanish identically: its constant term must first vanish, leaving \(-2X\).
When the \(Y\) coordinate moves on a one-parameter torsion translate one can instead choose a torsion parameter carrying \(Y\) to one.
I expanded \((Y-1)J_K\) and obtained exactly six terms with nonzero rational coefficients.
The minimal-relation order bound applies to each vanishing block even if evaluated monomials coincide and gives the factor \(2\cdot3\cdot5=30\).
If their exponent differences had collective rank at most one, a nonzero integral orthogonal vector would preserve vanishing of every block on the same torus curve.
Its \(Y-1\) factor cannot vanish identically through the given point, contradicting the preceding exclusion.
Two independent differences give determinant at most \(4(K+1)\) in absolute value and annihilate both torsion coordinates after multiplying by thirty, proving the order bound.

For each fixed \(K\), any prime divisor of the positive value \(\Phi_{L_K}(u)>1\) in the construction avoids the cutoff primes and \(L_K\).
Reduction of the separable polynomial \(X^{L_K}-1\) at that prime gives exact multiplicative order \(L_K\).
Since \(s(Kp+2)/(Kp+2)\) tends to zero with \(p\) at that fixed \(K\), the required strict budget inequality and \(p>K\) can be imposed at once.
The torsion bound then forces \(x^p=x\) at every possible torsion root of the specialized polynomial.
The diagonal substitution gives \(X^K(X^2-X-1)+(1-X-X^2)\); every candidate torsion order divides \(K\) by the degree-two seed's order bound and the choice of \(K\), so the value \(-2x\) excludes it.
Multiplying the actual explicit \(Q\) by \(\Phi_p\) recovers the multinacci completion.
For \(0<t<1\) Rouché counts all but one root of \(X^n f+t f^*\) inside the disk; at \(t=1\) there can therefore be at most one strictly exterior root, including multiplicity.
The signs at \(\theta_D\) and two force exactly one such root and keep it strictly below two.
Every nonconstant monic irreducible factor of the torsion-free unit quotient must have a strictly expanding root, so the quotient is simple and irreducible.
Its unique largest conjugate gives multiplicity one at its powered maximal conjugate and hence full degree of every power.
This direct argument avoids applying a convergence threshold depending on the varying multinacci degree.

For \(b<p-2\), reduction of the numerator times \(V\) in an interior coefficient block gives \((X-1)^2V\) modulo \(X^p-1\); its residue vector has nonzero integral entries somewhere and total sum zero.
The numerator degree bound includes every residue contribution from the shifted copies in these blocks, and the separate low term is absent.
Reduction on either signed grid affects only the top coefficient at \(N\), outside all blocks used in the test.
With \(N=Kp+h\) and \(0<h<p\), adding \(N\) to \(i-jp\) shifts the residue by \(h\), multiplies the coefficient by the cycle sign, and leaves its block index between 2 and \(K-1\), including a possible carry when \(i+h\ge p\).
The positive sign would make a fully matching vector constant, and the negative sign would force it to vanish by iterating on the odd prime cycle.
One fixed index thus has integral discrepancy of absolute value at least one for every summation index \(3\le j\le K-3\).
Signed-grid Fourier inversion tests this same discrepancy against a sine sum with weights \(1/j\).
The sum is uniformly bounded, using the short range \(j\|\arg(w^p)/(2\pi)\|\ll1\) and ordinary summation by parts on the remaining range.
The other side gives a harmonic sum of order \(\log K\), yielding an absolute lower bound for every nonzero integral multiplier of the specified degree.

For the upper bound the chosen \(V\) has modulus at most two, and \(w\mapsto w^p\) is a bijection on both signed grids because \(p\) is odd and \(p\nmid N\).
The numerator bound \(2+4|T_K|\) then gives \(O(1+\log K)\) by summing the geometric kernel: the innermost arc has \(O(1+N/K)\) points and each outer doubled shell contributes \(O(1)\) to the mean.
At \(b=p-2\) the previous positive-grid calculation applies with \(p\mid n\) and gives total contribution \(O(pK/N)=O(1)\) from its primitive \(p\)-points.
At \(b=p\) the six-term parent has the entire \(Q\) as its noncyclotomic part and gives the bounded dyadic rate through the stated all-order estimate and fixed-input limit.
The sublinear conclusion follows by choosing \(K\) first and \(p\) afterwards; neither comparison constant in the logarithmic estimate depends on these choices.
I found no mathematical gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Sublinear budgets](../../claims/Yin_C_G0147_v64.md#statement) | Both signs, every padding degree in the window, minimum over cyclotomic multipliers, absolute comparison and bounded alternative costs. |
| [Finding](#finding) | [Torsion order](../../claims/Yin_C_G0147_v64.md#torsion) | Exact expansion, exclusion of translated one-parameter tori, minimal rational blocks, exponent rank and order bound. |
| [Finding](#finding) | [Prime and Salem selection](../../claims/Yin_C_G0147_v64.md#salem) | Order of prime selection, torsion-free diagonal reduction, explicit parent, moving-seed root count, irreducibility and all power degrees. |
| [Finding](#finding) | [Boundary discrepancy](../../claims/Yin_C_G0147_v64.md#blocks) | Interior residue blocks, wrap and sign, common index, bounded sine sum, matching upper mean and the two explicit endpoint multipliers. |
| [Finding](#finding) | [Minimal vanishing relations](../../claims/Yin_C_G0262_v2.md#minimal-vanishing-order) | Rational coefficients, repeated monomial values and the factor thirty for at most six terms. |
| [Finding](#finding) | [Fixed-seed order bound](../../claims/Yin_C_G0147_v26.md#seed) | Order at most 128 for the golden polynomial, before any seed-dependent simplicity threshold, and the Kronecker factor argument. |
| [Finding](#finding) | [Multinacci roots](../../claims/Yin_C_G0021_v1.md#multinacci-local-roots-irreducibility-and-measure) | Pisot root location and convergence to two. |
| [Finding](#finding) | [Metric infimum](../../claims/Yin_C_G0147_v63.md#metric) | Equality between the signed-grid average and the companion norm optimized over invariant metrics. |
| [Finding](#finding) | [Positive signed cycle](../../claims/Yin_C_G0147_v63.md#cycles) | Exact exceptional values and bounded average at \(b=p-2\). |
| [Finding](#finding) | [Coefficient blocks](../../claims/Yin_C_G0147_v63.md#coefficients) | Interior block identity and the six-term complete parent at \(b=p\). |
| [Finding](#finding) | [Sparse all-order estimate](../../claims/Yin_C_G0147_v57.md#all-orders) | Bounded positive sampling means for the two full powers of the complete quotient. |
| [Finding](#finding) | [Dyadic limit](../../claims/Yin_C_G0147_v58.md#limit) | Limit at each fixed reciprocal input, giving the uniform bound from its sparse parent. |
