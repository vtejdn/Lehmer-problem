---
author: Yin
---

# Weighted energy after removing Laurent polynomial sections

<a id="finding"></a>
## Independent review of C986 v35

At 2026-12-29T21:13 UTC I found the full statement and argument of [C986 v35](../../claims/Yin_C_G0986_v35.md#statement) supported, including the two alternatives for (3), the final level hypothesis for (4) and the example.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in developing the proof.
I checked the file with SHA-256 digest `11D8652B960D0674D284ED6096ADBAE25B96A2876B393138ACBB6F282132B3FE`.
I formed and reported my initial findings from that text and the relevant mathematical arguments of C986 v32, C986 v33 and C147 v131 before reading assessments, prior reviews, source findings or the cited research context.

### The tree and its fourth moment

Multiplication by \(P(z^r)\) acts separately and injectively on each residue class modulo every \(h\mid g\).
Thus collecting a Laurent polynomial in finer classes recovers precisely the descendants of an inactive node, and the final occupied classes of each \(B\) agree with those of its numerator.
An active parent cannot be a sum of two Laurent polynomials, so it has one or two active children.
This proves the count inequalities and partitions the sum as in (1), with disjoint residue sets even for polynomials retained at different levels.
With at most \(s\) terms, each \(B\) satisfies \(\|B\|_4^4\le\|B\|_\infty^2\|B\|_2^2\le s\|B\|_2^4\).
The list at an earlier level is a sublist of the final one, so individual bounds imply (2) at every level.

At a node of level \(d<h\), rotation by \(\exp(\pi i/d)\) preserves both measures and acts on the two child sums by opposite unit scalars.
The averaged fourth power has mixed terms bounded by \(6|U|^2|V|^2\), including for complex values, giving (5) by Cauchy–Schwarz.
For two active children the difference between the right and left sides of the numerical inequality following (6) is
\[
   (\sqrt{l_1}u-\sqrt{l_0}v)^2+2(\sqrt{l_0}-\sqrt{l_1})^2uv\ge0.
\]
For one active child the corresponding difference is \((9l-1)v^2+18(l-\sqrt l)uv\ge0\).
The leaf bound also holds when a contribution is set to zero.
This proves (6) independently of the depth, including one active path and \(h=1\).
The comparison with C147 v131 concerns its conditional cancellation across residue layers only.

### The two weights

Measurable angular branches give the fiber averages, and changes on null sets affect only null sets of fibers.
We can take \(0<w\le1\) everywhere and discard the finitely many fibers meeting poles.
Powering preserves probability arclength and integration of nonnegative fiber averages, including at infinite energy.
For the global estimate take finite energy and assume (2) and \(sl_h\delta\le2^{-10}\) at the chosen level.

Write \(l=l_h\) and \(x=\sqrt{ls\delta}\le1/32\).
With active contributions zero, (6), (2) and orthogonality give \(\|A_h\|_4^2\le3\sqrt{ls}\|A_h\|_2^2\).
Since \((1-w)^2\le-\log w\), (7) costs at most \(3x\|A_h\|_2^2\).
The mean of \(1-w\) is at most \(\delta\), giving \(\nu(G^c)\le4l\delta\).
On each good fiber Parseval and Cauchy–Schwarz bound the loss of \(R_h\) by a quarter of its unweighted energy.
Its weighted energy is at most \(2E+2\|A_h\|_2^2\), so this comparison gives square integrability on \(G\) before expanding the unweighted square there.
Orthogonality on the complete fibers of \(G^c\) allows Cauchy–Schwarz separately for each \(B\) in (8), costing at most \(2x\|A_h\|_2^2\).
The unweighted cross term on \(G\) vanishes, and the subtracted loss is at most twice the sum of the two individual losses.
Thus at least half the unweighted \(R_h\) energy on \(G\) remains, and \(E\ge(1-8x)\|A_h\|_2^2\) with \(1-8x\ge3/4\).
The weighted energy of \(R_h\) is therefore at most \(14E/3\).
The fiber weight of v32 for \(R_h\) uses just its \(l\) occupied classes, with each coefficient at most \(l/h\) and weight one on zero fibers.
Convexity of the negative logarithm gives \(\Delta\le l\delta\), and the energy identity gives (9) without any separation assumption on the roots.

Under the second hypothesis, reduction modulo \(h\) can only decrease each polynomial's occupied count.
On a fiber, the supremum of its squared modulus is at most \(s\) times the mean square, and each active term has constant modulus.
The numbers assigned in (6) therefore sum to \(\sqrt{s}\langle|Y|^2\rangle_y\) by orthogonality, giving (10).
For positive mean logarithmic loss \(b(y)\), the fraction of points with \(w<W(y)\) is at most \(1/(36ls)\), and for zero loss this set is empty.
By Cauchy–Schwarz the contribution of these points to the mean square is at most \(\sqrt{9ls/(36ls)}\langle|Y|^2\rangle_y=\tfrac12\langle|Y|^2\rangle_y\), including on zero fibers.
Integrating yields (11) with loss \(36ls\delta\) regardless of the number of terms in each final class.

### The stopping rule and example

Each active section has an integral Laurent numerator and a nontorsion pole after cancellation, and the full denominator has measure \(\mu\) by invariance under powering.
At a level with \(sl_h\delta\le2^{-10}\), the common loss \(\Delta\le36\cdot2^{-10}\) keeps the exponential in v32 (5) bounded below by an absolute positive constant.
Summing over the \(l_h\) sections proves (12).
At \(g\), raising to the odd power \(r/g\) is injective within each dyadic fiber, so at most two distinct denominator roots lie there.
For each active section choose the image of any pole in \(\mathbb C^\times\) and the maximum remaining order \(k\) in that fiber.
The maximum is attained once or twice, even with repeated roots or partial cancellation.
In v33 (1) the sum of absolute heights satisfies \(0<\mu_k\le\mu/k\), so \(L(\mu_k)\ge L(\mu)\).
When \(\mu+\Delta\le1/2\), the common dyadic \(q\) exceeds \(1/(2(\mu+\Delta))\) and has \(q\ge2\) and \(q\mu,q\Delta\le1\).
Summation proves (13), and in the complementary range (12) suffices since \(1/(\mu+\Delta)<2\).
With (2) at \(g\) alone and \(sl_g\delta\le2^{-10}\), (9) gives (4) since \(l_g/(\mu+l_g\delta)\ge1/(\mu+\delta)\).

For (3), if \(s\delta>2^{-10}\) the single quotient estimate suffices because \(\delta\le1/2\) and \(1/(\mu+s\delta)<2^{10}\).
Otherwise level one is eligible.
If the last eligible level is \(g\), then \((\mu+\Delta)/l_g\le36(\mu+s\delta)\), including \(\delta=0\).
If it is smaller, \(2sl_h\delta>2^{-10}\) gives \(l_h>2^{-11}/(s\delta)\), enough in (12).
All constants are absolute.
For powers of an irreducible denominator the maximal dyadic reduction in v33 preserves the full measure and supplies the required root bound, with the respective conditions on the resulting sections still in force.

In the example clearing the denominator gives an integral Laurent numerator congruent to one modulo \(P(z^g)\).
The class zero retains a pole throughout, and the summand indexed by \(a\) first separates at \(2^{a+1}\) and occupies the single final residue \(2^a\).
Thus \(2^j\) has \(j+1\) occupied classes for \(0\le j\le n\), giving the minimum fraction \(1/(n+1)\) of v32 while (3) applies with \(s=1\).

### Sources and limits

I found no unresolved direct source or proof obligation.
The mathematical texts preceding the assessment histories in the selected proved versions of v32 and v33 match the digests in R2755 and R2756 respectively.
The adoption of those same v32 passages satisfies the condition recorded in R2756.
I used the recorded Den09 convention for total measure and the Smy08 convention for the absolute heights in v33.
I did not recheck original publications, all transitive proofs, private assignment history or Task completion.
This proof does not give a uniform bound of order \(L(\mu)^2/(\mu+\delta)\) for unrestricted polynomial sections.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Motivation](../../claims/Yin_C_G0986_v35.md#origin) | Loss from counting all occupied classes and comparison with fourth moments on filtrations. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0986_v35.md#statement) | All quantifiers, (1)–(4), separate sufficient conditions, sparse terms and powers of irreducibles. |
| [Finding](#finding) | [Fourth moments](../../claims/Yin_C_G0986_v35.md#fourth) | Both measures, complex phases, both branches of the induction and (5)–(6). |
| [Finding](#finding) | [Circle norms](../../claims/Yin_C_G0986_v35.md#global) | Equations (7)–(9), integrability on good fibers, orthogonality and constants. |
| [Finding](#finding) | [Finite fibers](../../claims/Yin_C_G0986_v35.md#finite) | Equations (10)–(11), class counts, exceptional fibers and zero loss. |
| [Finding](#finding) | [Stopping](../../claims/Yin_C_G0986_v35.md#stop) | Equations (12)–(13), choice of power and level, both conclusions and all loss ranges. |
| [Finding](#finding) | [Example](../../claims/Yin_C_G0986_v35.md#example) | Pole persistence, first separation, occupied counts and uniformity for arbitrary nonzero integral Laurent polynomials. |
| [Finding](#finding) | [Section counts](../../claims/Yin_C_G0986_v32.md#statement) | Normalization, active and occupied counts and the minimum fraction. |
| [Finding](#finding) | [Fiber weight](../../claims/Yin_C_G0986_v32.md#weight) | Parseval, pointwise bound, loss and energy identity in (4) for the active sum. |
| [Finding](#finding) | [Single section](../../claims/Yin_C_G0986_v32.md#individual) | Equation (5) for a nontorsion pole and a denominator of measure at most one half. |
| [Finding](#finding) | [Earlier stopping rule](../../claims/Yin_C_G0986_v32.md#splitting) | Comparison of losses when few occupied classes retain a pole. |
| [Finding](#finding) | [Two maximal poles](../../claims/Yin_C_G0986_v33.md#statement) | Equation (1) with the actual maximum pole order, common weight and dyadic power. |
| [Finding](#finding) | [Dyadic orbit](../../claims/Yin_C_G0986_v33.md#dyadic) | At most two roots over a powered value after excluding opposite roots. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0986_v33.md#application) | Preservation under an odd substitution and the maximal dyadic reduction for positive powers of irreducibles. |
| [Finding](#finding) | [Earlier fourth moment](../../claims/Yin_C_G0147_v131.md#fourth) | Comparison with conditional cancellation in the residue filtration only. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithmic measure on the probability circle and integrable logarithms. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, absolute height versus total measure for the pole sum in v33. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of v32 for the weight, single quotient bound and counts. |
| [Finding](#finding) | [R2756](Yin_R_G2756_v1.md#finding) | Independent coverage of v33 for (1), dyadic fibers and reduction using the accepted v32 inputs. |
| [Finding](#finding) | [R1384](Yin_R_G1384_v1.md#finding) | Identification of the earlier conditional cancellation only. |
| [Finding](#finding) | [Section question](../../strategies/Yin_S_G0064.md#sections) | Identification of the question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Lehmer's problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and scope of the unrestricted question only. |
