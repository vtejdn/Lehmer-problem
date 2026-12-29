---
author: Yin
---

# Root heights on many lines of a pencil over fields of bounded degree

<a id="finding"></a>
## Independent review of C976 v1

At 2026-12-29T11:14 UTC I completed the mathematical review for Sheng Yin as an isolated agent with no role in developing this proof.
I checked the entire statement and argument of [C976 v1](../../claims/Yin_C_G0976_v1.md#statement) before any assessment was appended, at file SHA-256 `7A75E6BFE18B245E30061CD8AABD64ED768AD9CF5F04548DA74FDF591719D3DC`.
I formed and reported my first findings from the claim and the necessary mathematical passages before consulting prior assessments or reviews.
I then checked the selected decisions of the cited claims, the applicable source evidence and the earlier review scopes.
I found the proof valid for every fixed positive degree bound \(D\).

### Quantifiers and finite places

Failure for one \(D\) permits simultaneous thresholds \(n\ge k\) and mean cost below \(1/k\) outside (1) for arbitrarily large \(k\).
This includes zero mean and leaves the degrees of the generators and of the labels unrestricted.
Evaluation at zero has rank one by coprimality, and the coefficient one of \(V\) at \(b\) makes the second normalization unique.
Retaining at least half the lines and losing at most the direction of \(V\) leaves a growing set.
Every added conjugate has the same small cost as its orbit representative, so the union still has mean tending to zero regardless of the orbit sizes.
For each embedding of \(K\), the unordered list of labels is independent of the extension.
The product of fibers over all the lists is rational and has constant term one, so its primitive multiplier \(t\) is a positive integer.
Factoring the primitive product over \(\mathbb Z\) counts every root height with its multiplicity, giving (2) even for repeated roots across embeddings and constant fibers.

For each prime the product of the coefficient norms is \(1/|t|_p\) by nonzero reduction after scaling each row.
In the ordered differences every row contributes \(2(N-1)\) times, and the maximal minor contributes \(N(N-1)\) times per embedding.
The product of all the differences is nonzero and rational, so its rational product formula gives exactly (3), including the loss \(2\log t/N=o(1)\).
The minor at columns \(0,b\) is one.
If any minor exceeds one in some finite absolute value, the monic polynomial of its \(d\) images has rational coefficient norm at least \(p\) at that prime by the same multiplicativity.
This gives the discrete lower bound on \(H_{\rm fin}\).
When \(H_{\rm fin}=0\), all the minors are integral.
Those involving column zero give \(V\), and \([z^b]U=[z^{2b}]V\) then recovers \(U\) from the minors involving column \(b\).
Inverting \(C\) at zero preserves integrality.

### Energy before and after translation

The reflected factors in C345 v991 give (6) and (7) there for complex coefficients, including zeros on the circle.
In its annular estimate the differentiated analytic kernel has angular integral of order at most the reciprocal depth.
A disk factor contributes at most that order times its Jensen weight after averaging in radius.
For three fibers the interpolation coefficients at the diameter endpoints have modulus at most one, and the first Wronskian term has modulus \(b\) before multiplication by the endpoint difference.
These facts give the stated triple estimate independently of degrees or arithmetic.
At vanishing retained diameter the discarded positive logarithms grow at most as a vanishing fraction times \(1+\log(1+|\log L|)\).
At diverging diameter at least half the retained pairs up to lower order have logarithms at most \(\log 2-cL\), which dominates the other upper bounds.
Each embedding thus has an upper bound and would contribute a divergent negative term at either extreme.
With \(d\) fixed, (3) excludes both extremes and bounds every energy below.
For each fixed truncation the retained diagonal contributes only \(\log\delta/|\mathcal A_s|\).
Removing the truncation after taking the compact limit gives (4), absolute integrability and absence of atoms without any individual sign assumption.

The product of fibers in the rounded sample has vanishing logarithmic measure.
Two separated support points of the limiting probability provide sample points near each of them, so each label has a partner a uniformly positive distance away.
For \(J=b\), the first Wronskian term gives the required lower bound on its radial mean.
The small-distance estimate counts at most the largest disk mass times the sample size at each point, and conditional concavity bounds the remaining logarithmic derivatives.
A fixed truncation makes the coefficient of the next annular height at most \(1/2\) in the iteration.
The subsequent shrinking truncation therefore retains a uniform height bound of order \(1+\log(1/(Js))\) at annular depth \(s\) in the notation of C345 v991.
The chosen depth gives the claimed vanishing loss and allows exclusion of the finitely many pole radii.
The same calculations apply to complex translations because the fibers and both constant terms used in Jensen's formula are unchanged.

The lower bound \(-q\) on the image potential and compactness for each input control the negative part of every required mutual kernel, including the image self integral.
The mass-zero energy inequality gives \(q+E(\sigma_s)\le o(1)\), while \(q\ge b\log\rho\) gives \(\liminf q\ge0\).
Thus each limiting energy is nonpositive.
Only now do (3) and (4) force equality throughout after summing over the fixed embeddings.
Each \(e_s=E(\sigma_s)=0\), every \(q\) tends to zero and the discrete alternative gives eventual integrality in the original coordinate.

### Coefficients and the last possible discrepancy

The fixed circle tests give nonnegative truncated potentials at every center and every positive radius.
Their use with the uniform approximation of the sample potential bounds the positive part in the logarithmic comparison by a function of vanishing integral.
The vanishing mean then gives the full \(L^1\) estimate required for (5).
The translated fiber logarithms still use the original \(f,y_i\) together.
A first intermediate coefficient below \(b\) would tend to zero in all embeddings by (5), contradicting its nonzero integral norm.
Then \([z^b]U=[z^b]C\) gives \([z^b]f=0\), so (5) at \(b\) forces the original sample mean to tend to zero.
This bounds the translation at each embedding and permits a joint subsequence with convergent shifts.
Repeating the analysis on the unshifted samples preserves their zero limiting energy.
The logarithmic tail and the truncated second moment control the common analytic denominator and (6) even for poles approaching the chosen circles.

At each fixed stage of (7) there are at most \(j-1\) earlier nonzero logarithmic coefficients to control.
The same norm obstruction excludes a first intermediate exponent, even if the exponent varies.
At \(jb\) the remaining sample integral converges because its integrand is a fixed polynomial on the bounded support.
Convergence in all \(d\) coordinates bounds the integer elementary symmetric functions and gives a finite set of possible values, hence stabilization.
Taking finite sums in (6) before increasing the number of positions gives the square bound at each embedding.
Every nonzero stabilized tuple contributes at least one to the sum over all embeddings.
Only finitely many survive, so their simultaneous realization in each sufficiently late field is justified.

On each smaller circle the vanishing through degree \(lb\) bounds the limiting supremum of the analytic difference by a fixed constant times \(e^{-lt'}\) for every fixed large \(l\).
Division outside the set where \(|c_\rho|<1/2\) gives convergence in probability to the prescribed model evaluated at \(z^b\).
For a fixed smoothing radius, bounded truncations of the nonnegative potential pass to this image law using the radial comparison, even if the smaller circle contains poles.
Sending \(t'\) to zero before removing the smoothing gives mutual energy at most zero.
Jensen gives the opposite inequality and nonnegative self energy for the model law.
The signed energy inequality and the separating disk and circle tests identify the laws, giving (8) and equality in the square bound.

At a later first discrepancy \(J/b\to\infty\), the norm bound selects a single embedding index on a further subsequence with \(|a_{J,s}|\ge1\).
In the differentiated comparison the quotient by \(C_s^2 Q(z^b)\) after normalization has first change \((1-J/b)a_{J,s}\) at \(J\).
The resulting lower bound \(Je^{-2}/2\) suffices for (16) of C345 v991, whose other constants may depend on the fixed complex polynomial.
The radius argument can thus be repeated at this order with the same sample limit and squared norm.
All the positions from \(G_s\) already exhaust that norm, and the extra position \(J\) contributes at least one in the lower limit since \(\rho^J\to1\) and every nonconstant coefficient of \(c_\rho\) is uniformly small.
This contradiction gives exact agreement, and coprimality forces \(C=1\).

If the degree is at least two, (8) bounds each leading modulus by one and the nonzero integral norm forces every one to equal one.
Kronecker applies to the nonzero algebraic integer with all conjugates on the circle.
The product of the root moduli of \(G-yw\) is one, so equality of measure puts every root on the circle.
Reciprocal symmetry would fix \(y\) on a set of full measure in degree at least three, contrary to atomlessness.
The vanished linear coefficient leaves exactly (1), including the constant case \(\xi=0\).
An invertible change of basis over \(K\) gives the target transformation, and separability and independence give the stated distinct conjugate lines of equal cost with no target height restriction.

### Input evidence and limits

I checked the cited calculations directly, including both changes from discreteness over \(\mathbb Z\) to simultaneous constraints on the embeddings.
The earlier integral theorem supplies a comparison and its analytic calculations supply the estimates.
I consulted the relevant bindings in [R2318](Yin_R_G2318_v1.md#finding) and [R2641](Yin_R_G2641_v1.md#finding) after reaching my own findings.
I accept the recorded source evidence for the degree divisor in absolute height, primitive products, Kronecker's irreducible case, normalized Haar measure, centered Jensen with boundary zeros, extension of finite absolute values and weak compactness and uniqueness on compact disks.
The degree divisor comes from Smy08, avoiding the height normalization issue in Den09.
The general display issue in Hay59 does not affect its centered formula.
The cited method and energy sign agree with the recorded checks of CGHR23 and FMT24.
The estimates and Gaussian sign calculation are proved locally.
I found no unresolved source issue in these uses.
I did not newly inspect the external originals or re-audit their proofs, check unrelated conclusions of the earlier claims, verify the development history or review Task completion.
The argument supplies existence of \(c_D,n_D\) without effective values.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Many distinct lines](../../claims/Yin_C_G0976_v1.md#statement) | All quantifiers, line costs, exceptional pencils, basis changes and conjugate targets. |
| [Finding](#finding) | [Finite places](../../claims/Yin_C_G0976_v1.md#minors) | Normalization, orbit union, primitive product (2), ordered differences (3), discreteness and integral coefficients. |
| [Finding](#finding) | [Translations](../../claims/Yin_C_G0976_v1.md#diameters) | Both diameter extremes, simultaneous bounds, subsequences, (4) and atomlessness. |
| [Finding](#finding) | [Image energies](../../claims/Yin_C_G0976_v1.md#energy) | Sampling, order \(b\), truncation choices, signed energies and the return to integrality. |
| [Finding](#finding) | [Original coordinates](../../claims/Yin_C_G0976_v1.md#centers) | Logarithmic germs, (5), vanishing below and at \(b\), bounded shifts and (6). |
| [Finding](#finding) | [All embeddings](../../claims/Yin_C_G0976_v1.md#coefficients) | Induction (7), finite sets of algebraic integers and finiteness of the joint support. |
| [Finding](#finding) | [Full norm](../../claims/Yin_C_G0976_v1.md#late) | Smaller circles, (8), the chosen embedding, second order, extra coefficient and coprimality. |
| [Finding](#finding) | [Classification](../../claims/Yin_C_G0976_v1.md#forms) | Unit leading moduli, roots of unity, reciprocal symmetry and all remaining degrees. |
| [Finding](#finding) | [Primitive polynomials](../../claims/Yin_C_G0972_v7.md#inputs) | The primitive height sum identity with multiplicities used in (2). |
| [Finding](#finding) | [Coefficient norm](../../claims/Yin_C_G0345_v919.md#content) | Reduction of normalized nonzero factors over the residue field, also with denominators. |
| [Finding](#finding) | [Integral pullback](../../claims/Yin_C_G0345_v991.md#statement) | Comparison of its monic source and integer generators with the present hypotheses. |
| [Finding](#finding) | [Logarithmic coefficients](../../claims/Yin_C_G0345_v991.md#coefficients) | Reflection and Fejér means in (5)–(7) for complex polynomials and variable weights. |
| [Finding](#finding) | [Annular estimate](../../claims/Yin_C_G0345_v991.md#annulus) | Radial monotonicity and the analytic and disk factor integrals giving (8). |
| [Finding](#finding) | [Three labels](../../claims/Yin_C_G0345_v991.md#triple) | Interpolation, first Wronskian term and iteration in (9) with initial coefficient one. |
| [Finding](#finding) | [Discarded pairs](../../claims/Yin_C_G0345_v991.md#diameter) | Positive logarithms in (10) and the two diameter extremes before using a global lower bound. |
| [Finding](#finding) | [Rounding](../../claims/Yin_C_G0345_v991.md#sample) | Compact truncation and the distinct sample in (12) after separate translations. |
| [Finding](#finding) | [Two derivative bounds](../../claims/Yin_C_G0345_v991.md#orders) | Separated partners, (13)–(16) and the single large image of a late coefficient. |
| [Finding](#finding) | [Small distances](../../claims/Yin_C_G0345_v991.md#contacts) | Vanishing disk masses and the averaged logarithmic loss (17)–(18). |
| [Finding](#finding) | [Choice of radii](../../claims/Yin_C_G0345_v991.md#radii) | Fixed and shrinking truncations, iteration (19) and the smoothed mean (20) at either order. |
| [Finding](#finding) | [Signed energy and tests](../../claims/Yin_C_G0345_v991.md#energy) | Sign and integrability in (21)–(22), then (23)–(28) after proving zero energy. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0345_v991.md#norms) | Analytic bounds and the truncated moment in (29) for the unshifted data. |
| [Finding](#finding) | [Series comparison](../../claims/Yin_C_G0345_v991.md#series) | Logarithmic comparison (30)–(31), induction (32) and square bound (33) with the arithmetic steps replaced. |
| [Finding](#finding) | [Smaller circles](../../claims/Yin_C_G0345_v991.md#limit) | Image convergence, pole integrability, order of limits and norm equality in (34)–(36). |
| [Finding](#finding) | [New position](../../claims/Yin_C_G0345_v991.md#late) | Distinct positions and the extra contribution at a new radius. |
| [Finding](#finding) | [Possible degrees](../../claims/Yin_C_G0345_v991.md#maps) | Divisibility and reciprocal coefficient comparison for the complex polynomial. |
| [Finding](#finding) | [Analytic sources](../../claims/Yin_C_G0345_v991.md#sources) | Foundational conventions, method attribution and the sign of logarithmic energy. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | arXiv v2, primitive minimal polynomial, degree divisor and invariance including zero. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Page 322 with the multiplicity qualification, applied to a nonzero algebraic integer. |
| [Finding](#finding) | [Mahler measure](../literature/Den09/Yin_U001.md#mahler-measure) | arXiv v1, §1, Haar probability, natural logarithms and the one-variable formula. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | TIFR edition, Part I, §1.2, (1.2), after removing powers at zero and allowing boundary zeros. |
| [Finding](#finding) | [Probabilities](../literature/Wal18/Yin_U001.md#wal18-u001) | Notes of 4 January 2018, Theorem 7.2.1 and Proposition 7.2.4 on compact metric disks. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 for products of primitive integer factors. |
| [Finding](#finding) | [Valuations and derivatives](Yin_R_G1610_v1.md#source-completeness-and-prior-coverage) | Mil20b v3.08, Proposition 8.1 on extension to a finite separable field, and CGHR23 §4 on the method. |
| [Finding](#finding) | [Energy convention](../../claims/Yin_C_G0855_v7.md#sources) | Attribution of the reciprocal-distance sign to FMT24. |
| [Finding](#finding) | [Energy source](Yin_R_G1530_v1.md#source-completeness-and-review-limits) | FMT24, Remark 3 on p. 695 for real measures of mass zero and absolute integrability. |
| [Finding](#finding) | [Earlier integral review](Yin_R_G2318_v1.md#finding) | Comparison of the recorded analytic scopes for C345 v991 after independent inspection. |
| [Finding](#finding) | [Earlier height review](Yin_R_G2641_v1.md#finding) | Comparison of the input bindings for the primitive height calculation in C972 v7. |
