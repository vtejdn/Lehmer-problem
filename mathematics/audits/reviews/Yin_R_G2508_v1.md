---
author: Yin
---

# Exact realization from exterior rounding errors at the quadratic endpoint

<a id="finding"></a>
## Independent finding on C909 v16

At 2026-12-28T12:37 UTC I found the full argument of [C909 v16](../../claims/Yin_C_G0909_v16.md#statement) valid for each fixed nonempty finite conjugation-invariant exterior multiset.
Exact realization, square summability and the joint bounds in (1) are equivalent, with either convention for measuring the absolute errors.
The constants can depend on the entire list, so this gives no uniform Lehmer gap.

I reviewed the file before assessment, SHA-256 `D2C0563B16C136F8D023088951B3A7393416741F5A702A56664D42A9D451D4EC`, as an isolated Codex agent for Sheng Yin with no role in developing or repairing the proof.
I formed and reported my initial findings from the candidate and the necessary mathematical passages with assessment histories withheld.
The older mathematical texts themselves flag the correction to the singleton converse.
I then checked the input decisions, review bindings, recorded source evidence and the opening comparison.
I received no development dialogue, defense or prior verdict on the candidate.

### Quantifiers and selection

Conjugation makes the rounded coordinates real, and the divisor coefficient of dilation \(a\) in \(JK=KJ\) is \(a^{-1}\sum_{d\mid a}\mu_{\rm M}(d)=\mathbf1_{a=1}\).
Degree by degree, canceling the next coefficient of an integral series with constant term one gives integral Euler exponents, also when a negative exponent is needed.
Applied to a reversed realization, reflection then bounds the nearest integer residuals by its degree times \(\tau(j)/j\), including ties.
This majorant is square summable by \(\tau(j)\ll j^{1/4}\).
Conversely the formal Euler product for the prescribed \(k\) has integral coefficients and logarithm with coefficients \(-(Jk)_j=h_j-r_j\), without an assumption of convergence.

Omitting the reflected terms perturbs the absolute errors by a sequence in \(\ell^2\), so the two prefix Euclidean norms differ by \(O_\Lambda(1)\) and the two upper limits of absolute errors agree.
The scale \(\sqrt{\log N}/L_N^{5/2}\) tends to infinity, so the little-oh estimate transfers in either direction and square summability implies (1).
For a singleton \(\lambda>1\), monic realization forces integrality and the minimum polynomial supplies the converse when all other conjugates have modulus at most one.
A circle conjugate forces reciprocity by irreducibility and occurs in a nonreal pair, giving exactly the Salem alternative to the strict Pisot condition.

The first \(N\) input coordinates suffice for the required rows of \(J\).
The full Gram bound gives the factor \(L_N^2\) in \(U\), while at each \(l\le N\) the cutoff at \(l\) includes \(j=l\) and dominates \((j/l)^2\) for \(j\le l\).
This gives just \(L_N\) in \(W\), including the trivial case of zero input.
Thus \(UWL_N^2\ll L_N^5(1+S_N)^2=o(\log N)\).
All tested windows lie below \(N\) eventually.
Each exceptional index excludes \(O(1+\log Y)=O(L_N)\) dyadic choices, so \(O(UL_N^2)=o(\log N)\) choices are lost.
For fixed \(j\), summing \(j/n\) over dyadic \(n>j/2\) costs at most four.
Averaging over the surviving choices, including the summable \(1/n\) term, proves (3) for every sufficiently large \(N\).

The Hankel matrix uses precisely the integral prefix through \(2n-1\).
Here \(E_n/n\to0\) and \(n\to\infty\), so the simultaneous thresholds of v15 apply even with large fixed \(\mu\).
In particular \((R+1)/n\ll_\Lambda\xi\) gives the claimed \(O_\Lambda(\xi)\) localization by exponential decay.
The circles count occurrences with multiplicity.
In the fixed disks the function \(-\log|z|\) is Lipschitz and bounded below by a positive constant.
The reserved zeros therefore account for \(\mu+O_\Lambda(\xi)\), and a further zero in those disks would exceed the joint measure bound.
Conjugation preserves this entire reserved multiset.

### The two residual estimates

Removing the common monomial and reversing the second lattice preserve all Gram entries.
For \(A=P,Q\) there are \(n-R\) full shifts, with coefficient length \(L_A=n-R+\deg A\).
Their two squared covolumes are positive integers with product at most \(\exp(2n\mu+E_n)\) by the lattice inequality and the integral graph determinant.
Thus each log determinant and its nonnegative excess are \(O_\Lambda(n)\).
Since \(R=o(n)\), eventually \(51200\deg A\le L_A\le n\le T\).
Reflection of the inverse roots conjugates the reflected root list in v207, preserving its sums for real polynomials.
The constant polynomial contributes zero.
Applying the estimate separately and squaring the difference gives (5) uniformly in \(T\), with no dependence on \(T/n\).

In \(u_j-c_j\) each exterior base contributes \(r_j(x)\) for \(P\) and its negative for \(Q\).
Subtracting from \(r_j\) yields precisely the signs of \(g_j+s_j\).
All remaining exterior depths together, counted before signing, sum to \(\delta=O_\Lambda(\xi)\) by the constant-term root formula.
Thus the pointwise estimate of v104 applies eventually with \(0<\delta<1\) and conjugation-invariant weights of modulus one whenever some base survives.
An empty or fully canceled sum satisfies (6) directly.
No first-crossing restriction on the terminal index is needed.

### Prediction up to a possible first discrepancy

Write \(v_j\) for the unreflected part of \(j g_j\).
The discarded powers have uniformly bounded square norm by geometric decay.
The forward recurrence bounds \(v_T\) by a constant times the maximum modulus \(M_T\) of its previous \(q\) terms.
In the reversed recurrence the numerator coefficients cost \(O_\Lambda(M_T)\) and the denominator on radius \(\rho=1+\kappa/2\) has modulus at least \((1-\rho/(1+\kappa))^q\).
Consequently \(|v_j|\ll_\Lambda M_T\rho^{-(T-1-j)}\) for \(1\le j<T\), including coincident bases without a separation constant.
Summation and \(M_T\le T\max_{T-q\le j<T}|g_j|+O_\Lambda(1)\) prove (8).

Assume agreement only through \(T-1\), where \(n\le T\le N\).
Dividing (5) by \(T^2\) gives \(B_T(c)^2\ll_\Lambda n/T\), while \(B_T(h)^2\le W\).
For \(T-q\le j<T\), the weights \(j/T\ge1/2\) give \(|h_j|+|c_j|\le2(B_T(h)+B_T(c))\) and \(B_j(s)\le2 B_T(s)\).
With \(Z=B_T(s)\), (6) bounds \(s\) on this window including \(T\) by \(O_\Lambda(\xi+\sqrt{\xi}Z)\).
Using \(g+s=h+c\) strictly before \(T\) in (8) and then taking norms gives \(Z\ll_\Lambda\sqrt W+\sqrt{\xi}Z\).
Absorption is uniform in \(T\) since the list is fixed.
It gives \(|s_j|\ll_\Lambda\sqrt{\xi W}\) on the window and \(M_T\ll_\Lambda T\sqrt W\).

The recurrence cancels \(\sum_i a_i v_{T-i}\) exactly.
After division by \(T\), restoring the reflected terms costs \(O_\Lambda(1/T)\) and dropping the factors \(1-i/T\) costs \(O_\Lambda(\sqrt W/T)\).
Both costs and \(2d/(T-q)\) are absorbed by \(O_\Lambda(\sqrt{\xi W})\), since \(W\ge1\) and \(1/n\le\xi\to0\).
The bound \(\xi WL_N^2=o(1)\) now gives (7).
For \(n\le j\le T/2\) the same reasoning with terminal index \(j\) controls \(s_j\) using only earlier agreement.
The backward bound gives \(|g_j|\ll_\Lambda (T\sqrt W/j)\rho^{1-T/2}+1/j\), also \(O_\Lambda(\sqrt{\xi W})\).
This proves (9) with the needed uniformity, without imposing any hypothesis on \(h_T\).

### Integrality and stabilization

At a first discrepancy \(T\le N\), the order in (4) gives \(T\ge n\).
Both series have constant term one, so division and then taking a formal logarithm preserve the first difference coefficient.
It is the nonzero integer \(h_T-e_T\).
Since \(a_0=1\), replacing \(e\) by \(h\) in (7) adds exactly this integer.
The sum of the absolute coefficients of \(A\) is at most \(C+o(1)\), where \(C=\prod_{\lambda\in\Lambda}(1+|\lambda|)^2\), because the reserved inverse zeros converge with multiplicity.
For \(T\le nY\) the entire window lies in (3), contradicting (10).

For \(T>nY\) and \(T-q\le j\le T\), divisors \(2\le a\le Y/2\) give \(n\le j/a\le T/2\).
Their contribution is \(O_\Lambda(\sqrt{\xi W}\log Y)=o(1)\).
Larger divisors have distinct quotients and \(\sum_{a>Y/2}a^{-2}\ll1/Y\), so their cost is \(O(\sqrt{U/Y})=o(1)\).
The strict upper limit in (1) supplies a fixed \(\eta>0\) with \(|\epsilon_j|\le C^{-1}-\eta\) throughout the window eventually.
Hence the left side of (10) would be at most \(1-C\eta+o(1)\), a contradiction.

Agreement holds for every sufficiently large \(N\) with one common formal series.
For successive cutoffs the cross difference has order at least \(N+1\) and degree below \(N\), so the ratios stabilize identically.
The bound on \(U\) implies \(|h_j|\ll_\Lambda\sqrt{\log(3+j)}\), sufficient for holomorphy of the exponent in the open disk.
Multiplying the analytic germ identity by \(Q\) extends it throughout that disk, where coprimality excludes denominator zeros.
The exponential never vanishes there, and reversal of \(P\) gives the exact monic realization.
For a nonrealizable list with \(\epsilon_j\to0\), the strict upper limit holds automatically, so failure of the little-oh estimate gives the asserted positive upper limit of the nonnegative normalized sums.

### Source evidence and limits

I found no unresolved source issue in the stated uses.
The mathematical bodies through one final newline before assessment history match the reviewed digests for C909 v9, v14 and v15, C933 v207 and C917 v104.
I checked the current C909 v8 definitions and arithmetic directly and used the corrected singleton argument in v9.
I accepted the recorded source inspections at statement and applicability depth, including the sawtooth specialization of LR17b, Theorem 5, and the fixed modulus one in Wil74, Theorem 1.
The determinant bound uses a smooth positive weight with mean-zero logarithm at each fixed prefix, and the disk comparison in v15 is strict and counts multiplicities.
The definitions in DP55 and Smy08 agree with the singleton classification, with Smy15, Lemma 1 checked in the earlier singleton reviews.
I did not re-audit the original external proofs, every transitive project argument or the history of development.
The finite tests and Task references serve only to locate the question.
This review makes no assessment or Task completion decision.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Opening comparison](../../claims/Yin_C_G0909_v16.md#origin) | Finite recovery, exceptional intervals and the two continuation estimates. |
| [Finding](#finding) | [Criterion](../../claims/Yin_C_G0909_v16.md#statement) | All three conditions, domain, multiplicities, rounding, distances, singleton classification and fixed-list quantifiers. |
| [Finding](#finding) | [Selection](../../claims/Yin_C_G0909_v16.md#selection) | Prefix bounds, all large cutoffs, dyadic exclusions, (2)–(4) and conjugation of the reserved zeros. |
| [Finding](#finding) | [Power sums](../../claims/Yin_C_G0909_v16.md#comparison) | Signs, both kernel volumes, lengths, reflected lists, unsigned depth and (5)–(6). |
| [Finding](#finding) | [Prediction](../../claims/Yin_C_G0909_v16.md#extension) | Forward and backward recurrences, absorption, agreement strictly before the terminal index and uniformity of (7)–(9). |
| [Finding](#finding) | [First discrepancy](../../claims/Yin_C_G0909_v16.md#integer) | Integral coefficient, (10), both windows, proper divisors and the strict upper limit. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0909_v16.md#stability) | Successive cutoffs, analytic identity, exact exterior multiplicities and the quantitative contrapositive. |
| [Finding](#finding) | [Exterior data](../../claims/Yin_C_G0909_v8.md#test) | Multiset domain and coordinates including ties, excluding the superseded singleton converse. |
| [Finding](#finding) | [Arithmetic](../../claims/Yin_C_G0909_v8.md#arithmetic) | Integral Euler exponents, divisor majorant and formal identity at zero. |
| [Finding](#finding) | [Singleton](../../claims/Yin_C_G0909_v9.md#criterion) | Algebraic integrality, minimum polynomial, circle pair and the two classes. |
| [Finding](#finding) | [Unrestricted divisor bound](../../claims/Yin_C_G0909_v9.md#arrangement) | Full Gram entries and the squared iterated logarithm for the first N columns. |
| [Finding](#finding) | [Absolute errors](../../claims/Yin_C_G0909_v9.md#equivalence) | Distance change from omitting reflected powers. |
| [Finding](#finding) | [Integral graph](../../claims/Yin_C_G0909_v14.md#volume) | Prefix and determinant upper bound with the actual factor of two. |
| [Finding](#finding) | [Reduced ratio](../../claims/Yin_C_G0909_v14.md#recovery) | Rank deficiency, primitive pair, kernel dimension and contact order. |
| [Finding](#finding) | [Kernel lattices](../../claims/Yin_C_G0909_v14.md#measures) | Both shift bases, reversal and the product inequality in (7)–(8). |
| [Finding](#finding) | [Rank convention](../../claims/Yin_C_G0909_v15.md#threshold) | Hankel indices, prefix energy and domain of (1). |
| [Finding](#finding) | [Singular values](../../claims/Yin_C_G0909_v15.md#singular) | Exceptional subspace, graph determinant and positive tail product. |
| [Finding](#finding) | [Linear bound](../../claims/Yin_C_G0909_v15.md#linear) | Arbitrary integral prefixes at fixed exterior data, simultaneous thresholds, degrees, root counts and both measures. |
| [Finding](#finding) | [Localized divisor bound](../../claims/Yin_C_G0909_v15.md#local) | Uniform estimate (8) on finite support and its application at each shorter cutoff. |
| [Finding](#finding) | [Sharpness](../../claims/Yin_C_G0909_v15.md#sharp) | Unbounded localized energy for one square summable unrestricted input only. |
| [Finding](#finding) | [Reflected sums](../../claims/Yin_C_G0933_v207.md#statement) | Full shift determinant, excess, inverse roots, arbitrary longer lengths and the constant case. |
| [Finding](#finding) | [Displacements](../../claims/Yin_C_G0933_v207.md#move) | Applicability without reciprocal pairs and control of the total displacement. |
| [Finding](#finding) | [Poisson sums](../../claims/Yin_C_G0933_v207.md#sum) | Uniform upper bound in the longer length from smoothing at its reciprocal scale. |
| [Finding](#finding) | [Weights](../../claims/Yin_C_G0917_v104.md#scale) | Occurrence weights, conjugation, survival and unsigned depth. |
| [Finding](#finding) | [Pointwise estimate](../../claims/Yin_C_G0917_v104.md#multiplier) | Equation (4) for all terminal indices and the squared weights on earlier indices. |
| [Finding](#finding) | [Euler recursion](../../claims/Yin_C_G0147_v180.md#last) | Leading coefficient cancellation and inversion for integral units. |
| [Finding](#finding) | [Finite Gram estimate](../../claims/Yin_C_G0926_v12.md#analytic-factor) | Recorded Simon theorem, fixed smooth log weight and monotonicity of finite determinants. |
| [Finding](#finding) | [Pisot definition](../literature/DP55/Yin_U002.md#least-limit) | Strict disk condition and algebraic integrality, including degree one. |
| [Finding](#finding) | [Salem definition](../literature/Smy08/Yin_U003.md#smy08-salem-number) | Reciprocal pair and the remaining circle conjugates. |
| [Finding](#finding) | [Measure](../literature/Den09/Yin_U001.md#mahler-measure) | One-variable total logarithm, constant-term formula by reversal and boundary roots. |
| [Finding](#finding) | [Gram matrix](../literature/LR17b/Yin_U001.md#lr17b-u001) | Theorem 5 at distinct positive dilations for the unrestricted divisor norm. |
| [Finding](#finding) | [Prime product](../literature/Wil74/Yin_U001.md#prime-product) | Theorem 1 at fixed modulus one for the local estimate. |
| [Finding](#finding) | [Disk comparison](../literature/Sha23/Yin_U001.md#rouche-disk) | Strict boundary inequality and multiplicity for the root estimate. |
| [Finding](#finding) | [R1484](Yin_R_G1484_v1.md#finding) | Scope of the multiset argument and the earlier singleton defect. |
| [Finding](#finding) | [R1485](Yin_R_G1485_v1.md#finding) | Corrected singleton interface, Smy15 and unrestricted Gram specialization. |
| [Finding](#finding) | [R2504](Yin_R_G2504_v1.md#finding) | Full shifts, determinant bound and both kernels. |
| [Finding](#finding) | [R2506](Yin_R_G2506_v1.md#finding) | Linear rank and localization, cutoff norm and unrestricted examples. |
| [Finding](#finding) | [R2505](Yin_R_G2505_v1.md#finding) | Reflected sums without a reciprocity or separation condition. |
| [Finding](#finding) | [R1686](Yin_R_G1686_v1.md#finding) | Absolute pointwise estimate for signed weighted exterior lists. |
| [Finding](#finding) | [Finite tests](../../strategies/Yin_S_G0045.md#prefix) | Exterior data and the quadratic endpoint question only. |
| [Finding](#finding) | [Individual continuation](../../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) | Identity of the cited continuation only. |
| [Finding](#finding) | [Common question](../../tasks/Yin_T_G0002_v1.md#contract) | Measure convention and distinction between exact realization and a uniform gap. |
