---
author: Yin
---

# Salem numbers and a single nonzero trace in finite free addition

<a id="origin"></a>
## Which small measures can a single trace produce?

A research delegate investigated the reverse use of [finite free addition in C949 v1](Yin_C_G0949_v1.md#test) for Sheng Yin in working draft D42 on 28 December 2026 UTC under [S37](../strategies/Yin_S_G0037.md#mechanisms) and [Yin's participation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) in the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher proposed allowing arbitrary input degree and repeated cyclotomic factors, then asked for the equivalence and the restriction on a fixed exceptional trace.
The same researcher suggested perturbing the repeated roots and recovering rational coefficients under the divisibility constraint.
I also asked for a rational kernel polynomial with simple roots in the open interval.
The argument below gives that refinement and identifies exactly which input data the construction needs.

<a id="equivalence"></a>
## The reverse construction

Use \(U^\sharp(Z)=Z^{\deg U}U(Z+Z^{-1})\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) with natural logarithms.
For a real \(N\) and an integer \(g\ge1\), let
\[
  x=(N,0,\ldots,0),\qquad Q(T)=(T-N)T^{g-1},\qquad
  P=Q^\sharp=(Z^2-NZ+1)(Z^2+1)^{g-1}.
\]
Take \(0<a<1\), put \(s=2-2a\), choose real \(b_j\in[-s,s]\) for \(1\le j\le g\), and set
\[
 H(T)=\frac{1}{g!}\sum_{\pi\in S_g}\prod_{i=1}^g(T-ax_i-b_{\pi(i)}),
 \qquad t=2\sqrt{2a}\sinh\big(m(P)/2\big).
\]
We ask for a monic irreducible \(K\in\mathbb Z[T]\) dividing \(H\) over \(\mathbb C\), with a root outside \([-2,2]\).
The existence of a sequence of such data with \(g\to\infty\), \(a\to0\) and \(t\to0\) is equivalent to the existence of [Salem numbers](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) tending to one.
The equivalence persists if \(N\) must be an integer, \(g=6\deg K\), \(a\) must be rational and \(B(T)=\prod_j(T-b_j)\) must have rational coefficients and distinct roots in \((-s,s)\).
The [rational refinement](#rational) allows a rational \(a\) and a monic rational kernel polynomial with distinct roots in the open interval at the same time.
Every successful sequence requires \(|N|\to\infty\).

Replacing \(N,b\) by \(-N,-b\) reflects all output roots and replaces \(K\) by \((-1)^{\deg K}K(-T)\).
We may assume \(N\ge0\).
Averaging over the partner of the first entry gives
\[
                         H=B-\frac{aN}{g}B'.
\]
For \(N=0\) all roots are in \([-s,s]\).
For \(N>0\), [one-entry interlacing in C949 v1](Yin_C_G0949_v1.md#real) puts all roots except the largest in \([-s,s]\).
Thus the required exterior root must be \(y>2\).
At that root,
\[
 aN=\left(\frac1g\sum_{j=1}^g\frac1{y-b_j}\right)^{-1}
     \ge y-s=e+2a,\qquad e=y-2>0.                       \tag{1}
\]
Equality requires all \(b_j=s\).
In particular \(N>2\), so \(m(P)=\operatorname{arcosh}(N/2)\) and
\[
 t^2=2a(N-2)\ge 2e,\qquad
 m(H^\sharp)=m(K^\sharp)=\operatorname{arcosh}(1+e/2)\le\sqrt e.
\]
If \(t\to0\), then \(h=\deg K\to\infty\) by [bounded degree finiteness](Yin_C_G0933_v35.md#records) applied to \(K^\sharp\).

For every \(h\ge2\) the field \(\mathbb Q(y)\) has a real embedding sending \(y\) to another root of \(K\), strictly between \(-2\) and \(2\).
The image of \(y^2-4\) there is negative, so \(Z^2-yZ+1\) is irreducible over \(\mathbb Q(y)\).
Its larger root \(\tau\) has degree \(2h\) since \(y=\tau+\tau^{-1}\).
Hence \(K^\sharp\) is its minimal polynomial and \(\tau\) is a Salem number with \(\log\tau=m(K^\sharp)\).
This proves one implication.

<a id="threshold"></a>
## Exact condition on the exceptional trace

Conversely let \(K\) be monic irreducible integral of degree \(h\ge2\) with roots \(y=2+e>2\) and \(y_i\in(-2,2)\) for \(1\le i<h\).
Put
\[
                         d=\min_{1\le i<h}(2-|y_i|).
\]
Here \(0<d<2\) because \(K\) has no zero root.
For prescribed \(N>0\) and unrestricted \(g,a,b\), the exact condition for \(K\mid H\) when \(h\ge3\) is
\[
                              N>2+2e/d.                  \tag{2}
\]
Indeed interlacing requires \(2a\le d\), and equality in (1) would give at most two distinct roots of \(H\).
For \(h=2\) the only additional possibility is \(N=2+2e/d\) with \(y_1>0\).
Indeed equality forces \(a=d/2\), all \(b_j=s\), and hence \(y_1=s>0\).
Conversely these choices give \(H=(T-s)^{g-1}(T-s-aN)\) with \(s=y_1\) and \(s+aN=y\) for any \(g\ge2\).

Assume (2) and set
\[
      a_0=\frac{e}{N-2},\qquad a_1=\min\{d/2,2a_0\}>a_0.
\]
For every \(a\in[a_0,a_1]\), place two copies of each \(y_i\) in \(b\) and fill the remaining \(g-2(h-1)>0\) slots with \(s=2-2a\).
These entries lie in \([-s,s]\), and both \(B\) and \(B'\) vanish at each \(y_i\).
Write \(q(a)\) for the harmonic mean of the \(y-b_j\) in (1).
It is continuous and satisfies
\[
                    e+2a\le q(a)\le\frac{e+2a}{1-2(h-1)/g}.
\]
At \(a_0\) the lower bound is strict because all \(y_i<s\), giving \(q(a_0)>a_0N\).
Since \(e+2a_1<a_1N\), every sufficiently large \(g\) gives \(q(a_1)<a_1N\).
Thus some \(a\in(a_0,a_1)\) satisfies \(q(a)=aN\).
Now \(H(y)=0\), all the \(y_i\) are roots as well, and
\[
                      K\mid H,\qquad 2e<t^2<4e.
\]
For an explicit choice take any integer \(N\ge 6+4e/d\) and \(g=6h\).
Then \(a_1=2a_0\) and \((e+2a_1)/(a_1N)=(N+2)/(2N)\le2/3<1-2(h-1)/g\), as required.

Given a Salem number \(\tau\) of degree \(2h\), the minimal polynomial \(K\) of \(y=\tau+\tau^{-1}\) has precisely the indicated roots.
Indeed the conjugates pair under inversion, and each pair gives one distinct trace since its elements solve the same monic quadratic with constant term one.
The traces are algebraic integers and the \(h-1\) pairs on the unit circle give traces strictly inside the interval.
For \(\tau\to1\), bounded degree finiteness gives \(h\to\infty\), and \(e=(\tau-1)^2/\tau\to0\).
The explicit choices above give \(a<2e/(N-2)\to0\) and \(t\to0\), proving the converse.

<a id="rational"></a>
## Rational coefficients and distinct interior roots

Fix an integer \(N\) satisfying (2) and any \(g\ge2h\) for which the preceding construction gives \(q(a_1)<a_1N\).
This includes \(N\ge6+4e/d\) and \(g=6h\).
We can keep these \(N,g\) and achieve \(K\mid H\) and \(2e<t^2<4e\) with \(a\in\mathbb Q\) and \(B\in\mathbb Q[T]\) having \(g\) distinct roots in \((-s,s)\).
The individual roots need not be rational.

First choose \(a_0<a_-<a_+<a_1\) close enough to the respective endpoints that \(q(a_-)>a_-N\) and \(q(a_+)<a_+N\).
For \(a\in[a_-,a_+]\), replace the \(g-2(h-1)\) copies of \(s\) by
\[
                s-j\eta,\qquad 1\le j\le g-2(h-1).
\]
Since \(2a_+<d\), for all sufficiently small \(\eta>0\) these points lie strictly between \(\max_i y_i\) and \(s\) throughout the parameter interval.
The two strict inequalities for the harmonic mean persist by continuity.
For such an \(\eta\) the intermediate value theorem gives an \(a\in(a_-,a_+)\) at which the new mean is \(aN\).
Thus the new \(B\) has all roots in \((-s,s)\), with just the \(y_i\) double, and \(K\mid B-cB'\) for \(c=aN/g>0\).

To split every double root, choose \(D\in\mathbb R[T]\) of degree less than \(2h\) satisfying
\[
       D(y)=D'(y)=0,\qquad
       D(y_i)=-B''(y_i),\qquad D'(y_i)=D(y_i)/c
       \quad(1\le i<h).
\]
The linear map to the \(2h\) prescribed values and derivatives is bijective because its kernel consists of polynomials divisible by \(K^2\) and the dimensions agree.
Hence \(K\mid D-cD'\), so \(B_\epsilon=B+\epsilon D\) still satisfies \(K\mid B_\epsilon-cB_\epsilon'\).
It is monic of degree \(g\) since \(\deg D<2h\le g\).
Choose disjoint small closed intervals in \((-s,s)\) around the distinct roots of \(B\).
At a simple root the endpoint signs are opposite, and at \(y_i\) both endpoint signs equal the sign of \(B''(y_i)\).
For small \(\epsilon>0\) these signs persist and \(B_\epsilon(y_i)=-\epsilon B''(y_i)\) has the opposite sign.
The resulting sign changes give at least \(g\) distinct real roots in the open interval, hence exactly \(g\), all simple.

Finally write \(B_\epsilon-cB_\epsilon'=KC\) with \(C\) real monic of degree \(g-h\).
Approximate \(a\) by a rational \(\widetilde a\in(a_0,a_1)\) and \(C\) by a monic rational polynomial \(\widetilde C\) of the same degree.
With \(\partial=d/dT\) and \(\widetilde c=\widetilde aN/g\), put
\[
                  \widetilde B=\sum_{j=0}^g(\widetilde c\partial)^j(K\widetilde C).
\]
This is monic rational of degree \(g\), and \((1-\widetilde c\partial)\widetilde B=K\widetilde C\) since \(\partial^{g+1}\) annihilates every polynomial of degree at most \(g\).
The same inverse formula at \(a,C\) gives \(B_\epsilon\), so the coefficients of \(\widetilde B\) approach those of \(B_\epsilon\).
Choose disjoint closed intervals inside \((-s,s)\) around the simple roots of \(B_\epsilon\) with opposite endpoint signs.
For sufficiently close approximations these intervals remain in \((-2+2\widetilde a,2-2\widetilde a)\) and \(\widetilde B\) retains those signs.
This proves the claim, including the strict bounds on \(t^2=2\widetilde a(N-2)\).

<a id="growth"></a>
## Why a bounded exceptional trace fails

Along any successful sequence, \(K^\sharp\) is eventually irreducible of degree \(2h\), has no torsion root, and satisfies \(m(K^\sharp)\le1\).
Apply [C949 v1, (5)](Yin_C_G0949_v1.md#angles) at the negative endpoint and [Voutier's theorem](../audits/literature/Vou96/Yin_U001.md#height) at \(\tau\) of degree \(2h\).
I use the lower bound at the level of the inspected theorem statement.
They give
\[
     d\ll\frac{\log(2h)}h,\qquad
     e=2(\cosh(\log\tau)-1)\ge(\log\tau)^2
            \gg\left(\frac{\log\log(2h)}{\log(2h)}\right)^6 .
\]
Consequently the original signed input satisfies
\[
                |N|-2\gg \frac{h(\log\log(2h))^6}{\log^7(2h)} .
\]
Thus even unrestricted padding cannot keep \(N\) bounded.
The construction with varying \(N\) takes all the interior conjugates as input and supplies no independent way to find the required Salem numbers.
The reverse problem for several nonzero traces remains open here.

## Assessment history

### Decision one-nonzero-trace

| Field | Value |
| --- | --- |
| date | 2026-12-28T05:08 |
| status | proved |
| reason | I accept the equivalences and the exact exceptional trace threshold, including the simultaneous rational construction and the necessary growth estimate. The reverse implication uses the desired trace polynomial and does not provide Salem numbers tending to one. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Equivalence](#equivalence) | The two sequence criteria with their parameters, reflection and (1). |
| argument | [Equivalence](#equivalence) | Logarithmic derivative, strict interval, bounded degree and the quadratic lift. |
| statement | [Threshold](#threshold) | Exact range at a given exceptional trace including the boundary and the sufficient size for the fixed degree. |
| argument | [Threshold](#threshold) | Harmonic mean, endpoint multiplicities, crossing and Salem sequence. |
| statement | [Rational refinement](#rational) | Simultaneous rationality, simple roots and strict endpoint margins. |
| argument | [Rational refinement](#rational) | Spacing, interpolation, splitting and inversion on polynomials of bounded degree. |
| statement | [Growth](#growth) | Necessary growth of the exceptional trace. |
| argument | [Growth](#growth) | Empty arc and total height. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#test) | Lift and convolution convention. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#real) | One positive change of entry. |
| dependency | [C949 v1](Yin_C_G0949_v1.md#angles) | Endpoint estimate (5) for the irreducible Salem lift. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Bounded degree finiteness. |
| dependency | [Smy08 U001](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Measure and absolute height. |
| dependency | [Smy08 U003](../audits/literature/Smy08/Yin_U003.md#smy08-salem-number) | Salem conjugates and degree. |
| dependency | [Vou96 U001](../audits/literature/Vou96/Yin_U001.md#height) | Height bound at statement level for the unbounded trace condition. |
| review | [R2429](../audits/reviews/Yin_R_G2429_v1.md#finding) | Independent review of the full argument and direct inputs at the stated source depth. |

## Current assessment

[Selected decision](#decision-one-nonzero-trace)
