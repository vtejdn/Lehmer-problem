---
author: Yin
---

# A lower bound for the power spectrum from the degree of an intermediate power

<a id="propagation"></a>
## Propagating a power fiber through the remaining depth

Let \(P\) be an irreducible monic integer unit polynomial of positive logarithmic Mahler measure \(\mu\), and let \(\alpha\) be any root.
Write \(P_{[n]}\) for its full power polynomial, retaining multiplicities, and set \(W_P(k)=\log\max_{1\le n\le k}\|P_{[n]}\|_2\), where the norm is the Euclidean coefficient norm or equivalently the probability circle norm.
For each positive integer \(a\le k\) put \(s_a=[\mathbb Q(\alpha):\mathbb Q(\alpha^a)]\).
There is an absolute \(c>0\) such that
\[
 W_P(k)\ \ge\ c\max\left\{k\mu,\
           \min\left(\frac{k s_a}{a},\frac{s_a^2}{a\mu}\right)\right\}.
\]
In particular, when \(s_a\ge\delta a\) and \(k\mu\le s_a\) one has \(W_P(k)\ge c\delta k\), for any \(0<\delta\le1\).
Here the permitted value of \(k\mu\) can grow with the fiber.
The same lower bound applies to the logarithms of the two exterior-power completion statistics by the [fractional and integral comparison](Yin_C_G0923_v4.md#spectrum).

Let \(F_a\) be the monic minimum of \(\alpha^a\).
Every embedding of \(\mathbb Q(\alpha^a)\) has exactly \(s_a\) extensions to \(\mathbb Q(\alpha)\), and \(s_a\le a\) by \(X^a-\alpha^a\).
Thus, for each \(b\ge1\),
\[
 P_{[ab]}=((F_a)_{[b]})^{s_a},\qquad
 m(F_a)=a\mu/s_a,\qquad
 \|P_{[ab]}\|_2=\|(F_a)_{[b]}\|_{2s_a}^{s_a}
                    \ge\|(F_a)_{[b]}\|_2^{s_a}.
\]
The degree of \(F_a\) is at least two since a rational integer unit is torsion.
Apply the [maximum quadratic-norm estimate](Yin_C_G0923_v4.md#spectrum) to \(F_a\) at depth \(\lfloor k/a\rfloor\ge k/(2a)\), multiply by \(s_a\) and use Jensen separately at \(n=k\).
This proves the assertion, including the case \(a=k\).

One also has a bound at a single specified multiple.
If \(b\) is a power of two and \(ab\mu\le s_a\), the [single dyadic estimate](Yin_C_G0917_v7.md#one-power) on \(F_a\) gives
\[
                  \log\|P_{[ab]}\|_2\ge c s_a b .
\]
There is no assumption on degree preservation after the intermediate field has been formed.

<a id="restriction"></a>
## Restrictions on all the intermediate degrees for a small observed spectrum

Write \(W=W_P(k)\).
The first bound gives simultaneously for every \(1\le a\le k\)
\[
               s_a\ \ll\
                    \max\{aW/k,\sqrt{a\mu W}\}.
\]
Indeed at least one entry in the preceding minimum must be \(O(W)\).
If a sequence with \(k\to\infty\) satisfies \(W=O(\sqrt k)\), Jensen gives \(\mu=O(k^{-1/2})\), so \(s_a=O(\sqrt a)\) for every \(a\le k\), with one constant throughout the sequence.
Equivalently the minimum of every \(\alpha^a\) in this range has degree \(\gg \deg(P)/\sqrt a\).
This refines the earlier [single fiber bound](Yin_C_G0923_v4.md#fibers), which yields \(s_a=O(W)\).
If \(W=o(k)\), then for each fixed \(\delta>0\), eventually every \(a\le k\) with \(s_a\ge\delta a\) obeys \(a\ll\mu W/\delta^2\).
Indeed \(k s_a/a\ge\delta k\) then exceeds the permissible upper bound on the minimum, so \(s_a^2/(a\mu)\ll W\).

The [irreducible prime substitutions](Yin_C_G0923_v5.md#substitution) give an instance with an actual full fiber.
For a fixed reciprocal irreducible seed \(R\) of degree greater than two and positive measure \(\mu\), take \(P=R(X^\ell)\) at any sufficiently large odd prime \(\ell\).
At \(a=\ell\) one has \(F_\ell=R\) and \(s_\ell=\ell\).
Consequently \(W_P(k)\ge ck\) throughout \(\ell\le k\le\ell/\mu\) whenever this interval is nonempty, and the single-power bound applies to each \(\ell b\) there with \(b\) dyadic.
For any fixed \(0<\mu<1\) in this construction, even \(k=\ell\) has \(k\mu\to\infty\).
For a seed whose every power retains full degree one has \(s_a=1\), so this estimate supplies no extension of the original inverse-measure range for that seed.

## Assessment history

### Decision intermediate-fiber

| Field | Value |
| --- | --- |
| date | 2026-12-10T15:49 |
| status | proved |
| reason | Intermediate degree loss propagates a lower bound through every remaining power depth. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Fiber propagation](#propagation) | Fiber propagation. |
| argument | [Degree restrictions](#restriction) | Degree restrictions. |
| dependency | [Maximum powered norm](Yin_C_G0923_v4.md#spectrum) | Maximum powered norm. |
| dependency | [Single fiber](Yin_C_G0923_v4.md#fibers) | Single fiber. |
| dependency | [One dyadic power](Yin_C_G0917_v7.md#one-power) | One dyadic power. |
| dependency | [Prime substitutions](Yin_C_G0923_v5.md#substitution) | Prime substitutions. |
| review | [Independent review of the intermediate-field power bound](../audits/reviews/Yin_R_G1216_v1.md#finding) | Independent review of the intermediate-field power bound. |

## Current assessment

[Selected decision](#decision-intermediate-fiber)
