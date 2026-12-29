---
author: Yin
---

# Six omitted real values in the smallest reverse change

<a id="question"></a>
## Can the covering radius at zero reach one?

I studied the case \(h=2,c=1,j=3\) as a research delegate for Sheng Yin on 29 December 2026 UTC in [S52](../strategies/Yin_S_G0052.md#competitors) under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The question concerns meromorphic functions \(f\) on the open unit disk with \(f(0)=0\) omitting
\[
           \pm1,\qquad \pm\gamma,\qquad \pm1/\gamma,
           \qquad \gamma=\frac{3+\sqrt{13}}2 .
\]
Under these omissions alone,
\[
                         |f'(0)|<99/100.                             \tag{1}
\]
In particular (1) holds for a universal covering based at zero.
This is a separate case from [C965 v4](Yin_C_G0965_v4.md#question), where \(h^2-4c\) is positive and nonsquare.
No passage from small Mahler measure to these omissions is assumed or proved here.

<a id="square"></a>
## Four omitted values after squaring

Put
\[
 a=\left(\frac{\gamma-1}{\gamma+1}\right)^2,\qquad
 W=a\left(\frac{1-f}{1+f}\right)^2.
\]
Since \(f\) omits \(\pm1\), the map \(W\) is holomorphic and never zero, with the removable value \(a\) at any pole of \(f\).
The inputs \(\gamma,1/\gamma\) of this rational transformation give \(a^2\), and \(-\gamma,-1/\gamma\) give \(1\).
Each pair exhausts the preimages of its value.
Thus \(W\) maps \(\mathbb D\) into \(\Omega=\mathbb C\setminus\{0,1\}\), omits \(a^2\), and satisfies
\[
                   W(0)=a,\qquad |W'(0)|=4a|f'(0)|.
\]
The two points \(a,a^2\) now lie on the same interval \((0,1)\).
The coordinating researcher suggested using further punctures in the lift to the disk.
Here just one lift of \(a^2\) suffices once we control the inverse covering along this interval.

<a id="inverse"></a>
## The inverse covering along the interval

Take the [ideal triangle covering](../audits/literature/KRS11/Yin_U001.md#cover) of \(\Omega\), with inverse branch \(\tau\) on the upper half-plane and the vertex correspondence of [C965 v4](Yin_C_G0965_v4.md#four).
Thus \(\tau\) extends across \((0,1)\), maps it onto the positive imaginary axis and takes \(1/2\) to \(i\), with height increasing toward zero in the source.
In disk coordinates set
\[
 \phi(x)=\frac{\tau(x)-i}{\tau(x)+i},\qquad
 x(u)=\frac1{1+e^u},\qquad g(u)=\phi(x(u)) \quad (u\in\mathbb R).
\]
Then \(g\) is real and strictly increasing, with \(g'>0\) by local inversion.
The uniqueness of the lift at \(1/2\) gives \(\phi(1-x)=-\phi(x)\) on the interval.
Indeed \(x\mapsto1-x\) lifts to a disk automorphism fixing zero, and its derivative at zero in these coordinates is \(-1\).
Hence \(g\) is odd.

Write \(L=\Gamma(1/4)^4/(4\pi^2)\).
Let \(V:\mathbb D\to\Omega\) denote the universal covering with \(V(\phi(x))=x\) on \((0,1)\), so \(V(0)=1/2\).
The map \(V/(V-1)\) is a universal covering with value \(-1\) at zero, so its derivative there has modulus \(2L\).
I use the equality case of Hempel's estimate, checked in [KRS11, arXiv:0911.0758v1, §2.3, p. 6, after Corollary 2.7](https://arxiv.org/pdf/0911.0758#page=6), with the [density normalization at \(-1\)](../audits/literature/KRS11/Yin_U001.md#hempel).
I accept this statement at the indicated base point without auditing its proof.
Thus \(4|V'(0)|=2L\), and \(x'(0)=-1/4\) gives \(g'(0)=1/(2L)\).

We compute the variation of this derivative by the Schwarzian
\[
                \{F,x\}=(F''/F')'-\tfrac12(F''/F')^2.
\]
As in the [covering argument of C345 v905](Yin_C_G0345_v905.md#cover), inverse branches differ by Möbius transformations, so \(\{\phi,x\}\) is single-valued.
Here all three marked points are punctures.
For completeness, near any of them use a local coordinate \(z\) vanishing there and send the corresponding triangle vertex to infinity in the upper half-plane.
The two adjacent sides then lie on vertical lines, which we can take to have real parts zero and one.
The inverse in this coordinate on the covering half-plane, denoted by \(w\), continues around the puncture by the product of the two reflections, a translation by \(2\) or \(-2\).
Consequently \(\exp(i\pi w)\) is single-valued and bounded near the puncture and extends across it with a zero, since a nonzero value would give a single-valued logarithm there.
Locally \(w\) is therefore a nonzero multiple of \(\log z\) plus a holomorphic function.
Substitution gives Schwarzian \(1/(2z^2)+O(1/z)\).
At infinity take \(z=1/x\), so the Schwarzian in \(x\) is \(1/(2x^2)+O(x^{-3})\) by the chain rule.
These three conditions give
\[
 \{\phi,x\}=\frac12\left(\frac1{x^2}+\frac1{(1-x)^2}
                                  +\frac1{x(1-x)}\right),
\]
since the difference has at most simple poles at zero and one and decays as \(O(x^{-3})\).
The chain rule, \(x'=-x(1-x)\) and \(\{x,u\}=-1/2\) now yield
\[
                 \{g,u\}=-\frac{x(1-x)}2=-\frac1{8\cosh^2(u/2)}.
\]
In particular \(Y=(2L g')^{-1/2}\) satisfies
\[
       Y''=\frac{Y}{16\cosh^2(u/2)},\qquad Y(0)=1,\quad Y'(0)=0.       \tag{2}
\]
Indeed \(Y''/Y=-\{g,u\}/2\) by differentiation, and the initial derivative vanishes by oddness of \(g\).

<a id="bounds"></a>
## Bounds for the derivative and the omitted lift

For \(u\ge0\), (2) gives \(Y\ge1\), hence
\[
       m(u):=0.95+0.075u
        <1+\tfrac14\log\cosh(u/2)\le Y(u)\le\cosh(u/4).                \tag{3}
\]
The middle inequality follows by integrating \(Y''\ge1/(16\cosh^2(u/2))\) twice.
The tangent to the resulting lower bound at \(u=\log4\) has slope \(3/40\) and intercept \(1+\tfrac14\log(5/4)-\tfrac3{40}\log4>0.95\).
For the upper bound, \(Y''\le Y/16\) makes \(Y'\cosh(u/4)-Y\sinh(u/4)/4\) nonincreasing from zero.
Thus \(Y/\cosh(u/4)\) is nonincreasing.

Set
\[
          b=\log\frac{1-a}{a},\qquad d=\log\frac{1-a^2}{a^2}.
\]
We use the rational estimates
\[
 \begin{gathered}
  0.28642<a<0.28643,\qquad 0.912<b<0.914,\qquad 2.414<d<2.416,\\
  4.35<L<4.4,\qquad \cosh(b/4)<1.027 .
 \end{gathered}                                                       \tag{4}
\]
Details of these elementary checks are [below](#numbers).
Lift \(W\) through \(V\) with initial value \(g(b)\), then postcompose this lift with \(z\mapsto(z-g(b))/(1-g(b)z)\) to obtain \(G:\mathbb D\to\mathbb D\) fixing zero.
The disk is simply connected, and the [lifting and Schwarz lemma inputs](../audits/reviews/Yin_R_G2577_v1.md#sources-and-limits) apply as in C965 v4.
Since \(V(g(d))=a^2\), the map \(G\) omits
\[
                p=\frac{g(d)-g(b)}{1-g(b)g(d)}>0.
\]
By (2) and (3), \(g(u)\le u/(2L)\) for \(u\ge0\), and
\[
       g(d)-g(b)\le\int_b^d\frac{du}{2L m(u)^2}
                =\frac{d-b}{2L m(b)m(d)}.
\]
Consequently
\[
 p\le\frac{d-b}{2L m(b)m(d)(1-bd/(2L)^2)}
   <\frac{1.504}{8.7m(0.912)m(2.414)(1-0.914\cdot2.416/8.7^2)}
   <0.155.
\]
The [punctured disk estimate of C965 v4](Yin_C_G0965_v4.md#four) gives
\[
         |G'(0)|\le \frac{v}{\sinh v}<0.594,\qquad
         v=\log(1/p)>1.86 .
\]
Indeed \(-\log((p-G)/(1-pG))\) has a holomorphic branch on the disk taking values in the right half-plane, so the Schwarz lemma bounds its derivative at zero by \(2v\).
The resulting ratio \(v/\sinh v\) decreases for \(v>0\).
Using \(|W'(0)|=4a|f'(0)|\) and \(|x'(b)|=a(1-a)\), the chain rule gives
\[
 |f'(0)|=\frac{(1-a)(1-g(b)^2)}{4g'(b)}\,|G'(0)|
       \le\frac{(1-a)L}2 Y(b)^2\,|G'(0)|
       <1.657\cdot0.594<0.99,
\]
where \(0.714\cdot2.2\cdot1.027^2<1.657\).
This proves (1).

<a id="numbers"></a>
## Rational estimates

For \(L\) use the [beta expansion of C965 v4](Yin_C_G0965_v4.md#three),
\[
 L=\frac{S^2}{\sqrt2\,\pi},\qquad
 S=\sum_{n\ge0}\frac{4a_n}{(4n+1)2^n},\qquad a_n=(3/4)_n/n!.
\]
The sum through \(n=4\) exceeds \(4.404\) and adding the tail bound \(4a_5/(21\cdot16)\) leaves it below \(4.411\), since \(a_n\) decreases.
Use \(1.414<\sqrt2<1.415\) and \(3.14<\pi<22/7\) to obtain (4).

Squaring verifies \(3.60555<\sqrt{13}<3.60556\), which gives the bounds on \(a\).
For the exponential comparisons one can use, for \(0<z\le 2.416\),
\[
   E(z)=\sum_{k=0}^{14}\frac{z^k}{k!}
     <e^z<E(z)+\frac{z^{15}}{15!(1-z/16)}
\]
by the geometric tail bound.
In particular
\[
 \begin{aligned}
 e^{0.912}&<1/0.28643-1<1/0.28642-1<e^{0.914},\\
 e^{2.414}&<1/0.28643^2-1<1/0.28642^2-1<e^{2.416}.
 \end{aligned}
\]
The same bounds give \(\cosh(0.914/4)<1.027\), \(e^{0.22}<5/4\), \(e^{1.4}>4\) and \(0.155e^{1.86}<1\).
Finally \(\sum_{k=0}^3 1.86^{2k}/(2k+1)!>1/0.594\) bounds the reciprocal of \(v/\sinh v\) from below.

## Assessment history

### Decision six

| Field | Value |
| --- | --- |
| date | 2026-12-29T04:38 |
| status | proved |
| reason | I accept the derivative bound for the six specified omissions. The computation on the side of the ideal triangle uses the equality normalization and the three cusp expansions at their recorded scope. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Six real omissions](#question) | Full meromorphic quantifier, prescribed values, derivative bound and covering consequence. |
| argument | [Squaring](#square) | All fibers, removable poles, base point and derivative. |
| argument | [Inverse covering](#inverse) | Side, symmetry, equality normalization, three cusps, Schwarzian and initial value problem. |
| argument | [Bounds](#bounds) | Comparison, lifted omission, Schwarz estimate, chain rule and strict conclusion. |
| argument | [Rational estimates](#numbers) | All series, tails and finite inequalities. |
| support | [Earlier case](Yin_C_G0965_v4.md#question) | Quadratic parameters and exclusion by the discriminant only. |
| dependency | [Beta expansion](Yin_C_G0965_v4.md#three) | Derivation and normalization of the series for \(L\). |
| dependency | [Side and disk estimate](Yin_C_G0965_v4.md#four) | Vertex order, imaginary side, symmetry and logarithmic estimate for one omitted lift. |
| support | [Schwarzian comparison](Yin_C_G0345_v905.md#cover) | Möbius invariance and uniqueness method only. |
| dependency | [Ideal triangle](../audits/literature/KRS11/Yin_U001.md#cover) | Infinite orders, reflected universal covering and inverse on a side. |
| dependency | [Hempel equality](../audits/literature/KRS11/Yin_U001.md#hempel) | Covering derivative at base value \(-1\) and normalization of \(L\). |
| support | [Source inspection](../audits/literature/KRS11/Yin_U001.md#inspection) | Edition, inspected passages and limits. |
| dependency | [Classical inputs](../audits/reviews/Yin_R_G2577_v1.md#sources-and-limits) | Lifting, Schwarz lemma, beta and gamma evaluations at the indicated uses. |
| dependency | [Source locations](../audits/reviews/Yin_R_G1504_v1.md#source-completeness-and-reliance) | Hat02 lifting, ABR01 holomorphic Schwarz lemma and Nat26 beta integral only. |
| review | [R2580](../audits/reviews/Yin_R_G2580_v1.md#finding) | Isolated independent review of the full analytic argument, rational estimates and external inputs. |

## Current assessment

[Selected decision](#decision-six)
