---
author: Yin
---

# Nearest signed cyclotomic corrections on an \(L^2\) ball

On 2026-12-10 at 13:05 UTC an agent outside the development of G0912 version 8 independently reviewed the local attainment section prepared for that version.
The reviewer used the submitted section, its lattice definitions and the fixed divisor inversion argument in version 7.
At 13:10 UTC the reviewer checked that the registered version reproduces the reviewed attainment section verbatim, along with the lattice definitions and norm bound it uses from the preceding section.
The reviewer had previously reviewed the distinct closure and variance results in version 5.
No proof-development discussion, author explanation or previous finding on the new argument was supplied.

<a id="finding"></a>
## A finite list contains every optimizer throughout the stated closed ball

The argument proves attainment and the uniform finite-list assertion for every real \(f_0\in L^2\) and \(0\le r<1/(2\sqrt2)\).
The larger space of target functions requires no degree bound, parity or centering assumption on \(f\).

### Applicability of the divisor estimate

If \(g=\sum_n b_nL_n\) competes with zero for some \(f\) in the ball, then \(\|g\|_2\le2(\|f_0\|_2+r)\).
The only Fourier coefficients inverted are those of \(g\), which is real, even and mean zero.
With \(a_n=-2\widehat g(n)\) for \(n>0\), Parseval gives \(\|a\|_{\ell^2}=\sqrt2\|g\|_2\).
Take \(B=\max(1,2\sqrt2(\|f_0\|_2+r))\) and \(H=\lceil4B^2\rceil\).
In \(b_n=\sum_{h\mid n}\mu_{\rm M}(h)a_{n/h}/h\), the terms with \(h>H\) have absolute sum at most \(B/\sqrt H\), by Cauchy–Schwarz with distinct \(n/h\).
Since every nonzero \(b_n\) is an integer of modulus at least one, its modulus is bounded by twice the modulus of the sum with \(h\le H\).
The finite sum of dilation operators on \(\ell^2\) has norm at most \(1+\log H\).
Thus \(\sum_n b_n^2\le4B^2(1+\log H)^2\), uniformly bounding both the number of occupied indices and each signed amplitude.
This is precisely the norm-dependent part of the version 7 argument needed for the new domain.

### Tail removal and attainment

Fix a prefix \(g_*\) in increasing order of its occupied indices.
The \(L^2\) Fourier tail of \(f_0+g_*\) tends to zero, so one can choose an index \(N\) beyond the prefix with projected norm less than \(1/(2\sqrt2)-r\).
Contractivity of that orthogonal projection gives \(\|\Pi_{|j|\ge N}(f+g_*)\|_2<1/(2\sqrt2)\) simultaneously for the entire closed ball.
A nonzero suffix \(h\) starting at or after \(N\) has no Fourier support below \(N\) in absolute index.
At its first occupied index the coefficient is \(-b_n/2\), and the equal contribution from the negative frequency gives \(\|h\|_2^2\ge1/2\).
Consequently its squared cost over the prefix alone is at least
\[
       \|h\|_2\big(\|h\|_2-2\|\Pi_{|j|\ge N}(f+g_*)\|_2\big)>0 .
\]
The strict inequality remains true on the boundary of the ball because the cutoff for \(f_0+g_*\) was chosen strictly.

At each retained prefix, the next occupied index below its cutoff has finitely many possibilities with finitely many possible amplitudes.
The uniform support bound provides a finite maximum depth, and all stopping prefixes, including zero, can be included in one list independent of \(f\).
For a competitive correction outside this list, the first cutoff violation gives a prefix in the list with strictly smaller cost.
Every noncompetitive correction has strictly larger cost than zero.
Taking the minimum on the finite list therefore achieves the full infimum and retains every attaining correction.
This review concerns local attainment only.
The prime-dilation identities and the numerical Lehmer-polynomial application fall outside its scope.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Local attainment](../../claims/Yin_C_G0912_v8.md#attainment) | Uniform norm and support bounds, common cutoff at each prefix, strict suffix removal, finite search tree and all minimizers. |
| [Finding](#finding) | [Lattice definitions](../../claims/Yin_C_G0912_v8.md#dilation) | Only the definitions of \(L_n,\mathcal L,\rho\) and the norm floor at the first occupied coefficient used by the attainment section. |
| [Finding](#finding) | [Norm-dependent divisor inversion](../../claims/Yin_C_G0912_v7.md#finite) | Positive-frequency normalization, finite divisor sum, and support and amplitude bounds for a lattice element of bounded norm. |
