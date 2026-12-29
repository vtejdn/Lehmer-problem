---
author: Yin
---

# Uniform logarithmic means under random permutations and inversions

<a id="finding"></a>
## Independent review of the monomial estimate

At 2026-12-29T17:15 UTC I completed the mathematical check for Sheng Yin as a separate agent with no role in developing the proof.
I first read the fixed [claim and proof](../../claims/Yin_C_G0984_v4.md#statement), SHA-256 1EA033375E7DDB6CC47C762474CFC77606CE82A5C6E35CD5D96F85D2504E7B1C, in isolation from development discussions, assessments and earlier findings.
I reported my initial judgment before checking the cited inputs and their applicability.

I find (3) proved for fixed \(s,C\) under (1) and (2), uniformly in the permitted lists, \(s/2\le\sigma\le2s\), nonzero integral exponent vectors and positive integral orders with \(R\ge3\) or \(Q>d^{40}\).
This includes full support, \(m=1\), and support one or two in the large range.
The low range with fewer than three occupied positions is outside the conclusion.

### Radial factor and large parameters

The real label falls at each position with probability \(1/b\), and the positive part of its signed logarithm averages to \(\sigma |a_i|/2\) there.
This gives \(H\) after multiplication by \(\varphi(m)\).
Grouping the roots of \(T^v-1\) by exact order and inverting gives (4), since factoring out the larger modulus only conjugates the unit phase when it changes it.
If \(\rho=1\), each divisor produces a nonzero integer vector on distinct circle labels with support \(R\) and maximum \(v\|a\|_\infty\le Q\), so (2) excludes all singularities.
If \(\rho<1\), the distance to one is at least \(1-e^{-s/2}\).

The prime power bounds give \(\varphi(m)\ge m/\tau(m)\) and \(\tau(m)\ll m^{1/20}\), including \(m=1\).
Thus \(H/\tau(m)\gg_s Q^{9/10}/d\).
For \(d^{40}<Q\le e^{d^4}\), the relative error is \(O_s(d^2\log(dQ)/Q^{9/10})\).
Above this range the numerator can be replaced by \(d e^{d^3}\log(dQ)\), since even the smaller branch of (2) costs at most this much after multiplication by \(d\).
Both bounds tend uniformly to zero by monotonicity in \(Q\) from the respective thresholds.

### Conditional moments and the logarithmic singularity

For \(Q\le d^{40}\), \(v\mid m\) and \(1\le k\le d^{100}\), one has \(2vk|a_i|\le2d^{140}\), so (1) controls the cosine sums and their doubled frequencies on occupied positions.
Given the real position \(J\), averaging the independent signs gives a product of cosines on labels sampled without replacement.
For \(3\le R\le200\log d\), the exposed labels change each sum by \(O(\log d)\).
When \(a_J=0\), the product of the three unrestricted sums is \(O_C(d^{3/2}\log^6 d)\).
A pair coincidence leaves one free sum times at most \(b\), and a triple coincidence costs at most \(b\).
The distinct count is of order \(d^3\).
When the real label occupies a nonzero exponent, the two-label bound \(O_C(d^{-1}\log^4 d)\) is weighted by \(R/b=O(d^{-1}\log d)\), which suffices even for \(R=3\).
For \(R>200\log d\) there are at least \(\lfloor100\log d\rfloor\) occupied circle positions after removing \(J\).
At each draw the squared cosine averages to \(1/2+o(1)\) uniformly over previous draws, so the absolute first moment is at most \(4/5\).
Iteration gives \(O(d^{-20})\) since \(100\log(5/4)>20\).

The regularized radial coefficients depend only on \(J\), so (5) controls the expected series up to \(d^{100}\) with a harmonic loss, and the absolute tail is at most \(d^{12}\exp(-d^{88})\).
Off the exceptional set the relative change in the distance to one is \(O_s(d^{-6})\).
On the small arc, each of the \(K\) powers differs from one by at most \(K d^{-6}\le1/4\).
The normalized square has diagonal \(1/K\), and every off-diagonal difference is covered by (5) or conjugation.
This bounds the arc probability by \(O_C(d^{-3/2}\log^6 d)\) without conditioning on a rare value of \(J\).
When \(\rho=1\), (2) bounds the original absolute logarithm there by \(O(R\log d)\) and regularization bounds the other by \(O(\log d)\).
After summation over divisors and division by \(H\), the error is \(O_{s,C}(d^{-1/2}\log^7 d)\) since \(\tau(m)/\varphi(m)\le\tau(m)^2/m\ll1\).

### Inputs and scope

The cyclotomic definition specializes at second argument one for every order.
The integer content theorem and its order restrictions play no role.
The divisor estimate follows from the cited prime factor argument, and integrating the geometric series inside the disk gives the stated logarithm expansion.
These local sources and calculations suffice for the proof, with no boundary Fourier limit or external theorem left to verify.
The earlier random-list comparison averages over the list itself and supplies no fixed-list premise.

For the clustered example, \(d=2nl+2\), \(\sigma=s\), and both \(10r\le12r\) and \(10r\le e^{d^3}\) hold for large \(d\).
I checked the two needed estimates in the sampling argument.
The conditional density bound \(d^2\) makes the sum over support sizes and heights \(O(d^{-7})\).
The mean is \(\beta_k/2\) by the equal cell masses, and the independent cell fluctuations \(O(l\sqrt{n\log d})\) fit (1) simultaneously by the stated union bound.
The cited version 3 had no selected assessment at inspection.
Use of the example together with all its additional product inequalities remains conditional on that separate result.
I did not audit those inequalities, the construction of the input density, the earlier random-list proof or Task completion.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Statement](../../claims/Yin_C_G0984_v4.md#statement) | Both hypotheses, clustered example, normalization and full uniform range of (3). |
| [Finding](#finding) | [Large parameters](../../claims/Yin_C_G0984_v4.md#large) | Real label, inversion, nonvanishing and both separation regimes in (4). |
| [Finding](#finding) | [Moments](../../claims/Yin_C_G0984_v4.md#moments) | Both support ranges, conditional sampling, sign averages and frequency limits in (5). |
| [Finding](#finding) | [Singularity](../../claims/Yin_C_G0984_v4.md#singularity) | Radial cutoff, series tail, exceptional probability and uniform relative error. |
| [Finding](#finding) | [Random lists](../../claims/Yin_C_G0983_v3.md#statement) | Comparison with averaging over the list only. |
| [Finding](#finding) | [Clustered lists](../../claims/Yin_C_G0984_v3.md#statement) | Parameters and implications of (1) and (2) only, subject to the scope above. |
| [Finding](#finding) | [Sampling](../../claims/Yin_C_G0984_v3.md#sample) | Conditional density, union bounds and concentration for those two estimates. |
| [Finding](#finding) | [Density](../../claims/Yin_C_G0984_v2.md#statement) | Evenness, uniform bounds, admissible cell sizes and individual coefficients in (1). |
| [Finding](#finding) | [Cyclotomic product](../../claims/Yin_C_G0975_v2.md#integer) | Definition and monic specialization only. |
| [Finding](#finding) | [Circle kernels](../../claims/Yin_C_G0910_v13.md#notation) | Möbius indexing and exact orders, with pointwise validity checked here. |
| [Finding](#finding) | [Identities](../../claims/Yin_C_G0910_v13.md#identities) | Interior radial series and the two divisor estimates. |
| [Finding](#finding) | [Divisor count](../../claims/Yin_C_G0147_v7.md#sampling) | Prime factor estimate for positive integers with exponent \(1/20\). |
