---
author: Yin
---

# Review of localized polynomial approximation at the trace poles

At 2026-12-10T17:15 UTC the reviewer independently examined all four sections of registered G0911 physical version 17 and the fixed mathematical interfaces listed below.
The reviewer worked on other resultants and on trace ordering for the negative plastic sequence and did not participate in developing this approximation argument.
The mathematical inputs were the registered proof and its cited interfaces, without the development discussion of version 17.

<a id="finding"></a>
## Residue estimates, lower bounds and the degree threshold

The construction provides a single admissible polynomial and permits poles on the integration circle.
Reciprocity and equal degrees ensure that the quotient is real and even on the circle away from its finitely many poles.
The outside and inside partial fractions reduce to the stated one-sided kernel after removal of constants, including \(s=0\) on the outside branch.
For \(m\le K/2\) the degree \(m\lfloor K/m\rfloor\) lies between \(K/2\) and \(K\).
The normalization at \(v=e^s\) makes the division exact, also at \(s=0\).
The denominator mean is at least \(e^{s(L-1)/2}\), and the numerator mean has modulus at most \(\min(1,\pi/(L\delta))\).
The distance from one to the segment from zero to \(e^{i\delta}\) is \(\sin\delta\) for \(0\le\delta\le\pi/2\) and one afterwards, giving a fixed multiple of \(\delta\).
These estimates give the margin \(e^{-Ks/4}\) and the two-region bound in the text.
The inner logarithmic integral is at most \(C(m/K)(1+\log(1+CX/m))\).
The outer error integral is at most \(CU 2^{-m}/m\), and \(X2^{-m}\) is bounded by the choice of \(m\).
The first term is \(O((1+\log^2(1+X))/K)\), including bounded \(X\).
When \(m>K/2\), \(K\ll1+\log(1+X)\) and \(U\le X\), so the rough one-kernel bound \(O(1+\log(1+U))\) also suffices.
Rotation and reversal preserve Haar measure.
Summing errors costs the sum of their logarithmic integrals by the product bound, and taking the real even part costs at most twice this total, independently of overlaps of pole neighborhoods.
The final change to \(\log(1+u^2)\) costs at most a further factor two.

The product of \(|B(\beta)|\) is the resultant modulus, and the product of \(|A'(\beta)|\) is the discriminant modulus because \(A\) is monic and squarefree.
The factors \(|\beta|\) have product one.
Squaring the Vandermonde row-norm bound gives precisely \(d^d e^{(2d-2)m(A)}\).
Writing \(\log w_\beta=-\log d+cds_\beta+\log(d w_\beta e^{-cds_\beta})\) cancels the \(d\log d\) term, and reciprocity gives \(\sum s_\beta=2m(A)\).
The stated first-moment estimate follows for all \(c\ge0\).
At \(K\asymp d\), a bounded squared-logarithm average proves the required bounded approximation on that pair.
A bounded number of circle poles with \(d w_\beta\le e^{C\sqrt d}\) contributes \(O(1)\) after division by \(K\).
The interval implication requires uniform selection and estimates on all its eligible inputs.

In the level-set lower bound, the exceptional set has positive measure when \(0<u<M\).
For its probability measure \(e\le1/8\), the choice \(r=1-4e\) puts at most \(1/2\) of any radius-\(r\) Poisson probability on that set.
The maximum principle on \(z^nQ(r/z)\), evaluated at radius \(r\), gives \(M_r\ge r^nM\).
Poisson domination for \(\log|Q|\) then gives \(\log(M/u)\le-2n\log r\ll ne\).
Integration over the logarithmic thresholds yields (2) in both regimes \(J\le n\) and \(J>n\).
For \(A=z^2+1\) the two residues have \(w=M/2\) and the scaled error polynomial has degree at most \(2K+2\) and modulus \(M/2\) at \(i\).
Since \(|A|\le2\), its positive logarithm is bounded by the error integrand.
For \(M\ge\max(4,K)\) the constructed upper estimate is \(O((\log M)^2/K)\) and \(T=1\) gives \(O(\log M)\) by integration at the two simple cosine zeros.
For a general powered pair, multiplying back by \(A\) adds at most \(\int\log^+|A|\) to the integral of the positive logarithm of the error.
This gives the final necessary bound after adjusting the absolute constant, including \(J=0\).

In the genuine family, the full power identity for \(F_N=(z-1)P_N\) supplies \(G_{N,p}\) up to sign with coefficient one-norm at most \(6^p\).
At a compact root the derivative of \(z^N-g/f\) has modulus at least \(N-O(1)\), and multiplication by \(f\) keeps a fixed lower bound relative to \(N\).
At the outer root \(\alpha\to\theta>1\), the term \(\alpha^N f'(\alpha)\) dominates the \(O(N)\) remainder.
Since \(d=N+2\), the crude numerator bound grows by at most a fixed additional power of \(\alpha\).
Reciprocity sends a residue at \(\alpha\) to its negative divided by \(\alpha^2\) at \(1/\alpha\), so the normalized residue moduli agree there.
The compact and exterior-pair contributions give the stated upper estimate uniformly for \(K\ge d\), since \((\log d)^2/d\) is bounded and \(\log K=\log d+\log(K/d)\).

The nonzero eliminants have finitely many circle zeros, so the required positive-length closed arc can avoid their powered images and one simultaneously for the whole fixed set.
On its preimage each \(|H(w)^p-H(w^p)|\) is bounded below, and the factorization of a difference of \(p\)-th powers of unit numbers bounds it above by \(p|w^N-H(w)|\) when \(w^p=\beta\) is a circle root of \(A\).
All the factors \(F_N(w)\), and hence the product \(G_{N,p}(\beta)\), have a fixed lower bound there.
The phase derivative \(N+O(1)\) gives both \(\gg_S d\) selected points and pairwise separation \(\gg1/d\).
For any trial polynomial the shifted numerator has degree at most \(d+1+2K\), and division by the circle bound six for \(F_N\) gives the comparison integral.
The positive trigonometric polynomial factors using exterior zeros because it has no circle zero and its zeros after clearing the actual Laurent order occur in conjugate-reciprocal pairs.
The constant case has the same factorization.
For \(|v|\le1\) one has \(4|1-rv|^2-(1+r)^2|1-v|^2\ge0\), for example by the maximum principle applied to \((1-v)/(1-rv)\), whose maximum on the circle is \(2/(1+r)\).
The loss in moving the logarithm inward is \(O(n(1-r))\), so a sufficiently small fixed constant in \(1-r=c'_S/n\) preserves a positive lower bound.
At each boundary direction, the separated Poisson kernels sum to \(O_S(n+d)\) by grouping distances in intervals of width \(1/d\).
The nonnegative boundary logarithm can be integrated against this majorant, yielding the claimed lower estimate uniformly in the trial coefficients.
The common lower bound rules out convergence to zero along any subsequence with bounded \(K/d\), while the upper bound tends to zero if \(K/d\to\infty\).
This sharp degree threshold applies to the stated positive-limit family and every choice from the fixed finite set of powers.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Common approximation](../../claims/Yin_C_G0911_v17.md#approximation) | Single-pole kernels, both degree regimes, radial gain, summation and real even symmetrization. |
| [Finding](#finding) | [Residues and resultant](../../claims/Yin_C_G0911_v17.md#resultant) | Discriminant, normalized residue products, first moment and proportional-degree costs. |
| [Finding](#finding) | [Single-pole lower bound](../../claims/Yin_C_G0911_v17.md#sharp) | Level-set estimate, circle-pole example, sharp ranges and evaluation on genuine inputs. |
| [Finding](#finding) | [Finite powers on the plastic family](../../claims/Yin_C_G0911_v17.md#plastic) | Derivative bounds, selected compact roots, outer factor, Poisson sampling and uniform two-sided degree threshold. |
| [Finding](#finding) | [Approximation criterion](../../claims/Yin_C_G0911_v15.md#interval) | Required real polynomial, degree scale and uniform bounded integral on the fixed measure interval. |
| [Finding](#finding) | [Salem inputs](../../claims/Yin_C_G0905_v3.md#sign-data) | Irreducibility, exterior pair, positive limiting measure and full-degree powers. |
| [Finding](#finding) | [Untwisted eliminant](../../claims/Yin_C_G0905_v4.md#eliminant-limit) | Fixed polynomial for each exponent and its nonvanishing by the linear coefficient. |
| [Finding](#finding) | [Circle phase grid](../../claims/Yin_C_G0905_v2.md#phase-grid) | Counts on a fixed arc, uniform spacing, absence of the removed root and derivative size. |
