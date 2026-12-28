---
author: Yin
---

# Weighted counts of products and of polynomials in a coefficient class

<a id="finding"></a>
## Independent review of both bounds

At 2026-12-28T13:04 UTC a separate Codex reviewer for Sheng Yin found the complete mathematical argument of [C345 v1022](../../claims/Yin_C_G0345_v1022.md#statement) correct at its stated scope.
The reviewer had no part in proof development and received the fixed submission without development discussions, author defenses or prior verdicts.
The reviewer first examined the submission and the necessary mathematical passages, reported initial findings, then checked the applicable source units and earlier reviews of the inputs.
The initial text misstated the cost of the first alternative in (4).
The reviewer checked the author's local correction to the two costs and clarification of squarefreeness over the integers against the whole revised text.
The reviewed text before assessment had SHA-256 `F29FE28FA1BF4CBF9B1348A8C3555CCDC218FD9BD9DACC330CC98F23B04786D0`.

### Substitutions and the size of one class

Every allowed factor retains positive degree and a nonzero constant coefficient after reduction.
This settles the zero and constant cases, and for finite input sets the degree bounds all exponents and multiplicities in a representation.
Nonnegative weights allow passage to arbitrary input sets by finite subsums.
For \(s=p^vt\) with \(p\nmid t\), every root of order \(e\) has a \(t\)-th root of order \(te\), since a unit residue modulo \(e\) lifts to a unit modulo \(te\).
This includes \(e=1\).
Frobenius preserves the root set and multiplies multiplicities by \(p^v\).
Divisibility and the chosen root of maximal order therefore force \(tE_F=N\).
At this nonzero root the separable part of the substitution preserves the multiplicity \(k\) of its image.
If \(V\) is the highest admissible valuation, summing \(p^vk/l\) through \(V\) costs at most \(p/(p-1)\) since \(p^Vk\le l\).

The multiplicities at the chosen root add to \(l\) even if different pairs give identical reductions.
A pair occurring \(n\) times contributes exactly \(n\) equal shares, indexed by the possible deletion lengths \(1,\ldots,n\).
At fixed pair and length the inverse adds back the deleted copies, and the degree falls strictly on deletion.
The weight identity needs no division by a possibly zero weight.
The remaining multiset obeys the same caps, giving both the geometric and truncated sums.
Arbitrary further restrictions only decrease the final nonnegative sum.

The cost cutoff makes each surviving weight at least \(\exp(-uB)\).
The common weight \((1+pJ/(p-1))^{-1}\) saturates the geometric condition, and a class modulo a multiple of \(p\) lies in one class modulo \(p\).
For primitive irreducible factors with positive leading coefficients, unique factorization fixes the factors and the support gcd recovers the substitution under the stated normalization.
For (4) no such hypothesis is necessary.
For each nonzero root \(x\), its \(s\) preimages contribute \(s\log^+(|x|^{1/s})=\log^+|x|\) in total.
Zero roots still contribute zero and the leading coefficient is unchanged.
Thus each choice costs either \(\mu\) or \(p\mu\) and the total is at most \(B\).
The indices \(t,pt\) are disjoint across the chosen \(t\)'s.
After cancellation and constant normalization only the least remaining index can contribute to the first nonconstant term, which proves distinctness even for reducible substitutions.
The empty product covers the zero lower exponent.
For each fixed \(B>0\) and prime \(p\), a gap bounds the upper exponent uniformly, while failure gives arbitrarily small positive measures on monic inputs with unit constant term by the integer endpoint bounds after removing zero roots.
An irreducible positive-measure factor still suffices by additivity.

At a strict degree record sufficiently close to zero, a collision of conjugates under a power would lower the degree through the relative norm without increasing the positive measure.
Divisibility of the unit class by \(u>1\) would give a unit of degree at most \(d\) with positive measure at most \(\mu/u\).
Both contradict minimality.
For a root of either sign the unit class is the same, and the norm of an \(s\)-th root forces relative degree divisible by \(s\), hence equal to \(s\) by the binomial.
Different \(s\)'s give different degrees, and equal factors at opposite signs would make \(x,-x\) conjugate.
Unique factorization now gives the claimed distinct squarefree integer products, all congruent modulo two.
The upper count uses weight \(1/4\) for each sign in the no-repetition estimate.

### The determinant and removal of common factors

Monicity fixes the degree \(e\) within each nonempty class, and coefficient bounds make the distribution finite.
For \(e>0\) the normalized Taylor columns have total number \(ke\).
The within-node Vandermonde constants cancel in the confluent formula, including at a zero node.
After squaring, pairs within one irreducible yield its absolute discriminant to exponent \(t_f^2\), and pairs between two irreducibles give exponent \(2t_ft_g\) on their absolute resultant.
The bases are positive integers by separability and coprimality in characteristic zero.

Monic cancellation works over every residue ring here by the leading term.
For the resulting coprime quotients \(U,V\) of common positive degree \(q\), evaluating \(V=U+MW\) on the full root list of \(U\) gives \(M^q\operatorname{Res}(U,W)\) with a nonzero integral second factor.
This step survives repeated roots even though the earlier discriminant comparison assumed squarefreeness.
Equal samples give quotient pair \(1,1\) and cost no exponent.
For each \(f\ne g\), the total exponent before squaring is bounded by \(t_ft_g-\sum_i v_f(P_i)v_g(P_i)\), so all pairwise charges fit simultaneously.
Independence and the integer minimum bound give the expected gcd degree at most \(e\beta\), proving (6) even when \(\beta>1\).

Squaring the column norm bounds costs \(\sum_{j<t_f}(2j+1)=t_f^2\) powers of \(N\) per root.
The root contributions are at most \(2(N-1)kB\) in logarithms.
Using \(v_f^2\le hv_f\) on the diagonal and independence elsewhere gives
\[
 (1-\beta)\log M
 \le \left(\frac h{k-1}+\beta\right)\log(kd)+\frac{2kB}{k-1},
\]
which rearranges to \(\beta\ge a\).
In the induction \(d,h,k,M,B\) stay fixed.
Deleting \(j\) copies of one factor preserves both bounds and sends all eligible inputs injectively into one class of smaller degree.
If \(S>1\), summing the tails gives \(n_f\le z/((1-z)S)=a/S\) for every \(f\).
The degree-weighted average \(\beta\) is then at most \(a/S<a\), establishing (5) with the constant case \(P=1\).

### Degree dependence and limits

An irreducible factor of positive logarithmic measure has no zero or torsion root.
Voutier's theorem applies at the degree of the individual factor for all sufficiently large degrees, with bounded small degrees handled separately by coefficient finiteness.
Eventual monotonicity gives the stated uniform bound on \(\Omega\), including repetitions.
For the prescribed \(h,k\), the term \(h\log(kd)/(k-1)\) tends to zero and \(\log(kd)\sim\log d\).
Consequently \(-\log z=\log\log d-\log(\log M-2B)+o(1)\).
Bounding \(L\) by \(z^{-h}\) and allowing an additive \(\log 2\) for \(\log(1+L)\) gives (7) uniformly in the class.
The same calculation with fixed total factor count at most \(r\) gives the stated bound allowing cyclotomic factors.
For odd \(j\), including \(1\), negation exchanges primitive orders \(j,2j\).
The two cyclotomic polynomials agree modulo two, and the pairs of orders for distinct odd indices are disjoint.
At \(d=n^2\) the logarithm of their count grows linearly in \(n\), contradicting the proposed extension of (7).
A fixed squarefree multiplier coprime to all cyclotomic factors preserves distinctness, squarefreeness and congruence, adding its own degree and measure.

The source checks use the recorded editions and statements in the units below without a fresh audit of the original proofs.
The earlier variance example supplies a comparison only, and the construction here was checked directly.
This finding covers the intermediate claim and its stated interfaces, without a review of unrelated conclusions in the inputs or of Task completion.
The unrestricted uniform gap remains open in this argument.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Both bounds](../../claims/Yin_C_G0345_v1022.md#statement) | Total logarithmic normalization, substitution invariance, full scope and limits. |
| [Finding](#finding) | [Weighted products](../../claims/Yin_C_G0345_v1022.md#weights) | Every prime, allowed exponent sets, weights, repetitions, caps, maximal orders and deletion in (1)–(2). |
| [Finding](#finding) | [Costs](../../claims/Yin_C_G0345_v1022.md#cost) | All cost bounds, uniqueness, (3)–(4), equivalence at fixed budget and prime, and the two-sign record family. |
| [Finding](#finding) | [Factor counts](../../claims/Yin_C_G0345_v1022.md#packing) | All classes, composite moduli, logarithmic budget, degree and multiplicity bounds, and every admissible \(k\) in (5). |
| [Finding](#finding) | [Expected overlap](../../claims/Yin_C_G0345_v1022.md#common) | Every law in one positive-degree class, confluent determinant, simultaneous resultant exponents, (6) and both moment bounds. |
| [Finding](#finding) | [Deletion](../../claims/Yin_C_G0345_v1022.md#peel) | Degree induction, quotient class, tail sum and strict contradiction. |
| [Finding](#finding) | [Degree estimate](../../claims/Yin_C_G0345_v1022.md#noncyclotomic) | Uniform asymptotic (7), fixed total count and squarefree cyclotomic obstruction. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted positive gap used for the equivalence only. |
| [Finding](#finding) | [Measure](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure with leading coefficient, all root multiplicities and fixed-degree coefficient bounds. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | Unit endpoints and preservation of degree under powers by norm descent. |
| [Finding](#finding) | [Minimum](../../claims/Yin_C_G0345_v78.md#minimum) | Primitivity of the record unit class by the dependent-element argument. |
| [Finding](#finding) | [Root extraction](../../claims/Yin_C_G0345_v336.md#norm) | Internal torsion twists \(1,-1\), norm divisibility and irreducibility of the substituted minimal polynomials over \(\mathbb Q\). |
| [Finding](#finding) | [Coprime comparison](../../claims/Yin_C_G0345_v707.md#resultants) | Evaluation on the root list and comparison with the squarefree product discriminant. |
| [Finding](#finding) | [Monic cancellation](../../claims/Yin_C_G0345_v707.md#common) | Cancellation modulo composite integers and the scope of the repeated-root extension. |
| [Finding](#finding) | [Confluent formula](../../claims/Yin_C_G0230_v1.md#direct-confluent-vandermonde) | Normalized Taylor columns for arbitrary distinct nodes and positive multiplicities. |
| [Finding](#finding) | [Voutier](../literature/Vou96/Yin_U001.md#height) | Theorem for nonzero nontorsion algebraic numbers of degree at least two and total logarithmic measure. |
| [Finding](#finding) | [Variance example](../../claims/Yin_C_G0345_v1021.md#obstruction) | Comparison of choices at odd and doubled orders only. |
| [Finding](#finding) | [Cyclotomic polynomials](../literature/Bel17/Yin_U001.md#bel17-u001) | Primitive-root description, degree, integrality and irreducibility over the rationals. |
