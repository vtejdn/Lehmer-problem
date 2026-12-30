---
author: Yin
---

# Independent review of the variation estimates for two decreasing sequences

## Finding

I found no gap in (1)–(3) or in the exclusion of (4) under the stated hypotheses of [C933 v244](../../claims/Yin_C_G0933_v244.md#statement).
I conducted this review for Sheng Yin at 2026-12-30T16:51 UTC as a delegated Codex reviewer in a fresh isolated context.
I had no role in developing the proof.
The delegation supplied project context and specified the checks.
I formed the finding from the entire mathematical body without consulting assessment history, prior reviews, development dialogue or author defenses.
The working file `mathematics/claims/Yin_C_G0933_v244.md` had SHA-256 `CE8578084C1828796B9544E14E721C671D641A7F192D3AE0E4454DA6F8A034EC`.

The [opening discussion](../../claims/Yin_C_G0933_v244.md#origin) motivates the choice of function and the comparison of the two sequences.
All quantities used in the proof are defined locally.
I checked the elementary calculus and convexity arguments directly and found no missing mathematical source or reliance on a separate Claim or literature audit.
This finding covers the intermediate real-variable result alone.
The arithmetic verification of (4) and any Task verdict lie outside its scope.

### Uniform estimates for the summands

I used odd \(p\ge17\) and \(L\ge\max(10,\log p)\) throughout.
Both sequences take values in \([0,p]\) by nonnegativity and normalization.
Thus \(L\ge\log p\) gives \(P_j\ge0\), including \(y_j=p\) with \(L=\log p\) and the separate convention at \(y_j=0\).
The common zero set ensures \(y>0\) when \(x\ge1/2\).
Differentiating \(\Psi\) gives \(1-(1+s)^{-2}\) and \(2(1+s)^{-3}\) for its first two derivatives.
The denominator in \(\Psi(cs)\) gives the stated quadratic scaling for \(c\ge1\), so midpoint convexity gives the factor two in the sum bound.

I obtained the displayed \(f''\) and \(f'(1)=-\lambda\), where \(1/3\le\lambda\le13/30\).
For \(0<y\le10\) one has \(f''(y)\ge2c_0\) with \(c_0=(2/9)10^{-7/3}(1-\log(10)/10)>0\).
For \(x\ge1/2\) the mixed term costs at most
\[
 \frac{c_0x}{2}(y-1)^2+\frac{\lambda^2}{2c_0x}(x-1)^2.
\]
Here \((1+|x-1|)/x\le3\), and the remaining quadratic term dominates \((c_0/4)\Psi(|y-1|)\).
Consequently one may take \(c=\min(c_0/4,1/12)\) and \(C=\max(11,3(13/30)^2/(2c_0))\) in (5).
Indeed, for \(x<1/2\) and \(0\le y\le10\) the right side before subtracting the error is at most \(1/2+13/30+9/12<11/6\), while \(\Psi(|x-1|)\ge1/6\).
This includes the common zeros.
For \(y>10\), the bound \(x\le2+\Psi(|x-1|)\) bounds the full right side by \(2-(y-1)/4<0\).
Averaging yields \(1-\bar P+cW\le CV\), which implies (1) since \(1-\bar P\ge0\).
When \(V=0\) both sequences must therefore be constant one.

### Drop indices and multiplicities

Write \(n=(p-1)/2\), so that the middle point is \(n+1\).
The left blocks end at \(\min(2m-1,n)\) and partition \(1,\ldots,n\).
Reflection of the drops gives exactly \(n+1,\ldots,p-1\).
For \(j\le n\) the telescoping sum for \(x_j-A\) uses drops \(j,\ldots,n\).
For \(j>n+1\) the sum for \(A-x_j\) uses \(n+1,\ldots,j-1\), whose reflected indices run from \(p+1-j\) to \(n\).
The middle point contributes zero.

With \(\rho=2^{-1/2}\) and \(q_k=(1-\rho)\rho^k\), convexity applied to \(s_k/q_k\) bounds \(\Psi(\sum_k s_k)\) by \(\sum_k\Psi(s_k)/q_k\).
One can combine all unused probability at zero, so this is a finite convex combination.
A block of scale \(m'\) receives at most \(m'2^{-k}\) points at scale \(m'2^{-k}\) on its own side.
Its averaged coefficient is thus at most \(h_I/(1-\rho)^2\), even for a truncated last block.
The mean of \(|x_j-A|\) dominates \(|1-A|\), so convexity and the sum bound give the first estimate of (2) with constant \(4/(1-\rho)^2\).

On the left, \(a+1\le m\) and \(b\ge\min(2m,n+1)\), so the range contains both points of every assigned drop.
Point reflection sends \([a+1,b]\) to \([p-b+1,p-a]\), as required.
For \(\ell=\lfloor m/8\rfloor\) the first enlarged left index exceeds \(3m/8\) and the last is at most \(\min(25m/8,3p/4+m/8)<p\).
Thus the enlarged ranges stay in \(1,\ldots,p\).
At a fixed \(j\) each left scale lies in \([j/4,4j]\), which contains at most five powers of two.
Applying the same count at \(p+1-j\) gives total multiplicity at most ten for both the enlarged and original ranges.

The \(\ell+1\) points ending at \(a+1\) control \((y_{a+1}-1)_+\), and the \(\ell+1\) points starting at \(b\) control \((1-y_b)_+\) by monotonicity.
At \(m=1\) the ranges are \([1,3]\) and \([p-2,p]\), so the argument includes the first and last drops.
Each group has at least \(m/8\) points even when \(\ell=0\).
Applying the sum bound to the two positive parts gives \(h_I\Psi(\omega_I)\le(32/p)\sum_{j\in J_I}\Psi(|y_j-1|)\), hence the second estimate of (2) with constant \(320\).

### Local sums

The group ending at \(a+1\) likewise gives \(h_Ix_{a+1}\le2h_I+(8/p)\sum_{j\in J_I}\Psi(|x_j-1|)\) by \(s\le1+\Psi(s)\).
By (5), \(Q_j\ge c\Psi(|y_j-1|)\) and its mean is \(\bar P-1+CV\le CV\).
The proposed \(D_I\) are nonnegative and sum to at most \(10(C+1)V\).
Since \(P_j\le Q_j+x_j+\lambda\le Q_j+3+\Psi(|x_j-1|)\) and \(b-a\le3m\) on both sides, the left side of (3) is at most \(11h_I+9D_I\).

### Order of the limits

Along any proposed sequence with \(p\to\infty\) and \(V>0\), let \(K\ge1\) be a common constant in the last bound of (4).
Let \(\delta\) denote the maximum in (4), with value zero for empty support.
The \(v_I\) contribute at most \(\sum_I h_Iv_I=o(V)\) to their weighted \(\Psi\) sum.
On \(E_I>h_I\) the weighted sum for \(u_I\) is at most \(2K\delta^{1/3}\sum_I E_I=o(V)\), since zero \(u_I\) contribute nothing.
On \(E_I\le h_I\) one has \(u_I\le2K(\omega_I/p)^{1/3}\).
For fixed \(A_0\ge1\), the case \(\omega_I\ge A_0u_I\) gives \(\Psi(u_I)\le\Psi(\omega_I)/A_0\) by convexity at zero.
Otherwise \(u_I>0\), so cubing and dividing by \(u_I\) gives \(u_I^2\le(2K)^3 A_0/p\).
Hence \(\Psi(u_I)\le(2K)^{3/2}\sqrt{A_0}\,u_I/\sqrt p\), with total weighted contribution \(o(V)\) for this fixed threshold.

Combining the two parts of (2) with \(W\le CV/c\) and dividing by the positive \(V\) at each index gives
\[
 1\le o_{A_0}(1)+\frac{8\cdot320 C}{(1-\rho)^2 c A_0}.
\]
The coefficient of \(1/A_0\) is absolute.
Choosing \(A_0\) larger than twice that coefficient and then taking the limit contradicts (4) for any fixed hypothesis constants, even along sequences with \(V\to0\).

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Two decreasing sequences](../../claims/Yin_C_G0933_v244.md#statement) | I checked the domains, normalization, zero conventions, interval definitions and quantifiers in (1)–(4). |
| [Finding](#finding) | [Variation of the measures](../../claims/Yin_C_G0933_v244.md#convex) | I checked the uniform constants for (5) in every range and the averaging step for (1). |
| [Finding](#finding) | [Drops and interval ends](../../claims/Yin_C_G0933_v244.md#intervals) | I checked both reflections, the dyadic weights, enlarged multiplicities, both estimates in (2) and the endpoint bound for the degrees. |
| [Finding](#finding) | [Local layer sums](../../claims/Yin_C_G0933_v244.md#cost) | I checked positivity, the total error budget and the local estimate in (3). |
| [Finding](#finding) | [Incompatible drop estimates](../../claims/Yin_C_G0933_v244.md#exclusion) | I checked every split in (4), the empty maximum and the limit for fixed threshold after normalization by \(V>0\). |
