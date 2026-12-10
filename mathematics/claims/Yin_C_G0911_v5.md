---
author: Yin
---

# Exterior roots of the two half-degree seeds on dyadic power orbits

<a id="dyadic-radial"></a>
## Radial mass on multiples of a power of two

Fix \(0<u<v<\infty\).
Let \(\alpha\) be a reciprocal nontorsion algebraic unit of degree \(d=2h\ge4\) whose positive powers all have degree \(d\), and let \(I\) be an interval of \(N\) consecutive positive integers satisfying \(u<a\,m(\alpha)<v\) for \(a\in I\), where \(m\) denotes total logarithmic Mahler measure.
For the minimal polynomial \(P_a\) of \(\alpha^a\), take both canonical monic integral seeds \(f_{+,a},f_{-,a}\) of degree \(h+1\) satisfying \(X^h f_{\epsilon,a}+f_{\epsilon,a}^*=(X+1)P_a\).
Here \(f^*(X)=X^{\deg f}f(1/X)\).
For each seed write
\[
 L_f(t)=\sum_{f(z)=0}\min\{t,\log^+|z|\},
 \qquad t_J=\min\{1/4,\sqrt{J/d}\},
\]
counting all roots with multiplicity.
There are \(c_v>0\) and an integer \(J_0(v)\) such that for every integer \(J\ge J_0(v)\) with \(2^J\le N\), every \(a\in I\) divisible by \(2^J\) satisfies
\[
 L_f(t_J)\ge c_v J,\qquad
 \#\{z:f(z)=0,\ |z|>1\}\ge c_v\sqrt{dJ}                         \tag{1}
\]
for both seeds at that same exponent.
There are at least \(\lfloor N/2^J\rfloor\) such exponents, regardless of the starting point of \(I\).
In each seed at least \((c_v/2)\sqrt{dJ}\) roots in fact satisfy \(\log|z|>c_vJ/(2d)\).
The constants are independent of \(u,\alpha,N\) and the sign.

<a id="radial-inversion"></a>
## Extracting a lower bound for clipped exterior mass

For either half-degree seed of a reciprocal minimum \(P\) of degree \(2h\ge4\), put \(M=m(f)\).
For \(0<t\le1/4\) and \(ht\ge2\),
\[
 L_f(t)\ \ge\ \min\!\left\{\frac{ht^2}{16},
                    \frac{(M-m(P)-1)_+}{4}\right\},\qquad
 x_+=\max\{x,0\}.                                                   \tag{2}
\]
Indeed, if \(L_f(t)<ht^2/16\), then \(ht-8L_f(t)/t>ht/2\ge1\).
The one-sided delay estimate applies to the original seed with delay \(h\), sign \(+1\) and full polynomial \((X+1)P\), whose logarithmic measure is exactly \(m(P)\).
It gives \(m(P)\ge M-4L_f(t)+\log(1-e^{-1})>M-4L_f(t)-1\).
Together with \(L_f(t)\ge0\), this proves (2), including the case \(L_f(t)\ge ht^2/16\). [One-sided delay estimate, (1)](Yin_C_G0345_v3.md#statement)

<a id="dyadic-scale"></a>
## The dyadic lower bound and the degree scale

Each \(P_a\) is monic, irreducible and reciprocal, and has \(m(P_a)=a\,m(\alpha)<v\) by degree preservation.
Put \(K=11/4+3\sqrt2/2\), \(A=(\log 2)/K\) and \(B_v=((3/2)\log 2+v)/K\).
At every multiple of \(2^J\), the half-seed measure estimate at \(p=2\) gives \(M\ge AJ-B_v\) for each sign.
In particular, for \(J\ge 2(B_v+v+1)/A\) it gives \(M-m(P_a)-1\ge AJ/2\). [Half-seed measure estimate, (6)](Yin_C_G0911_v4.md#half-seeds)

There is also an upper bound on \(M\) that controls the range where \(t_J=1/4\).
The canonical coefficient formula gives \(\|f\|_1\le\|P_a\|_1+2\), where \(\|\cdot\|_1\) denotes the sum of absolute coefficients.
Multiplying the linear factors of \(P_a\) bounds \(\|P_a\|_1\) by \(\prod_{P_a(z)=0}(1+|z|)\le 2^d e^{m(P_a)}\).
The boundary integral defining logarithmic Mahler measure gives \(M\le\log\|f\|_1\).
Consequently \(M\le d\log2+v+\log 3\le D_vd\) with \(D_v=\log2+v+\log3\). [Canonical seeds and coefficient cost, (9)–(12)](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding)

Put \(C_v=\max\{1,2D_v/A\}\).
The two bounds on \(M\) give \(J\le C_vd\) under the preceding lower bound on \(J\).
It follows that
\[
 h t_J^2=\min\{d/32,J/2\}\ge J/(32C_v),\qquad
 h t_J\ge 4h t_J^2\ge J/(8C_v).
\]
Choose \(J_0(v)\) to be an integer at least \(\max\{1,2(B_v+v+1)/A,16C_v\}\).
Now \(h t_J\ge2\), so (2) proves (1) for the clipped mass with \(c_v=\min\{1/(512C_v),A/8\}\).
Each exterior root contributes at most \(t_J\le\sqrt{J/d}\), which gives the exterior root count.
The exponent count follows by splitting \(I\) into disjoint complete blocks of \(2^J\) consecutive integers and a possible remainder.

<a id="root-deletions"></a>
## Radial separation and removal of roots

All roots of the seed with \(\log^+|z|\le c_vJ/(2d)\) together contribute at most \((h+1)c_vJ/(2d)\le c_vJ/2\).
The roots above this threshold therefore contribute at least \(c_vJ/2\), which requires at least \(c_vJ/(2t_J)\ge(c_v/2)\sqrt{dJ}\) roots.
Removing any \(q\) roots, chosen separately in each seed and counted with multiplicity, reduces the clipped mass by at most \(q t_J\).
The remaining mass is thus at least \(c_vJ-q\sqrt{J/d}\).
In particular, along admissible families with \(dJ\to\infty\), removal of \(q=o(\sqrt{dJ})\) roots leaves at least \((c_v-o(1))J\).
Taking \(J=\lfloor\log_2 N\rfloor\) gives at least one common exponent per sufficiently long window with these conclusions at the largest guaranteed dyadic scale.
The estimates describe roots of the two seeds attached to that powered minimal polynomial.
Whether such windows can have unbounded length remains open.

The coordinator proposed combining the dyadic seed measure obstruction with the one-sided delay inequality at the scale \(t_J\), using the coefficient length to cover the capped range, and retaining the estimate after deleting roots.
The contributing agent gave the constants, the proof for every dyadic multiple and the lower bound on the number of roots above the positive radial threshold.

## Assessment history

### Decision dyadic-radial-mass

| Field | Value |
| --- | --- |
| date | 2026-12-10T09:40 |
| status | proved |
| reason | The clipped mass, separated exterior count, common exponents and removal estimates have passed independent review. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Both seeds on a common dyadic orbit](#dyadic-radial) | Both seeds on a common dyadic orbit. |
| argument | [Clipped mass at finite delay](#radial-inversion) | Clipped mass at finite delay. |
| argument | [Degree scale and dyadic constants](#dyadic-scale) | Degree scale and dyadic constants. |
| argument | [Radial separation and deletions](#root-deletions) | Radial separation and deletions. |
| dependency | [Dyadic seed-measure obstruction](Yin_C_G0911_v4.md#half-seeds) | Dyadic seed-measure obstruction. |
| dependency | [One-sided radial inequality](Yin_C_G0345_v3.md#statement) | One-sided radial inequality. |
| dependency | [Coefficient cost of the canonical encoding](Yin_C_G0345_v1.md#universal-half-degree-delay-encoding) | Coefficient cost of the canonical encoding. |
| review | [Independent review](../audits/reviews/Yin_R_G1137_v1.md#finding) | Verification of the fixed statement and the indicated arguments. |

## Current assessment

[Selected decision](#decision-dyadic-radial-mass)
