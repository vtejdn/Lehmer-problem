---
author: Yin
---

# Lehmer's problem in terms of one polynomially bounded integer sequence

<a id="statement"></a>
## A uniform length bound

On 29 December 2026 UTC I investigated [the length of a single solution](../strategies/Yin_S_G0062.md#comparison) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).

Take any fixed \(B>1/2\).
Use the [monic irreducible reciprocal integer polynomials and integer recurrences](Yin_C_G0986_v1.md#count) with \(P(0)=1\), degree \(d\ge2\) and positive total logarithmic measure \(\mu=m(P)\).
For \(N\ge d\) and \(U\ge1\) put
\[
  Q_P(N,U)=\#\{u\in\Lambda_N:\max_{0\le j<N}|u_j|\le U\},
\]
including zero, with \(\Lambda_N\) the lattice of solutions.
All logarithms are natural.
The unrestricted gap holds if and only if there is a constant \(C_B\) such that
\[
                 Q_P(N,d^B)>1\quad\Longrightarrow\quad
                 N\le C_B d\log d .                                      \tag{1}
\]
It suffices to test (1) on [strict records](Yin_C_G0933_v35.md#records) that preserve the degree under all positive powers, and only for \(N\le d(\log d)^2\).

In fact, on every sequence of these polynomials with \(d\to\infty\) and \(\mu\to0\), some lengths \(N\le d(\log d)^2\) eventually satisfy
\[
  \frac{N}{d\log d}\longrightarrow\infty,\qquad
  \frac{\log Q_P(N,d^B)}{d\log d}
   \ \ge\ B-\frac12+\frac{\log\delta}{2\log d}-o(1),
  \qquad\delta=|\operatorname{disc}P|^{1/d}.
  \tag{2}
\]
The right hand side is bounded away from zero without a lower estimate for \(\delta\) beyond integrality.
The length estimate (1) is open.
For \(B=2\) the [unimodular Hankel example](Yin_C_G0986_v4.md#example) attains this order of length at positive limiting measure.

<a id="single"></a>
## One solution forces an upper bound on the measure

Use the [log covolume per dimension \(h_n\) and its growth](Yin_C_G0986_v2.md#growth).
For \(Q_P(N,U)>1\) and \(N\ge2d-1\) put \(n=N-d+1\).
Then
\[
 (n/d-1)\mu\le h_n\le \log U+\tfrac12\log n .                            \tag{3}
\]
Indeed the \(d\) length-\(n\) restrictions of a nonzero solution, starting at \(0,\ldots,d-1\), are linearly independent.
Their initial states are the first \(d\) iterates of the nonzero rational state under the companion action, starting with the identity.
An earlier dependence would give a nonzero proper invariant rational subspace, contradicting irreducibility.
Real independence follows from rationality.
Their volume is at least \(\exp(dh_n)\) by finite index and at most \((U\sqrt n)^d\) by the product of the norms.
This gives (3).
If \(\mu\ge c>0\), then for \(t=n/d\) and \(U=d^B\) we obtain
\[
 c(t-1)\le(B+1/2)\log d+\tfrac12\log t.
\]
Since \(\log t\le ct+O_c(1)\), this implies (1), including shorter lengths by increasing the constant.

<a id="cube"></a>
## A lower count in the coordinate cube

For every \(N\ge d\) and \(U\ge1\),
\[
 \frac{\log Q_P(N,U)}d\ge
 \max\left(0,\ \log U-h_N-\tfrac12\log\log(4N)-O(1)\right).
 \tag{4}
\]
To see this take a centered Gaussian of standard deviation
\(\sigma=U/(2\sqrt{2\log(4N)})\) in orthonormal coordinates in the real solution space.
The variance of each of the \(N\) original coordinates is at most \(\sigma^2\), by orthogonal projection.
For any of those coordinates \(Z\), completing the square gives \(\mathbb E e^{aZ}\le e^{a^2\sigma^2/2}\).
Bounding both tails with \(a=\pm U/(2\sigma^2)\) gives \(\Pr(|Z|>U/2)\le1/(2N)\).
Consequently the section of \([-U/2,U/2]^N\) by the solution space has probability at least \(1/2\).
Its \(d\)-volume is at least \(\tfrac12(\sqrt{2\pi}\sigma)^d\) by the density maximum.
Apply [the fundamental cell argument](Yin_C_G0986_v1.md#count) to this section and subtract one of the lattice points in a translate attaining at least the mean.
The differences lie in the requested cube, proving (4).
More generally for any prescribed set of \(d-s\) coordinate positions, \(0\le s\le d\), we may require zeros at all those positions and get at least
\[
 \exp\left(s\log U-dh_N-\tfrac d2\log\log(4N)-O(d)\right)                 \tag{5}
\]
solutions.
Indeed before taking differences there are at most \((U+1)^{d-s}\) possible patterns on those positions.
Subtract inside a largest class.
All constants in (4) and (5) are absolute.

An upper estimate in the same normalization follows from the [Gaussian count bound](Yin_C_G0986_v2.md#bounds) with radius \(\sqrt N U\),
\[
 \frac{\log Q_P(N,U)}d\le
 \max(0,\log U-h_N)+\tfrac12\log(N/d)+\rho_N+O(1),
 \qquad \rho_N=g_{N+1}-g_N,\quad g_N=dh_N .
\]
When \(\mu=O(1)\), \(N/d\to\infty\) and \(N=d^{1+o(1)}\), the difference from \(\max(0,\log U-h_N)\) is \(o(\log d)\) uniformly in \(U\).
Indeed \(\rho_N\le g_N/(N-d)=o(\log d)\) by [decreasing increments and the discriminant estimate](Yin_C_G0986_v2.md#growth), since \(\delta\ge1\).

<a id="records"></a>
## Polynomial size on shrinking records

Suppose \(d\to\infty\), \(\mu\to0\).
Choose \(A=\min(\mu^{-1/2},\log d)\) and \(N=d\lfloor A\log d\rfloor\).
Then \(A\to\infty\), \(A\mu\to0\), \(N\le d(\log d)^2\) and
\[
 h_N\le (N-1)\mu/d+\tfrac12\log(N/\delta)
       \le \tfrac12\log d-\tfrac12\log\delta+o(\log d).
\]
Using \(U=d^B\) in (4) proves (2).
If the gap fails, [the strict record reduction](Yin_C_G0933_v35.md#records) supplies such a sequence satisfying the power hypothesis.
Thus even the restricted test would imply the gap.
For fixed \(0<\theta\le1\) and \(B\theta>1/2\), the same test still suffices if we prescribe any \(d-\lceil\theta d\rceil\) zero positions at each length before looking for a nonzero solution, by (5).

<a id="numerator"></a>
## Restricting the numerator to vanishing relative degree

One can require a numerator of degree \(o(d)\) at a cost in the entry bound.
More precisely, suppose \(d\to\infty\), \(\mu\to0\) and \(1\le s\le d\) are integers with
\[
        \frac{s}{d(\mu+1/\log d)}\longrightarrow\infty .
\]
Put \(U=d^{d/s}\).
For some \(N\le d(\log d)^2\) eventually with \(N/(d\log U)\to\infty\), at least
\[
                   \exp\big((1/2-o(1))d\log d\big)
\]
distinct nonzero integer polynomials \(W\) of degree below \(s\) have every one of the first \(N-d+s\) coefficients of \(W/P\) in \([-U,U]\).
Here the expansion starts at degree zero.
Indeed use \(A=((s/d)(\mu+1/\log d))^{-1/2}\) in the preceding length choice.
Eventually \(A\le\log d\), \(A\mu\to0\) and \(As/d\to\infty\), giving the asserted lengths and the same bound on \(h_N\).
Apply (5) with the first \(d-s\) positions zero and discard the zero word.
By reciprocity, the series \(F=\sum_{i\ge0}u_i z^i\) of each extended solution has \(PF\) of degree below \(d\).
Its first \(d-s\) coefficients vanish, giving \(PF=z^{d-s}W\).
Different words give different \(W\).

Conversely suppose along a sequence with \(d\to\infty\) one has even one nonzero such \(W\) for each polynomial, with \(1\le s\le d\), \(U=d^{d/s}\) and \(N/(d\log U)\to\infty\).
The expansion of \(z^{d-s}W/P\) gives a nonzero integer solution through length \(N\) since \(P(0)=1\) and the numerator has degree below \(d\).
Equation (3) forces \(\mu\to0\) since \(\log d\le\log U\) and \(\log(N/d)=o(N/d)\).
Hence failure of the unrestricted gap is equivalent to existence of such a sequence even with \(s=o(d)\).
For the forward implication one may take \(s=\lceil d\sqrt{\mu+1/\log d}\rceil\) on shrinking records for all large \(d\).

## Assessment history

### Decision length

| Field | Value |
| --- | --- |
| date | 2026-12-29T18:21 |
| status | proved |
| reason | I accept the equivalences for every fixed exponent above one half and for numerators of vanishing relative degree. The volume bound also supplies the stated number of choices with prescribed zeros. The required upper bound on length is open. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Length criterion](#statement) | All fixed exponents above one half, both directions, restricted tests, (2) and the comparison. |
| argument | [Single solution](#single) | All windows in (3), the initial states, volumes and the short lengths. |
| argument | [Cube](#cube) | All lengths and bounds, prescribed zeros, absolute losses, upper bound and uniform asymptotic. |
| argument | [Shrinking sequences](#records) | Choice of length, discriminant term, strict records and arbitrary prescribed positions. |
| argument | [Numerators](#numerator) | Every permitted sequence of degree bounds, count, truncation, converse and sublinear choice. |
| dependency | [Recurrence](Yin_C_G0986_v1.md#count) | Integral extension, lattice coordinates, covolume and translate averaging. |
| dependency | [Growth](Yin_C_G0986_v2.md#growth) | Both bounds in (1), monotonicity of increments and the initial value. |
| dependency | [Gaussian bound](Yin_C_G0986_v2.md#bounds) | Alternative upper bound in (4) for a ball containing the coordinate cube. |
| dependency | [Records](Yin_C_G0933_v35.md#records) | Strict minima over all degrees through the given one, reciprocity and preservation of every power degree. |
| support | [Example](Yin_C_G0986_v4.md#example) | Length, bound, nonvanishing, positive limiting measure and unimodularity. |
| review | [R2723](../audits/reviews/Yin_R_G2723_v1.md#finding) | Independent review of both implications, all finite counts, the shrinking choices and the example. |

## Current assessment

[Selected decision](#decision-length)
