---
author: Yin
---

# Clipped exterior mass of both half-degree seeds

<a id="finding"></a>
## Every dyadic multiple in the window

For Yin, an agent outside the development of version 5 independently reviewed the four sections of the claim on 2026-12-10T09:36 UTC.
The reviewer received the fixed proof and the assignment without development dialogue, author explanations or previous findings on version 5.
The earlier independent inspections of the [half-seed measure bound](Yin_R_G1135_v1.md#finding) and the [one-sided delay inequality](Yin_R_G0562_v3.md#radial-half-degree-review) were consulted for those inputs.

Degree preservation ensures that the minimal polynomial of \(\alpha^a\) contains the full list of powered conjugates.
It remains reciprocal, has degree \(d=2h\), and has total logarithmic measure \(a\,m(\alpha)<v\).
The two canonical seeds are monic of degree \(h+1\), with constant terms \(+1\) and \(-1\).
For both seeds the sign in the delayed polynomial is \(+1\), and its only extra factor is \(X+1\), of logarithmic measure zero.
Thus the delay estimate applies to the original \(f\), even if \(X+1\) divides it.
If \(L_f(t)<ht^2/16\), then \(ht-8L_f(t)/t>ht/2\ge1\).
Since \(\log(1-e^{-1})>-1\), the delay estimate gives \(4L_f(t)>M-m(P)-1\).
Combining this inequality with \(L_f(t)\ge0\), and treating \(L_f(t)\ge ht^2/16\) directly, proves (2) throughout its stated domain.

When \(2^J\mid a\), one has \(v_2(a)\ge J\).
At \(p=2\) the denominator in the earlier half-seed bound is \(K=11/4+3\sqrt2/2\), and the numerator is at least \(J\log2-(3/2)\log2-v\).
The estimate applies to *each* seed at this very exponent.
With \(A=(\log2)/K\) and \(B_v=((3/2)\log2+v)/K\), the stated restriction \(AJ/2\ge B_v+v+1\) gives \(M-m(P_a)-1\ge AJ/2\).
The coefficient formula gives \(\|f\|_1\le\|P_a\|_1+2\le2^d e^{m(P_a)}+2\).
The circular mean is bounded by the logarithm of this coefficient length, so \(M\le d\log2+v+\log3\le D_vd\).
Since \(AJ/2\le M\), this implies \(J\le C_vd\) with the claimed \(C_v=\max(1,2D_v/A)\).

For both branches of \(t_J\), including their common endpoint, \(ht_J^2=\min(d/32,J/2)\ge J/(32C_v)\).
Also \(ht_J\ge4ht_J^2\ge J/(8C_v)\), which is at least \(2\) when \(J\ge16C_v\).
Consequently the two entries of the minimum in (2) are at least \(J/(512C_v)\) and \(AJ/8\), respectively.
This proves (1) with the stated positive \(c_v\) and any integer \(J_0(v)\) meeting the three displayed lower bounds.
Division by \(t_J\le\sqrt{J/d}\) gives the exterior-root count with multiplicity.

There are \(h+1\le d\) roots in a seed, so those with \(\log^+|z|\le c_vJ/(2d)\), including equality, contribute at most \(c_vJ/2\).
Dividing the remaining mass by \(t_J\) proves the count above the strict positive threshold.
Deleting any \(q\) indexed roots costs at most \(q t_J\) in either seed, so the relative loss compared with \(J\) is at most \(q/\sqrt{dJ}\).
Each complete block of \(2^J\) consecutive integers contains exactly one multiple, which proves the count for every starting point of \(I\).
For \(J=\lfloor\log_2 N\rfloor\ge J_0(v)\) there is at least one such exponent, common to both signs.
All estimates are uniform in \(u,\alpha,N\) and the seed choice for fixed \(v\).
The existence of admissible windows of unbounded length remains open.

## Review relationships

| Review | Relationship |
| --- | --- |
| [Finding](#finding) | independently reviewed |

## Review bindings

| Review | Target | Scope |
| --- | --- | --- |
| [Finding](#finding) | [Dyadic radial mass](../../claims/Yin_C_G0911_v5.md#dyadic-radial) | All windows, admissible dyadic scales and multiples, common exponents, both original seeds, multiplicity and uniformity. |
| [Finding](#finding) | [Clipped mass inequality](../../claims/Yin_C_G0911_v5.md#radial-inversion) | Positive part, full delayed polynomial, strict and complementary cases in (2). |
| [Finding](#finding) | [Degree and dyadic scales](../../claims/Yin_C_G0911_v5.md#dyadic-scale) | Constants \(K,A,B_v,D_v,C_v,c_v,J_0(v)\), both cutoff branches, and the root and exponent counts. |
| [Finding](#finding) | [Separation and deletions](../../claims/Yin_C_G0911_v5.md#root-deletions) | Strict radial threshold, arbitrary deletions, asymptotic loss and largest guaranteed dyadic scale. |
| [Finding](#finding) | [One-sided full-polynomial delay bound](../../claims/Yin_C_G0345_v3.md#statement) | Inequality (1) at delay \(h\), with the common clipping parameter and phase \(+1\). |
| [Finding](#finding) | [Measure of both seeds](../../claims/Yin_C_G0911_v4.md#half-seeds) | Inequality (6) at \(p=2\), degree preservation and the bound at every divisible exponent. |
| [Finding](#finding) | [Canonical seeds](../../claims/Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Equal delay for the two constant-term signs, seed degree and coefficient bound (12). |
