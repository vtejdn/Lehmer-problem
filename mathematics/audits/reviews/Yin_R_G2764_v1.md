---
author: Yin
---

# Weighted estimates for a quotient with a nontorsion pole

<a id="finding"></a>
## Independent review of C986 v39

At 2026-12-29T21:56 UTC I found the full statement and argument of [C986 v39](../../claims/Yin_C_G0986_v39.md#statement) supported, including (1)–(10) and the uniformity assertions.
Sheng Yin is the human record author.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my first findings from the unassessed claim before consulting the earlier claims, decisions, reviews, source evidence or research context.
I read (3) with the standing restriction \(0\le\delta\le1\).
I verified that the only subsequent change made this restriction explicit and checked the resulting text at SHA-256 `23525582F14AB60AC24BC8F7323C616315D3EE5B0D9A5156450B88FCB6C9FC1E`.

### Denominator and powers

The extreme coefficients of the shifted denominator are units since both are bounded in modulus by \(e^{1/2}<2\).
The monic common denominator from the rotation product in v31 can therefore be reduced as in v38 by monic division, keeping integral Laurent numerators even with common factors.
The vector of leading coefficients at order \(l_\beta\) has \(s_\beta>0\) nonzero entries, so its Fourier transform is nonzero and the least common denominator has order exactly \(l_\beta\).
The rotation formula excludes extra nontorsion roots.
The monic denominator has total measure \(M_h\) by Galois invariance and the absolute height formula.
The \(s_\beta\) maximal poles each cost at least \(l_\beta h_{\rm abs}(\beta)/h\) in the height sum for \(T\), proving \(0<\rho_hM_h\le\mu\).

Above a square the old points have the same height and the new height is twice this value.
Twice the larger pole order lies between the sum of the orders and twice their sum, including a missing point of order zero.
This proves (7).
Only finitely many mergers are possible, after which \(M_h\) doubles at every step.
Since \(M_1\le1/2\), the first crossing satisfies \(1\le M_H<2\), whence \(\tau\le\rho_H\le\mu\).
For \(Y(z^g)\) with \(g\) dyadic, each old nontorsion pole gives \(g/h\) distinct images with \(h\) maximal preimages each when \(h\mid g\).
Their heights scale by \(h/g\).
When \(g\mid h\), each old maximal count at \(h/g\) is multiplied by \(g\) while the image and order stay fixed.
Thus the first crossing becomes \(gH\) and the minimum density stays \(\tau\).

### The correction and the two stops

At \(h\mid h_*\), writing \(j=i+ah\) makes the correction in section \(i\) a sum of terms \(y^a C_j(y^{h_*/h})\).
This uses at most \(b\) indices even for arbitrary measurable coefficients finite almost everywhere.
Measurable inverse branches give the fiber averages, and the finite power maps take null sets to null sets in both directions.
At a common zero of the corrected fiber, Fourier inversion makes every corrected section zero there, so setting \(W_h=1\) works even on a set of positive measure.
Elsewhere the denominator of \(W_h\) is \(h\sum_i|Z_{h,i}|^2\), while each squared value is at most \((N_h+b)\sum_i|Z_{h,i}|^2\).
Convexity and the nonnegativity of the individual losses give the bound in (8).
Integrating the nonnegative fiber averages gives its energy identity also at infinite energy.

Splitting a rational section into even and odd parts gives one or two nonzero children for each nonzero parent and none for a zero parent.
Thus \(N_1=1\) and \(N_h\le N_{2h}\le2N_h\).
At the first stop \(N_h\delta\le2\), including \(h=1\) and a tie at \(h_*\), so \(b\delta\le1/100\) gives \(\Delta_h\le2+1/100\).
If \(N_h\delta\ge1\), then \(b\le N_h/100\).
Jensen gives at least \(e^{-2M_h-\Delta_h}\) for each unchanged nonzero section by integrality of its numerator.
Since \(M_h<2\), their sum is \(\gg N_h\ge1/\delta\).

Otherwise \(h=h_*\), also when \(\delta=0\).
The exceptional active indices number at most \(b\le1/(100\rho_h)\).
Equation (2) of v38 permits equal weights \(W_h\) on the other active indices with this finite loss and no restriction on \(h\mu\).
Removing their common exponential factor gives (9), since \(L(\rho_h M_h)\ge L(2u)\gg L(u)\) for \(0<u\le1\).
This proves (3) at every allowed power.
At a minimizing power the residues of the Laurent exponents in (1) satisfy (2) because \(\tau\le\mu\), and \(R\) is increasing.
This gives (1) with the loss dependence in v34.
For shrinking strict records v31 gives the full \(1/R(\mu)\) scale even at \(\delta=O(\mu)\) under its nondivisibility and support conditions.

### Proper fractions

Taylor expansion at zero selects only nonnegative exponents in each section.
The finite rotation formula in v31 holds before imposing its unique maximum hypothesis and also holds trivially for \(h=1\).
It gives vanishing at infinity and excludes torsion poles.
A section with no nontorsion pole would thus be an entire rational function vanishing at infinity, hence zero.

With \(h_*=H\) and no correction, reaching \(H\) below the count threshold gives \(\gg1/R(\mu)\) by (9), sufficient for (4).
At a count crossing, applying v38 again with no deletions gives \(E\delta\gg x/t\) since \(\rho_h M_h\le\mu\).
For \(M_h\le1/2\) each nonzero section satisfies v32 (5) with denominator \(D_h\), an actual nontorsion pole and finite \(\Delta_h\).
The bound there needs no smallness of \(M_h+\Delta_h\).
For \(1/2<M_h<2\) the Jensen bound suffices since \(L(M_h)\) is bounded.
Summing and using \(N_h\delta\ge1\) gives \(E\delta\gg L(M_h)^2\ge L(1/t)^2\), the second term in (10).

For \(x>2\), the first term at \(t_0\) is \(x^{1/7}\log^{3/7}(2+x)\).
The second gives the same order there since \(\log(2+t_0)\asymp\log(2+x)\), and the terms are respectively decreasing and increasing in \(t\).
For \(x\le2\) the extra numerator in (4) is bounded.
The logarithmic derivative of \((1+x)^{-6/7}\log^{3/7}(2+x)\) is negative because \(2(2+x)\log(2+x)>1+x\).
Substituting \(x=K L(\mu)^2\) for the worst loss \(\delta\le K\mu\) leaves \(\mu^{-1} L(\mu)^{2/7}\log^{3/7}(1/\mu)\) up to constants depending on fixed \(K>0\).
The resulting exponents are \(-1-1/42\) on \(\mu\) and \(1/2\) on the logarithm.

### Logarithmic and lower moments

At each pole on the circle, the integrand in (5) has an integrable logarithmic singularity.
For the reciprocal weight in (5), \(\xi E\le\delta\).
At \(\delta\le1\), (3) implies \(\delta\max(\delta,R(\tau))\gg\xi\), giving the first two alternatives in the minimum.
At \(\delta>1\), the bound \(\delta\ge\log\xi-2\mu\) together with \(2\mu\le1\) gives \(\delta\gg\log(2+\xi)\).

For (6) an infinite moment suffices and Jensen gives \(B\ge e^{-2}\) otherwise.
This handles \(D\ge1/4\) uniformly since \(D^{1-p}\le4\) there.
For \(D<1/4\), Jensen on \(w\max(1,|Y|^p/A^p)\) bounds \(p\int\log^+(|Y|/A)\,d\nu\) by \(\delta+\log(1+D)\).
Thus \(\delta_1\le3D<1\) and \(\delta_1+R(\tau)\le4D\).
On both sides of \(|Y|=A\) one has \(w_1|Y|^2\le A^{2-p}w|Y|^p\).
Applying (3) gives \(B^{2/p}\gg D^{-1+(2-p)/p}\), and raising to \(p/2\) gives (6) uniformly for \(1<p\le2\).

### Evidence and limits

I found no unresolved direct mathematical or source input.
I checked the selected proved decisions and matched the five earlier claim texts before their assessments to the digests of the independent findings below.
I used those findings for unchanged upstream arguments and the recorded Smy08 inspection for the normalization, positivity and behavior of height under powers.
I did not recheck every transitive proof, reread the external originals, verify private development history or review Task completion.
The estimates give no upper construction on shrinking records.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Question](../../claims/Yin_C_G0986_v39.md#origin) | The distinction between nonzero sections and sections with a nontorsion pole. |
| [Finding](#finding) | [Estimates](../../claims/Yin_C_G0986_v39.md#statement) | All assumptions, quantifiers and comparisons in (1)–(6), including measurable corrections, proper fractions and the asymptotic consequence. |
| [Finding](#finding) | [Powers](../../claims/Yin_C_G0986_v39.md#powers) | Reduced denominator, (7), first crossing, minimum density and dyadic substitutions. |
| [Finding](#finding) | [Stopping](../../claims/Yin_C_G0986_v39.md#stopping) | Residue collection, (8)–(9), both stops, endpoints, infinite energy and passage from (3) to (1). |
| [Finding](#finding) | [Proper fractions](../../claims/Yin_C_G0986_v39.md#proper) | All nonzero sections, both estimates in (10), balance, monotonicity and asymptotic exponents. |
| [Finding](#finding) | [Regularization](../../claims/Yin_C_G0986_v39.md#regularization) | Every positive increment, both weight changes and uniform constants for the full range of moment exponents. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Preprint v2, printed pp. 322–327, total measure, integrability, primitive factors, positivity and scaling of absolute height. |
| [Finding](#finding) | [Strict records](../../claims/Yin_C_G0986_v31.md#statement) | Equation (2) at the larger loss scale and its correction range. |
| [Finding](#finding) | [Record parameters](../../claims/Yin_C_G0986_v31.md#records) | Choice of power and nondivisibility for the strict record comparison. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0986_v31.md#sections) | Equation (8) before the uniqueness step, applied to all sections. |
| [Finding](#finding) | [Common weight](../../claims/Yin_C_G0986_v32.md#weight) | The proof of (4) extended here to a measurable corrected function. |
| [Finding](#finding) | [Individual energy](../../claims/Yin_C_G0986_v32.md#individual) | Equation (5) with arbitrary finite loss for a quotient with a nontorsion pole. |
| [Finding](#finding) | [Earlier bound](../../claims/Yin_C_G0986_v34.md#statement) | Equation (1) on its stated domain, for comparison of loss dependence. |
| [Finding](#finding) | [Earlier increment](../../claims/Yin_C_G0986_v34.md#increment) | The two ranges of the reciprocal weight argument. |
| [Finding](#finding) | [Rotation product](../../claims/Yin_C_G0986_v36.md#cost) | The original denominator cost and the presentation for the order test, for comparison. |
| [Finding](#finding) | [Order test](../../claims/Yin_C_G0986_v36.md#orders) | The role of the integral span tests in the comparison. |
| [Finding](#finding) | [Power cost](../../claims/Yin_C_G0986_v36.md#boxes) | The logarithmic dependence on the original power. |
| [Finding](#finding) | [Independent weights](../../claims/Yin_C_G0986_v38.md#statement) | Equations (1)–(2) for arbitrary dyadic powers, common weights and deletion of exceptional active indices. |
| [Finding](#finding) | [Reduced denominator](../../claims/Yin_C_G0986_v38.md#denominator) | Integral numerators, exact maximal orders and the height count. |
| [Finding](#finding) | [Reduced tests](../../claims/Yin_C_G0986_v38.md#orders) | Replacement of the original power and full denominator in the comparison. |
| [Finding](#finding) | [Earlier summation](../../claims/Yin_C_G0986_v38.md#sum) | Passage to (2) with the retained active indices. |
| [Finding](#finding) | [S64](../../strategies/Yin_S_G0064.md#many) | Context of joint recovery and the loss of poles in some sections only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Context of the named individual continuation only. |
| [Finding](#finding) | [Original question](../../tasks/Yin_T_G0002_v1.md#contract) | The total measure convention and scope of the unrestricted question only. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Independent coverage of the rotation identity and strict record estimate in v31. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of the common weight and individual bound in v32. |
| [Finding](#finding) | [R2757](Yin_R_G2757_v1.md#finding) | Independent coverage of the earlier loss and regularization estimates in v34. |
| [Finding](#finding) | [R2761](Yin_R_G2761_v1.md#finding) | Independent coverage of the order test and the power cost in v36. |
| [Finding](#finding) | [R2763](Yin_R_G2763_v1.md#finding) | Independent coverage of the denominator, sampling, order tests and weighted section estimate in v38. |
