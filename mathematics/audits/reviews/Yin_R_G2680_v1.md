---
author: Yin
---

# Independent review of four rotations and logarithmic energy on the axes

<a id="finding"></a>
## Reduction, restrictions and first discrepancies

At 2026-12-29T14:25 UTC I found the full statement and proof of [G0979 v4](../../claims/Yin_C_G0979_v4.md#axes) valid for the specified sequences.
The finding covers the clarified text with SHA-256 `39C1B0501FE0796AFF481150C9F39FF2B30D50EF9C054DA7330B6E71E806CFDD`.
I worked for Sheng Yin as an isolated reviewing agent outside proof development.
I examined the unassessed claim and the necessary mathematical passages before reporting my first findings, without prior judgments, development discussions, drafts or author defenses.
I then checked the input decisions, earlier findings and source evidence.
The initial text had SHA-256 `7C9EBAEE01E6694335FDA4FA24A6370921515BE65B78DEE83607DEEF74E45402`.
I flagged that the overview's description of (16) could suggest that \(\Psi\) must have degree two.
The coordinating agent clarified that the degree is at most two, as the displayed formula allows \(e_2=0\).
Restoring that single line in memory recovers the initial digest.
This clarification leaves the mathematical hypotheses and proof unchanged.

### From four rotations to two moduli

The factorial choice makes every ratio order after the \(t\)-th power exceed the sequence index.
Removing the first monomial scales the columns by units and shifts the rows, and the first coefficient is a sign on the small-measure tail.
Any dependent proper sublist would give three columns of rank at most two by adjoining a column if necessary.
Their distinct \(B_2t\)-th powers contradict the rank-two count.
The four columns therefore have rank three and each complementary minor of a fixed basis of rows is nonzero.

For each prime the cyclotomic polynomial argument applies to every vanishing subsum, with rational signs in the coefficient field.
For \(p>24\) even one nonzero block of \(p\) distinct powers is impossible.
Intersecting the resulting partitions keeps equality of the \(W\)-th powers and zero subtotal in every class.
An isolated column would have zero total, contrary to its minor.
For a connected graph the fixed rows and three chosen pairs of permutations determine all six powered ratios at that row.
The number of choices is absolute.
If the disconnected rows used at most one matching, a common edge would therefore give boundedly many occupied classes modulo its ratio order after powering by \(W\).
The bounded-index conclusion gives a divisor of that order dividing \(t\), with bounded quotient, contradicting divergence even after allowing the fixed factor \(W\).
Two different matchings connect all four indices, forcing equal coefficient moduli.
The chord argument covers a zero midpoint separately and includes a double endpoint, so every row admits a matching.

For a prime selected at \(v_p(L)>v_p(2B_3t)\), multiplicity and nonconstancy leave exactly two pairs.
In the labeling \(14|23\) each cross ratio has the full primary order, and both other matchings fix the same powered value of \(\zeta_1\zeta_4/(\zeta_2\zeta_3)\).
Squaring a cross ratio loses only one factor at \(2\), and the remaining order still exceeds both within-pair orders.
Thus the common class modulo \(a_j\) works even for a row admitting more than one matching.
The constant row permits at most one nonzero offset.
If at most one type had divergent reduced modulus, an edge in that type would have order dividing \(2B_3t\) times the product of the bounded reduced moduli.
This also works for an arbitrary edge when all three are bounded.
Each retained projection must occupy increasingly many classes by the same bounded-index theorem.
Conversely the product of the two vanishing alternatives supplies a nontrivial relation on \(1,x,y,xy\).
Their powered values are distinct eventually for each fixed \(B\), since the two orders after powering remain coprime and each loses at most \(B\) beyond the factor from \(t\).

### Radial bounds at both scales

For centered axes the determinant at the pivot rows is bounded below by the product of the two differences from one.
For the shifted three-axis pair \(1,2\), the assumption \(w\ge p_3\) leaves the initial row shape unchanged before \(p_3\), including \(w=\infty\).
The rows before \(p_2\) lie in the two-dimensional span specified in the proof.
For two shifted axes with \(q<p\), the absence of a second change before \(p\) and \(d>p\) give the asserted pivots.
With \(q<q'<p\), subtracting the two normalized rows isolates the factor \(|1-\eta^{q'-q}|\), and \(a\mid q'-q\) gives \(\operatorname{ord}_{b_0}(q'-q)\ge d/(q'-q)\).
Each excluded arc has small relative size with an error tending to zero by the corresponding order hypothesis.
The finite union leaves more than half of each group, so every shift is a quotient of two good choices.
Rotation invariance and nonnegative individual means give the required passage from the four-entry height to (5).

For positive pivots \(s<t_0=M\) the Wronskian starts with modulus \(\Delta s t_0(t_0-s)\) at degree \(s+t_0\).
The two scaled derivatives use only the reflected logarithm, the individual zero costs and the log ratios bounded in mean by \(2H_{2N}\).
Unimodular constants do not affect these bounds.
Iteration therefore costs \(O_\delta(1+\log(N/M))\) under separation, and even without separation the integer gap forces \(N\to\infty\) along divergent heights with \(N\ge M\).

For propagation the signed pair sums either start with a constant bounded away from zero or have an edge difference at a pivot of order at most \(M\).
The extra exclusion near \(-1\) controls the shifted constant sums.
The lower mean in the angular argument thus loses at most a fixed additive constant.
It disappears on division by the local mass, and the two possible repeated maxima still give the same superharmonic lower bounds.
The integration over intervals of length at least \(A/2\) cancels the \(1/A\) loss in the Poisson estimate.
Choosing the local tolerance after \(A\) leaves the lower fraction in (6) independent of \(A\).
At a divergent maximum of \(H_N/(N/X)^{1/2}\) the doubling ratio is at most \(\sqrt2\).
Unbounded \(N/X\) would contradict (6) for one fixed large \(A\).
For bounded \(N/X\), applying (6) with a still larger fixed \(A\) compares the maximum with \(H_X\) by monotonicity.

The unscaled model-corrected ratios have contact at least \(b\), with \(\delta X\le b\le X\).
Clearing the unit binomials preserves the two unit constants and each measure \(\mu\).
Multiplying the Euler derivative by both disk products removes its poles, including shared or repeated zeros.
Division by \(bz^b\) costs at most \(e/b\) on \(r_X\), against the derivative scale \(X\).
The depth bound and Poisson estimate give bounded reciprocals on \(r_{X/A}\) when \(2\mu X/A\le1/2\), including by approach from below at the boundary.
Radial integration restores \(e^{-bA/X}\).
Divergence of \(H_X\) would imply \(H_{2X}\ll H_X\) and \(X\to\infty\), permitting a fixed large \(A\) that contradicts (6).
This covers bounded \(\mu M\) without separation and bounded \(\mu J\) at the later test.

### Integer exponents and the energy estimate

With \(N=LX\), the reflected product has squared distance from one at most \(e^{4\mu}-1\) in \(L^2\).
The smooth dyadic cutoffs from \(b\) through \(N\) cost \(O_\delta(\sqrt L\log(2L))\) by (5).
Before the \(h\)-th active position is passed, the harmonics cost \(O_\delta(\log(2L)S_h)\) for \(S_h\) the sum of the first \(h\) absolute exponents.
All divisors of an index outside the multiples of \(d\) are also outside them.
The reflected convolution and Parseval thus cost \(O_\delta(\sqrt\mu\log(2L)S_h)\) without assuming a bound on \(S_h\).
Inversion through \(\lfloor N/b\rfloor\) includes all needed divisors and the projection afterwards removes new multiples of \(d\) at norm cost at most two.
The ordered inequality applies before discarding the arbitrary tail on its lower-bound side.
Its first term is now \(O_\delta(\sqrt L\log^2(2L))\) and its error \(O_\delta(\sqrt\mu\log^2(2L)S_h)\).
For fixed \(L\) choose a rank whose harmonic sum exceeds twice the first bound.
The error absorbs up to this rank since \(S_h\) is at most \(h+1\) times the weighted sum.
Integrality excludes reaching the chosen rank, giving (7) at the actual last rank, with the empty list automatic.

The box difference can be bounded in terms of \(L,\delta\) and the constants in (7).
It therefore preserves the required divergent orders in the sense that their images stay nonzero.
At most \(L/\delta\) factors with repetition and one offset occur, so the centered representatives add without ambiguity.
Deleting the inactive factors multiplies by a unit in \(\mathbb Z[[z^d]]\), preserving the axes and their first changed coefficients.
The half-damped majorant converges since \(\sqrt L\log^2(2L)=o(L)\).
For a chosen \(L\) only finitely many bounds are imposed on the input.
The same majorant controls the inverse, so the small uniform truncation error ensures nonvanishing throughout the closed smaller disk.

For each self energy, removing the initial power before Jensen leaves a leading integer times a character difference.
The logarithm of the modulus of that difference is integrable with mean zero.
The exceptional equality set has measure zero.
The positive parts are bounded for each input, so the mean lower bounds and (8) justify absolute integrability and passage to almost every fixed circle point.
Applying (21) of G0345 v991 to the probability difference bounds the sum of the two self energies by twice the cross energy.
Both Jensen excesses are nonnegative, giving (10) since the leading integers have modulus at least one.
The weighted measures have zero mass and variations bounded by the original image probabilities.
Symmetry extends the negative energy to a positive semidefinite Hermitian form, also after averaging.
The Fourier series of \(-\log|1-z|\) converges radially in \(L^2\) on the circle and gives \(1/(2|h|)\) at a nonzero \(h\)-th power of a first character, and zero otherwise.
The conjugated second weight contributes \(\xi^{-n}\mathbf v^{-\ell}\).
This gives exactly (11), including the factor two on the left.

On adjoining the finite groups the circle components of the first characters are still nonzero.
They ensure Haar distribution and uniqueness of any power representing the test character.
The finite components retain the original residues even if a box multiplier is a nonunit.
For \(n\le CM\) the denominators off multiples of \(d\) divide the fixed \(D\) in the claim.
A nonzero coefficient then costs at least \(e^{-C\tau}/D\) in (11), excluding a zero main term and powers larger than \(4D^2\) in modulus for sufficiently small \(\tau\).
There are only finitely many remaining bounds to compare with \(D^{-1}\mathbb Z\).
One small \(\tau\), then a large fixed \(L>C\), then a sufficiently late input give (12) simultaneously over this range.

### Three axes and the centered model

With a shift and \(w\ge p_3\) the first term involving the last variable has a nonzero integer logarithmic coefficient at \(p_2\).
Its last frequency kills the second main term in (11), contradicting the lower bound \(e^{-\tau}\).
For \(w<p_3\), forgetting the first modulus permits (12) at \(w+p_2+p_3\).
Each of the last two residues requires a separate exponent, and neither can occur twice by the degree budget.
Their first residues sum to \(2r_1\), leaving the nonzero residue of \(w\).
The remaining cost is at least \(w\), forcing exactly the three initial exponents.
The six permutations in the cubic logarithm give modulus at least two against the upper bound one.
This includes the centered case \(w=p_1\) without a size or order condition on \(p_1\).

When \(d/X\to\infty\), coprimality gives unique nonnegative coordinates below \(d\) on the semigroup generated by \(a_2,a_1\).
Formal multiplication and inversion preserve this support.
For \(X=J\) clearing the two denominators in \(G-H\) leaves a bounded half-damped series vanishing through \(LJ\).
The singular factor left in the relative error is \(|1-xy|^{-1}\), with uniformly bounded half moment in the second phase.
The integrated positive logarithm is therefore \(O_\tau(e^{-\tau L/4})\).
Jensen for \(H\) and zero mean for \(G\) bound the negative part by the positive part even if \(H\) has zeros.
This proves (13) and transfers (11) to the analytic logarithm of \(G\) at the stated precision.

Extracting the first positive \(v\)-degree after division by \(U\) gives (14).
For \(k>0\) other than \(e\) the first energy weight is at most \(1/2\), while the second is one.
Choosing \(\tau\) before \(L\) leaves a strict margin below the cost of a nonzero integer, uniformly through \(CX\).
The exceptional reciprocal coefficient is \(-\alpha\), and the exchanged argument gives \(-\beta\).
Allowing one extra multiple of \(X\) for the other first term permits inversion through the requested degree.
This proves (4) at \(M\).
Since \(q\nmid p\), infinitely many multiples of \(p\) retain a nonzero model coefficient, so \(J\) is finite and \(J/M\to\infty\).
A bounded subsequence of \(J\mu\) with \(J/d\to0\) would give the same agreement through \(J\), a contradiction.

### Shifted models and later discrepancies

For (15), at \(p+q\) one exponent outside the multiples of \(b_0\) is necessary.
If \(q<p\), several such terms could only be copies of \(q\), and their bounded count would be one modulo the diverging order of \(q\).
If \(p<q\), two already exceed the degree.
The residue modulo \(a\) forces the other cost \(p\), so the coefficient is \(-\beta[z^p]F\).
If \(a\nmid p+q\), its nonzero integral size forces both powers in the shifted version of (12) to have absolute value one.
The plus residue would make \(a\mid p\), leaving \(k=2\).
Divisibility by \(a\) gives \(k=1\) directly.
When \(d/M\to\infty\), bounded order \(l\) of \(r\) would give centered moduli \(a/l,b_0\) with both projected orders at least \(d/(lM)\).
Equation (4) then forces a term at \(2q\), forbidden by the original shifted support.

In (17) two first coordinates for the same degree differ by a multiple of \(a\).
Their whole interval has length \(O_\delta(LM/b_0)=o(a)\), giving uniqueness for products as well.
After multiplication by \(u^P\) the first generators are \(P,Q\).
The \(V^Q\) coefficient of the logarithm in (18) reads off the inverse of \(A\).
Only frequencies \(-P,0,P\) can escape the strict energy test, leaving the two possible positive powers of \(U^P\) in that inverse.
At \(k=2\) its first nonconstant degree is \(2P\), so \(c=0\).
The coefficients defining \(\Psi\) are bounded by (7) through \(2M\), since all terms of positive degree in range cost at least \(\delta M\).
On a subsequence with fixed \(\Psi\), the absolute coefficient estimate after damping gives \(|[X^j]\Psi^{-1}|\le C_\tau e^{\tau j}\) with \(C_\tau\) independent of \(j\).
One can choose a separate fixed truncation for each \(j,\tau\).
Letting \(\tau\) decrease gives convergence in the open unit disk and hence measure zero by the unit constant.
Finiteness of the possibilities gives the eventual result.

Multiplying out the identity after (18) cancels the terms in \(cY\).
Only \(\log(1+Y/X_0)\) contributes to the coefficient of \(U^{-P}\), and its contribution is \(Y\).
The substitution is valid since \(Y/X_0\) starts in degree \(q\).
When \(k=2\) the recursion contains only odd powers of \(B\), keeping \(aj-p\) even for every surviving term.
For \(j>Q\) the second weight is at most \(1/2\), excluding every such integer coefficient through the chosen range.
This proves (16), including odd \(p\) at \(k=2\).

In the second configuration, below \(p\) and through any fixed multiple of \(M\), each nonconstant term has residue \(r\) modulo \(a\).
No product of two or more such terms can have that residue, by the bound on their count and the order of \(r\).
Thus the logarithmic test gives signs and only the residues \(\pm q\) modulo \(b_0\).
Uniqueness below \(d\) forces the negative choice at \(q'\).
Write \(s=q+q'\).
If \(p<s\), a product at \(p+q\) made only of the two early terms would need one more \(q\) than \(q'\) and hence degree at least \(s+q\).
The remaining contribution forces \(d\mid 2p+s\) or \(d\mid p+s\), impossible.
For a first discrepancy \(n\ge s\) in a fixed range outside the multiples of \(b_0\), the order of \(r\) excludes a model harmonic and the same residue test would return \(q\) or \(q'\).
At a multiple of \(b_0\), the shifted support excludes \(n+q\) and the order of \(q\) excludes a model harmonic there.
Only \(-\beta c_n\) remains since the model inverse has no positive term below \(q\) and \(2n>n+q\).
The same divisibility contradiction proves (19) and forces \(p=s\), including when \(p=\infty\) was initially allowed.

For finite \(J\) in either shifted model assume \(J/d\to0\) and pass to a putative bounded subsequence of \(J\mu\).
Then \(M=o(J)\).
The unit constant and zero measure of the integral \(\Psi\) put all its roots on the circle, so the binomials used in clearing denominators have coefficients of modulus one.
For \(k=2\) the nonconstant degrees use \(x^2,y^2,y/x,xy\), all integral.
In both models the first coordinate of each factor has absolute value \(O(n/b_0)\) at degree \(n\), by the stated size ratios.
The degree equation fixes the first coordinate modulo \(a\) and all sums lie in an interval of length \(O(LJ/b_0)=o(a)\).
The additive projection of \(G^*\) agrees through \(LJ\).
Clearing all four denominators leaves a bounded half-damped tail because the new factors start at \(J\).
If the remaining product has at most \(B\) factors, the power \(1/(2B)\) and Hölder require only inverse half moments of individual binomials.
Their positive integer \(z\)-degrees preserve circle probability even at fixed phases.
Jensen again transfers the logarithmic test with arbitrarily small error.

For (16) the same reciprocal and \(Y\) tests determine the previous model through \(J\).
For (19) and \(b_0\nmid J\), the first frequency \(P\) would force harmonic one of a model factor, while \((2J-s)/a>Q\).
When \(b_0\mid J\), one has \(a\nmid J\) and the test at \(J+q\) has frequency \((2J/b_0+P,-Q)\).
The second coordinate forces harmonic one of the first factor, incompatible with the first coordinate.
Each case has a nonzero integer coefficient and a weight at most \(1/2\), contradicting (11).
Thus \(J\mu\to\infty\) on the claimed subsequences.

### Examples, sources and scope

The two geometric sums in the first example occupy all projected classes.
Multiplication by \(1-z^d\) first changes the unit series at \(d\), and the pivot minor and alternating relation give rank three.
In the second example the common numerator expands as \(1-(x+x')y+hy^2\).
Both denominators on the right divide \((1-z^D)^2\), even with repeated factors.
The shift by \(D\) preserves the two axes and the binomials give zero measure.
The two opposite lifted frequencies account for the two mixed directions.
Neither example supplies the required nonempty nontorsion multiset.

I checked the six selected prior decisions and the independent findings below at their actual uses.
The claim bodies before assessment history, normalized to LF with one final newline, reproduce the prior review digests for G0979 v1 and v2, G0974 v1 and v2 and G0345 v991.
For G0345 v904 the digest in R1503 is recovered by restoring the old page locator in the unrelated Boyd–Mossinghoff example.
I relied on the earlier coverage of the bounded-index theorem and checked the arguments adapted here at the cited passages.

I found the recorded source evidence sufficient.
Deninger §1 gives the total logarithm with Haar probability, and Hayman's centered formula (1.2) allows zeros on the circle after initial powers are removed.
Milne's Lemma 5.9 and Theorem 5.10 give the rational degrees whose quotient is \(\varphi(p^a)\) over the prime-to-\(p\) cyclotomic field.
The grouping by \(W\)-th powers also follows by partitioning into minimal rational vanishing subsums and using Mann's Theorem 1 as attributed by Evertse after (2.1) on printed p. 46.
This identifies the known result, while the local cyclotomic argument proves the grouping directly.
The disk Poisson formula applies on interior closed disks in the propagation argument.
Theorem 1.1(i) of Jaming, Kellay and Saba, arXiv:2303.10919v2, pp. 3–4, gives \(1/26\) with denominator \(j+1\) starting at rank one for arbitrary complex coefficients, with one-period normalization at integer frequencies.
I used the existing source inspections without reopening the publications, auditing their original proofs or recursively reviewing unrelated parts of earlier claims.
This review concerns the intermediate claim only.
The unrestricted rank-three count and Task completion remain outside the conclusion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Four rotations](../../claims/Yin_C_G0979_v4.md#axes) | Factorial quantifiers, minimality, grouping, paired components, the index loss and both directions of the two-modulus equivalence. |
| [Finding](#finding) | [Restrictions](../../claims/Yin_C_G0979_v4.md#statement) | All hypotheses, both scale alternatives, three-axis exclusions, signs, fixed ranges, shifted models and the clarified degree bound. |
| [Finding](#finding) | [Radial bounds](../../claims/Yin_C_G0979_v4.md#radius) | All pivot patterns, good shifts, complex determinants, (5)–(6), maximization and corrected contact at both scales. |
| [Finding](#finding) | [Finite approximation](../../claims/Yin_C_G0979_v4.md#prefix) | Uniform constant and range-dependent onset in (7), character choices, exact truncation, damping and nonvanishing. |
| [Finding](#finding) | [Image measures](../../claims/Yin_C_G0979_v4.md#energy) | Jensen excesses, absolute integrability, signed and complex weights, Fourier factors and (8)–(11). |
| [Finding](#finding) | [Shifted third axis](../../claims/Yin_C_G0979_v4.md#three) | Exclusion when the minimum is at least the third-axis pivot, including an empty set. |
| [Finding](#finding) | [Mixed coefficients](../../claims/Yin_C_G0979_v4.md#mixed) | Signs, finite components, integral denominators and simultaneous exact bounds in (12). |
| [Finding](#finding) | [Earlier third term](../../claims/Yin_C_G0979_v4.md#third) | Projection, degree budget and cubic coefficient for the centered and remaining shifted cases. |
| [Finding](#finding) | [Positive frequencies](../../claims/Yin_C_G0979_v4.md#positive) | Both scales, uniqueness, (13)–(14), reciprocal coefficients, (4), finiteness of the first discrepancy and its measure cost. |
| [Finding](#finding) | [One change per axis](../../claims/Yin_C_G0979_v4.md#shift) | Both pivot orders, automatic order of the offset, (15)–(18), degree and measure of the auxiliary polynomial and parity. |
| [Finding](#finding) | [Two early changes](../../claims/Yin_C_G0979_v4.md#twochanges) | Pivot differences, both signs, coincidence at the sum, absence of further terms in fixed ranges and (19). |
| [Finding](#finding) | [Later shifted discrepancies](../../claims/Yin_C_G0979_v4.md#later) | Both rational models, signed lifts, projection error, integrability and both residue cases for finite discrepancies. |
| [Finding](#finding) | [Examples and limits](../../claims/Yin_C_G0979_v4.md#limit) | Geometric expansions, ranks, measure, projections, opposite lifts and unresolved scale regimes. |
| [Finding](#finding) | [Rotation count](../../claims/Yin_C_G0979_v2.md#statement) | Rank, stabilizer, small-measure thresholds and powered component multiplicities. |
| [Finding](#finding) | [Cyclotomic grouping](../../claims/Yin_C_G0979_v2.md#minor) | Both prime cutoffs applied to vanishing sums of at most 24 terms. |
| [Finding](#finding) | [Rank induction](../../claims/Yin_C_G0979_v2.md#rank) | Rank-two threshold, divisibility and comparison with the rank-three upper bound. |
| [Finding](#finding) | [Rotation decision](../../claims/Yin_C_G0979_v2.md#decision-rotations) | Selected proof and independent finding for the count and multiplicities. |
| [Finding](#finding) | [Bounded index](../../claims/Yin_C_G0979_v1.md#statement) | Uniformity at fixed class count for arbitrary moduli, normalization and equal root multiplicities. |
| [Finding](#finding) | [Composite inversion](../../claims/Yin_C_G0979_v1.md#prefix) | Averaging, inversion before deletion, arbitrary tails and absorption. |
| [Finding](#finding) | [Moduli decision](../../claims/Yin_C_G0979_v1.md#decision-moduli) | Selected support for the orbit conclusion and coefficient recovery. |
| [Finding](#finding) | [Height estimate](../../claims/Yin_C_G0974_v1.md#test) | Radial means, monotonicity and dependence on the pivot minor. |
| [Finding](#finding) | [Wronskian](../../claims/Yin_C_G0974_v1.md#determinant) | First coefficient, scaled derivatives, reflection cost, omitted column and iteration for complex rotations. |
| [Finding](#finding) | [Pivot decision](../../claims/Yin_C_G0974_v1.md#decision-pivots) | Selected derivative calculation and radial estimate. |
| [Finding](#finding) | [Propagation](../../claims/Yin_C_G0974_v2.md#propagation) | Doubling hypothesis and independence of the fraction from the fixed shrinkage. |
| [Finding](#finding) | [Angular estimates](../../claims/Yin_C_G0974_v2.md#windows) | Reflection, initial constants, (7)–(10) and harmonic limits for the signed rotations. |
| [Finding](#finding) | [Combining intervals](../../claims/Yin_C_G0974_v2.md#combine) | Superharmonic comparison, cancellation of the interval scale and absorption. |
| [Finding](#finding) | [Growth](../../claims/Yin_C_G0974_v2.md#bounded) | Maximization following (13) with exponent one half and lower scale at least the last pivot. |
| [Finding](#finding) | [Inner circles](../../claims/Yin_C_G0974_v2.md#inner) | Blaschke correction, scaled derivative and radial integration for contact of at least the chosen order. |
| [Finding](#finding) | [Propagation decision](../../claims/Yin_C_G0974_v2.md#decision-propagation) | Selected proofs for the radial estimates at the cited interfaces. |
| [Finding](#finding) | [Formal product](../../claims/Yin_C_G0345_v904.md#method) | Unique integral exponents for constant-one series and cancellation on multiples. |
| [Finding](#finding) | [Fourier cutoffs](../../claims/Yin_C_G0345_v904.md#prefix) | Damped logarithms, (9)–(14), Parseval error, ordered inequality and absorption with the new height bound. |
| [Finding](#finding) | [Damping](../../claims/Yin_C_G0345_v904.md#quadratic) | Product estimate (18) for both exponent signs and uniform tail control. |
| [Finding](#finding) | [Prime decision](../../claims/Yin_C_G0345_v904.md#decision-prime-class-factorization) | Selected proof of the formal and analytic estimates used here. |
| [Finding](#finding) | [Energy sign](../../claims/Yin_C_G0345_v991.md#energy) | Gaussian proof of (21), compact supports, mass zero and absolute integrability. |
| [Finding](#finding) | [Energy decision](../../claims/Yin_C_G0345_v991.md#decision-many-distinct-values) | Selected proof of the signed logarithmic energy inequality. |
| [Finding](#finding) | [Rational relations](../../claims/Yin_C_G0345_v204.md#orders) | Comparison with the local proof and attribution of the all-pairs bound only. |
| [Finding](#finding) | [Mahler convention](../literature/Den09/Yin_U001.md#mahler-measure) | Section 1, total logarithm, linear factors and natural normalization. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Part I, Section 1.2, (1.2), centered counts with multiplicity and boundary roots. |
| [Finding](#finding) | [Cyclotomic degree](../literature/Mil22/Yin_U001.md#cyclotomic-degree) | Characteristic zero and relative degree from the coprime product. |
| [Finding](#finding) | [Mann attribution](../literature/ND26/Yin_U005.md#nd26-u005-mann) | Evertse after (2.1), rational minimal blocks, repeated roots and both signs. |
| [Finding](#finding) | [Evertse editions](../literature/Eve99/readme.md#published) | Published locator for the attribution and distinction from the manuscript. |
| [Finding](#finding) | [Poisson formula](../literature/ABR01/readme.md#selected-poisson-attribution) | Interior closed disks and harmonic reproduction. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Theorem 1.1(i), sorted integer frequencies, one period and arbitrary complex tail. |
| [Finding](#finding) | [R2668](Yin_R_G2668_v1.md#finding) | Independent coverage of the arbitrary-modulus theorem, normalization, projection and inversion. |
| [Finding](#finding) | [R2669](Yin_R_G2669_v1.md#finding) | Independent coverage of the minor, multiplicities and rank bound. |
| [Finding](#finding) | [R2640](Yin_R_G2640_v1.md#finding) | Independent coverage of the original Wronskian estimate. |
| [Finding](#finding) | [R2655](Yin_R_G2655_v1.md#finding) | Independent coverage of the disk products, propagation and maximization. |
| [Finding](#finding) | [R1503](Yin_R_G1503_v1.md#finding) | Independent coverage of formal exponents, cutoffs, damping and the ordered estimate. |
| [Finding](#finding) | [R2318](Yin_R_G2318_v1.md#finding) | Independent coverage of (21) and its kernel convention. |
