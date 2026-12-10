---
author: Yin
---

# Review of the compressed sparse parent and its individual-orbit bounds

On 2026-12-10 at 22:22 UTC I independently checked the six-section G0147 version 57 candidate against its fixed inputs.
I previously worked on the aggregate sparse sampling bound in version 33, and I checked the separate negacyclic multiplier formula.
I did not develop the new compression, lower example, every-order estimates or multiplicity refinement.
The author notified me when the last two sections were present and identified the local derivatives and common exceptional set as review targets.
I received no proof-development account of this candidate.

<a id="finding"></a>
## Boundedly many binomials give the short parent, and their exact local multiplicities control all powered orbits

The sparse torsion-coset source applies to rational coefficients without assuming irreducibility of the noncyclotomic part.
Each consistent set of its original equations gives the coefficient of a gcd-exponent equation by an integral Bézout combination, so the coefficient belongs to \(\mu_{p_s}\).
Repeating the gcd calculation for intersections preserves this same group.
Multiplicities are exactly accounted for by the finitely many layers of Euler derivatives and by inclusion–exclusion on each layer.
This justifies using all positive and negative binomial factors of the rational identity over a single number field of degree bounded in terms of \(s\).
Changing from monic to constant-one factors changes only a root-of-unity scalar.
The threshold iteration cannot increase more than a bounded number of times, and each update multiplies the current threshold by at most \(J_s+1\).
At its fixed point the positive factors have total degree exactly \(H-d\), and all omitted factors and their inverses are one through degree \(H\).
Thus the entire polynomial \(QD_+\), including its leading term, is read by truncation of \(AD_-\) up to the unit scalar.
Coefficient length is submultiplicative and each selected binomial has length two.
Multiplying the monic \(D_+\) by its remaining field conjugates preserves integrality of the product and its torsion support, and multiplies its length by at most a bounded factor.
This proves (1), including the possibility that no factor is selected.

The cutoff for deleting long positive binomials is invariant under the complete Galois group used in the product.
Every retained root of \(X^g-\omega\) has order dividing \(gp_s\), and summing the fewer than \(J'_s+1\) retained degrees yields the stated relative bounds.
An empty product handles a target order bound below one.
During successive exact divisions the input degree stays at most a fixed multiple of \(d\).
The inverse formal series of a deleted binomial through this degree has at most \(1+D'_sd/g\) coefficients, all of modulus one.
This gives (2), in fact with the quantitative factor \(O_s((1+1/\eta)^{J'_s})\) used later.
The indexed coefficient estimate sums to \(2^{s-1}e^{m(A)}\), and \(m(A)=m(Q)\) since the full removed factor is monic cyclotomic.
The integer coefficients of the final parent then turn its length bound into a term-count bound in the asserted range.

For any finite list of positive powers, the full power polynomial of a product is the product of full power polynomials even at collisions.
The rotation product after substituting \(X^a\) gives \(\ell(F_{[a]})\le\ell(F)^a\).
Taking the product of the indicated cofactors therefore bounds its degree and all the multiplied lengths, with the stated dependences.
At \(q\ge\eta d\) the strict order bound excludes every zero of the multiplier on the primitive orbit, so its geometric mean is the positive \(\varphi(q)\)-th root of a nonzero integer resultant.
Applying the arithmetic–geometric mean to \(|V|^2\sum|Q_{[a]}|^2\) gives exactly the denominator and both inequalities in (4).
The negacyclic test uses the whole rotated grid when \(q=2N\), and any multiplier may be reduced modulo \(X^N+1\) without changing those values.
This certificate applies to the complete quotient, including a power \(F^e\), with the degree of that entire quotient.

For the necessity example the simple removal of \(\Phi_{18}\) makes the Salem value comparable to \(m\) at a primitive eighteenth root and the Salem degree is \(D=m+O(1)\).
Cauchy–Schwarz consequently gives coefficient norm \(\gg\sqrt m\).
At each fixed \(m\) the large-prime substitution result permits arbitrarily large \(h\) with irreducibility and degree preservation for every exponent prime to \(h\).
The choice \(b(hD)>D\) places the prescribed initial exponents strictly below \(h\), without any monotonicity assumption on \(b\).
The neutral substitution leaves the Mahler measure of the original Salem minimum unchanged, and the only extra factors in the six-term parent after substitution are cyclotomic.
For every polynomial \(V\) of degree \(<h\), the full interior blocks of \(VQ\) end before \(Dh\le N\).
Only coefficients from the last block can wrap modulo \(X^N+1\), and then only into positions below \(h\).
The squared norm from the intact blocks is \(\|V\|_2^2(\|S_m\|_2^2-2)\).
Parseval on the rotated grid supplies this lower bound on the numerator, whereas the denominator is at most \(\|V\|_2\) by the same Parseval identity and the geometric-mean inequality.
Irreducibility of \(X^N+1\) excludes a zero multiplier value in this degree range.
The exhibited \(V=BB_{[2]}\) has degree \(O(h)\), and the two-adic parts of its root orders divide eight because \(h\) is odd and the source orders are in the indicated finite list.
Thus it is nonvanishing at the tested growing powers of two and has bounded cost.
The \(\sqrt m\) lower bound is uniform over the short multipliers and does not force the logarithmic determinant to grow.

For every \(q\), including one, choosing \(\eta=q/d\) makes the short cofactor and all its powers nonzero on the orbit.
The rotation estimate incurs exactly one copy of \(\mu\) after division by \(a\).
The image of the primitive orbit under \(z\mapsto z^g\) is uniform on the primitive \(m=q/\gcd(q,g)\) orbit, by reduction of units followed by multiplication by a unit.
Every nonzero angular distance from this orbit to a \(p_s\)-th root is at least \(1/(mp_s)\).
In a union of at most two interval pieces, Möbius inversion of the coprimality condition gives an upper count \(O(t\varphi(m)+\tau(m))\), including endpoints.
Integrating from the minimum nonzero distance costs \(O_{s,u}(1+m^u\tau(m)/\varphi(m))\) for \(0<u<1\).
The uniform bound follows from \(m/\varphi(m)\le\tau(m)\) and \(\tau(m)\ll_\epsilon m^\epsilon\) with \(2\epsilon<1-u\).
Powering a binomial produces the stated \(e=\gcd(g,a)\) copies with constant still in the same bounded group.
Hölder on at most \(aJ'_s\) factors uses exponents in (9) no larger than \(1/2\), regardless of dependence between the factors.
For the empty product the exponential moment equals one before including the bounded centering constant.
Jensen, the nonnegativity of \(\mu\), and the nonzero integral norm give the two inequalities of (7).
Its height identity follows because averaging the positive logarithms over all cyclotomic embeddings counts each distinct conjugate of the evaluation equally and there is no finite-place contribution.
In the two sharpness examples \(z^h\) has order eight or eighteen, respectively, and \(\deg S_m=m+O(1)\).
Thus the first-power logarithm equals \(\log(d/q)+O(1)\) on the whole orbit, at bounded total measure.

For the common exceptional set, all powers of a root of \(X^g-\omega\) have orders dividing \(p_sg\).
Summing the divisor identity for \(\varphi\) over the bounded binomial list costs at most \(p_s\deg C_0\), and summing the divisor-count bound costs \(O_{s,\epsilon}(d^\epsilon)\).
For each fixed \(a\), retaining even repeated powered roots gives the exact identity \(\sum_q\varphi(q)r_{q,a}=\deg C_0\).
At any primitive test point the multiplicity is the same integer \(r_{q,a}\), by rationality of the powered cofactor.
For each vanishing binomial \(X^u-\xi\) the derivative is nonzero with modulus \(u\), and \(q\mid up_s\), giving \(u\ge q/p_s\).
In the Taylor coefficient of order \(r\) all these derivatives must each be taken exactly once and every nonvanishing factor contributes its value, without an additional factorial.
The absolute Taylor coefficient is at most \(\binom{\deg F}{r}\ell(F)\), by expansion at a point of modulus one.
Dividing gives the cost \((r/a)\log^+(d/q)\) and a bounded constant because \(r/a\le J'_s\).
Assigning the negative logarithm value zero at an exact zero of an individual binomial assigns exponential weight one there.
The earlier counting and integration apply to the remaining nonzero distances without any change in the minimum-distance bound.
Hölder thus proves the claimed refinement at every \(q,a\), including \(r=0\), with a single exceptional set independent of \(a\).
I found no gap in the six sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree compression](../../claims/Yin_C_G0147_v57.md#compression) | Signed factors in one bounded number field, stable threshold, truncation and conjugate product. |
| [Finding](#finding) | [Short cofactor](../../claims/Yin_C_G0147_v57.md#short) | Galois-stable deletion, root orders, geometric-division bounds and term count. |
| [Finding](#finding) | [Common multiplier](../../claims/Yin_C_G0147_v57.md#multiplier) | Full powered lists, length, relative degree and the primitive mean inequality. |
| [Finding](#finding) | [Lower example](../../claims/Yin_C_G0147_v57.md#necessity) | True substituted minima, disjoint coefficient blocks, uniform domain of multipliers and upper certificate. |
| [Finding](#finding) | [All individual orbits](../../claims/Yin_C_G0147_v57.md#all-orders) | Normalization by \(a\), nonzero distances, uniform negative binomial moment, height and sharp examples. |
| [Finding](#finding) | [Common exceptional set](../../claims/Yin_C_G0147_v57.md#exceptional) | Every powered root order, exact degree identity, derivative loss and truncated singular factors. |
| [Finding](#finding) | [Torsion cosets](../../claims/Yin_C_G0345_v330.md#cosets) | Bounded-order coefficients in each original equation and the gcd reduction. |
| [Finding](#finding) | [Multiplicity layers](../../claims/Yin_C_G0345_v330.md#multiplicity) | Bounded layer count and intersections, including repeated roots. |
| [Finding](#finding) | [Monic binomial factor identity](../../claims/Yin_C_G0918_v2.md#sparse-values) | Full cyclotomic product as a signed rational identity and scope of the earlier value bound. |
| [Finding](#finding) | [Indexed coefficient bound](../../claims/Yin_C_G0912_v2.md#centered-logs) | Summed coefficient length for sparse input of given measure. |
| [Finding](#finding) | [Negacyclic multiplier](../../claims/Yin_C_G0147_v56.md#multiplier) | Geometric-mean normalization and interpretation of the arithmetic-mean certificate. |
| [Finding](#finding) | [Plastic root evaluations](../../claims/Yin_C_G0147_v53.md#cubic) | Eighteenth-root value, growing coefficient norm and finite cofactor list. |
| [Finding](#finding) | [Dyadic substitution](../../claims/Yin_C_G0147_v53.md#dyadic) | Eighth-root evaluation throughout the primitive \(8h\)-orbit. |
| [Finding](#finding) | [Large-prime substitution](../../claims/Yin_C_G0147_v53.md#twoprimes) | Irreducibility and preservation of the prescribed initial power range. |
| [Finding](#finding) | [Positive moment comparison](../../claims/Yin_C_G0147_v55.md#moment) | Scope of the earlier conductor bound for general inputs. |
| [Finding](#finding) | [Aggregate sparse tails](../../claims/Yin_C_G0147_v33.md#sparse) | Earlier aggregate comparison and distinction from an all-powers set of orders. |
| [Finding](#finding) | [Derivative after cyclotomic removal](../../claims/Yin_C_G0147_v15.md#removal) | Comparison with the original-parent signed-resultant estimate. |
