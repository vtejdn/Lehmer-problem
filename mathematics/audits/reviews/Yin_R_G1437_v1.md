---
author: Yin
---

# Review of unit Pisot representations and trace-one interlacers of Salem powers

<a id="finding"></a>
## The rounding construction works at every sufficiently large power and on the stated prime intervals

At 2026-12-11T10:53 UTC an agent for Yin independently reviewed all four sections of G0914 v24 and the dependency interfaces listed below.
The reviewer received the candidate and scope without proof-development discussion or prior conclusions about v24 and had no part in deriving it.
The three simultaneous existence assertions, the limit of the fourth-root weight and both uniform prime estimates follow under the stated hypotheses.

The powered exterior conjugate has multiplicity one among the images of the original conjugates, so the relative field degree is one.
The same argument applies to the exterior trace.
All neutral powers therefore stay distinct and nontorsion, and their traces are precisely the \(k=m-1\) simple internal nodes, none zero.
In the monogenic trace order the partial fractions of an integral numerator divided by \(S_n\) identify its residues with the embeddings of a codifferent element.
The sum is the leading coefficient, and positive residues give an intervening zero in every gap.
Thus a monic interlacer realizes the least positive integral trace.

Both rounded polynomials have degree at most \(k-1\), including when \(k=1\).
At \(|x|\le2\) each coefficient error contributes at most \(2^r/2\) in degree \(r\), for a total below \(2^{k-1}\).
At each neutral node the main term has modulus at least \(Ng=4\cdot2^k\), whereas the leading monomial contributes at most \(2\cdot2^k\).
This proves the claimed signs for every nearest-integer choice.
At \(M\) the error is at most \(\tfrac12\sum_{r<k}M^r<M^{k-1}\).
The product formula for \(G'\) and the sum formula for \(D\) give respective bounds \(2kM^{k-1}\) and \(4kM^{k-1}\), since \((1+2/M)^{k-1}\le e^{2(k-1)/M}<2\).
The assumed threshold gives \(M>4kN+2\), making all three values at \(M\) positive.

For the negative sign these signs make every residue of \(C_-/S_n\) positive.
The stated endpoint estimate gives \(2|C_-(2)|\le6\cdot2^k+2k8^k/g<(M-2)g\) for \(k\ge1,\ 0<g\le1\).
Consequently \(2C_-(2)>S_n(2)\), and the degree-\(d\) integral parametrization and root count of v22 apply with \(q+1=2\).
For the positive sign \(u=L/S_n'\) has sign \(-\operatorname{sgn}x\) at each neutral trace \(x\) and is positive at \(M\), making \((x-2)u/x\) positive everywhere.
The leading coefficient gives \(q=1\), and rounding the constant coefficient of \(ND\) costs at most \(1/2\).
Dividing by \(M|G(0)|\) gives \(|b-1|\le(2Nk+1/g)/M<1\).
The v23 root count thus applies to the degree-\(d+1\) integral representative, and both representatives have the required actual-degree reversals and nonzero unit constants.

Full degree at every power excludes torsion ratios of distinct neutral conjugates.
The unit-circle logarithmic-form estimate gives inverse-polynomial lower bounds for their powered distances.
For any neutral conjugate \(v\), the four factors of \(v^{4n}-1\) bound each distance from \(v^n\) to a fourth root of unity below by \(|v^{4n}-1|/8\), including at even \(n\).
The difference of two neutral traces, the modulus of a neutral trace and its distance from two factor into the displayed circle distances.
Each quantity in \(g\) is thus bounded below by an inverse power of \(2n\) with constants allowed to depend on \(T\).
Both the sufficient threshold and \(2Nk+1/g\) grow at most polynomially, whereas \(M\ge e^{n\mu}\).
This gives every sufficiently large exponent and \(b\to1,\ R=2-b\to1\).

For a fixed pair, Bézout coefficients with \(|a|\le q,\ |b|\le p\) give \(|u/v-1|\le |a|\,|(u/v)^p-1|+|b|\,|(u/v)^q-1|\), also for negative coefficients.
Two strict failures would contradict \(p+q\le4B\).
The \(d+1\) points of \(\Xi\) therefore cost at most \(\binom{d+1}{2}\) primes.
The full Vandermonde determinant of \(F\) has modulus at least one.
After removing the unit center and highest-power column, the row norms are bounded by \(\sqrt{D_0-1}\), with a single extra factor \(e^{(D_0-2)\mu}\) for the exterior row.
In passing from the full derivative product to a subset, the complementary distances have product at most \(2^{D_0}e^\mu\).
Dividing these bounds and allowing a factor \(4B\) per retained distance gives \(g_0\) uniformly, also for empty subsets.
Centering at \(1\) pairs the neutral inverses to give \(G(2)\).
Centering at \(i^p\) gives \(|G(0)|\), since odd \(p\) preserves the unordered pair of fourth roots and \(|i-v^{-1}|=|i+v|\) on the circle.
At a neutral center the other neutral inverse pairs give \(|G'(y_j)|\), and adjoining both fourth roots contributes \(|y_j|\).
Hence the logarithm of the sufficient threshold is bounded above by an absolute multiple of \(d(\log(2dB)+\mu)\).

The finite-prime estimate applied to \(S'\) with \(a=m\) and \(8m<p<16m\) gives \(\mu>\log 2/(32m)\).
For \(B=\lceil Kd^2\log(2d)\rceil\), \(\log(2dB)=O(\log(2d)+\log K)\), so a single sufficiently large \(K\) absorbs both terms of the uniform condition.
In the count of primes, induction uses \(P(2j+1)\le P(j+1)2^{2j}\) and gives \(P(t)\le4^t\).
In the central binomial coefficient each prime up to \(\sqrt{2B}\) contributes at most \(2B\) by its valuation, the middle primes contribute at most \(4^{2B/3}\), and primes in \((2B/3,B]\) have valuation zero for large \(B\).
The remaining primes therefore contribute at least \(4^{B/3}/((2B+1)(2B)^{\sqrt{2B}})\), with logarithm bounded below by an absolute positive multiple of \(B\).
This gives \(c_0B/\log B\) primes before the exclusions.
Since \(B/(d^2\log B)\) is bounded below uniformly in \(d\ge4\) by a positive absolute multiple of \(K/(1+\log K)\), increasing \(K\) absorbs the exceptional pairs.
For the converse bound the powered input itself has \(a=1\), giving \(n\mu\ge\log(11/4)/24\) at prime eleven.
The logarithmic-form and Bertrand results were used at their recorded theorem scopes.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Admissible exponents](../../claims/Yin_C_G0914_v24.md#powers) | Simultaneous trace and both unit representations, limiting weight, fixed-input and uniform assertions, and necessary lower bound. |
| [Finding](#finding) | [Integral interpolants](../../claims/Yin_C_G0914_v24.md#rounding) | Three integral numerators, every node and rounding error, explicit sufficient threshold, both endpoint tests and exact representation degrees. |
| [Finding](#finding) | [Fixed-input powers](../../claims/Yin_C_G0914_v24.md#all) | Nontorsion, fourth-root distances for every exponent, products of neutral distances and convergence of the residual mass. |
| [Finding](#finding) | [Prime interval](../../claims/Yin_C_G0914_v24.md#primes) | Pair exclusions, original and powered distance products, four types of trace product, degree-uniform threshold and elementary count after exclusions. |
| [Finding](#finding) | [Powered Salem minima](../../claims/Yin_C_G0904_v160.md#powered) | Preservation of both degrees and all distinct neutral conjugates under every positive power. |
| [Finding](#finding) | [Least trace](../../ledger/Yin_L_G0462_v135.md#minimum) | Trace dual, sum of residues and characterization of the monic integral interlacer. |
| [Finding](#finding) | [Negative-sign coordinates](../../claims/Yin_C_G0914_v22.md#coordinates) | Same-degree integral parametrization, prescribed negative unit constant and strict endpoint inequality. |
| [Finding](#finding) | [Negative-sign root count](../../claims/Yin_C_G0914_v22.md#crossing) | Positive residues and strict endpoint imply a positive Pisot minimum at \(q=1\). |
| [Finding](#finding) | [Fourth-root weight](../../claims/Yin_C_G0914_v23.md#inverse) | Definition of \(b=A(i)/(iT_n(i))\) and residual mass \(q+1-b\). |
| [Finding](#finding) | [Positive-sign coordinates](../../claims/Yin_C_G0914_v23.md#lattice) | Degree, prescribed positive unit constant, positivity at every trace and exact scalar at zero. |
| [Finding](#finding) | [Positive-sign root count](../../claims/Yin_C_G0914_v23.md#roots) | Sufficiency for a positive Pisot minimum with the fourth-root cofactor and \(q=1\). |
| [Finding](#finding) | [Finite-prime bound](../../claims/Yin_C_G0904_v163.md#statement) | Equation (4) at \(a=m\) for the original derivative and at \(a=1\) for each admissible power. |
| [Finding](#finding) | [Circle distance](../literature/Wus02/Yin_U001.md#unit-circle) | Nonvanishing algebraic powers at exponents \(n\) and \(4n\), with input-dependent constants. |
| [Finding](#finding) | [Bertrand's postulate](../literature/Erd32/Yin_U001.md#erd32-u001) | Open endpoints at \(8m\) and \(16m\) and applicability for every stated degree. |
