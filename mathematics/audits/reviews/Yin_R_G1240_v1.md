---
author: Yin
---

# Review of signed arc variances and Salem realizations on primitive cycle spectra

At 2026-12-10T17:24 UTC the reviewer independently examined the fixed three-section candidate for G0905 physical version 7.
The reviewer had previously reviewed other applications of powered angular counts and was not involved in developing the variance identity, this cycle realization or its measure cost.
The review used the candidate text without its development discussion.

<a id="finding"></a>
## The exact variance, simultaneous approximation and cost within the cycle construction

The variance identity, realization and measure assertions hold with the squarefree conductor and the stated prime restrictions.
For \(m=N/p\) the reduced residue lists have \([p]_*\sigma_N=(p-1)\sigma_m\) and the full inverse-image list \(\sigma_N+\sigma_m\), since \(p\) is prime to \(m\).
The additive-constant convention for a centered primitive removes the choice of basepoint through the \(p\)-fold covering.
Consequently the primitive of the signed difference is \(pG_{\sigma_m}(t)-G_{\sigma_m}(pt)\).
This also holds for \(m=1\), with \(\sigma_1\) a single atom at zero.
For a full grid the centered primitive equals \(1/2-\{bt\}\) almost everywhere.
The Fourier series gives covariance \(\gcd(c,e)^2/(12ce)\), counting positive and negative harmonics.
In the squared norm of the Möbius sum each prime dividing \(m\) contributes \(2-2/q\), from the two equal-exponent and two unequal-exponent terms.
Replacing the second argument by \(pt\) divides each covariance by \(p\).
The resulting factor in the variance is \(p^2+1-2=p^2-1\), including \(p=2\) and the empty product.

In the proposed \(N\)-cycle, \(1-w^{N/q}\) removes the frequencies with trivial \(q\)-coordinate and \(1-w^2\) preserves every primitive frequency for \(N>4\).
The signed monomials of the first product have distinct residues because the coordinate modulo each \(q\) uniquely recovers the choice of its factor exponent.
Their squared norm is \(2^k\), and applying \(1-Z^2\) raises it by at most a factor four.
Fourier diagonalization then gives the stated positive-residue resolvent, with total residue \(\|v\|^2\) including both inverse points at each trace.
The monic trace denominator clears every pole, and integral moments give an integral numerator by expansion at infinity.
At \(2,-2\), cancellation of \(4-y_w^2=|1-w^2|^2\) leaves a factor \(2+y_w\) or \(2-y_w\), so both endpoint bounds are at most \(4\cdot2^k\).

The rational factor \(T-a-\ell G(T)\) is strictly increasing and has one simple real zero in each gap and in each exterior interval.
It is negative at both endpoints \(-2,2\) with either specified \(a\), placing the left exterior-interval zero above \(-2\) and the right one above \(2\).
Since \(u>a\), the upper root obeys \(u-a\le4\ell 2^k/(a-2)\).
The positive exterior root in the reciprocal lift is between \(u/2\) and \(u\), giving \(m(P)=k\log2+O_\ell(1)\).
Modulo \(\ell\) the lift is \((z^2+1)\Phi_N\).
Because \(N>4\) is prime to \(\ell\ge5\), these have disjoint simple roots of orders \(4,N\).
An \(\ell\)-part in the conductor of a cyclotomic divisor would impose multiplicity \(\varphi(\ell^e)>1\) on its reduction.
The nonzero residues exclude \(\Phi_N\) from both candidates, and their difference is a nonzero scalar times \(z\Phi_N\), excluding simultaneous divisibility by \(\Phi_4\).
In the surviving candidate, monicity and unit constant term put the exterior pair in the same irreducible factor, and every other factor would be cyclotomic.
The resulting degree \(2+\varphi(N)\) is at least four.
The unique largest-modulus conjugate has a one-element fiber over its positive powers, which proves that all powers preserve degree.

There is a compact trace of the chosen polynomial immediately to the left of each successive pole in the ordered merged list, with the remaining trace above two.
Thus counts of compact angles differ by at most one on an interval within either open semicircle.
There are two additional projected points at zero, giving a uniformly bounded discrepancy on every half-open arc after subtracting twice its length.
The preimage of an arc at \(p\) consists of \(p\) half-open arcs, and their lengths sum to that of the original arc.
Subtracting the original count therefore cancels the uniform term, and centering and taking the \(L^2\) norm gives the asserted additive \(O(p+1)\) error.
This estimate applies simultaneously on the same irreducible polynomial for every \(p\mid N\).

The reviewed revision restricts the upper comparison in the cost section to \(p\in S\).
During the review, the reviewer identified the ambiguity in “all the norms in (3)”, applied the authorized quantifier correction to the candidate and checked the corrected statement.
For an additional prime divisor \(p\) allowed to tend to infinity, the main term in (3) carries \(\sqrt{p^2-1}\).
On the indicated prime sets, for sufficiently large fixed \(k\) the main term is \(\gg_S p2^{k/2}\) and the additive \(O(p+1)\) error cannot give the proposed upper comparison uniformly at such primes.
The simultaneous \(K\)-target uses only \(p\in S\).
At fixed finite \(S\), choose \(\ell\) once outside \(S\) and the additional distinct prime divisors large enough that their reciprocal sum is at most \(1/4\).
The product of their \(1-1/q\) is then bounded below uniformly, and one such prime can tend to infinity with \(k\) fixed, giving unbounded degree.
For \(p\in S\) and large \(k\), the exact norm is comparable to \(2^{k/2}\) with constants depending on \(S\), and the bounded errors in (3) preserve both comparisons.
The root-mean-square over the two arc parameters has the additional factor \(\sqrt2\).
Taking \(k=2\log_2(2+K)+O_S(1)\), rounded up with a sufficiently large fixed addition, attains the required simultaneous lower target throughout a family with \(m(P)\le2\log(2+K)+O_S(1)\).

For the lower cost, support only at primitive frequencies forces zero sum on each coordinate fiber.
Every nonzero fiber requires at least two nonzero slices in that coordinate, and each nonzero slice has the same zero-sum conditions in the remaining coordinates.
Induction therefore gives at least \(2^k\) nonzero entries and squared norm at least \(2^k\) for an integer vector.
The sign of \(T-a-cG(T)\) at \(-2\) gives \(a+2>-cG(-2)\), and every unit of positive spectral mass contributes at least \(1/4\) to \(-G(-2)\).
This yields \(u>a>c2^k/4-2\), hence logarithmic Mahler cost at least \(k\log2-O(1)\) in the specified arrow construction.
The conclusion bounds the cost in that construction and allows the measure to depend on the prescribed arc threshold.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Primitive-orbit variance](../../claims/Yin_C_G0905_v7.md#variance) | Full preimages and pushforwards, centering, covariance factorization, the case \(m=1\) and the constant \(1/12\). |
| [Finding](#finding) | [Salem realization](../../claims/Yin_C_G0905_v7.md#realization) | Fourier support, integrality and endpoint bounds, root placement, cyclotomic exclusion, full-degree powers and signed arc approximation. |
| [Finding](#finding) | [Measure cost](../../claims/Yin_C_G0905_v7.md#cost) | Finite-prime simultaneity, unbounded degree at prescribed size, conversion to the two-parameter RMS and the integer-vector lower cost. |
| [Finding](#finding) | [Cycle resolvent](../../claims/Yin_C_G0904_v236.md#blocks) | Trace poles, Fourier mass and the integral numerator from the resolvent expansion. |
| [Finding](#finding) | [Cyclotomic exclusion by reduction](../../claims/Yin_C_G0904_v236.md#salem) | Reduction mechanism, the difference of two lifts and the criterion with one exterior pair. |
| [Finding](#finding) | [Kronecker's theorem](../literature/Smy08/Yin_U001.md#smy08-u001) | Monic integral factors with unit constant term and only unit-circle roots. |
| [Finding](#finding) | [Arc variance identity](../../claims/Yin_C_G0911_v16.md#counts) | The factor of two in the squared norm for root counts over starting angle and arc length. |
