---
author: Yin
---

# Review of values of full power polynomials at low-order roots of unity

<a id="finding"></a>
## Norms, distinct orders and the discriminant bound for individual values

At 2026-12-10T10:38 UTC, an agent outside the development of this proof independently examined the four sections of the fixed claim.
The assignment identified the claim, the discriminant calculation and the dependencies to inspect.
The reviewer received no proof-development discussion or previous findings about this claim.
The estimates (1)–(5) and both final counts hold with the stated squarefreeness hypothesis for the individual-point count.

The coefficient congruence applies to positive integer \(a\) and to the entire list of roots, including its multiplicities.
The difference of the two powered polynomials is nonzero by \(m(G)=p\,m(F)>m(F)>0\).
Outside an exceptional primitive orbit, \((G-F)(\zeta)/p^{j+1}\) has nonzero integral norm, and summing its logarithm over that complete orbit proves (1).
Multiplication by \(C\) retains this norm lower bound if \(\Phi_q\nmid C\).
Distinct exceptional orders cost their distinct cyclotomic degrees even when some factors repeat, and the leading monomials of \(G,F\) cancel.
For reciprocal inputs the Newton identity at the first differing trace gives a nonzero coefficient difference at degree \(d-k\), with all preceding leading coefficients equal.
Symmetry gives the corresponding first difference at degree \(k\), so \(2k\le d\), including the case of a sole middle coefficient difference.
Removing \(X^k\) preserves every root of unity and gives the refined degree budget.

Taking the \(p\)-th roots of one primitive \(q\)-th root produces exactly one of order \(q\) and \(p-1\) of order \(pq\) when \(p\nmid q\), and all \(p\) of order \(pq\) otherwise.
As the source runs through its whole orbit these lists partition the corresponding full primitive sets.
The product identity for \(G\) and subadditivity of \(\log^+\) give precisely the coefficients in (3), including at \(q=1\).
At \(p\nmid q\), multiplication of the same absolute values gives \(R_q(G)=R_q(F)R_{pq}(F)\), so the nonzero norm test follows on cancellation of \(R_q(F)\).
A witness \(\eta\) can arise only from \(\eta\) or \(\eta^p\), and its order \(n\) only from \(n\) or \(n/\gcd(n,p)\).
This proves the factor two in both counts.

Among orders up to \(Y\), the surviving primitive orbits have total size at least \(W_Y-D\), and each orbit contains at most \(Y\) points.
Counting coprime pairs gives \(2W_Y-1\), whereas a union bound over common divisors removes fewer than \(3Y^2/4\) pairs.
Thus \(W_Y>Y^2/8\), and both stated choices of \(Y\) have \(D<Y^2/16\), which yields the \(Y/32\) bound.
For the common multiplier one stays on the surviving source orbits and incurs their additional degree loss at most \(\deg C\).

For either squarefree powered polynomial \(H\), put \(B_i=\max(1,|z_i|)\), \(w_i=z_i/B_i^2\).
Each root contributes exactly \(B_i|1-w_i\bar w|\) at \(|w|=1\).
The identity \(|1-\rho v|^2-\rho|1-v|^2=(1-\rho)(1-\rho|v|^2)\) shows that damping all \(d\) factors costs at most \(-d\log\rho/2=1/2\).
Cauchy–Schwarz on the resulting series uses \(\sum_{n\ge1}\rho^n/n=b\).
Expanding its other squared norm gives \(-\sum_{i,l}\log|1-\rho w_i\overline{w_l}|\), whose diagonal contribution is at most \(db\).
For \(i\ne l\), reflection and damping give \(|1-\rho w_i\overline{w_l}|\ge\sqrt{\rho}\,|z_i-z_l|/(B_iB_l)\).
The ordered-pair product of all distances is \(|\operatorname{disc}H|\), while each \(B_i\) appears \(2(d-1)\) times.
These counts give both the discriminant sign and the exact term \(2(d-1)m(H)\).
The resulting radicand is nonnegative, and the calculation requires only that \(H\) have distinct roots, also for reducible \(H\).

On each surviving orbit the nonnegative maximum of the two positive logarithms has mean at least \(t\) and pointwise bound \(U\).
Since \(W>D\) guarantees a surviving orbit, \(U\ge t>T\).
Splitting at \(T\) gives the stated proportion strictly above \(T\), and the product identity transfers such a point to a value of \(F\) strictly above \(T/p\) on the logarithmic scale.
Finally the nonzero integral discriminants and the bound on the two measures give \(U\ll_{p,v}\sqrt d\log(2d)\).
For fixed \(p\) under \(t>0\), \(t\gg_p j+1\), including the case \(p=2\) where \(j\ge1\).
Substitution of \(T=t/2\) and the order budget gives the final lower bound for the number of distinct points.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Primitive orders](../../claims/Yin_C_G0911_v9.md#orders) | Orbit norm, multiplier and ordinary and reciprocal degree budgets. |
| [Finding](#finding) | [Preimages](../../claims/Yin_C_G0911_v9.md#transfer) | Fiber multiplicities, individual witnesses and resultant exception test. |
| [Finding](#finding) | [Small orders](../../claims/Yin_C_G0911_v9.md#small-orders) | Totient count, order bounds and common multiplier. |
| [Finding](#finding) | [Individual sample count](../../claims/Yin_C_G0911_v9.md#point-count) | Full discriminant derivation, strict threshold and bounded-measure consequence. |
| [Finding](#finding) | [Coefficient congruence](../../claims/Yin_C_G0911_v1.md#digits) | Congruence on full powered root lists without a degree-preservation hypothesis. |
| [Finding](#finding) | [Boundary difference](../../claims/Yin_C_G0911_v7.md#difference) | Coefficient gain and power-map product identity. |
| [Finding](#finding) | [Reflected-root energy](../../ledger/Yin_L_G0462_v70.md#energy) | Ordered pairs, damping, discriminant, and hypotheses of the squarefree extension checked directly. |
