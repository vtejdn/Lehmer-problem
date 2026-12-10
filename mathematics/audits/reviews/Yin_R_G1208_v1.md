---
author: Yin
---

# Matching the first three normalized type IV coefficients

On 2026-12-10T15:15 UTC a reviewer independent of the development of G0914 physical version 13 checked its four sections and their fixed interfaces.
The reviewer had examined the negative-index block calculation in physical version 12 and received no development discussion for this three-coefficient criterion.

<a id="finding"></a>
## The endpoint criterion is both necessary and sufficient

Expanding \(1/y=z-2z^2+O(z^3)\) and \((1-z)U\) gives \(m_0=u_1-1\) and \(m_1=u_2+u_1-2\).
The integral constant coefficient \(-1\) of \(F\) makes both moments integral, and the normalization identity for \(U,V\) transfers agreement modulo \(z^3\) in either direction.
The only negative term in the genuine spectral representation contributes \(\gamma(\lambda-4)>0\) to \(4m_0-m_1\), while each compact pole contributes \(c_\xi(4-\xi)\ge0\).
This proves strict positivity of the integer \(B\), including when all compact contributions vanish.

The complete Pisot bracket, after removal of the factors at one, has multiplicative measure \(\tau\).
The uniform estimate for both signs and every delay at least two thus forces \(k=0\) for all sufficiently small positive \(\log\tau\), with an absolute cutoff independent of the seed.
If \(H\) and \(H^*\) shared a factor, irreducibility would make them scalar multiples, and the bracket would retain the forbidden exterior root \(\theta>\tau\).
The product of the moduli of the roots of \(H\) equals the positive integer \(|H(0)|\).
A positive root at or below \(1/\theta\) would force equality there and leave no other compact roots, yielding a reciprocal quadratic.
Evaluating the monic bracket at \(\theta\), above all its real zeros, now gives \(\sigma H(0)>0\).
Solving the two seed identities for \(P\) and dividing by the complete \(F\) gives the claimed formula for \(U\), hence \(q=|H(0)|\) and \(B=1+a-q^2\).

In the disk the single pole of \(H/H^*\) at \(1/\theta\) is removed by the displayed Blaschke factor, and the resulting real rational \(f\) has boundary modulus one.
The value at \(1/\tau\) lies strictly between zero and one and excludes a unimodular constant, so \(q/\theta<1\).
The derivative bound and the real two-point Schwarz–Pick inequality therefore apply with strictly positive denominators.
I expanded both factorizations independently. They give \(B\le(q+1)(1+1/\theta)(\theta-q)\) and \((1+1/\theta)(\theta-q)\le4+t\), respectively.
Integrality gives the automatic matching bound under the strict condition \((q+1)t<1\), and \(t\sim\mu^2\) gives the stated sequence consequence.

For an arbitrary strict cyclotomic comparison, the compact real spectrum and index-one realization pass an upper bound of one negative square to the polynomial moment form even if its cyclic subspace is degenerate.
Hermite interpolation separates the reduced jet blocks, so at most one can fail to be a simple positive residue.
The only exceptional types are a negative simple pole, either sign of a double pole, and a triple pole with positive highest coefficient.
With \(b\) at that pole, the rational function \((x-b)^2/(x+s)\) is nonnegative on the compact interval for \(s>0\), and the exceptional contribution is zero or the positive number \(a_3/(b+s)\).
For \(y=-s\) the disk branch is \(-1<z<0\), where \(Q_0\) and \(F_0\) retain their negative signs by the root and cyclotomic conditions.
Hence \(M_0(-s)>1/2\), giving \(L((x+s)^{-1})<1/2\) with the correct resolvent sign.
Division and passage to \(s=0\) give \(B\le(4-2b)m_0+b^2/2\), whose maximum for \(m_0\le0\) and \(0\le b\le4\) is \(8-4m_0=4(q+1)\).
Only the resulting scalar inequality needs a limit, which permits a pole at zero.

For the proposed endpoint, \(A(4)<0\), while at either simple zero of \(A\) the value of \(J\) is \(-(y-4)^2<0\).
Both quadratics are monic, giving the asserted strict nesting of the four roots.
When \(B<4(q+1)\), the positive value \(J(0)\) puts the lower two trace roots strictly inside \((0,4)\).
Their order under the angular coordinate gives strict alternating circle roots including the forced endpoints, with both exterior inverse pairs positive and in the required order.
At equality the lower root of \(J\) is zero and \(A(0)=8\), so the only common factor is one copy of \(z+1\).
Cancellation leaves four simple input roots on each side, alternating on the circle with the same strict exterior order.
In both cases the complete output is cyclotomic, and the expansion of \(A/C\) matches both moments.
As a supplementary check, I formed the integral pairs for all 140 admissible choices with \(1\le q\le7\) and verified the complete polynomial and the exact gcd in each case.
The construction works for every integer pair in the displayed range without any assumption that the pair is actually attained by a genuine Salem representation.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Coefficient criterion](../../claims/Yin_C_G0914_v13.md#criterion) | Exact number of matched coefficients, normalized pair, integrality and positivity of the deficit. |
| [Finding](#finding) | [Automatic matching](../../claims/Yin_C_G0914_v13.md#trigger) | Uniform delay-one reduction, sign at zero, disk map, both Schwarz–Pick bounds and the small-measure threshold. |
| [Finding](#finding) | [Necessity](../../claims/Yin_C_G0914_v13.md#necessity) | Degenerate cyclic subspaces, all compact jet types, resolvent sign, pole at zero and the endpoint maximum. |
| [Finding](#finding) | [Realization](../../claims/Yin_C_G0914_v13.md#realization) | Strict interior interlacing at degree five and endpoint cancellation at degree four. |
| [Finding](#finding) | [Strict comparison](../../claims/Yin_C_G0914_v10.md#prefix) | Input orientation, allowed complete outputs and definition of equality of a normalized prefix. |
| [Finding](#finding) | [Moment realization](../../claims/Yin_C_G0914_v10.md#index-one) | Compact spectrum in the strict comparison and the genuine negative exterior residue. |
| [Finding](#finding) | [Pisot seed](../../claims/Yin_C_G0904_v189.md#pisot) | Factorization of the complete output, root ordering and reversal identities. |
| [Finding](#finding) | [Uniform Pisot delay bound](../../claims/Yin_C_G0345_v30.md#statement) | Both signs, unrestricted seed and absolute gap for all delays at least two. |
| [Finding](#finding) | [Index of a jet](../../claims/Yin_C_G0914_v12.md#index) | Exact negative index of the reduced compact-pole form including higher orders. |
