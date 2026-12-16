---
author: Yin
---

# Gaussian parity, the two shift costs and the strict-record test in C926 v55

<a id="finding"></a>
## Independent finding

At 2026-12-16T00:02 UTC I found the full [statement](../../claims/Yin_C_G0926_v55.md#statement) and argument through (20) mathematically supported at the stated scopes.
The lower bound \(1/2-o(1)\) applies before averaging, while the bound after averaging is \(1/3-o(1)\).
The prime family rules out a uniform positive lower bound for (19) on the indicated larger class.
It decides neither (20) on strict records nor the unrestricted Lehmer problem.

Sheng Yin is the human author of this record.
I reviewed as a separately assigned Codex agent outside all proof development and repair, with no collaborator dialogue, development briefing or author defense.
Before inspection I verified the working file of C926 v55, lines 1–582, 33,781 bytes, SHA-256 `7AB594396AC42214161B77C6833376480AA3A25CC3EA024437FCE2E080F40B1D`, before any decision append.
I used the assignment, current rules, contracts and allocation, then the candidate, its necessary mathematical texts and source evidence.
The candidate itself identifies earlier reviews.
I formed my first findings before opening those reviews and then compared the relevant decisions, findings, bindings and further source passages.
I found no project erratum file.
This review makes no adoption or completion decision and claims no proof-assistant verification.

### Finite laws and the shear

The integral inverse of \(A\) makes each consecutive block starting at any integer \(m\) a basis, also after reduction.
The evaluation pairing is perfect by the dual basis.
For monic reciprocal inputs of even degree the last companion column contains the negatives of all free coefficients, at degrees \(1,\ldots,d/2\).
This gives rank \(d/2\) before reduction.
The construction uses the original integral action and its normal metric without asserting recovery from the binary law.

The two swaps act as distinct transpositions on the three nonzero columns.
The origin has mass \(\sum_z\eta(z)^3\), and each first nonzero column has mass \(b/3\).
For the two columns with top bit one, outside \(\ell(U)<j\) the top index moves strictly ahead of the bottom one under \(D_j\).
Thus the probability that the first nonzero column after the shift is \((1,0)^{\mathsf t}\) is at least \(2b/3-\Pr(\ell(U)<j)\).
The exceptional probability is bounded by \(2\rho_j\) by the union bound on \(X,Z\) and equals \(2r(1-r)\) at \(j=1\).
Replacing only \(T^jX\) costs at most \(j\delta\) by telescoping and contraction.
Conditioning on \(Z\) gives the upper bound because the second conditional factor agrees.

In the product law of \((X,Z)\), the second coordinate separates the fibers, so the shear distance equals \(\widetilde B_j\).
For \(j\le k=\ell(Z)<\infty\), addition of the displacement toggles bit \(k-j\) and preserves all earlier bits.
This exchanges exactly the two stated events, giving \(|e_j-f_j|\) and the affinity bound (6) by summing the three Cauchy–Schwarz bounds.
The identity \(G_{k+1}=G_1\cap T^{-1}G_k\) loses at most \(r\) on intersection and \(\delta\) on changing the law.
Thus every atom \(p_k\) is at most \(u\), giving the two sum bounds in (2).
For the ordered tail event one removes the mass \(h^2\) of two infinite indices from \((1-\rho_j)^2\) and adds the finite tie mass before halving.
This accounts also for \(X=0\) and finite \(\ell(Z)\).
For \(j\ge d\) both exchanged events are empty.
The unconditioned bounds allow point masses, and conditioning off zero requires \(b>0\).

### Lifts, Fourier normalization and uniformity

The kernel of the difference map to \(L/2L\) consists precisely of integral sum and difference pairs because both half-sums are then integral.
Independence and equal covariance cancel the cross covariance.
On each common class the parallelogram identity factors the lifted weight at width \(\sqrt2s\), proving conditional independence and the square in (7).
For (8) the dual frequencies of \(O\) are in \(L\).
The Gaussian transform at parameter \(s^{-2}\) and unfolding give coefficients \(s^d e^{-\pi s^2\|y\|^2}/\operatorname{vol}O\).
Polynomial lattice counting gives summable bounds locally for the derivatives as well.
Positive coefficients give the centered maximum for any such lattice, including \(2L\), and the log Hessian at the center gives \(\operatorname{Cov}(D_{L,s})\preceq s^2 I/(2\pi)\).

The half-lift phase depends only on the two classes, and doubling \(O+\widetilde a/2\) gives \(\widetilde a+2O\), changing width \(1/t\) to \(2/t\).
At \(t=\sqrt2s\) this equals \(\sqrt2/s\).
The character transform with factor \(2^{-d/2}\) preserves norm, so positivity and (7) on both sides fix the multiplier in (9).
Translation then gives the average of \((-1)^{Z((A^j-I)a)}\) over \(Z\) and the independent reciprocal law of \(a\).
Consequently (10) lies in \([0,1]\), and (6) gives \(2\epsilon_j\ge(\sqrt{e_j}-\sqrt{f_j})^2\).
The squared norms of the difference and sum of square roots are \(2(1\mp\mathcal B)\), giving (3) with half-\(\ell^1\) variation.
Splitting only \(Z\) breaks the symmetry since every nontrivial ordinary coefficient lies strictly between zero and one and its cube differs from its square.

The centered maximum gives \(\sum\eta^3\le h^2\) for both Gaussian laws.
Throughout \(j\le J\) the combined error in the first lower bound of (1) is at most \(3Ju\), \(f_j\le u\) and \(e_j\ge((1-Ju)^2-h^2)/2\) once \(Ju\le1\).
These estimates yield all three constants in (4), and monotonicity on \([0,1/2]\) gives the stated \(\sqrt3/2-o(1)\) for the further upper bound.
Conditioning divides both the variation under \(D_j\) and the initial bit probability by \(b\).
The squared sign displacement is four times that conditional probability, and square-root distance dominates variation.
For a stride, multiplication by \(\bar\alpha^j\) permutes the tested span, so its annihilator is invariant.
Iterating the shift and swapping forces both coordinates there almost surely.
Uniform inputs on a nonzero annihilator realize the converse and zero averaged cost.
The quadratic example has distinct conjugate powers but \(\bar\alpha^2=1\), leaving exactly one invisible dimension.

### Entropy and displacement

Under the joint law of \((R,Z)\), agreement of the finite first indices occurs exactly when \(\ell(X)>\ell(Z)\) with finite \(\ell(Z)\).
Removing both kinds of ties gives \(t\), and independence under the product law gives \(v\le\max p_k\le u\).
Full support makes the binary comparison legitimate.
Grouping the divergence loses only nonnegative conditional terms and binary entropy costs at most \(\log2\).
Translation gives \(I(R;Z)=H(\nu_s)-H(\gamma_s)\).
The derivative \(-\beta\operatorname{Var}_{q_\beta}(\log q)\) from exponent one to two gives \(H(\gamma_{\sqrt2s})\ge H(\nu_s)\).
Thus each increment is nonnegative even outside \(0<u<1\).
Inside that range the positive part can be summed in (11) since changing \(m_i\) changes no width entropy.
The total is at most \(d\log2\), and the lower bound per step diverges when both ordinary parameters tend to zero.

Under metric identification \(T=A^*\) is normal and unimodular.
The two directed log ratios are integrable by Gaussian decay.
After extracting \(\pi/s^2\), their combined quadratic form has eigenvalues \(4\sinh^2\ell_i\) with both members of each complex pair counted.
The covariance estimate bounds the sum of divergences by \(2\sum_i\sinh^2\ell_i\).
The scalar log inequality and \(\sum_x(G(x)+G'(x))=2\) give the lower bound \(4\operatorname{TV}^2\).
The two signs of the logs each have total absolute mass \(\mu\), giving the last spectral comparison by superadditivity.
Projection contracts variation, and changing two independent factors doubles the bound at most.
This proves (12) also at zero measure.

### The prime family and all scales

In C345 v306 the trace reduction \(X^p-X-1\) has Frobenius orbit length \(p\).
Strict increase of \(C_p-X\) above two gives a real exterior label and alternating signs at \(k\pi/p>\pi/3\) give an interior trace even at \(p=5\).
Its negative quadratic discriminant in a real embedding doubles the degree.
Transitivity gives a prime cycle, and squaring a lift with negative cycle sign retains the cycle and gives order \(p\).
The rational regular representation has constituent dimensions \(1,p-1\).
A proper splitting would give a line with equal nonzero absolute coordinates, incompatible with the opposite conjugation signs at a real and a neutral label.
Thus the nonzero quotient modulo torsion has full rank.
Neither distinct inverse pairs nor the two roots within a pair can collide under a positive power.

The specialization of \(y+y^{-1}-1-x-x^{-1}\) at \((1,p)\) has shortest relation of sup norm \(p\) and gives \(P_p\) after multiplication by \(X^p\).
The fixed-polynomial theorem permits torus zeros.
Log integrability permits slicing, and Jensen's formula contributes precisely on \(\cos t>1/2\), giving the stated positive integral \(I\) with factor \(1/\pi\).
Concavity gives \(3I\le\operatorname{arcosh}(1/2+3\sqrt3/(2\pi))\), whose argument is below \(27/20<\cosh(3\log\theta)\).
Thus \(0<I<\log\theta\).

In the averaged embedding metric multiplication is normal and \(\|1\|_p=1\).
The annulus and reverse triangle inequality give \(p|\log|z||\le c\).
If \(p|w|\) were bounded along selected roots with \(p\to\infty\), compactness would give a subsequence with \(z\) converging on the circle and \(z^p\) converging to \(1\) or \(-1\).
The latter requires a limiting trace of \(-3\) on the circle.
The former gives \(z^2-z+1=O(p^{-2})\) and hence distance \(O(p^{-2})\) from a fixed primitive sixth root along a subsequence.
The power error is at most \(pe^c\) times that distance, whereas the sixth root raised to \(p\) stays distance one from \(1\).
This proves (16) uniformly.
Differentiation at the root and \(|i-p+1|\le p\) give (17) with \(C=4e^c\).

The top coefficient of the integral remainder gives \(y_i\) by interpolation at the distinct roots.
Cauchy–Schwarz with the factor \(1/(2p)\) gives dual norm at most \(C\).
The complementary monomial detects the leading coefficient modulo two.
A common root of \(X^{2p}-1\) and the reduced polynomial would have order dividing \(p\) and order three, impossible.
Hence the multiplier is invertible even without assuming a reduced algebra, and the \(2p\) functionals give distinct basis classes.
Pairing opposite lattice points gives the coset lower bound by \(\cosh\ge1\).
Summing these classes and using the centered maximum for the collision mass proves (18).

For \(s\ge D/\sqrt{\log p}\), \(\pi C^2/s^2\le(\pi C^2/D^2)\log p\) with coefficient below \(1/2\).
Also \(p^{-1/2}\le e^{-D^2/(2s^2)}\).
Completing the square and using \(\|\alpha^m\|_p\le e^c\) for both signs of \(m\) gives the two-sided odd-bit bound, at most doubled for the split law.
The displacement term is at most \(2\sqrt p\,\sinh(c/p)=O(p^{-1/2})\).
This proves (15) with the stated common \(c_0\).
At the other endpoint \(s^{-2}\ge(\log p)^{1/4}\), so \(Ju=O(e^{-c_0/(2s^2)})\) vanishes uniformly and the ordinary entropy bound exceeds \(c_0/(4s^2)\) eventually.
The inner interval has width ratio \((\log p)^{1/8}\to\infty\), so the available number of consecutive steps in a single metric tends to infinity with \(p\).

### Transfer and limits of the evidence

At fixed metric the small-width limit in (19) follows by summable domination and gives zero in the limit of the braces.
The \(j=1\) exception in (1) cancels exactly, leaving the upper bound \(2(\tfrac12\sum_i\sinh^2\ell_i)^{1/2}\) independent of all three choices.
This is \(O(p^{-1/2})\) on the prime family although \(m(P_p)\to I>0\).
The formula for \(B_j\) keeps the absolute value outside the sum over \(z\).
Using \(\widetilde B_1\) instead gives at most \(1/3-1/2+o(1)\) in (4), with no such inference for \(B_1\).

At zero unrestricted infimum, the coefficient bound \(2\binom rj\) in degree \(r\) below \(\log2\) gives attained positive minima and forces unbounded least attaining degrees.
Leading sign, the root product, removal of zero roots and factorization give monic irreducible units.
Constants are excluded and Smyth's strict threshold gives reciprocity eventually.
This is exactly the part of C917 v225 needed for (20).
Its use requires no periodic lift.
The bound \(\Delta(P)\le2\sinh m(P)\) contradicts (20) on this hypothetical sequence.
The exact negation of (20) says that for every \(c_*>0\) and every integer \(d_0\ge1\) there is a \(P\in\mathcal R\) with \(\deg P\ge d_0\) and \(\Delta(P)<c_*\).
It would defeat this sufficient condition alone.
Small \(\Delta\) supplies no upper bound for \(m\), and the example has no established record property.

### Source checks

I compared the prior findings only at the bindings below.
The current C926 v5 lines 1–308 hash to `67FD4CEFA0D9338371ABCF748B56AC85C6600D816BF192BC793088C494A1169B`, matching R1998's direct check.
R1584 used a different prefix.
The current prefixes of v7 (lines 1–233, `776A0360…`) and v9 (lines 1–532, `F4277DD5…`) also differ from the digests in R1587 and R1606.
I checked the current definitions directly and rely on no inferred byte identity.
The C917 v225 prefix through line 526 matches R1940.
I accept the fixed-polynomial limit and Smyth's theorem at statement and applicability depth, without a new review of their external proofs.
The questioned effective constant in BGMP24 plays no role.

In ADRS15, arXiv v5, Lemma 5.6 admits \(L'=L\).
Summing its point probabilities over a class gives (7), while the joint conditional statement follows from the local bijection.
Kas07, arXiv v1, partitions by leading degree in the proof of Lemma 2.7.
Only that comparison is used, with no transfer of a group estimate.
Hir10 identifies (13) as the Lanneau–Thiffeault polynomial \(LT_{(1,p)}\) since \(0<1<p\) and \(\gcd(1,p)=1\).
This attribution concerns the polynomial alone.
In Yihong Wu's [*Information-theoretic methods for high-dimensional statistics*, 14 January 2020, §5.2.1, p. 39](https://www.stat.yale.edu/~yw562/teaching/it-stats.pdf#page=39), the upper affinity bound following (5.4) is exactly the variation comparison used in (3).
I found no corresponding entry for these notes in the bibliography at review time.
This is a registration issue only, as the proof supplies the estimate.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [v55 statement](../../claims/Yin_C_G0926_v55.md#statement) | Entire setup, metric, full arithmetic observation, laws, hypotheses and conclusions (1)–(5). |
| [Finding](#finding) | [v55 experiment](../../claims/Yin_C_G0926_v55.md#experiment) | All quantifiers, two experiments, first indices, finite errors and limiting regimes. |
| [Finding](#finding) | [v55 proof](../../claims/Yin_C_G0926_v55.md#proof) | Column symmetry, exceptional mass, telescoping and conditioning in (1). |
| [Finding](#finding) | [v55 exchange](../../claims/Yin_C_G0926_v55.md#exchange) | Shear involution, finite ties, tails and (1), (2), (6). |
| [Finding](#finding) | [v55 split](../../claims/Yin_C_G0926_v55.md#split) | Cross covariance, image and inverse, conditional law and (7). |
| [Finding](#finding) | [v55 reciprocity](../../claims/Yin_C_G0926_v55.md#reciprocity) | Half-lifts, reciprocal widths, unitary transform, (8)–(10), (3) and mixed-law failure. |
| [Finding](#finding) | [v55 uniform](../../claims/Yin_C_G0926_v55.md#uniform) | Simultaneous limits in (4), conditioning, signs and vector displacements. |
| [Finding](#finding) | [v55 stride](../../claims/Yin_C_G0926_v55.md#stride) | Invariant annihilator, both directions, realization and quadratic example. |
| [Finding](#finding) | [v55 entropy](../../claims/Yin_C_G0926_v55.md#entropy) | Binary event, divergence, exponent derivative, (5), (11) and divergence of the increment. |
| [Finding](#finding) | [v55 displacement](../../claims/Yin_C_G0926_v55.md#displacement) | Full-law calculation, spectral constants, projection and convolution in (12). |
| [Finding](#finding) | [v55 prime-family](../../claims/Yin_C_G0926_v55.md#prime-family) | Order, signatures, powers, limiting measure and the entire range (13)–(15). |
| [Finding](#finding) | [v55 separation](../../claims/Yin_C_G0926_v55.md#separation) | All-root bounds, compactness contradiction and derivative estimates (16)–(17). |
| [Finding](#finding) | [v55 dual-vectors](../../claims/Yin_C_G0926_v55.md#dual-vectors) | Integral interpolation, binary basis, coset weights and (18). |
| [Finding](#finding) | [v55 scales](../../claims/Yin_C_G0926_v55.md#scales) | Two tails, both laws, both endpoints, growing shift range and entropy constant. |
| [Finding](#finding) | [v55 transfer](../../claims/Yin_C_G0926_v55.md#transfer) | Supremum, larger class, (19)–(20), exact negation and cancellation after averaging. |
| [Finding](#finding) | [v55 sources](../../claims/Yin_C_G0926_v55.md#sources) | Mathematical provenance, source uses, prior evidence and limits. |
| [Finding](#finding) | [C0910 v16 statement](../../claims/Yin_C_G0910_v16.md#statement) | Reciprocal degree and power-field convention. |
| [Finding](#finding) | [C0910 v16 observations](../../claims/Yin_C_G0910_v16.md#observations) | Rational affine rank on the reciprocal perturbations. |
| [Finding](#finding) | [C0910 v16 filters](../../claims/Yin_C_G0910_v16.md#filters) | Scope of deficient observations only. |
| [Finding](#finding) | [C0926 v1 statement](../../claims/Yin_C_G0926_v1.md#statement) | Normal integral automorphism, singular multiplicities and total expansion. |
| [Finding](#finding) | [C0926 v5 gaussians](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual metric, centered law, theta weights and scaling. |
| [Finding](#finding) | [C0926 v5 probabilities](../../claims/Yin_C_G0926_v5.md#probabilities) | Natural logs, entropy, divergence and variation. |
| [Finding](#finding) | [C0926 v5 duality](../../claims/Yin_C_G0926_v5.md#duality) | Periodization, maximum over translates and centered covariance at any width. |
| [Finding](#finding) | [C0926 v5 variation](../../claims/Yin_C_G0926_v5.md#variation) | Normal-law comparison after a common observation. |
| [Finding](#finding) | [C0926 v5 variation-proof](../../claims/Yin_C_G0926_v5.md#variation-proof) | Symmetric divergence, scalar inequality and spectral bound. |
| [Finding](#finding) | [C0926 v5 decision-optimized-gaussian-comparison](../../claims/Yin_C_G0926_v5.md#decision-optimized-gaussian-comparison) | Selection of the earlier evidence and stated clarifications. |
| [Finding](#finding) | [C0589 v1 primitive-reciprocal-singular-model](../../claims/Yin_C_G0589_v1.md#primitive-reciprocal-singular-model) | Gaussian transform at lines 192–202 only. |
| [Finding](#finding) | [C0914 v26 uniform](../../claims/Yin_C_G0914_v26.md#uniform) | Unfolding and covolume factor at lines 157–159. |
| [Finding](#finding) | [C0926 v7 statement](../../claims/Yin_C_G0926_v7.md#statement) | Definition of affinity only. |
| [Finding](#finding) | [C0926 v9 information](../../claims/Yin_C_G0926_v9.md#information) | Finite specialization of mutual information. |
| [Finding](#finding) | [C0345 v306 statement](../../claims/Yin_C_G0345_v306.md#statement) | Five-term polynomial, mixed signature, independence and limit. |
| [Finding](#finding) | [C0345 v306 input](../../claims/Yin_C_G0345_v306.md#input) | Frobenius orbit, positive exterior root, neutral trace and degree doubling. |
| [Finding](#finding) | [C0345 v306 prime](../../claims/Yin_C_G0345_v306.md#prime) | Prime cycle and exclusion of a rational line for positive real exterior and neutral counts. |
| [Finding](#finding) | [C0345 v306 limit](../../claims/Yin_C_G0345_v306.md#limit) | Single Laurent polynomial, integral, positivity and strict plastic-number bound. |
| [Finding](#finding) | [C0345 v306 decision-prime-signature-obstruction-reviewed](../../claims/Yin_C_G0345_v306.md#decision-prime-signature-obstruction-reviewed) | Adopted prime inputs and supporting review. |
| [Finding](#finding) | [C0904 v31 arithmetic](../../claims/Yin_C_G0904_v31.md#arithmetic) | Leading coefficient of the interpolated remainder on a power order only. |
| [Finding](#finding) | [C0901 v80 statement](../../claims/Yin_C_G0901_v80.md#statement) | First attainment of a strict degree record. |
| [Finding](#finding) | [C0901 v80 records](../../claims/Yin_C_G0901_v80.md#records) | Strict drops at unbounded degrees under zero infimum. |
| [Finding](#finding) | [C0917 v225 criterion](../../claims/Yin_C_G0917_v225.md#criterion) | Record definition and whole-polynomial selection through eventual reciprocity, lines 460–471. |
| [Finding](#finding) | [C0917 v225 decision-bounded-period-of-lifts](../../claims/Yin_C_G0917_v225.md#decision-bounded-period-of-lifts) | Selection of the reviewed reduction only. |
| [Finding](#finding) | [R1998 v1](Yin_R_G1998_v1.md#finding) | Actual relationship and bindings for the current v5 inputs and earlier record comparison. |
| [Finding](#finding) | [R1998 v1 geometry-and-the-two-contours](Yin_R_G1998_v1.md#geometry-and-the-two-contours) | Companion rank, Gaussian transform and covariance only. |
| [Finding](#finding) | [R1998 v1 evidence-and-attribution-limits](Yin_R_G1998_v1.md#evidence-and-attribution-limits) | v5 prefix, fixed limit evidence and Hir10 locator. |
| [Finding](#finding) | [R1998 v1 the-counterfamily-and-the-records](Yin_R_G1998_v1.md#the-counterfamily-and-the-records) | Distinction of the two specializations and first attaining degree. |
| [Finding](#finding) | [R1584 v1](Yin_R_G1584_v1.md#finding) | Earlier v5 conventions, periodization and spectral calculation at its own digest. |
| [Finding](#finding) | [R1584 v1 source-completeness-and-limits](Yin_R_G1584_v1.md#source-completeness-and-limits) | Wu, §§4.1–4.2 and (4.13), nonnegativity, contraction and variation normalization. |
| [Finding](#finding) | [R0786 v1 primitive-model-current-independent](Yin_R_G0786_v1.md#primitive-model-current-independent) | One-dimensional Gaussian transform only. |
| [Finding](#finding) | [R1462 v1](Yin_R_G1462_v1.md#finding) | Gaussian unfolding only. |
| [Finding](#finding) | [R1491 v1](Yin_R_G1491_v1.md#finding) | Normal spectrum and total expansion only. |
| [Finding](#finding) | [R1491 v1 source-recheck](Yin_R_G1491_v1.md#source-recheck) | Correction limited to filtration attribution outside that use. |
| [Finding](#finding) | [R1587 v1](Yin_R_G1587_v1.md#finding) | Earlier affinity convention only. |
| [Finding](#finding) | [R1606 v1](Yin_R_G1606_v1.md#finding) | Earlier conditioning definition and finite information convention only. |
| [Finding](#finding) | [R1668 v1](Yin_R_G1668_v1.md#finding) | Rational rank convention at the reciprocal input. |
| [Finding](#finding) | [R0562 v1650 weighted-descent](Yin_R_G0562_v1650.md#weighted-descent) | Interpolation against the power basis only. |
| [Finding](#finding) | [R0562 v306 prime-signature-obstruction-review](Yin_R_G0562_v306.md#prime-signature-obstruction-review) | Mixed-signature independence, trace family and strict limit. |
| [Finding](#finding) | [R0562 v1139](Yin_R_G0562_v1139.md#finding) | First attaining degrees and descending minima only. |
| [Finding](#finding) | [R1940 v1](Yin_R_G1940_v1.md#finding) | Whole-polynomial reduction and Smyth threshold only. |
| [Finding](#finding) | [Active decision](../../tasks/Yin_T_G0001_v1.md#decision-resume-adjacent-and-trace) | Scope of the individual assignment only. |
| [Finding](#finding) | [Individual question](../../tasks/Yin_T_G0001_v1.md#contract) | Primitive normalization, unrestricted objective and completion boundary. |
| [Finding](#finding) | [Joint contract](../../tasks/Yin_T_G0002_v1.md#contract) | Total measure with multiplicity and leading coefficient, both unrestricted alternatives. |
| [Finding](#finding) | [Allocation](../../strategies/Yin_S_G0001.md#adaptive-allocation) | 15 December 2026 UTC, full coefficient requirement and binary pairing question only. |
| [Finding](#finding) | [S16](../../strategies/Yin_S_G0016.md#threshold) | Integral action and strict-record motivation only. |
| [Finding](#finding) | [Gaussian attribution](../literature/Tao09/readme.md#singular-convolution-model-attribution-20261010) | Even transform convention in the C589 input. |
| [Finding](#finding) | [Interpolation](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 3.3.1–2 for distinct complex nodes. |
| [Finding](#finding) | [Prime degree](../literature/Jo13/Yin_U001.md#prime-degree) | Transitivity and the prime cycle only. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | Normalized Haar measure, log integrability and Jensen with circle zeros. |
| [Finding](#finding) | [Den09 inspection](../literature/Den09/Yin_U002.md#den09-u002) | Edition and limits of the Lawton statement check. |
| [Finding](#finding) | [Specialization](../literature/Den09/Yin_U002.md#specializations-and-remaining-source-reports) | Theorem 14 for fixed Laurent polynomials including zeros. |
| [Finding](#finding) | [Den09 p. 12](../../literature/pdf/Den09.pdf#page=12) | Restatement of Law83 with the sup-norm relation parameter. |
| [Finding](#finding) | [BGMP24 edition](../literature/BGMP24/Yin_U001.md#bgmp24-u001) | Published version and scope of the separate effective constant objection. |
| [Finding](#finding) | [BGMP24 p. 1409](../../literature/pdf/BGMP24.pdf#page=4) | Row substitution, kernel length and Theorem 1.1. |
| [Finding](#finding) | [BGMP24 p. 1416](../../literature/pdf/BGMP24.pdf#page=11) | Theorem 3.1 at one row, qualitative convergence only. |
| [Finding](#finding) | [Smy71 inspection](../literature/Smy71/Yin_U001.md#smy71-u001) | Published source scope and coefficient lemma qualification. |
| [Finding](#finding) | [Smy71 threshold](../literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Strict reciprocity threshold and exact polynomial identity. |
| [Finding](#finding) | [Smy71 p. 169](../../literature/pdf/Smy71.pdf#page=1) | Theorem for algebraic integers other than zero and one. |
| [Finding](#finding) | [Hir10 edition](../literature/Hir10/readme.md) | arXiv:0909.4517v2 and the Teichmüller specialization. |
| [Finding](#finding) | [Hir10 p. 2](../../literature/pdf/Hir10--arxiv-v2.pdf#page=2) | LT notation and parameter range. |
| [Finding](#finding) | [Hir10 p. 8](../../literature/pdf/Hir10--arxiv-v2.pdf#page=8) | Primitive pairs and equation (4). |
| [Finding](#finding) | [Hir10 p. 9](../../literature/pdf/Hir10--arxiv-v2.pdf#page=9) | Proposition 3.1 at the pair \((1,p)\), polynomial only. |
| [Finding](#finding) | [ADRS15 p. 26](../../literature/pdf/ADRS15--arxiv-v5.pdf#page=26) | arXiv:1412.7994v5, Lemma 5.6 and its weight calculation with the intermediate lattice equal to the full lattice. |
| [Finding](#finding) | [Kas07 p. 15](../../literature/pdf/Kas07--arxiv-v1.pdf#page=15) | arXiv:math/0502237v1, Lemma 2.7 setting only. |
| [Finding](#finding) | [Kas07 p. 16](../../literature/pdf/Kas07--arxiv-v1.pdf#page=16) | Leading-degree partition in the proof, for inspiration only. |
| [Finding](#finding) | [Source identifications](../../literature/references.bib) | Edition keys for the sources above and search for Wu’s [2020 lecture notes](https://www.stat.yale.edu/~yw562/teaching/it-stats.pdf#page=39), §§4–5, (4.10), (4.13) and §5.2.1 following (5.4). |
