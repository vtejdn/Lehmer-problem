---
author: Yin
---

# Review of the degree-independent lower bound for the powered coefficient norms

At 2026-12-10T15:14 UTC the reviewer checked the three submitted sections and their fixed source interfaces.
The reviewer previously checked the aggregate and short-depth bounds in physical version 3 and contributed the fractional comparison in that version.
The reviewer did not develop the present dyadic lower bound, its inverse-measure consequences or the fiber estimate, and received the submitted argument without a development discussion.

<a id="finding"></a>
## The dyadic pair, the inverse-measure scale and the individual fibers

All three sections hold with the stated hypotheses and constants.
For each full powered list, including repetitions, the log geometric mean is \(n\mu\) and the quadratic boundary mean is its Euclidean coefficient norm.
The two unit endpoints give \(\log S_P(k)\ge b=(\log 2)/2\) independently of the Jensen lower bound \(k\mu\).
The first-unequal-coefficient estimate applies to the two constant-one reversals, whose moduli equal those of the corresponding polynomials at the same angle because the coefficients are real.
For the integral \(H\) of the logarithm of their maximum, concavity of the logarithm gives
\[
  2H\le \log\!\left(\|P_{[a]}\|_2^2+\|P_{[pa]}\|_2^2\right)
      \le 2\log S_P(k)+\log 2 .
\]
The final inequality holds also with \(S_P(k)\) replaced by the maximum of these two norms, giving the claimed individual alternative.
If \(x=\min(k,1/\mu)\ge2\), set \(2a=2^{\lfloor\log_2 x\rfloor}\).
Then \(x/4<a\le x/2\), \(2^{1+v_2(a)}=2a>x/2\), and \(3a\mu\le3/2\).
Consequently (2) holds with slope \(A=1/(8e^{3/2})\) and additive loss \(B=1/4+b\).
For \(x<2\) its right side is negative.
The maximum of \(b\) and \(Ax-B\) is at least \(Abx/(B+b)\), by taking a convex combination, so the absolute multiplicative constant also covers all small \(x\).
If \(k\mu\le1\) then \(x=k\), and otherwise \(\max(k\mu,x)=\max(k\mu,1/\mu)\ge\sqrt k\).

For the completion comparison, every feasible nonnegative real vector of cyclotomic multiplicities has cost at least the modulus of each trace through depth \(k\), since a Ramanujan sum has modulus at most the number of summands.
For a common \(n\), the traces in all exterior degrees are the signed interior coefficients of \(P_{[n]}\).
Adjoining both endpoints and taking the maximum over \(n\le k\) gives the first inequality of (4).
Integer vectors are feasible real vectors, and the fixed aggregate bound supplies the last inequality with its stated \(\sqrt2\) and \(k(1+\log k)^2\).

If \(k\mu\le V\), then \(x\ge k/\max(1,V)\).
For any of the three logarithmic statistics \(W\), the strict inequality \(W<ck\) excludes \(k\mu\le1\) and gives \(W\ge c/\mu\) and \(W\ge k\mu\).
Thus \(W=o(k)\) forces both \(\mu\to0\) and \(k\mu\to\infty\); if \(W=O(\sqrt k)\) as \(k\to\infty\), the same estimates bound \(\mu\sqrt k\) above and away from zero.
The source supplying subexponential examples assumes a shrinking sequence of irreducible noncyclotomic units.
The result gives no unconditional existence of that sequence or of square-root growth.

For the irreducible case every embedding of the separable power field admits exactly \(s\) extensions to the original field, so the full polynomial is \(F_n^s\).
Monotonicity of probability-space norms gives \(\log\|F_n^s\|_2=s\log\|F_n\|_{2s}\ge s\log\|F_n\|_2\).
A nontorsion monic unit minimum has an interior nonzero integer coefficient, yielding squared norm at least three.
When inversion preserves the roots of \(P\), it preserves the roots of \(F_n\).
The negative reciprocal sign would force a root at \(1\), excluded by irreducibility and nontorsion.
Squared norm at most four would hence require unit-modulus coefficients on a reciprocal support of three or four terms.
The three-term support gives \(X^{2u}\pm X^u+1\), which divides \(X^{6u}-1\).
The four-term support gives \((X^u+\delta)(X^{d_n-u}+\delta)\), with the same \(\delta\in\{-1,1\}\) in both factors.
Both are torsion cases, so the improved squared norm is at least five.
The single-exponent inequalities therefore bound the largest fiber multiplicity through depth \(k\) by \(2\log S_P(k)/\log3\), giving the asserted uniform \(o(k)\) consequence.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Maximum of the quadratic norms](../../claims/Yin_C_G0923_v4.md#spectrum) | Hypotheses, full lists, normalization, pairwise inequality, dyadic choice, absolute constants and both completion comparisons. |
| [Finding](#finding) | [Inverse-measure scale](../../claims/Yin_C_G0923_v4.md#window) | Window ranges, location of the pair, inversions for all three statistics and conditional sequence statements. |
| [Finding](#finding) | [Power fibers](../../claims/Yin_C_G0923_v4.md#fibers) | Field multiplicity, reciprocal classification, norm constants and the maximum over the whole prefix. |
| [Finding](#finding) | [First unequal coefficient on powers](../../claims/Yin_C_G0917_v5.md#powers) | Same-angle reversal, full-list multiplicities and substitution of the measured dyadic pair. |
| [Finding](#finding) | [Exterior powers](../../claims/Yin_C_G0923_v1.md#exterior) | Exterior traces identify all interior coefficients at a common exponent. |
| [Finding](#finding) | [Fractional comparison](../../claims/Yin_C_G0923_v3.md#fractional) | Reuse of the trace lower bound for nonnegative real multiplicities through depth \(k\). |
| [Finding](#finding) | [Aggregate upper bound](../../claims/Yin_C_G0923_v3.md#aggregate) | Explicit factor in the comparison with the integer completion cost. |
| [Finding](#finding) | [Shrinking-measure depths](../../claims/Yin_C_G0923_v3.md#shallow) | Conditional existence of subexponential depths for a shrinking sequence of irreducible units. |
