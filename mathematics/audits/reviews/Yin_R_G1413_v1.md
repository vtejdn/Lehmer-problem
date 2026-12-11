---
author: Yin
---

# Review of local tests for sparse power quotients

<a id="finding"></a>
## Prime-power detection with arbitrary coefficients

At 2026-12-11 08:41 UTC an agent for Yin independently examined the proposed G0147 v159 and its mathematical dependencies at the interfaces used.
The reviewer received the candidate and assignment without proof-development discussion, author explanations or a prior finding on this candidate and did not develop the proof.
The classification at each prime power, the bounds for a fixed exponent menu and the conclusions for sequences of positive measures tending to zero hold with the total term budget in the statement.

A primitive integral normalization of a rational kernel vector retains a nonzero coordinate modulo every prime, and reduction can only decrease its number of terms.
For the converse reduction to finitely many matrices, distinct interval components have disjoint possible output positions, so the component containing a unit coordinate supplies its own relation.
Reduction of this component modulo \(\ell\) is nonzero on both sides since the reduced coefficient ring is then a field and \(P,Q\) remain monic.
In the original ring the signed constant units and the leading units force coincident minimum exponents and coincident maximum exponents even when the participating endpoint coefficients reduce to zero modulo \(\ell\).
A connected component of at most \(k\) vertices has exponent span at most \((k-1)d\).
Positive span uses four marked end positions, leaving at most \(k-4\) adjustable positions in addition to the span itself.
For \(k=2,3\) only the common single position is possible.
Allowing zeros in a listed vector includes every smaller support and creates no witness beyond the term budget.

For a full-column-rank matrix the unimodular changes of bases preserve the condition that the vector is nonzero modulo \(\ell\).
In Smith coordinates a unit at position \(j\) requires the \(j\)-th invariant factor to vanish modulo \(\ell^e\), and this implies the same of the last invariant factor by divisibility.
Conversely the last standard basis vector works whenever this factor vanishes.
The gcd of the maximal minors is the product of the invariant factors and is nonzero, so the last one divides every nonzero maximal minor.
A minor with \(r\le k\) columns has determinant of modulus at most \((\sqrt r H)^r\) by Hadamard.
The largest valuation across support pairs is the last passing precision at a prime, and summing the logarithmic bounds over all pairs bounds the logarithm of their least common multiple.
Taking another least common multiple over a finite menu permits a different witness at each prime and each precision.

For a squarefree \(S\), expanding the last \(h\) evaluation rows at \(z\) and dividing by their Vandermonde yields the derivative rows with the factors \(1/j!\).
The remaining determinant has modulus \(\sqrt{|\operatorname{disc} S|}\,|S(z)|^h\), including when \(z\) is a root.
The nonzero integer discriminant, the \(n\) root row norms and the \(h\) derivative row norms give the stated bound by Hadamard.
After division by \(h=\lceil\sqrt n\rceil\), the binomial terms contribute at most \((h-1)\log(n+h)/2\), and the root measure term is \((n+h-1)\log M(S)/h\).
Cauchy's formula then bounds every coefficient.
For the full powered-root polynomial, Galois transitivity gives the same multiplicity \(a\) at each powered value, and separability of \(P\) gives \(a\le p\).
Taking the \(a\)-th power of the squarefree circle bound and using \(a\,m(S)=p\,m(P)\) gives the asserted subexponential height for fixed \(p\) and a fixed measure ceiling.
The elementary coefficient bound from all \(d\) roots is also valid when \(p\) varies.

The absolute height of any conjugate of a nontorsion unit is positive and is multiplied by \(p\) on powering.
Thus \(P\) and \(Q\) have no common zero.
A rational witness would force its nonzero denominator polynomial to vanish at a root of \(P\), with span at most \((k-1)d\).
The effective-support lower bound for such rational annihilators tends to infinity with \(m(P)\to0\), whereas its effective support is at most its term count.
This excludes rational witnesses without any coefficient-height hypothesis on them.
Bounded-degree monic polynomials of bounded measure have bounded integer coefficients, so the degrees on this sequence diverge.
The local integer bound and the powered coefficient estimate give the displayed scale for \(\log N\) on every fixed finite menu.
The exceptional primes in \((X,2X]\) have total logarithmic weight at most \(\log N\), while the prime number theorem gives total weight asymptotic to \(X\) and every weight there is between \(\log X\) and \(\log(2X)\).
This proves the proportion estimate and its contraposition when a positive fraction passes throughout a bounded-measure sequence.
The single-prime obstruction uses only the determinant bound and the height estimate, so it requires no lower bound on the number of passing primes.

In characteristic \(\ell\), Frobenius permutes the roots of the reduction with their multiplicities, which proves equality of the two monic polynomials for \(p=\ell\).
For arbitrary modulus the companion matrix is invertible by the unit constant term, and the characteristic polynomial of its \(p\)-th power is the full powered-root polynomial even after reduction.
One exponent congruent to one modulo the matrix order for the least common multiple of the prescribed moduli works at all of them.
These local statements allow an unbounded set of exponents.
The review checks the established short-annihilator bound and the prime number theorem at their specified interfaces, without a new inspection of their source proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prime-power tests](../../claims/Yin_C_G0147_v159.md#tests) | Rational pass, exact maximal precisions, computable exceptional integer, global bound, single-prime bound and finite exponent menus. |
| [Finding](#finding) | [Compression and Smith form](../../claims/Yin_C_G0147_v159.md#compression) | Laurent shifts, components, zero divisors and unit coordinates, forced common endpoints, count, Smith criterion and maximal minor bounds. |
| [Finding](#finding) | [Coefficient height](../../claims/Yin_C_G0147_v159.md#height) | Confluent determinant, squarefree discriminant, derivative row bounds, Cauchy estimate and full multiplicities in a powered minimum. |
| [Finding](#finding) | [Prime intervals](../../claims/Yin_C_G0147_v159.md#gap) | Rational failure along shrinking positive measure sequences, dyadic density, single-prime obstruction and variable-exponent examples. |
| [Finding](#finding) | [Short rational annihilators](../../claims/Yin_C_G0092_v1.md#angular-short-annihilator-effective-support) | Arbitrary rational coefficients, bounded term count, original degree and span at most a fixed multiple of that degree. |
| [Finding](#finding) | [Prime number theorem](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Theorem 4 of the inspected notes at modulus one, giving the weighted prime asymptotic in a dyadic interval. |
| [Finding](#finding) | [Absolute and total height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Normalized height formula, conjugation invariance, behavior under a positive integral power and coefficient finiteness for bounded degree and measure. |
