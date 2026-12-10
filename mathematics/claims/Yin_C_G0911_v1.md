---
author: Yin
---
# Frobenius growth in a prescribed interval of Mahler measures

<a id="window"></a>
## A sufficient boundedness theorem on one positive interval

Fix \(0<u<v<\infty\) and a nonempty finite set \(S\) of primes.
For a nontorsion algebraic unit \(\beta\), use its minimal polynomial \(P\), degree \(d\), and total logarithmic measure \(m(\beta)=\log M(P)\).
Write \(D_p(\beta)=\prod_{i=1}^d P(\beta_i^p)\).
Call a unit degree-preserving under powers if \(\deg(\beta^b)=d\) for every \(b\ge1\).

Suppose that for every reciprocal nontorsion unit \(\beta\) which preserves degree under powers and satisfies \(u<m(\beta)<v\), some \(p\in S\) satisfies
\[
                        d^{-1}\log|D_p(\beta)|\le B_p.                \tag{1}
\]
The constants \(B_p\) can be arbitrary finite real numbers.
Choose nonnegative integers \(j_p\) such that \((j_p+1)\log p>B_p\) and put \(A=\prod_{p\in S}p^{j_p}\).
Then every integer polynomial \(F\) with \(m(F)>0\) satisfies
\[
                  m(F)\ \ge\ \min\{\log 2,\log\theta,(v-u)/A\},       \tag{2}
\]
where \(\theta>1\) is the real root of \(X^3-X-1\).
In (1) the interval may be fixed in advance far from zero.
The boundedness hypothesis on that interval is open.

<a id="digits"></a>
## Powering and the degree-normalized floor

Write \(P_{[b]}\) for the monic polynomial of the full list of \(b\)-th powers of the roots of a monic integral \(P\).
For every positive integer \(a\), \(p\) prime, and \(j=v_p(a)\),
\[
                  P_{[pa]}\equiv P_{[a]}\pmod{p^{j+1}}.              \tag{3}
\]
Indeed the coefficient map for powering by \(p\) is a vector of integral polynomials, each congruent modulo \(p\) to the \(p\)-th power of its corresponding input coefficient.
Thus it fixes integral inputs modulo \(p\) and sends coefficient vectors congruent modulo \(p^s\) to vectors congruent modulo \(p^{s+1}\) for \(s\ge1\).
This follows by subtracting the corresponding \(p\)-th powers and the two multiples of \(p\) of integral polynomials.
Start with \(P_{[a/p^j]}\) and iterate the contraction \(j\) times after the first congruence.
This uses the [power-polynomial digit estimate](Yin_C_G0904_v244.md#digits).

For a degree-preserving nontorsion unit \(\alpha\), take \(\beta=\alpha^a\).
Then \(P_{[a]}\) is the minimal polynomial of \(\beta\).
In the full product defining \(D_p(\beta)\), interchange the two monic polynomials of the resultant, up to sign, and evaluate \(P_{[pa]}\) at the roots of \(P_{[a]}\).
By (3), each value belongs to \(p^{j+1}\) times the algebraic integers, and their product divided by \(p^{(j+1)d}\) is a rational integer.
Nonvanishing follows because \(p\)-th powering increases the positive height of \(\beta\) whereas Galois conjugacy preserves it.
Therefore
\[
                 d^{-1}\log |D_p(\alpha^a)|\ \ge\ (j+1)\log p.       \tag{4}
\]
All exponents \(a\) are allowed, including those divisible by several of the chosen primes.

To prove (2), factor \(F\) over the integers and discard the zero roots.
A leading coefficient or a nonzero constant term of absolute value at least two costs at least \(\log2\) for an associated primitive irreducible factor with that coefficient, and nontrivial scalar content costs at least \(\log2\).
Hence for \(0<m(F)<\log2\) one may select a nontorsion algebraic unit of positive logarithmic measure at most \(m(F)\).
Apply the [degree-preserving descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) to select a degree-preserving unit \(\alpha\) of no greater positive measure.
If \(m(F)<\log\theta\), the [nonreciprocal measure bound](../audits/literature/Smy08/Yin_U002.md#smy08-u002) makes \(\alpha\) reciprocal.
Its positive powers remain reciprocal and preserve degree, so \(m(\alpha^a)=a m(\alpha)\).
If also \(m(F)<(v-u)/A\), choose \(a=A(\lfloor u/(A m(\alpha))\rfloor+1)\).
This puts \(u<a m(\alpha)<v\), while (4) exceeds \(B_p\) at every \(p\in S\).
This contradicts (1).

<a id="finite-test"></a>
## An arbitrary lower bound for a finite signed correlation suffices

For each \(p\in S\) fix \(c_p>0\), and for each \(d\) choose any integer \(N_p(d)\ge\max\{2,c_p d\}\).
Use the [finite reflected-moment sum](Yin_C_G0909_v1.md#finite-band) \(T_{p,N}\).
In the same interval and on the same units, it suffices that some \(p\in S\) satisfy \(T_{p,N_p(d)}(\beta)\ge-C_p\) for fixed finite \(C_p\).
Indeed the [majorant transfer before inserting the arithmetic floor](Yin_C_G0909_v1.md#transfer) gives
\[
 d^{-1}\log |D_p(\beta)|
 \ \le\ (p+1)m(\beta)+\frac{d\log2}{N_p(d)}-T_{p,N_p(d)}(\beta).
\]
Thus (1) holds with \(B_p=(p+1)v+(\log2)/c_p+C_p\).
The constants \(c_p\) need not exceed one, and the \(C_p\) need not beat the fixed threshold on original small-measure records.
The hypothesis concerns every eligible unit in the interval, including large powers of lower-measure generators.

<a id="simultaneous"></a>
## What failure of the gap would force at every positive measure

If the unrestricted Lehmer gap fails, then for any \(t>0\) there exists a sequence of reciprocal nontorsion units \(\beta_i\), all degree-preserving under powers, with \(t<m(\beta_i)<t+1/i\) and degrees \(d_i\to\infty\), such that for every fixed prime \(p\)
\[
 \frac{\log|D_p(\beta_i)|}{d_i}\longrightarrow+\infty,\qquad
 T_{p,N_p(d_i)}(\beta_i)\longrightarrow-\infty                       \tag{5}
\]
for any prescribed bandwidths as above (or any such choices made subsequently).
For each \(i\), let \(A_i=\prod_{p\le i}p^i\) over primes, and use descent and the nonreciprocal bound to choose an original \(\alpha_i\) with \(0<m(\alpha_i)<\min\{\log\theta,1/(iA_i)\}\).
Choose \(a_i=A_i(\lfloor t/(A_i m(\alpha_i))\rfloor+1)\) and set \(\beta_i=\alpha_i^{a_i}\).
The original degrees tend to infinity by coefficient finiteness at bounded degree and measure, and the powered degrees are identical.
For each fixed \(p\), (4) eventually gives a lower bound \((i+1)\log p\), while \(m(\beta_i)<t+1/i\).
The majorant upper estimate in the preceding section, applied to \(\beta_i\), now gives (5).
This statement prescribes an interval of total measures and simultaneous divergence on a single sequence.
Neither these powered elements nor a general element tested in (1) is required to be a strict degree record.

## Assessment history

### Decision prescribed-window

| Field | Value |
| --- | --- |
| date | 2026-12-10T08:35 |
| status | proved |
| reason | Power divisibility, strict interval placement and the simultaneous sequence passed the independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Window criterion](#window) | Conditional uniform bound over a positive interval. |
| argument | [Frobenius digits](#digits) | Full degree, congruence, norm and explicit gap. |
| argument | [Finite-band test](#finite-test) | Uniform upper bound from one signed lower bound. |
| argument | [Simultaneous divergence](#simultaneous) | One powered sequence for every fixed prime. |
| dependency | [Frobenius contraction](Yin_C_G0904_v244.md#digits) | Iterated coefficient congruence. |
| dependency | [Degree descent](Yin_C_G0231_v1.md#all-positive-power-existence-descent) | Positive-measure unit with all positive powers of full degree. |
| dependency | [Nonreciprocal gap](../audits/literature/Smy08/Yin_U002.md#smy08-u002) | Smyth bound for positive nonreciprocal measure. |
| dependency | [Finite-band transfer](Yin_C_G0909_v1.md#transfer) | Normalized signed upper estimate. |
| review | [Independent examination](../audits/reviews/Yin_R_G1126_v1.md#finding) | All four mathematical sections. |

## Current assessment

[Selected decision](#decision-prescribed-window)
