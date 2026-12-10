---
author: Yin
---

# Review of cyclotomic witnesses for the plastic Salem completions

On 2026-12-10T19:57 UTC I independently reviewed the four sections of the completed G0147 version 26 candidate, including its final extensions to smooth conductors and fixed cyclotomic multipliers.
I developed the separate Salem family in G0147 version 25 and previously studied other applications of the plastic polynomial.
I did not develop the present positive-completion resultant formulas, fixed-seed argument or centered three-term exclusion.

<a id="finding"></a>
## The first witness is sharp at eight and its full norm transfers once to each power

The cubic and sign in the two fixed inputs agree with \(F_n=X^nf+f^*\).
The original positive completion supplies convergence from above and degree preservation for every positive power.
The later complete table gives every cyclotomic factor, each once, for every positive \(n\).
I recomputed the five eliminants in its parity cases and obtained the same factors, including the noncyclotomic Lehmer factor in the odd-order case.
Reduction of \(X^a f+f^*\) for \(a\) modulo each surviving order \(2,8,12,18,30\) gave exactly \(0,7,10,14,21\), respectively.
I also checked the five remainders of \(X((f^*)'f-f^* f')/(f^* f)\) modulo these cyclotomics.
The remainder for order two is \(-1\) and each of the others is nonconstant of degree smaller than the cyclotomic degree, confirming squarefreeness at positive \(n\).
Only this factor table, the Salem root information and the full-power degree property enter from the older family.

At \(1\) the complete polynomial has absolute value two, and the two prime-power factors capable of consuming it occur in disjoint exponent classes.
For \(n\) even the derivative at \(-1\) is \(n+2-1=n+1\), with the optional factors at this point contributing exactly one or three as stated.
When \(n=8k-1\), the optional order-thirty factor has absolute resultant one against order eight, and its value at \(-1\) is one.
The quotient of \(X^{8k}-1\) by \(\Phi_8\) takes the value \(2kz^{8k-4}=-2k\) at each primitive eighth root.
Using \(f+Xf^*=-\Phi_8\), evaluation of the simple quotient gives the factor \(1+2kf(z)\) up to a root of unity.
The element \(z^3-z\) squares to two and has each of the two real conjugates twice on the four-point orbit.
Thus the complete absolute norm is \((1-4k-4k^2)^2=16k^4+32k^3+8k^2-8k+1\), strictly greater than one for \(k\ge1\).
All three exponent cases therefore furnish the asserted witness eventually.

For large \(Y\), \(L_Y^2\) is divisible by every index in the table, so only order eight survives at \(n=L_Y^2-1\).
Removing its degree four gives \(d=n-1\), and the prime number theorem at modulus one gives \(\log L_Y=\psi(Y)\sim Y\).
Each preimage of a primitive \(m\)-th root under the \(a\)-th power belongs to the \(L_Y^2\)-th root grid since \(am\mid L_Y^2\).
Off the primitive eighth roots the identity for \(XF_n\) yields \(P_n(w)=-w^{-1}\) exactly.
The product of \(P_n(w)\) over \(w^a=z\) differs from the monic powered polynomial by \((-1)^{(a+1)d}=1\), while the product of the \(-w^{-1}\) is \(-z^{-1}\).
Primitive eighth roots have image of order \(m_a=8/(8,a)\).
In taking the resultant over the entire image orbit each primitive eighth root occurs once as a preimage, including when \(8\mid a\) and this image is just one point.
The unit-modulus preimages contribute nothing to the log absolute norm.
The complete exceptional resultant is consequently \(R_8(P_n)\), giving harmonic cost \(\log R_8(P_n)/m_a\) with no fiber multiplicity.
In particular orders one through seven all have unit resultants at \(a=1\) for this family.
In the larger range \(X=Y^u\) each divisor of \(L_Y\) still satisfies \(am\mid L_Y^2\) for every \(a\le Y\), and the only possible exceptional orders are \(1,2,4,8\).
Relative to all \(Y\)-smooth integers, the excess prime powers exclude at most \(X\sum_{p\le Y}p^{-k_p}\).
Below \(\sqrt Y\) there are at most \(\sqrt Y\) terms each smaller than \(1/Y\), and above \(\sqrt Y\) the sum is bounded by the tail of the reciprocal squares over all integers.
This costs \(O(X/\sqrt Y)\) both in count and in the sum weighted by \(\varphi(m)/m\).
Deleting four further orders costs \(O(1)\).
The fixed-parameter smooth-density and weighted formulas therefore give limits \(\rho(u)\) and \(\rho(u)/\zeta(2)\) under the displayed normalization by \(X\), including \(0<u\le1\).
The retained common set has limiting fraction \(\rho(u)>0\) when the harmonic totient measure is normalized by its own total.

For an arbitrary fixed nonreciprocal Pisot minimum, \(f^*\) is coprime to \(f\), and \(R=-ef^*/f\) has a genuine pole at the unique exterior Pisot root \(\theta\).
For odd \(m\), for \(4\mid m\), and for \(m\equiv2\bmod4\), the exponents \(2,1+m/2,2+m/2\), respectively, are invertible modulo \(m\).
This includes \(m=1,2\) in their indicated cases.
Applying each conjugation to \(R(\zeta)=\zeta^n\) gives exactly the three relations with their parity signs.
The cleared identities have degree at most \(4D\), and none is identically zero because the tested value \(\theta^2,-\theta\) or \(-\theta^2\) is not a pole of \(R\).
Thus \(\varphi(m)\le4D\) even when \(f\) has degree one.
Prime-power factorization gives \(\varphi(m)\ge\sqrt{m/2}\), as the factor at two is the only possible loss against the square root.
This proves the uniform order bound for the fixed degree without using the cubic's five-item table.
On the finite set of roots permitted by the bound, \(f\) is nonzero and the derivative leading term has absolute value \(n|f(\zeta)|\), with uniformly bounded remainder.
The cyclotomic factors are therefore simple eventually.
Their total degree is bounded independently of \(n\).

The strict Rouché deformation has \(n+D-1\) roots inside the circle and hence at most one exterior root in the limit.
Local convergence to \(f\) outside the circle places one simple root close to \(\theta\), real by conjugation and uniqueness.
Reciprocity up to the chosen sign supplies its inverse and exhausts the interior roots.
The root-modulus product of a monic unit factor puts both in the same factor, with every other factor cyclotomic by Kronecker.
Its degree grows because the removed degree is bounded, so eventually it has unit-circle conjugates as required for a Salem number.
Dividing a simple root by \(\Phi_m\) gives the derivative ratio, and the remaining cyclotomic subproducts belong to a finite nonvanishing list at that point.
Consequently \(\log|P_n(\zeta)|=\log n+O_f(1)\) there.
In the negative completion this applies at one for every sufficiently large \(n\).
In the positive completion unit \(R_1(P_n)\) forces a prime-power cyclotomic divisor since \(|F_n(1)|=2|f(1)|\ge2\).
Summing the derivative estimate over its primitive orbit gives \(\varphi(m)\log n+O_f(1)\), with uniform error since \(\varphi(m)\le4D\).

For any fixed nonconstant cyclotomic multiplier a circle root makes \(A=0\) at that point, immediately giving the strict gap \(1>0\).
For the empty multiplier the winding number of \(z^rf(z)\) is \(r+2\) by the two interior zeros of the cubic.
A nonzero winding forces the argument through the half-axis of sign opposite to \(\epsilon\), where the stated strict triangle inequality holds.
For \(r=-2\) I find \(A(1)=-1\) and \(A(e^{3\pi i/4})=i(\sqrt2-1)\), giving a strict inequality for each sign separately.
Continuity provides a fixed open circle arc free of unit-circle roots for every exponent.
For large \(n\) the two outer translates supply the leading and trailing coefficient one, and the coefficient length is uniformly bounded.
Jensen thus bounds every monic factor's measure.
For an angular test function supported inside the arc, the cited fixed-arc discrepancy tends to zero at bounded logarithmic measure and growing degree, uniformly in its center.
Such Salem factors would have a positive proportion of all root arguments in the arc, although only their two off-circle roots could have arguments there.
The resulting degree and measure bounds leave finitely many possible Salem numbers.
Each has \(A(\tau)\ne0\) because the exterior zero of the cubic is Pisot and the cyclotomic multipliers have all roots on the circle, so \(\tau^n A(\tau)\) excludes that number eventually.
This proves the conclusion for each fixed shift, multiplier and sign.
I found no mathematical gap in the four sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Plastic positive completion](../../claims/Yin_C_G0147_v26.md#plastic) | All three exponent classes, derivative values, optional cofactors and degree-four norm. |
| [Finding](#finding) | [Common grid for full powers](../../claims/Yin_C_G0147_v26.md#prefix) | Sharp first witness, signs, unique exceptional conductor, full norm, harmonic income and fixed-parameter smooth-order extension. |
| [Finding](#finding) | [Fixed Pisot seed](../../claims/Yin_C_G0147_v26.md#seed) | Both signs, three torsion conjugations, degree and conductor bounds, simplicity, genuine Salem factor and uniform norm. |
| [Finding](#finding) | [Centered three-term template](../../claims/Yin_C_G0147_v26.md#paired) | Every fixed cyclotomic multiplier, winding and both zero-winding evaluations, fixed-arc exclusion and finite elimination. |
| [Finding](#finding) | [Positive plastic family](../../claims/Yin_C_G0222_v1.md#sparse-salem-delay-family) | Fixed cubic, sign, limiting side and preservation of every positive power degree. |
| [Finding](#finding) | [Complete cyclotomic table](../../claims/Yin_C_G0248_v1.md#family-cyclotomic-factors) | All five elimination cases, allowed residue classes and absence of repeated torsion roots. |
| [Finding](#finding) | [Cyclotomic resultants](../literature/Lou97/Yin_U001.md#lou97-u001) | Absolute resultant at indices eight and thirty and prime-power values at one. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#ked07-u001) | Modulus-one von Mangoldt sum for the growth of the least common multiple. |
| [Finding](#finding) | [Smooth conductor limits](../../claims/Yin_C_G0147_v9.md#smooth) | Fixed Dickman parameter, positivity and harmonic totient normalization. |
| [Finding](#finding) | [Kronecker criterion](../literature/Smy08/Yin_U001.md#smy08-u001) | Identification of all factors with roots on the unit circle. |
| [Finding](#finding) | [Fixed-arc phase estimate](../../claims/Yin_C_G0345_v108.md#phases) | Positive limiting fraction in a fixed arc for irreducible units of bounded measure and growing degree. |
