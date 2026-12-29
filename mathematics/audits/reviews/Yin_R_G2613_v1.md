---
author: Yin
---

# Lifting a short presentation and taking the reduced triple

<a id="finding"></a>
## Independent review of C345 v1030

At 2026-12-29T07:59 UTC I found the full statement and argument of [C345 v1030](../../claims/Yin_C_G0345_v1030.md#statement) valid at SHA-256 `B3C58BF35F19C521AF0235B8770212731289425C5E275874A8576390183E04B5`.
Yin is the record author.
I worked as an isolated Codex reviewer outside proof development.
I formed and reported my initial findings from the candidate and the mathematical texts of its inputs before consulting their assessment histories, source records or earlier reviews.
I received no development discussion or defense.

The conclusions hold on each subsequence satisfying the corresponding hypothesis.
For finite \(K_i\) the assumption \(K_i/N_i\to\infty\) gives a presentation of absolutely bounded total length before cancellation.
All three reduced Laurent polynomials have zero logarithmic measure, and a single signed monomial gives (4) after further selection.
For \(K_i=\infty\) the conclusion concerns the reduced specialized triple directly.

### Exact agreement and finite order

Separation on the support of \(Q\) together with zero forces its constant coefficient to be one and all its other indices to be positive eventually.
The formal expansion of \(1/Q\) is then locally finite in the grading by any such \(e_i\).
The assumptions on \(H\) permit multiplication in that grading, with the same coefficient sums for each choice of sufficiently late grading.
For exact agreement, division by the gcd with constant one leaves all three pairs coprime over the rationals since their sum relation persists.
A common complex zero would give a common nonconstant factor.
A punctured disk zero of the reduced denominator would produce a pole, and such a zero of either other member would violate one of the omissions.
The first coefficients after removing initial powers are \(1,-p_i,1\), so Jensen gives zero measure even with roots on the circle.

For finite order, fix one supported lattice point of \(H\).
All terms up to its index belong eventually to one finite set and are separated there, giving \(b_i=O(N_i)\).
The lower bound on \(N_i\) gives \(K_i\to\infty\), and eventually \(K_i>2b_i\).
The determinant for the displayed rows is \(-A_iF_i-B_i\), with nonzero integral leading coefficient at \(K_i\).
In particular \(B_i\) starts with \(-p_i z^{b_i}\).
The matching orders and coefficients give unit moduli for the constants of all three normalized cross pairs.
After dilation by \(q=e^{-1/K_i}\) their differences have orders \(K_i-r_j-r_k>K_i/2\) for \((r_1,r_2,r_3)=(0,b_i,0)\), and leading moduli at least \(e^{-1}\).
The holomorphic row has no nonzero interior zeros, and the total cost of the other row after dilation is at most \(\mu_i\).

These are exactly the inputs to the radial comparison in C345 v1026.
The coefficient of the distinct determinant count tends to two as the disk enlargement tends to one, and averaging Jensen over the three differences divides this coefficient by three.
The loss from the leading modulus is at most one.
The resulting contraction has vanishing remainder for each fixed input since the dilated entries extend past the closed disk.
At radius \(q^2\) the determinant mean is at least \(-2\).
The pointwise product inequality for the three cross maxima and the nonnegative individual heights therefore give the absolute bound for the polynomial row.
This argument uses no bound for \(H\) or \(Q\) on the unit circle.

### Lifting and cancellation

For \(j_i=\lfloor K_i/2\rfloor\) we have \(1/j_i\ge2/K_i\), so monotonicity gives the same bound at the radius in C147 v319 (2).
That estimate requires just the joint height of the pair \((-B_i,A_i)\) and \(A_i(0)\ne0\).
The bounded dimension, radius and coefficient size give a uniform total length even when the box generators vary.
The congruence \(-B_iD_i-A_iM_i\equiv0\) through \(j_i<K_i\) gives (5) by division by \(A_i\), substitution of \(F_i\) and multiplication by \(Q_i\).
Only the two short polynomials enter the diagonal selection.

There are countably many tests for the finitely many positions, and separation precludes two eventual lattice representatives of one position.
The constant position of \(D_i\) survives.
For fixed \(w\), \(e_i(w)\le j_i\) eventually, including when that index is negative.
In \(D_iH_i\) each possible contributor from \(H\) belongs to one fixed finite set since \(D_i\) has nonnegative indices.
For \(M_iQ_i\) the support of \(Q\) is already finite.
Thus stabilization of the tests at \(w-v\) detects every contribution on either side, with zero contributions at negative specialized indices.
Specializing the resulting identity is legitimate by finite fibers and finite polynomial support.
Since \(Q_{*,i}\) retains its nonzero constant and \(F_i\ne0\), this also proves \(P_*\ne0\).

Gauss's lemma gives unique factorization by adjoining variables successively, and inverting the variables merely makes their factors units.
Fixing the minimizing exponent of the reduced denominator takes only a finite choice.
The grading \(e_i/d\) exists since a positive initial index rules out the zero map.
The splitting by \(u\) realizes the lattice ring as \(R[x^{\pm1}]\) and its series here in the domain \(R((x))\).
Cancellation gives \(P'=Q'F\in R[[x]]\), hence \(P'\in R[x]\).
Separation identifies its first coefficient as \(ap_i\) times a monomial at degree \(b_i/d\).

A positive-degree common divisor over \(\operatorname{Frac}(R)\) would give a primitive divisor over \(R\) by Gauss's lemma.
It would survive inversion of \(x\) since \(Q'\) has nonzero constant.
This contradicts cancellation, so the Euclidean algorithm over the field gives the Bézout identity used in (7) after clearing denominators.
If \(p\mid a\), the reduction of \(Q'\) modulo \(p\) cannot vanish, since (6) would then make both polynomials divisible by \(p\).
Its positive order forces the constant \(D\) in (7) to vanish modulo \(p\), and the domain property forces \(S\) to vanish there too.
Dividing both by \(p\) preserves the same relation with \(Q'\), contradicting finite divisibility of a nonzero coefficient of \(D\).
Thus the chosen positive \(a\) equals one.

### Measures and phases

A nonzero \(D\) has a null zero set on the kernel torus by logarithmic integrability, also when the kernel is trivial.
At every remaining phase (7) excludes a common root, and the specialized Taylor identity extends across the disk by holomorphy.
Taking \(d\)-th roots in the punctured disk excludes denominator zeros there, after which both omissions apply to the other entries.
The first coefficients have unit modulus for every kernel phase.
Jensen in \(x\) and Fubini for the integrable logarithms in the split coordinates give (8).

For each separating direction the two extreme coefficients of each polynomial are integer multiples of monomials.
Jensen from both ends forces both moduli to equal one and all nonzero roots to lie on the circle for almost every phase.
An off-circle root would persist in a small disk at nearby phases by strict boundary comparison.
This gives every phase, including the trivial character, and the monomial case follows directly.
Substitution of the common power preserves this conclusion and (6) gives the required normalization.
The unchanged quotient keeps the discrepancy \(K_i\), with \(\|e_i\|/K_i\to0\) by (1).

### The slow subgroup and the first scale

In (9) the cone is closed under addition and each bounded weight interval meets it in finitely many lattice points.
Every nonconstant term has weight at least \(\delta\), so the inverse with constant one is defined coefficientwise.
On each closed half-plane of positive depth the original series converges uniformly by absolute convergence at the real depth.
Translation absorbs imaginary parts into the phase, and compactness on the phase torus times any compact subset of the half-plane gives a uniform bound for the reciprocal there.
Integration thus preserves holomorphy.
The geometric expansion at large depth is absolutely summable, so orthogonality and analytic continuation give (10) separately for each \(v\).
At radius \(e^{-r}\), the bounds with \(s=rN_i/4\) and \(e_i(v)\ge N_i\lambda(v)/2\) leave a summable majorant proportional to \(e^{-rN_i\delta\|v\|_1/4}\).
The same bound works on smaller radii and justifies multiplication by the inverse at every phase.

Only restriction of a character to \(\Lambda_0\) is needed, and the separating direction argument can be made in that subgroup's own basis.
The positive indices of \(P\) translate the cone without introducing a negative index or enlarging its initial range beyond a fixed finite set for each \(L\).
The unit constant of \(U_i\) retains the first term of \(P_i\), with \(b_i=o(N_i)\) by the slow support.
Equation (9) now gives the two omitted values for the quotient.

At the first scale, separation and the cone bound locate the first term before \(K_i\) eventually, and Jensen with \(\mu_i\to0\) forces its coefficient to be a unit.
The nontrivial support forces \(\lambda\ne0\).
The transverse simplex construction gives the required integral \(M\), and the adjugate transfers the character condition.
With model \(-\widetilde H\), the discrepancy is \(-A_i(F_i+B_i/A_i)\) evaluated at \(z^l\), so the scale and order both acquire the factor \(l\).

The argument through the second logarithm in C345 v1026 also applies to an infinite order here.
For example one may take the smaller of \(lK_i\) and \(\lceil i lN_i\rceil\) for the logarithmic congruences.
This cutoff divided by the transformed scale tends to infinity, even after subtracting the first index.
The initial height estimate uses the first index against the constant row.
For each fixed lattice exponent \(v\) the reflected logarithm estimate needs congruence through an index of order \(O_v(lN_i)\).
That index may grow, but the cone bounds all contributing lattice points by a fixed finite set depending on \(v\).
The first translated difference vanishes identically in the exact case, and the second still has the gap to the next occupied weight or vanishes identically.
Thus the translated zero exclusion, successive removal of ties and full multiplicity division retain their hypotheses.
The second logarithm converges absolutely at all late substitutions by its strict cone and coefficient bound, uniformly in the twists at any fixed interior radius.
The least part has no punctured disk zero at any phase, and the first logarithm gives the other omission.
The real transpose \(M^T\) is invertible, so all original phases occur and surjectivity of \(z\mapsto z^l\) gives both omissions downstairs.
Any infinite sequence of failures would admit the same selection of the least term and give a contradiction.

### Inputs and limits

I checked the applications of both selected proved inputs against their mathematical texts.
With LF line endings and one final LF before assessment history, C345 v1026 and C147 v319 match the reviewed digests in R2609 and R2604 respectively.
I used their unchanged coverage for the underlying radial estimates, the two logarithms and the finite presentation, and checked the changed hypotheses above.
The finite-discrepancy theorem of v1026 alone gives no infinite-order conclusion.
I accepted the recorded source evidence for Haar normalization, Jensen including circle zeros, primitive products, polynomial Bézout coefficients, strict disk comparison and the Poisson formula at the uses below.
I found no unresolved source issue at these interfaces.
I did not reopen the original publications or repeat the underlying area and Gaussian estimates in full.
I did not assess the development history, a bound on the number of discrepancies, the existence of the initial three-term relation or completion of any Task.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1030.md#statement) | All hypotheses and quantifiers in (1)–(4), absolute length before cancellation, subsequences and the exact agreement proof. |
| [Finding](#finding) | [Lifting](../../claims/Yin_C_G0345_v1030.md#lifting) | Signed comparison, dilation, (5), absolute length, diagonal stabilization, all lattice coefficients and nonvanishing. |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0345_v1030.md#reduction) | Laurent cancellation, (6)–(8), prime descent, general and exceptional phases, normalization and the next scale. |
| [Finding](#finding) | [Slow subgroup](../../claims/Yin_C_G0345_v1030.md#slow) | Unsaturated subgroup, (9)–(10), reciprocal, convergence, finite fibers, both omissions and both branches. |
| [Finding](#finding) | [First scale](../../claims/Yin_C_G0345_v1030.md#first) | Signed change of variables, finite and infinite orders, least part, phase descent, eventual quantifier and limits. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Natural logarithm, probability Haar measure and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, §1.2, (1.2), centered formula after monomial removal, multiplicities and circle zeros. |
| [Finding](#finding) | [Gauss](../literature/Hun74/readme.md#primitive-products) | Lemma III.6.11 over a unique factorization domain and primitive divisibility. |
| [Finding](#finding) | [Polynomial Bézout identity](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9, polynomial example and III.3.11 over the fraction field in (7). |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality for isolated zeros. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Disk kernel, harmonic reproduction and bounds on the smaller disk. |
| [Finding](#finding) | [Earlier criterion](../../claims/Yin_C_G0345_v1026.md#statement) | Comparison of model, finite order, rank and absolute length hypotheses. |
| [Finding](#finding) | [First index](../../claims/Yin_C_G0345_v1026.md#initial) | Separation, minimum, gap and height in (4)–(5). |
| [Finding](#finding) | [Coefficients](../../claims/Yin_C_G0345_v1026.md#coefficients) | Reflected estimate, finite congruences, (6)–(7) and the first logarithm. |
| [Finding](#finding) | [Translated disks](../../claims/Yin_C_G0345_v1026.md#disks) | Both scales, uniform errors, exact agreement and (8). |
| [Finding](#finding) | [Least part](../../claims/Yin_C_G0345_v1026.md#least) | Integrability, tied weights, zero measure and every phase in separating directions. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v1026.md#division) | Full multiplicity, exponential sum and integral divisibility in (9). |
| [Finding](#finding) | [Second logarithm](../../claims/Yin_C_G0345_v1026.md#second) | Cone, agreement after removal of the first power, convergence and twisting. |
| [Finding](#finding) | [Dilation](../../claims/Yin_C_G0345_v1026.md#comparison) | Both rows, normalized differences, weighted zeros, contraction and height in (10). |
| [Finding](#finding) | [Short presentation](../../claims/Yin_C_G0345_v1026.md#rationality) | Radius, (12), positions and diagonal tests for lattice coefficients. |
| [Finding](#finding) | [Signed cone](../../claims/Yin_C_G0345_v1026.md#limits) | Transverse simplex, integral transformation, scale and character separation. |
| [Finding](#finding) | [Local presentation](../../claims/Yin_C_G0147_v319.md#local) | (2)–(3), joint height, truncation through the chosen index, denominator, box and coefficient bounds. |
| [Finding](#finding) | [Analytic comparison](../../claims/Yin_C_G0345_v1024.md#comparison) | Holomorphic rows, (5), leading coefficient loss and contraction only. |
| [Finding](#finding) | [Row heights](../../claims/Yin_C_G0917_v64.md#separate) | Integral comparison with a constant row and pointwise product inequality. |
| [Finding](#finding) | [Area input](../../claims/Yin_C_G0917_v20.md#ahlfors) | Normalization and hypotheses of the three-value disk bound. |
| [Finding](#finding) | [Radial estimate](../../claims/Yin_C_G0917_v20.md#radial) | Conditions in (10)–(12) and the determinant coefficient. |
| [Finding](#finding) | [Order split](../../claims/Yin_C_G0917_v20.md#orders) | High-order case and averaging in (18) with the dilation penalty. |
| [Finding](#finding) | [Analytic cutoff](../../claims/Yin_C_G0345_v904.md#prefix) | Reflection and the single-frequency consequence of (11)–(13). |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0147_v199.md#separation) | Harmonic majorization and coefficient energy for real scaled polynomials. |
| [Finding](#finding) | [Integer entropy](../../claims/Yin_C_G0147_v199.md#entropy) | Gaussian comparison for the rounded outputs. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0147_v293.md#rows) | Detection of the first nonzero difference and entropy on retained rows. |
| [Finding](#finding) | [Shifts](../../claims/Yin_C_G0147_v310.md#shifts) | Universal choice of row set in (2), total mass and box size. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Unchanged finite-order argument, radial inputs, two logarithms, division and signed cone criteria at the inspected text. |
| [Finding](#finding) | [R2604](Yin_R_G2604_v1.md#finding) | Finite presentation, shift estimate, truncation, entropy and rank at the inspected text. |
