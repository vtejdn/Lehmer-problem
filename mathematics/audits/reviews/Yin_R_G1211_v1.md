---
author: Yin
---

# Review of prescribed depths and the first substitution-prime jump

On 2026-12-10T15:12 UTC a reviewer outside the development of the present proof independently checked the complete prepared text for G0923 physical version 5.
The inputs were its three sections and the mathematical interfaces identified below.
The reviewer had previously inspected an earlier fractional-completion argument.
No development discussion, exploration notes or prior review findings for the present proof were supplied or consulted.

<a id="finding"></a>
## A fixed seed can be observed before and at its first power collision

The four infima equal the absolute Lehmer infimum for each of the stated profiles, and the two consecutive limiting rates hold with full root multiplicities.
The degree and the prime need not be selected uniformly over all seeds.

For an odd prime \(\ell\), reducibility over \(K=\mathbb Q(\alpha)\) of \(X^\ell-\alpha\) supplies a root of extension degree \(t<\ell\).
The \(\ell\)-th power of its norm is \(\alpha^t\).
Taking integer exponents in a Bézout relation between \(t\) and \(\ell\) puts an \(\ell\)-th root of \(\alpha\) in \(K\), since \(\alpha\ne0\).
Such a root and its inverse are integral, and its height is \(h(\alpha)/\ell>0\).
In a fixed degree bound, bounded height bounds the Mahler measure and all coefficients of its monic minimum by elementary symmetric estimates.
There can therefore be only finitely many exceptional primes, since their candidate heights are distinct.
At every other prime the tower has degree \(\ell d\); \(P(z^\ell)\) is its monic irreducible polynomial, remains reciprocal, and retains the seed measure.

For \(n\) coprime to \(\ell\) each full fiber above a root of \(P\) maps, with labels, onto the full fiber above its \(n\)-th power.
For \(n=\ell t\) the entire fiber maps to that root's \(t\)-th power with multiplicity \(\ell\).
These facts give both polynomial identities including coinciding images from different seed roots.
When \(n<\ell\) the only inner coefficients occur at indices \(\ell i\); oddness ensures \((-1)^{\ell i}=(-1)^i\) in the conversion to exterior traces.
Through \(k<\ell\) each surviving trace list thus gives the identical integer Euler target to the seed, and the other coordinates have the zero target.
Both nonnegative minimizations allow the zero completion, their feasible variables and costs depend only on the target and depth, and the two constant endpoint contributions remain unchanged.
This proves exact invariance for the entire exterior statistics, irrespective of the much higher degrees of some exterior polynomials.

For a real reciprocal polynomial \(A=Q_{[k]}\) of degree \(D\), the coefficient \([z^D]A^2=\sum_i A_i A_{D-i}=\sum_i A_i^2\).
The complete powered roots remain inverse-paired, with constant coefficient one.
Jensen and the fractional trace bound at each \(n\le k\) give the lower bound \(e^{k m(Q)}\) for all four statistics when the single coefficient is square-rooted, as well as domination of every powered norm by the fractional exterior statistic.
For each fixed positive-measure seed, the upper estimate for the integer statistic has fixed factor \(2^{d+1}\) and polynomial-logarithmic overhead in \(k\).
Consequently normalization by \(k\) in the log removes all overhead on every diverging sequence \(k<\ell\).
The assumptions on \(f\) yield \(f(\ell d)\to\infty\) and \(f(\ell d)/\ell\to0\) with \(d\) fixed.
Thus the lower infimum bound follows for each tested seed and the reverse bound follows by approximation, first choosing the seed and then an arbitrarily large allowed prime.
The cited restriction to reciprocal irreducible units of degree greater than two preserves the absolute infimum.

At \(k=\ell-1\) exactly the same squeeze applies.
At \(k=\ell\), the new powered norm is \(\|P\|_{2\ell}^{\ell}\), whose \(\ell\)-th root tends to the continuous boundary supremum.
All preceding norms have upper bound \(2^d e^{(\ell-1)m(P)}\), with strictly smaller exponential rate since the nonzero degree-frequency coefficient of \(|P|^2\) rules out constant modulus.
The upper aggregate bound is degree independent and costs only a polynomial factor here.
The lower trace estimate for the fractional statistic applies simultaneously to each powered norm, so both completions share the new rate.
For seeds with measure tending to zero, the bound \(\|P\|_\infty\ge\sqrt2\) allows each prime to be taken sufficiently large for both adjacent estimates, giving a uniform positive lower bound after the jump.
The assertion leaves the powered degree free to drop at the substitution prime.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Prescribed depth](../../claims/Yin_C_G0923_v5.md#depth) | All four infima, full-power coefficient identity and profiles without monotonicity. |
| [Finding](#finding) | [Substitution](../../claims/Yin_C_G0923_v5.md#substitution) | Irreducibility, sparse coefficients, both exact completion identities and the seedwise limit. |
| [Finding](#finding) | [First collision](../../claims/Yin_C_G0923_v5.md#jump) | Two consecutive rates, strict separation and diagonal selection along shrinking seeds. |
| [Finding](#finding) | [Euler targets](../../claims/Yin_C_G0923_v1.md#completion) | Trace determination and vanishing cost of the zero target. |
| [Finding](#finding) | [Exterior completion](../../claims/Yin_C_G0923_v1.md#exterior) | Exterior signs, two endpoints and the upper bound with fixed seed degree. |
| [Finding](#finding) | [Completion programs](../../claims/Yin_C_G0923_v2.md#dual) | Identical targets, conductor lists and costs for integral and fractional programs. |
| [Finding](#finding) | [Prime substitutions](../../claims/Yin_C_G0923_v2.md#blocks) | Prime substitution context; the arbitrary-seed irreducibility was independently verified above. |
| [Finding](#finding) | [Aggregate upper bound](../../claims/Yin_C_G0923_v3.md#aggregate) | Degree-independent polynomial overhead at the jump. |
| [Finding](#finding) | [Fractional trace inequality](../../claims/Yin_C_G0923_v3.md#fractional) | Simultaneous domination of the powered coefficient norms and comparison to the integer statistic. |
| [Finding](#finding) | [Reciprocal infimum](../../claims/Yin_C_G0916_v10.md#reciprocal-gap) | The absolute infimum ranges over the seed class used here. |
