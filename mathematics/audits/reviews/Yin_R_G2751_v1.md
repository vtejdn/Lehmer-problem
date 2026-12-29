---
author: Yin
---

# Weighted moments from the leading coefficients of two sections

<a id="finding"></a>
## Independent review of C986 v31

At 2026-12-29T20:41 UTC I found the full statement and argument of [C986 v31](../../claims/Yin_C_G0986_v31.md#statement) supported, including (1)–(11) and the stated variants.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in developing the proof.
I verified the supplied SHA-256 digest `0CDEAB5CB32F6D8BE5A199D239BB0CF6FF6B2C4C9582A6B9D6D24450AD53089B` of the unassessed file.
I formed and reported my first findings from that text and the necessary mathematical passages before consulting decisions, review findings, source evidence or the research context.

### Height and order selection

Clearing negative exponents in each pair by the same shift preserves the height and every order at a nonzero point.
Both quotients are nonconstant, so the common presentation applies separately with either complex determinant-one matrix.
The real reduction adds at most \(\tfrac12\log 2\) and a unimodular basis has a row with \(a_i\ne0\).
Its measure is at most \(2H+O(1)\).
The improved box contains at most \(\exp(O(e^{8H}))\) distinct exponents.
The coefficient bound for the same multiplier applies to this row and to \(T_i\), giving (5) without a term depending on \(m(G_i)\).
Independence gives a nonzero minor of \(U_i,V_i\), equal to \(a_i\) times an integer minor, so (5) controls \(\log|a_i|\) as well.

At a nonzero point the two order differences in (6) prescribe exactly the pole orders after cancellation.
Dividing \(E\) by \(a_1a_2V_1(z^q)V_2(z^q)\) leaves \(Y_1(z^q)-z^aY_2(z^q)\) plus terms regular there.
The power map has nonzero derivative, so the strict inequality in (6) selects exactly the required ratio of leading coefficients, even with common zeros of the rows.
The two products have distinct residues for either sign of \(a\).
Thus all five rows are nonzero and the selection contains \(\alpha\).
Each fiber contributes at most \(g\) points, since their ratios lie in the intersection of the groups of \(q\)-th and \(|a|\)-th roots of unity.
Galois invariance and the power law for absolute height give (7), with the leading coefficients of primitive polynomials included.
Counting each common pole \(l\) times in either denominator likewise gives \(0<\lambda\le gB/(ql)\).

Removing the two translations shifts both terms of \(E\) equally.
In the concatenated box each product uses each block once, and the coordinate for \(a\) is zero or one.
One representative per exponent realizes the five specialized rows with the stated lengths.
Condition (6) selects entire nonzero order vectors, so C147 v303 applies to a nonempty selection.
Its parameter is \(O(e^{4H}(e^{4H}+\log(2+B)))\), with no restriction on \(B\).
Monotonicity then gives the first inequality of (4).
For \(B\le1\), the lower bound \(\lambda\gg(1+H)^3e^{-24H}\) gives \(\log(2+1/\lambda)\ll1+H\).
Taking the inverse twelfth power leaves a factor \((1+H)^{-1/4}\) which absorbs \(\log^{1/4}(2+1/\lambda)\).

### Sections, weights and records

The full product of rotations and the product omitting the identity have algebraic integer coefficients fixed by every Galois automorphism.
Rotation invariance of the full product gives \(D_0\) with \(m(D_0)=q\mu\).
Finite Fourier inversion works as a rational identity.
At \(\alpha\) only the identity summand contributes to order \(l\).
The common factor from changing local variables cancels, leaving the ratio \(\alpha^{k-j}\beta^{d_k-d_j}\) in (9) for arbitrary integer shifts.
This also proves that every numerator is nonzero.
Every common nontorsion pole of the shifted sections of order \(l\) has at least one original pole of order at least \(l\) above it.
Different fibers use distinct poles, so \(g=1\) gives \(\lambda\le\mu_l\), including the edge from \(q-1\) to zero.
Galois invariance and multiplicity in \(T\) give \(0<\mu_l\le\mu/l\).
Injectivity on nontorsion poles suffices because every preimage of a nontorsion point is nontorsion.
For a single irreducible nontorsion denominator factor, degree preservation gives that injectivity on its conjugates.

Measurable branches on a half-open angular interval realize the minimum defining \(W\).
The average of a fiber sum is \(q\) times the circle average, which gives \(\Delta\le q\delta\).
For \(r=p/2\le1\), concavity costs \(q^{1-r}\) on the section side and the normalized sum of squares contributes \(q^{-r}\) before subadditivity.
This yields (10) for nonnegative integrals, including infinite moments.
For an eligible class the difference from a monomial cannot vanish identically because of the pole.
When both moments are finite, \(t>0\) and \(X_i=W\max(1,|S_i-C_i|^p/t^p)\) has integrable logarithm by the finite loss and the integrable logarithms of rational functions.
Since \(\int X_i\,d\nu\le1+R_i/t^p\le2\), the tangent line to the logarithm at two gives \(\int\log X_i\,d\nu\le\log 2\).
The determinant-one matrices thus give \(e^{2H}\le e^{2q\mu}t\exp(2(\Delta+\log 2)/p)\).
If the lower bound is \(cL(\mu_l)\), a uniform constant in (11) is \(\min(1,c^2)e^{-4}/4\).
An infinite moment already exceeds this threshold.
The eligible classes below it are disjoint from their translate by one, even for \(q=2\).
This leaves at least \((\lceil q/2\rceil-b)_+\) classes above or at the threshold.
The function \(L\) decreases, giving both versions of (1).

On a shrinking sequence of strict records, a factorization would give a lower-degree positive competitor of no greater measure.
Degree loss under any power would likewise give such a competitor by taking the relative norm, since the conjugates over the power have equal modulus.
The record has nonzero constant coefficient, so clearing Laurent powers and using primitive divisibility makes every root an actual pole for every admissible \(F\).
For \(q=\lfloor1/(\mu+\delta)\rfloor\) in the stated range, \(q\ge2\), \(q\asymp1/(\mu+\delta)\) and \(q\max(\mu,\delta)\le1\).
Each class counted by \(b\) consumes at least two support elements, so the permitted correction has \(b\le q/4\).
Hence (2) holds uniformly, including \(\mu+\delta=1/2\), and \(\delta=O(\mu)\) gives the claimed exponent.
The truncating weight has finite logarithmic loss for each \(A>0\).
When \(\mu+\delta\le1/2\), comparison with \(K/\mu\) gives \(\mu+\delta\gg_K\mu L(\mu)^2\), which absorbs the subtracted \(\mu\) for sufficiently small \(\mu\).
Otherwise \(\delta>1/2-\mu\) suffices for (3), independently of \(A\).

### Sources and limits

I found no unresolved direct mathematical or source input.
I checked the selected decisions and applicable independent bindings for the presentation, order selection and record descent.
I used the recorded source inspections for the Mahler and height conventions and Gauss's lemma.
The earlier progression arguments concern hyperbolic units, but only their finite transform and ratio calculations enter the comparison.
The return count supplies context only.
I did not reread the external originals, reprove all transitive inputs, verify development history or review Task completion.
The estimates supply no upper construction or existence of shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0986_v31.md#origin) | Comparison of progression ratios and the return count with selection by pole orders. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0986_v31.md#statement) | All hypotheses and conclusions (1)–(3), both height parameters, correction classes and uniformity. |
| [Finding](#finding) | [Height](../../claims/Yin_C_G0986_v31.md#heights) | Both bounds in (4), arbitrary independent complex changes, pole multiplicities and unrestricted denominator cost for the first bound. |
| [Finding](#finding) | [Integer rows](../../claims/Yin_C_G0986_v31.md#rows) | Common multiplier, adapted combination, (5) and the nonzero minor. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0986_v31.md#selection) | Five specialized rows, (6)–(7), full order classes and inversion of the bound. |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0986_v31.md#sections) | Integral product, finite transform, leading ratios (8)–(9) and the height sum over distinct preimages. |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0986_v31.md#moments) | Fiber weights, (10)–(11), all positive exponents through two, infinite moments and cyclic count. |
| [Finding](#finding) | [Records](../../claims/Yin_C_G0986_v31.md#records) | Degree preservation, nondivisibility, floor and support bounds, both loss ranges and variable thresholds. |
| [Finding](#finding) | [Presentation](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegative height, complex reduction and (4)–(5) for both pairs. |
| [Finding](#finding) | [Adapted rows](../../claims/Yin_C_G0147_v293.md#digits) | Unimodularity and (6) after real reduction. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0147_v293.md#recover) | One multiplier for every nonzero integral combination. |
| [Finding](#finding) | [Improved box](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with the same integrality and coefficient conclusions. |
| [Finding](#finding) | [Order classes](../../claims/Yin_C_G0147_v303.md#statement) | Equation (2) for the nonempty union of full order classes of five rows. |
| [Finding](#finding) | [Finite transform](../../claims/Yin_C_G0345_v664.md#sections) | Collection by residues and Fourier inversion only. |
| [Finding](#finding) | [Ratio comparison](../../claims/Yin_C_G0345_v665.md#separation) | Values at a powered root with a single conjugate above it. |
| [Finding](#finding) | [Return count](../../claims/Yin_C_G0147_v297.md#statement) | Bounded-height comparison in the motivation only. |
| [Finding](#finding) | [Record descent](../../claims/Yin_C_G0933_v35.md#records) | Strict minima (9), irreducibility, nonzero constant coefficient and all positive powers. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, boundary zeros, primitive factors, positivity and scaling of absolute height. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over the integers and primitive divisibility after clearing Laurent shifts. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Coverage of C147 v293 for the real reduction, adapted basis and common coefficient estimate. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Coverage of the sharpened box for arbitrary changes in C147 v310. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Coverage of C147 v303 for arbitrary finite lists and realized classes. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of the strict-record descent in C933 v35 only. |
