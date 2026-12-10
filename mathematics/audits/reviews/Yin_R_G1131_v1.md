---
author: Yin
---

# Review of discriminant ratios on cyclotomic and reciprocal power windows

<a id="finding"></a>
## The cyclotomic traces and the reciprocal polygon estimates hold throughout their respective windows

At 2026-12-10T08:58 UTC, a reviewer outside the proof development independently checked both sections of the fixed [discriminant-ratio construction](../../claims/Yin_C_G0910_v2.md#cyclotomic) for Yin.
The reviewer received the fixed text, its cited interfaces and the questions to check, with no development discussion or earlier finding on this construction.
The two examples establish the stated conclusions for each fixed \(0<u<v\) and prime \(p\).

**Cyclotomic orders and traces.**
Every prime \(\ell\mid r\) exceeds both \(pvN\) and \(p\), so it divides none of \(a,ap,k\) for \(a\in J_N\) and \(1\le |k|\le pvN\).
Consequently \(b=a,ap\) permutes the primitive \(r\)-th roots by exponentiation, and its inverse exponent modulo \(r\) expresses \(\zeta_r\) as a power of \(\zeta_r^b\).
This proves equality of the orders as well as equality of the full powered polynomials, and powering once more by \(p\) makes the mixed resultant zero.
For \(d=\varphi(r)\), the cited cyclotomic formula gives \(\lvert\operatorname{disc}\Phi_r\rvert^{1/d}=r\prod_{\ell\mid r}\ell^{-1/(\ell-1)}\).
Since \(\varphi(r)/r=\prod_{\ell\mid r}(1-1/\ell)\), the factor contributed by each prime to \(\delta(\Phi_r)\) is \((1-1/\ell)\ell^{1/(\ell-1)}\).
Its logarithm is \((\log\ell-1)/\ell+O((\log\ell)/\ell^2)\), hence exceeds \(1/\ell\) for all sufficiently large \(\ell\).
The sum of prime reciprocals diverges after every finite cutoff, since convergence would bound the finite Euler products \(\prod_{\ell\le h}(1-1/\ell)^{-1}\), each at least \(\sum_{n\le h}1/n\).
Thus a finite squarefree product reaches \(\log\delta(\Phi_r)\ge\log N\) for each \(N\).
For \(m=kb\), Möbius inversion gives the trace \(\sum_{h\mid r,\;h\mid m}h\mu(r/h)=\mu(r)\).
Squarefreeness gives its absolute value one, and \(d\ge\delta(\Phi_r)\ge N\) follows from the nonzero integral discriminant.
Hence the normalized traces tend to zero, uniformly over the stated \(b\) for each fixed nonzero frequency, which gives weak angular convergence by trigonometric approximation.
If \(s_N=o(|J_N|)\) terms are deleted, the mean with the original denominator is exactly \(N(1-s_N/|J_N|)\) once the interval is nonempty.
All these starting points have logarithmic Mahler measure zero.

**Regular polygons and their discriminants.**
Conjugation changes \(\tau\) to \(-\tau\), and inversion changes \((\sigma,\tau)\) to \((-\sigma,-\tau)\).
The \(2q\) exterior roots have log modulus \(1/(2Nq)\), so the full list powered by \(a\) has positive logarithmic mass \(a/N\).
For \(a\in J_N\) and \(b=a,ap\), coprimality with \(q\) makes exponentiation bijective on each polygon onto the roots of \(X^q-w_j^b\).
A regular \(q\)-gon has at most one point of counting error on any arc, since the count is an integer lattice count on an interval of the corresponding length.
Two parameters of the same radius have distance \(2e^{\sigma b/(2N)}|\sin(b/(2N^2))|\), between positive multiples of \(N^{-1}\) uniformly for \(u<b/N<pv\) and large \(N\).
The four cross-radius distances lie between the radial gap \(e^{u/2}-e^{-u/2}\) and \(2e^{pv/2}\).
In particular the four powered blocks are pairwise disjoint.
The derivative of \(X^q-x\) gives absolute discriminant \(q^q|x|^{q-1}\), and evaluation on the \(q\) roots gives the block resultant \((x-y)^q\).
The four internal discriminants multiply to \(q^{4q}\), since \(\prod_j|w_j^b|=1\).
Taking the \(4q\)-th root after including the squared resultants gives the factor \(q\prod_{j<k}|w_j^b-w_k^b|^{1/2}\) in (2).
The two small distances therefore give \(\delta(F_b)\asymp_{p,u,v} N\) and \(\lvert\operatorname{disc}F_b\rvert^{1/d}\asymp_{p,u,v}q/N\), uniformly over both powers and all \(a\in J_N\).
Choosing \(q/N\) sufficiently large makes the latter exceed one everywhere.

**Mixed resultant and perturbation.**
For each of the \(q\) roots with \(z^q=w_j^a\), evaluation gives \(F_a(z^p)=\prod_k(w_j^{ap}-w_k^a)\).
The \(1/(4q)\)-th power of the absolute product therefore includes each of the sixteen mixed distances to the power \(1/4\).
They are bounded above by \(2e^{pv/2}\) and below by the minimum of \(|e^{\sigma px/2}-e^{\sigma' x/2}|\) on the compact set of both signs and \(x\in[u,v]\).
This minimum is positive because \(\sigma p\ne\sigma'\) and \(u>0\).
Thus the normalized mixed product is bounded above and below by positive constants depending only on \(p,u,v\), while \(B_p(a)\asymp_{p,u,v}N\).
The geometric mean of the two discriminant ratios is precisely the factor multiplying the bounded mass-dependent prefactor in the cited two-block inequality.

The exterior conjugate pairs admit \(q\) independent angle variables \(\theta_i\), with exterior arguments \(\pm\theta_i\).
There are no real exterior roots at the unperturbed angles, since \(w_{+,\tau}\) is nonreal.
Distinct exterior roots can acquire a root-of-unity quotient only on hyperplanes \(\pm\theta_i\pm\theta_j\in2\pi\mathbb Q\) for \(i\ne j\), or \(2\theta_i\in2\pi\mathbb Q\).
These are countably many proper hyperplanes, whose union has measure zero in every neighborhood.
Inverting the exterior roots preserves this exclusion for all interior pairs, and a pair of different radii never has a root-of-unity quotient.
The perturbed list retains conjugation symmetry, inversion symmetry and the original logarithmic mass, and its roots stay distinct under every positive power.
For fixed \(N,q\) the finitely many normalized discriminants and mixed products in the window are positive and continuous, so a common neighborhood preserves them all within a factor of two, independently of its radius.
The neighborhood can also enforce movement below \(1/q\) radians at every indicated power.
Expanding and contracting an arc by that amount at each endpoint adds \(O(1/q)\) to its normalized length, giving discrepancy \(O(1/q)\) for the perturbed lists.
The resulting comparison concerns archimedean lists, while the integral example is torsion.
The upper moment estimate for positive-measure nontorsion algebraic units remains open.

The cyclotomic discriminant and irreducibility enter at the statement level recorded in Bell's source unit.
The review checks their applicability and the two-block normalization, without a new audit of Bell's references or of the other sections of the two-block claim.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Cyclotomic orders](../../claims/Yin_C_G0910_v2.md#cyclotomic) | Complete statement and argument for the orders, discriminants, traces, deletion and the prescribed exponent interval. |
| [Finding](#finding) | [Reciprocal polygons](../../claims/Yin_C_G0910_v2.md#polygons) | Complete statement and argument for the mass, discrepancy, discriminants, mixed resultant and all-powers distinctness after perturbation. |
| [Finding](#finding) | [Cyclotomic discriminant](../literature/Bel17/Yin_U002.md#bel17-u002) | Applicability of the recorded degree, irreducibility, power basis and discriminant to the squarefree conductors. |
| [Finding](#finding) | [Two-block comparison](../../claims/Yin_C_G0911_v3.md#critical-index) | Identification of the paired discriminant observable and the normalized mixed resultant in the upper bound. |
