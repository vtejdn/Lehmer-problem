---
author: Yin
---

# Sign changes on a torsion grid and small Mahler measure

<a id="finding"></a>
## Independent review of the grid estimates and their consequences

At 2026-12-28T06:37 UTC I found no mathematical gap in the full [C956 v1 argument](../../claims/Yin_C_G0956_v1.md#grid), including (1)–(7), the sequence assertions and the strict record example.
The conclusions are necessary conditions on a hypothetical sequence of positive measures tending to zero.
They leave open the existence of such a sequence and the [unrestricted problem](../../tasks/Yin_T_G0002_v1.md#contract).

Sheng Yin is the author of this record.
I was a separate Codex reviewer with no part in developing the proof.
I received the undecided candidate with SHA-256 *56FFEE08532B5CE1107478658EA72FB6A0F3B634B3C97AC31B34B64A4C1D03C2*, its scope and the applicable instructions.
I formed and reported my initial findings from the candidate and the necessary mathematical passages before checking earlier assessments, reviews and source inspections.
I saw no development dialogue, defense or draft and did not verify the account of the work in D54.

### Disk zeros and the sign condition

On the grid, reciprocity gives reality and the nonconstant interior monomials have mean zero.
The sample mean is therefore two, and a negative value at one gives a root between zero and one since the constant is one.
For the pencil the initial radial velocity is \(P(\zeta)/N\).
On dividing by the half-degree phase the imaginary part on the circle is \(-2\sin(N\theta/2)\), with nonzero derivative at every grid point, also for odd \(N\) on a local branch.
Hence common zeros stay simple and stripping one copy leaves a boundary without zeros for every \(t>0\).
The velocities give \(k\) interior zeros for small positive \(t\), and the resulting boundary curves vary continuously in the punctured plane even at \(t=1\).
Their winding number stays equal to \(k\) through the degree drop.
Uniform convergence of \(P+D/t\) on a smaller circle enclosing all interior zeros of \(P\) gives the upper count with multiplicities.

The triangle bounds at interior zeros give costs at most \(\log(1+A)/g\) for \(P\) and \(\log^+(A/2)/g\) for \(D+P\), whose constant term is two.
For \(A\le2\) the latter has no interior zeros.
Orthogonality on the boundary gives \(\log^+|P/D|\le\log|(D+P)/D|\) almost everywhere.
Centered Jensen therefore gives both estimates even with common grid roots.

At a pole the leading boundary singularity is \(i c_\zeta/(\theta-\arg\zeta)\), so \(c_\zeta\) is real.
For the grid, \(D'(\zeta)=-N/\zeta\) gives exactly \(P(\zeta)/N\) after omitting cancellations.
The Laurent terms in \(W(R-1)\) start at degree at least one.
The subtracted kernels have the required principal parts, zero boundary real part off their poles and nonnegative interior real part after weighting.
The continuous remainder has boundary real part at least one, proving the same lower bound for \(F\) inside.
Clearing its remaining poles by normalized circle factors preserves the value two at zero and introduces no interior zero.
Thus the mean logarithm is \(\log 2\).
The inequalities \(|F|\ge1\) and \(|F|\ge |W||R|\) give (2) also where \(|R|<1\), since \(|W|\le1\) and its finitely many zeros have integrable logarithms.

### Uniform interpolation of prescribed changes

The fourth power in the integrand for \(h_n\) has even frequencies through \(4n-4\), so multiplication by \(\cos u\) gives only odd frequencies.
On \(0<u<1/(2n)\) the integrand is comparable to \(n^4\), and the bound by \(O(u^{-4})\) controls the remaining tail up to \(\pi/2\).
After normalization, the lower bound near zero and the tail bound away from it give logarithmic loss \(O(1/n)\) on that half interval.
Reflection gives the same estimate up to the other endpoint at \(\pi\).
For \(0<s<g\), \(n=1\) is admissible and maximality gives \(g\le s(4n+1)\le5sn\).
Each half-angle factor changes sign at exactly its chosen angle modulo \(2\pi\).
Their even number restores integral frequencies and the losses add regardless of proximity.
For \(s=0\) a constant sign suffices.

In a group of size \(b\), halving and adjoining the antipodes gives separation at least \(B/(2n)\) for \(n=\lceil g/r\rceil\), including \(b=1\).
The kernel in (6) has integral one against ordinary angular length and first absolute moment \(O(1/n)\).
Its mass beyond \(L/(2n)\) is \(O(L^{-3})\).
On the shift box the diagonal derivative in each row has fixed sign and magnitude at least \(cn\).
Ordering the other points on each side bounds the remaining row sum by a constant times \(n\sum_{j\ge1}(jL-1/8)^{-4}\), uniformly in \(b\).
The off-diagonal shifts thus change the value at zero diagonal shift by \(O(L^{-4})\).
For large absolute \(L\) the resulting residual \(O(L^{-3})\) is smaller than the available change \(c/8\) in each direction.
This gives a unique scalar zero and a simultaneous contraction in the maximum norm by the ratio of the row and diagonal bounds.
Its unique fixed point respects the half-turn permutation, with sign factor \((-1)^b\).

Within \(1/(2n)\) of a prescribed zero the shifted main jump is at distance at most \(5/(8n)\), so its derivative dominates all tails.
In the next region through \(L/(3n)\) the shifted distance is at least \(3/(8n)\).
The single-jump convolution has modulus bounded below by \(2\int_0^{3/(8n)}K(t)\,dt\), and the other jumps affect it only by \(O(L^{-3})\).
Farther away the step is constant over a neighborhood of radius comparable to \(L/n\).
These estimates exclude extra zeros and bound the local logarithmic loss by \(-\log(c'n d(x,x_i))\), of integral \(O(1/n)\) near each prescribed zero.
Elsewhere the logarithmic loss is bounded by a constant times the modulus deficit, whose integral is \(O(b/n)\) by the first moment and the \(2b\) moving jump intervals.
The half-turn symmetries multiply to one and preserve each mean log modulus under the half-angle substitution.
The degree is at most \(r(n-1)<g\) and the loss is \(O(s/n)\), as required in (4).
The open-arc criterion forbids at most \(r-1\) colors at each step, allowing equality in the separation threshold and deletion of unused colors.

### The bound without a long initial gap

There must be a pole, since a pole-free function would have real part zero in the disk, contradicting \(R(0)=1\).
Same-sign successive poles force opposite infinite imaginary limits from within their arc, including a single pole viewed from its two sides.
The selected zeros are distinct, and the reduced numerator and denominator have equal degree.
A matched pair contributes only across a test endpoint, with opposite possible contributions at the two ends and at most one pair per end.
Half-open conventions include ties consistently.
The two unmatched lists each have length \(2s\), so the projected discrepancy is at most \(2s+1\).

Projecting an inverse-conjugate pair decreases log modulus pointwise almost everywhere and costs exactly \(a\) in mean by Jensen.
The pair has product of moduli one, so normalizing constants after projection preserves absolute values.
For the general denominator, integrality, constant one and measure zero force unit leading modulus and all roots on the circle.
After cancellation the rational reflection identity gives \(R(\infty)=-1\) and pairs the remaining off-circle zeros with multiplicity.
Thus the total projection cost is \(m(P)\) in both settings.
The individual normalized logarithms have square-summable coefficients and boundary arguments of slope \(1/2\) with jumps \(-\pi\).
Equal degrees cancel the slopes, and the discrepancy bounds the oscillation by \(\pi(2s+1)\).
The analytic logarithm has constant zero, so its real and imaginary parts have equal \(L^2\) norms and zero means.
The probability normalization then gives (7).

### Integral sequences and records

For integer \(P,D\) of constant term one and \(m(D)=0\), put \(H=\int\log^+|P/D|\).
The absolute logarithmic norm is \(2H-m(P)\).
Any bounded subsequence of \(H\) with \(0<m(P)\to0\) would give one fixed norm bound in C147 v198.
Its finite signed product would have mean logarithm zero, a contradiction even with common factors.
Hence (1) forces \(k\log^+(A/2)/g\to\infty\), which also makes the first upper bound diverge.
Equation (7) forces \(s\to\infty\), and (3) or \(s^2/g\ge s\) gives \(s^2/g\to\infty\).
The analogous inference from (4) holds along every admissibly grouped subsequence.
Packing gives \(2s\le2\pi g/B\), excluding bounded \(r\) there.
For \(s=o(g)\) and each fixed \(a>0\), \(r=\lceil ag/s\rceil\) satisfies \(Br/g\to0\) and \(sr/g\le a+s/g\).
Infinitely many indices with even one choice avoiding the crowded arc would contradict (4).
This proves eventual necessity for every choice at each such index.
The sign conclusions retain the integer numerator and simple surviving poles in the general denominator setting.
For the grid the earlier prefix comparison takes \(A=B=1,\ q=g,\ d=N\) in its own notation, excluding any subsequence with \(g/N\) bounded below by a positive constant.

The degree-ten polynomial has coefficient one at index one.
I checked its trace substitution and the five rational sign brackets in L170.
Modulo two the trace quintic has no linear factor and has remainder \(u\) modulo \(u^2+u+1\), excluding any factorization.
A real trace embedding in \((-2,2)\) makes \(u^2-4\) nonsquare, giving degree ten and the four unit pairs besides the real inverse pair.
The exterior root lies between \(7/6\) and \(11763/10000\) by opposite signs.
The strict interval in MRW08 leaves equality to check.
If a polynomial of degree below ten attained \(\rho\), a least-degree such polynomial would give a strict decrease among all integer competitors.
The record reduction and Smyth's threshold then make it monic up to sign, irreducible and reciprocal.
The root group with \(-1\) has rank at most four, contains the signed exterior product and therefore contains all conjugates of \(\rho\) by Galois stability.
Taking any chosen representative to \(\rho\) leaves the other four representatives on the circle, ruling out every nontrivial relation modulo torsion.
This forces rank at least five and proves strictness at ten.

The reversed completion through \(g-1\) works for each \(g\ge2\).
If needed, multiplying by \(z^g-1\) corrects the sign of the constant term, and its reversal \(1-z^g\) preserves the prefix.
Inversion invariance and constant one give reciprocity.
For \(N<2g\) the two gaps cover every interior index, contradicting positive measure.
All sign conditions therefore apply on the completed polynomial's own grid for every such completion.
The example gives no uniform control of the first index along shrinking records.

### Source coverage

I found the direct source evidence adequate.
I used the recorded inspections of Hayman's centered formula including circle zeros, Smyth's strict threshold and the first assertion of Mossinghoff, Rhin and Wu's Theorem 1.
I did not reread the originals or reproduce the degree enumeration.
I checked the cited project statements, the arguments used here and the applicability of their recorded findings.
For the comparison theorem I relied on the earlier independent coverage of its underlying lattice results.
I did not repeat all transitive reviews, check unrelated conclusions of the inputs or audit the entire Task.
The independent-variable trace, rank and edge arguments serve only as comparisons since the grid uses one variable.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Origin](../../claims/Yin_C_G0956_v1.md#origin) | One-variable scope, Task references and three comparisons, excluding draft history. |
| [Finding](#finding) | [Grid](../../claims/Yin_C_G0956_v1.md#grid) | Real reciprocal inputs, sign test, cancellations, pencil and both inequalities in (1). |
| [Finding](#finding) | [Signs](../../claims/Yin_C_G0956_v1.md#signs) | Rational functions, simple poles, all eligible Laurent weights and (2). |
| [Finding](#finding) | [Weight](../../claims/Yin_C_G0956_v1.md#weight) | Global construction, degree, endpoint integrability and (3) for all s below g. |
| [Finding](#finding) | [Local groups](../../claims/Yin_C_G0956_v1.md#local) | Coloring, uniform contraction, symmetry, zeros and all estimates (4)–(6). |
| [Finding](#finding) | [Bounded changes](../../claims/Yin_C_G0956_v1.md#bounded) | Matching, projection, logarithm and (7) including general denominators. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0956_v1.md#limits) | All integer sequence, subsequence, grouping, choice and prefix assertions. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0956_v1.md#records) | Degree-ten strictness, arbitrary completion, resulting degree and limits. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the individual work only. |
| [Finding](#finding) | [Common problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure and unrestricted question only. |
| [Finding](#finding) | [Independent trace](../../claims/Yin_C_G0954_v1.md#trace) | Independent variable and excursion integral. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0955_v1.md#statement) | Difference rank at least two. |
| [Finding](#finding) | [Edge selection](../../claims/Yin_C_G0954_v4.md#sum) | Two-dimensional projection and nonparallel frequency lines. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, §1.2, pp. 1–4, centered formula (1.2) with boundary zeros. |
| [Finding](#finding) | [Projected phases](../../claims/Yin_C_G0934_v15.md#phase) | Individual logarithms, slope, jump and radial convergence only. |
| [Finding](#finding) | [Quotient theorem](../../claims/Yin_C_G0147_v198.md#gap) | Finite signed expansion at fixed norm bound for normalized integer pairs. |
| [Finding](#finding) | [Prefix comparison](../../claims/Yin_C_G0345_v956.md#statement) | Constant approximant and a fixed positive degree fraction. |
| [Finding](#finding) | [Prefix application](../../claims/Yin_C_G0345_v956.md#gap) | Integer conclusion for the whole polynomial. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0933_v35.md#records) | All competitors in (9), irreducibility and reciprocity below the strict threshold. |
| [Finding](#finding) | [Smyth](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Published p. 169, algebraic integer and multiplicative threshold in the record reduction. |
| [Finding](#finding) | [Degree-ten polynomial](../../ledger/Yin_L_G0462_v287.md#separation) | Coefficients and rational bracket for the exterior root only. |
| [Finding](#finding) | [Degree restriction](../literature/MRW08/Yin_U001.md#degree) | November 2007 author manuscript, pp. 2–3, strict interval in Theorem 1 at statement scope. |
| [Finding](#finding) | [Salem independence](../../claims/Yin_C_G0904_v81.md#spectrum) | One representative per inverse pair modulo torsion. |
| [Finding](#finding) | [Lehmer number](../../ledger/Yin_L_G0170_v1.md#lehmer-infinite-core-proof) | Trace quintic, irreducibility and root distribution only. |
| [Finding](#finding) | [Completion](../../claims/Yin_C_G0923_v1.md#completion) | Existence of a reversed monic cyclotomic completion at each finite depth. |
| [Finding](#finding) | [R1472](Yin_R_G1472_v1.md#finding) | Independent coverage of the comparison proof, including the lattice input. |
| [Finding](#finding) | [R2163](Yin_R_G2163_v1.md#finding) | Fixed height and degree fraction for the integer consequence. |
| [Finding](#finding) | [R2164](Yin_R_G2164_v1.md#finding) | Integer output and degree after construction. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Strict decrease and reciprocity. |
| [Finding](#finding) | [R562 v1724](Yin_R_G0562_v1724.md#finding) | Independence under Galois transport. |
| [Finding](#finding) | [R1197](Yin_R_G1197_v1.md#finding) | Integral positive and inverse factors for completion. |
| [Finding](#finding) | [R1954](Yin_R_G1954_v1.md#finding) | Boundary argument and convergence of normalized logarithms. |
| [Finding](#finding) | [R2437](Yin_R_G2437_v1.md#finding) | Scope of the independent trace comparison. |
| [Finding](#finding) | [R2441](Yin_R_G2441_v1.md#finding) | Scope of the rank comparison. |
| [Finding](#finding) | [R2440](Yin_R_G2440_v1.md#finding) | Scope of the edge comparison. |
