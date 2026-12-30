---
author: Yin
---
# Intersecting sum classes and the logarithmic size of the disjoint count

<a id="finding"></a>
## Independent check of both constructions

At 2026-12-30T01:08 UTC an isolated agent for Yin, outside proof development, checked the full statement and argument of [version 6](../../claims/Yin_C_G0990_v6.md#statement) at SHA-256 `66BDBABF0A616D78C2FAAFE7CE18DB18B05600E381F501053620C709D6199F88`.
The agent formed and reported initial findings from the fixed text before checking the comparisons with version 5 and the proceedings source.
No prior verdict, strategy, draft or development discussion entered the review.

Both assertions hold for every fixed integer \(r\ge2\) as \(q\) tends to infinity through integers.
In particular, the same classes work throughout \(8h/q<\delta<1\), for every sequence of maximizing choices.
The proof is self-contained and has no pending mathematical inputs.
It treats general positive integer weights and gives no conclusion for a prescribed sequence of powers of an algebraic unit or for Task completion.

### Single sum classes

Common translation preserves comparisons at equal length, and the bound on the base prevents carries for every subset after translation.
The first coordinate in each row forces either the ordinary choice or the entire row including the marker.
In both constructions the length excess over the ordinary choices is exactly the cost of one entire row.
Each member therefore meets every other member.
For repeated weights a forced row costs \(1/n=q^{-q-1}\), enough for all \(q+1\) specified points.
Without a forced row the correction to \(q^{-s}\) is \(1+s(q-1)/n\le 2^s\).

For the distinct weights, the central mass \(d_j\) is the squared norm of \(p_j\), whose support has at most \(jq\) points for \(j\ge1\).
Symmetry on the half-integer lattice gives \(d_j=\langle p_{j-1},p_{j+1}\rangle\), so Cauchy–Schwarz makes the ratios \(d_{j+1}/d_j\) nondecreasing from \(d_2/d_1\ge1/2\).
For \(u-s\ge2\) at most \(\lceil s/2\rceil\) ratio steps suffice after bounding the odd convolution by the previous even maximum.
For one remaining draw the maximum is \(d_1\), and for none \(2^u d_{u/2}\ge 2^{u+1}/(uq)\ge1\).
The loss from repeated draws is at most \(\binom u2/q^2=o(d_{u/2})\) uniformly because a draw outside any specified equal pair is available and \(u^3/q=o(1)\).
The surviving probability is at least \(1/(uq)\), with \(u!\) equiprobable orderings per set.
Conditioning the inclusion bound for at most \(u^s\) assignments costs at most a factor two relative to \(d_{u/2}\), giving \((4u/q)^s\) for \(1\le s\le u\).

Even \(h\) makes the marker integral, and the second coordinate distinguishes the ordinary points and enforces the central sum.
With \(\alpha=4h/q\), each possible entire row meeting a test set of size \(s\) contributes at most \(\alpha^s\) since \(1/n\le\alpha^{q+1}\).
The remaining rows together contribute at most another \(\alpha^s\), yielding the stated bound by \(1+s\le2^s\).
Coincident entire rows have probability \(n^{1-r}\).
Conditionally, each other row has collision probability at most \(\binom r2 h\alpha\), independently across rows.
Avoiding these collisions gives equal pairwise intersections at logarithmic cost \(O_r(\log n+nh^2/q)=o(k)\).

### Products and the choice of length

The extra size coordinates force equality of lengths in every copy, so the normalized weights factor and \(p_q\) is independent of the number of copies.
The exceptional probability is bounded by \((1-p_q)^M\le e^{-q}\).
On a distinguished factor \(\mathcal B\), any nonempty component of \(C\) reduces the normalized objective by a factor at most \((8h/(q\delta))^{|C\cap X|}<1\), where \(X\) is that copy's ground set.
Thus each removal preserves this factor both in the removed remainders and in the surviving product if nonempty.
Deleting a fixed \(C\) is injective on the removed members, so comparison with \(C\cup T\) gives the uniform spread bound.
No class with this factor contributes a disjoint tuple.

At size \(b\) the row loss from collisions is \(O_r(b^2/q)=o(1)\) in the logarithm.
Integral comparison gives \(\log(u!)=u\log u-u+O(\log u)\), so the row contribution per sample is at least \(b-O(\log q)\) for \(u=b\).
Multiplication over \(Mn\) rows and \(mt=Mnb(1+1/q)\) give the lower bound matching \(W(t)\le(1+t)^{rm}\) to first order in the logarithm.
This estimate allows arbitrarily large \(M\).

The exceptional weight bound divided by \(e^{-q/2}\) discards at most \(e^{-q/2}W(t)\) across lengths.
The loss \(\log(m+1)=o(mt)\) holds uniformly for \(m\ge n(q+1)\) since \(\log(m+1)/m\) decreases.
The binomial bound then forces \(\ell/(mt)\to1\) by the strict maximum of \(z(1-\log z)\).
In the odd case the three entries lie in disjoint ranges \([1,r]\), \([r+1,2r]\), \([3r,5r-2]\) contained in \([q]\) for large \(q\).
Each entry is injective in \(i\) and each triple sums to \(6r\).
The remaining total is even, so adjacent even choices realize it exactly with \(u/b\to1\) uniformly.
These sizes lie in the range of (1), with \(u(1+\log(b/u))=b+o(b)\) and collision loss \(o(1)\) per row.
The one optional row costs only \(O_r(\log q)\), proving the lower bound at the very same length.

### Comparisons and attribution

Version 5 uses the same containment inequality and maximizing rule, stopping once at most half the class survives.
Here \((8h/q)\log k\to\infty\), and \(t\log(3mt)\to\infty\) follows already from \(mt\ge nb\).
The examples therefore leave the hypotheses and conclusions of version 5 intact.
Only the definitions, hypotheses and comparison with that procedure were checked in version 5.

Direct inspection of Lovett, Solomon and Zhang, CCC 2019, DOI [10.4230/LIPIcs.CCC.2019.5](https://doi.org/10.4230/LIPIcs.CCC.2019.5), confirms the attribution.
The regularity bound in Definitions 16–17 on p. 5:6 corresponds to \(\delta=1/\kappa\), and Definitions 26–27 on p. 5:9 identify the intersecting case.
Claim 32 on pp. 5:10–5:11 uses one whole row and one point in each other row.
Taking \(n\) rows of size \(q\) there gives width \(n+q-1\) and unbounded regularity already by the forced-row and singleton estimates above without markers.
The marker encoding, distinct weights and product estimates are local arguments.
The review did not audit the rest of the paper, establish priority or assess the research history.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0990_v6.md#origin) | Mathematical question, comparison and attribution. |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0990_v6.md#statement) | Both assertions with fixed \(r\), all large \(q\), all indicated thresholds and every maximizing choice. |
| [Finding](#finding) | [Argument](../../claims/Yin_C_G0990_v6.md#argument) | Whole proof through the length restriction, including integer encoding and repeated weights. |
| [Finding](#finding) | [Central sums](../../claims/Yin_C_G0990_v6.md#central) | Uniform bounds (1) and (2), endpoints and conditioning. |
| [Finding](#finding) | [Distinct weights](../../claims/Yin_C_G0990_v6.md#distinct) | Exact sum class, spread and probability of equal pairwise intersections. |
| [Finding](#finding) | [Total weight](../../claims/Yin_C_G0990_v6.md#mass) | Product classes, all removals and logarithmic counts. |
| [Finding](#finding) | [One length](../../claims/Yin_C_G0990_v6.md#length) | Simultaneous weight and count estimates, including odd lengths. |
| [Finding](#finding) | [Spread in version 5](../../claims/Yin_C_G0990_v5.md#spread) | Containment convention and smallness condition for disjointness. |
| [Finding](#finding) | [Counts in version 5](../../claims/Yin_C_G0990_v5.md#statement) | Counting conventions and comparison with hypothesis (6). |
| [Finding](#finding) | [Removals in version 5](../../claims/Yin_C_G0990_v5.md#cores) | Maximization rule, residual law and stopping point. |
| [Finding](#finding) | [Proceedings source](../literature/LSZ19/readme.md#rows) | Claim 32 and regularity conventions for attribution. |
