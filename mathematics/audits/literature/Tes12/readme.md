# Gerald Teschl, Ordinary Differential Equations and Dynamical Systems

<a id="overview"></a>
## Unaudited discovery overview

Tes12 identifies the [2012 AMS book](https://doi.org/10.1090/gsm/140), *Graduate Studies in Mathematics* 140.
The [local text](../../../literature/pdf/Tes12--prelim.pdf#page=1) is the author’s publicly available preliminary version with an April 2012 preface.
All page and equation references below refer to that version.
The published volume was not compared.
The title page requires written permission from the author and the AMS for changes or reposting.
In the [preface, pp. xii–xiii](../../../literature/pdf/Tes12--prelim.pdf#page=9), Teschl asks readers to link to the [author’s book page](https://www.mat.univie.ac.at/~gerald/ftp/book-ode/).

The [opening example](../../../literature/pdf/Tes12--prelim.pdf#page=14) uses Newton’s equations for a particle to introduce ordinary differential equations.
The following guide draws on the preface and the [searchable contents](../../../literature/contents/Tes12--prelim.md).
Part 1 treats existence and uniqueness, linear systems, complex differential equations and Sturm–Liouville problems.
Part 2 studies flows, invariant sets and stability, including the Poincaré map and the Hartman–Grobman theorem.
Part 3 turns to iterated maps, periodic solutions and chaos, including homoclinic orbits and Melnikov’s method.
For the discrete exponential dichotomy, see the [forward and backward estimates for matrix powers](#dichotomy) used in §10.4 to control a fixed point iteration.

<a id="dichotomy"></a>
## Yin’s attribution for the discrete exponential dichotomy

At 2026-12-26T09:16 UTC, a Codex agent for Sheng Yin checked the following passages on rendered pages of the retained 364-page preliminary version.
Its SHA-256 digest is `362433156525216abf596c17ce843204510e96d57afa4284a37c7aa5a9ffc36e`.

In §3.8, [Theorem 3.32](../../../literature/pdf/Tes12--prelim.pdf#page=118) (p. 107, PDF p. 118) gives the Jordan form of an arbitrary square matrix over \(\mathbb C\).
[Equation (3.204) and the paragraph following it](../../../literature/pdf/Tes12--prelim.pdf#page=120) (p. 109, PDF p. 120) split the space into \(E^+(A),E^-(A),E^0(A)\) for \(|\lambda|<1\), \(|\lambda|>1\) and \(|\lambda|=1\), respectively.
The summand for an eigenvalue \(\lambda\) of algebraic multiplicity \(a\) is \(\ker((A-\lambda I)^a)\), so the splitting includes nontrivial Jordan blocks.
The projection onto each subspace has the direct sum of the other two as its kernel.

For an invertible real matrix \(A\) with spectrum disjoint from the unit circle, take \(f(x)=Ax\) in [§10.4, (10.30)](../../../literature/pdf/Tes12--prelim.pdf#page=297) (p. 286, PDF p. 297).
The origin is a [hyperbolic fixed point](../../../literature/pdf/Tes12--prelim.pdf#page=295) (p. 284, PDF p. 295).
Here \(E^0(A)=0\), so the two remaining projections sum to the identity.
Their ranges and kernels are invariant under \(A\), so the projections commute with \(A\).
They preserve real vectors because each subspace is closed under complex conjugation.

The [paragraph before (10.35)](../../../literature/pdf/Tes12--prelim.pdf#page=298) (p. 287, PDF p. 298) uses \(P^+\) for the stable projection and \(P^-\) for the unstable projection.
On [p. 288, PDF p. 299](../../../literature/pdf/Tes12--prelim.pdf#page=299), the text before (10.37) sets \(P(k)=P^+\) for \(k>0\) and \(P(k)=-P^-\) for \(k\le0\).
With \(k=m-j\), (10.39) bounds \(\|A^kP(k)\|\) by \(C\alpha^{|k|}\) with \(\alpha<1\).
Thus \(k=t\) and \(k=-t\) for \(t>0\) give exponential decay of \(A^tP^+\) and \(A^{-t}P^-\), respectively.
The minus sign disappears in the norm.
Enlarging the constant covers both projections at \(t=0\) and the passage to the induced infinity norm by finite-dimensional norm equivalence.

This comparison addresses the attribution requested in [R2139](../../reviews/Yin_R_G2139_v1.md#finding).
[C933 v123](../../../claims/Yin_C_G0933_v123.md#dichotomy) proves the estimates directly for its recurrence matrix, with \(\Pi_{\mathrm s}=P^+\) and \(\Pi_{\mathrm u}=P^-\).
Its binomial argument allows every \(\theta_Q\) with \(\max_i\min(|\rho_i|,|\rho_i|^{-1})<\theta_Q<1\) for the roots \(\rho_i\) of \(Q\).
The estimate from the two endpoints in (7) is also local to C933.
The attribution uses the linear estimate (10.39) and excludes the rate condition printed with the nonlinear estimate (10.41).
The inspection was confined to source identification, statements and their applicability, without a proof audit or independent review of C933.
