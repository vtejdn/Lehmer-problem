---
author: Yin
---

# Cyclotomic layers at the detected trace frequencies of a type IV witness

An agent outside the development of \(G0914\), physical version 6, independently inspected all five sections on 2026-12-10T11:36 UTC.
The agent participated in the development of physical version 5, which supplies the angular comparison and the input discriminant estimate.
The independent relationship here concerns the new argument in version 6 and its application of those earlier results.
The review used the fixed text, its mathematical dependencies and the requested scope.
No development dialogue, author explanation or prior finding on the new argument was supplied.

<a id="finding"></a>
## The signed layer, simultaneous frequencies and scope of the representation

Equations (1)–(11) follow for each of the two inputs, separately, with the stated bounds as \(J\) grows.
The cofactor contribution in (5) includes its factor \(p^{e_*}\).
The restrictions apply to every monic type IV witness for the powered output.
Existence of such a witness for every eligible powered Salem number follows under the additional small-interval hypothesis in the last section.

### Signs and normalizations

From \(F=C_FR\), \(I=C_IH\) one gets \(N_R-N_H=N_F-N_I+N_{C_I/C_F}\) for the centered angular counting primitives.
Applying the version 5 supremum comparison under powering, then taking the \(n\)-th Fourier coefficient and multiplying by \(2\pi n\), gives the sign and uniform \(O((p+1)n)\) error in (1).
Conjugation with the opposite Fourier convention leaves the absolute bound unchanged.
The complete \(v\)-grid contributes \(v\) to the trace precisely at multiples of \(v\).
For \(n=p^{e-1}m\), \(p\nmid m\), the difference is positive precisely for \(v=p^eh\) with \(h\mid m\), proving the divisor sum even with signed multiplicities.

For a primitive \(p^s\)-orbit, subtract the complete \(p^{s-1}\)-grid from the complete \(p^s\)-grid.
At \(s=e\) the power-trace difference is \(+p^e\), at \(s=e+1\) it is \(-p^e\), and it is zero at every other level, including the order one.
The prime-to-\(p\) primitive sum is unchanged by exponent multiplication by \(p\).
Chinese remaindering of the primitive roots therefore gives exactly the difference \(c_{p^eu}-c_{p^{e+1}u}\) in (2).
The ratios \(p^e/\varphi(p^e)=p/(p-1)\) and \(p^e/\varphi(p^{e+1})=1/(p-1)\) give the two coefficients in its upper bound, including \(p=2,\ e=1\).

### The input and the two primitive-order layers

The powered Salem list has one positive exterior occurrence and its positive reciprocal.
Their angular projections cancel in \(\Delta_n\), and their radial correction is \(T_n\).
The signed exact equation is \(\Delta_n(R)=t_{pn}-t_n-T_n\) for the ordinary traces of the powered output.
The difference of integer traces is divisible by \(Lp^{v_p(n)}\) by the coefficient congruence at \(an\), yielding (3).
For the more general reciprocal seed, degree preservation makes the power map injective on the conjugate list, so no additional exterior conjugates can collapse into this unique occurrence.
The seed exterior root can be negative, since only the positivity of the powered one enters (3).

For the chosen input \(H\) the two positive real conjugates cancel from its angular difference too, giving the first bound in (4).
The smoothed discriminant bound for the \(k-2\) compact conjugates gives \(|z_b|\ll\sqrt{bK_H}\) when \(b\le k\), while \(|z_b|\le k-2\) suffices above \(k\).
The third bound follows from the \(2\pi n\) Lipschitz constant in turns and the total matching cost.
At \(n_*\), \(e^{-pv}L/2\le \exp(pn_*\mu)\le L/2\) and \(n_*\asymp_{p,u,v}J\), so \(0\le T_{n_*}\le L/2\) and \(T_{n_*}\ge e^{-pv}L/4\) for large \(J\).
The error of (1) is then \(O_{p,u}(J)=o(L)\).
Equation (5) follows.
When the weighted cofactor sum is \(o(L)\), the same calculation gives \(|\Delta_{n_*}(H)|\gg L\), and all three bounds in (6) follow from (4).
When \(k=o(L)\) it is \(|\Delta_{n_*}(C)|\) that must be \(\gg L\).

The version 5 input factorization uses the simple exterior roots of the complete type IV output and inputs.
The type IV circle roots of an input are also simple, so each cyclotomic exponent there is at most one.
The pairing for the complete output gives \(\deg F-\#\{\text{distinct roots of }F\}\le7\), hence every single root has multiplicity at most eight, including a possible endpoint.
It follows that the signed exponent of each primitive polynomial in \(C_I/C_F\) lies between \(-8\) and \(1\).
After retaining just the layers \(e,e+1\), taking eight multiplicity levels for each sign produces at most sixteen squarefree monic integer polynomials.
Their degrees add exactly to \(M_e+M_{e+1}\).
Deleting all other orders preserves the power-trace **difference** under study by (2).

For one of these products of degree \(D>0\), put \(\rho=e^{-1/D}\).
Expansion of \(-\log|1-\rho z\overline w|\) and summation over ordered roots gives the nonnegative series \(\sum_{b\ge1}\rho^b|z_b|^2/b\).
The diagonal contributes \(D\log(1/(1-\rho))=O(D\log(2D))\).
Off the diagonal, \(|1-\rho z\bar w|\ge\sqrt{\rho}|z-w|\), so the upper bound for the negative sum is \(-\log|\operatorname{disc}|+D(D-1)/(2D)\le D/2\).
This uses both integrality and distinctness and also holds for \(D=1\).
Consequently \(|z_b|\ll\sqrt{bD\log(2D)}\) for \(b\le D\), and for \(b>D\) the trivial bound \(D\) suffices.
Cauchy–Schwarz across the bounded number of levels gives \(|\Delta_n(C)|\ll\sqrt{pn\,M\log(2+M)}\), with zero when \(M=0\).
Combining the two square-root bounds at \(n_*\), then squaring, proves (7).
For \(k=o(L)\), the trivial input bound before squaring forces the lower bound on the cofactor term alone.
In removing a logarithm, \(k\) or \(M\) at least \(L^2\) suffices directly.
Below \(L^2\), the corresponding logarithm is \(O_p(J)\), with \(\log r=O(1)\) when assumed.
These observations give each displayed degree consequence.

### Choice of frequencies and Möbius inversion

For a permitted \(e\), the upper frequency \(\log(L/2)/(p\mu)\), divided by \(p^{e-1}\), is at least \(\log(L/2)/(vp^e)\), which exceeds two for all sufficiently large \(J\) under the displayed condition on \(e\).
There is a positive integer prime to \(p\) within two below this endpoint.
Rounding the frequency down thus costs at most \(2vp^e\le(\eta/4)\log L\) in \(pn_e\mu\).
For \(x=e^{pn_e\mu}\) we obtain \(L^{1-\eta/4}/2\le x\le L/2\).
The formula \(T_{n_e}=x+x^{-1}-x^{1/p}-x^{-1/p}\) gives \(x-x^{1/p}-1\le T_{n_e}\le x\).
Thus \(\operatorname{dist}(T_{n_e},Lp^{e-1}\mathbb Z)=T_{n_e}\gg L^{1-\eta/4}\).
The errors \(O_p(n_e)\) and \(2(k-2)\) are negligible uniformly in the indicated \(e\) under \(k\le L^{1-\eta}\).
This proves (8), its squared strengthening, and the layer count by taking the logarithm of the bound on \(p^e\).
Alternate positive levels have disjoint pairs \(\{e,e+1\}\).

At the largest admissible pure power \(n\), the bound \(pnu\le\log L+\log n\) gives \(n=O_{p,u}(J)\), while the largest \(p\)-power below \(\log(L/2)/(pv)\) gives \(n\gg_{p,v}J\).
Failure at \(pn\) yields \(e^{pn\mu}>(Lpn/2)^{1/p}\).
The upper cutoff \(e^{pn\mu}\le Ln/2\) keeps \(T_n\) in the first half of the lattice spacing \(Ln\), also at equality.
The only remaining cofactor term is \(pn\,b_{pn}\), proving (9) and its stated one-exponent consequence after division by \(pn\).

For the Möbius step every divisor frequency \(n_h=p^{e-1}h\) has the same trace modulus \(Lp^{e-1}\), since \(h\mid m\) is prime to \(p\).
The terminal coefficient at \(h=m\) in the Möbius combination is \(+1\).
Applying the congruence to the signed traces before taking absolute values gives the **negative** of the signed \(T_{n_h}\) modulo this common lattice.
All proper divisors satisfy \(n_h\le n/2\).
At \(n=n_*,n_e\), their total contribution is \(O(d(m)e^{pn\mu/2})=O_{p,u}(J\sqrt L)\).
This is negligible compared with \(L\) and with \(L^{1-\eta/4}\), respectively, for \(0<\eta<1\).
The input trace combination costs at most \(2(k-2)d(m)\).
The comparison errors cost \(O_p(n\sum_{h\mid m}h/m)=O_p(n(1+\log m))\), also negligible.
Finally \(\sum_{h\mid m}\mu_{\rm M}(m/h)\sum_{v\mid h}v b_{p^ev}=m b_{p^em}\).
Multiplying by \(p^e\) yields \(pn\,b_{pn}\), including \(m=1\).
This proves (10).
At the lower frequency thresholds, \(d(m)k=O_{p,u}(JL^{1-\eta})=o(L^{1-\eta/4})\), giving (11) after division by \(pn_e=O_{p,u}(J)\).

### Which representations are covered

For a hypothetical shrinking sequence of Salem seeds, the interval exponent gives \(L\asymp\varepsilon^{-1}\) and \(J\asymp\log(1/\varepsilon)\).
Galois transitivity makes all power fibers of a fixed conjugate orbit equally large, and the unique exterior root has a singleton fiber.
Thus every power has full degree and remains Salem.
Substitution of those two scales in (5)–(11) gives the seed bounds, including the \(1/p\) power in the pure-frequency statement.
The frequencies are selected from the powered output, so both inputs of each witness use the same choices.
Their ratios \(C_I/C_F\) remain individual.
Theorem 7.3 supplies a representation in at least one of the four classes.
When \(e^v<1+\epsilon_0\), the gap for types I–III excludes all three for the actual powered number since its value is \(e^\mu<e^v\).
Then every representation in that four-type classification has type IV.
On a general positive interval the conclusions are conditional on a type IV witness for the output.
Existence of a shrinking sequence or an unconditional large-layer example remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Signed single layer](../../claims/Yin_C_G0914_v6.md#frequency) | Fourier convention, both grid normalizations, Ramanujan difference and signed multiplicities. |
| [Finding](#finding) | [Input and layers](../../claims/Yin_C_G0914_v6.md#input) | Trace modulus, three input bounds, \(n_*\), multiplicity cap, squarefree discriminants and all consequences of (5)–(7). |
| [Finding](#finding) | [Prescribed layers](../../claims/Yin_C_G0914_v6.md#several) | Valuation spacing, pure power endpoint, simultaneous alternatives and squared layer bounds. |
| [Finding](#finding) | [Isolated exponent](../../claims/Yin_C_G0914_v6.md#isolated) | Möbius inverse, common modulus, sign, all divisor errors and (10)–(11). |
| [Finding](#finding) | [Scope for seeds](../../claims/Yin_C_G0914_v6.md#seeds) | Degree preservation, scale change and exact quantifiers over witnesses in both interval ranges. |
| [Finding](#finding) | [Angular transfer](../../claims/Yin_C_G0914_v5.md#transfer) | Earlier cofactor-ratio orientation, supremum bound and Fourier application. |
| [Finding](#finding) | [Input discriminant](../../claims/Yin_C_G0914_v5.md#input-degrees) | Earlier smoothed compact-root estimate and matching units. |
| [Finding](#finding) | [Input discriminant calculation](../../claims/Yin_C_G0914_v4.md#upper) | Ordered-pair and exterior-factor bounds supporting the inherited compact moment estimate. |
| [Finding](#finding) | [Trace congruence](../../claims/Yin_C_G0917_v3.md#trace) | Signed radial relation, modulus at \(an\) and projected moments. |
| [Finding](#finding) | [Single positive exterior occurrence](../../claims/Yin_C_G0917_v3.md#salem) | Cutoff and floor loss at \(n_*\). |
| [Finding](#finding) | [Interval exponent](../../claims/Yin_C_G0917_v3.md#interval) | Strict interval and scales for \(L,J\). |
| [Finding](#finding) | [Complete circle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Distinct-root deficit at most seven, including endpoint losses. |
| [Finding](#finding) | [Exclusion of the first three types](../../claims/Yin_C_G0901_v575.md#statement) | The gap applies to each representation of the powered output below the fixed threshold. |
| [Finding](#finding) | [Four-type classification](../literature/MS12b/Yin_U002.md#ms12b-u002) | Existence of some representation, monic SS simplicity and the precise universe of witnesses. |
