---
author: Yin
---

# Degrees of the exterior factors in a type IV Salem witness

<a id="finding"></a>
## Both input factors satisfy the stated bounds

An agent outside the development of the proof independently reviewed the four sections of version 4 for Yin at 2026-12-10T10:38 UTC.
The reviewer received the fixed claim and the assignment, with access to the cited inputs and without development discussion, author explanations or earlier judgments on this claim.

The type IV hypotheses give two monic integral inputs, each with unit constant term, one simple positive exterior root \(r\), its inverse and the remaining roots on the circle.
For either choice \(J\), every irreducible factor other than the factor \(H\) of \(r\) is monic with all roots in the closed unit disk and nonzero constant term.
Kronecker's theorem makes these factors cyclotomic, so \(H\) contains the inverse root as well and has exactly \(k-2\) circle roots, where \(k=\deg H\).
The cleared output is monic of degree \(\deg J+1\) with unit constant term.
The exterior simplicity result leaves precisely one copy of each of \(\tau,\tau^{-1}\) outside its circle-root list.
If \(J=CH\), subtracting the full power sums of \(C\) from those of the output leaves \(e^{j\mu}+e^{-j\mu}+s_j+\delta_j\) at frequency \(j\).
Interlacing on the two open semicircles pairs roots in disjoint intervals with only a bounded number of endpoints and unpaired roots, counting multiplicity.
The centered signed discrepancy for the two complete circle lists is therefore bounded, and the signed Parseval estimate gives \(\sum|\delta_j/j|^2=O(1)\) for each input.

The constant-one reversals of the two monic integer polynomials have integral formal Euler exponents, making the Möbius transform of the difference of their power sums integral.
On the larger branch \(\mu T=\log(T/2)\), one has \(T\asymp\mu^{-1}\log(1/\mu)\).
The full interval has \(L=(5\mu)^{-1}+O(1)\) integers and lies in \([T/2,2T]\) for small \(\mu\).
There \(e^{\mu n}/n=\tfrac12 e^{\mu(n-T)}T/n\) stays in \([2/5,3/5]\), while the inverse exponential and all proper divisors contribute \(o(1)\) to the normalized transform.
In particular the proper divisor \(n/2\) costs \(O(n^{-1/2})\), and the others cost \(O(n^{-1/6})\) in total.
The short-interval operator factor \(1+(L/T)\log(2T)\) is bounded, so only \(O(1)\) indices have \(|U_n(\delta)|>1/12\).
The distance of the exterior transform from the integers is at least \(1/3\), yielding \(|U_n(s)|\ge1/4\) at the remaining indices.
The union of the two exceptional sets still has bounded size.
At modulus one the prime-counting estimate at the two endpoints gives a main term of order \(T/\log^2T\) and error \(O(T/\log^4T)\).
A remaining prime \(p\asymp T\) therefore gives \(p/4\le |s_p-s_1|\le2(k-2)\), establishing the radius-independent lower bound for each \(k\).

Counting multiples in the interval gives an average \(O(\log T)\) for the divisor count and \(O(1)\) for \(\sigma_1(n)/n=\sum_{j\mid n}1/j\).
The error terms \(O(\sqrt T)\) in the first total and \(O(\log T)\) in the second are absorbed since \(L\asymp T/\log T\).
Two sufficiently large fixed thresholds retain a positive proportion of the rows after the Euler exceptions are removed.
In the absolute row sum of \(VV^*\), a column \(j\mid n\) contributes at most \(O(T^{-2})j(L/j+1)\).
Thus on the retained rows the operator norm of \(VV^*\) is \(O((L\log T+T)/T^2)=O(1/T)\).
The vector \(s_j/\sqrt j\) maps to \(U_n(s)\), giving energy at least a constant times \(TL\asymp\mu^{-2}\log(1/\mu)\).

The discriminant calculation uses the separable monic integer polynomial \(H\) itself.
The ordered circle-circle product is the corresponding discriminant contribution, and the remaining squared differences have product at most \(r^2[4(r+1)^2]^{k-2}\).
As \(|\operatorname{disc}H|\ge1\), the negative logarithm of the circle-circle product is \(O(k(1+\log r))\) from above.
The diagonal summands in the smoothed energy cost \(O(k\log D)\).
The off-diagonal smoothing costs \(O(k^2/D)\) by \(|1-\rho z\bar w|^2\ge\rho |z-w|^2\).
The choice \(D=\max(k,2T)\) makes this \(O(k)\) and gives weight at least \(e^{-1}\) to every frequency used in the lower bound.
For \(k\ge\mu^{-2}\) the radius-weighted degree bound is immediate.
For \(k<\mu^{-2}\), \(\log D=O(\log(1/\mu))\), and division by \(\log(1/\mu)\) gives the first bound of (1).
If \(r\le\mu^{-b}\), its multiplying factor is at most \(1+b\).
All bounds apply to each actual exterior factor irrespective of the cyclotomic degrees.
The McKee–Smyth classification and the prime number theorem were used at their recorded statement scopes.
The estimates leave the existence of a shrinking Salem sequence open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Degree statement](../../claims/Yin_C_G0914_v4.md#degree) | Both exterior factors, radius dependence, absolute constants and fixed-\(b\) conclusion. |
| [Finding](#finding) | [Euler constraints on one core](../../claims/Yin_C_G0914_v4.md#core-moments) | Factorization, signed circle comparison, short interval, bounded exceptions and prime test. |
| [Finding](#finding) | [Weighted compact energy](../../claims/Yin_C_G0914_v4.md#weighted) | Retained row density, divisor sums, Gram norm and the order \(TL\). |
| [Finding](#finding) | [Discriminant and degree](../../claims/Yin_C_G0914_v4.md#upper) | Ordered circle products, off-circle cost, smoothing and both ranges of \(k\). |
| [Finding](#finding) | [Type IV hypotheses](../literature/MS12b/Yin_U002.md#ms12b-u002) | Type 2 SS input signatures, multiplicities and Salem output in Theorem 7.3. |
| [Finding](#finding) | [Exterior simplicity](../../claims/Yin_C_G0904_v189.md#poles) | Simplicity of the unique exterior Salem solution of the cleared equation. |
| [Finding](#finding) | [Earlier radius restriction](../../claims/Yin_C_G0901_v575.md#radii) | Comparison with the fixed lower bound for both input radii. |
| [Finding](#finding) | [Earlier endpoint obstruction](../../claims/Yin_C_G0904_v189.md#endpoint) | Comparison with the earlier constraints on endpoint values and compact poles. |
| [Finding](#finding) | [Semicircle pairing](../../claims/Yin_C_G0901_v575.md#circle) | Complete lists, endpoints and uniformly bounded centered arc discrepancy. |
| [Finding](#finding) | [Signed circle energy](../../claims/Yin_C_G0901_v574.md#gaps) | Fourier energy of the centered difference of the two circle counts. |
| [Finding](#finding) | [Integral Euler exponents](../../claims/Yin_C_G0904_v176.md#integrality) | Möbius transform of the power sums of a monic integral polynomial. |
| [Finding](#finding) | [Exterior crossing](../../claims/Yin_C_G0904_v176.md#crossing) | Larger solution, interval width, proper divisors and distance from the integers. |
| [Finding](#finding) | [Divisor operator](../../claims/Yin_C_G0904_v176.md#operator) | Uniform operator bound for the signed circle error over this interval. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Absolute prime-counting error at the two endpoints for modulus one. |
| [Finding](#finding) | [Smoothed discriminant energy](../../claims/Yin_C_G0901_v320.md#center) | Pairwise radial inequality and logarithmic expansion, applied here to compact roots. |
