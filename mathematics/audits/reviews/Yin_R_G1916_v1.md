---
author: Yin
---

# Exact factors with binomial padding and the limiting cost per exterior pair

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T16:26 UTC I found the full mathematical statement and argument of [C917 v208](../../claims/Yin_C_G0917_v208.md#statement) supported for the stated fixed inputs.
This includes the strict test at \(t=0\), repeated assignments, the two limits in (4), rational choices of \(q_N,K_N,R_N\) at nearby scaled times and the degree application at the stated catalogue scope.
The attribution qualification below leaves no mathematical premise unresolved.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, without collaborator dialogue or proposer defenses.
I received the task context, locator, digest and requested checks.
Before reading the candidate I verified SHA-256 `A86699AEE5E5295718EDE090FCBFB24C256323160C53B4C854A85289DD5229DE` for the entire 466-line working file of 26,621 bytes before any decision append.
I read the rules and Task materials, including the allocation's warning about the degree quantifier in v202.
I inspected v208 and the needed mathematics, including v207 directly, and formed my first findings before consulting earlier project assessments and review conclusions for these inputs.
I then compared the applicable findings and bindings, including R1915, and completed the source checks.
I found no local `mathematics/erratum.md` or applicable pending source objection.

### The operator and the simultaneous equations

For the term indexed by \(j\) in \(P\), cancellation of factorials gives the binomial ratio preceding (5), with a vanishing falling factorial exactly outside the permitted range.
On \(z^l\) the resulting multiplier is \(g_N(l/N)\).
Exchanging \(j,d-j\) preserves the symbol under \(x\mapsto1-x\), and its values at zero and one are one.
The heat operator shares this reversal symmetry and preserves both end coefficients.
Fixed \(d\) gives the coefficient error \(O(N^{-1})\) also for each derivative of the symbol.

The strict data for v205 (5) here are at \(u_i\), including zero.
Reciprocity and monicity exclude zero as a root, and \(\Re h_i=(1-|p_i|^2)/|1+p_i|^2>0\) puts all \(u_i\) strictly inside the disk.
The Gram isometry after shrinking nodes and adjusting values uses only strict positivity, normalization and conjugation symmetry.
In particular its construction imposes no distinctness on the values and uses no positive time assumption.
The floors preserve reality and leave at least \(\delta N\) unused degrees.
For v205 (7) the scaled reversal of \(A_N\) has all roots in the closed disk, including the extra zeros.
The heat kernel from the multiple root at \(-1\) stays neutral by v193 (4).
The unsigned composition bound gives multiplicative measure at most one for the heated monic reversal, so \(B_N\) is zero-free in \(|z|<1/r\).
Rouché on radii strictly between \(|z|\) and \(1/r\) counts one simple solution of the inverse equation.
The inverse identity gives injectivity, and \(w(z_i)=u_i\) follows from (6).

In v205 the initial transform error from the floors is \(O(N^{-1})\).
Along the limiting characteristic the difference equation has bounded coefficient and forcing \(D^2G_N/N\) on compact subdisks, giving the same error at bounded times.
For a fixed monomial the shift of \(B_N\) by \(e^{2tj/N}\) gives the leading multiplier \(w^j\) and error \(O(N^{-1})\).
The reflected product costs at most \((1+O(1/N))^N\) times \(|z|^{\delta N-j}\) on the unit disk.
Thus (8) and its fixed derivatives decay exponentially on smaller interior disks.
The margin \(1/r>1\) permits derivatives of (7) even on the unit circle.
At \(t=0\) the shift disappears, \(w=z\), and rounding and the unused degree still give both estimates.

In the \(j\)-th power of \(\ell_N+D/N\), a single derivative can hit the final function in \(j\) ways or a multiplication factor in \(\binom j2\) ways.
All terms with more derivatives are uniformly \(O(N^{-2})\) on smaller disks in the fixed degree spaces.
The same conjugation applied after reversal proves (10) only in the open disk.
At \(L(z)=0\), \(g_N(\ell_N)=O(N^{-1})\), so after scaling by \(N\) the error from replacing \(L_{N,F}\) by \(F(w)\) in this term is still \(O(N^{-1})\).
The derivative coefficient in (11) is
\[
 (1-\ell(z))^{d-2}P'(\phi(w(z)))\,z w'(z).
\]
Here \(1-\ell=(1+H(w))/2\ne0\), \(\phi(w)\) is interior, and \(z\ne0\) at every sample.
Simplicity of the interior roots of \(P\) and \(w'(z)\ne0\) keep the coefficient nonzero even for a critical point of \(\phi\), repeated images or \(t=0\).
The bounded value coefficient need not converge.

Evenness of the centered expression at each of \(1,-1\) excludes a simple zero there.
Every real sample therefore belongs to \(I\), and injectivity and symmetry of \(w\) keep nonreal conjugate pairs distinct.
Interior rows include the reflection, whose error stays negligible after scaling.
On the circle the forward summand vanishes on \(I\), while on \(J\) its centered value is \(i\,\operatorname{sgn}(\Im z)|B_N(z)|\).
Both choices annul the exact centered real part, including at boundary nodes at time zero.

Counting both members of each pair gives \(m_0+1\) real conditions.
The principal rows recover ordinary values and first derivatives by bounded operations, since the divisors \(\alpha_z\) and \(L(z)\) on the respective sets are fixed and nonzero.
A nonzero polynomial in the null space on degrees at most \(m_0\) would vanish with total multiplicity at least \(m_0+1\), including the origin.
This proves uniform invertibility also when \(J\) is empty.
Conjugate choices of argument are possible even for a negative real logarithm input at a nonreal pair.
The bounded interpolation data bound \(J_N,J_N'\), so the exponential is uniformly separated from zero and its truncations approximate both values and derivatives uniformly.
The principal correction can therefore be made uniformly small before fixing the degree.
On that fixed space the residual is \(O(N^{-1})\), and the exact restriction in degree \(m_0\) remains invertible with bounded inverse by the geometric series.
The final correction preserves the stated positive lower bound.

Eventually \(A_NF_N\) has degree less than \(N\) and constant one.
In the reversal quotient each disk factor contributes a positive argument derivative of integral \(2\pi\), and the remaining power of \(z\) accounts for the unused degree.
There are exactly \(N\) simple crossings of \(-1\) per half-open turn.
This proves simplicity for the kernel.
Inversion supplies the missing exterior zeros of the real monic reciprocal output, and squarefreeness of \(Q\) gives divisibility.
General strict data alone carry no assertion of simplicity of the entire output.

### One positive exterior pair and the quotient

For \(p=e^{-a}\), (15) is equivalent to \(b+kt\tanh(a/2)<a\).
It gives \(|B(0)|>p\), so \(C\) has norm less than one on the closed disk, with \(C(0)=-p\).
The automorphism sends \(C(0)=-p\) to zero and the simple zeros of \(C\) to simple preimages of \(p\).
The real part of \(H_0\) stays strictly positive on a larger disk and the first \(k+1\) powers of the distinct nodes give a nonsingular evaluation matrix.
This makes the Gram integral strictly positive definite.

For the finite approximation, the cosine moment on radius \(R\) contributes \(R^j[y^j]H_0/2\) for \(j>0\), cancelling \(2r^j\).
Restriction to the actual span \(E\) handles all dependent real coordinates.
The limiting quadratic form has trivial kernel there by continuity and spanning, so the discrete inverses on \(E\) are uniformly bounded for large \(M\).
The correction is uniformly \(o(1)\) inside the weight parentheses, smaller than the positive minimum of \(f\).
It restores every sample and the mass at zero, while uniform continuity gives uniform convergence on the closed disk.
The Cayley denominators stay separated from zero.
Strict boundary comparison with \(\phi_0-p\) therefore leaves exactly \(k\) zeros counted with multiplicity, already supplied at distinct prescribed nodes.

With this one sum fixed, injectivity and \(w'\ne0\) give exactly the simple zeros \(z_i\) of \(L\) on the closed disk.
The lower bound for \(F_N\) there applies at every \(w(z)\), even for \(t=0\).
The leading product in the comparison for \(E_N\) has a common positive boundary lower bound, so \(U\) has exactly \(k\) interior zeros and none on the circle.
The larger disk bounds \(DE_N\) on the circle and hence \(DE_N/E_N\) there.
Since \(\Re(1-2\ell_N)\ge\delta-O(N^{-1})\), the phase derivative is positive eventually.
The winding of \(U\) is \(k\), giving exactly \(N-2k\) distinct unit crossings.
Together with the \(2k\) distinct prescribed roots off the circle this exhausts degree \(N\).
Thus the entire output is simple and the monic quotient has zero total logarithmic measure.

### Direct check of the upper bound and the necessity assertion

I checked v207 (3), the necessary direction of (5) and the part of (6) used here independently of R1915.
For \(|x|\le R<1\) and \(1<r<R^{-1/2}\), dividing both vectors by \(r\) puts the argument at \(r^2x\) strictly in the disk.
The complex composition inequality and unit constant term exclude zeros, with zero slots obtained by continuity and local Rouché comparison.
An affine slice bounds its logarithmic derivative on a slightly smaller polydisk still containing the closed unit polydisk.
Cauchy's estimate with aligned phases bounds the sum of absolute derivatives independently of dimension.
In the mixed derivative numerator the differentiated slot cancels and the exchanged slot has degree at most two.
The three replacements of that slot are independent of the summation index.
The bounded denominator ratios thus control \(N-1\) copies of the mixed derivative, or \(N-2\) for the same vector with one further slot omitted.
This gives the \(O_R(N^{-1})\) change for a different slot and (7) of v207 by finitely many changes.
The one-vector exclusion gives the bound \(|x|\) on each map, so inversion is uniform on compact subdisks.

Counting surviving monomials in the two deletion averages gives (8) of v207.
The extra \(d\) atoms have vanishing relative mass.
The size reduction in (9) contributes \(1-l/N\) at order \(l\), and conditioning on one image in a uniform permutation leaves the other matching uniform.
For the shortened quotient the recurrence has diagonal \(1-l/N\) and lower orders with coefficients from \((1+G_{\sigma_N})/2\).
At each fixed \(l\) the diagonal is eventually at least \(1/2\).
Induction using the uniform double-deletion estimate gives (10) of v207 uniformly in the slots at that order.
Only finitely many moments enter each averaged coefficient.
This yields the coupled equations, including the removable value \(S_\nu(0)=-\int\bar u\,d\nu(u)\), without dividing by a first moment.
The composed right side has modulus at most \(|x|\), so Rouché on radii between \(|x|\) and one gives uniqueness.
The common transform determines the probability by its moments.

The fixed-slot extension in v203 uses separate affinity on the vertices before substituting the possibly large entries of \(P\).
The all-ones denominator in the approximation has modulus at least \((1-R)^d\).
Absorbing heat in the neutral kernel gives the same compact bounds throughout the evolution.
For the ratio the product rule leaves transport coefficient \(1-2DB/(NB)\) for the heated denominator \(B\) and remainder \(D^2R_N/N\) in v203 notation.
The neutral characteristic stays within the terminal radius backwards.
The transform changes by at most \(2/[N(1-R)]\) there, and the ratio by \(O_{P,R}(t_N/N)\).
The neutral argument of v206 in degree \(N\) gives local uniform convergence of the initial point to the solution of \(w=z\exp(-tG_\sigma(w))\).
Uniqueness follows from the strict disk comparison above with the exponential of a function of nonpositive real part.
The inverse identity gives injectivity and \(w'\ne0\).
These estimates precede any use of divisibility in v203.

Take a common weakly convergent subsequence of both input probabilities.
The limit ratio equals one at zero, and locally uniform convergence with nonvanishing denominators forces zeros at every approached interior target.
Consequently \(p_i=\omega(u_i)\) and \(h_i=G_\mu(p_i)=G_\sigma(u_i)\) with distinct nonzero \(u_i=w(z_i)\) and conjugation-compatible data.
For prescribed padding \(\mu=\delta_{-1}\), giving the displayed \(h_i\) of v208.
The transform Gram integral gives semidefiniteness, equivalently the congruence by \(1+p_i\) and elimination of the unit pivot in v207.
Necessity is existential over compatible assignments.

For arbitrary admissible padding, division of \((\omega-p)/(1-\bar p\omega)\) by the disk factors at all distinct preimages in the target list leaves a holomorphic quotient of modulus at most one by the maximum principle on expanding disks.
At zero this gives \(|p|\le\prod_{p_i=p}|u_i|\).
Each integrand for \(\Re G_\mu(p_i)\) is at least \((1-|p_i|)/(1+|p_i|)\).
The unique interior source root therefore incurs all \(k\) charges, giving \(b+kt\tanh(a/2)\le a\).

For v206 (4) the factor is monic of fixed positive measure \(b\).
In its proof the kernel can only decrease measure after heat.
The neutral dilation limit and the cyclic Rolle count before convolution leave at most the fixed number of interior source roots, so the omitted logarithms outside radius \(\rho\) cost at most that number times \(-\log\rho\).
The maximum of the resulting positive parts vanishes at a sufficiently large fixed scaled time, since each \(B_i\) has a positive minimum.
Monotonicity then bounds all admissible scaled times along even \(N\to\infty\).
A limsup above \(T\) would give actual witnesses uniformly above \(T\) along a subsequence and hence a forbidden limiting time.
The lower bound uses every fixed \(0\le t<T\) on a full even tail, first with prescribed padding.
This proves both limits without assuming attainment of a supremum or a uniform onset as \(t\uparrow T\).

### Rational parameters and the degree test

For fixed large \(N\) the exact system stays invertible on the correcting subspace for \(q\) near \(e^{-t/N}\).
Only the numerator multipliers vary.
The fixed denominators and phases still impose the same zeros, including the purely imaginary centered values, and the correction tends to zero.
Each original simple circle root has an isolating disk containing just one perturbed root.
Its conjugate inverse tends to the same center, hence coincides with that root by uniqueness.
This protects the kernel and, in the single-pair case, the reciprocal quotient by monic division.
The disjoint disks for the whole simple output also prevent a collision with \(Q\).

For rational \(P,Q,q\) it is the affine remainder system in the coefficients of the kernel that is rational.
The auxiliary interpolation data may be irrational.
Row reduction gives a rational particular solution and rational homogeneous basis, so rational kernels can approach the real one within that system.
The root properties persist and monic division gives rational \(R_N\).
At \(t=0\) take \(q\uparrow1\) from below.
The scaled time \(-N\log q\) can be arbitrarily close for each fixed \(N\), with no assertion of rationality of the time itself or of bounded denominators.

I checked the trace identities in v197 and obtained values \(3,-1,1,-3\) and \(-1,3/32,-1,3,-1\) at its respective lists of test points.
Exact substitution at the two pairs of rational endpoints gives signs \(-,+\) in each case.
The additional trace root above two exhausts each trace degree together with the intervening roots in \((-2,2)\), so all lifts are simple.
For the exterior roots \(\alpha,\beta\) this gives \(a<1/4\) and \(a-b>(\alpha-\beta)/\alpha>103/1281>0.08\).
Here \(k=1\) and \(\tanh(a/2)<1\), so \(t=a-b\) lies strictly below \(T\) and strictly above the cost, which is below \(1/80\).
The margin survives the rational perturbation.
The exclusions at \(N=10,12,14,16\) are disjoint from the asserted eventual range.

For the record interpretation I accepted the reported catalogue exhaustion only through degree ten.
I read the coefficient halves and reran the integer comparison in J188 on the native rows used by J194 with cutoff \(6/5\).
Line 152 gives \(f(-z)\), the only row through degree nine.
Lines 154–160 give signs \(-,+,+,+,+,+,+\) after \(8,8,7,6,7,6,5\) root squarings respectively, with \(g_*\) first.
At step \(j\) I compared the bounds \(\max_i (|c_i|/\binom{10}{i})\) and \(\sum_i|c_i|\) from the transformed coefficients with \((6/5)^{2^j}\).
Passing to an irreducible positive-measure factor below \(1.3\) gives unit end coefficients up to sign after removing zero roots.
Smyth's threshold gives reciprocity, and sign substitution and power substitution preserve measure.
This justifies the record designation at the stated scope without repeating the external enumeration.
The explicit factorization needs no catalogue exhaustion.

For an eligible single-pair record and a supplied integral target satisfying the hypotheses, \(\kappa<T\) leaves a fixed qualifying time, whereas \(\kappa>T\) excludes that pair on a tail even with variable padding.
The equality case is undecided.
If this record maximizes the penalized objective, comparison with the actual degree-\(e\) polynomial gives \(b^{-1/3}\le a^{-1/3}+\varepsilon\log(e/d)\).
The tangent inequality for \((1+x)^{-3}\) at zero gives the stated loss, and division by \(\kappa k\tanh(a/2)\) gives the bound \(60\varepsilon a\coth(a/2)/k\).
The bound \(135\varepsilon/k\) then follows from \(a\coth(a/2)=a+2a/(e^a-1)\le a+2\le9/4\).

### Sources, prior evidence and limits

The reviewed prefixes of v193, v195, v199, v203, v205, v206 and C910 v16 match the corresponding earlier review digests.
For v197 the R1904 digest is recovered by undoing only the corrected v193 locator at line 321 in memory.
I checked the 333-line v207 input with SHA-256 `8A809047E6419D2E93703CFB7697FD2C6A15931441A8BADEBEAC4E68E176C3CD`, also the input of R1915.
Earlier findings cover their own versions and scopes only.
In particular v205's matching theorem requires distinct source roots and positive time.
The new rows in v208 use the separate product estimates of that proof.

I accepted the complex de Bruijn–Springer inequality from the retained Pri08 statement in L461, weak compactness on the circle from Wal18 and the stated disk comparison with multiplicities from Sha23.
I checked the derivative and maximum estimates directly and used the cited normalization of Mahler measure.
Mat96 concerns divided derivatives, identical to ordinary derivatives at orders zero and one.
Its separate torsion issue has no bearing on Lemma 4.
McC03 uses the transposed matrix and the same disk factors, and GMR18 gives the boundary derivative used in the winding count.
Kab25 at time \(-2t/N\) gives the centered heat multiplier after scalar normalization.
Zho15 at time \(2t\) gives the inverse convention for symmetric non-Haar data and positive time.
The disk argument here includes zero time directly.
I did not re-audit external proofs.

I confirmed the two attribution points in R1915 and checked at 2026-12-15T16:30 UTC that the appended v207 decision records both with the reviewed 333-line prefix unchanged.
In Sim05 (2.2)–(2.8) the functions are \(F=G_\lambda\) and \(f=-S_\lambda\).
The integral in v208 [at radius \(R\)](../../claims/Yin_C_G0917_v208.md#approximation) is also the analytic case of that Herglotz formula for \((H_0(Rx)-\delta)/(1-\delta)\).
The source identification for this identity is missing from the inspected v208 text.
Its Fourier derivation is complete, and the finite correction is checked above.
Kab25 (1.7) and Proposition 2.17 concern the neutral limit in v207, with signed output \(V_N(-z)\) in even degree.
They supply no fixed-factor ratio estimate.
These are citation qualifications only.

Multiplication by the prescribed padding is injective by cancellation, including on all \(d/2\) reciprocal perturbation coordinates of C910 v16.
The complete list of values of \(g_N(l/N)\) for \(0\le l\le N\) recovers the padded coefficients by the nonzero binomial factors.
The subsequent kernel can erase coefficients, and neither the divisor nor the limit is asserted to recover the input.
The comparison uses the original integer polynomials.
Negating v193 (C) requires one nonterminal record with \(0<m(P)\le1/4\) for which every even \(N\), every integer \(d<e\le N\), every kernel and every time \(Ns\ge m(P)^{1/3}\log(e/d)/20\) exclude every monic integral divisor of degree \(e\) and positive total logarithmic measure for the prescribed padding.
The variable-padding negation additionally quantifies over every admissible padding.
Failure at a fixed target in increasing degree leaves those alternatives open.
Even the full negation of the mechanism would supply no sequence with positive total logarithmic measures tending to zero.
This review makes no Claim or Task decision and resolves neither alternative of G0001.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C917 v208](../../claims/Yin_C_G0917_v208.md) | Entire working file at the stated digest, including the opening summary. |
| [Finding](#finding) | [Exact interpolation](../../claims/Yin_C_G0917_v208.md#statement) | Fixed monic real reciprocal inputs, multiplicities, distinct nodes, conjugation, (1)–(2), all sufficiently large even degrees and the necessity comparison. |
| [Finding](#finding) | [Single positive pair](../../claims/Yin_C_G0917_v208.md#sharp) | Time interval including zero, both suprema, output simplicity, neutral quotient and limits (3)–(4). |
| [Finding](#finding) | [Rational data](../../claims/Yin_C_G0917_v208.md#rational) | Which coefficients and exponential parameter are rational and the order of the time and degree quantifiers. |
| [Finding](#finding) | [Coefficient operator](../../claims/Yin_C_G0917_v208.md#operator) | Falling factorials, endpoint cases, coefficient convergence, reversal and (5). |
| [Finding](#finding) | [Product and heat](../../claims/Yin_C_G0917_v208.md#base) | Applicability of the finite representation, rounding, inverse, (6)–(8), disk margins, derivatives and zero time. |
| [Finding](#finding) | [Derivative coefficient](../../claims/Yin_C_G0917_v208.md#expansion) | Conjugation, first-order terms, both remainder estimates, (9)–(12), bounded value coefficient and nonvanishing at repeated images. |
| [Finding](#finding) | [Exact equations](../../claims/Yin_C_G0917_v208.md#rows) | All rows of (13)–(14), endpoints, phase, conjugation, rank, logarithms, both corrections, nonvanishing, kernel simplicity and divisibility. |
| [Finding](#finding) | [Common assigned root](../../claims/Yin_C_G0917_v208.md#single) | Product condition (15), disk automorphism, simple preimages, extension and strict Gram inequality. |
| [Finding](#finding) | [Finite approximation](../../claims/Yin_C_G0917_v208.md#approximation) | Fourier normalization, span, positive weights, exact samples, uniform approximation and preservation of all simple zeros. |
| [Finding](#finding) | [Quotient and sharpness](../../claims/Yin_C_G0917_v208.md#complement) | Two zero counts, phase derivative and winding, subsequences, arbitrary padding, suprema and order of limits. |
| [Finding](#finding) | [Rational approximation](../../claims/Yin_C_G0917_v208.md#density) | Perturbed rows at fixed degree, open root conditions, affine rational system, monic quotient and one-sided limit at zero. |
| [Finding](#finding) | [Degree application](../../claims/Yin_C_G0917_v208.md#records) | Both polynomials, strict time margin, catalogue qualification, degree ranges, conditional comparison and both constants for every allowed target count. |
| [Finding](#finding) | [Scope and provenance](../../claims/Yin_C_G0917_v208.md#scope) | Prior methods, source roles, use of full polynomials and limits of arithmetic conclusions. |
| [Finding](#finding) | [C917 v207](../../claims/Yin_C_G0917_v207.md) | Mathematical input at the stated digest before any later additions. |
| [Finding](#finding) | [v207 ratio](../../claims/Yin_C_G0917_v207.md#statement) | Real neutral inputs, limiting probabilities, (1)–(3), symmetry, moving roots and finite limiting time. |
| [Finding](#finding) | [v207 approximation](../../claims/Yin_C_G0917_v207.md#test) | Simultaneous approximation in assertion 1, compatible assignments and necessary prescribed-padding condition (5). |
| [Finding](#finding) | [v207 cost](../../claims/Yin_C_G0917_v207.md#cost) | Both inequalities of (6) with one incoming root per distinct target and a common simple source root. |
| [Finding](#finding) | [v207 slot estimates](../../claims/Yin_C_G0917_v207.md#deletions) | Complex exclusion, same-vector and mixed derivatives, symmetry and uniformity of (7). |
| [Finding](#finding) | [v207 coupling](../../claims/Yin_C_G0917_v207.md#identities) | Deletion averages, permutation law, fixed-order recurrence, weak limits, map equations, uniqueness and transport. |
| [Finding](#finding) | [v207 interpolation](../../claims/Yin_C_G0917_v207.md#representation) | Necessity for Schur functions and transform convention only. |
| [Finding](#finding) | [v207 necessity](../../claims/Yin_C_G0917_v207.md#equivalence) | Common subsequence, root assignment, order, compatibility, disk-factor division and lower bound for each real part. |
| [Finding](#finding) | [v207 binomial padding](../../claims/Yin_C_G0917_v207.md#prescribed) | Point mass at minus one, congruence, Schur complement and semidefinite test. |
| [Finding](#finding) | [v207 sources](../../claims/Yin_C_G0917_v207.md#scope) | Normalization, finite input and distinction between approximation and divisibility. |
| [Finding](#finding) | [v205 setting](../../claims/Yin_C_G0917_v205.md#statement) | Operators and fixed inputs of the earlier identity-kernel construction. |
| [Finding](#finding) | [v205 matching](../../claims/Yin_C_G0917_v205.md#pick-data) | Distinct assignments, positive time and scope of the earlier factor and quotient assertions. |
| [Finding](#finding) | [v205 representation](../../claims/Yin_C_G0917_v205.md#proof) | Gram construction of (5) with distinct nodes, normalized zero, conjugate data and common radius. |
| [Finding](#finding) | [v205 product](../../claims/Yin_C_G0917_v205.md#base) | Rounding, unused degree, complex composition after reversal and (6)–(7). |
| [Finding](#finding) | [v205 inverse](../../claims/Yin_C_G0917_v205.md#inverse) | Uniqueness, analytic extension to the larger disk, inverse derivatives and characteristics (8)–(10). |
| [Finding](#finding) | [v205 logarithmic derivative](../../claims/Yin_C_G0917_v205.md#correction) | Transport estimate through the bounded first correction in (12), including spatial derivatives. |
| [Finding](#finding) | [v205 multipliers](../../claims/Yin_C_G0917_v205.md#multipliers) | Fixed-degree uniformity and leading term in (13) via (14). |
| [Finding](#finding) | [v205 reversal](../../claims/Yin_C_G0917_v205.md#reflection) | Estimate (15) with and without dilation, interior decay and circle restriction. |
| [Finding](#finding) | [v205 interpolation](../../claims/Yin_C_G0917_v205.md#interpolation) | Confluent rank, exponential approximation and bounded corrections as adapted to the new rows. |
| [Finding](#finding) | [v205 boundary argument](../../claims/Yin_C_G0917_v205.md#padding) | Formula (22) with degree changed to the ambient degree, phase derivative, total winding and transform convention in (23). |
| [Finding](#finding) | [v205 phase count](../../claims/Yin_C_G0917_v205.md#complement) | Boundary separation, derivative and crossing argument with the new leading function checked separately. |
| [Finding](#finding) | [v205 source scope](../../claims/Yin_C_G0917_v205.md#sources) | Conjugation, time conversions and comparison limits for the finite-product argument. |
| [Finding](#finding) | [v206 setting](../../claims/Yin_C_G0917_v206.md#statement) | Fixed polynomial, degrees tending to infinity, neutral inputs and limiting maximum (3). |
| [Finding](#finding) | [v206 boundedness](../../claims/Yin_C_G0917_v206.md#time) | Bounded scaled times under a fixed positive divisor level in (4). |
| [Finding](#finding) | [v206 characteristics](../../claims/Yin_C_G0917_v206.md#neutral) | Equation (5), compact convergence, moving initial points, uniqueness and inverse in the neutral case. |
| [Finding](#finding) | [v206 factor limit](../../claims/Yin_C_G0917_v206.md#ratio) | Dilation, fixed finite sum and compact zero convergence before convolution. |
| [Finding](#finding) | [v206 remainder](../../claims/Yin_C_G0917_v206.md#count) | Cyclic zero count, repeated unit roots, fixed-degree passage and logarithmic remainder. |
| [Finding](#finding) | [v206 maximum](../../claims/Yin_C_G0917_v206.md#optimization) | Convolution comparison, weak subsequences, vanishing at a finite level and monotonicity on the tail. |
| [Finding](#finding) | [v203 setting](../../claims/Yin_C_G0917_v203.md#statement) | Initial ratio and inverse equation, separating the proof of (2) from the divisibility hypothesis. |
| [Finding](#finding) | [v203 derivative bound](../../claims/Yin_C_G0917_v203.md#polarization) | Zero exclusion and same-vector estimate (5) used in v207. |
| [Finding](#finding) | [v203 fixed slots](../../claims/Yin_C_G0917_v203.md#limit) | Bound at zeroed slots, vertex extension, uniform division and compact subsequences in (6)–(7). |
| [Finding](#finding) | [v203 heat evolution](../../claims/Yin_C_G0917_v203.md#transport) | Ratio equation (8), uniform derivatives, characteristic integration and limiting composition without divisibility. |
| [Finding](#finding) | [v203 positivity](../../claims/Yin_C_G0917_v203.md#matrices) | Transform Gram matrix, multiplier contraction and order calculation with approaching zeros checked in v207. |
| [Finding](#finding) | [v203 root budget](../../claims/Yin_C_G0917_v203.md#budget) | Disk factors at distinct preimages, evaluation at zero and the sign of the logarithmic inequality. |
| [Finding](#finding) | [v203 source scope](../../claims/Yin_C_G0917_v203.md#scope) | Complex coefficients, interpolation, disk estimates and transform comparisons. |
| [Finding](#finding) | [v193 records](../../claims/Yin_C_G0917_v193.md#statement) | Total logarithm, record and nonterminal conventions and degree comparison (A). |
| [Finding](#finding) | [v193 operators](../../claims/Yin_C_G0917_v193.md#operators) | Unsigned convolution, admissible kernels, ambient heat multiplier and neutral preservation. |
| [Finding](#finding) | [v193 factor assertion](../../claims/Yin_C_G0917_v193.md#condition) | Exact integral divisor, real quotient, both padding rules and degree-dependent time. |
| [Finding](#finding) | [v193 finite range](../../claims/Yin_C_G0917_v193.md#finite) | Identity of the pair and range of (5) for comparison only. |
| [Finding](#finding) | [v193 penalty](../../claims/Yin_C_G0917_v193.md#proof) | Comparison of a given maximizer with the actual integral target and the tangent bound. |
| [Finding](#finding) | [v193 heat proof](../../claims/Yin_C_G0917_v193.md#heat) | Root motion, dissipation, collisions, monotonicity and persistence of neutrality in (4). |
| [Finding](#finding) | [v193 kernel estimate](../../claims/Yin_C_G0917_v193.md#transfer) | Unsigned multiplier, unit end coefficients, positive divisor level and full observation before convolution. |
| [Finding](#finding) | [v193 record identification](../../claims/Yin_C_G0917_v193.md#cayley) | Opening record comparison, catalogue scope and rational intervals. |
| [Finding](#finding) | [v193 negations](../../claims/Yin_C_G0917_v193.md#remaining) | All choices excluded at one eligible record in each of the two proposed mechanisms. |
| [Finding](#finding) | [v195 setting](../../claims/Yin_C_G0917_v195.md#statement) | Even degree and time convention for neutral input. |
| [Finding](#finding) | [v195 motion](../../claims/Yin_C_G0917_v195.md#dissipation) | Scaled circle dynamics and zero radial error. |
| [Finding](#finding) | [v195 transport](../../claims/Yin_C_G0917_v195.md#angular) | Angular moments and (7) for neutral inputs. |
| [Finding](#finding) | [v195 backward paths](../../claims/Yin_C_G0917_v195.md#characteristics) | Existence, confinement and uniform bound (8) including collisions. |
| [Finding](#finding) | [v197 pair](../../claims/Yin_C_G0917_v197.md#example) | Polynomial identification and time choice only. |
| [Finding](#finding) | [v197 signs](../../claims/Yin_C_G0917_v197.md#records) | Centered polynomials, endpoint signs, all simple roots, rational intervals, cost and corrected catalogue reference. |
| [Finding](#finding) | [v199 setting](../../claims/Yin_C_G0917_v199.md#statement) | Single-pair interpolation with variable padding and scope of the original cost comparison. |
| [Finding](#finding) | [v199 penalty](../../claims/Yin_C_G0917_v199.md#penalty) | Tangent estimate and hyperbolic factor, with the additional divisor \(k\) checked in v208. |
| [Finding](#finding) | [v203 tests](../../claims/Yin_C_G0917_v203.md#tests) | Scope of the earlier exact-divisibility tests and multiplicity comparison. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Boundary of the deficient-rank result for original-degree inputs. |
| [Finding](#finding) | [Perturbation space](../../claims/Yin_C_G0910_v16.md#observations) | Rational rank on the reciprocal directions before convolution. |
| [Finding](#finding) | [C910 selection](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected statement and independent evidence for that convention. |
| [Finding](#finding) | [C901 v377](../../claims/Yin_C_G0901_v377.md#statement) | Identity and record status of the two polynomials only. |
| [Finding](#finding) | [C901 catalogue reduction](../../claims/Yin_C_G0901_v377.md#records) | Positive factors, substitutions, strict record degrees, rational intervals and scope of exhaustion. |
| [Finding](#finding) | [C901 v377 selection](../../claims/Yin_C_G0901_v377.md#decision-exact-quotients-on-two-consecutive-degree-records) | Selected catalogue comparison and its review. |
| [Finding](#finding) | [C901 v163](../../claims/Yin_C_G0901_v163.md#rows) | Strict drop and subplastic reduction only. |
| [Finding](#finding) | [C901 v163 selection](../../claims/Yin_C_G0901_v163.md#decision-two-point-test-on-adjacent-record-degrees) | Applicable evidence for that reduction. |
| [Finding](#finding) | [v193 selection](../../claims/Yin_C_G0917_v193.md#decision-degree-penalty-and-heat) | Adopted comparison, heat preservation, factor assertion and finite pair. |
| [Finding](#finding) | [v195 selection](../../claims/Yin_C_G0917_v195.md#decision-last-exterior-time) | Adopted neutral transport and backward estimate. |
| [Finding](#finding) | [v197 selection](../../claims/Yin_C_G0917_v197.md#decision-bounded-interval-transfer) | Adopted record example and corrected reference. |
| [Finding](#finding) | [v199 selection](../../claims/Yin_C_G0917_v199.md#decision-poisson-interpolation-and-supremum) | Earlier interpolation scope and degree penalty. |
| [Finding](#finding) | [v203 selection](../../claims/Yin_C_G0917_v203.md#decision-common-map) | Applicable polarization, transport, positivity and disk estimates. |
| [Finding](#finding) | [v205 selection](../../claims/Yin_C_G0917_v205.md#decision-strict-interpolation) | Selected product, inverse, heat estimates, interpolation, winding and sources. |
| [Finding](#finding) | [v206 selection](../../claims/Yin_C_G0917_v206.md#decision-limit-and-threshold) | Selected increasing-degree arguments and time bound. |
| [Finding](#finding) | [v207 selection](../../claims/Yin_C_G0917_v207.md#decision-two-functions) | Later adoption of the unchanged argument, R1915 and both additional attributions. |
| [Finding](#finding) | [R1915](Yin_R_G1915_v1.md#finding) | Direct comparison after first findings with independent coverage of v207 (3), necessity in (5), the cost (6) and source qualifications. |
| [Finding](#finding) | [R1914](Yin_R_G1914_v1.md#finding) | Independent coverage of v205 (5)–(15), interpolation, boundary count and comparisons within their original hypotheses. |
| [Finding](#finding) | [R1912](Yin_R_G1912_v1.md#finding) | Independent coverage of v203 slot estimates, transport, necessary matrices and disk factors. |
| [Finding](#finding) | [R1911](Yin_R_G1911_v1.md#finding) | Independent coverage of v206 neutral evolution, increasing-degree limits and scaled-time boundedness. |
| [Finding](#finding) | [R1905](Yin_R_G1905_v1.md#finding) | Independent coverage of the v199 single-pair setting and penalty calculation. |
| [Finding](#finding) | [R1904](Yin_R_G1904_v1.md#finding) | Independent coverage of the v197 trace counts, strict margins and catalogue locator issue. |
| [Finding](#finding) | [R1901](Yin_R_G1901_v1.md#finding) | Independent coverage of v195 angular evolution and characteristic estimate for the neutral specialization. |
| [Finding](#finding) | [R1897](Yin_R_G1897_v1.md#finding) | Independent coverage of v193 comparison, neutral preservation, complex composition, record designation and finite exclusions. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent coverage of the observation convention and rank limitation. |
| [Finding](#finding) | [R0562 v1494](Yin_R_G0562_v1494.md#finding) | Independent coverage of the catalogue, J194 and exact record comparison. |
| [Finding](#finding) | [R0562 v1223](Yin_R_G0562_v1223.md#finding) | Independent coverage of the strict-drop reduction only. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Complex root product, multiplicities, leading coefficient, additivity and natural logarithms. |
| [Finding](#finding) | [Pri08](../literature/Pri08/readme.md) | Retained reading of the complex Szegő composition bound, printed pp. 255–256, (1.1) and Theorem 1.1. |
| [Finding](#finding) | [L461 scope](../../ledger/Yin_L_G0461_v1.md) | “Sources and scope”, lines 14–21, Pri08 edition, original reading and statement-level acceptance. |
| [Finding](#finding) | [L461 multiplier](../../ledger/Yin_L_G0461_v1.md#finite-free-contractive-kernels) | Unsigned binomial normalization for the neutral composition and scaled reversals. |
| [Finding](#finding) | [Wal18](../literature/Wal18/Yin_U001.md#wal18-u001) | Weak sequential compactness of probability measures on the compact circle. |
| [Finding](#finding) | [Sha23 disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Holomorphic neighborhoods, strict boundary comparisons and multiplicities in all zero counts. |
| [Finding](#finding) | [Sha23 derivatives](../../literature/pdf/Sha23.pdf#page=53) | Theorem 6.30 on nested disks and on complex lines. |
| [Finding](#finding) | [Sha23 maximum](../../literature/pdf/Sha23.pdf#page=88) | Corollary 7.52 applied on smaller disks for the Schur bound and disk-factor quotient. |
| [Finding](#finding) | [Nat26](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | Distinct-node interpolation in the three-point derivative estimate. |
| [Finding](#finding) | [Mat96](../literature/Mat96/Yin_U001.md#mat96-normalized-confluent-interface) | Lemma 4, pp. 416–417, evaluation and first derivative rows only. |
| [Finding](#finding) | [Mat96 qualification](../literature/Mat96/Yin_U001.md#mat96-torsion-guards) | Separate issue in Theorem 2 outside the determinant use. |
| [Finding](#finding) | [GMR18](../literature/GMR18/Yin_U001.md#gmr18-u001) | Preprint v2, p. 14, (7.2)–(7.3), boundary derivative including multiplicity. |
| [Finding](#finding) | [McC03 criterion](../../literature/pdf/McC03.pdf#page=1) | Printed p. 36, Theorem 1, (2), conjugation convention for disk data. |
| [Finding](#finding) | [McC03 products](../../literature/pdf/McC03.pdf#page=2) | Printed p. 37, disk factors and boundary moduli. |
| [Finding](#finding) | [Sim05 edition](../literature/Sim05/readme.md#edition) | Published pagination and normalized transform. |
| [Finding](#finding) | [Sim05 functions](../../literature/pdf/Sim05.pdf#page=3) | Printed p. 433, (2.2)–(2.5), analytic kernel, normalization and Schur sign. |
| [Finding](#finding) | [Sim05 representation](../../literature/pdf/Sim05.pdf#page=4) | Printed p. 434, (2.6)–(2.8), inverse moments and the rescaling in v208. |
| [Finding](#finding) | [Kab25 sign](../../literature/pdf/Kab25--arxiv-v3.pdf#page=3) | Preprint v3, (1.7), sign reflection for even degree. |
| [Finding](#finding) | [Kab25 time](../../literature/pdf/Kab25--arxiv-v3.pdf#page=12) | Section 2.5.2, centered frequency and heat normalization. |
| [Finding](#finding) | [Kab25 limits](../../literature/pdf/Kab25--arxiv-v3.pdf#page=13) | Equations (2.18)–(2.19) and Proposition 2.17, neutral comparison only. |
| [Finding](#finding) | [Zho15 map](../../literature/pdf/Zho15--arxiv-v3.pdf#page=3) | Preprint v3, Lemma 2.2, (2.2), time and conjugation in the non-Haar case. |
| [Finding](#finding) | [Zho15 inverse](../../literature/pdf/Zho15--arxiv-v3.pdf#page=4) | Proposition 2.3, disk inverse convention for comparison. |
| [Finding](#finding) | [Smy71](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Subplastic monic irreducible factor with positive measure. |
| [Finding](#finding) | [MRW08](../literature/MRW08/Yin_U001.md#mrw08-u001) | Reported exhaustive range and primitivity through the degrees used. |
| [Finding](#finding) | [Mos26](../literature/Mos26/readme.md#complete-small-cores) | 31 May 2026 full catalogue, sign and exhaustion scope. |
| [Finding](#finding) | [Original rows](../../literature/pdf/Mos26/AllSmallMeasures_200.txt) | Header and coefficient halves through degree ten, lines 152 and 154–160. |
| [Finding](#finding) | [J194](../../computations/programs/Yin_J_G0194/readme.md#records) | Record calculation and selected coefficient inputs. |
| [Finding](#finding) | [J194 verifier](../../computations/programs/Yin_J_G0194/record_pair.py) | Record portion of verify_records inspected, with its input and cutoff checked separately. |
| [Finding](#finding) | [J188 bounds](../../computations/programs/Yin_J_G0188/readme.md#cut) | Coefficient bounds after root squaring and exact comparison convention. |
| [Finding](#finding) | [J188 comparison](../../computations/programs/Yin_J_G0188/radial_cores.py) | Ran compare_measure at the rational cutoff \(6/5\) for the selected rows. |
| [Finding](#finding) | [J187 imports](../../computations/programs/Yin_J_G0187/small_cores.py) | Resolution of the source reader and root-squaring implementation. |
| [Finding](#finding) | [J185 reader](../../computations/programs/Yin_J_G0185/pole_catalogue.py) | Selection and reflection of the native coefficient halves by table_rows. |
| [Finding](#finding) | [J144 squaring](../../computations/programs/Yin_J_G0144/pilot.py) | Even and odd coefficient products in graeffe for reciprocal even degree. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Selected active question only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization and unrestricted positive gap. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All nonzero integer polynomials and the two alternatives for the total measure. |
| [Finding](#finding) | [Joint selection](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Scope of the adopted common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full observation, fixed binomial padding and increasing degrees. |
