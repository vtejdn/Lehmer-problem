---
author: Yin
---

# Four consecutive sections at a pair of poles

<a id="finding"></a>
## Independent review of C986 v33

At 2026-12-29T21:08 UTC I found the full statement and argument of [C986 v33](../../claims/Yin_C_G0986_v33.md#statement) mathematically supported, including (1) with \(\mu_l\), the three extensions of v32 and (2) for the stated powers.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in developing the proof.
I verified SHA-256 `1E787EA1155C4A81E2B3168B696FDCB064FBC4F867C7062205D29EE8621F6A25` and reported my first findings from that text before consulting the other mathematical inputs, assessments, earlier reviews, sources or strategy.
I checked the parts of v32 used here directly in the unassessed file with SHA-256 `0D61BE636B1803863615EBADB57399974907B2020A3D8438BA06BFFDE2DBF871`.
Reliance on v32 as an accepted input requires adoption of those same passages.

### Pole orders and moments

The nontorsion points of \(\mathbb C^\times\) where the quotient has pole order at least \(l\) form complete Galois orbits.
Each orbit contributes the total logarithmic measure of its primitive factor to \(\mu_l\), and at least \(l\) times that amount to \(m(T)\), even with cancellation.
The specified fiber makes this sum positive.
For a unique maximum, v31 at \(p=2\) and \(C=0\) gives the factor \(\lceil q/2\rceil\).
For a nonzero section, Jensen's inequality gives the first bound of v32 (5) since the numerator has nonnegative measure.
For \(q=2,3\) the single quotient has a pole and the product of the pole classes of orders at least \(l\), each taken once, is allowed by C147 v310.
Its measure is \(\mu_l\), while the denominator still costs \(\mu\le1/2\) in the joint height.
Applying the pole product estimate to the diagonal change at \(t=\sqrt E\) when the energy is finite gives \(\mu_l\gg(1+H)^3e^{-24H}\) with \(H\le\mu+\tfrac12\log t+\tfrac12(\delta+\log 2)\).
The inversion below yields \(E\gg L(\mu_l)^2e^{-2\delta}\), and \(e^{-2\delta}\) dominates \(q e^{-2q\delta}/3\).

For the two maxima with \(q\ge4\), the rotation product and its quotient by \(T\) are integral by Galois invariance after a common monomial shift.
The first is \(D(z^q)\) with \(m(D)=q\mu\) by Haar invariance.
In (3) the two surviving rotations give fixed nonzero scalar factors times \(\alpha^{-j}\) and \(\gamma^{-j}\), since \(z^q-\beta\) is a local coordinate at \(\alpha\).
Expanding the determinant cancels both square terms, leaving \(cd(\alpha\gamma)^{-i}(\alpha^{-1}-\gamma^{-1})^2\).
Consequently each determinant has a pole of order exactly \(2l\), with consecutive leading coefficients in ratio \(\alpha\gamma\).
This permits individual leading coefficients and even whole sections to vanish.

For finite energy the fiber minimum is measurable by angular branches and positive almost everywhere.
Its logarithmic loss is bounded by the sum of the losses on the fiber, and Parseval gives (6) after integration.
In any block at least one section has a pole, so \(0<t<\infty\).
The logarithm of \(W\max(1,|S_i|^2/t^2)\) is integrable off the finite exceptional sets and its integral is at most \(\log 2\) by Jensen's inequality.
This gives (7), with \(H\ge0\) by the nonconstant section.
The first transformed row gives \(m(A_i)\le H_i+\tfrac12\log t\le2H\) for each nonzero section.
For nonconstant sections the improved box retains the coefficient bound for the same multiplier on both integer rows, so the maximal coefficient has logarithm \(O(1+H)\) and the support size has logarithm \(O(e^{8H})\).
A common shift preserves the quotient.
For a reduced constant \(a/b\), coprimality gives the integral common factor coefficient by coefficient and its measure is nonnegative.
The stated constant pairs, including \(0,1\), thus satisfy (8).

### Selection by the four orders

The even choice satisfies \((\alpha\gamma)^{q/2}=\pm\beta\).
For odd \(q\), squaring \(\xi\) gives \(\alpha\gamma\), and raising it to \(q\) gives \(\beta^{q+1}/\beta^q=\beta\).
In both cases \(k\ge2\) and \(\gcd(a,k)=1\), so the terms of \(Z\) have disjoint residue classes.
At a nonzero point the substitution preserves orders and the first equalities of (9) give \(v\ge2l\).
Dividing \(Z\) by \(\widetilde U_*\) shows that the strict inequality tests the value of the ratio even at a common zero.
This selects \(\xi\), and two selections over one image would have quotient killed by both \(a\) and \(k\).
An image with no original pole of order at least \(l\) would make every product have pole order at most \(2l-2\).
The selected images therefore charge distinct poles in \(\mu_l\).
The height of a selected \(x\) is \(q/k\) times the height of its charged pole, since a sign has height zero and preserves absolute values at all places.
The full order rule is Galois invariant, giving (10) with the leading coefficient included.

Clearing the denominators uses two entries per pair in each summand, so twice the largest radius suffices in the concatenated box.
The coordinate for \(a\) is zero or one and ensures a nonzero generator vector.
Selecting a representative for each exponent realizes the four nonzero rows.
Submultiplicativity and the triangle inequality bound their logarithmic lengths by \(J\ll e^{8H}\).
The rule uses entire nonzero order vectors, making C147 v303 (2) applicable with \(n\log(2nR'(1+J))\ll e^{8H}\).
Monotonicity and (10) give \(\mu_l\gg(1+H)^3 e^{-24H}\).
Thus \(\log(2+1/\mu_l)\ll1+H\), which cancels the factor \((1+H)^{-1/4}\) on taking the inverse twelfth power.
Now \(L(\mu_l)\ll e^{2H}=2e^{2q\mu}te^\Delta\), with \(q\mu\le1\).
The \(\lfloor q/4\rfloor\) disjoint blocks give (1) by (6), including \(q=4\), and infinite energy already satisfies it.

### Dyadic fibers and splitting

Every conjugate over the powered value occurs in the orbit of zero by extension to the splitting field.
For \(q=2^b\) with \(b\ge2\), the multipliers modulo four give a homomorphism with kernel of index at most two.
For an element of this kernel moving zero, the geometric sum at iteration \(2^{b-1-c}\) has exactly \(b-1-c\) factors of two, since each factor \(1+u^{2^a}\) is two modulo four.
This includes the empty product when \(c=b-1\).
The displacement is then \(q/2\) modulo \(q\), contradicting the absence of opposite roots.
Thus the kernel fixes zero, and \(q=1,2\) already have fibers of size at most two.

For v32, raising to the odd exponent \(r/h\) is injective within each dyadic fiber, so the relaxed bound passes to the section denominator and survives cancellation.
For each section with a pole one may choose its own image and maximum order, using the same dyadic \(q\) and weight and \(L(\mu_l)\ge L(\mu)\).
In the fiber average defining \(W_h\), each weight coefficient is at most \(N_h/h\) by Cauchy–Schwarz and Parseval.
Convexity gives \(\Delta_h\le N_h\delta\), and the section energies add to \(E\).
For \(\mu+N_h\delta\le1/2\) the largest admissible dyadic \(q\) exceeds \(1/(2(\mu+N_h\delta))\) and has \(q\mu,q\Delta_h\le1\).
Summing (1) over the \(A_h\) sections proves v32 (2).
Taking \(h=r\) gives v32 (3) in that range, and outside it the single quotient bound suffices since \(\delta\le1/2\).

At the first crossing of \(1/(2(\mu+\delta))\) the occupied count is at most \(1/(\mu+\delta)\) by doubling, also when the first index is one.
The single quotient estimate on each surviving section gives \(E\gg A_hL(\mu)^2\) and \(A_h\ge\kappa N_h\).
Without a crossing, \(\mu+N_g\delta\le N_g(\mu+\delta)<1/2\) and v32 (2) gives v32 (1) by \(A_g/N_g\ge\kappa\).
The support interval makes each nonzero section numerator strictly narrower than its denominator, ruling out divisibility in the Laurent ring.
For a power of an irreducible denominator the bound on the full measure forces both extreme coefficients to be units.
A torsion root would force the irreducible factor to have measure zero.
The maximal dyadic reduction preserves irreducibility and excludes opposite roots by comparison at zero, and taking a positive power leaves distinct roots unchanged.
Thus the interval gives \(\kappa=1\), as does \(r=1\) when the denominator has a nonzero coefficient at an odd exponent.
This establishes (2) with the full degree and measure, leaving the indicated loss for unrestricted numerators of even denominators.

### Evidence and limits

I found no unresolved source issue at these interfaces.
I checked the selected decisions and applicable independent findings for the unchanged inputs below and used the recorded source inspections at their stated scopes.
The affine action and the no-opposite-roots argument are verified locally in v33.
I did not re-audit the original publications, all transitive proofs, the separate example or record application of v32, development history or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Context](../../claims/Yin_C_G0986_v33.md#origin) | Earlier one-point selection and the change to two maximal poles. |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0986_v33.md#statement) | All hypotheses, both bounds, the extensions of v32 (1)–(3) and the scope for positive powers. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0986_v33.md#principal) | One maximum, small powers, the two nonzero contributions and (3)–(5). |
| [Finding](#finding) | [Presentations](../../claims/Yin_C_G0986_v33.md#presentations) | Finite energy, (6)–(8), the same multiplier for each pair and constant or zero sections. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0986_v33.md#selection) | Both parities, (9)–(10), full order classes, uniform inversion and disjoint blocks. |
| [Finding](#finding) | [Dyadic fibers](../../claims/Yin_C_G0986_v33.md#dyadic) | Orbit over the powered value, index, exact valuation and small dyadic powers. |
| [Finding](#finding) | [Application](../../claims/Yin_C_G0986_v33.md#application) | Odd remaining exponent, all three estimates of v32 and the full irreducible powers. |
| [Finding](#finding) | [Single maximum](../../claims/Yin_C_G0986_v31.md#statement) | Equation (1) with exponent two, correction zero and the height sum at order at least \(l\). |
| [Finding](#finding) | [Earlier selection](../../claims/Yin_C_G0986_v31.md#selection) | Order differences and the test for the ratio in the presence of common factors. |
| [Finding](#finding) | [Rotation product](../../claims/Yin_C_G0986_v31.md#sections) | Integrality, measure and (8) before the uniqueness assumption. |
| [Finding](#finding) | [Fiber minimum](../../claims/Yin_C_G0986_v31.md#moments) | Loss, Parseval and Jensen with exponent two and no correction. |
| [Finding](#finding) | [Section counts](../../claims/Yin_C_G0986_v32.md#statement) | Definitions and estimates (1)–(3) under the modified power hypothesis. |
| [Finding](#finding) | [Fiber average](../../claims/Yin_C_G0986_v32.md#weight) | Energy identity and the loss bound in (4). |
| [Finding](#finding) | [Single quotient](../../claims/Yin_C_G0986_v32.md#individual) | Both parts of (5) and the height argument with restricted pole classes. |
| [Finding](#finding) | [Doubling](../../claims/Yin_C_G0986_v32.md#splitting) | Equation (6), choice of power, first crossing, no crossing and Laurent widths. |
| [Finding](#finding) | [Joint height](../../claims/Yin_C_G0147_v293.md#upper) | Nonnegativity and the common coefficient estimate (5) for both input rows. |
| [Finding](#finding) | [Coefficient recovery](../../claims/Yin_C_G0147_v293.md#recover) | One multiplier for every nonzero integral combination. |
| [Finding](#finding) | [Short boxes](../../claims/Yin_C_G0147_v310.md#rounding) | Equation (8) with the coefficient and integrality conclusions preserved. |
| [Finding](#finding) | [Pole products](../../claims/Yin_C_G0147_v310.md#poles) | Nonconstant selections by pole order when the denominator measure is at most one. |
| [Finding](#finding) | [Order convention](../../claims/Yin_C_G0147_v304.md#models) | Primitive simple factors of actual nontorsion poles by exact order. |
| [Finding](#finding) | [Simultaneous classes](../../claims/Yin_C_G0147_v303.md#statement) | Equation (2) for four specialized Laurent rows and a nonempty union of classes. |
| [Finding](#finding) | [Selection bound](../../claims/Yin_C_G0147_v303.md#iteration) | Absolute constants and the order-vector restriction in the degree argument. |
| [Finding](#finding) | [Affine action](../../claims/Yin_C_G0345_v1007.md#affine) | Transitive affine action on phase labels only. |
| [Finding](#finding) | [Maximal substitution](../../claims/Yin_C_G0345_v170.md#dyadic) | Exclusion of opposite roots by irreducibility and comparison of constant terms only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure, integrable logarithms, primitive factors, positivity and absolute height under powers and signs. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Common normalization in v32 and invariance under Laurent shifts. |
| [Finding](#finding) | [Hun74](../literature/Hun74/readme.md#primitive-products) | Gauss's lemma for products of primitive factors over the integers. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Theorem and Corollary 2 at statement scope in the class estimate of C147 v303. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Coverage of C986 v31 for the single maximum, section formula and moments. |
| [Finding](#finding) | [R2523](Yin_R_G2523_v1.md#finding) | Coverage of the determinant-one height and coefficient bound in C147 v293. |
| [Finding](#finding) | [R2554](Yin_R_G2554_v1.md#finding) | Coverage of the improved box and nonconstant pole products in C147 v310. |
| [Finding](#finding) | [R2544](Yin_R_G2544_v1.md#finding) | Coverage of the lower bound for arbitrary finite lists in C147 v303. |
| [Finding](#finding) | [R2367](Yin_R_G2367_v1.md#finding) | Affine permutation comparison in C345 v1007 only. |
| [Finding](#finding) | [R562 v170](Yin_R_G0562_v170.md#finding) | Distinct squares after reduction in C345 v170 only. |
| [Finding](#finding) | [Section question](../../strategies/Yin_S_G0064.md#sections) | Identification of the section question only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited continuation only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction between this bound and the unrestricted gap question. |
