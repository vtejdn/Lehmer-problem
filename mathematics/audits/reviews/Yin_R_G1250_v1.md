---
author: Yin
---

# Review of the many-level angular estimate for a Salem polynomial

On 2026-12-10T18:06 UTC a reviewer outside the development of this argument independently examined the prepared four-section text of G0917 physical version 13 and the fixed interfaces identified below.
The assignment identified the candidate and the requested scope.
The reviewer received no development discussion, author explanation or earlier verdict on this argument.

<a id="finding"></a>
## The separated Euler levels yield the stated energy, support and prefix bounds

The four assertions hold for the specified finite signed divisors, uniformly in the degrees and in the orders and multiplicities of the cyclotomic corrections.
The energy inequality uses sufficiently small \(a>0\) and \(0\le\delta\le a-5/T\).
The two-range bound on the cost of an additional factor uses the trivial inequality in the complementary range.

After removing zero roots, the leading and constant coefficients of the integer factor are nonzero integers of absolute value at most \(e^\delta<2\).
Thus unit normalization gives an invertible integral reversed series, also for a signed quotient or after cancellation of common factors.
Eliminating its first unequal coefficient successively proves integral Euler exponents, and logarithmic differentiation yields the displayed Möbius sum with sign \(+\) on the ordinary numerator power sums.
The two radial logarithm budgets of \(D\) each equal \(\delta\), by its monic normalization and unit constant term.
The radial error from all its expanding roots is at most \(e^{j\delta}-1\) by superadditivity of \(e^x-1\) on \(x\ge0\), and contraction costs at most \(j\delta\).
The Salem pair contributes \(e^{aj}+e^{-aj}-2\), and the cyclotomic terms cancel identically from the radial difference.

Writing \(u=aT=\log(T/2)\) gives \(u=\log(1/a)+\log u-\log2\) and the stated large-root asymptotic.
On \(I\) one has \(n\le4T/3\) and \(f(n)\le e^B/2\), so the leading error from \(D\) is at most \(e^{B-S}/2\).
After division by \(n\), the divisor \(h=2\) costs \(O(T^{2/3-1})\), and all \(h\ge3\) together cost \(O(T^{1/2+4/9-1})\), for each growing exponential.
The bounded terms cost \(O(T^{-1/2})\) and the linear cost is \(O(a(1+\log T))\).
These estimates are uniform up to both endpoints of the allowed \(\delta\)-interval, and \(e^{-10/3}/2<1/12\) leaves room for the vanishing errors.

The logarithmic derivative \(a-1/x\) lies in \([a/2,a]\), and the terminal value is between \(3e^B/8\) and \(e^B/2\).
The first interval of length \(1/(10a)\) stays within the distance test since \(1/2\le f\le e^{1/10}/2<2/3\).
For large \(B\), the complete bands from \(m+1/3\) through \(m+2/3\) occupy total length at least a constant times \(a^{-1}\sum_{m\ll e^B}1/(m+1)\gg B/a\), using only bands below the terminal value.
Endpoint rounding loses \(O(e^B)=O(T^{1/3})=o(1/a)\) integers, and the first interval alone covers bounded \(B\ge5/3\) with an absolute choice of constants.
The total of \(V(n)\) is at most \((B/a)\zeta(3/2)+O(\sqrt T)\) because each divisor \(h\) has at most \(B/(ah)+1\) multiples in the interval.
Since \(\sqrt T=o(1/a)\), an absolute cutoff on \(V\) removes less than half the lower count of good distance rows.
Their integral Euler exponents force the angular Möbius sum to have modulus at least \(1/4\).
Splitting the divisor factors as \(h^{-1/4}h^{-3/4}\) in Cauchy–Schwarz costs \(V(n)\) in the row and \(h^{-3/2}\) in the column.
At fixed \(j=n/h\), each \(h\) contributes at most once and \(j\le\lfloor T+B/a\rfloor\).
The resulting column sum is at most \(\zeta(3/2)\), proving the claimed energy at the specified cutoff.

The centered primitive of the signed angular measure has oscillation equal to the half-open arc discrepancy and nonzero Fourier coefficients of magnitude \(|s_j|/(2\pi |j|)\).
Parseval gives the arc lower bound, and adding two factors \(X-1\) to the denominator removes exactly the angular atoms of the two positive real roots when \(D=1\).
For an upper bound \(H\) on discrepancy the two cases \(a<1/(2+H)\) and \(a\ge1/(2+H)\) give the stated all-\(a\) inequality, after decreasing its constant away from the small-\(a\) regime.
The gap estimate uses the established angular grid bound on the unit-circle conjugates.
For each sparse complex polynomial the sector argument bounds the absolute sector error by its number of terms, since each of two radial sides changes argument by at most that number times \(\pi\).
Rotation of the boundary angles to one side gives the half-open version for finitely many root rays.
Addition of the two discrepancy bounds survives coincident roots and scalar or monomial factors.
Consequently \(\delta\le a-5/T\) implies \(a-\delta\ll aq^2/T\), and the reverse range gives \(a-\delta<5/T\).
As \(aT\sim\log(1/a)\), their combination proves the relative lower bound for the stated little-oh support.
At power \(b\) the unique maximal-modulus root has a singleton powered fiber, and transitivity on the conjugates of its power gives equal fiber sizes everywhere.
Thus the full powered list is the Salem minimum's root list, while changing the angular denominator \(j^2\) to \((bj)^2\) costs the additional factor \(b^{-2}\).
This proves the stated \(b^{-3}/a\) order for all variable \(b\) with \(ba\) sufficiently small.

For an exact signed trace match through \(k\), the angular coefficients are \(s_j=-2(\cosh(aj)-1)\) at every \(1\le j\le k\).
The corresponding primitive coefficients have a common complex argument at the positive frequencies.
With \(M=\lfloor1/a\rfloor\), the modulated Fejér weights are supported from \(k-2M+1\) to \(k-1\), all positive when \(ak\ge4\).
Their sum is \(M\), and the modulation preserves the kernel's unit \(L^1\) norm.
Every sampled coefficient has modulus \(\gg e^{ak}/k\) since \(aj\ge ak-2\ge2\).
Convolution at zero has no phase cancellation and gives the claimed discrepancy because the mean-zero primitive has absolute norm bounded by its oscillation.
At \(k=\lfloor T\rfloor\), \(e^{ak}/k\asymp1\), so the bound becomes \(\gg1/a\).
Newton's identities apply to normalized reversed formal series over \(\mathbb Q\), including signed quotients, and both \(X^d\pm1\) have zero traces strictly before \(d\).
The cited original-degree result concerns exact agreement with a cyclotomic product allowing repeated factors and supplies context for attainable lengths.
The new prefix estimate applies separately to each reference satisfying the match.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Angular energy](../../claims/Yin_C_G0917_v13.md#bands) | Signed projection, admissible additional measure, cutoff, Euler integrality and uniform divisor errors. |
| [Finding](#finding) | [Integer levels](../../claims/Yin_C_G0917_v13.md#rows) | Continuous bands, integer rounding, joint row selection and summable column bound. |
| [Finding](#finding) | [Arc counts and supports](../../claims/Yin_C_G0917_v13.md#support) | Half-open discrepancy, gap parity, arbitrary complex sparse quotients, additional measure and variable powers. |
| [Finding](#finding) | [Trace agreement](../../claims/Yin_C_G0917_v13.md#prefix) | Signed matching convention, Fourier phase, Fejér support, parameter thresholds and original-degree comparison. |
| [Finding](#finding) | [Previously known energy](../../claims/Yin_C_G0904_v176.md#statement) | Comparison with the one-interval small-measure and angular bounds. |
| [Finding](#finding) | [Integral Euler coordinates](../../claims/Yin_C_G0904_v176.md#integrality) | Constant-one integer series, integral Euler product and signed power-sum inversion. |
| [Finding](#finding) | [Angular grid](../../claims/Yin_C_G0904_v176.md#energy) | Unit-circle discrepancy bounded by an absolute multiple of one plus the even-gap count. |
| [Finding](#finding) | [Signed comparison](../../claims/Yin_C_G0904_v223.md#statement) | Earlier finite-band estimate and arbitrary cyclotomic corrections. |
| [Finding](#finding) | [Additional-factor bound](../../claims/Yin_C_G0904_v223.md#crossing) | Unit endpoints and the two radial displacement budgets. |
| [Finding](#finding) | [Sector estimate](../../claims/Yin_C_G0879_v1.md#angular-count) | Radial variation for each polynomial and the signed two-polynomial support cost. |
| [Finding](#finding) | [Original-degree completion](../../claims/Yin_C_G0345_v140.md#statement) | Precise scope of the exact-prefix comparison allowing repeated cyclotomic factors. |
