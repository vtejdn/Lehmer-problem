---
author: Yin
---

# Review of effective isolation for an integer moment deformation

<a id="finding"></a>
## Noisy finite-window positivity implies effective isolation and a bounded-norm return gap

At 2026-12-11T12:27 UTC an agent for Yin independently reviewed the complete argument of G0147 v185, including the finite-window statement with error \(t/32\).
The reviewer had no role in proof development and inspected the revised fixed candidate and its dependencies after independently checking the earlier exact infinite argument.
For \(0<t<1/k(B)\), the terminating search gives the noisy finite-window theorem for every \(L_0\ge1\).
It also gives exact isolation of infinite positive deformations and the stated rational return gap for every \(Q\ge1\).
The explicit smallness condition on \(t\) is necessary for the scope of the finite result.
For example, at \(B=4\) and \(t=2\), the recursion \(a_j=2(A_a(j)-1)\) makes all prescribed positive-index moments zero, represented exactly by Haar measure of mass six.
Yet \(a_1=2\) and \(a_2=10\) violate the two-coordinate test through index two.

For fixed \(B,k\), the assertion about all finite integer lists, positive atomic approximants, \(L_0\ge1\), and \(0<t<1/k\) has an effective expression in the two-sorted first-order language.
A positive circle measure through ordinary index \(kL_0\) can be realized exactly by a finite list using the unitary shift of its Toeplitz Gram space.
This preserves the allowed closed error bound, including the mass error.
If each numeral failed to give a provable implication, completeness would give witnesses to its failure at arbitrarily large numerals.
Compactness with a cutoff constant \(K\) therefore gives one model with \(K\) above every ordinary numeral and one failing finite list through \(KL_0\) with \(0<t<1/K\).
As \(L_0\ge1\), this window contains every ordinary index.
Conjugation averaging preserves the closed error bound, and the mass bound \(B+t+t/32\) bounds each \(b_j\) by \(B+t+t/16\) in absolute value.
The triangular recursion makes \(a_j\) a bounded, hence standard, integer at each ordinary index.
The integer Fourier–Stieltjes decomposition of the resulting ordinary positive transform allows both zero Laurent density and empty torsion support.
Finite Fourier inversion on the standard period realizes the atomic weights in the real algebraic subfield and preserves the exact periodic moments for internal indices by division with remainder.

In the exceptional shadow \(4\delta_{-1}\), the offending block requires a first mismatch \(m\le L_0\) after every ordinary index.
For \(j<m\) the mass and moment errors each contribute at most \(t/16\) to \(2\bigl(\nu(\mathbb T)-(-1)^j\operatorname{Re}\widehat\nu(j)\bigr)\).
The \(L^2(\nu)\) norms of \(v^{m-1}-(-1)^{m-1}\) and \(v+1\) are consequently at most \(\sqrt{t/8}\).
The norm at index \(m\) is at most their sum because multiplication by a circle element preserves absolute value.
Cauchy–Schwarz and the two separate mass and moment errors give \(|b_m-(4+t)(-1)^m|\le\sqrt{\nu(\mathbb T)t/2}+t/16\).
The exact deformation at \(m\) therefore bounds the absolute value of the integer mismatch by an infinitesimal, a contradiction.
Outside this case, \(B\ge5\) gives the lower energy bound \(B/4\), and at \(B=4\) one has \(a_1\ge-3\) since equality at \(-4\) forces the exceptional shadow.
Integrating \(1/(2-2x)\ge1/4+(1+x)/8\) at \(x=\operatorname{Re}v\) gives \(1+(4+a_1)/8\ge1+1/8\).

A first indefinite residual block exists by internal induction, satisfies \(L\le L_0\), and lies above every ordinary index since each available ordinary block represents the Laurent density.
The Toeplitz shift extends isometrically to a unitary of the internal finite-dimensional Gram space, including singular matrices and the zero space.
The residual list represents the block through \(L-1\), and the original positive list approximates \(b_j\) through \(KL_0\), covering \(CL\) for every ordinary \(C\).
Standard parts of the ordinary Fourier coefficients on the circle and its square give positive functionals on trigonometric polynomials, with norms bounded by the standard part of the mass.
Uniform approximation by polynomials with rational complex coefficients identifies all ordinary continuous tests, including cutoffs bounding the internal mass of neighborhoods.
This construction requires no internal name for an arbitrary ordinary continuous function.

The squared-kernel test on the approximating measure differs from \(2A(L)+tL^2-2tH_L\) by at most \(tL^2/32\), since the sum of the absolute coefficients of \(|S_L|^2\) is \(L^2\).
The central third of the sum gives \(L^2 A(L)\ll H_L\).
The weighted kernel divided by \(L^2\) tends uniformly to \(|1-v|^{-2}\) a fixed distance from one.
If \(\lambda(\{1\})=0\), cutoffs away from one give a standard lower bound of \(1+1/8\) for \(2H_L/L^2\), including when the integral diverges.
If \(\lambda(\{1\})>0\), the exact atom makes that ratio infinite.
In particular \(2H_L/L^2\ge17/16\) in the model, which gives \(2H_L-(33/32)L^2\ge H_L/17\) and bounds \(tL^2\) by an ordinary constant.
In the atomic case the first marginal on the slice at one has mass \(b_*\) in both joint measures.
The moment error \(t/32\) vanishes in standard part at each \(hl+r\), and the tests \(v^r y^h\) with \(h=1,2\) give the conditional moments \(m_1=1-u/2\) and \(m_2=1-2u\) for the shadow of the approximating list.
Then \(6-8\operatorname{Re}m_1+2\operatorname{Re}m_2=0\) forces concentration at \(y=1\) and \(tL^2\) infinitesimal.

The series identity through \(CL\) uses only the supplied data, and the coefficients of \((1-(2+t)z+z^2)^{-1}\) through this range increase and are \(O_C(L)\).
The accumulated error in replacing the prescribed \(b_j\) in the convolution by the list's actual moments is \(O_C(tL^2)=O_C(1)\).
Abel summation on those actual moments gives the stated integral of \(\min(L^2,L/|1-v|)\), besides \(O_C(L)\).
Multiplication by \(t\) gives infinitesimal error uniformly on this window in both cases at one.
The centered normalized Fejér kernels have Fourier coefficient absolute sum one, so their integrals under the two measures have the same standard parts.
For each fixed rational \(\epsilon>0\) the gap below one outside the radius \(\epsilon/L\) neighborhood is uniform in the internal length.
For example, writing \(w=v/\zeta\), the geometric sum suffices if \(L|1-w|\ge4\).
For \(\epsilon\le L|1-w|\le4\), the differences \(|1-w^d|\) for \(L/16\le d\le L/8\) are bounded below by \(d|1-w|/2\), by telescoping and the triangle inequality.
Summing \((L-d)|1-w^d|^2\) over these \(d\) gives the gap in \(L^{-2}|S_L(w)|^2\).
The neighborhood mass upper bound from the first marginal then forces each inner neighborhood to carry the full standard part of its atom mass.
The restrictions are disjoint, and moving their moments to the corresponding nodes costs at most \(C\epsilon(B+1)\) plus an infinitesimal, including at zero and at negative indices.
The exact positive finite-list assertion with the proved ordinary numeral \(C\) from v183 holds inside this very model, at the internal length \(L\).
The selected margin gives its strict error \(1/C\) on the required window through \(CL\).
Its conclusion excludes the first indefinite block, so proof enumeration eventually produces a numeral whose assertion is true in the standard model.
In particular an infinite positive definite \(b\) meets the finite hypothesis with zero error at each ordinary length, giving positive semidefiniteness of every ordinary block of \(a\).

For ordinary simultaneous positivity, the bound on \(A_a(j)\) removes an atom at one and gives integrability of \(|1-v|^{-2}\) by Cesàro averaging and Fatou's lemma.
The measure displayed for \(b\) has mass \(B+t\) and the required higher moments by symmetry and the geometric sum formula.
Its mass at one is \(t(1-c)\).
Thus \(B/4\le c\le1\), and equality forces precisely \(4\delta_{-1}\).
Conversely its \(A_a(j)\) is two for odd \(j\) and zero for even \(j\), giving \(b_j=(4+t)(-1)^j\) for every \(t>0\).

For the nonlinear nonreciprocal matched return the positive transform has constant \((\tau+\tau^{-1})/2+q\), and the uncorrected transform has constant \(1+q\) and integer Taylor coefficients.
Their difference is \(tJ/2\), giving the stated deformation with \(B=2(q+1)\).
At \(1/\tau\) the uncorrected denominator vanishes while its numerator equals \((1-1/\tau)(1-\tau)\ne0\), excluding the exceptional sequence.
The other sign has a root above the seed by the sign at that seed, and the sole exceptional seed types are covered by their direct factorizations.
The inequality \(t=(\tau-1)^2/\tau\ge1/k\) gives the stated lower bound and allows the smaller rational gap \(1/k\).
Taking the finite minimum with \(1/4\) covers both signs without a degree restriction.
The checked claim is termination and correctness of the algorithm at each finite budget.
It supplies neither numerical threshold evaluations nor a uniform gap over unbounded norms.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Isolation and bounded-norm returns](../../claims/Yin_C_G0147_v185.md#isolation) | Small positive parameter, finite data with closed \(t/32\) tolerance through \(k(B)L_0\), all short-block lengths, arbitrary infinite sequences, exceptional input and both signs at delay one. |
| [Finding](#finding) | [Proof search and limiting measure](../../claims/Yin_C_G0147_v185.md#search) | Finite-list coding, exact replacement of an ordinary measure, single counterexample, standard-part transform, algebraic torsion weights, noisy saturation and the explicit energy margin. |
| [Finding](#finding) | [First indefinite residual block](../../claims/Yin_C_G0147_v185.md#block) | Internal lengths, availability of all fixed multiples, continuous tests, the \(tL^2/32\) loss, absorption in both cases at one and the joint fourth moment. |
| [Finding](#finding) | [Long windows and torsion removal](../../claims/Yin_C_G0147_v185.md#extension) | Truncated coefficient argument, convolution noise, localization at scale \(1/L\), strict error after torsion removal, finite-list theorem in the countermodel and infinite positivity. |
| [Finding](#finding) | [Classification and signed returns](../../claims/Yin_C_G0147_v185.md#conclusion) | Integrability, sign of the atom, equality case, matched pole, opposite sign, exceptional seed types and computable rational gap. |
| [Finding](#finding) | [Two-sorted proof search](../../claims/Yin_C_G0147_v183.md#search) | Recursive theory, provable positive finite-list assertion at a standard numeral and validity in its Henkin models. |
| [Finding](#finding) | [Positive moment description](../../claims/Yin_C_G0147_v183.md#form) | Strict error \(1/C\), mass budget, sufficient window and positive definite conclusion on the full shorter block. |
| [Finding](#finding) | [Compactness and completeness](../literature/Mar10/Yin_U001.md#logic) | First-order many-sorted context, nonprovability and finite satisfiability at statement and application scope. |
| [Finding](#finding) | [Circle decomposition](../../claims/Yin_C_G0147_v160.md#parametrization) | Singleton terms, finite periodic terms, separate positivity and the arbitrary moment transform specialization. |
| [Finding](#finding) | [Integer Fourier–Stieltjes representation](../literature/San20/Yin_U001.md#fourier-stieltjes) | Discrete cyclic group representation at statement and application scope. |
| [Finding](#finding) | [Finite Toeplitz shift](../../claims/Yin_C_G0147_v173.md#threshold) | Finite Gram realization and positive atomic lists for singular or nonsingular Toeplitz prefixes. |
| [Finding](#finding) | [Kernel bounds](../../claims/Yin_C_G0147_v161.md#prefix) | Joint moments at one, Abel convolution, and separation of atom neighborhoods on the inverse-length scale. |
| [Finding](#finding) | [Positive return transform](../../claims/Yin_C_G0147_v157.md#density) | Single-input formula, absolute-norm normalization and integer germ at delay one. |
| [Finding](#finding) | [Single-input pole removal](../../claims/Yin_C_G0147_v155.md#measure) | Matched sign, Herglotz positivity and cancellation at the reciprocal exterior root. |
| [Finding](#finding) | [Root and sign comparison](../../claims/Yin_C_G0147_v76.md#completion) | General nonlinear sign argument, positive exterior root, integer seeds and reciprocal quadratics. |
| [Finding](#finding) | [Bounded-norm return gap](../../claims/Yin_C_G0147_v174.md#gap) | Scope of the earlier existence theorem at delay one. |
