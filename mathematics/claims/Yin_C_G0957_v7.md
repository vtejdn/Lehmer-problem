---
author: Yin
---

# Rigidity when the weights of the neutral pairs are close in mean

<a id="origin"></a>
## Distorting the normal metric

I continued the [original lattice test of S39](../strategies/Yin_S_G0039.md#remaining) for Sheng Yin on 28 December 2026 UTC under [Yin's continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The [equal weight argument](Yin_C_G0957_v6.md#statement) fixes the antisymmetric summand before testing integrality.
Here the summand itself can move.
To deal with this I compare consecutive even powers at a scale where real roots give a detectable inner product, and use a short average of partial sums to keep the approximation error small at that same scale.

<a id="statement"></a>
## A uniform exclusion for comparable metrics

Let \(P\) be a monic irreducible reciprocal integer polynomial of degree \(2n\), with logarithmic Mahler measure \(\mu>0\).
Suppose each positive power of a root \(\alpha\) has degree \(2n\) and \(\tau=\alpha+\alpha^{-1}\) is totally real.
Write \(K=\mathbb Q(\alpha)\), \(F=\mathbb Q(\tau)\), and let \(J\) be inversion of \(\alpha\).
Identify embeddings with roots \(x\) of \(P\), putting \(v_x\) for the corresponding image of \(v\in K\).
Use \(M_t\) for multiplication by \(t\).

For every \(C\ge1\) there is a constant \(c(C)>0\) with the following property.
Suppose \(0<\mu<c(C)\) and after a common rescaling the metric has weights
\[
  \|v\|_w^2=\sum_x w_x|v_x|^2,\qquad
  C^{-1}\le w_x=w_{\bar x}\le C,\qquad
  \frac1{2n}\sum_{|x|=1}|w_x-1|<c(C).
\]
There is no closeness condition on the real pairs other than the displayed comparability.
Then every \(\mathbb Q\)-linear isometry \(U:K\to K\) satisfying
\[
                        U(\mathbb Z[\alpha^2])\subseteq\mathcal O_K
\]
has one of the forms
\[
              U=\pm I,\qquad\text{or}\qquad
              U=M_tJ,\quad t\in\mathcal O_K^\times,\quad
              tJ(t)=1,\quad w_x|t_x|^2=w_{x^{-1}}.                  \tag{1}
\]
Conversely each map listed in (1) is such an isometry.
For \(A=M_\alpha\) this gives \(m(\chi_{UA})=\mu\) or zero.
In particular it excludes a decrease to positive measure on the original order in these metrics.
In the special case of equal weights [C957 v6](Yin_C_G0957_v6.md#induction) needs integrality on fewer powers.

We prove the assertion by considering any sequence with fixed \(C\), \(\mu\to0\) and
\[
                      \delta=\frac1{2n}\sum_{|x|=1}|w_x-1|\to0 .
\]
A failure of the stated uniform conclusion would supply such a sequence of exceptions.
We have \(n\to\infty\) by the coefficient bounds at fixed degree and bounded measure.

<a id="pair"></a>
## The line fixed by the isometry

Use the [real and neutral pairs and their estimates (1)–(3) in C957 v6](Yin_C_G0957_v6.md#angles).
Thus \(r\ll\sqrt{n\log n}\) pairs have members \(s_i e^{\pm\lambda_i}\) with \(s_i=\pm1\), \(\lambda_i>0\), \(\sum_i\lambda_i=\mu\), and \(L=\max_i\lambda_i>0\).
The remaining \(n-r\) pairs on the circle will be called neutral.
In particular both types occur for large \(n\).

If \(U\) is \(F\)-linear, the [two columns at a neutral pair](Yin_C_G0957_v2.md#square) imply \(U=M_t\) or \(M_tJ\).
The first gives \(\pm I\) by a real embedding.
In the second, \(t=U(1)\) is integral and \(tJ(t)=1\) by evaluation at a neutral pair.
The weight condition follows by isometry.

In the other case, after an overall sign, use the [normalization of C957 v1](Yin_C_G0957_v1.md#real).
For some \(s\in K^\times\), the map \(U\) fixes \(s(\alpha-\alpha^{-1})F\) pointwise and preserves \(sF\).
Put \(t=s/J(s)\).
The proof of that normalization gives \(w_x|s_x|^2=w_{x^{-1}}|s_{x^{-1}}|^2\) also at real pairs.
Thus
\[
 tJ(t)=1,\qquad C^{-1}\le |t_x|\le C,\qquad |t_x|=1\quad(|x|=1).
\]
The two invariant spaces are the minus and plus spaces of \(M_tJ\), respectively.
Since \(U\) leaves the minus component unchanged, for every \(v\in K\)
\[
                     Uv-tJ(Uv)=v-tJ(v).                              \tag{2}
\]
In particular, for \(v=\alpha^j\) and \(y=Uv\),
\[
    yJ(y)=1\quad\Longrightarrow\quad
                      y=\alpha^j\ \text{or}\ y=-t\alpha^{-j}.         \tag{3}
\]
Indeed (2) then factors after multiplication by \(y\).
Whenever the second choice holds at an even \(j\ge0\), \(t\) is an algebraic integer and hence a unit by \(tJ(t)=1\).

<a id="scale"></a>
## A shorter interval of powers

Write \(D(u)=\sum_{i=1}^r e^{2u\lambda_i}\) for real \(u\ge0\), and choose
\[
        \eta=\max\{1/\log n,\sqrt\delta\},\qquad
        b=\min\{j\in\mathbb N:D(j)\ge\eta n\},\quad
        p=\lceil 1/L\rceil,\quad a=b-4p .
\]
Here \(\eta=o(1)\), \(\delta=o(\eta)\) and \(r=o(\eta n)\).
The [estimates for the first such integer](Yin_C_G0957_v6.md#window) give
\[
 \eta n\le D(b)\le e^{2L}\eta n,\quad
 \tfrac12\log(\eta n/r)\le bL\le\tfrac12\log(\eta n)+L,\quad
 b\ll \sqrt n(\log n)^{9/2}.
\]
Indeed these follow by minimality, the term at \(L\) and the lower bound for \(L\) from C957 v6.
In particular \(a>0\) eventually, \(a/b\to1\), and
\[
                       D(j-1)\gg \eta n\qquad(j\ge a+2).            \tag{4}
\]

<a id="approximation"></a>
## Controlling the real pairs on the shorter interval

For every even \(a\le j\le 5n\), we construct an element \(q_j\) in the real extension of \(K\) such that
\[
 \begin{split}
   q_j-\alpha^j &\in\operatorname{span}_{\mathbb R}
        \{\alpha^k:a\le k<j,\ k\ \text{even}\},\\
   \sum_{|x|=1}|(q_j)_x-x^j|^2 &=o(n),\qquad
   \sum_{x\ \mathrm{real}}|(q_j)_x|^2=o(n).                          \tag{5}
 \end{split}
\]
For \(j\le b\), take \(q_j=\alpha^j\) using \(D(b)+r=o(n)\).
For \(j>b\), let
\[
 B(z)=\prod_i\frac{1-z/\rho_i}{1-\rho_i z}=\sum_{k\ge0} c_kz^k,
 \quad \rho_i=e^{-2\lambda_i},\quad
 m=\lfloor(j-a)/2\rfloor,\quad m_0=m-p+1 .
\]
Then \(m\ge 2p\).
Use \(B_l(z)=\sum_{k=0}^l c_k z^k\) and put
\[
            Q(z)=\frac1p\sum_{l=m_0}^m B_l(z),\qquad
            q_j=\alpha^j Q(\alpha^{-2}).
\]
The constant term of \(Q\) is one, giving the span assertion.
The [partial sum bound and convergence at the neutral pairs](Yin_C_G0957_v6.md#polynomial) apply uniformly for \(l\le 5n\), since the global kernel bound is still \(O(\log n)\).
They give the first estimate in (5) by averaging.

It remains to estimate the values at the real pair of index \(i\).
The functions
\[
                 \frac{B-Q}{z^{m_0+1}},\qquad z^m Q(1/z)
\]
are analytic in the disk with removable singularities at zero and bounded there by \(O(\log n)\), by the same kernel bound and the maximum principle.
At \(z=\rho_i\) they are both \(O(1)\) if \(\lambda_i\ge L/4\).
Indeed the first value uses the coefficients \(c_{m_0+1+k}\) and the second the coefficients \(c_{m-k}\), with \(c_l=0\) for \(l<0\).
In both the multipliers are \(\rho_i^k\min(1,(k+1)/p)\) for \(k\ge0\), from the average of the partial sums.
By the Fourier coefficient formula either absolute value is at most \(\|B\|_\infty=e^{2\mu}\) times the circle absolute mean of
\[
 \sum_{k\ge0}\min(1,(k+1)/p)\,z^k=\frac{1-z^p}{p(1-z)^2}
                  \quad\text{at } z=\rho_i e^{iu}.
\]
That mean is at most \(2/(p(1-\rho_i^2))=O(1)\) in this range, by the geometric series and Parseval.

Since \(B(\rho_i)=0\), the two real values of \(q_j\) are bounded by these two estimates times \(e^{(j-2m_0-2)\lambda_i}\) and \(e^{(2m-j)\lambda_i}\), respectively.
We have \(j-2m_0-2\le b\) and \(2m-j\le0\).
Those indices with \(\lambda_i\ge L/4\) cost \(O(D(b)+r)=o(n)\) in squared norm.
All others together cost
\[
     O\big(r e^{bL/2}\log^2(2n)\big)
                   \ll \sqrt{n\log n}\,n^{1/4}\log^2(2n)=o(n).
\]
This proves (5) using only even powers from \(a\) onwards.

<a id="norm"></a>
## Recovering the norm-one equation

For any even \(j\) in (5), suppose either \(j\le b\) or all even powers from \(a\) to \(j-2\) obey the same choice of (3).
The operator \(U\) then acts on \(q_j-\alpha^j\) as one map \(W\in\{I,-M_tJ\}\), also when the difference vanishes.
The map \(W\) is a weighted isometry and restricts to a permutation with unit factors in the neutral coordinates.
For \(y=U(\alpha^j)\) we have
\[
                        y=Uq_j-W(q_j-\alpha^j).
\]
Since the weights are bounded above and below, (5) gives
\[
        \|Uq_j\|_w^2=\|q_j\|_w^2
               =\sum_{|x|=1} w_x+o(n)=2(n-r)+o(n).
\]
Thus \(\sum_{|x|=1}w_x|y_x|^2\le2(n-r)+o(n)\).
At either member of a real pair,
\[
                     |y_x|\ll_C\sqrt n+e^{j\lambda_i},
\]
using \(\|Uq_j\|_w+\|q_j\|_w=O_C(\sqrt n)\).
Their total contribution in positive logarithms is \(O_C(r\log n+j\mu)=o(n)\).

For each neutral pair put \(z_i=w_x|y_x|^2\) at either member.
The sum of \(|\log w_x|\) on neutral pairs is \(o(n)\) by comparability and the definition of \(\delta\).
The nonzero algebraic integer \(y\) therefore gives
\[
             \sum_i z_i\le n-r+o(n),\qquad \sum_i\log z_i\ge-o(n)
\]
over these pairs.
The [two norm argument of C957 v6](Yin_C_G0957_v6.md#integer) gives \(\sum_i|z_i-1|=o(n)\) by using \(z_i-1-\log z_i\).
Consequently \(\sum_{|x|=1}\big||y_x|^2-1\big|=o(n)\), since the weights are bounded below and have total deviation \(o(n)\).

Now \(yJ(y)-1\) is an algebraic integer of \(F\).
Its absolute norm there is bounded by the product of \(\big||y_x|^2-1\big|\) over neutral pairs times \(e^{o(n)}\), by the estimate at the real pairs.
The arithmetic and geometric mean inequality makes this less than one for all sufficiently late inputs.
It follows that \(yJ(y)=1\) and (3) applies.
The estimates are uniform in \(j\) and independent of the actual choice made on the earlier powers.

<a id="agreement"></a>
## Consecutive even powers must make the same choice

Let \(a+2\le j\le 5n\) be even and put \(k=j-2\).
Suppose the choices in (3) at \(j,k\) are different.
Then \(t\) is a unit.
Equality of the two weighted inner products of the powers before and after applying \(U\) gives
\[
             \sum_x w_x x^j\bar x^k
              =-\sum_x w_x x^l\,\overline{t_x x^{-h}},
              \qquad \{l,h\}=\{j,k\},
                                                                    \tag{6}
\]
where \(l\) corresponds to the unchanged power.
The inner products are real by conjugate symmetry.
The real roots on the left contribute at least \(C^{-1}D(j-1)\) since \(j+k=2j-2\).
On the right their absolute contribution is \(O_C(r)\), since \(l-h=\pm2\).
On neutral roots, changing the weights to one costs \(O(n\delta)=o(\eta n)\) on either side.
The unweighted left contribution is \(O(\sqrt{n\log n})=o(\eta n)\) by [C957 v6 (1)](Yin_C_G0957_v6.md#angles) at frequency two.

If \(j>8b\), then already
\[
              D(j-1)\ge e^{8bL}\ge(\eta n/r)^4\gg n^2/(\log n)^6.
\]
Even a bound by \(2n\) on the remaining unweighted sum on the right contradicts (6).

For \(j\le8b\) that sum up to sign is the sum of the images of the unit
\[
                       \gamma=\alpha^{2j-2}/t
\]
over the neutral roots, since \(|t_x|=1\) there.
We have \(J(\gamma)=1/\gamma\) and \(\gamma\ne\pm1\), by taking the real embedding at \(L\) and using \((2j-2)L\to\infty\).
In particular \(\gamma\notin F\).
Every proper subfield of \(K\) lies in \(F\) here.
Indeed the [double flips](Yin_C_G0926_v45.md#fixed-labels) put the root action in the independent inversion case of the [field lattice theorem](Yin_C_G0345_v277.md#statement).
Thus \(\gamma\) has degree \(2n\), and its measure is at most
\[
                       (2j-2)\mu+2r\log C .
\]

For clarity, the first reflected moment bound for any list of \(2n\) distinct conjugates of an algebraic unit of measure \(M\) is \(O(\sqrt{n(\log n+M)})\).
This follows from the [discriminant calculation (4) of C926 v18](Yin_C_G0926_v18.md#distances) at depth \(1/n\), using its first summand and the nonzero integral discriminant.
That calculation for a single list requires only distinct conjugates and the discriminant, with no restriction on the degrees of powers or on the size of \(M\).
The moment reflects each exterior value \(v\) to \(1/\bar v\).
In our list the neutral images are unchanged, and deleting the reflected or unaltered images above real pairs costs at most \(2r\).
The absolute value of the remaining sum in (6) is therefore
\[
     O_C\big(\sqrt{n(\log n+b+r)}+r\big)
           \ll_C n^{3/4}(\log n)^{9/4}=o(\eta n).
\]
This contradicts (4) and (6) also in this range.

<a id="conclusion"></a>
## Covering a basis

All even powers in \([a,b]\) obey (3) by the norm argument, and consecutive ones there must agree.
Inductively the norm argument supplies (3) at the next even exponent and (6) excludes the contrary choice.
Thus \(U\) acts by a single one of \(I,-M_tJ\) on all even powers in \([a,5n]\).
Since \(a=o(n)\), these contain \(2n\) consecutive powers of \(\alpha^2\).
Such powers span \(K\) by full degree and invertibility.
Both possibilities would give \(F\)-linearity, ruling out the case treated after (2).
This proves (1).

Conversely the weight identity and the unit condition give the isometry and integrality directly.
The action by \(\pm I\) preserves the measure and \((M_t JA)^2=I\).
For a metric on the original order one may also change the weights by \(w_x\mapsto w_x|u_x|^2\) for any unit \(u\) of \(\mathbb Z[\alpha]\).
If the new metric meets these bounds, conjugating an original lattice isometry by \(M_u\) puts it in (1), and \(A\) commutes with the conjugation.
This last observation does not assert that every normal metric can be so adjusted.

## Assessment history

### Decision comparable

| Field | Value |
| --- | --- |
| date | 2026-12-28T07:50 |
| status | proved |
| reason | I accept the proof for each fixed comparison constant. The same small threshold may be used for measure and mean deviation. R2454 also checks the entire proof with separate isolation from assessments and other findings on this version. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Comparable weights](#statement) | Rigidity for neutral weights close in mean with the given uniform bounds and lattice hypothesis. |
| argument | [Fixed line](#pair) | Trace-linear alternative, normalization and orthogonality at pairs. |
| argument | [Short interval](#scale) | Selection of the averaging length. |
| argument | [Approximation](#approximation) | Real and neutral control of the simultaneous approximation. |
| argument | [Norm test](#norm) | Restoration of the norm equation from the two integer products. |
| argument | [Consistency](#agreement) | Exclusion of different choices by the conjugate count and discriminant. |
| argument | [Basis](#conclusion) | Identification of the map and its effect on the measure. |
| dependency | [C957 v6](Yin_C_G0957_v6.md#statement) | Comparison for equal weights. |
| dependency | [C957 v6](Yin_C_G0957_v6.md#induction) | Shorter list sufficient there. |
| dependency | [C957 v6](Yin_C_G0957_v6.md#angles) | Counts and angular estimates in (1) through (3). |
| dependency | [C957 v6](Yin_C_G0957_v6.md#window) | First crossing and interval length. |
| dependency | [C957 v6](Yin_C_G0957_v6.md#polynomial) | Kernel bound and cancellation on neutral pairs. |
| dependency | [C957 v6](Yin_C_G0957_v6.md#integer) | Convexity step for the two norms. |
| dependency | [C957 v2](Yin_C_G0957_v2.md#square) | Form of a trace-linear isometry from a neutral pair. |
| dependency | [C957 v1](Yin_C_G0957_v1.md#real) | Sign and the fixed space for totally real trace. |
| dependency | [C926 v45](Yin_C_G0926_v45.md#fixed-labels) | Within-block double flips. |
| dependency | [C345 v277](Yin_C_G0345_v277.md#statement) | Subfields in the independent inversion case. |
| dependency | [C926 v18](Yin_C_G0926_v18.md#distances) | Upper bound from the discriminant of the single orbit. |
| review | [R2451](../audits/reviews/Yin_R_G2451_v1.md#finding) | Check of the whole argument, with the noted exposure to the beginning of the assessment of the input v6. |
| review | [R2454](../audits/reviews/Yin_R_G2454_v1.md#finding) | Separate isolated independent review of the full statement, proof, cited comparisons and direct mathematical inputs. |

## Current assessment

[Selected decision](#decision-comparable)
