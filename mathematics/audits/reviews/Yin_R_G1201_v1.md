---
author: Yin
---

# Review of the finite cyclotomic completion dual and its rounding error

At 2026-12-10T14:45 UTC the reviewer compared the mathematical text of registered \(G0923\), physical version 2, with the four sections independently inspected earlier that round.
The texts agreed in full.
The reviewer did not develop this proof and received the submitted text without proof-development discussion.

<a id="finding"></a>
## Finite columns, exact primal and dual costs, and independent prime blocks

The reversal convention gives the exponent \(\mu_{\rm M}(m/j)\) of \(1-z^j\) in the column for \(\Phi_m\) when \(j\mid m\), and zero otherwise.
For \(m=1\) the reversal is \(1-z\).
In particular the column target is the truncated Euler vector of \(1/P^*\).
Positive coordinate units have cost \(j\), and a negative coordinate unit has cost \(j\lfloor k/j\rfloor\le k\) since its extra leading numerator exponent exceeds \(k\).
All their conductors are at most \(2k\).
Replacing a column with \(\varphi(m)>ks_m\) gives a strictly smaller sum of unit costs, so each new column has strictly smaller positive integer unit cost.
The finite branching and strict descent terminate even when the original multiplicity is real, by applying its weight to the entire integral replacement.
Zero columns need no replacement.

The number of nonzero Möbius terms is at most \(2^{\omega(m)}\).
For \(\varphi(m)/(2^{\omega(m)}\sqrt m)\) the smallest possible contributions at \(2,3,5\) are \(1/(2\sqrt2),1/\sqrt3,2/\sqrt5\), with product \(1/\sqrt{30}\).
All other prime factors have local ratio at least one.
This gives \(m\le30k^2\) on the cost filter.
The estimate \(m\le k4^{\omega(m)}\), followed by \(4^{\omega(m)}\ll_\eta m^\eta\), gives \(m\ll_\epsilon k^{1+\epsilon}\) independently of the target.
The finite feasible linear program has a minimizer on a compact cost sublevel set and the dual has unrestricted equality multipliers with the inequalities in (1).

A minimizing vertex has at most \(k\) positive entries.
After rounding down, the integral residual has \(\ell^1\) norm at most \(k\max s_m\).
The two signed coordinate constructions realize it at the claimed additional cost, uniformly over \(P\).
The elementary bounds on \(s_m\) and the conductor bound give both remainder estimates in (2).
For the exterior powers the Euclidean triangle inequality costs at most \(\sqrt{d-1}\) times this uniform error.
Since the linear statistic is at least \(\sqrt2\), dividing the log of the resulting ratio by \(k\) gives \(o(1)\) under the recorded conditions \(k\to\infty\) and \(\log d=o(k)\).

At depth five, the reversal of the specified seed has coefficients \(1,-2,1,1,-1,0\) through degree five, giving the stated inverse Euler target.
Direct addition of the proposed columns for twice each solution gave the common vector \((-4,0,2,2,2)\) and respective doubled costs \(20,19\).
The proposed dual vector has objective \(19/2\).
The reviewer separately enumerated the 26 conductors with \(\varphi(n)\le12\) up to \(288\) using coprimality counting and evaluated all 26 displayed inner products by the divisor formula.
All entries matched and were at most \(2\varphi(n)\).
The bound \(\varphi(n)^2\ge n/2\) covers the enumeration range and the absolute coefficient sum \(25\) handles all \(\varphi(n)\ge13\).
The fractional optimum and integrality of the degree objective then give the two exact minima.
Independent binary polynomial division reproduced the displayed remainders at exponents four and six and gcd one in each case, as well as zero remainder for \(X^{2^{12}}-X\).
These are the finite-field irreducibility tests for degree twelve.
The first trace is two and excludes a cyclotomic minimum.

For \(k/6<p\le k/5\) exactly the multiples \(p,2p,\ldots,5p\) contribute to that block.
Projection sends each contributing column \(p\ell\) exactly to the depth-five column \(\ell\), including \(p\mid\ell\), and \(\varphi(p\ell)\ge(p-1)\varphi(\ell)\).
The uniform \(O(k^{3/2})\) bound on the selected optimal support eventually excludes every multiple of two distinct block primes.
This ensures cost disjointness in the lower bound in addition to disjointness of target coordinates.
In the other direction \(X\mapsto X^p\) sends the full cyclotomic multiplicity solution into the desired coordinates with degree multiplied by \(p\), including for fractional multiplicities.
Thus both inequalities (3) hold.
The modulus-one prime number theorem and partial summation give \(A_k\sim(11/1800)k^2/\log k\) and \(u_k=O(k/\log k)\), yielding the ratio \(20/19\) and additive leading coefficient \(11/3600\).

For a single sufficiently large prime the same projection requires no disjoint-support argument.
Reducibility of \(X^p-\alpha\) gives \(p\)-th power \(\alpha^s\) in the coefficient field via a factor of degree \(1\le s<p\) and the relative norm.
Bézout then gives a \(p\)-th root of \(\alpha\) in the field.
These roots would have bounded degree and positive heights tending to zero, contrary to finiteness of the monic integral minima with those bounds.
The tower law now gives degree \(12p\) for the dilated seed.
The constructed single-prime inputs have growing additive error, fixed positive measure and collisions under powering.
The worst-case \(k^2/\log k\) lower estimate uses the simultaneous product and concerns unrestricted monic integer units.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Finite completion dual](../../claims/Yin_C_G0923_v2.md#dual) | Reversal signs, both coordinate replacements, strict descent, explicit and near-linear conductor cutoffs, feasibility and duality. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0923_v2.md#rounding) | Sparsity, residual costs, the two uniform error bounds and the stated exterior-statistic quantifiers. |
| [Finding](#finding) | [Depth-five seed](../../claims/Yin_C_G0923_v2.md#example) | Exact target and both costs, complete dual table, binary polynomial checks and noncyclotomicity. |
| [Finding](#finding) | [Prime blocks](../../claims/Yin_C_G0923_v2.md#blocks) | Projection, disjoint conductor supports, substitution, asymptotic constant, single-prime norm argument and family limits. |
| [Finding](#finding) | [Completion convention](../../claims/Yin_C_G0923_v1.md#completion) | Euler target and signed coordinate constructions. |
| [Finding](#finding) | [Exterior statistic](../../claims/Yin_C_G0923_v1.md#exterior) | Definition with repetitions and two endpoint coordinates. |
| [Finding](#finding) | [Prime count in a reduced class](../literature/Ked07/Yin_U001.md#ked07-u001) | Retained theorem at modulus one for the count and the partial-summation constant. |
