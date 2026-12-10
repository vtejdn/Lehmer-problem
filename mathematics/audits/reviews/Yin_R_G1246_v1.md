---
author: Yin
---

# Review of bounded denominators at the sixth and seventh traces of a reciprocal quartic

At 2026-12-10T17:45 UTC the reviewer independently examined all four sections of registered G0910 physical version 9 and checked the stated rational-point theorem in its cited source.
The reviewer had previously examined denominator questions in G0910, took no part in developing this argument, and received the fixed text and review scope without the author's derivation.

<a id="finding"></a>
## Geometric fibers, rational exchange orbits and inverse powers

The finiteness statement and its moving-power consequence hold for every quartic in the specified real root distribution.
Writing \(P=z^4-sz^3+(u+2)z^2-sz+1\) gives \(s=x+y\) and \(u=xy\) rational, so the roots of \(T^2-sT+u\) form a Galois-stable unordered pair even when the individual coordinates are irrational.
For \(1<\lambda\le L\), monotonicity of \(\lambda^n+\lambda^{-n}\) and the unit-pair contribution in \([-2,2]\) give \(0<t_n\le L^n+L^{-n}+2\).
Bounding the smaller of the two denominators therefore leaves the union of two finite sets of possible exponent and trace pairs.

Over an algebraic closure the distinct zeros of \(C_n'\) have values \(2\) and \(-2\), as follows by differentiation at \(\theta=k\pi/n\) with \(\sin\theta\ne0\).
The two-variable singularity condition thus singles out \(4\) among positive trace values.
The \(n\) infinity points have nonzero \(X\)-derivative \(nX^{n-1}\), so the regular fibers are smooth projective plane curves.
Smoothness excludes a repeated component, and Bézout forces any distinct components to meet in a singular point.
The smooth sextic has genus \(10\), and the smooth septic has genus \(15\).
At \(t=4\) one can also see all critical coordinates of critical value \(2\) and all diagonal simple roots directly from
\[
 C_6(X)-2=(X^2-4)(X^2-1)^2,\qquad
 C_7(X)-2=(X-2)(X^3+X^2-2X-1)^2.
\]
There are \(2^2=4\) or \(3^2=9\) ordered pairs of positive-value critical coordinates, each with nondegenerate quadratic initial form.
These ordinary nodes exhaust the singularities, which also proves reducedness.
At an intersection of two complementary subcurves the two branches of a node must lie on different subcurves, so its local intersection multiplicity is exactly one.
Every sextic splitting would need at least five intersections, and a septic splitting with both degrees at least two would need at least ten.
The line at infinity and vertical affine lines fail by the leading terms.
Substituting \(Y=aX+b\) into the septic gives \(1+a^7=0\) and \(7a^6 b=0\) from its highest two coefficients, followed by the impossible constant \(-4=0\).
Both nodal fibers are consequently geometrically integral, with normalization genera \(10-4=15-9=6\).

Exchange is a nontrivial involution defined over \(\mathbb Q\).
Its invariant function field has a smooth projective model over the perfect field \(\mathbb Q\), and the finite group quotient of the normalization is that model since invariants preserve normality.
The quotient stays integral over the algebraic closure, where its degree-two map has fibers equal to exchange orbits.
On a regular fiber the affine fixed points are the \(n\) simple roots of \(C_n(X)-t/2\) on the diagonal.
At infinity the only fixed projective directions have ratios \(+1,-1\), and only \(-1\) in odd degree lies on the curve.
The regular ramification counts are therefore \(6,8\).
On the diagonal of a nodal fiber, exchange interchanges the two tangent directions of slopes \(i,-i\), so the two normalization points over each such node are exchanged.
Off-diagonal nodes are exchanged with different nodes.
The simple affine diagonal roots and the infinity directions then give respectively \(2+0\) and \(1+1\) fixed points in degrees six and seven.
In characteristic zero each fixed point contributes one to the ramification divisor of the double cover.
The quotient genus \((2g+2-R)/4\) is \(4,6\) on the two regular fibers and \(3\) on both exceptional fibers.

The coordinate \(x>2\) keeps each quartic point in the smooth affine locus, including when \(y=\pm2\).
The stable unordered pair consequently yields a Galois-fixed point of the smooth quotient, and different quartics cannot give the same geometric orbit because \(s,u\) reconstruct the quartic.
The rational-point theorem gives finiteness separately for each of these smooth projective geometrically integral curves over \(\mathbb Q\), all of which have genus at least three.
The reviewer checked the theorem statement and its applicability here, without auditing its proof. [Faltings, Satz 7, p. 365](https://pazuki.perso.math.cnrs.fr/index_fichiers/Faltings83.pdf#page=17)
Taking \(L=2\) then bounds \(\log\lambda\) away from zero for each fixed \(D\), including the case where no admissible quartic occurs below \(2\).

For a varying \(k\ge1\), powers preserve the rational root multiset with multiplicities, the reciprocal quartic form and the identity \(t_n(Q)=t_{nk}(P)\), including at collisions of the two unit roots.
Fix one of the finitely many image quartics \(Q\) and clear its denominators by \(A>0\).
The primitive minimal polynomial of any original root divides \(AQ(z^k)\) integrally by Gauss's lemma, so its positive leading coefficient is at most \(A\), uniformly in \(k\).
If \(B\) is the larger of one and the house of \(Q\), every conjugate of the original root has modulus at most \(B^{1/k}\le B\).
Each coefficient at distance \(j\) from the leading term is thus bounded in absolute value by \(A\binom{m}{j}B^j\), with \(m\le4\).
This proves finiteness of possible original roots and quartics, independent of \(k\).
Any subsequence with a bounded minimum denominator in a bounded exterior-power window would belong to that finite set and could not have \(\lambda\to1^+\).
The proof supplies qualitative finiteness and leaves the lower bound ineffective.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bounded-denominator quartics](../../claims/Yin_C_G0910_v9.md#quartics) | Unordered folded roots, positive bounded traces, union of finite trace ranges and fixed-denominator gap. |
| [Finding](#finding) | [Regular and exceptional fibers](../../claims/Yin_C_G0910_v9.md#fibers) | Projective smoothness, all singularities, geometric integrality and normalization genera in both degrees. |
| [Finding](#finding) | [Exchange quotient](../../claims/Yin_C_G0910_v9.md#quotient) | Branch action, ramification, quotient genera, rational orbit injection and use of Faltings's finiteness theorem. |
| [Finding](#finding) | [Moving power window](../../claims/Yin_C_G0910_v9.md#powers) | Finite images, inverse powers of bounded degree, repeated unit roots and simultaneous denominator divergence. |
