---
author: Yin
---

# Review of the density forced by simultaneous prime-multiple inequalities

On 2026-12-10T20:26 UTC I independently reviewed the three sections of the completed G0147 version 30 text.
I previously reviewed the single-prime conductor inequality used as input.
I did not develop the matching, the density bounds, or the multivariate choice of power in this version.
I computed the finite matching certificate independently from new bipartite matrices for each prefix.

<a id="finding"></a>
## The matching constants, the certificate and the fixed-interval consequence

For finite \(S\), stripping all \(S\)-primes from an integer leaves a uniquely determined \(b\), which is unchanged along each edge.
Within the fixed-\(b\) part of the truncated graph every vertex is connected to \(b\) by successively deleting \(S\)-primes.
This establishes the component decomposition including components of size one.
Adding a single new smooth vertex changes its matching number by zero or one, since deleting the new vertex costs at most one edge.
Summing these increments against the number of possible \(S\)-free cofactors gives the asserted finite identity for \(m_S(N)\).
Finite inclusion-exclusion gives \(A_S(x)=q_S x+O_S(1)\), and the integrable majorant for the normalized terms is \(1/h\) summed over the smooth \(h\), of total \(1/q_S\).
This proves (1) by dominated convergence with the stated positive-series truncation error.
Every edge with multiplier at least the cutoff prime \(P\) in a matching has its own distinct lower endpoint at most \(N/P\).
After deleting those edges one obtains a matching using just the primes below \(P\).
The two resulting limits bound the limsup and liminf for unrestricted primes within \(1/P\), while the finite-prime densities are increasing under inclusion.
This gives both existence and the stated supremum and error.

The parity of the total number of prime factors changes along every edge.
The alternating search from unmatched vertices in the first color cannot reach an unmatched vertex in the other color for a maximum matching.
A reached matched vertex and its matched partner are reached together, and no edge goes from a reached first-color vertex to an unreached second-color vertex.
The prescribed cover therefore contains one endpoint per matched edge and no unmatched vertices.
A disjoint matching also gives a lower bound on every cover, establishing the finite equality and its limited sharpness for the abstract endpoint premise.

For the upper estimate, in \((N/2,N]\) the integers with no prime factor below 59 have no upper neighbors.
Every possible lower partner is at most \(N/59\).
There are \(Nq_S/2+O_S(1)\) such integers, so at most \(N/59\) of them can be matched.
I independently obtained \(q_S=6421059993600/47183480978717\) for the primes through 53 and the exact upper ratio \(1320793794455910/2783825377744303=0.4744528177001\ldots\).

For the lower estimate I enumerated the 82 integers through 864 supported on \(2,3,5\).
For each of the 82 prefixes, I reconstructed its bipartite adjacency matrix from the test that the ratio of the larger integer to the smaller belongs to \(\{2,3,5\}\).
Computing a maximum matching for each prefix by the Hopcroft–Karp algorithm gave exactly the 41 listed positive increments, the last at 864.
Their reciprocal sum multiplied by \(4/15\) was \(972169/2430000\), exceeding \(2/5\) by \(169/2430000\).
The supplied incremental pseudocode gives the same test because a newly possible augmenting path must use the new unmatched vertex as an endpoint, as follows from symmetric difference.
The visited set on its color prevents retracing a matched edge, and assignments on a successful search reverse the full alternating path.
The terms omitted above 864 are nonnegative.

At a fixed \(p\), the cyclotomic difference budget in G0147 version 23 excludes only \(O(\sqrt d)\) possible lower endpoints in a matching, independent of \(a\).
On each surviving edge the coefficients in the positive-mean inequality are nonnegative and sum to \(p+1\).
Thus some endpoint reaches at least \(J_S(a)\), and those selected endpoints are distinct across all surviving edges.
The harmonic resultant estimate and the conversion to natural counting in the same source delete \(O(N/\sqrt\omega)\) more vertices, uniformly for fixed bounds on \(a\mu\) and fixed \(L\).
The remaining high vertices have both one-sided means at least \(J_S(a)-\omega\).

Under failure of the gap, the fixed descent gives reciprocal units with degree preserved under every power, so identifying the full powered polynomial with the minimum of the power retains the original degree and cutoff.
For fixed \(S\ne\varnothing\), the weighted floor exponents defining \(b_i\) yield \(\log b_i\le u_i-\log u_i\), since the coefficients \((p+1)/W_S\) sum to one.
This gives \(0\le t-a_i\mu_i<b_i\mu_i\le1/u_i\) eventually, also when the final division is exact.
For each \(p\in S\) the valuation of \(a_i\) is at least the corresponding floor in \(b_i\), and adding one before multiplying by \(\log p\) absorbs the downward rounding.
Hence \(J_S(a_i)\ge(u_i-\log u_i)/W_S-\log2\).
At the chosen \(N_i\), the fixed-\(S\) collision cost is \(o(N_i)\), and \(\omega=\sqrt{u_i}\) removes another \(o(N_i)\) while costing only \(o(u_i)\) in amplitude.
This proves (4) with \(W_{\{2,3,5\}}=13\).

For every prescribed \(g(u)=o(u)\), each fixed finite \(S_j\) eventually gives amplitude exceeding \(g(u_i)\) and density at least \(\kappa_{S_j}-1/j\).
Increasing \(j\) along sufficiently late successive tails preserves both bounds as well as convergence of the measures to \(t\).
The powers in this diagonal conclusion can depend on \(g,t,L\).
With \(g(u)=\sqrt u\) the high set is eventually disjoint from the set where the smaller part is at most a fixed \(C\).
For \(t\) interior to the tested interval the positive surplus \(\eta\) would make their combined count exceed \(N\).
Replacing \(\kappa\) by the certified finite lower bound gives the stated stronger sufficient assumption on the fraction of low conductors.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Matching and covering constants](../../claims/Yin_C_G0147_v30.md#constant) | Component identity, dominated convergence, prime and smooth cutoffs, finite cover equality and graph-theoretic sharpness. |
| [Finding](#finding) | [Finite certificate and upper obstruction](../../claims/Yin_C_G0147_v30.md#bounds) | Top-interval unmatched vertices, both exact fractions, independent recalculation of each of the 82 prefix matchings and all 41 positive increments. |
| [Finding](#finding) | [Application to the fixed interval](../../claims/Yin_C_G0147_v30.md#conductors) | Exception costs for all chosen primes, floor valuations, both signs, the diagonal choice and the strict density surplus. |
| [Finding](#finding) | [Prime-edge inequality](../../claims/Yin_C_G0147_v23.md#edge) | A single powered polynomial at adjacent conductors, coefficients totaling \(p+1\), and the exceptional lower-endpoint degree budget. |
| [Finding](#finding) | [Exceptional count and negative part](../../claims/Yin_C_G0147_v23.md#density) | Conversion to an \(O(\sqrt d)\) exceptional count and signed-mean cost in the critical window. |
| [Finding](#finding) | [Unit and power-degree descent](../../claims/Yin_C_G0911_v1.md#digits) | Conditional small reciprocal units with all powers of the original degree and linear scaling of the total measure. |
