---
author: Yin
---

# Review of the real precision and local multiplicity of a powered quartic test

On 2026-12-10T15:47 UTC a reviewer outside the development of G0922 physical version 8 independently inspected its four prepared sections and the fixed mathematical interfaces below.
At 2026-12-10T15:50 UTC the registered mathematical text was checked against the reviewed candidate and agreed throughout.
The reviewer previously inspected the Hasse-derivative criterion and the fixed-prime quartic construction.
The new proof was examined without development notes, author explanations or previous review conclusions.

<a id="finding"></a>
## The simultaneous local and real inequalities force the copy count and it is sharp at optimal precision

For the reduced observation \(a^s/q^s\), joint content is one by reduction modulo \(p\), and the imported affine minimum is \(-s\log q\).
The unit derivative gives a unique root \(\gamma_e\) in \(\mathbb Z_p\) reducing to the single possible residue class.
In the ring modulo \(q^s\) the second factor of \(a=(T-\gamma_e)(u+2q\gamma_e+q(T-\gamma_e))\) is a polynomial unit.
Dividing by the monic power \((T-\gamma_e)^s\) therefore gives exactly the first \(s\) Hasse coefficient tests, including at \(p=2\) and when \(p\le s\).
A monic polynomial in this ideal has a representation with nonzero \(V\), since it cannot vanish identically on reduction modulo \(p\).

The bound on the full numerator degree bounds all dilation exponents, all cyclotomic conductors and their multiplicities.
An infinite subsequence consequently fixes the centered product up to one common sign, and compactness gives a further subsequence with \(\gamma_e\to\sigma\).
The limiting Hasse congruences give multiplicity at least \(s\) at \(\sigma\).
If this were a torsion trace, substitution of a signed power into any of the seed factors would give a torsion point and a nonzero value.
Their collective valuation would remain bounded, so the zeroth congruence forces \(v_pK(\gamma_e)\ge se-O(1)\).
Every Hasse jet of \(K^{2s}\) through order \(s-1\) retains at least \(s+1\) copies of \(K(\gamma_e)\).
It follows that a fixed monic zero-measure trace would satisfy the entire ideal condition along the subsequence, contrary to the escaping threshold.
At the resulting nontorsion point the signed dilated trace factors have simple zeros, since the underlying \(S\) is separable and both numerator and denominator in the Dickson derivative are nonzero there.
The trace of a vanishing factor supplies a root of \(S\) in \(\mathbb Z_p\), and \(\sigma\) is irrational because rational input in that trace polynomial would give a rational root of \(S\).
Thus its multiplicity \(t\) in the whole numerator satisfies \(s\le t\le j\).

The Hasse derivative of order \(s-1\) has precisely \(t-s+1\) copies of the algebraic root \(\sigma\), since the binomial coefficient in its leading term is nonzero in characteristic zero.
The other local factor has eventually constant valuation at \(\gamma_e\).
The monic integral trace numerator makes \(\sigma\) an algebraic integer.
If its degree is two the equality \(a(\sigma)=0\) would force \(a=q\min_\sigma\) and \(p\mid u\), and higher degree excludes equality as well.
The remaining factor of \(a\) is a \(p\)-adic unit at \(\sigma\), hence \(v_p a(\sigma)=v_p(\sigma-\gamma_e)\ge se/(t-s+1)-O(1)\).

The real root displacement is \(O(q^{-2\beta})\), also bounded for \(\beta=0\).
The sum and product of the trace roots bound both \(|u|\) and \(|v|\) by \(O(q)\).
The nonzero integral endpoint has size \(O(q^{1-2\beta})\), giving archimedean product \(O(q^{3-2\beta})\).
At \(p\) the product contributes \(O(q^{-1-s/(t-s+1)})\), including the factor \(q^{-1}\) for the first coordinate.
The rational vector is primitive and hence has norm one at all finite places and height \(\log q+O(1)\).
For each of the places above \(p\) in a fixed normal closure, a fixed conjugate coefficient may be used that realizes \(\sigma\) under the chosen local embedding, while the archimedean forms are rational.
The normalized degree weights sum to one above each rational place, so no degree of the number field multiplies either exponent.
Both triples of forms are independent.
A negative combined exponent gives a fixed positive proportional excess over three times the height, as required by the number-field Subspace Theorem.
Each exceptional proper hyperplane cuts out a proper rational subspace on rational points by coefficient expansion in a rational basis.
On an infinite subsequence in such a subspace, the \(p\)-adic limits \(q\to0\), \(u\to u_*\ne0\), \(v\to-\sigma u_*\) force \(B=C=0\) in any rational relation \(Aq+Bu+Cv=0\), and then \(A=0\).
This contradiction proves \(s/(t-s+1)\le2-2\beta\), and \(t\le j\) yields the stated inequality with \(j\), including both endpoints of the range.
The Subspace Theorem supplies no effective last exceptional depth.

For a local seed the fixed-prime quartic at every sufficiently large depth has the required root pattern and real scale.
In the expansion of \((aW+qE)^{2s-1}\), each term contains at least \(s\) factors in one of the two groups.
Division by the corresponding \(a^s\) or \(q^s\) gives integral multipliers whose degrees obey the uniform bound, and monicity modulo \(p\) guarantees \(V\ne0\).
Evaluation at the chosen root gives \(p\)-adic valuation at least \(se\) for each zero-measure numerator because \(a(\sigma_0)\in q\mathbb Z_p\).
The squared trace resultant therefore forces a degree of at least \(s\log q/(2g\log2+m(L))\).
The test of deficit \((2s-1)m(L)\) has fixed trace degree and satisfies the diverging zero-degree condition.
Thus the integer lower bound \(j=2s-1\) is attained at \(\beta=1/2\).
The intermediate precision estimates give necessary counts for bounded-degree corrections without asserting intermediate sharpness.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Copy count](../../claims/Yin_C_G0922_v8.md#tradeoff) | Hypotheses on degree, measure and threshold, all precision exponents and the integer consequences. |
| [Finding](#finding) | [Local Hasse jets](../../claims/Yin_C_G0922_v8.md#jets) | Root lifting, exclusion of torsion, multiplicity in the signed dilations and the exact approximation exponent. |
| [Finding](#finding) | [Two-place product](../../claims/Yin_C_G0922_v8.md#subspace) | Heights, place weights, fixed forms, rational intersection and contradiction from the irrational limit. |
| [Finding](#finding) | [Sharp endpoint](../../claims/Yin_C_G0922_v8.md#sharp) | All locally eligible seeds, every sufficiently large depth, bounded multipliers and the diverging zero threshold. |
| [Finding](#finding) | [Prime-power signed model](../../claims/Yin_C_G0922_v7.md#criterion) | Reduced quartic numerator and its eligible trace roots. |
| [Finding](#finding) | [Affine minimum](../../claims/Yin_C_G0922_v2.md#cost) | Cost of the observation \(X^s\) with the reduced scalar denominator \(q^s\). |
| [Finding](#finding) | [Hasse criterion](../../claims/Yin_C_G0922_v5.md#jets) | Monic divisibility over a residue ring with nilpotents. |
| [Finding](#finding) | [Centered dilations](../../claims/Yin_C_G0922_v7.md#obstruction) | Signed power traces and integral centering of the remaining cyclotomic factors. |
| [Finding](#finding) | [Number-field Subspace Theorem](../literature/Xia24/Yin_U001.md#xia24-u001) | Fixed independent systems over a number field and a positive proportional excess over the rank times height. |
| [Finding](#finding) | [Locally eligible quartics](../../claims/Yin_C_G0922_v7.md#quartic) | Exact affine identity, irreducibility and real rate at all large precisions. |
| [Finding](#finding) | [Trace resultant](../../claims/Yin_C_G0922_v7.md#cutoff) | Squared norm and the resulting lower bound for the first feasible zero degree. |
