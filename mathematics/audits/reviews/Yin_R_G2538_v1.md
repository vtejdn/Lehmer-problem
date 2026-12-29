---
author: Yin
---

# Independent review of the progression bound and the sharp pole count

## Finding

At 2026-12-29T00:55 UTC I found no gap in the statements and proofs of [C963 v4](../../claims/Yin_C_G0963_v4.md#origin), including the simultaneous multiplicity estimate and the boundary examples.
I reviewed the unassessed text with SHA-256 `F17B0658E0F441BD69889BB006E248838E0FB4AE0FC18FAE5483CFD3971A529C`.
I was an isolated agent for Sheng Yin with no part in developing the proof.
I formed and reported my initial findings from the claim, the relevant mathematical passages of v1–v3 and the cited mathematical inputs.
I then consulted the earlier assessment records and verified applicability against the recorded source evidence.
I used no development discussions, drafts, strategy documents or prior project review verdicts to reach the initial findings.

### Multiple zeros

Removing \(h\) preserves the order at a nonzero point and forces \(\gcd(a,g)=1\) for every allowed step.
For a missing interior coefficient the gap above the chord joining its surviving neighbors is at least \((u_{l+1}-u_l)/2>0\).
Thus even with cancellations the least terms have at most two distinct \(Y\)-degrees, with a single monomial at each degree.
An irreducible factor of positive \(Y\)-degree other than \(Y\) has a change of minimizing degree as the slope varies.
At that slope its square would force a repeated nonzero root after setting \(X=1\), which the least terms of \(G\) exclude.
Gauss's lemma over \(\mathbb C[X]\) and the product rule now force any common factor of positive \(Y\)-degree to have an irreducible divisor \(Q\) with \(\Delta Q=\lambda Q\).
There is at most one \(X\)-power for each \(Y\)-power in \(Q\), so \(Q(1,Y)\) has at least two terms and a nonzero root \(b\).
This would force \(F(t^g,bt^a)\) to vanish identically, whereas after division by the denominators the coefficient of \(t^a\) is \(2bc_1/\epsilon_1\ne0\).

At nontorsion \(x\), evaluation at the separate poles in \(Y\) rules out a zero polynomial \(G(x,Y)\).
The case \(m=0\) therefore contributes no nontorsion zeros.
For \(m>0\) the two degree-\(m\) inputs give a nonsingular matrix over \(\mathbb C(X)\).
Diagonalization over \(\mathbb C[X]\) identifies the complex dimension of its cokernel with the determinant degree, at most \(2m\sum_i u_i\).
For the product of all \(P^{k_P-1}\), evaluation kills both inputs since the second specializes to \(t\) times the derivative of the first.
Each nonempty fiber of \(t^g=x\) in the quotient is reduced, and \(t^a\) separates its points even across distinct \(P\).
There are at most \(m\) points, so interpolation gives surjectivity on every fiber.
A nonzero remaining quotient would have an eigenvalue of \(X\) and a nonzero fiber there.
This proves surjectivity onto the full quotient with multiplicities, giving (1) since \(m\le s\), and the adjugate gives the claimed divisibility after specialization.

The two expansions in \(W_n\) have total coefficient cost at most \(3B\) after collection.
I checked the half-power integral and the measure estimate in v1 with the primitive integral normalization.
For \(d=\deg P\ge2\), Voutier gives \(k<\log(3\sqrt2 B)\log^3(3d)\), and a nontorsion rational point has measure at least \(\log 2\).
Thus (2) is uniform in \(a,g,h\) for the reduced point, and polynomial growth of \(u_s,B\) also bounds \(s\le u_s+1\) polynomially.

### Finiteness and congruences

I checked the unit multiplier in v3 by the derivative formula on each orbit and the inverse geometric quotients for the other denominators.
Even cardinality makes \(E/2\) integral.
Cancellation removes only cyclotomic factors, and the losses at zero, infinity and one total \(2\delta+\nu\) against the true pole count, giving (3).
In (4) the nonzero integer \(s_d\) bounds the possible principal ideals and excludes zero evaluations.
Interpolation on complete orbits gives only finitely many unit tuples with bounded logarithms of absolute values.
Thus the kernel is finite and reduction by a maximal real linearly independent set of log vectors gives rank at most \(w\).

The smallest integer satisfying (5) is \(\lfloor3r/2\rfloor-1\).
For reciprocal \(P\) the trace count pairs inverses with only \(-1\) possibly fixed.
In both cases \(L=t+\lfloor l/2\rfloor\) suffices.
After fixing the ideal representatives and the trace lifts, each minimal block gives a nondegenerate equation over \(\mathbb C\) in the image of one product group under coordinate ratios.
The rank is at most \(w\) for the tuple, which gives the displayed bound from Theorem 1.1 of Evertse, Schlickewei and Schmidt.
Projecting to any connected component preserves all equations, including when a coefficient of the fixed coordinate vanishes.
The monic component misses at most \(l\) nodes, while each other component needs at least \(\lfloor l/2\rfloor+1\).
This leaves at most one free scale, also in the case \(e=1\) with no relations.
On an orbit meeting that component the full norm has positive degree in the scale because one affine factor varies and a realized tuple excludes identically zero factors.
The two possible signs of the fixed absolute norm give at most \(2\varphi(2d)\) choices even if interpolation omitted some conjugates.

For fixed support, signs and \(k\ge2\), (3) bounds the degrees and all true poles suffice for (5).
Degree one gives only torsion under the monic and constant term conditions.
In any stated finite union an unbounded sequence of moduli therefore repeats one candidate along an unbounded subsequence.
Monic remainders commute with reduction even for composite moduli, so every remainder coefficient vanishes over the integers.
The converse works for every modulus, and the argument also works for powers of one fixed prime.
The separate coefficient estimate for actual divisors follows from the symmetric functions and v1.

### Equality in the pole count

For large \(k\), \(m\) is a positive power of five with \(\gcd(5m,b)=1\).
The two root sets have \(4m\) and \(2m-2\) points and no fixed point under inversion.
The geometric inverses work on each whole orbit, and \(T(T-1)=1\) on the first orbit verifies the unit tests for every \(j\).
I checked the symmetry and endpoint coefficients in (7) and the expansion of \((z+1)P_{-1}\) in (8).
For fixed \(m\), the limiting trace polynomial has \(m-1\) simple roots from \(B\) and \(m\) disjoint simple roots from \(T=\rho'\) on the first orbit.
Sign changes and the degree leave exactly one escaping trace, giving a simple large root and its inverse.
A monic rational factor missing the large root is integral and has bounded coefficients.
Recurrence of such a factor would give a fixed root, excluded by the unit values at the zeros of the limiting perturbation and by divergence elsewhere.
The unbounded large root ensures infinitely many distinct irreducible lifts along each prescribed congruence class of \(j\).

I checked the signed moment count in v3 and its translation to \(Q\).
The congruences for \(a\) are compatible since \(\gcd(m,v)=1\), \(3b-2v=-5\) and neither \(b\) nor \(v\) is divisible by five.
The paired shifts yield odd distinct frequencies with \(\gcd(S)=1\), greatest common divisor two for the differences and width \(W=O(k^6)\).
For fixed \(k\) each nonempty subset sum of the signed reciprocals has distinct simple poles as a function of \(a\).
Avoiding the finitely many zeros of all those sums retains every denominator pole, including \(-1\).
Three denominators give \(p\ge3a-3W\), and the nonzero odd coefficients of the hyperbolic tangent and the Vandermonde determinant on \(n^2\) give \(\nu\le2|S|-1\).
Thus \(a\) can meet (3) before \(M\) is chosen.

The two root sets in (8) meet only at one, and division by \(z+1\) removes the exceptional point \(-1\).
The remaining points avoid all poles by oddness of \(m\) or invertibility of each frequency modulo \(v\).
Separate moment cancellation for each shift gives order at least \(2k\), enough even at the double root.
After fixing \(M\), the order of the unit \(\rho\) modulo \(M\) gives arbitrarily large \(j\) with \(P_j\equiv P_{-1}\pmod M\), proving (6).
In characteristic zero a nonzero nontorsion zero of order at least \(k\) for the same support would force \(k\ll(\log k)^4\) by (2).
This verifies failure at equality along unbounded degrees, one trace short of the reciprocal bound, with no assertion for every smaller collection.

### Sources and limits

The recorded primary passages below cover the external inputs at their stated hypotheses and normalizations.
I found no missing substantive source for these uses.
I relied on the recorded inspections and did not reread the original editions or audit their proofs.
I checked the earlier claims at the cited interfaces only.
This review covers the mathematics of the intermediate claim, excluding its development history, Task completion and the unrestricted existence question.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two restrictions](../../claims/Yin_C_G0963_v4.md#origin) | Mathematical scope of both restrictions and the order of choices. |
| [Finding](#finding) | [Progressions](../../claims/Yin_C_G0963_v4.md#progression) | All signs, weights and allowed steps in (1), the simultaneous estimate and determinant divisibility. |
| [Finding](#finding) | [Cost](../../claims/Yin_C_G0963_v4.md#cost) | Reduced degree, measure normalization, (2) and the polynomial range. |
| [Finding](#finding) | [Threshold](../../claims/Yin_C_G0963_v4.md#threshold) | True pole count, losses in (3), necessity of (4), general and reciprocal thresholds for \(k\ge1\). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0963_v4.md#groups) | Finite ideals, tuple rank, minimal blocks, component sizes and complete orbit norms. |
| [Finding](#finding) | [Congruences](../../claims/Yin_C_G0963_v4.md#bridge) | Both directions for fixed data, unbounded prime powers, finite unions and the separate coefficient bound. |
| [Finding](#finding) | [Boundary](../../claims/Yin_C_G0963_v4.md#boundary) | Counts at equality, unit identities, (7)–(8), root distribution and eventual irreducibility. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0963_v4.md#support) | Fixed data for all large \(k\), pole survival, degree budget, all moduli and characteristic-zero exclusion. |
| [Finding](#finding) | [C963 v1](../../claims/Yin_C_G0963_v1.md#criterion) | Measure bound for a repeated nontorsion zero and its coefficient consequence. |
| [Finding](#finding) | [C963 v2](../../claims/Yin_C_G0963_v2.md#collision) | Comparison with surjectivity by reduction on fibers, with the multiplicity argument checked in v4. |
| [Finding](#finding) | [C963 v3 pole values](../../claims/Yin_C_G0963_v3.md#poles) | Integral numerator and the unit multiplier for arbitrary divisors of odd occupied indices. |
| [Finding](#finding) | [C963 v3 construction](../../claims/Yin_C_G0963_v3.md#construction) | Signed moments below \(2k\) and comparison with the bounded-factor argument. |
| [Finding](#finding) | [Hungerford](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for primitive products over \(\mathbb C[X]\) and \(\mathbb Z\). |
| [Finding](#finding) | [Smyth](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Circle formula and primitive measure normalization used in v1. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion numbers of degree at least two, including nonintegral numbers. |
| [Finding](#finding) | [Evertse, Schlickewei and Schmidt](../literature/ESS02/Yin_U001.md#ess-exact-counting-bound) | Theorem 1.1 for nondegenerate solutions in a finite-rank tuple group. |
| [Finding](#finding) | [Conrad](../literature/Con26d/Yin_U001.md#con26d-u001) | Theorem 2.1 for monic rational factors of a monic integral polynomial. |
