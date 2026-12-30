---
author: Yin
---

# Independent review of centered antiperiodic trace quotients

## Finding

At 2026-12-30T18:58 UTC I found **no mathematical gap** in the full statement and proof of [C992 v24](../../claims/Yin_C_G0992_v24.md#statement), including (1)–(15) and the scope of the final comparisons.
I reviewed the entire 28,119-byte working file of 30 December 2026 with SHA-256 `836A52CEE4B69870667FF00F7E216FD6BB6CF03E4CBC45B2437D3CEB9D4EA406`.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer in a fresh context and took no part in developing the proof.
The assignment supplied the fixed candidate, questions, Task context and the main agent's startup and adoption metadata.
I formed my first findings from the candidate and the cited mathematical passages with assessment histories withheld, before consulting the relevant decisions, earlier findings and source inspections.
I received no proof-development dialogue or author defense.
This finding covers the intermediate implications on hypothetical shrinking strict records and gives no Task verdict.

### Records and the signed window

The coefficient bound at total measure at most \(\log 2\) in C933 v35 gives finiteness at each degree bound, so shrinking forces \(d\to\infty\).
Strict decrease excludes a proper factor of positive measure and the cited reciprocity threshold applies eventually.
The roots are distinct nontorsion units in inverse pairs, giving \(P(0)=1\).
If \(L=\mathbb Q(x^m)\) were proper in \(\mathbb Q(x)\) for some \(m>0\), the conjugates over each embedding of \(L\) would have equal moduli.
For \(y=\mathrm N_{\mathbb Q(x)/L}x\) this gives total measure \(\mu/[L:\mathbb Q(y)]>0\) in smaller degree, contradicting strict decrease even at equality with \(\mu\).
Consequently two distinct roots cannot have torsion quotient.
At ceiling one and auxiliary degree one, C995 v1 gives supported alternating actions on the actual inverse labels and \(b=d/(2u)\ge d^{2/3}\) eventually.
These actions are taken first in the splitting field.
Successively adjoining generators extends each automorphism to an embedding of the given \(K\), and normality makes it an automorphism of \(K\).

For each \(\alpha\in i\), the exponent at index \(N\) comes from \(-N\) with a minus sign.
After multiplication by \(1-\alpha X\) the two finite sums contribute \(1-\alpha^NX^N\) and \(-\alpha^{-N}X^N+X^{2N}\).
The second half of the period cancels the factor \(1-X^{2N}\) from \(1-X^{4N}\).
Subtracting \(K_i\) from the sum of the two generating functions gives exactly \(-t_{i,N}v_NK_i\), including at \(N=1\).
Pairing inverses gives both products for \(D_S\), and differentiating the first gives \(Z_S=n-XD'_S/D_S\).
At \(x\in i\) only the term with \(\alpha=x^{-1}\) has a pole and its residue is \(-x\).
Nontorsion gives \(1+x^{2N}\ne0\) and \(v_N(x)=1/t_{i,N}\ne0\).
Thus the three residues for \(W_{i,N}\), its separate quotient and the shared quotient are \(x\), \(x/t_{i,N}\) and \(x/a\), respectively.
No other label contributes there and the period factors have only torsion zeros.

The trace recurrence gives the required congruence in both directions from the centered interval, including \(t_{i,N}\in\mathcal O_K^\times\).
For every \(4N_i\mid T\), the factor \(1+X^{2N_i}\) divides \(G\) integrally and each \(PK_i\) is integral by factor cancellation.
This proves integrality in (3) for unrelated periods.
In the shared case \(B(0)=1\) gives an inverse over \(\mathcal O_K[[X]]\).
Since \(Bf\) is already a polynomial over \(K\), its integrality is equivalent to divisibility of every nonnegative difference coefficient by the integral scalar \(a\).
The shift polynomial \((1+Z^{2N})D_S(Z)\) kills the two parts of the difference by its respective factors and has constant coefficient one.
It propagates the congruence backwards without division by a nonunit.

### Heights and changes on disjoint triples

The finite coefficient norm is multiplicative by reduction after scaling to norm one.
The integer orders weighted by \(\log\mathrm N\mathfrak p\) and all complex embeddings give the product formula with one division by \(D\).
Extension repeats the archimedean sum and scales the finite sum by the same relative degree.
The denominator \(B\) has unit leading coefficient, so all finite maxima of the integral pair are one.
Its measure is \(\mu\), since \(G\) has measure zero.
The roots of the monic common divisor are algebraic integers, so division preserves integrality and the denominator's leading coefficient \(-1\).
Among the remaining denominator roots only \(\Omega_S\) contributes to the mean measure, each once with \(h(x)=\mu/d\).
Factoring out each denominator gives both identities in (2).
For equal separate periods the numerator \(nD_S-XD'_S\) has constant term \(n\), and the mean log modulus of \(v_N\) is zero.
Jensen therefore gives \(I(f)\ge\log n-n\mu/d\).

For (6), the leading coefficient \(c\) of \(BU\) satisfies \(|c|_{\mathfrak p}\le\|U\|_{\mathfrak p}\) because \(\|B\|_{\mathfrak p}=1\).
The product formula bounds the mean log modulus of \(c\) below by \(-\Lambda(U)\).
Jensen applied to \(BU\) then costs exactly \(\mu\) on removing \(B\).
For (7), the coefficients of the independent signs are \(U_j/2\) at each regular evaluation.
Averaging \(|V+\eta w|^4\) gives \((|V|^2+|w|^2)^2+4(\operatorname{Re}(V\bar w))^2\le(|V|^2+3|w|^2)^2\).
The \(L^2\) triangle inequality and induction give the fourth moment bound \(9A^2\).
At least half the second moment lies on \(|Y|^2\ge A/2\), giving probability at least \(1/36\) by Cauchy–Schwarz.
With \(A\ge\sum_j|U_j|^2/4\), the geometric mean gives exactly \(\tfrac12\log(k/8)\) plus the mean of the individual log moduli.
A negative threshold is harmless for \(\log^+\).
All nonzero rational differences have integrable log modulus, so the averaging in (7) is legitimate.

Each summand is invariant under exchange of the roots of its label.
Disjoint three-cycles thus act independently on the summands even when their chosen lifts fail to commute.
Composition permutes the embeddings, preserving \(I\).
For separate periods a nonconstant triple changes at least one assignment.
A change involving zero changes the pole set, and equality of residues at two distinct positive assignments would force \(\beta_i^{M-N}=1\) or \(\beta_i^{M+N}=1\).
Thus every difference is nonzero and the integral conjugate numerators give \(\Lambda=0\) in (8).

For \(k\ge b/6\) the inequality \(q\le b^{3/2}/2\) transfers the logarithmic bound to \(q\).
Otherwise every block retains at least \(b-3k>b/2\) labels, so two different retained assignments could be enlarged to another disjoint nonconstant triple.
If none remain selected then \(q\le3k\).
In the other case the least positive retained exponent contributes at least \(b-3k\) to the first nonzero coefficient of \(V_0\).
Clearing the denominators preserves that coefficient and the logarithmic integral.
Jensen after removing the initial monomial gives the stated lower bound.
The identity \(K_i(X^{-1})=2-K_i(X)\) gives the sign and factor two in the reciprocal sum.
Since the integral of \(|v_N|^{1/2}\) is the same finite \(C_0\) for every \(N\), the deleted terms cost at most \(2\log(1+3C_0k)\).
The triangle inequality for \(V_0=-(f(X)+f(X^{-1}))/2-V_1\) costs at most another \(\log2+2I(f)\).
These estimates yield (3) also for \(k=0\).

### The scalar on four vertices

Each mixed triple gains a previously omitted label under either three-cycle, for both possible nontrivial membership counts.
For disjoint nonempty \(A,C\), a new pole from \(A\) isolates \(W_A\) among \(W_\varnothing,W_A,W_C\), and a new pole from \(C\) isolates \(W_C\).
The original function has a pole since \(S\ne\varnothing\).
Thus these columns have rank three, which is preserved by scaling by \(1/a_t\) and multiplying by \(B\).
Affineness of \(W_t\) gives (9) with signs \(+,-,-,+\).
A nonzero coefficient minor of the three independent polynomials is the coefficient of a monomial in the determinant at three independent variables.
The evaluation matrix therefore has nullity one over the rational function field.
The alternating cofactor vector and the vector in (9) span the same kernel, so every signed minor is nonzero and (10) has the prescribed signs.

Write \(r_t=a_t/a_\varnothing\).
Every minor has algebraic integer coefficients because \(B\) is rational and every \(Bf_t\) is a conjugate of the integral numerator.
For the same lexicographic monomial the coefficients are \(c\) and \(\epsilon_t r_tc\).
Their integrality gives \(\log^+|r_t|_{\mathfrak p}\le-\log|c|_{\mathfrak p}\), whose normalized sum is \(\ell\).
Successive leading coefficient bounds give mean log modulus at least \(\ell\) for \(M_\varnothing\).
The exceptional fibers of a nonzero leading coefficient polynomial are null by induction.
The positive part is bounded on the torus, so the integrated lower bound also controls the negative part at each step.
At embedding \(\sigma\), the maximum of the minor moduli divided by \(|M_\varnothing^\sigma|\) equals \(\max_s|\sigma r_s|\) almost everywhere and includes \(r_\varnothing=1\).
Expansion costs six terms, three denominator factors and at most twelve positive logarithms, giving the archimedean bound \(\log6+3\mu+12I(f)-\ell\) for each mean positive log ratio.
Adding the finite cost cancels \(\ell\) in (12), uniformly in \(K\).

When \(k\ge2\) a singleton can be paired with another singleton and any larger subset can be split into two nonempty parts.
Hence the bound holds simultaneously for all the ratios, with no factor for the number of subsets.
The family \(W_t/a_\varnothing=r_tf_t\) is affine and has cost at most \(I(f)+L_*\).
A new pole witnesses each nonzero single change, and the finite norm of its difference is at most \(\max(1,|r_{\{j\}}|_{\mathfrak p})\) by integrality after multiplication by \(B\).
Thus (7) gives \(\tfrac12\log(k/8)\le36I(f)+37L_*+\mu\).
This gives the first estimate in (4), with \(k=0,1\) immediate.

### Two degree bounds after removing the period

In (13), \(F=PU\) has degree at most \(d-1\) by cancellation of each linear denominator.
The factor \(X^NG/(1+X^{2N})\) has integral coefficients and leading coefficient \(-1\).
Long division into \(Bf\) therefore stays over \(\mathcal O_K\) and its remainder vanishes by the identity over \(K\).
This proves integrality even for a nonintegral \(a\).
At a selected root the residue of \(U\) is \(xt_{i,N}/a\), so \(F(x)=xP'(x)t_{i,N}/a\ne0\).
At every omitted root \(U\) is regular and \(F\) vanishes.
The bound \(|1/v_N|\le2\) almost everywhere gives (14) uniformly in the initial period.

For C904 v333 (2) the numerator is this \(F\) over \(P\), with span \(s=\deg F-\operatorname{ord}_0 F<d\), surviving set \(\Omega_S\) and proportion \(n/d\).
In its conditional product estimate each root has exactly \(Dn/d\) active embeddings by transitivity.
Discarding negative parts therefore costs \(d/n\), and the density bound at \(R=2\) costs three.
The product of the surviving \(F(x)\) is a nonzero algebraic integer, giving \(C_F\ge0\), and \(A_2\ge\mu\) makes the span term nonnegative.
C933 v212 (7) uses the same \(d\) shifts in length \(2d\) and the same subtraction \(2d\mu\) before division by \(d\).
Its fixed penalty \(2>1\) gives \(\beta_2\asymp G_P\gg\mu^{-1/3}\).
Thus \(3(I(f)+\log2)\ge(n/d)\beta_2\), including the full set where divergence of \(G_P\) absorbs the additive constant.

The omitted simple factors give a second monic division by \(P/D_S\) of degree \(d-n\).
The resulting \(Y\) is integral of degree at most \(n-1\), is nonzero at every root of \(D_S\), and forms a primitive Laurent pair with \(D_S\).
The finite maxima are one and the mean measure of \(D_S\) is \(n\mu/d\), proving (15).
For fixed \(H\ge0\) with \(I(f)\le H\), C904 v287 (6) thus applies with ceiling one, height bound \(H_0=1+H+\log2\), length two and \(L=n\).
Writing \(s_0=\mathcal N(H_0)\), its total support bound is \(s_0\) and the width is bounded by \(2s_0 n\).
The block requirement \(b-s_0+1\ge64s_0^2\log(2s_0)\) holds eventually.
The width times height is at most \(2s_0 n\mu/d\le2s_0\mu\), eventually at most \(1/(16s_0^2)\).
These thresholds depend only on the fixed cost and the record data.
The single combination with coefficients \((0,1)\) vanishes on exactly \(q\) inverse labels, so (5) follows without counting any label twice.

### Rates, comparisons and evidence

For \(k<b/6\) in the shared case, maximality leaves constant membership in each remaining block.
The union of the \(r\) blocks with selected remainder differs from \(S\) on at most \(3k\) labels.
Since \(q\ge r(b-3k)\) and \(d=2bu\), we have \(r/u\le2n/d\).
When \(q=o(b)\), the bound \(k\le q\) forces this small-\(k\) case with \(r=0\) eventually, giving \(q\le3k\).
The case \(k\ge b/6\) again gives the logarithmic estimate in \(q\).
For a growing union of whole blocks one can have \(k=0\).
Equation (5) excludes every bounded-cost subsequence as \(q\to\infty\), leaving the uniform logarithmic rate for the shared construction open.

Under the additional earlier-degree inequality in C904 v310 (1), the unreduced pair has height \(H=\mu+I(f)\) and the actual pole count is \(q\).
For \(q\ge b/2\), both alternatives in its (2) imply \(\log d\ll e^{12H}\), giving the stated \(\tfrac1{12}\log\log d-O(1)\) bound.
This selection enters only that comparison.
For a single label the negative log part of each linear denominator integrates to at most \(\log2\) by subtracting its mean logarithm from its positive part.
The two terms, the triangle inequality and the period factor cost at most \(4\log2\) in total.
C992 v23 concerns a fixed quadratic and a Fourier norm, and v14 supplies the window comparison.
The sign and quotient here were checked directly.
An integral correction to a period numerator can change its constant coefficient and destroy the factor \(X^N\) in (13).
The argument leaves general periodic representatives unresolved.

I checked the cited decisions at the used versions and the independent coverage of C904 v333 (2) and v287 (6) in R2938 and R2225.
The respective mathematical texts preceding the assessment histories, with LF line endings and a single final newline, match the hashes in those findings.
I used the local source inspections for total measure, Jensen including boundary zeros, absolute height and the finite splitting field statements at their recorded depths.
The degree factor in the height comes from Smy08 and the local place calculation.
ODo07 supplies attribution for the Boolean estimate, whose complex affine case is proved locally.
I did not re-audit the original external proofs or the entire ancestry of the adopted intermediate results.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C992 v24 statement](../../claims/Yin_C_G0992_v24.md#statement) | I checked all hypotheses, the two scalar choices, the uniformity and the conclusions in (1)–(5). |
| [Finding](#finding) | [C992 v24 context](../../claims/Yin_C_G0992_v24.md#origin) | I checked the roles of the quadratic example, centered powers and the two degree estimates. |
| [Finding](#finding) | [Signed window](../../claims/Yin_C_G0992_v24.md#window) | I checked the exact subtraction, both residues, independent periods and the bilateral congruence. |
| [Finding](#finding) | [Joint heights](../../claims/Yin_C_G0992_v24.md#places) | I checked the finite maxima, common division, denominator measures and the equal-period bound. |
| [Finding](#finding) | [Disjoint cycles](../../claims/Yin_C_G0992_v24.md#cube) | I checked (6)–(7), the complex moment inequality and the action of the lifts. |
| [Finding](#finding) | [Separate periods](../../claims/Yin_C_G0992_v24.md#periods) | I checked every type of change, (8), maximality and the two estimates for the reciprocal sum. |
| [Finding](#finding) | [Shared scalar](../../claims/Yin_C_G0992_v24.md#scalar) | I checked the rank in (9), all cofactors and both contributions to the height in (10)–(12). |
| [Finding](#finding) | [Removing the period](../../claims/Yin_C_G0992_v24.md#division) | I checked integral division, the surviving values, the span and the fixed penalty in (13)–(14). |
| [Finding](#finding) | [Reduced pair](../../claims/Yin_C_G0992_v24.md#labels) | I checked coprimality, (15), the two thresholds and the count for a single combination. |
| [Finding](#finding) | [Rates and limits](../../claims/Yin_C_G0992_v24.md#limits) | I checked the block counts, conditional rate, one-label bound and limitation to centered lists. |
| [Finding](#finding) | [C992 v23](../../claims/Yin_C_G0992_v23.md#exception) | I checked the fixed quadratic, trace modulus and antiperiodic representatives as context. |
| [Finding](#finding) | [C992 v14](../../claims/Yin_C_G0992_v14.md#window) | I compared the two geometric sums and the change of sign in the present window. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked the strict record convention, the reciprocal tail and the norm descent for powers. |
| [Finding](#finding) | [C995 v1 hypotheses](../../claims/Yin_C_G0995_v1.md#statement) | I checked the auxiliary degree choice and the record hypotheses for the group action. |
| [Finding](#finding) | [C995 v1 actions](../../claims/Yin_C_G0995_v1.md#actions) | I checked the lower bound on block size and the supported even permutations on inverse labels. |
| [Finding](#finding) | [C904 v284](../../claims/Yin_C_G0904_v284.md#statement) | I checked the joint height (1) and the explicit integer (3) at the enlarged height bound. |
| [Finding](#finding) | [C904 v313](../../claims/Yin_C_G0904_v313.md#places) | I checked the product formula, finite norms, extension weights and cancellation in (7). |
| [Finding](#finding) | [C904 v312](../../claims/Yin_C_G0904_v312.md#cube) | I checked the affine specialization and the extra finite cost needed for the moving scalar. |
| [Finding](#finding) | [C904 v333](../../claims/Yin_C_G0904_v333.md#statement) | I checked (2) at penalty two with the numerator after removing the period and before cancelling omitted roots. |
| [Finding](#finding) | [C904 v333 resultant](../../claims/Yin_C_G0904_v333.md#mixed) | I checked the degree loss and sign in the weighted resultant bound (8). |
| [Finding](#finding) | [C904 v333 products](../../claims/Yin_C_G0904_v333.md#products) | I checked the incidence count, the surviving product and the proportion in (2). |
| [Finding](#finding) | [C933 v212 majorant](../../claims/Yin_C_G0933_v212.md#statement) | I checked the common energy normalization and the definitions of the mean and signed penalty. |
| [Finding](#finding) | [C933 v212 records](../../claims/Yin_C_G0933_v212.md#records) | I checked (7) for the stated Gram determinant and fixed penalty greater than one. |
| [Finding](#finding) | [C904 v287 hypotheses](../../claims/Yin_C_G0904_v287.md#statement) | I checked the unit, full power degrees, ceiling one, inverse labels and joint height. |
| [Finding](#finding) | [C904 v287 rank](../../claims/Yin_C_G0904_v287.md#rank) | I checked the block and width conditions for full minors in (3). |
| [Finding](#finding) | [C904 v287 exact zeros](../../claims/Yin_C_G0904_v287.md#determinant) | I checked how (5) counts distinct inverse labels for arbitrary coefficients. |
| [Finding](#finding) | [C904 v287 combinations](../../claims/Yin_C_G0904_v287.md#simultaneous) | I checked (6) for the primitive pair of length two at degree bound twice the label count. |
| [Finding](#finding) | [C904 v310](../../claims/Yin_C_G0904_v310.md#statement) | I checked the extra selection and both alternatives for the actual poles of the unreduced pair. |
| [Finding](#finding) | [R2938](Yin_R_G2938_v1.md#finding) | I checked the fixed input and independent scope for C904 v333 (2), including full survival. |
| [Finding](#finding) | [R2225](Yin_R_G2225_v1.md#finding) | I checked the fixed input and independent scope for C904 v287 (6), including the summed support bound. |
| [Finding](#finding) | [Den09, arXiv v1, §1](../literature/Den09/Yin_U001.md#mahler-measure) | I checked probability arclength, natural logarithms, the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59, TIFR edition, Part I, §1.2](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the centered formula (1.2) and the recorded treatment of boundary zeros. |
| [Finding](#finding) | [Smy08, arXiv v2, §1](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | I checked division by the minimal degree and the weights for absolute logarithmic height. |
| [Finding](#finding) | [ODo07, Lecture 16](../literature/ODo07/readme.md#boolean-hypercontractivity-attribution) | I checked the uniform sign convention and attribution to Theorem 1.1. |
| [Finding](#finding) | [Mil22, Kea Books, 2022](../literature/Mil22/readme.md#finite-splitting-field) | I checked the scope of Propositions 2.7 and 3.2 and Theorem 3.10 for finite normal separable fields. |
