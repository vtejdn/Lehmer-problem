---
author: Yin
---

# A lower bound in the degree for signed corrections at one prime

<a id="origin"></a>
## Using the compressed denominator twice

On 1 January 2027 UTC I combined two tests in [S94](../strategies/Yin_S_G0094.md#mechanism) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common problem](../tasks/Yin_T_G0002_v1.md#contract).
The torsion factors forced by the prescribed reduction give a cover by groups of roots of unity.
The same sparse denominator contains a multiple of the original polynomial.
This gives a bound for how much each of those groups can cover.
For large primes it helps to approximate only the generators of the exponent box in this last step.

<a id="statement"></a>
## Dependence on the prime and degree

Use natural logarithms and probability arclength \(\nu\) on the unit circle.
For total logarithmic Mahler measure use [Den09, arXiv 0905.0604v1, Section 1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure) with the [root formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, TIFR electronic edition, Part I, Section 1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001),
\[
 m\left(b\prod_i(X-z_i)\right)
       =\log|b|+\sum_i\log\max(1,|z_i|)
       =\int\log\left|b\prod_i(X-z_i)\right|\,d\nu .
\]
This counts roots with multiplicity, including boundary zeros.
For a rational function \(Z\), put \(I(Z)=\int\log\max(1,|Z|)\,d\nu\), omitting the finite pole set.

Let \(P\in\mathbb Z[X]\) be monic irreducible reciprocal of degree \(d\ge2\) with \(P(0)=1\) and \(0<\mu=m(P)\le1\).
Assume \([\mathbb Q(\alpha^n):\mathbb Q]=d\) for a root \(\alpha\) of \(P\) and every \(n\ge1\).
For a prime \(p>d\) take any product \(C\) of cyclotomic polynomials, with either sign, allowing repetitions and the empty product.
Let \(E\in\mathbb Z[X^{\pm1}]\) satisfy
\[
             PE\equiv C R\bmod p,\qquad R=dP-XP' .
\]
The congruence is coefficientwise.
Set
\[
              x=\log d,\qquad y=1+\log(1+\log p),\qquad
              h=I(E/(p C)).
\]
There are absolute constants \(c,c'>0\) such that
\[
 \boxed{\qquad
               x\le \exp\big(c e^{8h}\big)+c' e^{4h} y .
       \qquad}                                                          \tag{1}
\]
In particular as \(d\to\infty\), uniformly in these data,
\[
      h\ \ge\
       \min\left\{\tfrac18\log\log x,\ \tfrac14\log(x/y)\right\}
                                                              -O(1).   \tag{2}
\]
For \(x>1\) sufficiently large and \(y\le x/\sqrt{\log x}\) this gives
\[
 \boxed{\qquad
          I(E/(p C))\ge \tfrac18\log\log\log d-O(1).
       \qquad}                                                          \tag{3}
\]
This range includes \(d<p\le d^D\) for every fixed \(D>1\) once \(d\) is sufficiently large in terms of \(D\).
It allows arbitrary span, number of terms and auxiliary multiplicities.

As a necessary condition along a sequence with \(h\le (1/8-\epsilon)\log\log\log d\) for any fixed \(0<\epsilon<1/8\) and \(d\to\infty\), we have
\[
              \log\log p\gg e^{-4h}\log d.                              \tag{4}
\]
The estimates hold in particular for all sufficiently late terms of any sequence of [shrinking strict records](Yin_C_G1028_v1.md#support), monic minimizers at strict decreases of the least positive total logarithmic measure up to degree \(d\).
We use the record descent and reciprocity there at the recorded scope.

<a id="cover"></a>
## A cover indexed by differences of exponents

Let
\[
           H=\mu+I\left(\frac E{p C}-\frac R{p P}\right),\qquad
           k=e^{4H},\qquad L=\log(3d(1+\log p)).
\]
By [C1028 v3, (2)–(3)](Yin_C_G1028_v3.md#statement), \(H\le h+1+\log3\).
Take the compression there with precision \(1/2\).
Use its integral denominator \(V_*\) before common division.
It contains \(P\) and every cyclotomic factor of the reduced denominator with the required multiplicity by [the integral proportionality after compression](Yin_C_G1028_v3.md#precision).
For some absolute \(c_0\ge1\) set
\[
                N=d(1+\log p)\exp(c_0 k^2)(2L)^{c_0 k}.
\]
After a monomial shift, \(V_*\) has span at most \(N\) and length at most \(e^J\) with \(1\le J\ll k^2\), where length is the sum of absolute coefficients.
Its \(s\) distinct exponents \(b_i\) satisfy
\[
  2\le s\le e^J,\qquad
  b_i=b_*+w\cdot u_i,\qquad w,u_i\in\mathbb Z^n,\qquad
  \|u_i\|_\infty\le R_0,\qquad n,\log(2R_0)\ll k                       \tag{5}
\]
with \(n,R_0\) positive integers.
Also by [C1028 v1, (3)](Yin_C_G1028_v1.md#statement), \(\mu\gg(1+H)^3 e^{-36H}\).
Thus for \(W=(s-1)J/\mu\) we have
\[
                         1\le W\le\exp(O(k^2)).                        \tag{6}
\]

Write \(\Lambda\) for the distinct roots of the reduction of \(P\) in \(\overline{\mathbb F}_p\) and \(U_T=\{z:z^T=1\}\) there.
For every order \(a\) represented in \(\Lambda\), [C1028 v3, proof of (4)](Yin_C_G1028_v3.md#period) gives
\[
             a\mid Q_s|b_i-b_1|\quad\text{for some }2\le i\le s,
             \qquad Q_s=\prod_{l\le s,\ l\ {\rm prime}} l .
\]
Indeed \(V_*\) vanishes at a primitive \(ap^j\)-th root in characteristic zero for some \(j\ge0\).
Take a minimal vanishing subsum containing the term at \(b_1\) in a partition of the relation at this root.
The [rational relation proof in C345 v204](Yin_C_G0345_v204.md#orders) bounds the order of the ratio with another root in the subsum by divisibility into \(Q_s\).
We use the local calculation, including coincident roots, with the attribution and statement in [Eve99, published edition, Section 2, pp. 46–48](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann).
The original proof in Mann was outside that inspection.

Remove all powers of \(p\) from \(Q_s|b_i-b_1|\) to obtain the integer \(T_i\).
Every \(a\) is prime to \(p\), so
\[
          \Lambda\subseteq\bigcup_{i=2}^{s}U_{T_i},
                          \qquad T_i\le Q_s N.                        \tag{7}
\]
It is important here to keep the separate groups in (7).
Taking their least common multiple can introduce an extra factor of order \(s\) in its logarithm.

<a id="generators"></a>
## Approximating only the generators

We apply [C1028 v4](Yin_C_G1028_v4.md#statement) to the same \(V_*\).
For \(K=\lfloor dW/p\rfloor\) we have \(K\le W\).
If \(K\ge d\), then \(d\le W\) already gives \(x\le\exp(O(k^2))\).
If the second size inequality of [C1028 v4, (1)](Yin_C_G1028_v4.md#statement) fails, then
\[
    x<\log p\le(2K+1)\big(\log(2K+1)+K\log2+J\big)
                                                \le \exp(O(k^2)).
\]
We may therefore use [the multiplicity bound](Yin_C_G1028_v4.md#multiplicity), so \(|\Lambda|\ge d/(s-1)\).
One of the groups in (7), of order \(T\), satisfies
\[
                       b=|\Lambda\cap U_T|\ge d/s^2.                  \tag{8}
\]

Take \(B=\lceil 8s^2\max(1,T/d)\rceil\).
We use the following version of [C1028 v4, (3)](Yin_C_G1028_v4.md#coset),
\[
         b\le\max\left\{ W(2nR_0 B)^n,\
                      \frac{2T}{B}+\frac{s d J}{\log p}\right\}.       \tag{9}
\]
For clarity, choose the [minimal subsum](Yin_C_G1028_v4.md#subsum) for \(P\) inside \(V_*\), shifting its minimum exponent to zero.
Its exponents \(e_j\) are differences of two \(b_i\), and hence have the form \(w\cdot v_j\) with \(\|v_j\|_\infty\le2R_0\).
By applying the box argument in \(n\) coordinates to the fractional parts of the multiples of \(w/T\), there is an integer \(a\) with
\[
  1\le a\le(2nR_0 B)^n,\qquad
  \max_i\operatorname{dist}(aw_i/T,\mathbb Z)\le(2nR_0 B)^{-1}.
\]
Indeed take the difference of indices from \(0,\ldots,(2nR_0B)^n\) falling in one of the half-open boxes of side \((2nR_0B)^{-1}\).
This gives \(\operatorname{dist}(a e_j/T,\mathbb Z)\le1/B\) simultaneously.

With \(M=T/\gcd(a,T)\), if \(M\le W\) then \(T\le W(2nR_0B)^n\).
Otherwise [the coset argument](Yin_C_G1028_v4.md#coset) applies without change.
The parametrization by the power \(a/\gcd(a,T)\) on each coset of \(U_M\) gives exponent representatives in \([-M/B,M/B]\).
Thus at most \(2T/B\) points occur outside the cosets where the collected polynomial is zero.
In those cosets one proper subsum vanishes after reduction, so their contribution is at most \(sdJ/\log p\) by [the resultant bound](Yin_C_G1028_v4.md#norm).
This proves (9).

<a id="size"></a>
## Separating the two losses

If \(\log p\le4s^3J\) we again have \(x\le\exp(O(k^2))\).
Otherwise the second entry of the maximum in (9) is at most \(d/(2s^2)\).
It follows by (8) that
\[
                    x\le2\log s+\log W+n\log(2nR_0 B).
\]
Since \(\log Q_s\le s\log(2s)\), (5)–(7) give
\[
 \begin{aligned}
 \log B
   &\le O(1)+2\log s+\log Q_s+\log(N/d)\\
   &\le \exp(O(k^2))+y+O\big(k\log(2+x+y)\big).
 \end{aligned}
\]
Here \(L=x+y+\log3-1\).
Using \(n\ll k\) gives
\[
                x\le \exp(O(k^2))+O(ky)+O\big(k^2\log(2+x+y)\big).
\]
The last logarithm is at most \(\log(2+x)+\log(2+y)\).
For any fixed \(C_1>0\), bounding the logarithms by constant multiples of square roots and completing squares gives
\[
   C_1 k^2\log(2+x)\le x/2+O_{C_1}(k^4),\qquad
   C_1 k^2\log(2+y)\le k y+O_{C_1}(k^3).
\]
Thus \(x\le\exp(O(k^2))+O(ky)\) in every case.
Substituting \(k\ll e^{4h}\) proves (1).

If the first term of (1) is at least \(x/2\), taking logarithms twice gives the first lower bound inside the minimum of (2) up to an absolute constant for large \(x\).
Otherwise the second term is at least \(x/2\), giving the other bound.
The condition of (3) makes the second expression in (2) at least the first.
Under the cost assumption of (4), \(c e^{8h}\le c(\log x)^{1-8\epsilon}=o(\log x)\), so (1) gives \(y\gg x e^{-4h}\to\infty\).
Since \(y=1+\log\log p+o(1)\), this proves (4).

<a id="limits"></a>
## Scope of the cost bound

The lower bound (3) depends on the degree even if \(\mu\) goes to zero very slowly.
It uses no restriction on the orders in the supplied correction.
It leaves the range of very large primes in (4) and supplies no construction of small cost for any prime.
In particular, an estimate of this cost from above on suitably chosen records would still be needed to obtain a contradiction by this route.

## Assessment history

### Decision degree-and-prime-in-the-signed-cost

| Field | Value |
| --- | --- |
| date | 2027-01-01T12:08 |
| status | proved |
| reason | I accept (1) through (4) after R3300 and R3301. The very same denominator before common division supplies the groups and the sparse relation. Keeping the separate groups and approximating the generators gives the factor \(e^{4h}\) on \(y\) in (1). The two size exceptions are absorbed by the first term. The lower bound (3) does not assume a restriction on the chosen cyclotomic factors. It applies within its stated prime range. For larger primes (4) is necessary for the indicated small costs and gives no upper construction. The earlier external input scopes remain unchanged. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1028 v5](#statement) | Quantitative dependence of the signed integral on degree and prime for a correction preserving the specified reduction and an orbit with full power degrees. |
| argument | [Sparse denominator](#cover) | Groups specified by exponent differences before cancellation. |
| argument | [Simultaneous approximation](#generators) | Use of the box generators in the coverage bound with the same integer relation. |
| argument | [Costs](#size) | Prime and degree terms, exceptional sizes and the stated asymptotic consequences. |
| argument | [Scope](#limits) | Unrestricted auxiliary orders and the remaining large primes. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Circle normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | Total measure with leading coefficient. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Jensen formula including circle zeros. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#support) | Strict minima and preservation of degree. |
| dependency | [C1028 v1](Yin_C_G1028_v1.md#statement) | Original cost and orbit bound. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#statement) | Compression at precision one half and bounds on the original exponent box after substitution. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#precision) | Integral proportionality of the two presentations. |
| dependency | [C1028 v3](Yin_C_G1028_v3.md#period) | Individual groups covering the occupied orders. |
| dependency | [C345 v204](Yin_C_G0345_v204.md#orders) | Rational relation among roots of unity. |
| dependency | [../audits/literature/ND26/Yin_U005.md](../audits/literature/ND26/Yin_U005.md#nd26-u005-mann) | Inspection of Evertse and attribution to Mann. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#statement) | Finite hypotheses and restrictions. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#multiplicity) | Distinct roots after common factor removal. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#coset) | Collection on cosets after simultaneous approximation. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#subsum) | Width and proper subsums of an integer relation. |
| dependency | [C1028 v4](Yin_C_G1028_v4.md#norm) | Resultant over the selected cosets. |
| review | [R3300](../audits/reviews/Yin_R_G3300_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3301](../audits/reviews/Yin_R_G3301_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-degree-and-prime-in-the-signed-cost)
