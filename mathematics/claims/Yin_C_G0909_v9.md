---
author: Yin
---

# An exterior test by the decreasing rearrangement of the rounding errors

<a id="criterion"></a>
## The test and the singleton condition

Take a finite nonempty conjugation-invariant multiset \(\Lambda\) outside the closed unit disk, with no algebraicity assumed.
Put \(\mu=\sum_{\lambda\in\Lambda}\log|\lambda|\), and define
\[
 D_n=\operatorname{dist}\left(\frac1n\sum_{a\mid n}\mu_{\rm M}(a)
                      \sum_{\lambda\in\Lambda}\lambda^{n/a},\mathbb Z\right),
 \qquad L(t)=1+\log\log(3+t),
\]
where \(\mu_{\rm M}\) is the Möbius function.
For a sequence \(x\) tending to zero let \(x^*_j\) denote its absolute values in nonincreasing order, padding with zeros for finite support, and put
\[
              E(x)^2=\sum_{j\ge1} L(j)^2(x_j^*)^2 .                    \tag{1}
\]
Set \(E(x)=\infty\) if \(x\) does not tend to zero.
Then \(\Lambda\) is the exact exterior multiset of a monic integer polynomial if and only if \(E(D)<\infty\).
The weight in (1) depends on the rank of the error, not on the index of the power sum.
The test imposes no specified rate of decay in the original order of indices.

For a singleton \(\{\lambda\}\) with \(\lambda>1\) real, the equivalent condition on conjugates is that **\(\lambda\) is an algebraic integer** and that all its other conjugates have modulus at most one.
This makes explicit the hypothesis missing from a literal reading of the [earlier explanatory converse](Yin_C_G0909_v8.md#test), as noted in the [independent finding](../audits/reviews/Yin_R_G1484_v1.md#finding).
Indeed a monic integer realization forces integrality and contains the minimum, whereas under both conditions the monic minimum itself is an integer polynomial and realizes the singleton by separability.
The number \(3/2\) has no other conjugates and has no such realization.
When all other conjugates have modulus strictly less than one this is the [Pisot condition](../audits/literature/DP55/Yin_U002.md#least-limit).
Otherwise the minimum shares a root with its reciprocal since the complex conjugate of a circle root is its inverse.
Thus its roots are closed under inversion, so the sole interior root is \(1/\lambda\), and the circle roots include a nonreal pair since neither sign of one can be a root.
This is the [Salem condition](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number), equivalently [Smy15, Lemma 1, pp. 1–2](../literature/pdf/Smy15.pdf#page=2).
In particular (1) detects exactly the same two classes as condition 3 of the earlier test.

<a id="arrangement"></a>
## A bound for the inverse divisor operator

For \((Jx)_n=\sum_{a\mid n}x_{n/a}/a\) one has the absolute estimate
\[
                          \|Jx\|_2\ll E(x).                            \tag{2}
\]
It suffices to prove this on finite inputs, since restriction to the first \(N\) coordinates decreases every rearranged entry and preserves the first \(N\) output values.
The absolute values of the input dominate, and by homogeneity we may take \(x\ge0\), \(\|x\|_2=1\).
The Gram matrix of the columns of \(J\) is
\[
     G_{uv}=\sum_{\operatorname{lcm}(u,v)\mid n}uv/n^2
           =\zeta(2)\gcd(u,v)^2/(uv).
\]
On any set of \(h\) input indices the [restricted Gram estimate](Yin_C_G0909_v7.md#integers) bounds its norm by \(O(L(h)^2)\).
Moreover each row has uniformly bounded \(\ell^{4/3}\) norm: for fixed \(u\) write \(u/v=a/b\) in lowest terms, so that each pair occurs at most once and \(G_{uv}=\zeta(2)/(ab)\).
The double sum of \((ab)^{-4/3}\) is finite.

Set \(T_s=2^{4^s}\) for \(s\ge0\), and split the ranked entries into blocks of ranks \(1\) through \(T_0\) and \(T_{s-1}<j\le T_s\) for \(s\ge1\).
Keep the original indices of those entries, writing \(x^{(s)}\) for the corresponding restriction in the original sequence.
The diagonal blocks contribute at most \(C\sum_s L(T_s)^2\|x^{(s)}\|_2^2\ll E(x)^2\) to \(\langle x,Gx\rangle\), since \(L(T_s)\ll L(j)\) throughout the block.
The adjacent blocks cost at most twice the diagonal total by Cauchy–Schwarz on the images under \(J\).

For block \(s\), the union of blocks \(s+2\) and later is the tail \(y\) of ranks above \(T_s^4\).
Then \(\|y\|_\infty\le T_s^{-2}\) by the unit quadratic norm and hence \(\|y\|_4\le T_s^{-1}\).
The row estimate gives \(\|Gy\|_\infty\ll T_s^{-1}\), while \(\|x^{(s)}\|_1\le\sqrt{T_s}\).
Thus these interactions in both orders cost \(O(\sum_s T_s^{-1/2})=O(1)\), absorbed by \(E(x)^2\ge1\).
This proves (2).

<a id="equivalence"></a>
## Passage to the exterior test

Use the signed residual \(\epsilon\) and \(h=J\epsilon\) defined in [v8, (1)](Yin_C_G0909_v8.md#test).
Dropping the reflected powers in that formula changes the distance by at most
\[
                   \big|D_n-|\epsilon_n|\big|\le |\Lambda|\tau(n)/n,
\]
where \(\tau(n)\) is the divisor count.
Indeed every discarded power has modulus at most one, and distance to the integers is Lipschitz.
By the [elementary divisor estimate](Yin_C_G0909_v8.md#arithmetic) the majorant is in \(\ell^{3/2}\) for each fixed list.
Every \(x\in\ell^{3/2}\) has finite \(E(x)\), since \(x_j^*\le j^{-2/3}\|x\|_{3/2}\).
Also \(E(x+y)\ll E(x)+E(y)\) for finite right side: at most \(2j-2\) entries exceed \(x_j^*+y_j^*\) in absolute value, and \(L(2j)\ll L(j)\).
Consequently \(E(D)<\infty\) is equivalent to \(E(\epsilon)<\infty\).
By (2) this gives \(h\in\ell^2\) and hence a monic integer realization by the [integral germ argument](Yin_C_G0909_v8.md#arithmetic).
Conversely a realization gives \(\epsilon_n=O_{\Lambda,\delta}(n^{-1+\delta})\) for every \(\delta>0\) by the same argument, so \(\epsilon\in\ell^{3/2}\), as required.

The lower bound for small \(\mu>0\) holds without an integrality hypothesis:
\[
                  E(\epsilon^{<N})\gg\mu^{-1/2},                      \tag{3}
\]
where \(N\) is the [first crossing in v8](Yin_C_G0909_v8.md#scales).
Indeed (2) controls \(\|h^{<N}\|_2\) by the left side since \(J\) is triangular, and the first bound of v8, (3), with \(p=1\) and zero dyadic error gives the claimed lower bound on that norm.
The comparison between \(D\) and \(|\epsilon|\) above costs a term depending on \(|\Lambda|\); (3) does not silently transfer to \(D\) for arbitrary growing lists.
Finiteness in (1) is for individual lists and does not give a uniform bound opposing (3).

## Assessment history

### Decision ranked-errors

| Field | Value |
| --- | --- |
| date | 2026-12-12T16:09 |
| status | proved |
| reason | The restricted Gram estimate treats nearby ranks and the uniform row bound controls distant ranks. The resulting condition recovers an exact integral realization. In the singleton case the converse uses both integrality and the conjugate modulus condition. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Criterion and correction](#criterion) | All finite nonempty conjugation-invariant exterior multisets, and the precise Pisot–Salem specialization of both tests. The inverse divisor map on arbitrary ranked inputs. Strict prefix, with no transfer of the absolute constant to the unreflected distances for growing lists. |
| argument | [Singleton](#criterion) | Divisibility, the algebraic-integer condition, reciprocity, degree and the counterexample to the omitted qualification. |
| argument | [Rearrangement bound](#arrangement) | Positive majorant, rank blocks, interaction bounds and passage to infinite inputs. |
| argument | [Equivalence](#equivalence) | Dropping reflected powers, comparison of the two ranked sums, rationality and the strict prefix. |
| dependency | [Pisot definition](../audits/literature/DP55/Yin_U002.md#least-limit) | Strict disk condition and algebraic integrality. |
| dependency | [Salem definition](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) | Reciprocal pair and the remaining circle conjugates. |
| dependency | [Restricted maps](Yin_C_G0909_v7.md#integers) | Gram norm on a set of specified cardinality. |
| dependency | [Gcd bound](../audits/literature/LR17b/Yin_U001.md#lr17b-u001) | Sawtooth specialization and unnormalized matrix. |
| dependency | [Exterior data](Yin_C_G0909_v8.md#test) | Multiset conditions and distances only, excluding the superseded singleton explanation. |
| dependency | [Integral germ](Yin_C_G0909_v8.md#arithmetic) | Decay in the forward direction and rationality in the converse. |
| dependency | [First crossing](Yin_C_G0909_v8.md#scales) | Lower bound with zero dyadic error. |
| review | [Independent review](../audits/reviews/Yin_R_G1485_v1.md#finding) | Entire proof and the repaired singleton interface, including Smy15, Lemma 1. |

## Current assessment

[Selected decision](#decision-ranked-errors)
