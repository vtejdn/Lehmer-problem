---
author: Yin
---

# Independent review of polynomial products on additive cubes and periodic quotients

<a id="finding"></a>
## Whole-proof finding

At 2026-12-16T02:36 UTC I found [C933 v81](../../claims/Yin_C_G0933_v81.md#statement) supported throughout at its stated scope, including (1)–(15) and both limits.
The finite-field extension (2) retains the standing characteristic restriction and allows zero product coordinates.
The product condition is imposed only on the support, while the degree condition holds on the whole group.
The arithmetic application gives necessary conditions on a bounded-degree parametrization and leaves both alternatives of the unrestricted Lehmer problem open.

Sheng Yin is the human record author.
I worked in a separate Codex context outside proof development and repair, with no collaborator dialogue or proposer defense.
I received the fixed locator, digest, Task and allocation context, source authorization and questions to check.
Before inspection I verified SHA-256 `4F5E7F4A2FF5A3AC893312582395B5E27A8B9C3D771426B35F3B722406B0FDBB` for the 23,718 working bytes of v81, lines 1–378 before any decision append.
I read the applicable rules and Task materials, the candidate and the necessary mathematical inputs.
I treated the review references in those texts as pointers and formed my first findings before consulting prior project verdicts.
I then compared the selected decisions, independent findings and their bindings with the uses below and checked the relevant source passages.
I found no local mathematics erratum or applicable outstanding objection.
This review makes no Claim or Task decision.

### Uniform edge and transfer

For each size from one through \(l\) the palette has at most \((8m+1)^m\) colors.
Ramsey's finite theorem with the intermediate sizes chosen backwards leaves \(ml\) indices homogeneous separately at each size.
The restriction to these indices preserves the singleton witnesses to failure of (8), since only the other variables are set to zero.
Thus \(1\le r_*=\sum_j r_j\le ml\).
Every top-degree coefficient of each restricted factor is nonzero, including the constant of a degree-zero factor.
To reach support size \(r_*\) after multilinearization one must use every full degree with disjoint supports.
Such partitions exist, and the arguments of the resulting products lie in an interval of length at most \(\pi/4\) after lifting each factor's argument within its sector.
Projection along its midpoint rules out cancellation.
Evaluation on subset indicators determines the multilinear coefficients successively, so the constant product on the cube contradicts this coefficient.
The Boolean range theorem of NS94 plays no role in this deduction.

The inverse variable and the separate linear combinations with coefficients \(v_{ij}\) encode exactly a nonzero constant product and failure at every singleton over a field.
The finite type argument of C883 v30 applies to the quotient by these equations.
After clearing denominators the residue field is integral over a polynomial ring with one nonzero polynomial inverted.
This subring must then be a field, yet in positive transcendence degree it has a linear nonunit prime to the inverted polynomial.
Over algebraically closed \(\mathbb C\) this gives a complex point for any proper ideal.
I also checked the classical attribution in The26b, Theorem 34.1(1).
Fixing the finite multiplier supports in the resulting identity for one makes coefficient comparison a rational linear system.
The coefficient and augmented ranks are unchanged over \(\mathbb C\), so a rational solution gives a nonzero integer certificate after clearing denominators.
Both \(s\) and this certificate can be fixed using only \(l,m\).
Thus (8) holds in every field of characteristic zero or of characteristic greater than the absolute value of the certificate.
Expanding the commuting translations gives the asserted difference coefficients, with all orders above \(l\) zero even for repeated increments or coincident vertices.
Changing the base vertex just reverses the corresponding increments.

### Conditional supports and first collisions

In v77 (6)–(7) the endpoints are independent draws from a conditional law and the middle draw is independent with the unconditioned law when there are no initial data.
Averaging over the extra observation and forgetting it bounds each outside difference entropy by \(H(T'-T)\).
Subtracting the conditional parameter entropy gives (9), also for randomized observations.
Writing \(I_j=I(T;W_j)\), the translated conditional draw has entropy \(H(T\mid W_{j-1})\) given \(T,W_{j-1}\).
Hence \(I_j-I_{j-1}=D(T\mid W_{j-1})\) and \(I_j\le2I_{j-1}+2D(T)\), giving exactly (10).

Given a history of positive probability with support \(S\) for the base, the conditional mass at \(t\) after observing \(H_j=h\) is proportional to the product of the preceding masses at \(t,t+h\).
For every possible \(h\) the new support is \(S\cap(S-h)\).
Each of these two preceding bases has every earlier face in the original support given \(W\).
This gives all \(2^j\) vertices there with the same earlier increments.
Only on that original support must \(W\) fix the product.
The edge of (8) preserves all \(m\) entries in one field, and the edge index may differ between fields.

For a fixed initial observation with \(Z_i\ne0\), the event \(J_i=j,V_i=v\) is contained in the event of two copies of \(v\) at step \(j\).
The probability bound \(p_v^2\) is conditional on \(W_{j-1}\), before learning the collision or subsequent increments.
Given the finer data \(W_s,J_i=j\), the earlier law is positive on the refined support.
By v76 (15) the conditional entropy is bounded by the conditional mean of \(-\log p_{V_i}\).
Multiplying by the event indicator and averaging back to \(W_{j-1}\) costs at most
\(\sum_v p_v^2\log(1/p_v)\le\sum_v p_v/e=1/e\), omitting zero masses.
Thus even \(\log s+s/e\) suffices in (11).
No independence after revealing the index is required.

In a finite field the zero case costs at most \(m\log |K_i|\) on its event.
Conditional subadditivity sums the separate field costs, whereas \(I(Y;W_s)\le I_s\) is paid once for the whole tuple.
With \(W=Z\) the proposed \(C\) dominates the coefficients in (1) and (2).
Any observation determining \(Z\) has at least its entropy.
Uniform sampling from the finite set in the example gives the stated difference-set bound.

### From the original order to arbitrary quotients

Nontorsion makes \(a=\alpha^n-1\ne0\) for every \(n\).
Multiplication by \(a\) has the same nonzero determinant on the two full lattices \(A,O\), giving equal quotient sizes without requiring the natural map between them to be injective.
The surjection \(O\to B_0\) induces a surjection from \(O/A\) onto the additive quotient by the image of \(A\).
Subtracting the logarithm of the image size from \(\log|\mathrm N a|\) therefore costs at most the index term, all orders beyond the first and one remaining order at each excluded prime, exactly as bounded in (12).

Each projection of the image to a field is a finite subfield.
Using each distinct maximal kernel just once gives a product by the Chinese remainder theorem, since the intersection is zero.
The coordinate idempotents show that \(B/\pi I\), a quotient of \(R_n/I\), keeps only a subset of the fields.
Projection preserves differences and products, and the projected product entropy is at most \(H(Z)\).
Each projected tuple has at most \(|\pi I|^m\le |I|^m\) lifts, giving (13) with the zero events in the surviving fields.
This also covers the empty product and the zero ring.
A unit maps to a unit, which suffices to remove the last sum.

### Prime ideal and height estimates

With \(H_0=n\mu/d\), the absolute height of \(\alpha^n\) is \(H_0\) even if the power generates a proper subfield.
One keeps \(K\) of degree \(d\) throughout.
The squared absolute embedding determinant of the power basis is \(|\operatorname{disc}K|[O:A]^2\).
Hadamard's inequality on its transpose gives the bound in v81 with \(2(d-1)\mu\), counting both embeddings of a complex pair.
For fixed \(P\) the field and index costs are fixed and \(H_0\to\infty\).
For \(d\to\infty\), a nontorsion unit has \(d\ge2\) and Voutier gives \(H_0>2d^\kappa/\log^3(3d)\).
Consequently \(d^{\kappa/2}(1+\log d+2M_0)=o(H_0)\) and \(\log[O:A]=o(dH_0)\), uniformly for the indicated lower bound on \(n\).

The diverging height excludes every fixed finite set of nonzero algebraic roots eventually.
Thus v54 applies with one unit, scale \(H_0\), squarefree target \(T-1\) and support height \(h([1:\alpha^n])=H_0\).
I checked the underlying specialization of (J) in \(\mathbb Q(T)\).
Each fixed rational expression specializes eventually with the required sum and product laws and height \(O(H_0)\).
The basis \(d\log T\) gives the two determinants \(1,T/(T-1)\) for \(T,T-1\).
The coordinate choice contributes zero.
At a prime dividing \(a\), the other choice gives the excess above the first order with weight \(\log\mathrm N\mathfrak p/d\), since the derivative \(T\) evaluates to a unit.
At infinity the same ratio bounds the positive logarithmic loss as in v54 (8) and the two terms \(T-1,T\) recover the support maximum up to a constant factor.
This verifies the rank-one use of v54 (1) and (3), with no independence or degree-preservation hypothesis on powers.
Multiplication by \(d\) restores the total norm and total excess in (15).

For each rational prime \(p\), \(\sum_{\mathfrak p\mid p}e_{\mathfrak p}f_{\mathfrak p}=d\) also follows by factoring \(pO\) and taking absolute ideal norms.
This checks the use of Sut21e despite the recorded qualification about scalar lifts on p. 11.
The excluded first orders cost at most \(d\sum_{p\le L}\log p\).
The counts at or below and strictly above the cutoff \(\sqrt{H_0}\) are bounded respectively by \(d\sqrt{H_0}\) and \(2\log|\mathrm N a|/\log H_0\).
Both are \(o(dH_0)\).
Thus \(C|\mathcal P|+mE_0=o(n\mu)\) before choosing the quotient, group, law or maps.
All estimates apply along every allowed sequence, including composite periods.
The involution is additive and the tuple with its conjugate has the entropy of its first entry.
For reciprocal \(P\) inversion preserves the order and multiplies \(a\) by the unit \(-\alpha^{-n}\), giving the claimed descent.

### Scope of the external input

I accept Ope26u-U001 (J) at statement and applicability depth for revision `0a7d702ba75db81ba09de7600adeefcd637588c1`.
I compared the declaration, defining interfaces and its use by relative Theorem B with the recorded specialization.
The base and extension coincide, so relative degree is one and relative ramification charge is zero.
The fixed positive rate \(u\) works for every source function of the rate because its value at \(u\) is fixed.
There is one division by the degree in the height, invariant under extension by embedding multiplicities and the relative degree sum.
At a finite place over \(p\), the weight \(ef/d\) converts \(\log p/e\) into \(\log\mathrm N\mathfrak p/d\) and \(\log|z|_v\) into \(-v_{\mathfrak p}(z)\log\mathrm N\mathfrak p/d\).
At infinity the weights sum to one and the step vanishes.
The eventual bound permits every place selection after fixing the finite list and tolerance.
A violating subsequence for the nonnegative maxima would contradict this bound along a nonprincipal ultrafilter there, as in v54 (6).

The external judge and Comparator reports concern the SharpHigherABC solution invoking the direct Jacobian theorem.
The Comparator specifies only `sharp_higher_abc`.
The challenge placeholder and the separate solution export are distinguished in the log.
I infer no separate challenge comparison for (J) and performed no transitive Lean audit or local replay.
The finite inequalities (1), (2) and (13) do not depend on (J).
For the other established source results I checked statements and applicability or reused the indicated inspections, without a new audit of the original proofs.

### Prime periods and logical scope

For a fixed reciprocal input the trace identities and the two congruences at any maximizing root give \(P(z)=\Phi_p(z)=0\), hence \(z^p=1\).
The resulting map onto \(B_p\) needs no estimate for the size of the maximal modulus.
Each surviving field has characteristic dividing \(M_p\), so \(q=\operatorname{rad}M_p\) annihilates the image.
The monic quadratic gives two free residue coordinates and therefore \(|qB_p|=(M_p/q)^2\).
This gives (14) and then (5) uniformly in the choice of root since \(E_0=o_P(p)\).

Undoing the affine bijection preserves the degree bound and entropy.
The ratio in v76 (20) has norm one wherever its denominator is a unit.
Translation, multiplication by a unit and a sign change of the second coordinate are allowed affine changes, and deleting zero preserves containment.
No degree bound for that rational parametrization follows.
For \(T\) uniform on \(D\), \(H(T\mid F(T))\le\log b\) gives \(H(F(T))\ge\log|D|-\log b\ge\log|F(D)|-\log b\).
Using \(H(T'-T)\le\log|D-D|\) in (4) now gives (6).
Counting the distinct low-action points in a single family gives (7) even with extra image points.
A cover by \(\exp(o(p))\) images loses at most the logarithm of their number by taking a largest intersection.
For the induced Gibbs law on distinct points, each weight is at most one and the assumed total is at least \(e^{\gamma p}\).
Thus each normalized mass is at most \(e^{-\gamma p}\) and the entropy is at least \(\gamma p\).
The resulting bound on \(D(T)\) uses that same law under a bounded-degree parametrization.

The last companion column contains all nonleading coefficients up to sign, giving rank \(g\) on the reciprocal perturbations of degree \(2g\), including the middle coefficient.
This checks the original arithmetic observation without assuming a single quotient identifies the input.
All prime-period errors here are for fixed \(P\) and fixed degree bound before any passage to a sequence of records.
For fixed \(P,k,\gamma\), the exact negation of success in v76 (24) at arbitrarily large primes is failure at all sufficiently large primes for every allowed root, family and \(u\ge0\), with strict inequality below the test threshold.
The obstruction in (7) alone does not establish that negation.
Even that negation would exclude only the specified mechanism.

### Earlier coverage

The mathematical prefixes of C933 v45, v51, v54, v76, v77 and C910 v16 match the candidate digests in R1978, R1990, R1993, R2020, R2023 and R1668 respectively.
The rolling Ope26u unit matches the digest recorded in R1990.
I used prior evidence only for the unchanged passages bound below.
In particular the prior specialization argument concerns finite type algebras, the earlier information inequality concerns conditional laws, and the earlier prime-period argument concerns a quotient at fixed input.
I checked the new cube, sampling, entropy and quotient arguments directly.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C933 v81 statement](../../claims/Yin_C_G0933_v81.md#statement) | All standing hypotheses, (1)–(2), randomized observations, nonzero and zero coordinates and the uniform example. |
| [Finding](#finding) | [Opening and provenance](../../claims/Yin_C_G0933_v81.md#origin) | Scope of the common edge, the support constraint and the roles of the earlier claims. |
| [Finding](#finding) | [Periodic quotients](../../claims/Yin_C_G0933_v81.md#periods) | Every unital quotient, both limits, (3)–(4), affine changes and reciprocal involution. |
| [Finding](#finding) | [Prime application](../../claims/Yin_C_G0933_v81.md#application) | Equations (5)–(7), every maximizing root, covers, extra points and the induced Gibbs law. |
| [Finding](#finding) | [Cube](../../claims/Yin_C_G0933_v81.md#cube) | Uniform Ramsey restriction, all degree patterns, top coefficient and uniqueness in (8). |
| [Finding](#finding) | [Transfer](../../claims/Yin_C_G0933_v81.md#transfer) | Failure equations, rational descent, uniform characteristic bound and translation expansion. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0933_v81.md#sampling) | Every conditional law, costs (9)–(10) and the two preceding faces at each refinement. |
| [Finding](#finding) | [First collision](../../claims/Yin_C_G0933_v81.md#collisions) | Index choice per field, conditional event bound, comparison law, (11) and aggregation in (1)–(2). |
| [Finding](#finding) | [Reduction](../../claims/Yin_C_G0933_v81.md#reduction) | Indices, image, arbitrary further quotient, lifts, zero events and radical divisibility in (12)–(14). |
| [Finding](#finding) | [Exceptional part](../../claims/Yin_C_G0933_v81.md#cost) | Both regimes of (15), height and field costs, valuations, prime counts and deductions through (7). |
| [Finding](#finding) | [Limits of verification](../../claims/Yin_C_G0933_v81.md#scope) | Actual dependency uses, arithmetic observation and scope of the obstruction. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active question for comparison with the finding. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive reduction and unrestricted alternatives. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | All integer polynomials and the two completion criteria, for scope only. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 16 December 2026 parameter laws, same-set test, order of limits and retained arithmetic requirement. |
| [Finding](#finding) | [Original observations](../../claims/Yin_C_G0910_v16.md#observations) | Rank on the reciprocal perturbation space only. |
| [Finding](#finding) | [Observation decision](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Selected scope of the rank convention. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Independent evidence for the original rank convention. |
| [Finding](#finding) | [Finite type argument](../../claims/Yin_C_G0883_v30.md#fiber) | Maximal ideal and residue field argument over the complex numbers only. |
| [Finding](#finding) | [Specialization decision](../../claims/Yin_C_G0883_v30.md#decision-persistent-arm-specialization-adopted) | Selection of that argument. |
| [Finding](#finding) | [R562 v1854](Yin_R_G0562_v1854.md#finding) | Independent binding for the weak Nullstellensatz in the specialization. |
| [Finding](#finding) | [v77 conventions](../../claims/Yin_C_G0933_v77.md#statement) | Independent difference cost and degree on the whole group only. |
| [Finding](#finding) | [Conditional cost](../../claims/Yin_C_G0933_v77.md#conditioning) | Equations (6)–(7) with no initial data and arbitrary further observation. |
| [Finding](#finding) | [v77 selection](../../claims/Yin_C_G0933_v77.md#decision-polynomial-parameter-information) | Selected finite conditioning argument only. |
| [Finding](#finding) | [R2023](Yin_R_G2023_v1.md#finding) | Independent coverage of conditional mixtures and (6)–(7). |
| [Finding](#finding) | [v76 statement](../../claims/Yin_C_G0933_v76.md#statement) | Prime modulus, trace root, coordinates, character injection and nonnegative action in (1)–(3). |
| [Finding](#finding) | [Trace quotient](../../claims/Yin_C_G0933_v76.md#modulus) | Reciprocal factorization and surjection in the proof of (13), independently of the asymptotic rate. |
| [Finding](#finding) | [Entropy comparison](../../claims/Yin_C_G0933_v76.md#masked) | Equation (15) on the refined positive support, chain rule and conditioning. |
| [Finding](#finding) | [Norm family](../../claims/Yin_C_G0933_v76.md#family) | Denominator, norm one and affine image in (20). |
| [Finding](#finding) | [Counting test](../../claims/Yin_C_G0933_v76.md#test) | Distinct points, threshold (24), fixed parameters and exact negation. |
| [Finding](#finding) | [v76 selection](../../claims/Yin_C_G0933_v76.md#decision-two-coordinates-and-entropy-growth) | Adopted residue and entropy interfaces. |
| [Finding](#finding) | [R2020](Yin_R_G2020_v1.md#finding) | Independent evidence for the quotient, (15), (20), (24) and their source conventions. |
| [Finding](#finding) | [Common modulus](../../claims/Yin_C_G0899_v5.md#statement) | Existence of a greatest achievable gcd for the reciprocal pair. |
| [Finding](#finding) | [Local roots](../../claims/Yin_C_G0899_v5.md#local) | Resultant divisibility and simultaneous maximal residue classes only. |
| [Finding](#finding) | [Modulus decision](../../claims/Yin_C_G0899_v5.md#decision-common-root-modulus-reviewed) | Selection of the fixed-base construction. |
| [Finding](#finding) | [R1114 v80](Yin_R_G1114_v80.md#common-root-modulus-review) | Independent check of the maximum and representative. |
| [Finding](#finding) | [v54 unit estimate](../../claims/Yin_C_G0933_v54.md#statement) | Equations (1) and (3) for one unit in the original field with target \(T-1\). |
| [Finding](#finding) | [Evaluation and places](../../claims/Yin_C_G0933_v54.md#proof) | Rational expressions, basis, local maxima and ordinary little-oh in (6). |
| [Finding](#finding) | [Derivative](../../claims/Yin_C_G0933_v54.md#single) | The unit derivative and the two local bounds (7)–(8). |
| [Finding](#finding) | [Coprime case](../../claims/Yin_C_G0933_v54.md#gcd) | Rank one only, with the derivative a Laurent unit. |
| [Finding](#finding) | [Norm and excess](../../claims/Yin_C_G0933_v54.md#multiplicities) | The two support terms, archimedean loss, product formula and excess above the first order. |
| [Finding](#finding) | [Power basis](../../claims/Yin_C_G0933_v54.md#field) | One generator in (15), integral index, discriminant and height scale. |
| [Finding](#finding) | [v54 selection](../../claims/Yin_C_G0933_v54.md#decision-fixed-laurent-targets-at-units) | Adopted unit estimate and direct Jacobian input. |
| [Finding](#finding) | [R1993](Yin_R_G1993_v1.md#finding) | Independent coverage of (1), (3), (6)–(8), rank one, the field estimate and source limits. |
| [Finding](#finding) | [Ideal weights](../../claims/Yin_C_G0933_v45.md#weights) | Separate prime ideals and a single division by the field degree. |
| [Finding](#finding) | [Earlier field calculation](../../claims/Yin_C_G0933_v45.md#field) | Power-basis determinant with its lattice index. |
| [Finding](#finding) | [v45 selection](../../claims/Yin_C_G0933_v45.md#decision-cost-of-a-progression) | Provenance of these two conventions. |
| [Finding](#finding) | [R1978](Yin_R_G1978_v1.md#finding) | Independent check of ideal weights and the indexed determinant. |
| [Finding](#finding) | [Cofinite extension](../../claims/Yin_C_G0933_v51.md#proof) | Tao07, Proof 1, maximal proper filter containing the cofinite filter. |
| [Finding](#finding) | [v51 selection](../../claims/Yin_C_G0933_v51.md#decision-differentials-of-complementary-spaces) | Selected filter construction and source of (J). |
| [Finding](#finding) | [R1990](Yin_R_G1990_v1.md#finding) | Independent filter and Jacobian checks and identification of the rolling unit. |
| [Finding](#finding) | [Shannon entropy](../literature/Li26/Yin_U001.md#li26-positive-order-comparison) | Finite law and natural logarithms only. |
| [Finding](#finding) | [Schauz edition](../literature/Sch21b/readme.md#edition) | Identification of the difference convention in arXiv v2. |
| [Finding](#finding) | [Sch21b](../../literature/pdf/Sch21b--arxiv-v2.pdf#page=2) | Definition 2.1 and (1) with the full group as generators. |
| [Finding](#finding) | [Ramsey edition](../literature/Ram30/readme.md#edition) | Maryland scan and printed page correspondence. |
| [Finding](#finding) | [Ram30](../../literature/pdf/Ram30--umd.pdf#page=4) | Theorem B, printed p. 267, arbitrary fixed subset size and finite number of classes. |
| [Finding](#finding) | [Nisan and Szegedy edition](../literature/NS94/readme.md#edition) | Vilnius scan and journal pages. |
| [Finding](#finding) | [NS94](../../literature/pdf/NS94--vu.pdf#page=4) | Theorem 2.1, p. 304, real degree of Boolean functions for comparison only. |
| [Finding](#finding) | [Tao edition](../literature/Tao10d/readme.md#edition) | Numbering of arXiv v5. |
| [Finding](#finding) | [Tao10d](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=5) | Theorem 1.10 (16), entropy triangle inequality. |
| [Finding](#finding) | [Tao10d variables](../../literature/pdf/Tao10d--arxiv-v5.pdf#page=8) | Independent form with the middle entropy subtracted. |
| [Finding](#finding) | [Chain rule edition](../literature/MT10/readme.md#edition) | Madiman and Tetali, arXiv:0901.0044v2. |
| [Finding](#finding) | [MT10](../../literature/pdf/MT10--arxiv-v2.pdf#page=4) | Lemma IV and entropy interpretation on pp. 4–5 for finite laws. |
| [Finding](#finding) | [Mahler normalization](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Monic minimum, embedding multiplicities and absolute height. |
| [Finding](#finding) | [Valuations](../literature/BGH21/Yin_U001.md#normalization) | Integer orders and absolute prime norms only. |
| [Finding](#finding) | [Voutier edition](../literature/Vou96/readme.md#edition) | Manuscript version and Corollary 2 locator. |
| [Finding](#finding) | [Voutier bound](../literature/Vou96/Yin_U001.md#height) | Strict total logarithmic measure bound at degree at least two. |
| [Finding](#finding) | [Vou96](../../literature/pdf/Vou96--arxiv-v1.pdf#page=4) | Corollary 2, numerator two and cube of the logarithm of three times the degree. |
| [Finding](#finding) | [Mahler edition](../literature/Mah64/readme.md) | Reprint and original paper correspondence. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1, original p. 257, column estimate applied to the transpose. |
| [Finding](#finding) | [Sut21d edition](../literature/Sut21d/readme.md#edition) | MIT Lecture 3, 2021. |
| [Finding](#finding) | [Sut21d](../../literature/pdf/Sut21d.pdf#page=4) | Corollary 3.13 for the nonzero principal ideal. |
| [Finding](#finding) | [Sut21e edition](../literature/Sut21e/readme.md#edition) | MIT Lecture 5, 2021, Dedekind property and degree sum. |
| [Finding](#finding) | [Sut21e qualification](../literature/Sut21e/readme.md#quotient) | Scalar action in the proof on p. 11 excluded from reliance. |
| [Finding](#finding) | [Ring of integers](../../literature/pdf/Sut21e.pdf#page=7) | Corollary 5.27 for the maximal order. |
| [Finding](#finding) | [Prime degrees](../../literature/pdf/Sut21e.pdf#page=10) | Theorem 5.35, pp. 10–11, including ramified primes. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | MIT Lecture 6, 2021, identification only. |
| [Finding](#finding) | [Ideal norms](../../literature/pdf/Sut21c.pdf#page=4) | Propositions 6.6–6.7 and Theorem 6.10, pp. 4–5, principal ideals, multiplication and residue degrees. |
| [Finding](#finding) | [Lattice index](../../literature/pdf/Sut21c.pdf#page=7) | Proposition 6.12, pp. 7–8, determinant and index on integral lattices. |
| [Finding](#finding) | [Hun74](../../literature/pdf/Hun74.pdf#page=157) | III.2.25, printed p. 131, pairwise comaximal ideals in both unital rings. |
| [Finding](#finding) | [Polynomial ideals](../literature/Hun74/Yin_U007.md#hun74-principal-ideals) | III.3.9 and III.3.11 for coprime univariate polynomials. |
| [Finding](#finding) | [Finite type attribution](../../literature/pdf/The26b--algebra-20261002.pdf#page=68) | The26b, ed88ff78, Theorem 34.1(1), finite residue extension, for attribution of the local proof. |
| [Finding](#finding) | [Localization](../../literature/pdf/The26b--algebra-20261002.pdf#page=331) | Lemma 131.8(2) for the rational function field. |
| [Finding](#finding) | [Differential basis](../../literature/pdf/The26b--algebra-20261002.pdf#page=333) | Lemma 131.14 with one polynomial variable. |
| [Finding](#finding) | [Extension degrees](../literature/The26b/Yin_U001.md#the26b-u001) | Tag 09E8, sum of relative ramification times residue degrees. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 and revision of the relative theorem and its direct input. |
| [Finding](#finding) | [Source unit](../literature/Ope26u/Yin_U001.md#ope26u-u001) | Identity at the digest in R1990, restricted to the following uses. |
| [Finding](#finding) | [Relative Jacobian](../literature/Ope26u/Yin_U001.md#jacobian) | Statement (J), evaluations, fixed list, nonzero determinants and order of place selection. |
| [Finding](#finding) | [Jacobian conventions](../literature/Ope26u/Yin_U001.md#jacobian-conventions) | Equal fields, rate function, differential, absolute values, step and weight. |
| [Finding](#finding) | [Jacobian evidence](../literature/Ope26u/Yin_U001.md#jacobian-evidence) | Declaration and direct use, without a separate challenge comparison for (J). |
| [Finding](#finding) | [Field charge](../literature/Ope26u/Yin_U001.md#equal-field) | Identity extension, zero charge and normalized discriminant only. |
| [Finding](#finding) | [Height](../literature/Ope26u/Yin_U001.md#normalization) | Generated field, embedding multiplicities and projective normalization. |
| [Finding](#finding) | [Reported checks](../literature/Ope26u/Yin_U001.md#evidence) | Evidence for the solution of relative Theorem B and limits of that evidence. |
| [Finding](#finding) | [Height edition](../literature/The26c/readme.md#edition) | Pinned Mathlib conventions as inspected in the source unit. |
| [Finding](#finding) | [Theorem entry](../../literature/pdf/Ope26u/RelativeJacobian.lean) | Lines 3–12, proposition and proof term only. |
| [Finding](#finding) | [Quantifiers](../../literature/pdf/Ope26u/Transfer-JacobianInequalities.lean) | Lines 42–65, negligible cost and relative assertion. |
| [Finding](#finding) | [Evaluation and step](../../literature/pdf/Ope26u/ArithmeticJacobian-HeightCriterion.lean) | Lines 41–55, four eventual laws and one penalty per selected tuple. |
| [Finding](#finding) | [Field terms](../../literature/pdf/Ope26u/FieldTerms.lean) | Lines 13–22, base cost and relative charge. |
| [Finding](#finding) | [Discriminant](../../literature/pdf/Ope26u/Statements.lean) | Lines 188–189, single degree divisor. |
| [Finding](#finding) | [Absolute height](../../literature/pdf/Ope26u/Arith-AlgHeight-Defs.lean) | Lines 31–47, adjoining one and normalization in the generated subfield. |
| [Finding](#finding) | [Places](../../literature/pdf/Ope26u/Arith-Place-Defs.lean) | Lines 40–58, 77–83, 95–126 and 170–186, local degrees, absolute values and weights. |
| [Finding](#finding) | [Logarithmic differential](../../literature/pdf/Ope26u/LogDifferential-Basic.lean) | Lines 24–40, inverse scaling of the universal differential. |
| [Finding](#finding) | [Theorem B](../../literature/pdf/Ope26u/SharpHigherAbc-theorem.lean) | Lines 3–25, invocation of the Jacobian theorem. |
| [Finding](#finding) | [Sut26 edition](../literature/Sut26/readme.md#edition) | Identification of the retained external verification evidence. |
| [Finding](#finding) | [Comparator](../../literature/pdf/Sut26/SharpHigherABC.comparator.json) | Sole theorem name, permitted axioms and external kernels. |
| [Finding](#finding) | [Judge log](../../literature/pdf/Sut26/SharpHigherABC.judge.log) | Lines 1–16 and 39–41, reported kernel acceptances and exit status. |
| [Finding](#finding) | [Comparator log](../../literature/pdf/Sut26/SharpHigherABC.comparator-v4.34.0.log) | Lines 25–45 and 68–69, challenge warning, solution export and successful exit. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Registration of the cited editions checked by key. |
