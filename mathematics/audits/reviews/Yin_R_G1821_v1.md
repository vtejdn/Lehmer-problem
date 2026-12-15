---
author: Yin
---

# Coefficient costs with a common polynomial denominator in C933 v7

<a id="finding"></a>
## Independent whole-proof finding

At 2026-12-15T07:32 UTC I found [C933 v7](../../claims/Yin_C_G0933_v7.md#statement) supported in full, including (1)–(5), the simultaneous bounds (16), the examples and the stated limits.
The high-order estimates use the accepted external equal-field triple inequality through C933 v2.
The finite bounds (1) and (4) are independent of that input.

Sheng Yin is the human record author.
I worked as a separate Codex reviewer outside proof development and repair, without collaborator dialogue or an author defense.
The assignment identified R1812 as supporting v2 and gave no verdict on v7.
Before opening v7 I verified the working SHA-256 `DECD838851B794997032A2C128404FC95F402D6F7048F42202B579033FB691C8`.
This finding covers lines 1–422 of that text before any decision append.
I read the rules and Task materials, checked v7 against its mathematical inputs and formed my first findings before reading the earlier project findings and their selected decisions.
I then compared the relevant bindings and external evidence.
I found no local mathematics erratum.
This review makes no Claim or Task decision.

### The two scales in the lattice argument

Clearing rational power-basis coordinates together gives an admissible tuple.
At degree below \(d\) a nonzero coefficient vector cannot vanish at \(\alpha\), and the equations with \(x_j\ne0\) rule out even one zero block in a nonzero kernel vector.
Bounded objective values bound each coefficient for fixed offsets or fixed positive weights, proving attainment.
With \(x_0=1\), the least allowable valuation of a common integral multiplier is \(-\min_j v_{\mathfrak p j}\) at each prime.
This gives (7) by (6).
The containment \((F_0(\alpha))\subseteq\mathfrak b\) gives the lower bound on its log norm with the required sign.
Maximizing the pointwise evaluation bound before averaging costs \(R\).
Averaging a single block instead costs \(h\deg F_j\), giving (8) even for unrestricted degrees with nonzero evaluations.

The last \(m\) input blocks put \(q\mathbb Z[\alpha]^m\) in the image, so the kernel has rank \(d\).
Modulo \(q\mathcal O^m\) the extra column in \(I\) has image isomorphic to \(\mathcal O/\mathfrak b\).
Thus \([\mathcal O^m:J]\ge q^{md}/N\mathfrak b\) even when \(\mathbb Z[\alpha]\) is a proper suborder of \(\mathcal O\).
Lifts of a basis of \(J\) complete the kernel basis over the integers.
After block scaling, their orthogonal projections have volume \([\mathcal O^m:J]/\sqrt{\det(M_tM_t^{\mathsf T})}\).
Multiplication by the kernel covolume gives \(\det S=e^{-d\sum_jt_j}\), verifying the division by the image index in (10).

The trace matrix uses \(U^{\mathsf T}U\), whose nonzero integral determinant gives \(|\det U|\ge1\).
The complex row volume uses the Hermitian Gram matrix, so applying \(U\) to each output block multiplies the volume by \(|\det U|^m\), with both embeddings of a complex pair included.
For one embedding the squared row volume divided by \(q^{2m}\|v_\sigma\|_2^{2m}\) is
\[
 e^{2\sum_{i=1}^m t_i}
 \left(1+\sum_{i=1}^m e^{2(t_0-t_i)}|\sigma x_i|^2\right)
 = e^{2\sum_{j=0}^m t_j}\sum_{j=0}^m e^{2(Y_{\sigma j}-t_j)} .
\]
This follows from the rank-one Gram term and includes the denominator exactly once in the sum.
Orthogonalization across groups can only decrease the product of their volumes.
Over the \(d\) embeddings the exponential prefactor in (11) cancels \(\det S\), and (9) removes \(q^{md}\) at cost \(N\mathfrak b\).
The \(m\) copies of the power vector cost \(mR+(m/2)\log d\) after normalization, while the maximum costs another \(\tfrac12\log(m+1)\) in (12).
In the \(d\)-dimensional span, the inscribed cube and the product of the minima give length at most \(\sqrt d\,\Delta_t^{1/d}\).
Conversion to the largest scaled block length in \(\ell^1\) costs a second \(\sqrt d\).
These factors give precisely \(E_m\).

### Positive weights and arbitrary offsets

In each row, the weighted sum of gaps dominates the smallest weight times the range of \(Z_{\sigma j}-t_j\).
That range is at least the range of the offsets minus the range of the original row.
With \(t_0=0\) this gives coercivity for each fixed array and weight vector.
For each \(t\), a minimizing tuple gives \(C_{\mathbf w}\le wC(t)+\sum_jw_jt_j\).
Taking \(t_j=u_j-u_0\) from a weighted minimizer makes the reverse bound hold at those offsets.
Inserting \(H\) gives \(wB_*+\sum_j w_j\langle Y_{\sigma j}\rangle+D_{\mathbf w}(Y)\) after minimization.
Thus only the sum \(w\) multiplies the uniform errors, even when individual weight ratios are unbounded.
For one quotient with both weights one, the finite gaps give \(V\), the other gaps give the absolute deviation, and \(2E_1=2R+3\log d+\log 2\).
The nested intervals from paired extremes give all medians, with ties allowed and the odd middle observation counted once.

### Simultaneous cancellation and uniformity

All cyclotomic values are nonzero by nontorsion.
Subtracting the smallest signed exponent in each column, including the zero exponent of the reference coordinate, gives the stated least common polynomial denominator.
At every prime the order of \(\mathfrak a\) is the smallest of the orders of the \(z_j\).
Subtracting this from the order of \(z_0\) gives the order of \(\mathfrak b\), hence (13), including the subtraction of \(g\) from the mean maximum.
The reduction of \(\alpha\) at each prime ideal has a unique multiplicative order, so at most one order contributes a retained column there.
The retained column has a zero entry, so the minimum of the full column is bounded by the discarded mass even if other orders contribute at that ideal.
If both normalized ratios \(S_s/(\varphi(s)h)\) and \(L_s/(\varphi(s)h)\) are within \(\delta\) of one throughout the tail, then \(0\le g\le2\delta hL\) and \(\sum_j|L_K(z_j)-a_jh|\le\delta hL\).
The same threshold works for every finite support and all multiplicities.

For fixed \(\rho=\kappa/(1+\kappa)>0\), the degree restriction and Voutier give \(\varphi(s)h\ge s^{\rho-o(1)}\).
The coefficient estimate gives \(e_{\sigma s}^+\le\log\|\Phi_s\|_1\ll \tau(s)\log(2s)=s^{o(1)}\) pointwise.
The norm estimate controls the signed mean of \(e_{\sigma s}\), giving \(\langle|e_{\sigma s}|\rangle=2\langle e_{\sigma s}^+\rangle-\langle e_{\sigma s}\rangle=o_\kappa(\varphi(s)h)\).
Summing with the nonnegative multiplicities costs \(o_\kappa(hL)\) in (15).
Shifts and units cancel from the error exactly, and the maximum changes by at most the sum of absolute coordinate errors for every \(t\).
Any active order bounds \(d/L\) and \(\log(2d)/(hL)\) by \(s^{-\rho+o(1)}\).
This absorbs both lattice errors for fixed \(m\).

The mean of coordinate \(j\) in \(Z\) is \(a_jh\) by the unit norm identities.
Minimizing the approximate maximum therefore gives (5) with additive error \(o_{\kappa,m}(whL)\), without a relative assertion at a smaller weighted scale.
A common unit adds a row constant of mean zero, whereas a unit on just the numerators can change the gaps.
With \(z_0=B(\alpha)\) and \(z_1=\eta\alpha^{-\ell}A(\alpha)\) the difference of the profiles gives exactly (2), even for arbitrarily large deviation.

### Consequences and limits

For \(\eta=1\) and \(\ell\ge0\), monic division gives the asserted equivalence.
An identically zero difference would force \(A\mid G\) and \(B\mid F\) since \(A(0)\ne0\) and the products are coprime.
At least one product contains a factor of degree \(>d-1\) eventually, including when the other product is empty.
For \(\Phi_p,\Phi_{2p}\) the equal degrees \(p-1\) and zero shift give (3).

Under the equal-profile hypotheses, \(L=(m+1)a\) and (8) gives the individual lower bounds (16) through (13)–(14).
The tuple at \(t=0\) attains all leading costs since \(d/a=o(1)\), and a degree \(o(a)\) saves only \(o(ah)\).
For distinct odd primes each numerator replaces one denominator factor of the same degree, leaving zero column minima.
The total weights \(m+1\) and \(2m\) therefore multiply \(ah\), while the separate pair minima sum to \((2+o(1))ah\) even for very different prime sizes.
For identical quotients each pair costs at least its own minimum and repeating an optimal pair attains the sum when the denominator is charged each time.

For \(0<m(f)<\log 2\) the leading and lowest nonzero coefficients have absolute value one by the root product.
After removing zero roots, multiplicativity supplies a monic irreducible factor \(P\) with \(0<\mu=m(P)\le m(f)\).
Its constant term is \(\pm1\), so its roots are algebraic units, and positive logarithmic measure excludes torsion.
Along a sequence with \(m(f)\to0^+\), this forces \(\mu\to0^+\) and Voutier forces \(d\to\infty\).
For every admissible prime sequence the minimum in (3) is then asymptotic to \(2(p-1)\mu/d\), hence is \(o(p/d)\).
This rules out a uniform fixed proportional excess over that leading cost from the residual degree restriction alone.
The argument uses the full power basis, all embeddings and prime ideals of the input field, beyond the deficient observations of C910 v16.
It requires no degree preservation under powers.
It gives no prescribed residual coefficients or congruences, no estimate for comparable orders and no existence of a shrinking sequence.
Neither alternative of G0001 follows.

### Dependency review and source completeness

I reproduced the reviewed SHA-256 values for the mathematical text of v2 through line 192 and v3 through line 136 and for the Ope26u unit used in R1812.
I used [R1812](Yin_R_G1812_v1.md#finding) for the unchanged proof of v2 (1).
The equal-field application takes the triple \((x,-1,1-x)\) over the enlarged field with \(x=\xi^{-1}\alpha^k\) a unit different from one.
The relative degree is one, the exceptional polynomial is one and the constant is uniform in the field.
The normalized height dominates \(kh\) and each prime of \(1-x\) contributes once.
In v2 the factor \(s^{3\rho/8}\) in the field cost is absorbed because both \(1/(\varphi(s)h)\) and \(d/\varphi(s)\) are at most \(s^{-\rho+o(1)}\).
The fixed-\(\varepsilon\) lower limit precedes letting \(\varepsilon\) decrease, and the valuation-one bound loses at most \(\log s\) at bad characteristics.
This gives the needed uniform estimates at every admissible order.
I accept Ope26u only at the recorded external scope, without a new formal audit, kernel replay or inspection of its transitive proof.
The earlier reviews of v3 and C345 v787 concern the order separation and unscaled projection respectively.
I checked the simultaneous minimum and scaled projection directly here.

I found the source identifications and applicability sufficient.
I checked Sut21c's ideal norms over \(\mathbb Z\) and Hen02's successive minima in the indicated editions at statement scope.
The positive generator of the module index over \(\mathbb Z\) gives the ordinary lattice index.
Mah64 supplies the determinant comparison, with the grouped bound proved in v7.
I checked [SGC90, p. 38](https://tommasorigon.github.io/StatI/approfondimenti/Schwertman1990.pdf#page=1) for the median theorem and pairing argument.
The local argument handles the singleton middle term explicitly.
I reused the other classical statements and conventions at the source-unit scopes below, without a new audit of the underlying proofs.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0933_v7.md#statement) | Nontorsion units, all embeddings, (1)–(3), uniformity, divisibility and nonidentity. |
| [Finding](#finding) | [Pair cost](../../claims/Yin_C_G0933_v7.md#pair-cost) | Admissible polynomials, valuation mass, median, empty products and arbitrary shifts and units. |
| [Finding](#finding) | [Common denominator](../../claims/Yin_C_G0933_v7.md#tuple) | One simultaneous multiplier and both bounds in (4). |
| [Finding](#finding) | [Tuple costs](../../claims/Yin_C_G0933_v7.md#tuple-cost) | Attainment, positive weights, offsets, denominator ideal, weighted gaps and constants. |
| [Finding](#finding) | [High orders](../../claims/Yin_C_G0933_v7.md#high) | Signed exponents, column normalization, both formulas in (5), fixed tuple size and invariances. |
| [Finding](#finding) | [Inputs](../../claims/Yin_C_G0933_v7.md#inputs) | Formula (6), source roles, earlier arguments and observation scope. |
| [Finding](#finding) | [Lower bounds](../../claims/Yin_C_G0933_v7.md#lower) | Valuation minima, norm direction, pointwise and individual estimates (7)–(8). |
| [Finding](#finding) | [Image index](../../claims/Yin_C_G0933_v7.md#index) | Full rank, integral kernel, quotient and suborder inequality (9). |
| [Finding](#finding) | [Covolume](../../claims/Yin_C_G0933_v7.md#volume) | Projection, determinant scaling, complex rows, (10)–(12), minima and coefficient conversion. |
| [Finding](#finding) | [Optimization](../../claims/Yin_C_G0933_v7.md#optimization) | Coercivity, both directions of the minimum identity, (4), general degree bound, (1) and medians. |
| [Finding](#finding) | [Simultaneous cancellation](../../claims/Yin_C_G0933_v7.md#orders) | Ideal and norm identities in (13), disjoint retained columns and both bounds in (14). |
| [Finding](#finding) | [Archimedean profiles](../../claims/Yin_C_G0933_v7.md#profiles) | Absolute error (15), uniform minimization, shifts, units, (2), (3) and nonzero differences. |
| [Finding](#finding) | [Sharing the denominator](../../claims/Yin_C_G0933_v7.md#simultaneous) | All coordinates in (16), degree savings, distinct primes and repeated quotients. |
| [Finding](#finding) | [Lehmer scope](../../claims/Yin_C_G0933_v7.md#limits) | Unit extraction, growing degree, conditional ratio and remaining restrictions. |
| [Finding](#finding) | [C933 v2](../../claims/Yin_C_G0933_v2.md#statement) | Relative limits (1) for the original field, all admissible indices and unrestricted unit height. |
| [Finding](#finding) | [Unit triples](../../claims/Yin_C_G0933_v2.md#inputs) | Inequality (3), uniform constant and use of Ope26u. |
| [Finding](#finding) | [Degree and coefficients](../../claims/Yin_C_G0933_v2.md#size) | Lower scale (4) and the coefficient length estimate in the proof of (5). |
| [Finding](#finding) | [Twists](../../claims/Yin_C_G0933_v2.md#twists) | Enlarged field, integral basis of the sublattice, discriminant and prime descent in (6)–(8). |
| [Finding](#finding) | [Prescribed factor](../../claims/Yin_C_G0933_v2.md#transfer) | Uniform absorption, complementary factors and order of limits. |
| [Finding](#finding) | [Simple primes](../../claims/Yin_C_G0933_v2.md#simple) | Exact order, valuation one, disjoint supports and bad characteristics. |
| [Finding](#finding) | [Range of v2](../../claims/Yin_C_G0933_v2.md#limits) | Separation exponent and scope of signed means. |
| [Finding](#finding) | [Selected v2 proof](../../claims/Yin_C_G0933_v2.md#decision-uniform-primitive-divisors) | Unchanged argument, adopted external inputs and R1812. |
| [Finding](#finding) | [R1812](Yin_R_G1812_v1.md#finding) | Independent review of v2, including (1), the primary triple statement, normalization and external comparison evidence. |
| [Finding](#finding) | [C933 v3](../../claims/Yin_C_G0933_v3.md#statement) | Inequality (2) for the residual degree and length comparison. |
| [Finding](#finding) | [Separation by order](../../claims/Yin_C_G0933_v3.md#orders) | Retained and discarded valuations in the one-quotient calculation. |
| [Finding](#finding) | [Residual bound](../../claims/Yin_C_G0933_v3.md#maximal) | Proof of (2) by nonzero integral evaluations and lengths. |
| [Finding](#finding) | [Selected v3 proof](../../claims/Yin_C_G0933_v3.md#decision-largest-cyclotomic-order) | Selection of the comparison and order calculation only. |
| [Finding](#finding) | [R1813](Yin_R_G1813_v1.md#finding) | Independent coverage of v3 (1)–(2) at the preceding scope. |
| [Finding](#finding) | [C345 v787](../../claims/Yin_C_G0345_v787.md#kernel) | Unscaled projection of integral lifts as the source of the method. |
| [Finding](#finding) | [Selected kernel proof](../../claims/Yin_C_G0345_v787.md#decision-joint-kernel-gaussian-reviewed) | Scope of the earlier unscaled calculation. |
| [Finding](#finding) | [R562 v928](Yin_R_G0562_v928.md#finding) | Independent coverage of the unscaled kernel identity only. |
| [Finding](#finding) | [Ope26u equal fields](../literature/Ope26u/Yin_U001.md#equal-field) | Relative Theorem B with three coordinates, degree one over the base and a field-independent constant. |
| [Finding](#finding) | [Triple normalization](../literature/Ope26u/Yin_U001.md#normalization) | Absolute height, residue orders and one normalized charge per prime ideal. |
| [Finding](#finding) | [External evidence](../literature/Ope26u/Yin_U001.md#evidence) | Scope of accepted source and comparison checks through R1812. |
| [Finding](#finding) | [Ope26u edition](../literature/Ope26u/readme.md#edition) | Family 383 revision and distinction between challenge and solution. |
| [Finding](#finding) | [Smy08](../literature/Smy08/Yin_U001.md#smy08-height-normalization) | Root product, multiplicativity, total measure, absolute height and embedding multiplicities. |
| [Finding](#finding) | [BGH21](../literature/BGH21/Yin_U001.md#normalization) | Integer prime orders and absolute norms including residue degrees. |
| [Finding](#finding) | [Bel17](../literature/Bel17/Yin_U001.md#bel17-u001) | Roots, degrees, monicity, integrality, irreducibility and divisor factorization. |
| [Finding](#finding) | [Vou96](../literature/Vou96/Yin_U001.md#height) | Corollary 2 for nonzero nontorsion numbers of degree at least two. |
| [Finding](#finding) | [Sut21c edition](../literature/Sut21c/readme.md) | Identification of Lecture 6 and pagination. |
| [Finding](#finding) | [Sut21c prior scope](../literature/Sut21c/Yin_U001.md#sut21c-u001) | Theorem 6.14 is outside the norm calculation. |
| [Finding](#finding) | [Sut21c](../../literature/pdf/Sut21c.pdf#page=4) | Lecture 6, pp. 4–5, Definition 6.5, Propositions 6.6–6.7, Theorem 6.10 and Corollary 6.11 for norms and residue degrees. |
| [Finding](#finding) | [Module index](../../literature/pdf/Sut21c.pdf#page=3) | Lecture 6, pp. 1 and 3–4, Definitions 6.1 and 6.5 and Theorem 6.4 over the integers. |
| [Finding](#finding) | [Hen02 edition](../literature/Hen02/readme.md#edition) | Author preprint and page correspondence. |
| [Finding](#finding) | [Euclidean minimum](../literature/Hen02/Yin_U001.md#minima) | Successive minima in the span and the inscribed cube. |
| [Finding](#finding) | [Hen02](../../literature/pdf/Hen02--arxiv-v1.pdf#page=2) | Definition 1.1 and Theorem 1.3, preprint pp. 1–2. |
| [Finding](#finding) | [Mah64 edition](../literature/Mah64/readme.md) | Reprint identification and original pages. |
| [Finding](#finding) | [Mah64](../../literature/pdf/Mah64--reprint.pdf#page=2) | Lemma 1 and the Vandermonde application on pp. 257–258, for attribution. |
| [Finding](#finding) | [Bibliography](../../literature/references.bib) | Cited source identities, including SGC90 for the theorem and pairing proof on p. 38 inspected online as linked above. |
| [Finding](#finding) | [C910 v16](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal input scope for comparison. |
| [Finding](#finding) | [Observation rank](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine data on the reciprocal perturbations. |
| [Finding](#finding) | [Observation limits](../../claims/Yin_C_G0910_v16.md#filters) | Restriction to procedures determined by the specified data. |
| [Finding](#finding) | [Selected observation result](../../claims/Yin_C_G0910_v16.md#decision-rank-at-an-integral-minimum) | Scope of the observation limitation only. |
| [Finding](#finding) | [R1668](Yin_R_G1668_v1.md#finding) | Earlier independent coverage of that comparison only. |
| [Finding](#finding) | [Individual decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Active selection and objective only. |
| [Finding](#finding) | [Individual contract](../../tasks/Yin_T_G0001_v1.md#contract) | Total measure, primitive normalization and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Full integer-polynomial alternatives for scope comparison only. |
| [Finding](#finding) | [Joint decision](../../tasks/Yin_T_G0002_v1.md#decision-initial) | Adoption of the unrestricted common question. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 full arithmetic observation requirement, for context only. |
