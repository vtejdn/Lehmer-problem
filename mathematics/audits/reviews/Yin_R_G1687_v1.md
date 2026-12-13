---
author: Yin
---

# Degree of sparse rational functions of Frobenius matching products

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-13T07:47 UTC I completed an independent mathematical review for Yin of the whole [C929 v1 candidate](../../claims/Yin_C_G0929_v1.md#statement), SHA-256 `045EC8E8AD62F261D526E3ED8088841E8B8175B53B0CADFAD09843C0E986B450`.
I took no part in the proof development, received the fixed input and the review questions without proposer discussion, and formed my findings from the argument and its mathematical inputs before consulting the earlier project reviews of those inputs.

**The proof supports adoption of the full degree theorem (1)–(3) at this revision.**
I found no missing mathematical premise or quantitative gap.
Fix a finite nonempty prime set and take reciprocal strict records with \(d=2g\to\infty\) and \(\mu\to0^+\).
The places, one lift per prime, nonempty list of distinct pairs and formally nonconstant \(F/H\) may vary jointly.
Whenever \(r\log(2r)\delta^{1/3}\to0\) and \(s=o(\sqrt d)\), eventually \(F(Z)H(Z)\ne0\) and \(\log[\mathbb Q(R(Z)):\mathbb Q]\sim g\log g\).
The conclusion includes unrestricted integral Laurent exponents and rational coefficients chosen separately at each input.
This finding makes no adoption decision, covers no other candidate version and supplies no completion of the unrestricted Lehmer problem.

### From the original roots to a common permutation action

The height of each conjugate is \(\mu/d>0\), with total measure \(\mu\) and natural logarithms.
The heights in each difference in (1) differ by \((p-1)n\mu/d>0\), so all products are nonzero even before imposing strict minimality.
Each inverse pair contributes \(2-a/b-b/a\) for \(a=x_i^{pn}\), \(b=x_{\pi_p(i)}^{\epsilon_{p,i}n}\), giving (4) with no scalar or sign loss.
A fixed pair contributes the nonzero exponent \((p-\epsilon_{p,i})n\).

If the torsion-quotient classes have common size \(f\), each class product is a root of unity times the \(f\)-th power of a member.
Different classes give different products since a torsion quotient of products would already give a torsion quotient of members.
The product is a unit of degree \(d/f\) and height \(f\mu/d\).
Strict first attainment forces \(f=1\), so no positive power identifies distinct conjugates.
This verifies the descent used from C904 v82.
The [norm argument](../../claims/Yin_C_G0345_v421.md#norm) is expressly covered by the [v422 decision](../../claims/Yin_C_G0345_v422.md#decision-all-exponents-count-reviewed) and [its review](Yin_R_G0562_v541.md#finding), as well as the [review of the strict-record application](Yin_R_G0562_v1725.md#finding).
No assertion about Smith mass is needed.

Thus compression is trivial and the multiplicative labels are precisely the \(g\) inverse pairs.
The common bound \(M=1\) holds eventually.
I checked the passage from the [two-root bound](../../claims/Yin_C_G0345_v264.md#block) to \(b\gg d/\log^{212}(3d)\).
The joint degree is at most \(2db\) and the [Amoroso–David exponent](../literature/AD99/Yin_U001.md#ad99-u001) is \(2(3(3!)^2-2)=212\).
The [primitive alternatives](../../claims/Yin_C_G0345_v268.md#statement) and [classical exclusion](../../claims/Yin_C_G0345_v269.md#statement) apply to the same compressed degree and minimal blocks.
I checked these interfaces against their arguments and the prior [order](Yin_R_G0562_v264.md#finding), [primitive](Yin_R_G0562_v268.md#finding) and [subspace](Yin_R_G0562_v269.md#finding) reviews.
In particular the latter covers both linear configurations and the characteristic-two refinement actions as well as individual subspaces.

In C345 v270 the block kernel projects with index at most \(u!\), smaller than \(b!/2\), so its derived group surjects onto each alternating factor.
A diagonal linkage would identify point stabilizers across linked blocks up to relabeling for \(b\ge9\), giving a nontrivial block of size at most \(u\), below the block bound.
This yields independent permutations on the labels.
The rank argument also controls relations across blocks.
The projective frame argument for the configuration or its dual leaves at most a line of internal relations.
A perfect lift on one block fixes the other roots, so the block contribution of a global relation is invariant.
Averaging lifts invariants through the quotient, and any internal relation line is fixed pointwise.
The coefficients on that block consequently have constant absolute value.
One omission per block suffices, including modulo torsion. [Partition and rank review](Yin_R_G0562_v270.md#finding)

The lift in (5) acts on the roots themselves.
For any supported three-cycle, a lift \(h\) has \(h^6=1\), and \(h^4\) projects to the same cycle, fixes every outside root and has sign product \(+1\) on the triple.
When even flips are available, applying the flips at the negatively signed sources before \(h^4\) makes the composite pure in **any one preassigned orientation**.
Otherwise kernel signs are constant per block.
In C345 v274 the supported lifts \(g_i\) of \((1\,2\,i)\) have \((g_i g_j)^2=1\) for \(i\ne j\), since a kernel element supported on four labels is trivial.
This forces common transport from \(1\) to \(2\), giving one orientation for all generators in that block.
Different blocks act on disjoint roots, and faithfulness identifies their pure product with \(A\). [Lift review](Yin_R_G0562_v274.md#finding) · [Record specialization](Yin_R_G0562_v1144.md#finding)
No simultaneous choice making the Frobenius lifts pure is required.
Reindexing by \(\lambda\) transports the sign from \(\lambda^{-1}i\) and conjugates the label permutation, exactly as asserted.

### Cycles and the local logarithmic test

For the localization of \(\mathbb Z\) at \(p\) and the finite Galois field \(L\), the residue extension is finite separable.
The decomposition group therefore surjects onto its automorphism group by Tags 09EC–09ED, even at ramified primes.
A pair cycle of length \(j\) is fixed rootwise after \(2j\) steps, so both nonzero residues lie in \(\mathbb F_{p^{2j}}\).
C147 v132 (1) applies at power one since every \(p\)-power preserves degree.
It counts original embeddings with multiplicity, so the factor two from pairs cancels in the fraction.
The [underlying mass bound](../../claims/Yin_C_G0911_v14.md#mass) uses \(1+\Delta/\log p\le1+\log d/\log p\).
For \(1\le K_l\le d\), rounding \(2\sqrt{(1+\Delta/\log p)d/K_l}\) to within a factor \(\sqrt p\) by a \(p\)-power suffices for the stated factor \(2\) in (6).
Larger sets give a trivial bound. [Mass review](Yin_R_G1223_v1.md#finding) · [Pullback review](Yin_R_G1385_v1.md#finding)
Long cycles cost at most \(g/(l+1)\).
The specified floor gives \(p^{2l}\le\sqrt d\) and \(K_l\le p^{2l}/(1-p^{-2})\).
The square-root error is \(O_S(d^{-1/4}\sqrt{\log d})\), hence \(c_*/g=O_S(\mu+1/\log d)\) uniformly over all choices.

For nonzero \(w\) on at most four labels, the omission criterion excludes torsion and the pointwise stabilizer of the other occupied positions moves one supported label to at least \(b-3\) positions.
A collision would make a nonzero power of a quotient of distinct conjugates one.
Thus (8) uses the degree of \(y_w\) itself, with equal conjugate multiplicities in \(L\).
In [C345 v114 (6)](../../claims/Yin_C_G0345_v114.md#discriminant), the reflected discriminant estimate gives the square-root term and replacing reflected radii by one costs at most \(2h(y_w)\).
Monotonicity of \(\log(3n)/n\), \(h(y_w)\le\|w\|_1\mu/d\), and the trivial phase bound above height one give (8). [First harmonic review](Yin_R_G0562_v114.md#sparse-rational-descent)

Condition (2) forces \(\delta\to0\), and \(1\le K=\delta^{-1/3}\le d^{1/3}\) eventually.
For the absolutely convergent expansion of \(2L_{v,\rho}\), every nonzero frequency after testing has at most four positions and norm at most \(2N(k+1)\).
Integral comparison with the damped inverse square root and summation of the logarithmic series give errors \(O(\sqrt{K\delta})=O(K^{-1})\) and \(O(d^{-1/2}\log^{215/2}(3d))=o(d^{-1/3})\).
The chosen signs allow only \(kv=w\) as resonance and \((1-\rho^k)/k\le1/K\).
The coefficient is \(-1/k\) after removing the damping, since the two logarithms of the binomial pair cancel the factor \(1/2\) in the real Fourier expansion.

For \(D=L_v-L_{v,\rho}\), the displayed modulus inequalities bound the ratio after radial normalization by \(\rho^{-1/2}+|\log|y_v||/(1-\rho)\).
Thus \(\mathbb E D_+\ll K^{-1}+K\delta\), using \(\mathbb E|\log|y_v||=2h(y_v)\le4\delta\) and \(1-\rho\gg1/K\).
The nonzero integral norm of \(1-y_v\) gives \(\mathbb E L_v\ge0\), and the untested damped mean is \(O(K^{-1})\).
Hence \(2\mathbb E D_+-\mathbb E D=O(K^{-1})\) controls the full absolute error, even at phases equal to one.
The radial correction to \(2L_v\) costs at most \(4\delta\), proving (9).

In (10) the tested \(w\) need not occur in the relation.
All positive integral divisors of its coordinate gcd preserve admissibility upon division, including on an axis.
The logarithm of the absolute value of the relation vanishes at every embedding, bounding each \(b_{w/m}\) by \(O(tA_0/K)\).
On expanding the truncated inverse, the coefficient of \(a_{w/k}\) is \(k^{-1}\sum_{m\mid k,\ m\le J}\mu_{\rm M}(m)\).
It is one for \(k=1\) and zero for \(1<k\le J\).
At most \(t\) larger indices contribute since \(w\ne0\), each with coefficient at most \(2/\sqrt k\) in modulus.
Thus \(J=64t^2\) costs at most \(A_0/4\), while the inverse sum is \(O(tA_0\log(2t)/K)\).
This checks (7) for arbitrary weights.
Only the divisor transform and cutoff are shared with [the earlier inversion](Yin_R_G1517_v1.md#finding).
The new tail estimate needs no bound on the gcd or a Fourier norm on a circle.

### Separation, stabilizer and asymptotics

For a relation of length \(m\le2s^2\), the union graph has degree at most \(D=4|S|\) and radius-two balls of size at most \(1+D+D(D-1)=D_0\).
At most \(2c_*\) discrepancies are lost to fixed labels of the two permutations.
Before each triple fewer than \(6s^2\) labels have been retained, leaving more than \(2uD_0\) eligible labels after deleting their balls.
Greedy deletion therefore permits \(2u+1\) separated choices, three in a common block, even for \(u=1\).
All selected closed radius-one neighborhoods are disjoint.

For each variable in either list, at most three incoming and three outgoing edges meet the triple.
Counting both lists, the old and new factors and all \(r\) pairs gives at most \(24r\) factors before collection.
The bound \((p+1)n\le2N\) covers both signs and loops.
An eligible original edge \(i\to k\) has \(k\) outside the triple.
The larger absolute entry identifies the source, the smaller gives \(n\), their ratio gives \(p\), and the relative sign determines \(\epsilon\).
Thus distinct pairs with \(pn=p'n'\), reversals, opposite edge signs, loops and coincident loop powers cannot duplicate this vector up to sign.
The other list at the same pair has a different target.
A transformed copy in either list would require \(\tau^{-1}i\to k\) originally, contradicting separation through \(k\).
The surviving exponent is exactly the negative of the selected exponent difference.
Any residual dependence, including along proportional rays, is excluded by (7) because \(24r\log(48r)\delta^{1/3}=o(1)\).

Accordingly \(q_{j0}\ne q_{jj}\).
Every changed quotient uses only the triple and its original neighbors, including after permuting the triple itself.
Every other chosen cycle fixes each of these roots.
The maps \(z\mapsto\tau_j z-q_{jj}z\) are rational linear and multiply each surviving term by \(q_{jk}-q_{jj}\) without changing earlier factors.
The zero relation would leave a nonzero multiple of \(V_0\), also for \(m=1\).
This gives simultaneous separation for every allowed support and every \(\lambda\) satisfying (12).

A commuting permutation is determined by one image per cycle, and at most \(\binom gj j!\le g^j\) permutations can differ at exactly \(j\) positions.
Summing from zero gives at most \(2g^{J_0}\) for \(g\ge2\).
Using the centralizer bound in the full symmetric group for each nonempty fiber in \(A\), then taking the union over at most \(|S|\) primes, proves (13).
Here \(J_0+c_*=3c_*+D_0(6s^2+2u)=o(g)\).
Since \(\log|A|=g\log g-g\log u+O(g)\) and \(\log u=O(\log\log(3d))\), at least one separating \(\lambda\) exists eventually.
Applying separation first to each single list gives nonvanishing of \(F(Z)\) and \(H(Z)\).

The cross difference in two independent lists has at most \(2|\operatorname{supp}F||\operatorname{supp}H|\le2s^2\) terms.
Identical vanishing would force proportionality by fixing any nonzero coefficient of \(H\).
The rational coefficients remain fixed under every automorphism regardless of how they were chosen.
Every stabilizing \(\lambda\) kills the cross difference at \((Z,\lambda Z)\), so separation places the stabilizer in the exceptional set in (13).
The \(A\)-orbit is a lower bound for the full orbit, whose size equals the field degree by normality and separability.
Faithfulness on inverse pairs **with signs** gives the upper bound \(2^g g!\).
The logarithms of the two bounds in (14) are \(g\log g+o(g\log g)\).

For bounded \(r\) and \(n\le Cd\), \(\delta\le d^{-1}+C(\max S)\mu\).
For all \(n\le C/\mu\), \(\delta\le(1+C\max S)/d\) and Voutier gives \(r\le |S|C\log^3(3d)/2\).
Hence the first expression in (2) is then \(O_{C,S}(d^{-1/3}\log^3(3d)\log\log(3d))\).
Both examples retain the condition on \(s\).
A single nonzero power in its monomial presentation has \(s=2\) and still requires the stated bound on \(\delta\).

### Source completeness and limits

I found adequate identification and support for the direct inputs.
I checked the retained Stacks tags, Smy08 (3)–(5) and (15), the [original Smyth theorem](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions), Voutier Corollary 2 and the degree condition in Theorem A against the cited source records.
I accept the established inputs at statement and application scope.
The earlier block results use the height products of Amoroso–David and [Delsinne](../literature/Del09/Yin_U001.md#del09-u001), with absolute and relative joint degrees respectively, and the [almost simple group theorem](../literature/LS99/Yin_U001.md#almost-simple) at the reviewed primitive-action scope.
I used the existing source inspections and reviewed antecedents at those interfaces.
I did not audit the original external proofs, the entire ancestry of the classification results or any proof-assistant formalization.

Bounded-degree coefficient finiteness forces infinitely many strict drops if the infimum is zero.
An irreducible factor realizes each small drop, and below \(\log 2\) its leading and nonzero constant coefficients have absolute value one.
Smyth forces reciprocity eventually. [Record review](Yin_R_G0562_v1139.md#finding)
In the [rational-base comparison](../../strategies/Yin_S_G0012.md#mechanism-and-obstacle), a coordinate defined over the point field \(K(x)\) satisfies
\[
 [\mathbb Q(R(Z)):\mathbb Q]\le [K:\mathbb Q]\,[K(x):K].
\]
This excludes any fixed relative cap over a fixed number field, including \(\mathbb Q\).
It gives no such exclusion for base fields of unbounded degree or arbitrary scalings of homogeneous representatives.
The preprint supplies only the condition being compared.

For the denominator control the primitive measure is \(j\log q+m(P_j)\), so the monic archimedean contribution alone misses \(j\log q/d\) in the height.
Cyclotomic padding preserves measure at an increased degree and destroys strictness.
For a torsion root of order prime to \(p\), the quotient of its Frobenius image and its \(p\)-th power reduces to one.
If its order were \(a>1\), the vanishing geometric sum would reduce to \(a\ne0\) in the residue field, a contradiction.
Such a root kills the matching product.
The result does not treat arbitrary lifts repeated independently at the same prime, growing prime sets, unrestricted sums, full symmetrization or constant functions of the matching variables.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0929_v1.md#statement) | Whole candidate, problem, definition and theorem through the two ranges. |
| [Finding](#finding) | [Matching products](../../claims/Yin_C_G0929_v1.md#matching-products) | Fields, lift choices, distinct pairs, nonvanishing, Laurent variables and support. |
| [Finding](#finding) | [Degree theorem](../../claims/Yin_C_G0929_v1.md#degree-theorem) | All quantifiers, both limits in (2), (3), powers, coefficient choices and examples. |
| [Finding](#finding) | [Block and cycle argument](../../claims/Yin_C_G0929_v1.md#blocks) | Complete (4)–(6), signed action, common orientation, arbitrary ramification and uniformity. |
| [Finding](#finding) | [Local estimate](../../claims/Yin_C_G0929_v1.md#local) | Test vectors, nonzero frequencies, degree and height, (7)–(10) including both subsections. |
| [Finding](#finding) | [Smoothing](../../claims/Yin_C_G0929_v1.md#smoothing) | Resonances, sums, norm inequality and undamped absolute error. |
| [Finding](#finding) | [Inversion](../../claims/Yin_C_G0929_v1.md#inversion) | All divisor tests, cutoff, tail and weight uniformity. |
| [Finding](#finding) | [Separation](../../claims/Yin_C_G0929_v1.md#separation) | Complete two-list assertion under (11)–(12), including all three subsections. |
| [Finding](#finding) | [Triples](../../claims/Yin_C_G0929_v1.md#triples) | Graph and greedy constants, same-block choice and disjoint neighborhoods. |
| [Finding](#finding) | [Edge](../../claims/Yin_C_G0929_v1.md#edge) | Directed support, sign, prime and exponent collisions, retained exponent and factor count. |
| [Finding](#finding) | [Elimination](../../claims/Yin_C_G0929_v1.md#elimination) | Rational linear maps, fixed multipliers, surviving term and singleton case. |
| [Finding](#finding) | [Degree argument](../../claims/Yin_C_G0929_v1.md#degree) | Centralizers, fibers, (13), simultaneous nonvanishing, cross difference, (14) and limit. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0929_v1.md#limits) | Record extraction, fixed-base degree obstruction, denominator and padding controls and exclusions. |
| [Finding](#finding) | [Record definition](../../claims/Yin_C_G0901_v80.md#statement) | First attainment of the positive total minimum. |
| [Finding](#finding) | [Strict drops](../../claims/Yin_C_G0901_v80.md#records) | Conditional existence and reduction to units only. |
| [Finding](#finding) | [Descent](../../claims/Yin_C_G0904_v82.md#records) | Equal-measure replacement and original power degrees only. |
| [Finding](#finding) | [Block theorem](../../claims/Yin_C_G0345_v270.md#statement) | Bounded measure, compressed labels, block size, action and independence. |
| [Finding](#finding) | [Partition](../../claims/Yin_C_G0345_v270.md#partition) | Independent natural alternating actions on the actual labels. |
| [Finding](#finding) | [Rank](../../claims/Yin_C_G0345_v270.md#rank) | Global relations modulo torsion under one omission per block. |
| [Finding](#finding) | [Lift alternatives](../../claims/Yin_C_G0345_v274.md#statement) | Reciprocal unit with no torsion quotient, dichotomy only. |
| [Finding](#finding) | [Supported lifts](../../claims/Yin_C_G0345_v274.md#cycles) | Even flips and compatible orientations on actual roots. |
| [Finding](#finding) | [Record modules](../../claims/Yin_C_G0901_v84.md#modules) | Compression and the two actions only. |
| [Finding](#finding) | [Residue estimate](../../claims/Yin_C_G0147_v132.md#pullback) | Equation (1) at power one with the full original multiplicities. |
| [Finding](#finding) | [Phase bound](../../claims/Yin_C_G0345_v114.md#discriminant) | Equation (6) at the actual degree of each unit. |
| [Finding](#finding) | [Divisor calculation](../../claims/Yin_C_G0147_v209.md#sizes) | Ray transform and cutoff precedent only, with the candidate tail checked separately. |
| [Finding](#finding) | [Frobenius](../literature/The26b/Yin_U001.md#the26b-u001) | Definitions and surjectivity at finite number-field places. |
| [Finding](#finding) | [Height](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Absolute height, total measure, equal embedding weights and finite places. |
| [Finding](#finding) | [Power range](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for the full inverse-measure range only. |
| [Finding](#finding) | [Reciprocity](../literature/Smy08/Yin_U002.md#smy08-u002) | Section 5.1 (15) on nonzero nonreciprocal algebraic integers. |
| [Finding](#finding) | [Relative cap](../literature/Ope26m/Yin_U001.md#ope26m-u001) | Theorem A, fixed-base degree condition only. |
| [Finding](#finding) | [Class products](../../claims/Yin_C_G0477_v1.md#all-local-lifts-symmetrization) | Comparison with multiplicities in full norms only. |
| [Finding](#finding) | [Denominator comparison](../../claims/Yin_C_G0910_v16.md#filters) | Limits of the one-denominator comparison only. |
| [Finding](#finding) | [Perturbed minimum](../../claims/Yin_C_G0910_v16.md#statement) | Normalization of the primitive integral polynomial in (1). |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Measure convention only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Unrestricted quantifiers for comparison only. |
