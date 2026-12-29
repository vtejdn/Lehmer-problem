---
author: Yin
---

# Primitive coefficients at bounded multiples of the first order

<a id="finding"></a>
## Independent review of the full claim

At 2026-12-29T07:54 UTC I found the full statement and argument of [C345 v1027](../../claims/Yin_C_G0345_v1027.md#statement) valid at their stated quantifiers.
Both bounds in (2) hold on the original sequence eventually for each fixed real \(L\ge1\).
One subsequence and one series suffice for (3) at every such \(L\), with the onset allowed to depend on \(L\).
The two conclusions about discrepancies apply after further selection.
Neither growing \(b_i\) nor coprimality is needed.

I worked for Yin as an isolated Codex reviewer outside proof development.
The unassessed candidate had SHA-256 `790C4FBBAABF49A7D6976A552D3A83EFD1089EC1A360038B67705CA66C4A3328`.
I read that text and the necessary mathematical passages and reported my first findings before consulting prior assessments, reviews or source inspections.
I received no development discussion or defense.
This review makes no adoption or Task completion decision.

### Euler coefficients and the limiting group

Since \(A_i(0)=1\), the Euler recursion for \(C_i/A_i\) starts with \(a_{b_i,i}=-u_i\).
For C917 v64 (2), the comparison row \((1,0,1)\) has zero cost and the determinant is \(-B_i\) of order \(b_i\).
At \(H=Lb_i\) the extra logarithmic cost is \(\log L\).
The mean of the absolute log difference is twice the height minus the two means, which are nonnegative by the constant terms.
Replacing \(B_i\) by \(C_i\) in the maximum costs at most \(\log2\).

The two scaled measures sum to at most \(\mu_i\), so the constant boundary modulus of the reflected product and its constant coefficient one give the claimed squared error.
Circle roots cause no additional term in positive frequencies since their logarithm coefficients are square summable.
In v904 (12) the two terms with differentiated reflection ratios have opposite signs, and the remaining derivative acts on the reflected logarithm.
At scale \(M\), truncating each analytic factor by a smooth plateau through \(2M\) preserves the needed coefficients.
The differentiated logarithm divided by \(M\) uses the symbol \(x_+\eta(x)\) on \(2G\).
Its derivative has bounded variation, giving kernel bounds \(O(M)\) and \(O(1/(M|1-e^{i\theta}|^2))\) by two differences, hence bounded integral.
The other factors are bounded, and the last symbol \(\phi(x)/x\) is supported away from zero.
The dyadic cutoffs telescope to one from \(b_i\) through \(N\), and the smooth exponential multiplier undoes the damping at bounded cost.
The \(O(\log(2L))\) cutoffs thus give total norm \(O(\log^2(2L))\).

In the correction through \(n_h\), each shifted coefficient vector costs at most \(e\|D-1\|_2\) times the absolute logarithm coefficient.
Each Euler exponent contributes at most \(1+\log L\) times its magnitude to their sum.
The divisor multiplier on \(a_m\) at \(n=dm\le n_h\) is \(d^{-1}\sum_{a\mid d}\mu_{\rm M}(a)\), with every divisor present because \(m\ge b_i\).
This gives the first \(h\) ranks exactly.
JKS24 applies to the whole polynomial, allowing the uncorrected complex tail, and one can drop its later ranks from the lower bound.
For \(X=C_1\log^3(2L)\), the rank \(\lceil2e^{2X}\rceil\) has reciprocal sum greater than \(2X\) with the denominators \(j+1\).
Fixing this rank before taking \(i\) large allows absorption for every smaller rank and for the chosen rank itself.
The integer lower bound excludes that rank, and the actual count then bounds the sum of magnitudes by (4).

The half-open ranges have bounded integer lists separately, and the diagonal choice also fixes signs of all finite integer combinations.
Consequently the quotient by eventual equality has a translation-invariant total order and is torsion-free.
There are finitely many labels of bounded weight, including when a limiting weight is an endpoint.
A bounded weight also bounds word length, giving finite coefficient collection.
The range majorants in (6) converge because \(\log^3(2m+2)=o(m)\).
Absolute binomial expansion works for both signs of the Euler exponents, and absolute logarithmic convergence excludes the value one in (8).

The phase space is compact metric, and the test for each character involves only finitely many eventually present labels.
Every exact relation holds on the support of the weak limit by continuity.
For a nonrelation the original frequency is eventually a nonzero integer, so its character has zero mean also in the limit.
This proves (7) even for distinct classes of equal limiting weight.
Only this phase argument is compared with v907.

### Excluding an isolated zero before choosing a lattice

In (9) the range estimates need only hold through the fixed truncation in use.
The summable bounds at \(s_0\) first give a common tail cutoff for both logarithms.
The earlier finite product then needs only one open cylinder of phases, independent of \(L\).
That cylinder has positive limiting mass, and weak convergence gives a fixed positive lower bound on the angular probabilities.
Strict comparison on the smaller boundary gives a zero of the truncated model and the stated boundary lower bound.

At \(H=b_i/\tau\) the row cost is \(O_\tau(1)\).
The common Poisson denominator applies to the scaled polynomials, including common circle zeros by logarithmic integrability and radial convergence.
The omitted Euler factors have indices at least \(Lb_i\).
Dividing the cleared error by the nonvanishing denominator preserves this lower bound on the order, so Schwarz division gives (10) with radius ratio at most \(e^{-(s_0-\tau)/b_i}\).
The number of relevant nonzero roots is at most \(\mu_i b_i/s_0\) by Jensen after removing \(z^{b_i}\) from \(B_i\).
Projecting the imaginary diameter of the disk modulo a full turn excludes length \(O(1/b_i)\) per root, hence total probability \(O(\mu_i)\) even for bounded \(b_i\).

The nonnegative center loss has angular mean at most \(\log|O_i(0)|\), using harmonicity of \(\log|O_i|\) and \(A_i(0)=1\).
A fixed bound on the loss therefore leaves an eligible angle after excluding the bad roots.
The larger disk is free of zeros there, so the disk Poisson kernel bounds the loss on the smaller disk by a fixed multiple of its center value.
The resulting \(c_2\) is independent of \(L\).
Choosing \(L\) large and then \(i\) late makes the second comparison strict and forces a forbidden zero of \(B_i\).
This argument applies at every point of the limiting support for which the function does not vanish identically.

### The covering and the strict bound

The vertical reflections in the triangle give period two.
The images of the two high strips lie in opposite half-planes and the two sides map to disjoint real intervals, giving a simple zero in the cusp coordinate.
For each of the two rational maps the preimage of the punctures is exactly \(\{0,1,-1,\infty\}\).
The critical points of \(R\) are \(1,-1\), and those of \(S\) are \(0,\infty\), all deleted.
Lifting paths projected by \(R\) gives surjectivity of \(U\), and over a common evenly covered disk each sheet of \(\Pi\) maps isomorphically to one sheet of \(R\).
The simply connected sheets of \(S\) then give a second universal cover.
The chosen real inverse along the imaginary axis stays in \((0,1)\) and tends to zero at the upper end.
The covering isomorphism preserves the axis with its ends fixed by uniqueness of lifting and monotonicity there.
It is holomorphic by local inversion and hence a positive dilation by the disk automorphism classification.
With \(a=J'(0)\ne0\) and \(q=e^{\pi i y}\), the two leading terms on the axis are \(a^2q^2/16\) and \(a q^c\).
Thus \(c=2\) and \(a=16\).

The inverse germ is uniform for large real part by (6).
A nonzero function omits both punctures, and a lift can be fixed at one point by choosing a logarithm of the nonzero inverse value in the disk.
The exponential agrees with the inverse first locally and then on the common right half-plane.
Cauchy estimates and uniqueness of every subsequential limit on that half-plane give continuity in the phases even at an identically zero function.
Absolute composition there and (7) give (12).
Boundedness permits integration on compact contours and continuation of this identity throughout the half-plane.

Subtracting any finite orthogonal projection from \(g_\omega(t)\) gives a nonnegative squared norm.
Letting real \(t\) decrease to zero for each such projection proves (13) without boundary convergence assumptions.
Only the linear inverse term can contribute at a primitive class.
The resulting bound of 256 on the integer sum of squares already makes that set finite.
Equality would exhaust the bound in (13), leaving a finite exponential sum by the original convergent expansion and analytic continuation.
Its value at zero has modulus at most one by continuity, and squared norm one by (7).
The first class has coefficient of absolute value one in (5), so equality would require at least two classes.
In a totally ordered group the largest minus the smallest then has a unique representing ordered pair among these classes.
The corresponding nonzero Fourier coefficient of the squared modulus contradicts constancy almost everywhere.
Integrality gives (14).

### Prefixes and the two outcomes

Each decomposition reduces the weight of each summand by at least one.
The primitive classes therefore generate the support.
If the generators satisfy a nontrivial relation, dividing its coefficients by their gcd gives a primitive relation by torsion-freeness.
Integer basis operations turn this relation into a coordinate vector, eliminating a generator.
Repeating gives a basis of size between one and the initial number of generators.
The basis representatives give the asserted convergence and eventual separation for each fixed nonzero character.
The minimum ratio on the finite generators gives the cone inequality by addition.
All generator indices are at least \(b_i\) simultaneously for late inputs, so specialization is locally finite.

For fixed \(L\) both the original Euler words and the sums of generators that can contribute have length at most \(\lfloor L\rfloor\) and come from finite lists.
Enlarging by all Euler representations of their classes is still finite by weight, including for classes whose coefficients cancel.
All equalities and inequalities between the resulting exponents stabilize.
Whether an exponent is at most \(Lb_i\) can be decided on the actual input, since all its representations then meet the same cutoff.
This proves (3) also at tied or integral endpoint weights.
Every limiting decomposition contributing there gives strictly smaller occupied actual summands.
Conversely a fixed prefix containing all generators eventually admits only finitely many candidate lists for a decomposition of a generator.
Stabilization excludes each list giving a false relation in the group.
This proves both directions needed for primitivity.
Counting nonempty multisets of at most \(\lfloor L\rfloor\) generators gives the second bound in (2).
For each fixed \(L\) either bound failing infinitely often would yield a violating subsequence to which the entire construction applies.

With model \(-F\) the cleared difference equals \(A_i(F_i-F(z^{d_i}))\).
On the subsequence of nonzero differences its finite order divided by \(b_i\) tends to infinity by (3).
The cone change in v1026 sends the support into the orthant and preserves separation by the adjugate formula.
The common power multiplies scale and order equally and preserves measure.
The finite discrepancy theorem applies, and projection to any occupied denominator coset followed by translation and pullback keeps a nonzero denominator without increasing length.
Changing the sign back preserves length.

For exact agreement I checked the argument of v1026 through the second logarithm separately.
One can use finite congruence orders exceeding the transformed scale by factors tending to infinity in both coefficient estimates.
The first translated error is zero and the error for the least weight still has order at least a fixed positive multiple of the scale by the gap above that weight, with infinite order if no higher weight occurs.
The nested smaller scales, Jensen bounds on both extreme coefficients and the root comparison for full multiplicities use only the two translated omissions and the first logarithm.
They still give the unit-circle root property of \(p_n\) and integral division by the least part.
Bounded negative coordinates and the gap above the least weight give the cone for the second logarithm whenever there are higher terms.
For a single weight this logarithm is zero.
Its exponential excludes nonzero interior zeros of the model, while the first logarithm excludes zeros of one plus the model.
The later height comparison requiring a finite discrepancy is unused.

The power map is onto the punctured disk.
The common primitive divisor has constant term \(\pm1\) and divides integrally by the content formula.
After cancellation the two numerators are each coprime to the reduced denominator, so holomorphicity and the two omissions exclude every nonzero interior root of the reduced triple.
Its initial coefficients remain units.
Jensen and the measure-one characterization give the asserted products, allowing multiplicities, constants and monomials.
The common factor is arbitrary subject to (1), which in particular bounds its logarithmic measure by \(\mu_i/3\) by additivity and nonnegativity.
The claim gives no bound on the next scale of a nonzero discrepancy.

### Source evidence and limits

I found the indicated source evidence sufficient.
I checked the recorded normalizations of Den09 §1, Hay59 (1.2) including circle zeros, JKS24 v2 Theorem 1.1(i) and the integer specialization on pp. 3–4, and Sha23 Corollary 7.44 with strict disk inequalities.
For KRS11 v1 §2.3 I used the ideal triangle covering at the recorded statement scope.
Propositions 1.33–1.34 in Hat02 §1.3 apply on the locally path-connected surfaces with simply connected lifting domains.
ABR01 p. 123 and 1.15, 1.20–1.21 give the disk Schwarz and Poisson facts used here.
I checked the primitive product use against Hun74 Lemma III.6.11 and the general integer polynomial form of Kronecker's theorem against Smy08 p. 322.

For attribution of (11) I checked the online NIST DLMF, Nat26 version 1.2.9, on 29 December 2026 UTC.
The [nome convention](https://dlmf.nist.gov/23.15.i), [definition of the modular lambda function](https://dlmf.nist.gov/23.15.E6) and [expansion](https://dlmf.nist.gov/23.17.E4) give \(\Lambda(q)=\lambda(y)=16q+O(q^2)\).
To check the identification, set \(v=\theta_2(0,q^2)^2/\theta_3(0,q^2)^2\) for small positive \(q\).
The [theta series](https://dlmf.nist.gov/20.2.i) and [20.7.12](https://dlmf.nist.gov/20.7.E12), [20.7.14](https://dlmf.nist.gov/20.7.E14) at zero give \(v\to0\), \(\Lambda(q)=R(v)\) and \(\Lambda(q^2)=v^2\).
Thus the two germs satisfy the same relation \(H(q^2)=(R^{-1}(H(q)))^2\) on the branch at zero.
A first difference of order \(k>1\) would have orders \(2k\) and \(k+1\) on the two sides, which is impossible.
This identifies the classical coefficient in the candidate's normalization.
The proof of (11) itself uses only the coverings.

The mathematical texts before assessment history of C345 v1025 and v1026 and C917 v22 and v64 match the digests in R2605, R2609, R2518 and R2606 with LF endings and a single final LF.
For v1026 I used the clarified text.
For C345 v904 and v907 and C147 v199 I checked the relevant passages directly and compared the scoped findings in R1503, R1508 and R1473 without relying on equality of whole-file digests.
I relied on the established row height and finite discrepancy results at the scopes recorded below.
I did not repeat the underlying area or entropy proofs, audit the original publications in full, check unrelated applications, verify priority or review the research strategies or a Task for completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0345_v1027.md#statement) | All hypotheses, both original-sequence bounds, the common subsequence in (3) and both further selections. |
| [Finding](#finding) | [Euler range](../../claims/Yin_C_G0345_v1027.md#euler) | Full quotient, multipliers, correction, inversion, rank argument and order of choices in (4). |
| [Finding](#finding) | [Phases](../../claims/Yin_C_G0345_v1027.md#phases) | Diagonal selection, order, local finiteness, summability, weak limit and orthogonal characters in (5)–(8). |
| [Finding](#finding) | [Zeros](../../claims/Yin_C_G0345_v1027.md#zero) | Uniform cylinder, truncation, denominators, angular losses and both strict disk comparisons in (9)–(10). |
| [Finding](#finding) | [Cover](../../claims/Yin_C_G0345_v1027.md#cover) | Covering spaces, axis, dilation and the cusp derivative (11). |
| [Finding](#finding) | [Inverse](../../claims/Yin_C_G0345_v1027.md#bessel) | Lifting including the zero case, continuity, coefficient extraction and exclusion of equality in (12)–(14). |
| [Finding](#finding) | [Lattice](../../claims/Yin_C_G0345_v1027.md#lattice) | Rank, signed weights, cone, exact cancellation at every cutoff, primitivity and passage to the original sequence. |
| [Finding](#finding) | [Outcomes](../../claims/Yin_C_G0345_v1027.md#outcomes) | Order, finite discrepancy criterion, exact agreement through the second logarithm and reduced triple. |
| [Finding](#finding) | [Integral recursion](../../claims/Yin_C_G0917_v22.md#euler) | Unique integral expansion for a constant-one series at each finite order. |
| [Finding](#finding) | [Row bound](../../claims/Yin_C_G0917_v64.md#separate) | Estimate (2) with the constant comparison triple at both radii, including its zero coordinate. |
| [Finding](#finding) | [Analytic cutoff](../../claims/Yin_C_G0345_v904.md#prefix) | Adaptation of (9)–(15) to two scaled polynomials without the rotation or deletion of indices. |
| [Finding](#finding) | [Phase comparison](../../claims/Yin_C_G0345_v907.md#laws) | Original integer relations and (4) only, extended here to countably many phases. |
| [Finding](#finding) | [Poisson denominator](../../claims/Yin_C_G0147_v199.md#separation) | Scaled disk majorization, central normalization and common circle roots. |
| [Finding](#finding) | [Cusp coordinate](../../claims/Yin_C_G0345_v1025.md#lift) | Ideal triangle, period, simple zero and monotone real restriction. |
| [Finding](#finding) | [Finite discrepancy](../../claims/Yin_C_G0345_v1026.md#statement) | Hypotheses (1)–(2) for the negative model and the absolute length in (3). |
| [Finding](#finding) | [Initial weight](../../claims/Yin_C_G0345_v1026.md#initial) | Normalization, stabilization of a minimizer, least weight gap and interior height bound. |
| [Finding](#finding) | [Logarithm coefficients](../../claims/Yin_C_G0345_v1026.md#coefficients) | Both uses of (6), congruences of arbitrarily large finite order and the first exponential. |
| [Finding](#finding) | [Translated disks](../../claims/Yin_C_G0345_v1026.md#disks) | Model comparison before finite rank and both scales under exact agreement. |
| [Finding](#finding) | [Least part](../../claims/Yin_C_G0345_v1026.md#least) | Nested scales, mean zero, separating directions and the specialized roots. |
| [Finding](#finding) | [Division](../../claims/Yin_C_G0345_v1026.md#division) | Root multiplicities and integral Laurent division from the translated omissions. |
| [Finding](#finding) | [Second logarithm](../../claims/Yin_C_G0345_v1026.md#second) | Cone after division and zero-free factorization on the punctured disk. |
| [Finding](#finding) | [Height comparison](../../claims/Yin_C_G0345_v1026.md#comparison) | First use of a finite nonzero discrepancy in the height argument, excluded from the exact branch. |
| [Finding](#finding) | [Length bound](../../claims/Yin_C_G0345_v1026.md#rationality) | Absolute presentation bound and transfer by stabilized coefficient tests in the finite branch. |
| [Finding](#finding) | [Signed cone](../../claims/Yin_C_G0345_v1026.md#limits) | Orthant change, common power, integral transformed vectors, separation and coset descent. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Probability arclength, natural logarithm and monomial invariance. |
| [Finding](#finding) | [Jensen](../literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula, radial means and zeros on the circle. |
| [Finding](#finding) | [Ordered inequality](../literature/JKS24/Yin_U001.md#jks24-u001) | Arbitrary complex coefficients, increasing integer frequencies, constant 26 and denominators starting at two. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Holomorphicity past the closed disk, strict inequality and multiplicity. |
| [Finding](#finding) | [Triangle](../literature/KRS11/Yin_U001.md#cover) | All angles zero and ordered vertices after passage to the upper half-plane. |
| [Finding](#finding) | [Inspection scope](../literature/KRS11/Yin_U001.md#inspection) | Statement and normalization for the triangle construction. |
| [Finding](#finding) | [Poisson](../literature/ABR01/readme.md#selected-poisson-attribution) | Positive disk kernel and harmonic reproduction on the larger disk. |
| [Finding](#finding) | [Content](../literature/Hun74/readme.md#primitive-products) | Primitive products over the integers and division after clearing denominators. |
| [Finding](#finding) | [Kronecker](../literature/Smy08/Yin_U001.md#smy08-u001) | Measure one for general integer polynomials with multiplicities and monomial factors. |
| [Finding](#finding) | [R1504](Yin_R_G1504_v1.md#source-completeness-and-reliance) | Recorded Hat02 lifting and uniqueness and ABR01 disk Schwarz and Poisson facts. |
| [Finding](#finding) | [R2518](Yin_R_G2518_v1.md#finding) | Comparison of the integral Euler recursion. |
| [Finding](#finding) | [R2606](Yin_R_G2606_v1.md#finding) | Established integral row inequality with a vanishing comparison coordinate. |
| [Finding](#finding) | [R1503](Yin_R_G1503_v1.md#finding) | Comparison of reflection, dyadic truncation, rank inversion and absorption. |
| [Finding](#finding) | [R1508](Yin_R_G1508_v1.md#finding) | Comparison of the finite phase argument and retention of exact relations. |
| [Finding](#finding) | [R1473](Yin_R_G1473_v1.md#finding) | Comparison of the analytic denominator for a dilated pair. |
| [Finding](#finding) | [R2605](Yin_R_G2605_v1.md#finding) | Comparison of the simple cusp and the interval inverse. |
| [Finding](#finding) | [R2609](Yin_R_G2609_v1.md#finding) | Established finite discrepancy theorem in the clarified version and comparison of the two logarithms and cone change. |
