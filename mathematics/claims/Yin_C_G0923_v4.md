---
author: Yin
---

# A degree-independent lower bound on the maximum quadratic coefficient norm over the first powers

<a id="spectrum"></a>
## The maximum up to a given depth

Let \(P\in\mathbb Z[X]\) be monic of degree \(d\ge2\), with unit constant term and positive logarithmic Mahler measure \(\mu\).
Retain the full lists in \(P_{[n]}(X)=\prod_i(X-\alpha_i^n)\), including repetitions.
For integers \(k\ge1\) put
\[
 S_P(k)=\max_{1\le n\le k}
       \left(\sum_{j=0}^d \bigl|[X^j]P_{[n]}(X)\bigr|^2\right)^{1/2}.
\]
There is an absolute \(c>0\) such that
\[
 \log S_P(k)\ \ge\
     c\max\{k\mu,\ \min(k,1/\mu)\}
     \ \ge\ c\sqrt k .                                                    \tag{1}
\]
More explicitly, \(\log S_P(k)\ge k\mu\), and
\[
 \log S_P(k)\ge
       \frac{\min(k,1/\mu)}{8e^{3/2}}-\frac14-\frac{\log2}{2}.               \tag{2}
\]
The same bounds hold for the [fractional and integral exterior-power completion statistics](Yin_C_G0923_v3.md#fractional).
No irreducibility, reciprocity or preservation of degree under powering is needed.

Indeed Parseval identifies each displayed coefficient norm with \(\|P_{[n]}\|_2\) for probability circle measure.
Jensen at \(n=k\) gives \(S_P(k)\ge e^{k\mu}\), and the two unit endpoints alone give \(S_P(k)\ge\sqrt2\).
For any prime \(p\) and \(pa\le k\) let \(M=(p+1)a\mu\).
The [first unequal coefficient bound on the full power lists](Yin_C_G0917_v5.md#powers) gives
\[
 4\int\log\max(|P_{[a]}|,|P_{[pa]}|)\,d\nu
                 \ge p^{1+v_p(a)}e^{-M}-1+2M .
\]
The reversal convention there preserves the modulus on the circle because the coefficients are real.
By Jensen the integral is at most
\(\tfrac12\log(\|P_{[a]}\|_2^2+\|P_{[pa]}\|_2^2)\).
Thus at least one of these two actual norms has logarithm at least
\[
        \tfrac14(p^{1+v_p(a)}e^{-M}-1+2M)-\tfrac12\log2 .                 \tag{3}
\]
For \(x=\min(k,1/\mu)\ge2\), take \(p=2\) and \(2a\) the largest power of two at most \(x\).
Then \(2a>x/2\), \(2^{1+v_2(a)}=2a\) and \(M=3a\mu\le3/2\).
This proves (2), whose right side is negative when \(x<2\).
Combining (2) with \(\log S_P(k)\ge(\log2)/2\) absorbs the additive constants and gives \(\log S_P(k)\gg x\).
If \(\mu\le1/k\), then \(x=k\); otherwise \(\max(k\mu,1/\mu)\ge\sqrt k\).
This proves (1).

For each exterior-power polynomial \(Q_j\), the cost of a nonnegative fractional completion is at least \(|s_n(Q_j)|\) simultaneously for \(1\le n\le k\), by the Ramanujan-sum bound in the cited fractional comparison.
These traces at each fixed \(n\) are the inner coefficients of \(P_{[n]}\) up to sign, so the Euclidean completion statistic including the two unit endpoints bounds \(S_P(k)\).
In conjunction with the [quadratic-norm upper bound](Yin_C_G0923_v3.md#aggregate), this gives the comparison
\[
 S_P(k)\le B_P^{\rm lin}(k)\le B_P(k)
     \le\sqrt2+k(1+\log k)^2 S_P(k) .                                    \tag{4}
\]

<a id="window"></a>
## The inverse-measure scale and what a small spectrum implies

For \(k\mu\le1\), (1) gives \(S_P(k)\ge e^{ck}\); more generally a fixed ceiling \(k\mu\le V\) gives the exponent \(ck/\max(1,V)\).
When \(1/k<\mu<1/\sqrt k\), the lower bound \(\log S_P(k)\gg1/\mu\) dominates \(k\mu\).
For \(\mu\ge1/\sqrt k\) the lower bound \(k\mu\) is already at least \(\sqrt k\).
The dyadic pair giving (2) has both indices between \(x/4\) and \(x\) when \(x\ge2\).
Only one member of the pair is required to satisfy (3).
The estimate at exactly \(n=k\) used in (1) is the separate Jensen bound.

Let \(W\) be any one of \(\log S_P(k),\log B_P^{\rm lin}(k),\log B_P(k)\).
Reducing \(c\) in (1) if necessary, \(W<ck\) implies \(k\mu>1\) and
\[
                       \frac{c}{W}\ \le\ \mu\ \le\ \frac Wk .                 \tag{5}
\]
Hence every subexponential sequence \(W=o(k)\) must have \(\mu\to0\) and \(k\mu\to\infty\).
Conversely the [short-depth construction along a shrinking sequence](Yin_C_G0923_v3.md#shallow) gives actual subexponential depths for irreducible small-measure units, without supplying any such sequence unconditionally.
In particular a bound \(S_P(k)\ge e^{ck}\) in the range \(k\mu\le1\) holds for all positive-measure integer units and does not by itself certify a uniform Lehmer gap.
Along any sequence \(k\to\infty\) for which \(W=O(\sqrt k)\), (5) forces \(\mu\asymp k^{-1/2}\).
Existence of this behavior is not established.

<a id="fibers"></a>
## A separate single-exponent estimate when powers lose degree

Suppose now that \(P\) is irreducible and \(\alpha\) is a root.
For \(n\ge1\) let \(F_n\) be the minimum of \(\alpha^n\), \(d_n=\deg F_n\) and \(s=d/d_n\).
At this individual exponent
\[
      \log\|P_{[n]}\|_2\ge s\log\|F_n\|_2
          \ge \tfrac12s\log3 .                                           \tag{6}
\]
For reciprocal \(P\), one can replace \(\log3\) here by \(\log5\).
Indeed all power fibers have size \(s\), whence \(P_{[n]}=F_n^s\), and monotonicity of \(L^r\) norms on the probability circle gives \(\|P_{[n]}\|_2=\|F_n\|_{2s}^s\ge\|F_n\|_2^s\).
The nontorsion integer unit minimum \(F_n\) has two unit endpoints and at least one nonzero interior integer coefficient, since a two-term monic unit polynomial has only roots of unity.
This proves (6).
For reciprocal \(P\), \(F_n\) is again reciprocal because inversion permutes its roots, with a negative reciprocal sign excluded by irreducibility and nontorsion.
If its squared coefficient norm were at most four, all its nonzero coefficients would have modulus one.
A three-term reciprocal polynomial of this kind is \(X^{2u}\pm X^u+1\), and a four-term one is \((X^u\pm1)(X^{d_n-u}\pm1)\) with the same sign in the two factors.
Both have only roots of unity, proving the stronger bound.
In particular measured subexponential growth at depth \(k\) forces every fiber size \(d/d_n\), \(1\le n\le k\), to be \(o(k)\) along the sequence.

## Assessment history

### Decision power-norm-floor

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:21 |
| status | proved |
| reason | The first unequal coefficient on a dyadic pair and Jensen's inequality give the unconditional lower bound. A separate multiplicity estimate applies at a single colliding power. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Maximum of the quadratic norms](#spectrum) | Maximum of the quadratic norms. |
| argument | [Inverse-measure scale](#window) | Inverse-measure scale. |
| argument | [Power fibers](#fibers) | Power fibers. |
| dependency | [First unequal coefficient on powers](Yin_C_G0917_v5.md#powers) | First unequal coefficient on powers. |
| dependency | [Exterior powers](Yin_C_G0923_v1.md#exterior) | Exterior powers. |
| dependency | [Fractional comparison](Yin_C_G0923_v3.md#fractional) | Fractional comparison. |
| dependency | [Aggregate upper bound](Yin_C_G0923_v3.md#aggregate) | Aggregate upper bound. |
| dependency | [Shrinking-measure depths](Yin_C_G0923_v3.md#shallow) | Shrinking-measure depths. |
| review | [Independent review of the lower bound and the power fibers](../audits/reviews/Yin_R_G1210_v1.md#finding) | Independent review of the lower bound and the power fibers. |

## Current assessment

[Selected decision](#decision-power-norm-floor)
