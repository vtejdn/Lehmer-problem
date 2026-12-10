---
author: Yin
---

# The global constants from reciprocal seeds in the quartic test

On 2026-12-10T14:48 UTC a reviewer outside the development of G0916 physical version 10 independently examined its reciprocal-infimum section and the mathematical interfaces it uses.
The same reviewer then independently inspected the added final section giving the explicit quartic lift, without participation in its development.
The review was made against the fixed quartic registration text and the registered external dependencies.
The other sections were consulted for their precise inputs and conclusions to this refinement.

<a id="finding"></a>
## Three times the gap at every budget and twice the gap above one half

The bounds in the reviewed section hold for every fixed \(\eta>0\).
For \(0<\theta\le1\) the resulting interval is \(\Lambda\le b(\eta,\theta)\le3\Lambda\).
The upper endpoint improves to \(2\Lambda\) for \(1/2<\theta\le1\).
Neither assertion requires the infimum \(\Lambda\) to be attained.

By additivity of logarithmic Mahler measure and nonnegativity on nonzero integer polynomials, a positive-measure polynomial contributes positive integer content or a positive-measure irreducible factor after zero roots are removed.
Nonunit endpoints or content cost at least \(\log2\), and the only nonzero linear unit roots are torsion.
For monic quadratics of constant term one the positive-measure minimum is bounded below by \(\log((3+\sqrt5)/2)\); for constant term minus one it is bounded below by \(\log((1+\sqrt5)/2)\).
Both exceed the log of the plastic number.
Smyth's result bounds all remaining nonreciprocal irreducible monic units below by the log of the plastic number, in total logarithmic measure.
The degree-ten comparison has a Salem root strictly between one and the plastic number, with its reciprocal and only circle roots otherwise.
Its positive-measure irreducible factor is reciprocal and has degree greater than two.
The excluded classes thus have a common threshold strictly above an actual value in the retained class, so the infimum over reciprocal irreducible units of degree greater than two equals \(\Lambda\).

For each such seed \(L\), the trace polynomial \(S(T(z))=z^{-\deg L/2}L(z)\) has unit leading coefficient, no rational trace root and \(m_T(S)=m(L)\).
The trace-prime and quartic realization interfaces allow \(S(r)=0\bmod p\), \(\bar a=\bar u(T-r)\) and arbitrarily large \(\varphi(N)\), while keeping the prescribed real root configuration and \(0<m(P)<\eta\).
The cubic numerator construction gives an admissible affine test of deficit \(3m(L)\) at each fixed positive \(\theta\), with the prime chosen after the seed and budget.
Taking the infimum proves the first upper bound.

For the second construction \(N>2\) makes \(\Phi_N\) reciprocal of positive even degree.
Its centered Laurent expression is an integral polynomial \(J_N\) in \(T\) by the monic trace recurrence, of exact degree \(g_N=\varphi(N)/2\) and leading coefficient one.
It has zero logarithmic measure, and evaluating its defining identity at the nonzero residue \(w\) of order \(N\) gives \(\bar J_N(r)=0\).
Thus each of the three factors \(S,S,J_N\) is divisible modulo \(p\) by the linear polynomial \(\bar a\).
Lifting the quotient for each factor \(F\) provides \(F=aW_F+pE_F\) with degrees at most \(g_F-1\) for \(W_F\) and \(g_F+1\) for \(E_F\), including linear factors.
After expansion, every product of three terms contains either two copies of \(a\) or two copies of \(p\).
This supplies integral \(U,V\) with \(p^2U+a^2V=S^2J_N\).
The right side is nonzero modulo \(p\) as a polynomial, because both leading coefficients are units, so \(V\ne0\).
Each uncollected factor term has degree at most \(g_F+1\), and removing the common \(a^2\) or scalar \(p^2\) cannot increase degree.
Hence \(\deg_TG+4\le 2g+\varphi(N)/2+7\) for \(g=\deg S\).
For fixed \(\theta>1/2\) the strict budget follows by choosing \(\varphi(N)>(2g+7)/(\theta-1/2)\).
The construction makes no corresponding assertion at \(\theta=1/2\).
Its deficit is the measure of the cleared numerator, namely \(2m_T(S)+m_T(J_N)=2m(L)\).

The lower bound uses the same admissible tests in both ranges.
Clearing \(p^2\) gives a nonzero integer Laurent numerator of positive measure by the primitive-order multiplicity argument under \(\deg_TG+4<\theta\varphi(N)\le\varphi(N)\).
Thus each such deficit is at least \(\Lambda\), even when the resulting infimum of positive deficits is zero.

For the explicit lift, \(r=4\) would give \(w=1\) in \((w-1)^2=0\), excluded by \(N>2\).
Solving \((r-4)u=2\) modulo the odd prime and \(u=0\) modulo four thus gives one class modulo \(4p\) with nonzero reduction modulo \(p\).
Neither endpoint of the interval of length \(4p\) belongs to it, and there is exactly one allowed interior integer.
The multiple-of-four condition gives \(u\le-4p-4\), so \(v=-16p-4u-2\ge14\), \(v\equiv2\pmod4\) and \(v\equiv-ru\pmod p\).
The trace quadratic is positive at zero and equals \(-2\) at four, with positive leading coefficient, giving two distinct roots on the required sides of four.
For the upper one, \(8p+u>0\) makes its excess \(\delta\) satisfy \(p\delta^2\le2\).
The two quartic roots above this trace are positive reciprocals, and \(2(\cosh\mu-1)\ge\mu^2\) gives \(0<\mu\le(2/p)^{1/4}\).
The other trace is strictly inside \((0,4)\) and yields two simple unit-circle roots.
The same parity conditions give the pure leading power after translation modulo two, and \(A(1)=-2\) gives valuation exactly one at two.
Since \(u\ne0\bmod p\), the denominator remains \(p\); the unique exterior conjugate again ensures that every positive power retains degree four.
For each fixed seed and fixed budget, the finitely many resultant exceptions in the prime argument exclude low orders for every residue root over each remaining sufficiently large prime.
The test constructions therefore apply on every sufficiently large prime supporting a trace root and the explicit rate eventually meets any prescribed \(\eta>0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Reciprocal infimum and cyclotomic factor](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | Global restriction to reciprocal seeds, both angular ranges, strict threshold and exact cost of the second numerator. |
| [Finding](#finding) | [Explicit quartic lift](../../claims/Yin_C_G0916_v10.md#endpoint) | Residue and parity classes, endpoints, two trace roots, quantitative measure rate and every sufficiently large supporting prime. |
| [Finding](#finding) | [Quartic test definition](../../claims/Yin_C_G0916_v10.md#encoding) | Admissibility, degree convention and deficit. |
| [Finding](#finding) | [Positive cleared value](../../claims/Yin_C_G0916_v10.md#positivity) | Strict positivity and the lower bound by the global infimum in both ranges. |
| [Finding](#finding) | [Trace-prime interface](../../claims/Yin_C_G0916_v10.md#primes) | Integral reciprocal trace, absence of rational roots and unbounded primitive residue orders. |
| [Finding](#finding) | [Quartic realization](../../claims/Yin_C_G0916_v10.md#quartic) | Simultaneous choice of prime and admissible quartic under the prescribed small-measure cutoff. |
| [Finding](#finding) | [Cubed numerator](../../claims/Yin_C_G0916_v10.md#cube) | Three-factor degree budget, first upper bound and elimination of low-degree or nonunit cases. |
| [Finding](#finding) | [Smyth nonreciprocal bound](../literature/Smy71/Yin_U001.md#smy71-u001) | Absolute product bound at the plastic number, in logarithmic measure after taking logs. |
| [Finding](#finding) | [Smaller reciprocal example](../../claims/Yin_C_G0345_v131.md#minus) | A positive Salem measure strictly below the nonreciprocal threshold. |
| [Finding](#finding) | [Unrestricted affine-test cost](../../claims/Yin_C_G0922_v2.md#cost) | Exact denominator normalization and the measure of a cleared test as its deficit. |
