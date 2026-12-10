---
author: Yin
---

# Lifted trace zeros and the angular charge for a quartic

On 2026-12-10T15:13 UTC a reviewer outside the development of G0922 physical version 5 checked its complete four-section candidate, its fixed quartic interfaces and the two integral examples.
The reviewer had examined parts of the preceding quartic work and independently constructed the two affine representations from the data in this version.

<a id="finding"></a>
## The least charge and the two squared observations hold with their stated budgets

In the coefficient ring modulo \(p^s\), translation to the simple Hensel lift writes \(a=(T-\gamma)(B+p(T-\gamma))\), where \(B\) is a unit.
The geometric inverse of the second factor exists because its nonconstant part has nilpotent coefficients.
The monic power of the first factor gives precisely the first \(s\) Taylor coefficient tests, including the case where ordinary derivatives would lose information modulo \(p^s\).
For a monic numerator of degree \(n\), reduction keeps its degree and divisibility forces \(n\ge s\).
Multiplication by the monic divisor is injective and the unit factor is invertible, so there is exactly one residue for \(V\).
The coefficient at index \(j\) of the negative binomial inverse in the translated variable has valuation \(j+v_p\binom{s+j-1}{j}\).
The top surviving term, indexed by \(t\), survives multiplication by the monic quotient of degree \(n-s\).
Taking coefficient representatives gives the minimum \(\deg V=n-s+t\), and every integral lift satisfies \(2s+\deg V>n\).
This forces \(\deg U=2s+\deg V\), hence the least charge is \(n+3s+t\).
At \(p>2s-2\) the central binomial coefficient at \(j=s-1\) is prime to \(p\), including \(s=1\), and at \(s=2\) every odd prime gives \(n+7\).

The angular budget implies the strict degree bound \(2D<\theta s\varphi(N)\).
Frobenius either fixes or interchanges the two distinct inverse roots, giving \(N\mid p\pm1\) in the respective cases.
At sufficiently large \(p\), a dilation divisible by \(p\) would cost at least \(dp>\theta s(p+1)\) when \(d>\theta s\).
For the other dilations, excluding the finite discriminant support of the fixed seed ensures that either sign gives at most one seed zero at \(w\).
Each unit of vanishing supplied by cyclotomic factors at \(w\) costs at least \(\varphi(N)\) degrees, since the same order is supplied at every primitive residue.
This excludes a single dilated seed under \(\theta s\le s-1\) and gives the stated ceiling and multiple-copy bound when each contributing copy is simple there.
At every excluded prime the positive exterior trace displacement satisfies \(4p\delta>|a(4)|\ge1\), so a single positive cutoff in monic measure removes the finitely many exceptions.
This argument controls the stated factorizations. A different integer polynomial having the same measure need not share those factors.

At an odd supporting prime with \(r\) simple for \(S\), the two trace factors vanish at \(\gamma\) modulo \(p\), so their products automatically meet the value test modulo \(p^2\).
For the derivative of the product, simple Taylor expansion gives the unit multiples of \(2(\gamma-\sigma)\) and \(2\gamma-\sigma-\rho\) displayed in the claim.
Multiplication by an integral factor nonzero at \(r\) preserves the two tests in both directions by the product rule.
For a single undilated seed, all cyclotomic factors together must supply exactly one of the required zeros whenever the strict budget is met.
Higher \(p\)-power conductors supply at least \(p-1\ge2\) there, so that contribution must be one copy of \(\Phi_N\).
The remaining reciprocal even-degree factor centers to an integral trace polynomial and is a unit at \(r\).
For the norm-one residue as well as for the split case, a lift \(y\) solving the trace equation satisfies \(y^{pN}=1\bmod p^2\).
Since the other factors of \(Y^N-1\) are units at \(y^p\), its trace is the simple lift for \(J_N\), giving \(\rho=2+D_p(r-2)\bmod p^2\).

I independently tested primality by trial division and used the linear Dickson recurrence at every order quotient.
At 2437 the values at indices \((406,203,58,14)\) are \((2,2435,1022,272)\), and at 1549 the indices \((775,155,25)\) give \((2,529,440)\).
The exact Hensel triples \((\sigma,\rho,\gamma)\) are \((1577750,2550113,1577750)\) and \((466222,438340,452281)\).
I also formed each cyclotomic trace polynomial from the centered coefficients of \(\Phi_N\), divided the selected numerator by \((T-\gamma)^2\) modulo \(p^2\), multiplied by the finite inverse and checked coefficientwise that \(C-a^2V\) is divisible by \(p^2\).
The resulting exact degree triples \((\deg C,\deg V,\deg U)\) are \((10,9,13)\) and \((305,304,308)\).
Thus the charges are \(17<168/5\) and \(312<360\), and the two deficits are respectively \(2m(L)\) and \(m(L)\) by the product formula for Mahler measure and the zero measure of \(\Phi_{775}\).
Both quartic numerators have the four nonleading translated coefficients even and constant coefficient two modulo four, hence are Eisenstein at two after translation.
Their exterior displacements satisfy \(7720\delta<10\) and \(3896\delta<46\) respectively, and \(m(P)^2\le2(\cosh m(P)-1)=\delta\).
The simple interior pair and unique exterior root give the required full degree under powering by Galois transitivity.
The two examples establish individual attainments. Unbounded supply of the lifted coincidences and equality of the squared infimum with the Lehmer infimum remain open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Affine realization](../../claims/Yin_C_G0922_v5.md#jets) | Integral lifting, uniqueness modulo the prime power and sharp angular charge for monic numerators. |
| [Finding](#finding) | [Dilated seeds](../../claims/Yin_C_G0922_v5.md#budget) | Large-prime uniformity, repeated cyclotomic factors, both dilation signs and exclusion of finitely many primes at small measure. |
| [Finding](#finding) | [Midpoint](../../claims/Yin_C_G0922_v5.md#midpoint) | Both square tests, residual centered units, Dickson computation of the cyclotomic lift and sufficiency for the minimal numerator. |
| [Finding](#finding) | [Two exact examples](../../claims/Yin_C_G0922_v5.md#examples) | Exact orders, Hensel lifts, affine degrees, charges, quartic root pattern, irreducibility and individual deficits. |
| [Finding](#finding) | [Quartic domain](../../claims/Yin_C_G0916_v10.md#encoding) | Prime denominator, real root pattern and residue order. |
| [Finding](#finding) | [Cyclotomic reduction](../../claims/Yin_C_G0916_v10.md#positivity) | Conductors and equal multiplicities on primitive residue roots. |
| [Finding](#finding) | [Signed power tests](../../claims/Yin_C_G0922_v4.md#spectrum) | Deficit normalization and strict relative charge. |
| [Finding](#finding) | [Generic product](../../claims/Yin_C_G0922_v4.md#product) | Baseline multiplicities for comparison at the two budgets. |
| [Finding](#finding) | [Lehmer seed](../../claims/Yin_C_G0922_v4.md#example) | The degree-ten reciprocal polynomial and its degree-five trace. |
