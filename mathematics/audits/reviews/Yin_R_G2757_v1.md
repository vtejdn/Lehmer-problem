---
author: Yin
---

# Deletion of polynomial sections in a weighted quadratic estimate

<a id="finding"></a>
## Independent review of C986 v34

At 2026-12-29T21:13 UTC I found the full statement and argument of [C986 v34](../../claims/Yin_C_G0986_v34.md#statement) mathematically supported, including (1)–(5) and the stated extensions.
Sheng Yin is the human record author.
I was an isolated Codex reviewer with no role in the development.
I verified SHA-256 `D4937D2E29D0CB2BD9482030C0C911D05B8C28BC3C735036CDD4A24F680B846A` and reported my first findings from that text before consulting the supporting mathematics, decisions, prior reviews, source evidence or research context.
The selected decisions for v32 and v33 both accept the results on the texts checked in R2755 and R2756.
I verified both pre-assessment digests, so the condition on acceptance of v32 in R2756 is met.

### Compression, rotations and cancellation

Projection away from the later monomials produces a Gram matrix between zero and the identity as quadratic forms.
Orthogonalizing the projected vectors in reverse order computes the same distances as projecting each original vector away from all its successors.
After dividing by the current monomial each residual has constant coefficient one and only positive exponents in its other terms, so its mean log modulus is nonnegative even with circle zeros.
The logarithmic loss of the weight therefore bounds each squared distance below by \(e^{-\Delta}\).
All eigenvalues are at most one, so the determinant bounds the least eigenvalue below and proves (4) even for lists with zero coefficients.

When \(B=0\), (3) is immediate, including \(a=h\).
Otherwise each occupied exponent of \(B\) supplies a character distinct from all those in \(J\).
For \(a+1\) independent rows the two permutation sums in the squared determinant give one determinant of the second moment matrix per choice of the first permutation.
The unweighted character determinant thus has second moment \((a+1)!\), including the outcomes with repeated rotations.
The weighted columns for \(Y\) have Gram determinant bounded by the last squared norm since each other squared norm is at most one.
The last squared norm integrates to \(E\) since the finite rotation average preserves arclength.
All rotations avoid the poles simultaneously off a finite set and the product weight always has loss \((a+1)\delta\).
The first \(t\) exponents in (4) can be kept fixed even when some random coefficients vanish.
The factorial cancels in (5).

If \(s>2E\), the choice \(t=\lfloor2E\rfloor+1\) has \(t(a+1)\delta\le 2/256\), so the nonzero integer coefficients force \(E>t/2\).
Once \(s\le2E\), taking all coefficients gives \(\|B\|_2^2\le e^{1/32}E\) and \(E_A<5E\) for \(B\ne0\).
On each orbit the two sets of characters are disjoint and the squared maximum of \(A\) is at most \(a\) times its mean square.
For \(au\le1/2\) at most half that mean square can be lost, while for \(au>1/2\) the weighted Cauchy–Schwarz bound already suffices.
Only the weighted terms need integration, so no unweighted square integrability of \(A\) is required.
Using \(M\le\|B\|_2^2\), the coefficient retained in front of \(\|B\|_2^2\) is at least \(1-2/256-2\sqrt{10/256}>1/2\).
This proves (3) at the stated threshold, also for zero loss.

The normalized coefficients from \(|A|^2\) are at most \(a/h\) on each nonzero orbit.
Convexity of the negative logarithm gives loss at most \(a\delta\), and orthogonality gives total section energy \(E_A\).
Setting the common weight to one at simultaneous zeros preserves both conclusions.
This verifies the use of v32 directly for arbitrary rational \(A_j\), without its denominator hypotheses.
When \(a=1\) the modulus on an orbit is constant and the simple average works even on zero orbits.

### Descent and terminal hypotheses

For infinite energy (1) holds immediately.
Otherwise \(m(F)\ge0\), invariance under powering and the logarithmic mean inequality give \(E\ge e^{-2\mu-\delta}\).
Thus either of the two fixed positive cutoffs on \(\mu,\delta\) bounds \(D\) below, using the boundedness of \(L\) on \([1/4,1/2]\).
The third cutoff gives \(D\ge E\delta\), and if all tests fail then \(2\delta(1+E)\le1/256\).
This includes equality at the cutoffs.

The end coefficients of the denominator are units because their absolute values are bounded by \(e^\mu<2\).
If a section has no nonzero pole, its numerator after clearing negative powers is divisible by its denominator over the complex numbers, since the denominator is nonzero at zero.
Division by a monic polynomial up to sign gives an integral quotient.
The discarded term in a parity split therefore satisfies exactly the disjointness and integrality required by (3).
For one surviving section both energy and loss can only decrease.
With two surviving sections the minimum of the two weights has loss at most \(2\delta\), and the sum of the energies is at most \(E\) by the two-point Fourier identity.
The selected energy is then at most \(E/2\), giving \(D'\le(E/2)(2\delta+\mu/L^2)\le D\).
In both branches the new loss stays below one, the numerator remains an integral Laurent polynomial and the quotient retains an actual pole.
This proves uniformity in the number of splits.
For an initial dyadic substitution the only possible terminal odd exponent is one, so the stated estimate for every retained \(G/T\) suffices without a power condition.

At an odd exponent the chosen \(q\) satisfies \(q>1/(2(\mu+\delta))\), \(q\ge2\) and \(q\max(\mu,\delta)\le1\).
Over the \(q\)-th power of any surviving pole the \(r\)-th power map is injective, since a ratio killed by both \(r\) and \(q\) is one.
The image consists of at most two roots of \(T\) with the same \(q\)-th power.
The base point is nonzero and nontorsion, and the maximum positive order after cancellation occurs at one or two points.
In v33 (1) the full denominator has measure \(\mu\), and \(0<\mu_l\le\mu/l\) implies \(L(\mu_l)\ge L(\mu)\).
The resulting \(E\gg L^2/(\mu+\delta)\) gives \(D\gg1\) because \(L^2\delta+\mu\ge\delta+\mu\).
For bounded \(\delta L^2/\mu\) the lower bound thus has the stated scale \(\mu^{-7/6}\sqrt{\log(1/\mu)}\) as \(\mu\to0\).

For \(P^b\) the maximal dyadic extraction preserves irreducibility of \(P_0\) and \(m(P_0)=m(P)\).
Opposite roots would force \(P_0(-X)=P_0(X)\) by irreducibility and comparison at zero, violating maximality.
For \(q=2^d\ge4\) the subgroup of affine maps with multiplier congruent to one modulo four has index at most two.
If a member displaced zero by \(v\ne0\), its \(2^{d-1-v_2(v)}\)-th iterate would reach \(q/2\), since each doubling adds exactly one to the valuation.
This excludes such a displacement and bounds the orbit by two.
The smaller fibers already have size at most two.
A torsion root would force divisibility of \(X^n-1\) and zero measure, while multiplicity \(b\) changes the total measure to \(b\,m(P)\) without changing the distinct roots.
On strict records the lower-degree relative norm argument in C933 v35 excludes even a single collision of conjugates under a positive power.

### Regularization, comparisons and evidence

For every \(\xi>0\) the logarithmic integrand is integrable since a rational pole contributes at most a logarithmic singularity.
The inequality \(x/(1+x)\le\log(1+x)\) gives \(\xi E\le\delta\) for this weight.
When \(\delta\le1\), splitting at \(\delta=\mu/L^2\) bounds \(\delta\) below by an absolute multiple of the minimum of \(\sqrt{\xi}\) and \(\xi L^2/\mu\).
For \(\delta>1\), the bound \(\delta\ge\log\xi-1\) controls large \(\xi\), and the fixed lower bound one handles bounded \(\xi\).
This proves (2) throughout the stated range.

In v32 the retained fraction is the minimum over the dyadic divisors of the substitution.
When it is bounded below, the comparison on the common domain is between denominators \(\mu+\delta\) and \(\mu+L^2\delta\) with numerator \(L^2\).
The strict-record comparison in v31 likewise uses its own range \(\mu+\delta\le1/2\) for the unsubstituted denominator.
Neither comparison is a premise of (1).

I used the recorded Den09 inspection for the one-variable root formula, logarithmic integrability and total measure, and the Smy08 inspection for the height convention in the terminal estimate.
I found no unresolved mathematical or source input at these interfaces.
I checked the selected decisions and applicable review bindings for the unchanged inputs below.
I did not reread external originals, reprove all transitive results, inspect development history, audit v32 or v33 in full, or assess Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Bounds](../../claims/Yin_C_G0986_v34.md#statement) | All hypotheses and quantifiers of (1)–(2), substitutions, loss range, asymptotic scale, strict records, irreducible powers and conditional dyadic transfer. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0986_v34.md#deletion) | All moduli, residue subsets, complex rational sections and disjoint integral Laurent remainders in (3). |
| [Finding](#finding) | [Compression](../../claims/Yin_C_G0986_v34.md#compression) | Projection, successive distances and (4) for measurable weights and arbitrary coefficient lists. |
| [Finding](#finding) | [Rotations](../../claims/Yin_C_G0986_v34.md#rotations) | Character determinants, weighted second moments, exceptional sets, (5), integrality and support count. |
| [Finding](#finding) | [Mixed term](../../claims/Yin_C_G0986_v34.md#mixed) | Both orbit regimes, norm bounds, constants in (3), common weight and simple average. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0986_v34.md#descent) | Stopping tests, integral division, both parity branches, odd terminal estimate, monotonicity of the product and positive powers. |
| [Finding](#finding) | [Increment](../../claims/Yin_C_G0986_v34.md#increment) | Every positive regularization parameter, both loss ranges and the limits of the comparison. |
| [Finding](#finding) | [Earlier compression](../../claims/Yin_C_G0986_v29.md#initial) | Contractive compression and first occupied coefficients as motivation for (4). |
| [Finding](#finding) | [Earlier regularization](../../claims/Yin_C_G0986_v30.md#regularization) | The pointwise logarithmic inequality only, independently of the earlier asymptotic restriction. |
| [Finding](#finding) | [Earlier bounds](../../claims/Yin_C_G0986_v31.md#statement) | The single maximum input to v33 and (2) for the comparison on strict records. |
| [Finding](#finding) | [Fiber minimum](../../claims/Yin_C_G0986_v31.md#moments) | The loss and finite Fourier identity in (10) at exponent two with zero correction. |
| [Finding](#finding) | [Strict-record proof](../../claims/Yin_C_G0986_v31.md#records) | Choice of power and nondivisibility for the comparison without a substitution. |
| [Finding](#finding) | [Retained fraction](../../claims/Yin_C_G0986_v32.md#statement) | Definition of the minimum fraction and comparison with (1) on the common domain. |
| [Finding](#finding) | [Common weight](../../claims/Yin_C_G0986_v32.md#weight) | Measurability, averaging, logarithmic loss and the identity in (4) applied to the rational part. |
| [Finding](#finding) | [Successive splitting](../../claims/Yin_C_G0986_v32.md#splitting) | Earlier use of occupied sections and loss when most are Laurent polynomials. |
| [Finding](#finding) | [Acceptance of v32](../../claims/Yin_C_G0986_v32.md#decision-sections) | Selected decision for the unchanged inputs to v33 and the comparison. |
| [Finding](#finding) | [Two-pole bound](../../claims/Yin_C_G0986_v33.md#statement) | Equation (1) for a dyadic power, the maximum after cancellation and the height sum at that order. |
| [Finding](#finding) | [Principal parts](../../claims/Yin_C_G0986_v33.md#principal) | One maximum, the small dyadic power and the consecutive determinant ratio for two maxima. |
| [Finding](#finding) | [Short presentations](../../claims/Yin_C_G0986_v33.md#presentations) | The common height, coefficient and support bounds for four sections including zeros and constants. |
| [Finding](#finding) | [Order selection](../../claims/Yin_C_G0986_v33.md#selection) | Even power, distinct residues, full order vectors, height comparison and summation over disjoint blocks. |
| [Finding](#finding) | [Dyadic orbit](../../claims/Yin_C_G0986_v33.md#dyadic) | Galois orbit above the powered value, index and exact valuation excluding a displacement. |
| [Finding](#finding) | [Irreducible reduction](../../claims/Yin_C_G0986_v33.md#application) | Exclusion of opposite roots after maximal dyadic extraction and unchanged distinct roots under multiplicity. |
| [Finding](#finding) | [Acceptance of v33](../../claims/Yin_C_G0986_v33.md#decision-pairs) | Selected decision for the terminal estimate and the dyadic orbit argument. |
| [Finding](#finding) | [Record descent](../../claims/Yin_C_G0933_v35.md#records) | Strict degree minima, irreducibility, absence of zero and torsion roots and preservation of degree under all powers. |
| [Finding](#finding) | [Den09](../literature/Den09/Yin_U001.md#mahler-measure) | Preprint v1, Section 1, total logarithmic measure, circle zeros, monomial shifts and one-variable root formula. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive factors and absolute height in the pole sum of v33 (1). |
| [Finding](#finding) | [R2747](Yin_R_G2747_v1.md#finding) | Coverage of initial coefficient compression in v29. |
| [Finding](#finding) | [R2749](Yin_R_G2749_v1.md#finding) | Coverage of the regularization step in v30. |
| [Finding](#finding) | [R2751](Yin_R_G2751_v1.md#finding) | Coverage of the fiber identity and the strict-record estimate of v31. |
| [Finding](#finding) | [R2755](Yin_R_G2755_v1.md#finding) | Independent coverage of v32 on the accepted text, including the common weight and splitting. |
| [Finding](#finding) | [R2756](Yin_R_G2756_v1.md#finding) | Independent coverage of the terminal bound and dyadic orbit in v33 on the accepted text. |
| [Finding](#finding) | [R1890](Yin_R_G1890_v1.md#finding) | Coverage of the strict-record argument in C933 v35 only. |
| [Finding](#finding) | [Section question](../../strategies/Yin_S_G0064.md#sections) | Identification of the cited section only. |
| [Finding](#finding) | [Continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identification of the cited resumption only. |
| [Finding](#finding) | [Problem](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure convention and distinction from the unrestricted question. |
