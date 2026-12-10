---
author: Yin
---

# Review of a common Farey bound for all powers supported on given primes

On 2026-12-10T21:00 UTC I checked all three sections of the completed G0147 version 38 candidate with SHA-256 BCAE1B527614CE3E3279C29FC9C7FD83133FD29E7239EED8C11F368D802C54CF.
I did not participate in developing its maximal inequality, conductor reindexing, or angular criterion.
I received the final file location and checksum and checked the argument and the cited inputs directly.

<a id="finding"></a>
## The common pointwise majorant, the conductor weights and the angular exponent

Haar translation averaging over a finite subgroup is conditional expectation onto the invariant sigma field.
For a prime-power chain of finite length, reversing the order gives the usual increasing filtration with the original function as terminal value.
On the disjoint first-threshold events the stopped conditional expectation integrates to the integral of that terminal value, yielding the weak threshold inequality used in the moment calculation.
Integrating \(q x^{q-2}\) against that bound gives \(q'\int YZ^{q-1}\), and Hölder gives the factor \(q'\) after taking the norm.
Increasing the finite chains is valid by monotone convergence.
Coprime subgroup averages compose in either order, and each positive operator preserves domination, giving a composition bound of \((q')^r\) for the simultaneous supremum and hence the stated Haar \(L^1\) bound.

Factoring the full power polynomial gives the average of the original logarithm over all \(n\)-th preimages, including multiplicities in the powered roots.
For the twist of order \(h\) those preimages form one subset of size \(n\) in the group of \(nh\)-th roots, so positivity after convexity costs precisely the permissible factor \(h\le H\).
The polynomial in the unsmoothed input variable has degree \(nd\) and its logarithm is divided by \(n\), giving a common shift \(2d/M^2\) even for arbitrarily large \(n\).
The previous Poisson estimate gives a pointwise convolution inequality and bounds the convolution of the discrete Farey measure by an absolute constant.
Thus the common nonnegative Haar maximal function is smoothed before integrating the supremum over the grid.
The countable supremum is measurable, and the proof never sums a separate exception bound over the power indices.

At a conductor \(m=h\ell\), with \(h=m_S\), the congruences \(k=1\bmod h\), \(k=n\bmod\ell\) define a unit modulo \(m\), also when either factor is one.
For each primitive \(z\), the quotient \(z^{k-n}\) has order dividing \(h\), although the quotient may vary with \(z\).
Taking the supremum over twists in the pointwise majorant permits exactly this variation, and the permutation by \(k\) counts the original orbit once.
For \(b=\mu+\beta\ge0\), \((x_+-b)_+=(x-b)_+\), which justifies the Jensen step for \(n^{-1}H_m^+\).
The integral norms of all powered polynomials are nonzero at roots of unity, and their absolute norms are positive integers, so the negative parts have the stated upper control as well.
The scalar inequality \(m_S^u\le\sum_{h\mid m,\,h\in\mathcal N} h^u\), followed by counting multiples, leads to the geometric Euler factors \((1-p^{u-1})^{-1}\) for \(0<u<1\).
The ordinary totient mass is at most a constant times counting mass for this tail, and the square-root comparison in the reverse direction after (2) applies to both requested alternative weights.
Balancing the two terms by \(H=e^{cT/(1+u)}\) gives the exponent \(-cuT/(1+u)\).
For fixed \(c,q,u\), each displayed prefactor has logarithm \(O_{q,u}(|S|)+O(\log K)\), yielding the claimed vanishing when \(K\) stays bounded and \(|S|=o(T)\).
The sparse case uses the previously established circle moment for the entire noncyclotomic quotient.

For the angular input, the nonzero Fourier coefficient at \(k\) of the centered logarithm from a root is its translated Poisson coefficient times \(-1/(2|k|)\).
This also gives the point mass for radius one and zero nonconstant Fourier coefficients for a root at zero.
Taking a primitive of the signed radial measure divides its Fourier coefficient by \(2\pi i k\), so applying \(\pi\mathcal H\) gives the required multiplier and sign.
Such a primitive is bounded and lies in \(L^2\).
After subtracting the midpoint of its essential range, the harmonic conjugate pair in the draft has imaginary part bounded by \(\pi b/2\) and real part zero at the origin.
For either exponential its real part on smaller circles majorizes the positive real exponential times \(\cos(\pi sb/2)>0\).
Its circle mean is its real value at the origin, at most one, and almost everywhere radial boundary limits and Fatou give the factor \(2\sec(\pi sb/2)\).
The discrepancy bound controls the essential oscillation by differences of primitive values on arcs.
The two real roots of a Salem minimum add a centered contribution at most \(2\log 2\), and the regular grid contributes a bounded positive part.
The cited graph result establishes bounded centered arc counts for graph Salem minima and its specified Salem outputs from graph Pisot seeds, including the correction for removing the two projected angles.
These hypotheses give the positive circle moment used in the conductor estimate.
The conclusions control the means divided by the power and preserve the restrictions on the sparse and graph classes.
I found no mathematical gap.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Farey maximal estimate](../../claims/Yin_C_G0147_v38.md#maximal) | Reverse martingale, positivity, powers and twists, common convolution and normalization. |
| [Finding](#finding) | [Conductor exceptional sets](../../claims/Yin_C_G0147_v38.md#conductors) | Prime-to-part reindexing, variable twists, signed parts, Euler tail and three weights. |
| [Finding](#finding) | [Angular hypothesis](../../claims/Yin_C_G0147_v38.md#angular) | Reflected Poisson potentials, Hilbert sign, sector for analytic exponentials and examples. |
| [Finding](#finding) | [Full power folding](../../claims/Yin_C_G0917_v7.md#transfer) | All preimages of a power, multiplicities and Haar normalization. |
| [Finding](#finding) | [Farey-Poisson transfer](../../claims/Yin_C_G0147_v33.md#transfer) | Pointwise smoothing and absolute bound for the convolution of the grid, with the degree divided by the power. |
| [Finding](#finding) | [Normalized conductor weights](../../claims/Yin_C_G0147_v33.md#conductors) | Natural and harmonic mass controlled by the square root of ordinary totient mass. |
| [Finding](#finding) | [Sparse parent](../../claims/Yin_C_G0147_v33.md#sparse) | Positive circle moment uniform in the complete noncyclotomic quotient at bounded term count. |
| [Finding](#finding) | [Hilbert identity](../../claims/Yin_C_G0917_v2.md#angular) | Sign and normalization of the counting primitive and the centered circle-root potentials. |
| [Finding](#finding) | [Graph families](../../claims/Yin_C_G0918_v3.md#window) | Uniform arc discrepancy used for the specified graph Salem minima and graph-Pisot Salem outputs. |
