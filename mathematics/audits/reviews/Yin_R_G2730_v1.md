---
author: Yin
---

# Small Hankel determinants with prescribed prime exclusions and coprimality

<a id="finding"></a>
## Independent check of the counts

At 2026-12-29T18:56 UTC I completed this review for Sheng Yin of the entire [C986 v12 argument](../../claims/Yin_C_G0986_v12.md#statement) before assessment, SHA-256 8A40EC0088368E4F969CB72ACCAF6CFDA56C3B065A2ED480AC73BC8DA0F212DF.
I worked in isolation and took no part in developing the proof.
I read the supplied argument and the relevant mathematical inputs and reported my initial findings before consulting prior assessments, reviews or source inspections.
I received no development discussion or defense.
I checked the two subsequent clarifications about primes above \(d\) and generating coefficients against the original text.
Reversing those two edits recovers its digest, and neither changes the proof.

**The argument establishes the three lower bounds, the unsieved count and both stated alternatives.**
They hold along every sequence satisfying the polynomial, length and shrinking hypotheses, eventually for each fixed \(\xi>0\) and for each fixed \(0<\varepsilon<1\) where applicable.
The estimates are uniform in the indicated nonempty ranges of \(q\le d^{-\xi}T_0\) and in the prime lists, without a size bound on the primes.
The constants \(c,C\) can be absolute and the exponential losses can depend on \(\xi\) alone.
The threshold for sufficiently large \(d\) may depend on \(\varepsilon\).

### Lattices and truncated sums

The Vandermonde change of variables in the real orthonormal coordinates has determinant of modulus \(\sqrt\Delta\), so the scaled lattice has covolume one.
The numerator map is unit triangular and the product of the values of \(Q_u\) at the inverse roots has modulus \(H(u)\).
Reduction detects divisibility through the distinct factors even at a ramified prime.
The two remainder operations give independent field coordinates in the quotient and the shift multiplies them by the invertible residue of \(z^{-1}\).
Every joint kernel retains the rationally irreducible normal shift with expansion \(\mu\).
Its mean slope is \(\log a\), so the spread and primitive quotient bounds give (2) with the stated signs.

I checked the Gaussian periodization with shift \(-v\) and the determinant bound with \(\gamma=ae^{-\mu}\), including the factor \(s^{-d}\) in (3).
In the determinant proof, bounded trace gives upper semicontinuity by Gaussian domination and the penalty gives attainment.
On a nonzero maximizing image, stationarity forces the lattice intersection to span it.
The sum and difference identity modulo twice the lattice gives the shifted covariance inequality by Cauchy–Schwarz and differentiation at equality.
This yields the required Hessian bound for the even density on the image, whose translates integrate to one over a cell.
Integration, removal of the penalty and rescaling give (B).
For (4), scaling the dual by \(ae^\mu\) makes it weakly stable in dimension \(d\), and width \(ae^\mu/s\) reproduces the desired exponent.
For \(m_B\le D^2\) we have \(a\le e^{2L}\), so the coefficient of \(x\) in the inner exponent is at least \(e/2>1\).

A character descends through projection onto \(B\) exactly when its support is contained in \(B\).
Conditioning on inclusion of a retained support leaves the other Bernoulli choices unchanged, even for deterministic inclusion at field size two.
The probability that the extra log index exceeds \(Ld\) is at most \(2w/L<1/2\).
Summing the resulting lower probabilities against the nonzero Gaussian weights gives (6) by positivity.
Absolute convergence also permits the coefficient extension, which contributes one negative sign for each factor of the support.
Each omitted subset \(B\) contains at most \(2^{|B|}\) retained supports \(A\), whose individual contributions are bounded using the mass on \(L_A^*\).
After division by \(\nu\), the moderate boundary error and the extension cost together are at most \(2\exp((1-L+4w)\tau d)\).
The remaining boundary cost is at most \(d^4\exp((2-L)d+3W)\) by the count of one-step extensions and (3).
These estimates imply (7) even for a single factor of arbitrarily large index.

### Width and multiplicities

Conjugate pairing makes \(F\) real, and Gaussian domination on compact subintervals justifies differentiation.
The derivative bound uses the absolute sum at \(r/2\).
For the equally spaced nodes the denominator at node \(j\) has modulus \((r/(10n))^n j!(n-j)!\).
The maximum distance \(3r/8\) gives the coefficient sum at most \((7.5e)^n\) and the remainder factor \((3/4)^{n+1}\) by repeated application of Rolle's theorem.
The chosen \(n\) makes the remainder at most half the lower estimate for the next maximum, yielding the stated recurrence with constant 100.
Its iterates cost a fixed power of \(\log d\) and at most \(200d e^{-x_0/2}\).
The first is \(o(\tau d)\), and a single sufficiently large \(K\) controls the second and the geometric ratio throughout the range of \(\tau\).
Thus the absolute maximum at the first scale is at least \(e^{-\tau d/2}\).
By (7) nonnegative mass excludes a negative value there and gives (9).
The chosen width may vary with the metric.

Splitting the exponent outside the ball costs at most \(e^{-10d}\) even at the largest chosen width.
For \(q\le\sqrt d\) the entry estimate uses \(q\sqrt d\,d^\zeta\le d^{5/4}\) and \(T_0\ge d^{3/2-o(1)}\).
Above that range, \(s^2/e^{4L+4}\ge 3\log d\) eventually and the translated masses are uniformly asymptotic to \(\nu\).
Completing the square then gives an entry error bounded by \(4N\exp(-c' d^{2(\xi-\zeta)})=o(1)\) for an absolute \(c'>0\).
The remaining quarter of \(\nu e^{-\tau d}\) gives at least \(e^{-5d}q^d\) points since \(s\ge q/4\), \(W\le d\) and \(\tau\le1/4\).

The product upper bound follows from the quadratic mean.
For nonzero points the negative parts of the dyadic floors sum to at most \(d+d/\log 2\).
Reducing positive floors on conjugation orbits enlarges the boxes and permits overshoot at most two at the stopping level.
The cost of (12), apart from zero, is at most \((C_2 A e^{C_3})^d(1+q^d2^{-(A-1)d})\).
Choosing \(A\) first and then \(C_0\) absorbs both terms and zero.
For retained points the original signed floors have total absolute value at most \((A+6)d\), giving at most exponentially many possibilities and recovering the orbit list uniquely at fixed \(J\).
The number of lists at that \(J\) supplies the claimed logarithmic factor.
In the direct count the maximal scaled radius times \(w_i\) is at most \(d^{\zeta-\xi}U/\sqrt d\), sufficient for the section estimate (18) of C986 v7.
This uses the same removal and multiplicity bounds, with no external Gaussian theorem.
The upper comparison uses \(q>1\) in (13) of C986 v7 and its square for ordered pairs.

### Prime lists and pairs

The degree split gives \(W\le d^{1-\varepsilon+\tau}(1+\log_2 d)=o(\tau d)\) for the first choice of \(\tau\).
For \(\tau=1/\log d\), splitting at \(\sqrt d\) gives \(W=O(d/\log d)\) up to \(d\).
Each dyadic interval from \(d\) to \(d\log d\) costs \(O(d/\log d)\), and the larger primes of any list of size at most \(d\) cost another \(O(d/\log d)\) in total.
These choices give the three width requirements through (10).

For (13) each ordered choice removes weight less than one, giving the stated lower bound for \(E_k\) after division by \(k!\).
This also holds at zero.
For \(m\le e^{20d}\), (4) costs at most \(\exp(2d/(\log d)^3)\le e^k\) after removing the reciprocal index factor.
One factor choice per prime costs at most \(d/p\) in total reciprocal index there.
Together with the original weight this gives the square sum \(O(d/\log d)\) by summing a geometric series over dyadic intervals.
For larger indices \(s\to\infty\) suffices for the bound \(e^{-18d}\) in (3), and there are at most \(e^{4d}\) choices.
Consequently (14) permits choosing \(B_0\) to absorb the deletion relative to \(\nu e^{-\tau d}\) at \(w_0\).
For every retained first word the row norm bound limits the number of new primes to \(O(d\log d)\).
Their contributions to \(W\) are at most \(e^2 B_0 k\) up to \(d^2\) and \(O(\log d)\) beyond.
Thus \(w_1\) can be fixed before increasing the absolute width constant, and counting the second word separately for each first word proves (1).

### Inputs and scope

The cited project results have selected proved decisions.
I checked the current passages used here directly.
With one terminal LF, the texts of C986 v7 and v9 and C926 v1 before assessment agree with the fingerprints in R2725, R2727 and R2462.
The corresponding fingerprints of C926 v5, v8 and v9 differ from those of the earlier candidates in R1584, R1605 and R1606.
I base the Gaussian interfaces on the current arguments and use R1606 only for its recorded inspection of the external input.

I accept the stated external estimates at the scope of the existing primary-source checks.
For LRR26, arXiv:2610.29238v2, Corollary 4.4 (4.6), the heat comparison at \(1/(4\pi r^2)\) gives the exponent \(1/(2er^2)\) with the required Gaussian normalization and \(d\ge2\).
For RS24, arXiv:1611.05979v6, Theorem 1.2 includes the origin, leaving at most \(1/2\) at width \(1/t\).
The rank-one volume bound gives the further factor \(e^{-3\pi t^2}\) at half that width.
This controls the nonzero terms uniformly for \(s=q/4\ge2e^{2L+1}t\), also covering the moderate indices in (14).
It gives the pair conclusion at \(C\log d\) and the arbitrary list of size at most \(d\) at a sufficiently large power of \(\log d\).
Only the polynomial basis from DLMF §3.3(i) and the prime count at modulus one from Ked07, Theorem 4, are needed from those two sources.

I used the recorded source evidence without reopening the publications or auditing the complete external proofs.
I did not recheck unrelated conclusions of the input Claims or review Task completion.
The pair count excludes primes up to \(d\) in each determinant and shared prime divisors above \(d\).
It supplies neither a fixed scale for (1) nor a prescribed individual determinant.
The comparison leaves the size of generating coefficients unexamined and the unrestricted gap unresolved.

## Review relationships
| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings
| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Count](../../claims/Yin_C_G0986_v12.md#statement) | All three ranges, absolute constants, sequence hypotheses, prime lists, ordered pairs and comparison. |
| [Finding](#finding) | [Coefficient metric](../../claims/Yin_C_G0986_v12.md#metric) | Scale, irreducible normal shift, quotient, kernels, (2)–(4) and dimensions. |
| [Finding](#finding) | [Sieve](../../claims/Yin_C_G0986_v12.md#sieve) | Character supports, conditional probabilities, both index ranges, coefficient extension and (5)–(8). |
| [Finding](#finding) | [Interpolation](../../claims/Yin_C_G0986_v12.md#interpolation) | Real maxima, derivatives, nodes, error, iteration and positivity in (9). |
| [Finding](#finding) | [Profiles](../../claims/Yin_C_G0986_v12.md#profiles) | Width (10), both entry regimes in (11), uniform shifts, ball tail, deletion and product bound. |
| [Finding](#finding) | [Overlap](../../claims/Yin_C_G0986_v12.md#overlap) | Signed floors, enlarged boxes, zero, (12), order of constants and multiplicity. |
| [Finding](#finding) | [Empty list](../../claims/Yin_C_G0986_v12.md#unsieved) | Direct section count throughout the constant lower range. |
| [Finding](#finding) | [Lists](../../claims/Yin_C_G0986_v12.md#lists) | Degree and prime splits, two choices of tilt, bounds on the sum of weights and widths. |
| [Finding](#finding) | [Pairs](../../claims/Yin_C_G0986_v12.md#pair) | Weighted subsets, all indices in (13)–(14), deletion, enlarged list and choices of the second word. |
| [Finding](#finding) | [Alternative](../../claims/Yin_C_G0986_v12.md#alternative) | RS24 substitution in the sieve and moment estimates and both resulting ranges. |
| [Finding](#finding) | [Limits](../../claims/Yin_C_G0986_v12.md#limits) | Loss from truncation, scale of interpolation, individual values and revised scope. |
| [Finding](#finding) | [Recurrence](../../claims/Yin_C_G0986_v7.md#setting) | Integral solutions, numerator, resultant and asymptotic hypotheses (2). |
| [Finding](#finding) | [Prime conditions](../../claims/Yin_C_G0986_v7.md#primes) | Reduction, surjectivity and invariance for all finite lists. |
| [Finding](#finding) | [Upper count](../../claims/Yin_C_G0986_v7.md#lower-tail) | Equation (13) for positive determinants and the squared bound. |
| [Finding](#finding) | [Boxes](../../claims/Yin_C_G0986_v7.md#boxes) | Real coordinates, covolume, uniform (16) and upper count via (17). |
| [Finding](#finding) | [Sections](../../claims/Yin_C_G0986_v7.md#many-boxes) | Equal volumes, orbit lists and the argument at (18) before the old cutoff. |
| [Finding](#finding) | [Stopped expansion](../../claims/Yin_C_G0986_v9.md#sieve) | Boundary construction only, with the estimates rechecked in v12. |
| [Finding](#finding) | [Slope spread](../../claims/Yin_C_G0926_v1.md#statement) | Normal irreducible case of (2) in the scaled real metric. |
| [Finding](#finding) | [Filtration](../../claims/Yin_C_G0926_v1.md#filtration) | Rank bounds, primitive quotients and duality. |
| [Finding](#finding) | [Crossings](../../claims/Yin_C_G0926_v1.md#crossings) | Simultaneous crossing estimate and its extremal exterior component. |
| [Finding](#finding) | [Gaussian conventions](../../claims/Yin_C_G0926_v5.md#gaussians) | Dual in the real span and scalar width. |
| [Finding](#finding) | [Matrix convention](../../claims/Yin_C_G0926_v5.md#slope) | Least slope and matrix parameter used in (B). |
| [Finding](#finding) | [Duality](../../claims/Yin_C_G0926_v5.md#duality) | Fourier phase, convergence, centered maximum and shifted covariance. |
| [Finding](#finding) | [Support](../../claims/Yin_C_G0926_v5.md#optimization) | Semicontinuity and the construction of the density on the maximizing image. |
| [Finding](#finding) | [Determinant bound](../../claims/Yin_C_G0926_v8.md#determinant) | Bound (B) on joint kernels and scaled boxes. |
| [Finding](#finding) | [Determinant proof](../../claims/Yin_C_G0926_v8.md#optimization) | Attainment, covariance, integration and rescaling for the upper estimate. |
| [Finding](#finding) | [External bound](../../claims/Yin_C_G0926_v9.md#external) | LRR26 v2, Corollary 4.4 (4.6), pp. 19–20, for every positive width. |
| [Finding](#finding) | [Weak stability](../../claims/Yin_C_G0926_v9.md#weak-stability) | All sublattice volumes in their own spans. |
| [Finding](#finding) | [Source evidence](Yin_R_G1606_v1.md#finding) | LRR26 conventions, dimension, spectral comparison and heat parameter only. |
| [Finding](#finding) | [Lagrange basis](../literature/Nat26/readme.md#lagrange-interpolation-attribution-20261012) | DLMF 1.2.8, (3.3.1)–(3.3.2), distinct real nodes and extrapolation. |
| [Finding](#finding) | [Prime count](../literature/Ked07/Yin_U001.md#siegel-walfisz) | Spring 2007, Theorem 4, p. 3, asymptotic upper estimate at modulus one. |
| [Finding](#finding) | [Alternative mass](../literature/RS24/Yin_U001.md#mass) | Theorem 1.2, preprint v6, p. 2 and conventions on pp. 9–10, all ranks and reciprocal width. |
