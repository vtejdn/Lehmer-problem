---
author: Yin
---

# Independent review of the divisor average for cyclotomic multiplicities

<a id="finding"></a>
## Simultaneous estimates and divided traces

At 2026-12-29T23:45 UTC an isolated reviewing agent for Yin found that (1)–(10) of [the submitted claim](../../claims/Yin_C_G0904_v302.md#statement) hold with the stated hypotheses and quantifiers.
The inspected revision had SHA-256 `0955E8619119005B4311CE38F4274D703CD1B37FED388D10E33B9B9E8764B4C0`.
The reviewer had no part in development and received the fixed text without development discussions, author defenses or previous findings.
The reviewer reported an initial judgment before consulting the supporting claims, their assessments and reviews, and the source evidence.
All mathematical sections were checked, including the comparisons in the account of the method.
The Task links give provenance only.
This finding covers neither the development history nor completion of the Lehmer problem.

### Counting the same collision at several precisions

On a strict record, a coincidence of powered conjugates would give a nonsingleton class of conjugates with root-of-unity quotients.
The classes have equal size \(f\) by transitivity, and a class product is the \(f\)-th power of any representative times a root of unity.
Equal products would force the representatives to have a root-of-unity quotient, so distinct classes have distinct products.
The class products are conjugate units of smaller degree with unchanged measure, since moduli are constant within a class.
This contradicts strictness.
The rest of the proof only needs the stated full degree of every power.

The \(P_j\) consequently have distinct positive logarithmic measures \(j\mu\) and pairwise disjoint root sets.
The change of power basis accounts for the square of each index, and the cross differences supply the squared resultants in the product discriminant.
Squaring the Vandermonde row bound at degree \(md\) and subtracting \(m\log|\operatorname{disc}P|\) gives (2) with the stated nonnegative loss.

Fix one unordered pair of distinct inputs \((i,z),(j,w)\) with equal image at a given prime.
At each precision \(\ell\) where the pair occurs, let \(R\) be the largest common selected multiplicity index.
In the truncated Taylor ring modulo \((p^\ell,V^R)\) the other residue factors are units, so the local factor at each selected residue contains the required linear power modulo \(p^\ell\).
Powering roots respects products and reduction by the integral symmetric polynomial formulas, even for exponents divisible by \(p\).
The powered factors therefore have a common monic divisor of degree \(R\) modulo \(p^\ell\).
The local multiplication cokernel surjects onto a free module of rank \(R\) over the unramified integer ring modulo \(p^\ell\).
Thus at least \(R\) Smith exponents reach \(\ell\), enough for every common selected index at this precision regardless of gaps.
Summation over \(\ell\) uses at most the length of that cokernel.

For \(i=j\) the distinct residue classes give unit denominators, and all unused difference quotients in the index are integral.
For \(i\ne j\) the two exponent positions specify separate factors of the resultant even if \(z=w\).
The original equal order is unique for each counted pair.
These facts justify adding the Cauchy–Schwarz collision counts over orders and all layers at each prime, including repeated reductions.

### Divisors and coverage

For \(q\mid a\) the further power \(j\) leaves order \(a/(qg)\) with \(g=\gcd(j,a/q)\le m\le t\).
Supermultiplicativity of the totient gives (3) without coprimality between the factors.
The linear term after division by \(md\) costs at most \(W\), and \(qm(m+1)\le2qm^2\le2t^2\).
Weighting (4) by \(1/(m\varphi(q)^2)\) leaves \(1/\varphi(q)\) against \(D_t(a)\) for every \(q\mid a\) up to \(t\), including \(1\).
Each comparison is a separate inequality, so overlap of exponent sets across comparisons is harmless.
The floor bound and \(\varphi(q)\gg q^{7/8}\) majorize the multiplier sum by \(C/t\) with series terms \(O(q^{-5/4})\).
This also covers \(t=1\), \(a=1\) and empty selections.

At precision one the cyclotomic reduction identity preserves degrees including all characteristic powers.
In (5) each repeated layer contains between \(\eta d\) and \(d\) labels with total available weight at most \(Ld\).
Weighted Cauchy–Schwarz gives \(E\ge\eta^2T/L\), and \(W\le T\) gives the first inequality in (6).
For \(t=\lceil KU\rceil\), the ratio \((TU+\log t)/(tT)\) is at most \(1/K+\sup_{x\ge K}(\log x)/(x\log 2)\), tending uniformly to zero.
This yields the asserted bound for fixed \(\eta,L\) and the quadratic bound for \(T\).

### Atom counts and growth

Invertibility of the unit supplies bilateral periodic trace residues modulo \(N\).
The atomless part has vanishing mean square by the geometric kernel argument.
The bounded gaps of simultaneous approximate periods of the atomic part at multiples of the residue period allow every fixed index to be recovered away from a density-zero exceptional set.
The resulting atomic moments lie in \(N^{-1}\mathbb Z\), so a sufficiently accurate uniform almost period is exact.
An exact period \(Q\) forces the atomic part to be supported on the \(Q\)-th roots by uniqueness of bilateral Fourier coefficients.
Inverting the rational moments permutes the resulting weights under Galois conjugacy, giving whole primitive orbits with no equal-weight hypothesis.

For each odd \(p^e\parallel B\), scaling by \(N/p^e\) preserves the atom count.
Squarefree reduction makes the Vandermonde determinant on the lifted roots a unit, so a cyclotomic annihilator must vanish modulo \(p^e\) at each root separately.
At order \(a\) the level-zero valuation is \(v_p(P([z]))=v_p(x^a-1)\) by the unit differences, and each positive level contributes one by the odd-prime binomial expansion.
The minimum depth over roots of this order is therefore decisive.
Omitting level zero costs at least \(\varphi(a)(p^e-1)\), strictly more than the first \(e-\lambda_{p,a}\) positive levels together with level zero.
The integral recurrence lift realizes these latter levels, proving (8) since \(b_{p,a}\le\varphi(a)\).
The inequality \(e/\lambda\le1+e-\lambda\le2^{e-\lambda}\) yields the indicated Cauchy–Schwarz bound at each prime.
Using \(S_p\le S\) separately gives \(E\ge dH/S\) and \(W\le H\), proving (7) for \(B>1\) without adding support sizes.

With \(X=\log(2d)+H\) or \(\log(2d)+T\), bounded \(\mu\) gives \(t^2\mu\le2X+2\mu=O(X)\) at the stated ceiling.
Voutier's lower bound gives \(\log t=O(X)\) uniformly.
Using \(t\ge\sqrt{X/\mu}\) in (7) gives the first inequality in (9).
The same substitution in the first inequality in (6) gives the coverage bound with variable \(\eta,L\).
Splitting at \(H=\log(2d)\) gives the second inequality in (9), hence \(H=o(\log d)\) for bounded \(S/d\).
When \(H\) or \(\log p\) is at least \(\delta\log d\), the corresponding \(X\) is at most a constant depending on \(\delta\) times that quantity.
Taking thickness one on the occupied orders proves (10) even if some reductions are multiple.

### Sources and limits

The recorded inspection of Voutier's author edition, Section 1, Corollary 2 on page 4, supports the strict bound for \(d\,h(\alpha)=\mu\) at every degree \(d\ge2\) of a nontorsion unit.
I accepted that statement using the source unit and did not recheck the original proof or its numerical parameters.
The attribution of the atomless calculation is recorded in the [Wiener source check](Yin_R_G1940_v1.md#wiener-source).
The argument in the trace input proves that step directly.
The supporting claims had adopted proofs for the uses checked here.
I found no unresolved source or applicability issue in the proof.
I checked the cited comparison statements at their indicated scopes without auditing the unrelated examples, the normalized difference estimates or the full proofs of the comparison theorems.
The estimates leave open whether shrinking records supply the coverage or the correction needed for a uniform lower bound.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Simultaneous estimate](../../claims/Yin_C_G0904_v302.md#statement) | All finite choices at arbitrary primes, orders, multiplicities and integral precisions, and every positive integer \(t\). |
| [Finding](#finding) | [Choice of powers](../../claims/Yin_C_G0904_v302.md#method) | Prime sampling, earlier restrictions and the divisor average. |
| [Finding](#finding) | [Collision count](../../claims/Yin_C_G0904_v302.md#comparison) | Global discriminant, local factors, Smith exponents and nonnested selections. |
| [Finding](#finding) | [Divisor average](../../claims/Yin_C_G0904_v302.md#divisors) | Image bound, cost, cancellation and absolute convergence. |
| [Finding](#finding) | [Coverage](../../claims/Yin_C_G0904_v302.md#coverage) | Repeated cyclotomic factors, arbitrary positive precisions, optimization and total prime weight. |
| [Finding](#finding) | [Trace correction](../../claims/Yin_C_G0904_v302.md#traces) | Arbitrary finite complex measures and all odd prime powers in the denominator at primes of squarefree reduction. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0904_v302.md#growth) | Bounded logarithmic measure, variable coverage parameters, growth consequences and comparison limits. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0904_v46.md#records) | Descent when powered conjugates coincide. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0345_v264.md#labels) | Equal measure and degree drop in the unit case. |
| [Finding](#finding) | [Vandermonde estimate](../../claims/Yin_C_G0904_v55.md#index) | Integral index and the row bound at the product degree. |
| [Finding](#finding) | [Prime sampling](../../claims/Yin_C_G0904_v55.md#samples) | Earlier logarithmic loss for unrestricted orders. |
| [Finding](#finding) | [Power images](../../claims/Yin_C_G0904_v58.md#statement) | Earlier loss-free estimate under a small-union hypothesis. |
| [Finding](#finding) | [Discriminant comparison](../../claims/Yin_C_G0904_v58.md#images) | Product identity and upper bound for any finite exponent set. |
| [Finding](#finding) | [Higher precision](../../claims/Yin_C_G0904_v58.md#orders) | Earlier weighted sampling comparison. |
| [Finding](#finding) | [Taylor coefficients](../../claims/Yin_C_G0904_v62.md#flags) | Cyclotomic reduction, local powering and simultaneous Smith layers. |
| [Finding](#finding) | [Multiplicity labels](../../claims/Yin_C_G0904_v62.md#incidence) | Distinct factors within and between exponents and the earlier multiplicity estimate. |
| [Finding](#finding) | [Earlier coverage bounds](../../claims/Yin_C_G0904_v62.md#statement) | Previous multiplicity estimate and the scope of the one-order bound. |
| [Finding](#finding) | [Single-order comparison](../../claims/Yin_C_G0904_v62.md#single) | Concentration at one order on strict records. |
| [Finding](#finding) | [Atomic reduction](../../claims/Yin_C_G0147_v190.md#atomic) | General periodic residues, finite primitive orbits and the recurrence construction. |
| [Finding](#finding) | [Wiener attribution](Yin_R_G1940_v1.md#wiener-source) | Recorded source identification for the atomless calculation in the trace argument. |
| [Finding](#finding) | [Local valuations](../../claims/Yin_C_G0147_v190.md#local) | Cyclotomic levels for the ordinary trace at an odd prime. |
| [Finding](#finding) | [Support minimum](../../claims/Yin_C_G0147_v192.md#cost) | Ordinary traces with arbitrary weights and several residue factors. |
| [Finding](#finding) | [Local separation](../../claims/Yin_C_G0147_v192.md#blocks) | Separate lifted roots, common orders and minimum cost. |
| [Finding](#finding) | [Binomial norm](../../claims/Yin_C_G0147_v192.md#measure) | Comparison using a common multiple at squarefree reduction. |
| [Finding](#finding) | [Height bound](../literature/Vou96/Yin_U001.md#vou96-u001) | Corollary 2, strict constant, degree, height normalization and applicability. |
| [Finding](#finding) | [Primitive resultant](../../claims/Yin_C_G0904_v67.md#statement) | Scope of the one-conductor comparison. |
| [Finding](#finding) | [Curve criterion](../../claims/Yin_C_G0904_v60.md#statement) | Additional common-root condition for a short return. |
