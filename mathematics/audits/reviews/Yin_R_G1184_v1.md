---
author: Yin
---

# Simultaneous separation of the signed sums in the rational power model

On 2026-12-10T13:29 UTC an agent outside the development of G0916 physical version 5 independently reviewed all five sections and their cited interfaces.
The reviewer received the fixed proof and the requested scope without development dialogue, author explanations or an earlier finding on this version.
The reviewer contributed to the earlier circle-root realization in G0921 physical version 1 and knew the earlier prime-row method.
The new packing construction, coefficient jet, single-prime denominator and simultaneous power estimates were reviewed separately from that prior work.

<a id="finding"></a>
## The same rational seed realizes the prescribed jet, separations and angular costs

The construction gives all stated conclusions for arbitrary finite stage parameters \(B_j,s_j,H_j\) in their specified domains.
The approximation has exactly the required zero coefficients and a single reciprocal pair off the circle.
Its primitive integral normalization introduces a positive logarithmic cost at three.

**The detecting rows.**
For a prime \(\ell\), evaluation on the binomial logs gives \(D_\ell G=-b_\ell/2\): the \(b_1\) contributions to the two Fourier observations cancel and no other index except \(\ell\) divides \(\ell\).
A periodic summand at a prime \(q\) has Fourier support on multiples of \(q\), so loses both observations when \(\ell\ne q\).
The constant has the same property.
Each row has \(L^1\) norm at most \(1+1/\ell\le2\), and the disjoint \(\ell\)-frequencies and square-summable shared-frequency weights yield (2).
After deleting at most \(s_j\) primes there are at least \(16384(H_j+1)^2\) rows of magnitude at least \(1/8\), even after an arbitrary signed correction and the prescribed periodic profiles.
If the discarded tail had mass below \(1/64\), each truncated row would have magnitude greater than \(1/16\).
Equation (2) would then give squared norm greater than \(16(H_j+1)^2\), while the truncation has norm at most \(H_j\).
Without truncation (2) even gives norm at least \(8(H_j+1)\) when finite, sufficient for the claimed lower bound.

**Frequencies for every permitted latest-stage vector.**
There are finitely many vectors of integer coefficients with \(\sum a|h_a|\le B\).
The zero mean and the norm lower bound \(A/\sqrt2\) ensure that the continuous real \(U_h\) crosses at least one of the two signed quarters, with an open arc on which the required strict error holds.
Approximating each regular-grid angle arbitrarily closely by a rational angle with its own large prime denominator is compatible with placing a nonzero residue in each of the finitely many arcs.
The exact grid has zero cosines on average at each \(1\le n\le K\); the sum of errors is bounded by the maximum angular perturbation times \(\sum_{n\le K}n\).
At multiples of \(k_0=\prod m_b\) all cosine values are exactly one.
The invertible numerators \(t_b\bmod m_b\) allow independent choices of the residues for each \(h\).
The accepted prime-count theorem supplies arbitrarily many primes in the resulting fixed reduced class, with thresholds allowed to depend on the stage.
Riemann–Lebesgue controls every earlier \(D_\ell f_{i,a}\) above some prime threshold since there are only finitely many earlier indices and \(a\le B\).
An absolute enlargement of the threshold for the current first-frequency term is legitimate: the later bound on \(\|f_j\|_1\) is independent of the primes and of all stage parameters.

The translated Fejér average is a real even centered log target with norm at most \(2A\).
Its positive Fourier coefficient at \(n\) is exactly \(-A(1-n/N)_+ C_n\).
The selected set of target frequencies is finite and disjoint from \(1,\ldots,K\), so the requested accuracy survives the modification of those low modes.
The positive old low modes have total magnitude at most \(A\), and the new low modes have squared sum at most \(\cosh(1)^2\zeta(2)\), since \(K\eta\le1\).
Including both signs retains an absolute quadratic bound on the change and an absolute first-moment bound on the result.

**The prescribed jet and the rational approximation.**
The real outer exponential has boundary log equal to the target by its real even Fourier coefficients.
Factoring \(V=(1-e^\eta z)(1-e^{-\eta}z)\) near zero gives the Taylor logs \(2\cosh(n\eta)/n\) of \(1/V\).
The modification therefore forces \(O_\infty V=1+O(z^{K+1})\).
Taylor truncation through that jet, with small relative error on the closed disk, preserves it and the zero-free property.
Once \(O\) is fixed, an arbitrarily large power of two can be used for \(D+\deg O+2\), giving all requirements on \(D\) at once.
The finite Blaschke phase has derivative between \(D\) and \(2D\), all of \(S\)'s circle roots are simple, and the pushforward density is at most two.
For \(r<1\), \(\log(1+rZ)\) starts at degree at least \(D\), including its zero constant coefficient.
Passage to \(r=1\) in the boundary real part uses the density bound and the integrable log limit, preserving the zero Fourier coefficients for \(|n|<D\).
Thus \(SV\) retains the jet and has exactly the stated exterior and interior roots.
The centered radial log has positive-index coefficient \(-e^{-n\eta}/n\), so its contribution on \(\mathcal E\) is below \(1/(1024B)\), using \(\min\mathcal E>10^5B\).
Together with the two earlier approximation errors this gives the stated pre-perturbation bound.

In the reciprocal coefficient subspace the paired forced zeros and monic endpoints are compatible with the free even entries and with a free central entry divisible by four at two.
Since \(3^e\) is odd, each required residue class can be approximated with mesh \(O(3^{-e})\).
One free numerator can avoid multiples of three without compromising that mesh.
Modulo two the shifted polynomial is exactly \(z^{2^u}\), and its constant after shifting is two modulo four from the endpoints and the paired even noncentral coefficients.
Eisenstein at two proves irreducibility over \(\mathbb Q\).
In a sufficiently small reciprocal perturbation each simple circle root stays on the circle by the involution \(z\mapsto1/\bar z\) and isolation of that one root.
The positive real exterior and interior roots remain simple, and the unique largest root gives degree preservation by transitivity of the fibers under each power.
Continuity of the centered boundary log in \(L^1\) follows from continuity for single roots in \(L^2\) by dominated convergence of their reflected Fourier coefficients at the fixed stage.
This allows the architecture of exact entries, the stated measure interval, the norm bound and (3) to be required simultaneously.
The numerator prime to three and leading numerator \(3^e\) give the stated primitive denominator, with \(e\ge1\).

The zero Taylor jet gives vanishing Newton traces through \(K_j\) by reciprocity, and the corresponding formal Euler coordinates vanish by divisor inversion.
Upon reflection the sole exterior root changes the trace at \(n\le K_j\) by \(-2\sinh(n\varepsilon_j)\).
Division by \(-2n\) gives the displayed positive coefficient for the centered log.
Every fixed nonzero Fourier coefficient tends to zero, and the uniform first-moment bound gives the signed weak convergence by trigonometric approximation.

**Earlier powers and the window.**
The centered boundary log of a full power list is \(aT_a f_i\), including the factor \(a\).
At every chosen prime the error in the latest-stage high-frequency sum is at most \(1/128\), since its absolute weighted coefficients have sum at most \(B\).
Its first-frequency subtraction, the earlier terms and the selected quarter-arc error cost at most \(1/64\) each.
The total \(7/128\) is below \(1/8\), leaving the requested distance from the half-integer lattice.
The nonzero latest vector selects the applicable prime list regardless of the earlier coefficients.
Subset-sum differences are covered precisely when a nonzero coefficient remains and their total weighted budget fits.

At \(k_0\), both target center averages equal one for \(a,pa\le B_j\).
The coefficient difference is at least \(16a(p-1)-(p+1)a/(128B_j)\ge8a(p-1)\).
Taking the first absolute moment of the log difference and adding the two positive means gives \(H_a\ge4a(p-1)\).
For a full list at exponent \(d\), its radial error in the \(k\)-th direction sum is bounded by \(k\sum|\log|\gamma_i||=2kd\varepsilon_j\).
Transport along matched directions changes their \(k\)-th powers by at most \(2\pi kW_a\) in total chordal distance.
Dividing by \(2k\) in the Fourier formula gives \(2\pi W_a\ge16a(p-1)-2(p+1)a\varepsilon_j\), in particular the claimed weaker constant eight.
For a nonzero combination reaching stage \(j\), the absolute measure budget is at least \(e^{-j}/2\), and a budget at most \(j\) implies weighted exponent budget at most \(2je^j\).
Thus \(\log(1/\mu)\le j+\log2\) when the small-budget comparison applies; \(s_j\ge j+1,\ H_j=e^{j^2}\) cover the earlier profile counts and separation scales.
Each fixed prime and each fixed upper window endpoint also satisfy \(pa\le B_j\) eventually under that choice.
These comparisons concern the demanded growth for the rational model, whereas its actual primitive integral measure includes the denominator cost.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Rational orbit model](../../claims/Yin_C_G0916_v5.md#model) | Stage parameters, signed sums, jets, primitive measure, power degrees and window quantifiers. |
| [Finding](#finding) | [Prime rows](../../claims/Yin_C_G0916_v5.md#rows) | Half-integer values, profile annihilation, row norms, deletion and tail constants. |
| [Finding](#finding) | [Chosen frequencies](../../claims/Yin_C_G0916_v5.md#frequencies) | Every latest vector, regular-grid perturbation, congruences, earlier stages and low-mode replacement. |
| [Finding](#finding) | [Rational realization](../../claims/Yin_C_G0916_v5.md#realization) | Outer jet, simple circle roots, missing low modes, Eisenstein and exact denominator, signed weak limit. |
| [Finding](#finding) | [Simultaneous power sums](../../claims/Yin_C_G0916_v5.md#orbit) | Uniform separation, angular matching constants and arbitrary admissible signed sums. |
| [Finding](#finding) | [Earlier separation test](../../claims/Yin_C_G0916_v4.md#tail) | Small-budget hypotheses, absolute measure and periodic profile counts. |
| [Finding](#finding) | [Integral and angular power tests](../../claims/Yin_C_G0917_v5.md#powers) | Comparison with growth \(p^{1+v_p(a)}\) at bounded powered measure. |
| [Finding](#finding) | [Primes in a reduced class](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Arbitrarily many primes in each fixed stage class, with no uniform stage threshold. |
| [Finding](#finding) | [Circle-root realization](../../claims/Yin_C_G0921_v1.md#realization) | Truncated entire outer factor, finite Blaschke phase and the density bound. |
