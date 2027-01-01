---
author: Yin
---

# Independent review of dyadic congruences between binary words

## Finding

I found no mathematical gap in the full intermediate argument of [C931 v14](../../claims/Yin_C_G0931_v14.md#statement), including (1)–(10) and the final sufficiency claim.
The existence of a pair satisfying (10) on the required subsequences and the proposed upper bound in L505 remain open here.
This finding gives no Task verdict.

Sheng Yin is the human record author.
At 2027-01-01T07:14 UTC I completed this review as a separate AI reviewer in a fresh context with no role in developing or repairing the proof.
I checked the working file with SHA-256 `FE45138D4DE3E2FEE92B7E4EC1CA6C595B43AC42C5E66A115AF7F92F67AC9C6F`.
I formed my initial findings from the supplied question, candidate and relevant mathematical inputs with assessment histories withheld.
I then checked the cited passages following the histories in the older C287 and C220 files, the applicable fixed decisions, their review evidence and the local source audits.
I received no proof-development dialogue or author defense.
Coverage is limited to this revision and the interfaces identified below.

### Normalization and comparison with exact equality

The joint question includes nonzero constants, leading coefficients and repeated roots.
After removing a power of \(T\), Jensen's formula at radius one adds \(-\log|x|\) for each interior root to the logarithm of the absolute constant term.
Boundary logarithms are integrable and their correction is zero.
This leaves \(\log|a|+\sum_x\log^+|x|\), counting a removed zero root with contribution zero.
For the monic minimal polynomial the product of the \(a_i\) is therefore \(e^\mu\).

The power basis makes \(A\) free of rank \(d\), so the index in the elementary test of S69 is \(q^d\).
Each embedding gives \(|D(\beta_i)|\le n a_i^{n-1}\), and a nonzero element of \(qA\) has absolute norm at least \(q^d\).
The resulting strict threshold is \(n e^{(n-1)\mu/d}\).
The quotient representatives of C931 v12 impose a different condition from collision of two bounded words.
Here all \(4^n\) ordered pairs have equal mass, and the \(2^n\) identical pairs ensure positive conditioning probability even for \(n=1\).

For a fixed common residue the conditional joint law factors into two copies of the same conditional law.
Consequently the mixed moment of \(U,V\) is a weighted mean of squares, with weights proportional to the squared residue probabilities.
Given \(D\), the equal positions retain independent fair choices and the other positions contribute zero to \(U+V\).
This gives the stated comparison of second moments without assuming independence of the digits given the congruence.
Adding the real and imaginary estimates yields a bound of \(n\) on each normalized second moment, including for roots on the circle.
On a nonzero return the geometric mean of the normalized squares is at least \(q^2e^{-2(n-1)\mu/d}\) by the integral norm.
Comparing the conditional arithmetic mean with this lower bound times \((p_q-p_\infty)/p_q\) proves the relative loss in (1), also for \(q=1\).
Every positive multiple of \(q\) gives an intermediate event, so the loss bound holds across the whole interval.
The \(q^d\) residue masses have squared sum at least \(q^{-d}\).
Rounding \(2R\) up to a power of two gives \(2R\le q_0<4R\), hence \(p_\infty\ge(3/4)p_{q_0}\ge(3/4)(4R)^{-d}\).

### The bound for each difference

In C345 v987 (1) the degree parameter is \(2n\), the actual degree is \(d\le n\), and the primitive polynomial \(P\) has nonzero constant and one squarefree layer.
With \(\rho=e^{-1/(2n)}\), the reflected distance comparison costs \(1/(2n)\) per ordered off-diagonal pair.
Indeed \(|1-\rho^2u|^2-\rho^2|1-u|^2=(1-\rho^2)(1-\rho^2|u|^2)\ge0\) for \(|u|\le1\).
The product of the original ordered distances is the absolute nonzero integral discriminant of the monic polynomial, equal to one in degree one.
The folding denominators contribute \(2(d-1)\mu\), and the diagonal costs at most \(d\log(4n)\).
These give the asserted bound on \(E_{2n}(P)\) even if some folded points coincide.

The series converge absolutely since \(|z_i|\le1\) and the damping is strict.
Summing the kernel over both indices gives \(d^2\) at zero and \(e^{-2h/n}|s_h|^2\) at positive frequency \(h\).
The factor \((h/n)e^{-h/n}\le1/e\) yields (5).
Every real part is positive, so each \(L_i>0\).
The first \(n\) outer products have weights greater than \(e^{-2}\), and conjugating the positive semidefinite kernel preserves positivity.
The difference \(nL-\Re K\) has quadratic form \(\frac12\sum_{i,\ell}\Re K_{i\ell}|u_i-u_\ell|^2\).
This verifies all of (6) on complex vectors.

The squared norm of \(L^{-1/2}V\) is thus at most \(2e^2n\).
The length-\(n\) reversal at \(1/\overline{\beta_i}\) equals \(\overline{D(\beta_i)}/\overline{\beta_i}^{\,n-1}\) for the exterior embeddings.
Selecting the first evaluation for \(|\beta_i|\le1\) and the second for \(|\beta_i|>1\) costs at most \(4e^2 n w(D)\) before division by \(n\).
The geometric mean of the resulting summands is at least \(q^2/(R^2B)\) by the norm and \((\prod_iL_i)^{1/d}\le B\).
This gives (2) with the factor \(d\), and \(w(D)\le n\) proves equality of events above the strict threshold.

### Dyadic levels and rounding

Write \(x=(n-1)\mu/d\) and \(T_*=2eR\sqrt{nB/d}\).
Since \(nB/d\ge1\), the proposed \(j_0=1+\lfloor\log_2 T_*\rfloor\) is positive and \(2^{j_0-1}\le T_*<2^{j_0}\), including exact powers of two.
This gives a sufficient level for all subsequent equalities without claiming minimality.
Each residue has \(2^d\) lifts, so squaring their masses and summing gives \(2^{-d}p_q\le p_{2q}\le p_q\).
The product telescopes from \(p_1=1\) and loses at most a factor \(2^{dj_0}\) when \(j_0\le k\).

For fixed \(C>0\), \(n/d=C\log d+O(1/d)\) and \(\log n/\log d\to1\).
On shrinking records \(x=o(\log n)\), \(B\asymp\log n\) and \(\log(nB/d)=O(\log\log n)\).
Thus \(j_0=(1/2+o(1))\log_2 n\), eventually below \(k\), with \((16n)^3\le Q<2(16n)^3\).
For every input of (3), the proposed upper count together with (1) gives
\[
 x\ge 2\log(16n)-\log4-\tfrac12\log n+d^{-1}\log(3/4).
\]
This is (4), yielding \(\liminf\mu\ge3/(2C)\) along any such sequence.
The earlier box bound of C1018 v1 gives at most \((16n)^d e^{n\mu}\) distinct values, since a complex pair uses two real coordinates and a common box forces norm zero.
Taking the reciprocal for the collision lower bound recovers \(n\mu\ge d\log(16n)\) under the same premise.
If \(C\le2/\log2\) and \(n\ge d\), the ceiling adds at most \(\log2\) to \(2d\log d\) in the upper bound for \(n\log2\), less than the slack \(2d\log16\).
For \(n<d\) even \(d\log2<2d\log(16n)\).
Thus \(2^{-n}>(16n)^{-2d}\) excludes the endpoint too.

### Conditional Fourier average

When \(m=0\), the first \(n\) basis coordinates force identical words for \(q\ge2\) and for exact equality.
For \(m\ge1\), character averaging gives one factor \((1+\cos(2\pi t))/2=\cos^2(\pi t)\) per difference.
The unit inverse belongs to \(A\), so each complete block acts unimodularly even at composite moduli.
Discarding the tail increases the product weakly, and Hölder uses no independence between blocks.
For \(m=1\) direct averaging suffices.
At two the scalar mean is \(1/2\), and at four it is \((1+2^{1-m})/4\).
The lower bounds follow from the residue count, and \(m\ge C\log d-1\) gives \(d2^{1-m}\le4d^{1-C\log2}\), proving the claimed limit.

For \(q=rs\) each transposed block sends a whole fiber modulo \(r\) bijectively to another such fiber, with no coprimality assumption.
A uniform lift has independent coordinates on shifted grids of spacing \(1/s\) after normalization.
Only multiples of \(s\) survive averaging, so \(s>m\) retains just \(4^{-m}\binom{2m}{m}\) per coordinate.
For \(m\ge1\) the proposed power of two satisfies \(m<s\le2m<Q\) and divides \(Q\).
This proves (8) and the conditional product bound on each frequency fiber.
The central coefficient is at least \(1/(2m+1)\), so the exponent available from this estimate is \(O(d\log\log d)\) for fixed \(C\).
This leaves the larger exponent in L505 unproved.

### Binary exclusions and the large-measure examples

The partial Euler product \(N/d\) dominates the odd harmonic sum through the largest prime used.
Thus \(N>Hd\) eventually for each fixed \(H>0\).
The inverse pairs of primitive roots give even degree and reciprocal symmetry with endpoint coefficients one.
In characteristic two, oddness of \(N\) makes \(T^N-1\) squarefree.
Applying the divisor factorizations to each divisor separates the roots by exact order, giving (9) even for even \(a\).

A product of nontrivial components of the distinct odd prime orders has exact order \(N\).
For \(p>b\) the polynomial in that component has degree at most \(p-1\) and a missing coefficient.
Vanishing on all \(p-1\) nontrivial roots forces every coefficient to vanish by comparison with the geometric sum.
Each residue group therefore vanishes separately for every choice of the remaining components, allowing iteration.
The product of the retained primes divided by \(d\) tends to infinity because the excluded primes have bounded product for fixed \(b\).
Distinct exponents in an interval of length \(Hd\) eventually give singleton groups, which is impossible for a nonzero relation.
This uses the span even if the least exponent is large.

A strict record has positive measure and is irreducible, so it has no torsion root.
If some integer \(1\le a\le Hd\) had binary gcd degree at least \(\delta d\) for fixed \(\delta>0\), C345 v646 would give \(H\mu\ge B_{\rm cover}(\delta\log2)>0\), where \(B_{\rm cover}\) denotes its function in the single-period bound.
The maximum gcd degree is therefore \(o(d)\) on shrinking records, including repeated factors.
For a reciprocal binary word of even weight, removing an initial monomial preserves full divisibility since \(\bar P(0)=1\), and the middle coefficient must vanish when present.
There are one to four reflected pairs in the stated cases.
Monic division gives an even remainder and therefore an integral half-value in \(A\).
C864 v2 B at window constant \(H\) gives a fixed positive lower bound, excluding these words eventually on shrinking records.
The constructed reductions meet both necessary tests, with the stronger support exclusion for every fixed \(b,H\).

The product of primitive numerators is nonzero modulo every prime, forcing the denominators of monic rational factors of a monic integer polynomial to be one.
For \(\Phi_N=fg\) as in the candidate, a root of \(f\) whose \(p\)-th power is a root of \(g\) would force \(\bar f\mid\bar g^p\).
The reduction of \(f\) remains nonconstant, contradicting squarefreeness of \(T^N-1\) for \(p\nmid N\).
Iteration reaches every primitive root, proving the required minimal polynomial identity.

For each fixed \(N,k\) the two prescriptions modulo \(Q\) and nine are symmetric with matching endpoints and coprime moduli.
The added reciprocal term preserves both prescriptions.
The translate reduces to \(T^d\) modulo three and its constant is three modulo nine, so two nonconstant monic factors would have constant terms divisible by three and give a product divisible by nine.
On radius two, \(d\ge8\) makes \(9Qt(2^{d-1}-2)\) positive and eventually greater than the fixed maximum of \(|P_0|\).
The comparison polynomial \(9QtT(T^{d-2}+1)\) has one zero at zero and \(d-2\) on the unit circle.
Rouché with perturbation \(P_0\) therefore gives exactly \(d-1\) zeros of \(P_t\) inside radius two and none on its boundary.
The remaining modulus diverges by the sum of roots.
This forces unbounded total measure and a singleton fiber for each positive power.
Transitivity on conjugates makes all fibers of that power equally large, proving degree preservation.

For evaluation at a root \(\gamma\) of \(P_t\) followed by reduction modulo \(2^j\), the kernel is \((P_t,2^j)\) by the power basis and monic division.
At \(\zeta\) the kernel is \((\Phi_N,2^j)\).
The congruence modulo \(Q\) identifies the two ideals for every \(0\le j\le k\), including the whole ring at zero.
This identifies membership for every pair at every such depth.
For (3) the lower bound from (1) at \(\zeta\) divided by the proposed upper bound equals \((3/4)(64n^{3/2})^d>1\).
The comparison permits the polynomial to depend on \(N,k\) and gives no counterexample among shrinking records.

### The certificate

Nesting and positive mass of every pair make strict loss equivalent to membership of some difference in \(qA\setminus 2qA\).
For even \(q\), writing \(D=F-2Z\) then forces \(F(\alpha)\in2A\), equivalent by monic division to full divisibility modulo two.
Cancelling two in the torsion-free order gives precisely the final set difference in (10).
Conversely the support inclusion makes \(F-Z,Z\) binary with the required difference, proving both directions.

For \(n\ge d\ge2\) the chosen \(q\) is even and \(n^{3/4}\le q<2n^{3/4}\), so \(2q\le Q\).
A witness gives \(q\le T_*\) by (2), hence \(x\ge(\log n)/4-\log(2e)-\tfrac12\log(nB/d)\).
For \(\mu\le1\) the last logarithm is \(O(\log\log d)\), and \((n-1)/d\sim C\log d\) gives \(\mu\ge1/(4C)-o(1)\).

In C933 v35 the ceiling provided by the constant two bounds the degree-\(j\) coefficients by \(2\binom ji\), so the positive minima are attained in each bounded degree.
Failure of a uniform gap would force infinitely many strict decreases to zero.
Below \(\log2\) the leading coefficient has absolute value one, and removal of a zero root would contradict strict decrease.
The nonzero constant coefficient also has absolute value one by the root product.
Additivity and nonnegativity on integer factors force irreducibility, so after choice of sign these are units of unbounded degree.
Consequently one fixed \(C>0\) with witnesses on a subsequence of every such sequence would contradict shrinking measure.
The implication requires no assertion of a witness for each individual input.

### Source evidence and limits

I found the cited source identifications and applicability adequate for these uses.
I used the local source units at the indicated editions and passages without a fresh inspection of the original works.
Den09 v1 supplies the Haar probability convention, and its audit derives the root formula from Hay59 (1.2) with the boundary argument.
The questioned height normalization and the malformed general display recorded in the source units play no role.
Bell's notes supply the factorization and integrality and state irreducibility without proof at the cited passage.
The candidate supplies the latter proof and the monic arguments attributed to Conrad.
I accepted Sha23 Corollary 7.44 for holomorphic functions on a neighborhood of the closed disk with strict boundary inequality and multiplicity counted.

I compared the fixed energy, count, record and single-period inputs with their selected findings and checked the deductions used here.
For C864 v2 I checked the supplied-word interface and its proof branches against R1082 v2.
In particular its large-frequency branch uses the strict cutoff \(128^3\), and the bounded branch uses a period in the full binary quotient and the original norm.
I retained the upstream sign estimate, zero-removal result and their source and computation limits at their adopted scope.
I did not repeat the underlying numerical work or audit those upstream results afresh.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [C931 v14 context](../../claims/Yin_C_G0931_v14.md#origin) | I checked the elementary norm threshold and the distinction between representatives and collisions. |
| [Finding](#finding) | [C931 v14 statement](../../claims/Yin_C_G0931_v14.md#statement) | I checked the normalization, quantifiers, constants, ranges and conditional conclusions. |
| [Finding](#finding) | [Common residue](../../claims/Yin_C_G0931_v14.md#condition) | I checked the two conditional laws, integral norm, loss across levels and lower bound in (1). |
| [Finding](#finding) | [Weighted evaluations](../../claims/Yin_C_G0931_v14.md#weights) | I checked (5) and (6), both evaluations, the geometric mean and (2). |
| [Finding](#finding) | [Dyadic cutoff](../../claims/Yin_C_G0931_v14.md#depth) | I checked the strict cutoff, lift ratios, rounding, (4) and the restriction on C. |
| [Finding](#finding) | [Fourier conditioning](../../claims/Yin_C_G0931_v14.md#blocks) | I checked the empty and single block cases, (7), the fiber average (8) and its exponent. |
| [Finding](#finding) | [Binary exclusions](../../claims/Yin_C_G0931_v14.md#binary) | I checked (9), separation of bounded supports and both necessary conditions. |
| [Finding](#finding) | [Exact comparisons](../../claims/Yin_C_G0931_v14.md#control) | I checked irreducibility, degree preservation, measure growth and all quotient kernels through depth k. |
| [Finding](#finding) | [One-pair certificate](../../claims/Yin_C_G0931_v14.md#certificate) | I checked (10) in both directions, the rounded level, the measure bound and the subsequence quantifiers. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) | I checked the cited continuation of the unrestricted question for context. |
| [Finding](#finding) | [Joint question](../../tasks/Yin_T_G0002_v1.md#contract) | I compared the integer-polynomial domain and both alternatives with the record reduction. |
| [Finding](#finding) | [C931 v12](../../claims/Yin_C_G0931_v12.md#binary) | I checked the scope of binary representatives in the quotient. |
| [Finding](#finding) | [L505](../../ledger/Yin_L_G0505_v1.md#next) | I matched the word length, dyadic modulus, proposed count and earlier conditional consequence. |
| [Finding](#finding) | [S69](../../strategies/Yin_S_G0069.md#next-step) | I converted the displayed index threshold to a scalar modulus. |
| [Finding](#finding) | [Den09 U001](../literature/Den09/Yin_U001.md#mahler-measure) | I checked the recorded Haar probability convention for section 1 of the preprint. |
| [Finding](#finding) | [Den09 U001 root formula](../literature/Den09/Yin_U001.md#root-formula-scope) | I checked the local deduction retaining the leading coefficient and multiplicities. |
| [Finding](#finding) | [Hay59 U001](../literature/Hay59/Yin_U001.md#hay59-u001) | I checked the recorded centered formula (1.2) on pages 3–4 and the scope of the boundary argument. |
| [Finding](#finding) | [C933 v35](../../claims/Yin_C_G0933_v35.md#records) | I checked (9), attainment and the reduction to strict records of unbounded degree. |
| [Finding](#finding) | [C933 v86](../../claims/Yin_C_G0933_v86.md#covariance) | I compared (17) for a finite group with one bit difference per coordinate. |
| [Finding](#finding) | [C419 v1](../../claims/Yin_C_G0419_v1.md#original-endpoint-conditioned-exponential-moments) | I compared the integer endpoint and the conditional estimate in (1)–(2). |
| [Finding](#finding) | [C345 v987](../../claims/Yin_C_G0345_v987.md#layers) | I checked (1) at degree parameter twice the length with one simple layer. |
| [Finding](#finding) | [C345 v108](../../claims/Yin_C_G0345_v108.md#phases) | I checked reflection across the circle and the damping cost used in the layer calculation. |
| [Finding](#finding) | [C1018 v1 alphabet](../../claims/Yin_C_G1018_v1.md#statement) | I checked the definition of the distinct values for alphabet size two. |
| [Finding](#finding) | [C1018 v1 count](../../claims/Yin_C_G1018_v1.md#count) | I checked (9) with all embeddings and the cost of the full digit range. |
| [Finding](#finding) | [C287 v1](../../claims/Yin_C_G0287_v1.md#independent-basis-block-collision) | I compared the continuous torus estimate (18) with the finite quotient argument. |
| [Finding](#finding) | [C345 v679](../../claims/Yin_C_G0345_v679.md#blocks) | I checked that the unrestricted displacement calculation needs only invertibility of the unit action. |
| [Finding](#finding) | [C220 v1 Euler product](../../claims/Yin_C_G0220_v1.md#discriminant-divergence) | I checked the harmonic sum argument restricted to odd primes. |
| [Finding](#finding) | [C144 v1](../../claims/Yin_C_G0144_v1.md#squarefree-cyclotomic-code) | I checked the missing coefficient argument and its use only at primes larger than the support bound. |
| [Finding](#finding) | [Bel17 U001](../literature/Bel17/Yin_U001.md#bel17-u001) | I checked the scopes of the factorization, Theorem 7 and the irreducibility statement on pages 3 and 6–7. |
| [Finding](#finding) | [C345 v646 ranks](../../claims/Yin_C_G0345_v646.md#statement) | I checked the hypotheses and multiplicity convention in the period ranks. |
| [Finding](#finding) | [C345 v646 determinant](../../claims/Yin_C_G0345_v646.md#proof) | I checked the kernel dimension and the Vandermonde bound supporting (1). |
| [Finding](#finding) | [C345 v646 cover](../../claims/Yin_C_G0345_v646.md#cover) | I checked the single-period specialization of (2) at the prime two. |
| [Finding](#finding) | [C864 v2](../../claims/Yin_C_G0864_v2.md#statement) | I checked part B for full binary divisibility with one through four reflected pairs. |
| [Finding](#finding) | [C864 v2 normalization](../../claims/Yin_C_G0864_v2.md#inherited-original-normalization) | I checked the original unit, span, sign lifts and half-value hypotheses. |
| [Finding](#finding) | [C864 v2 large frequencies](../../claims/Yin_C_G0864_v2.md#large-primitive-frequency-branch) | I checked the cutoff and sign margin used for the four-pair input. |
| [Finding](#finding) | [C864 v2 bounded frequencies](../../claims/Yin_C_G0864_v2.md#finite-frequency-period-branch) | I checked the full quotient period and the exponent bound in the original field. |
| [Finding](#finding) | [C864 v2 norm](../../claims/Yin_C_G0864_v2.md#original-binomial-norm-return) | I checked the nonzero full norm and positive lower bound at bounded period cost. |
| [Finding](#finding) | [C864 v2 assembly](../../claims/Yin_C_G0864_v2.md#uniform-supplied-phase-gap) | I checked the uniform fixed-window implication for the full divisor case. |
| [Finding](#finding) | [C864 v1 divisibility](../../claims/Yin_C_G0864_v1.md#normalization-and-original-integrality) | I checked the removal of monomial factors and the even remainder. |
| [Finding](#finding) | [C864 v1 parity](../../claims/Yin_C_G0864_v1.md#same-input-signs-and-parity) | I checked the unchanged span and parity substitution for the signs. |
| [Finding](#finding) | [C862 v1](../../claims/Yin_C_G0862_v1.md#statement) | I matched (S3) for one through three pairs, including zero values. |
| [Finding](#finding) | [C863 v4 margin](../../claims/Yin_C_G0863_v4.md#statement) | I checked the precise scope of part 4 for primitive positive tuples. |
| [Finding](#finding) | [C863 v4 cutoff](../../claims/Yin_C_G0863_v4.md#explicit-finite-circle-reduction) | I matched the minor bound and strict threshold for the imported sign estimate. |
| [Finding](#finding) | [C141 v1](../../claims/Yin_C_G0141_v1.md#reuse-zero-removal) | I checked the use of (2) for support and length eight with denominator two. |
| [Finding](#finding) | [Con26d U001](../literature/Con26d/Yin_U001.md#con26d-u001) | I checked the monic scope of Theorems 2.1 and 4.1 on pages 2–4. |
| [Finding](#finding) | [C135 v2](../../claims/Yin_C_G0135_v2.md#reciprocal-parity-class-realization) | I checked the symmetric coefficient prescription and shifted Eisenstein method. |
| [Finding](#finding) | [Sha23 U001](../literature/Sha23/Yin_U001.md#rouche-disk) | I checked the disk, strict inequality and multiplicity convention of Corollary 7.44 on pages 83–84. |
| [Finding](#finding) | [C220 v1 powers](../../claims/Yin_C_G0220_v1.md#reciprocal-discriminant-family) | I checked why a unique largest modulus forces singleton power fibers. |
| [Finding](#finding) | [C933 v35 decision](../../claims/Yin_C_G0933_v35.md#decision-dyadic-code-transfer) | I confirmed that the selected argument includes the strict minima and descent. |
| [Finding](#finding) | [R1890 v1](Yin_R_G1890_v1.md#finding) | I checked the finding on bounded-degree finiteness and strict decreases. |
| [Finding](#finding) | [C345 v987 decision](../../claims/Yin_C_G0345_v987.md#decision-degree-and-multiplicity) | I confirmed selection of the squarefree layer estimate. |
| [Finding](#finding) | [R2283 v1](Yin_R_G2283_v1.md#finding) | I checked the finding on damping, discriminants and the diagonal term. |
| [Finding](#finding) | [C1018 v1 decision](../../claims/Yin_C_G1018_v1.md#decision-minimal-relations) | I confirmed selection of the embedding count. |
| [Finding](#finding) | [R3108 v1](Yin_R_G3108_v1.md#finding) | I checked the finding on the box sizes and norm argument in (9). |
| [Finding](#finding) | [C345 v646 decision](../../claims/Yin_C_G0345_v646.md#decision-rank-periods-reviewed) | I confirmed selection of the period inequality and its cover consequence. |
| [Finding](#finding) | [R562 v783](Yin_R_G0562_v783.md#finding) | I checked the finding on multiplicities and the arithmetic progression calculation. |
| [Finding](#finding) | [C864 v2 decision](../../claims/Yin_C_G0864_v2.md#decision-whole-independent-review-2026-11-04) | I confirmed adoption of part B with the supplied auxiliary and its upstream limits. |
| [Finding](#finding) | [R1082 v2](Yin_R_G1082_v2.md#whole-v2-supplied-class-gap) | I checked the finding on full divisibility, the two frequency branches and the inherited evidence limits. |
