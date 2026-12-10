---
author: Yin
---

# Review of the delayed pencil over primitive cyclotomic parameters

On 2026-12-10 at 22:46 UTC I independently checked all five sections of the G0147 version 60 candidate and its cited fixed interfaces.
I had reviewed related dyadic height and sampling statements, including the limiting norm rate in version 58.
I did not develop these delayed fibers, their quantitative estimate or the power-field calculation.
I checked the final wording after suggesting that the last paragraph describe the resulting irreducible polynomial explicitly.

<a id="finding"></a>
## The phase estimates, full-degree fibers and exact power fields give the stated normalized height

Since \(F\) is irreducible of the same degree as the monic \(G\) and their positive measures differ, they are coprime.
The unit constant of \(G\) also prevents a common root of \(X^kF\) and \(G\) at zero.
Each linear fiber is monic of degree \(D\) since the delay raises only the numerator degree.
The product over one full primitive orbit has rational algebraic integer coefficients, and its constant equals \(\Phi_n(0)=1\) for \(n>1\).
At a root the denominator is nonzero, so that root generates its parameter.
This proves both the degree divisibility and the number bound on rational factors with multiplicities.
For inverse roots the quotient of the two parameters is \(\alpha^{2k}\), by reciprocity with the same degree.
This excludes a reciprocal noncyclotomic factor or a pair of mutually reversed noncyclotomic factors.
On a root of \(A-\zeta B\), \(A-\eta B=(\zeta-\eta)B\), also when the root has multiplicity.
Evaluation at the roots of \(B=G\) gives \(|\operatorname{Res}(A-\zeta B,B)|=R\) because their product has absolute value one.
Multiplication gives (1) with the exponent \(D\) on the cyclotomic resultant and no residual leading coefficient.

The two undelayed inputs have the same phase after centering and hence real ratio wherever defined.
For the \(v\)-th powers the relative angle is \(kv\theta\) modulo \(\pi\).
Taking the component perpendicular to the other term for each of the two choices bounds the modulus below by the maximum amplitude times \(|\sin(kv\theta)|\).
The latter logarithm has mean \(-\log2\), and the triangle inequality gives the upper constant \(\log2\).
When the larger amplitude is switched, the phase may reverse but the absolute value of \(1\pm r^v e^{ikv\theta}\) is invariant under that reversal since \(r\) is real.
The real contraction \(r\) is continuous across \(|F/G|=1\) and extends by zero at a pole.
Zeros of \(F,G,F-G,F+G,F'G-FG'\) give \(O(d)\) cuts, with the last polynomial nonzero since \(F/G\) is nonconstant.
On the intervening arcs a fixed-sign monotone real function in \([-1,1]\) has its \(l\)-th power monotone with variation at most two.
The resulting bound on variation is uniform over all positive \(l\).
Integration by parts bounds its nonzero Fourier coefficient by \(O(d/(kvj))\) at frequency \(kvj\).
The damped logarithm series thus has summable integrated coefficients after the additional \(1/j\) factor.
Its modulus before taking logarithms lies between \(|\sin(kv\theta)|\) and two even under damping, by projection onto the perpendicular to \(e^{ikv\theta}\).
This gives an integrable logarithmic majorant for passage to the boundary.
In Möbius inversion the signed sum of the degrees in \(v\) is \(\varphi(n)\), the absolute count is \(2^{\omega(n)}\), and their reciprocal-\(v\) sum is \(\prod_{p\mid n}(1+p)/n\).
At a dyadic order the single plus binomial gives (3) with \(h=\varphi(n)\).
The crude normalized error tends to zero at arbitrary increasing orders, because each prime contributes a factor \(2/[p^{j-1}(p-1)]\), with at most one factor exceeding one.
The comparison to \(L_F\) uses the correct \(1/2\) inside the logarithmic soft maximum.

The rational function \(A/B\) has degree \(D\), and its zero and pole deletion is exactly the inverse image of \(\mathbb G_m\) under the finite map of projective lines.
Every simple root of \(F\) gives valuation one of \(A/B\), since it is nonzero and the denominator does not vanish.
This gives Eisenstein irreducibility of \(Y^m-A/B\) over the geometric function field for every \(m>1\).
The pullback is finite étale over the punctured line, so all its components meet the generic point and generic irreducibility suffices for (PB).
The cited one-dimensional form of Zannier's theorem consequently gives only finitely many exceptional torsion parameters for this fixed map.
Outside their orders the primitive fiber has degree \(D\) over the cyclotomic closure and likewise over \(\mathbb Q(\zeta)\).
Since \(\zeta\in\mathbb Q(\alpha)\), the rational degree is \(D\varphi(n)\), the degree of the product polynomial itself.
The relative-degree equality forces \(\mathbb Q(\alpha)\cap K=\mathbb Q(\zeta)\), since adjoining \(K\) can only lower the degree from the intersection.
Monicity and constant coefficient one give a unit, and relative degree \(D>1\) prevents torsion.
This yields \(D h(\alpha)=m(E_n)/\varphi(n)\) using the absolute height.

At delay one, a torsion ratio of conjugates gives an identity of the two degree-\(D\) polynomials over \(K\) by irreducibility and comparison of leading coefficients.
The constant coefficients give \(\eta=\omega^D\zeta\), so the linear coefficients give \(\omega-\omega^D=g_1\omega^D\zeta(\omega-1)\).
Taking squared moduli gives the displayed degree-\(2d\) constraint on \(\omega\).
The polynomial is never identically zero since \(d\ge2\) and its term in degree \(2d\) survives the multiplication.
If \(G(\omega X)-G(X)\ne0\), any nonzero coefficient of this difference expresses \(\zeta\) in \(\mathbb Q(\omega)\), which its degree excludes.
The remaining identities force \(\omega^d=1\), invariance of both undelayed polynomials under the rotation, and \(\eta=\omega\zeta\).
The common rotation group is precisely \(\mu_t\) by the coefficient gcd.
For equal \(b\)-th powers the additional restrictions \(\omega^b=\omega^n=1\) leave the primitive points in \(\zeta\mu_e\), where \(e=\gcd(t,b,n)\).
There are exactly \(\varphi(n)/\varphi(n/e)\) such points by surjectivity of the unit groups under reduction, including \(n/e=1\).
Each accounts for one conjugate of the original root.
Over \(K\) only \(\omega=1\) fixes the parameter, so the relative degree remains \(D\).
All automorphisms fixing \(\alpha^b\) fix \(\zeta^e\), and the ratio of the computed rational degree to \(\varphi(n/e)\) is \(D\), giving the intersection in (4).
If \(t>1\), a nontrivial rotation of the roots of \(F\) identifies a genuine pair after powering, proving the asserted implication from full degree at every power.

Finally \(H\ge m(G)=2\mu\), so the unnormalized measures grow while the indicated normalized single-unit heights approximate \(H\).
The dyadic error bound is uniform over the input for this two-way boundedness statement even when only one sufficiently large good order is chosen per input.
The established failure sequence at an arbitrary positive target interval has unbounded one-sided log means and therefore unbounded \(H\).
The resulting sufficient bound concerns actual single nonreciprocal units and the conclusion does not assert that bound.
For \(n>2\) a root itself cannot be real since its parameter is not real.
The final text unambiguously describes its monic irreducible integer polynomial.
I found no gap in the five sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Pencil and resultants](../../claims/Yin_C_G0147_v60.md#pencil) | Full fiber degree, constant coefficient, inverse-root exclusion and the two resultant factors. |
| [Finding](#finding) | [Uniform measure approximation](../../claims/Yin_C_G0147_v60.md#measure) | Sine floor, monotonicity partitions, uniform variation, damped expansion and all divisor factors. |
| [Finding](#finding) | [Irreducibility](../../claims/Yin_C_G0147_v60.md#irreducible) | Degree of the cover, geometric (PB), exceptional parameters, field intersection and height normalization. |
| [Finding](#finding) | [Every power degree](../../claims/Yin_C_G0147_v60.md#powers) | Low-degree rotation constraint, primitive coset counts, degree and maximal cyclotomic subfield. |
| [Finding](#finding) | [Positive interval implication](../../claims/Yin_C_G0147_v60.md#interval) | One good order per input, unnormalized growth and the exact scope of the sufficient uniform bound. |
| [Finding](#finding) | [Soft maximum](../../claims/Yin_C_G0147_v58.md#limit) | The limiting norm rate, normalization and distance to the log maximum. |
| [Finding](#finding) | [Delayed relative phase](../../claims/Yin_C_G0345_v214.md#phase) | Perpendicular projection and the mean of the sine logarithm. |
| [Finding](#finding) | [Zannier's torsion-fiber theorem](../literature/Zan10/Yin_U001.md#zan10-u001) | Full degree over the cyclotomic closure, after verifying (PB), outside a finite exceptional set for the fixed cover. |
| [Finding](#finding) | [Dyadic lower construction](../../claims/Yin_C_G0147_v52.md#sublinear) | Actual degree-preserving reciprocal inputs at each target with unbounded directional means. |
| [Finding](#finding) | [Continuous pencil comparison](../../claims/Yin_C_G0912_v3.md#coefficient-test) | Existing two-variable measure and multiplier comparison. |
