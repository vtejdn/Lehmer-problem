---
author: Yin
---

# The Lehmer infimum from a single coefficient at arbitrarily slow prescribed depths

<a id="depth"></a>
## A depth assigned in advance as a function of the degree

Let \(f:\mathbb N\to\mathbb N_{\ge1}\) satisfy \(f(D)\to\infty\) and \(f(D)/D\to0\), with no monotonicity requirement.
For a reciprocal irreducible monic integer unit \(Q\) of positive logarithmic Mahler measure and degree \(D>2\), set \(k=f(D)\) and
\[
              H(Q,k)=[z^D]\bigl(Q_{[k]}(z)^2\bigr).
\]
Here the full power polynomial retains root multiplicities.
It is reciprocal with unit endpoints, so \(H(Q,k)\) equals its squared coefficient norm.
Then
\[
           \inf_Q \frac{\log H(Q,f(D))}{2f(D)}=\Lambda ,
\]
where \(\Lambda\) is the infimum of all positive logarithmic Mahler measures of integer polynomials.
In fact the same infimum is obtained for the normalized logarithm at \(k=f(D)\) of the maximum coefficient norm over \(1\le n\le k\), the [fractional completion statistic](Yin_C_G0923_v3.md#fractional), or the [integral completion statistic](Yin_C_G0923_v1.md#exterior).
For each fixed reciprocal seed \(P\) in this class, all four observations along its irreducible prime substitutions tend to its own measure.
Thus every hypothetical shrinking sequence can be realized at any one such depth profile chosen before the seeds, including a function growing arbitrarily slowly.
These realizations allow degree loss at later powers.

<a id="substitution"></a>
## Exact invariance before the first prime multiple

Fix such a seed \(P\) of degree \(d\) and write \(Q(z)=P(z^\ell)\), \(D=\ell d\), for an odd prime \(\ell\).
All sufficiently large primes give irreducible \(Q\), as in the [single-prime completion examples](Yin_C_G0923_v2.md#blocks).
For completeness, for any root \(\alpha\) and \(K=\mathbb Q(\alpha)\), reducibility of \(X^\ell-\alpha\) over \(K\) gives a root \(\beta\) of a factor of degree \(t<\ell\).
Then \(N_{K(\beta)/K}(\beta)^\ell=\alpha^t\), and Bézout for \(t,\ell\) makes \(\alpha\) an \(\ell\)-th power in \(K\).
Its potential roots have height \(h(\alpha)/\ell\), are algebraic units of bounded degree and are nontorsion.
Only finitely many such primes are possible, since bounded degree and height bound all coefficients of the monic minimum and the heights of these roots are distinct.
For other primes adjoining an \(\ell\)-th root multiplies the degree by \(\ell\), as required.

For \(\ell\nmid n\) raising to power \(n\) permutes the \(\ell\)-th roots of unity and gives
\[
           Q_{[n]}(z)=P_{[n]}(z^\ell),\qquad
           Q_{[\ell t]}(z)=P_{[t]}(z)^\ell\quad(t\ge1).
\]
In particular the full coefficient norms before \(n=\ell\) agree.
At exterior index \(j\), the trace at \(n<\ell\) is zero unless \(j=\ell i\), in which case it equals the exterior trace at index \(i\) for \(P\).
Indeed the inner polynomial coefficients are the signed elementary symmetric functions, and \(j\) and \(i\) have the same parity for odd \(\ell\).
The [truncated Euler targets](Yin_C_G0923_v1.md#completion) are determined by those traces up to the specified depth; the [integer and fractional minimizations](Yin_C_G0923_v2.md#dual) are zero for the zero target and unchanged for identical targets.
Consequently both exterior completion statistics agree exactly with the seed statistics at every \(k<\ell\).

For \(k=f(\ell d)\) we have \(k\to\infty\) and eventually \(k<\ell\).
For every \(n\ge1\), Jensen and the linear-factor bound give
\[
        e^{n m(P)}\le \|P_{[n]}\|_2\le\|P_{[n]}\|_\infty
             \le 2^d e^{n m(P)} .
\]
The [integral exterior bound](Yin_C_G0923_v1.md#exterior) at the seed degree gives
\(B_P(k)\le2^{d+1}k(1+\log k)^2e^{km(P)}\).
The other three statistics, using \(\sqrt{H}\) for the single coefficient, lie between \(e^{km(P)}\) and \(B_P(k)\).
Their normalized logarithms therefore tend to \(m(P)\).
For every test input Jensen also gives the lower bound \(m(Q)\ge\Lambda\).
Taking infima and using the [restriction to reciprocal irreducible units](Yin_C_G0916_v10.md#reciprocal-gap) proves the claimed equalities.

<a id="jump"></a>
## The next power can change the normalized statistic by a fixed amount

For the same fixed seed, take \(k=\ell-1\) and then \(k=\ell\), as the prime grows.
At the first depth the four normalized observations above tend to \(m(P)\).
At the second they all tend instead to \(\log\|P\|_\infty\).
For the single coefficient this follows from
\[
             \|Q_{[\ell]}\|_2^{1/\ell}
                  =\|P\|_{2\ell}\ \longrightarrow\ \|P\|_\infty
\]
on the probability circle.
All previous powered norms are bounded by \(2^d e^{(\ell-1)m(P)}\).
Thus the maximum has the same new rate, since \(\|P\|_\infty>e^{m(P)}\).
The strict inequality holds because a polynomial with distinct nonzero endpoint terms cannot have constant boundary modulus: its squared modulus has a nonzero Fourier coefficient at the degree.
The [coefficient-norm upper estimate](Yin_C_G0923_v3.md#aggregate) and the [fractional trace lower bound](Yin_C_G0923_v3.md#fractional) squeeze both completion statistics between this maximum and a polynomial in \(\ell\) times the maximum.
This proves the second limiting rate.

In particular, if \(\Lambda=0\), there are irreducible reciprocal units \(Q_i=P_i(z^{\ell_i})\) with true measures tending to zero for which the four normalized logarithms tend to zero just before \(\ell_i\) and stay bounded away from zero at \(\ell_i\).
Indeed \(\|P_i\|_\infty\ge\|P_i\|_2\ge\sqrt2\) by the two endpoints, and the prime for each fixed seed may be chosen large enough for both limiting estimates.
This jump uses the full multiplicities at the first multiple of the substitution prime and does not assert the same phenomenon for degree-preserving seeds.

## Assessment history

### Decision one-coefficient-prescribed-depth

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:25 |
| status | proved |
| reason | Prime substitution preserves the seed statistic exactly before the first multiple. The fixed-seed norm limit gives the global infimum at each prescribed sublinear depth and the first multiple produces a different limit. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Prescribed depth](#depth) | Prescribed depth. |
| argument | [Substitution](#substitution) | Substitution. |
| argument | [First collision](#jump) | First collision. |
| dependency | [Euler targets](Yin_C_G0923_v1.md#completion) | Euler targets. |
| dependency | [Exterior completion](Yin_C_G0923_v1.md#exterior) | Exterior completion. |
| dependency | [Completion programs](Yin_C_G0923_v2.md#dual) | Completion programs. |
| dependency | [Prime substitutions](Yin_C_G0923_v2.md#blocks) | Prime substitutions. |
| dependency | [Aggregate upper bound](Yin_C_G0923_v3.md#aggregate) | Aggregate upper bound. |
| dependency | [Fractional trace inequality](Yin_C_G0923_v3.md#fractional) | Fractional trace inequality. |
| dependency | [Reciprocal infimum](Yin_C_G0916_v10.md#reciprocal-gap) | Reciprocal infimum. |
| review | [Independent review of invariant coefficients and the consecutive-depth jump](../audits/reviews/Yin_R_G1211_v1.md#finding) | Independent review of invariant coefficients and the consecutive-depth jump. |

## Current assessment

[Selected decision](#decision-one-coefficient-prescribed-depth)
