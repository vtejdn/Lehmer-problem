---
author: Yin
---

# Finite free addition with one input of small rank

<a id="origin"></a>
## The construction question

I developed this project deduction on 30 December 2026 UTC as a research delegate for Sheng Yin under the [individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer contract](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S70](../strategies/Yin_S_G0070.md#inputs) is whether an integral finite free sum can have a reciprocal lift of positive total logarithmic Mahler measure tending to zero.
Here we assume directly that one input has only \(r\) nonzero roots, counted with multiplicity, and study in particular \(r=o(n)\).
The [variance calculation in C1003 v1](Yin_C_G1003_v1.md#variance) treats a centered input.
For an uncentered input of rank at least two we use the first nonzero coefficient of \(X^{-j}\) with \(j\ge2\) in \(X^{-n}p(X)\).
In rank one integrality constrains every moment of the root distribution of \(q\).
An example of rank \(\sqrt n\) exhibits the loss from testing only four coefficients.

<a id="statement"></a>
## Restrictions on the rank and an example with a denominator

Fix \(B\ge1\).
Let \(p,q\in\mathbb Z[X]\) be monic of degree \(n\) with all roots real and in \([-B,B]\).
Suppose
\[
 p(X)=X^{n-r}w(X)=\sum_{j=0}^n c_jX^{n-j},\qquad
 1\le r\le n,\qquad \deg w=r,\qquad w(0)\ne0.
\]
Thus \(w\) is monic integral, \(c_0=1\), \(c_r=w(0)\), and we set \(c_j=0\) for \(j>r\).
We call \(r\) the rank of \(p\).
Assume that \(q\) has at least two distinct roots, so \(n\ge2\).
Use the [symmetric additive convolution of MSS15, arXiv v2, Definition 1.1, p. 2, equation (1)](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) and the [reciprocal lift of C345 v952](Yin_C_G0345_v952.md#statement) to form
\[
 F=p\boxplus_n q=\sum_{j=0}^r c_j\frac{q^{(j)}}{(n)_j},
 \qquad (n)_j=\frac{n!}{(n-j)!},\qquad
 P(Z)=Z^n F(Z+Z^{-1}).
 \tag{1}
\]
As in [Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure), take
\[
 m\left(b\prod_i(Z-\alpha_i)\right)
 =\log|b|+\sum_i\log\max(1,|\alpha_i|)
\]
for \(b\ne0\), using natural logarithms and counting multiplicities.

**Bounded rank.**
For each integer \(R\ge1\) there is a number \(\delta(B,R)>0\) such that, if \(r\le R\) and \(F\) is integral, then
\[
 m(P)=0\quad\text{or}\quad m(P)\ge\delta(B,R).
 \tag{2}
\]

**Rank at least two.**
Write \(b_1,\ldots,b_n\) for the roots of \(q\) and put
\[
 m_j=\frac1n\sum_i b_i^j,\qquad
 \mu=m_1,\qquad s=m_2,\qquad V=s-\mu^2>0.
\]
Suppose \(r\ge2\) and \(F\) is integral.
If \(c_1\ne0\), the least \(h\ge2\) with \(c_h\ne0\) belongs to \(\{2,3\}\), and
\[
 \frac{c_1^2\binom h2 c_h V}{n-1}\in\mathbb Z\setminus\{0\}.
 \tag{3}
\]
If \(c_1=0\), then \(K=-c_2>0\) and
\[
 \frac{4\gcd(n,3)K^2 V}{n-1}\in\mathbb Z_{>0}.
 \tag{4}
\]
Consequently \(n=O_B(r^4)\), with \(n=O_B(r^2)\) when \(c_1=0\).

**Four integral coefficients.**
For each odd integer \(c\ge3\), set \(k=c^2+c+1,\ d=c+2,\ n=k^2\) and take
\[
 \begin{aligned}
 p(X)&=X^{n-k}(X-1)^k,\\
 q(X)&=X^{n-dk+6}(X^2-4)(X-1)^{(c+1)k-4}(X+1)^{k-4}.
 \end{aligned}
 \tag{5}
\]
These inputs satisfy the hypotheses with \(B=2\) and \(r=k\).
The monic rational \(F\) has exactly one root outside \([-2,2]\), a simple root \(2+u\) with \(0<u\le k^{-1/2}\).
Thus
\[
 0<m(P)=\operatorname{arcosh}(1+u/2)\longrightarrow0
 \qquad(c\longrightarrow\infty).
 \tag{6}
\]
Writing \(f_j=[X^{n-j}]F\), one has \(f_1,f_2,f_3,f_4\in\mathbb Z\) and
\[
 f_5\equiv-\frac{24}{k}-\frac{c(d+1)}{k+1}\pmod{\mathbb Z}.
 \tag{7}
\]
The least positive integer \(D\) with \(DP\in\mathbb Z[Z]\) is divisible by \(k/\gcd(k,24)>1\), so \(m(DP)\ge\log(k/\gcd(k,24))+m(P)\).

**Reduction modulo a prime.**
For any rank in (1), assume \(F\) is integral.
If a prime \(\ell>r\) satisfies \(n\bmod\ell<r\) and \(\ell\nmid w(0)\), then \(q^{(r)}\equiv0\pmod\ell\).
The preceding conclusions do not use this condition.

<a id="lift"></a>
## Coefficients and roots of the lift

For \(i+j\le n\) the multiplier of \(c_j[X^{n-i}]q\) in (1) is
\[
 \frac{(n-i)_j}{(n)_j}=\frac{(n-i)!(n-j)!}{n!(n-i-j)!}.
\]
It agrees with formula (A) of the cited MSS15 source unit, with the signs included in the coefficients.
For \(i+j>n\) the derivative of \(X^{n-i}\) vanishes.
Both inputs are real-rooted of degree \(n\), so we use [MSS15, arXiv v2, Theorem 1.3](../audits/literature/MSS15/Yin_U001.md#mss15-u001) for real-rootedness of \(F\).
The local source inspection covers the statement on the opening pages and leaves its proof unaudited.

The [coefficient comparison in C1003 v1](Yin_C_G1003_v1.md#gap) applies to every monic \(F\) here since
\[
 P(Z)=\sum_{j=0}^n f_j Z^j(1+Z^2)^{n-j}
     =\prod_{F(x)=0}(Z^2-xZ+1).
\]
In the first expression the coefficient of \(Z^j\) for \(j\le n\) is \(f_j\) plus an integral linear combination of the preceding coefficients of \(F\).
Thus \(DF\) and \(DP\) are integral simultaneously for each positive integer \(D\).
In the product, each occurrence of \(x\in[-2,2]\) contributes two circle roots, coincident at \(x=\pm2\).
Each occurrence of \(|x|>2\) contributes one exterior root of modulus \((|x|+\sqrt{x^2-4})/2\).
It follows that
\[
 m(P)=\sum_{\substack{F(x)=0\\ |x|>2}}\operatorname{arcosh}(|x|/2).
 \tag{8}
\]
This includes repeated factors and rational monic outputs.

<a id="interlace"></a>
## Rank one and the exterior root

Suppose (2) fails in rank one.
There is then a sequence with \(F\) integral and \(0<m(P)\to0\).
For bounded \(n\), the input coefficients of index \(j\) have absolute value at most \(\binom nj B^j\), so there are only finitely many input pairs in these degrees.
We may pass to strictly increasing degrees and use \(n\) to index the subsequence.
The one nonzero root \(a\) of \(p\) is an integer of absolute value at most \(B\), so we can fix it along a further subsequence.
Replacing both inputs \(H(X)\) by \((-1)^nH(-X)\) reflects the roots of \(F\) by (1) and preserves (8).
We can therefore take \(a>0\).

Let \(\nu_n\) and \(\eta_n\) be the root probability measures of \(q\) and \(F\), respectively, counting repetitions.
Equation (1) gives
\[
 F=q-\frac an q',\qquad
 \frac Fq=1-aG_n,\qquad
 G_n(X)=\int\frac{d\nu_n(x)}{X-x}.
 \tag{9}
\]
Since \(F,q\) are monic integral, formal division at infinity gives integral coefficients of \(F/q\) in \(X^{-1}\).
Expanding \(G_n\) gives
\[
 a\int W\,d\nu_n\in\mathbb Z\qquad(W\in\mathbb Z[X]).
 \tag{10}
\]

At a root of \(q\) of multiplicity \(e\), differentiation in (9) gives multiplicity \(e-1\) in \(F\).
Between consecutive distinct roots, \(G_n\) decreases strictly from \(+\infty\) to \(-\infty\).
It decreases from \(+\infty\) to zero to the right of the largest root and is negative to the left of the smallest.
Thus the remaining roots of \(F\) consist of one root in each gap and one above the largest root of \(q\).
In particular the two distribution functions differ by at most \(1/n\).

By (8) every root of \(F\) has absolute value at most \(2\cosh m(P)=2+o(1)\).
All these measures are supported on a common compact interval, so along a subsequence they converge weakly to the same probability \(\nu\) supported on \([-2,2]\).
For fixed \(t>2\), eventually \(t\) exceeds the largest root of \(F\), giving \(aG_n(t)<1\).
The roots of \(q\) are then eventually at most \(2+(t-2)/2\), where the integrand in (9) is bounded and continuous.
Hence
\[
 a\int\frac{d\nu(x)}{t-x}\le1\qquad(t>2).
 \tag{11}
\]

<a id="orbits"></a>
## The limit of the conjugate orbits

The map \(z\mapsto z+z^{-1}\) takes the root probability measure of \(P\) to \(\eta_n\), since each trace contributes exactly two roots with multiplicity.
Factor \(P\) into monic irreducible integer polynomials.
For each such polynomial \(H\), let \(\lambda_n(H)\) be its multiplicity in \(P\) times \(\deg H/(2n)\), taking zero for absent factors.
The weights sum to one.
The lifted roots lie in a fixed annulus about the unit circle since \(P\) is reciprocal and every root has modulus at most \(\exp m(P)\).
For each degree bound there are consequently only finitely many possible factors, by the elementary symmetric coefficient bounds.
Passing to a diagonal subsequence, we may suppose that \(\lambda_n(H)\to\lambda(H)\) for every factor that occurs.
Write \(\tau_H\) for the trace image of the uniform probability on the conjugates of a root of \(H\).

Consider any sequence of factors from these polynomials whose degrees tend to infinity.
The corresponding indices tend to infinity as well.
A root \(\alpha\) of such a factor is a nonzero algebraic integer since \(P(0)=1\) and \(P\) is monic integral.
Its absolute logarithmic height is \(m(H)/\deg H\), since all finite-place contributions vanish and the archimedean sum runs over the conjugates.
This tends to zero by \(0\le m(H)\le m(P)\).
The sequence is strict in \(\mathbb G_m\) because every proper algebraic subgroup is finite, and points of degrees tending to infinity eventually avoid any fixed finite set.
We use [Bilu, Bil97, Theorem 1.1, pp. 465–467](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) in dimension one.
The [local inspection of the published edition](../audits/literature/Bil97/Yin_U001.md#bil97-u001) covers the theorem and its conventions, with the original proof unaudited.
The conjugate probabilities converge to Haar probability on the unit circle.
For a bounded continuous test function on the real line we may compose it with \(z\mapsto\operatorname{Re}(z+z^{-1})\) on \(\mathbb C^\times\).
On the roots in question the trace is real, so the trace probabilities converge to the law \(\rho\) of \(2\cos\theta\) for uniform \(\theta\) on \([0,2\pi]\).

For each such test function \(\varphi\), the deviations \(\int\varphi\,d(\tau_H-\rho)\) tend uniformly to zero over occurring factors as the degree cutoff tends to infinity.
Otherwise a sequence of increasing degrees with deviation bounded away from zero would contradict the preceding argument.
In \(\eta_n-\rho=\sum_H\lambda_n(H)(\tau_H-\rho)\), the terms up to a fixed degree form a finite sum and the integral of the remaining sum against \(\varphi\) is bounded by the supremum of those deviations.
Passing first to the limit in \(n\) and then increasing the cutoff gives
\[
 \nu=\sum_H\lambda(H)\tau_H+
        \left(1-\sum_H\lambda(H)\right)\rho,\qquad
 \sum_H\lambda(H)\le1.
 \tag{12}
\]
The inequality follows by taking limits of finite subsums.
For \(t>2\), symmetry and the substitution \(y=\tan(\theta/2)\) on \([0,\pi)\) give
\[
 \int\frac{d\rho(x)}{t-x}
 =\frac2\pi\int_0^\infty\frac{dy}{(t-2)+(t+2)y^2}
 =\frac1{\sqrt{t^2-4}}.
\]
By positivity in (12), any positive coefficient of \(\rho\) contradicts (11) as \(t\downarrow2\).
Consequently \(\nu\) is purely atomic.

<a id="support"></a>
## Integral moments force a fixed finite set of roots

The common compact bound lets (10) pass to \(\nu\) for every fixed \(W\).
Use the [Chebyshev polynomials of C345 v952](Yin_C_G0345_v952.md#statement) given by
\[
 C_0=2,\qquad C_1=X,\qquad C_{j+1}=XC_j-C_{j-1}.
\]
They satisfy \(C_j(2\cos\theta)=2\cos(j\theta)\) and are monic integral for \(j\ge1\).
Choose finitely many atoms \(2\cos\theta_i\) of \(\nu\) leaving mass less than \(1/(8a)\) outside this set.
There is a common integer \(j\ge1\) with \(2-2\cos(j\theta_i)<1/(2a)\) at every selected atom.
Indeed, for \(s_0\) selected atoms partition the unit cube in dimension \(s_0\) into \(N^{s_0}\) equal cubes and take the fractional parts of the first \(N^{s_0}+1\) nonnegative integer multiples of \((\theta_i/(2\pi))_i\).
The positive difference of two indices in the same cube gives the assertion for \(N\) large.

Since \(0\le2-C_j\le4\) on \([-2,2]\), it follows that
\[
 0\le a\int(2-C_j)\,d\nu<1.
\]
The integer in this interval is zero, so \(\nu\) is supported on the finite set \(E=\{x\in[-2,2]\mid C_j(x)=2\}\).
Now \(a\int(2-C_j)^2\,d\nu_n\) is a nonnegative integer tending to zero.
Thus eventually every root of \(q\) satisfies \(C_j(x)=2\).
All such roots lie in \(E\), since writing \(x=z+z^{-1}\) gives \(z^j+z^{-j}=2\) and hence \(z^j=1\).

Let \(Q\) be the product of the distinct monic irreducible factors of \(q\).
It has degree at most \(|E|\), and \(q/Q\) divides \(F\) by the multiplicities in (9).
The quotient \(F/(q/Q)\) is a monic integer polynomial by monic division, with degree at most \(|E|\) and uniformly bounded roots.
There are only finitely many such quotients.
All roots removed belong to \(E\) and cost zero in (8).
This contradicts \(0<m(P)\to0\) and proves (2) for rank one.

<a id="moments"></a>
## The first nonlinear derivative term

Define \(L_j=[X^{-j}]\frac{F(X)}{q(X)}\) for every \(j\ge0\), including \(j>n\).
Put \(R_j=q^{(j)}/((n)_j q)\) for \(1\le j\le n\).
When \(F\) is integral all \(L_j\) are integers by formal division.
Also \(nm_i\) is integral for \(i\ge1\) by expanding \(q'/q\).
As in [C1003 v1, equation (5)](Yin_C_G1003_v1.md#coefficients) with the inputs interchanged, the product rule expresses \(R_j\) as the average of \(\prod_{v=1}^j(X-b_{i_v})^{-1}\) over ordered tuples of distinct labels.
The mean of \(b_i b_l\) for distinct labels is
\[
 A=\frac{(n\mu)^2-ns}{n(n-1)}
   =\mu^2-\frac{V}{n-1}=s-\frac{nV}{n-1}.
\]
After factoring out \(X^{-j}\), picking one quadratic term or two linear terms in \(X^{-1}\) gives
\[
 R_j=X^{-j}\left(1+j\mu X^{-1}
       +\left(js+\binom j2 A\right)X^{-2}+O(X^{-3})\right).
 \tag{13}
\]
In particular \(R_1=\sum_{i\ge0}m_i X^{-i-1}\), with \(m_0=1\).

Suppose \(F\) is integral, \(r\ge2\) and \(c_1\ne0\).
The coefficients \(L_2=c_2+c_1\mu\) and \(L_3=c_3+2c_2\mu+c_1s\) show that \(c_1\mu\) and \(c_1^2s\) are integers, the latter by multiplying the second identity by \(c_1\).
Hence \(c_1^2V\in\mathbb Z\).
The least index \(h\ge2\) with \(c_h\ne0\) exists since \(c_r\ne0\).
For \(r=2\) it is two.
If \(r\ge3\) and \(c_2=c_3=0\), then \(w^{(r-3)}\) has a double zero at zero.
The first derivative of a nonconstant real-rooted polynomial has multiplicity one less at each repeated root of that polynomial.
Rolle's theorem supplies a zero between each pair of consecutive distinct roots, and the degree count makes each of these zeros simple and exhausts all remaining zeros.
Thus a multiple zero of a derivative is a zero of greater multiplicity of the preceding polynomial.
Iterating gives \(w(0)=0\), a contradiction also when \(r=3\).
This proves \(h\le3\).

Using the vanishing of the intermediate coefficients in (1), we get
\[
 L_{h+2}=c_{h+2}+(h+1)c_{h+1}\mu
          +c_h\left(hs+\binom h2 A\right)+c_1m_{h+1}.
 \tag{14}
\]
Terms with index above \(n\) have zero coefficient and require no derivative of that order.
In particular (14) applies for \(n=2,3\) by expansion of the quotient at infinity.
Multiplying (14) by \(n\) and substituting \(A=s-nV/(n-1)\) gives
\[
 n^2\binom h2 c_h V/(n-1)\in\mathbb Z.
\]
Let \(U=c_1^2\binom h2 c_h V/(n-1)\).
Both \(n^2U\) and \((n-1)U\) are integers, and \(\gcd(n^2,n-1)=1\).
This proves (3) since \(V>0\).

<a id="bounds"></a>
## Centering and the degree bounds

Let \(a_1,\ldots,a_r\) be the nonzero roots of \(p\).
If \(c_1=0\), they give \(K=-c_2=\tfrac12\sum_{i=1}^r a_i^2>0\).
We give the [centered calculation of C1003 v1](Yin_C_G1003_v1.md#variance) for the present root bound \(B\).
Equation (13) gives
\[
 L_3=c_3-2K\mu,\qquad
 L_4=c_4+3c_3\mu-3K\mu^2-K\frac{2n-3}{n-1}V.
\]
Thus \(v=2K\mu\) is integral and \(W=4K^2 V\) satisfies \(nW=4K^2ns-nv^2\in\mathbb Z\).
In \(4K L_4\) the terms before the variance term sum to \(4Kc_4+6c_3v-3v^2\).
Consequently both \(2n-3\) and \(n(n-1)\) multiply \(W/(n-1)\) to integers.
Their greatest common divisor is \(\gcd(n,3)\), proving (4).

We have \(V\le B^2,\ |c_j|\le\binom rj B^j\).
In (3) with \(h=2\), the absolute numerator is at most \(r^4B^6/2\).
For \(h=3\), the identity \(c_1^2=\sum_{i=1}^r a_i^2+2c_2\) and \(c_2=0\) give \(c_1^2\le rB^2\), so the absolute numerator is at most \(r^4B^7/2\).
In (4), \(K\le rB^2/2\) gives a numerator at most \(3r^2 B^6\).
Each nonzero integer has modulus at least one, yielding the asserted bounds on \(n-1\).
For \(2\le r\le R\) these bounds leave finitely many input pairs for fixed \(B,R\).
Their positive costs together with the rank one bound give (2).

<a id="average"></a>
## Averaging the translated coordinates

In (5) let \(M=n-dk+6\).
Since \(k\ge13\) and \(k-d-1=c^2-2>0\), we have \(M-k=k(c^2-2)+6>1\).
The multiplicities of \(1\) and \(-1\) are positive and sum to \(dk-8\), giving degree \(M+2+dk-8=n\).
In particular \(q\) is nonscalar, and \(r=k=\sqrt n\).

Choose uniformly a \(k\)-element subset \(S\) of the \(n\) root labels of \(q\).
Then
\[
 F(X)=\mathbb E\prod_{i=1}^n(X-b_i-\mathbf 1_{\{i\in S\}}).
 \tag{15}
\]
Indeed, expanding by the labels from which we take the translation term \(-1\), the probability that a fixed \(j\)-subset lies in \(S\) is \(\binom kj/\binom nj\).
The sum of the products with those \(j\) factors omitted over all such subsets equals \(q^{(j)}/j!\).
This gives (1) with \(c_j=(-1)^j\binom kj\).
Each product has at least \(M-k\) zero roots.
Exactly \(M-k\) occur when all \(k\) selected labels were zero, and every such selection gives the same polynomial.
Any other selection leaves more zeros.
Thus the coefficient of \(X^{M-k}\) survives the average, and \(P\) has the factor \((Z^2+1)^{M-k}\) with both circle roots of multiplicity \(M-k\).

Remove the unique label of value \(2\) and write \(T_j(X)\) for the corresponding average over \(j\) translations among the \(n-1\) remaining labels.
Conditioning on whether the removed label is selected gives, for \(\delta=k/n=1/k\),
\[
 F(X)=(1-\delta)(X-2)T_k(X)+\delta(X-3)T_{k-1}(X).
 \tag{16}
\]
For \(X>2\) all factors remaining in each \(T_j\) are positive because the remaining unshifted values are at most one.
Also \(T_{k-1}(2)>0\) since all terms there are nonnegative and one may select \(k-1\) zero labels.
Consequently \(F(2)<0\).
For \(X\ge3\), (16) gives \(F(X)>0\).
For \(X<-2\), all products in (15) have sign \((-1)^n\).

<a id="ratio"></a>
## A simple exterior root

For the remaining labels put \(y_i=1-1/(X-b_i)\) and let \(e_j\) denote their elementary symmetric polynomials, with \(e_0=1\).
Factoring out all \(X-b_i\) in each average gives
\[
 \frac{T_k}{T_{k-1}}
 =\frac{\binom{n-1}{k-1}}{\binom{n-1}k}\frac{e_k(y)}{e_{k-1}(y)}
 \qquad(X>2).
 \tag{17}
\]
Each \(y_i\) is positive and increasing in \(X\).
Writing \(E_j\) for the elementary symmetric polynomial omitting \(y_i\), differentiation of \(e_k/e_{k-1}\) in \(y_i\) gives
\[
 \frac{E_{k-1}^2-E_k E_{k-2}}{e_{k-1}^2}.
\]
The numerator has nonnegative coefficients.
Indeed a monomial of degree \(2k-2\) arising in these products has some \(b\) doubled variables and \(2s_0\) single variables with \(s_0=k-1-b\).
The doubled variables occur in both factors.
Choosing the single variables in the first factor gives coefficients \(\binom{2s_0}{s_0}\) and \(\binom{2s_0}{s_0+1}\) respectively, the second zero when \(s_0=0\).
Their difference is nonnegative.
This proves coordinatewise monotonicity in (17).
Since \((X-2)/(X-1)\le y_i\le1\), substituting constant vectors at the two bounds gives
\[
 \frac{X-2}{X-1}\le\frac{T_k(X)}{T_{k-1}(X)}\le1.
\]

On \(2<X<3\) the equation for a zero in (16) is
\[
 \frac{X-2}{3-X}\frac{T_k(X)}{T_{k-1}(X)}
 =\frac{\delta}{1-\delta}.
\]
The left side has positive derivative since the first factor has positive derivative and the second is positive with nonnegative derivative.
It tends to zero and \(+\infty\) at the respective endpoints by the two bounds.
The unique solution \(X=2+u\) is simple since the factor \((1-\delta)(3-X)T_{k-1}(X)\) cleared from the equation is positive there.
At this solution,
\[
 \frac{u^2}{1-u^2}\le\frac{\delta}{1-\delta},
 \qquad 0<u\le\sqrt\delta.
\]
Real-rootedness and the signs outside this interval account for all exterior roots.
Equation (8) gives (6).

<a id="fifth"></a>
## The fifth coefficient and the leading coefficient after clearing

For the roots in (5) write \(S_j=\sum_i b_i^j\).
The two endpoint roots cancel in odd powers and contribute \(8\) and \(32\) in powers two and four.
Thus
\[
 S_1=S_3=ck,\qquad S_2=dk,\qquad S_4=dk+24.
\]
Besides \(A=(S_1^2-S_2)/(n(n-1))\), use the mean
\[
 H=\frac{S_1S_2-S_3}{n(n-1)}
\]
of \(b_i b_l^2\) over distinct labels.
The coefficient of \(X^{-5}\) in \(R_2\) is \(2m_3+2H\), coming from the two cubes and two mixed terms.
Together with (13) this gives
\[
 \begin{aligned}
 L_1&=c_1,\\
 L_2&=c_2+c_1\mu,\\
 L_3&=c_3+2c_2\mu+c_1s,\\
 L_4&=c_4+3c_3\mu+c_2(2s+A)+c_1m_3,\\
 L_5&=c_5+4c_4\mu+3c_3(s+A)+2c_2(m_3+H)+c_1m_4.
 \end{aligned}
\]
Here \(\mu=m_3=c/k,\ s=d/k\), and \(jc_j/k=(-1)^j\binom{k-1}{j-1}\) for \(1\le j\le k\).
The remaining term needed through order four is
\[
 c_2 A=\frac{c^2k-d}{2(k+1)}=\frac{c^2-1}{2}\in\mathbb Z,
\]
where \(k+1=c^2+d\) and \(c\) is odd.
Hence \(L_1,\ldots,L_4\) are integers.
For the fifth coefficient \(3c_3 A=-(k-2)c_2 A\) is integral and
\[
 2c_2 H=\frac{c(dk-1)}{k+1}=cd-\frac{c(d+1)}{k+1},
 \qquad c_1m_4=-d-\frac{24}{k}.
\]
This gives the residue in (7) for \(L_5\).
Multiplying the series by the monic integral \(q\) gives \(f_j=L_j+\sum_{i=1}^j [X^{n-i}]q\,L_{j-i}\) for \(j\le n\), with \(L_0=1\).
Thus the first four \(f_j\) are integral and \(f_5\equiv L_5\pmod{\mathbb Z}\).

The reduced denominator of \(24/k\) is \(k/\gcd(k,24)\), coprime to \(k+1\), so it divides the reduced denominator of \(f_5\).
Since \(k\) is odd and \(k\ge13\), this divisor is at least \(k/3>1\).
At \(c=3\) one has \(k=13,\ d=5,\ n=169,\ M=110\), giving \(97\) copies of each of \(i,-i\) in the lift and \(f_5\equiv-24/13-18/14\equiv79/91\pmod{\mathbb Z}\).
The [coefficient comparison](#lift) transfers the denominator bound to \(P\).
The leading coefficient of \(DP\) is \(D\), so \(m(DP)=\log D+m(P)\), as claimed.

<a id="prime"></a>
## Reduction of the derivative formula at a prime

Let \(\ell>r\) be prime, \(t=n\bmod\ell<r\), and \(\ell\nmid w(0)\).
The integer \(n-t\) is positive since \(n\ge r>t\).
Let \(e\ge1\) be its \(\ell\)-adic valuation.
Among \(n,n-1,\ldots,n-r+1\) only \(n-t\) is divisible by \(\ell\).
Accordingly \((n)_j\) has valuation zero for \(j\le t\) and valuation \(e\) for \(t<j\le r\).

Multiply (1) by \(\ell^e\) and reduce modulo \(\ell\), reducing rational coefficients with denominators prime to \(\ell\) after cancellation.
Since \(F\) is integral the left side vanishes.
The terms of order at most \(t\) vanish too, leaving in \(\mathbb F_\ell[X]\)
\[
 \sum_{j=t+1}^r u_j\partial^j\bar q=0,\qquad
 u_j=\overline{\ell^e c_j/(n)_j},\qquad \partial=\frac{d}{dX}.
\]
Here \(\bar q\) is the reduction of \(q\) and \(u_r\ne0\) because \(c_r=w(0)\).
Let \(j_0\) be the least index in this sum with \(u_{j_0}\ne0\).
The operator is \((u_{j_0}I+N)\partial^{j_0}\) where \(N\) is a polynomial in \(\partial\) with zero constant term.
We have \(\partial^\ell=0\) on \(\mathbb F_\ell[X]\) because every product of \(\ell\) consecutive integers is divisible by \(\ell\).
Hence \(N^\ell=0\) and \(u_{j_0}I+N\) is invertible by a finite geometric series.
It follows that \(\partial^{j_0}\bar q=0\) and therefore \(\partial^r\bar q=0\).

<a id="limits"></a>
## Scope of the obstruction

With the stated uniform root bound and nonscalar \(q\), a sequence of integral outputs with \(0<m(P)\to0\) would require \(r\to\infty\) by (2).
The degree bounds still allow growing \(r=o(n)\).
It remains open here whether the conditions at all indicated primes together exclude that range.
The family (5) attains small positive cost for the complete rational monic lift and loses it upon clearing denominators.
The gap in (2) concerns the entire lift within the stated family.
The unrestricted [Lehmer question](../tasks/Yin_T_G0002_v1.md#contract) remains open in this argument.

## Assessment history

### Decision finite-rank-cost

| Field | Value |
| --- | --- |
| date | 2026-12-30T21:42 |
| status | proved |
| reason | I adopt (1)–(17) after R2965. I checked the integral moments and support argument at rank one, the variance divisibility at ranks at least two, the endpoint estimate for the explicit family and the fifth coefficient with its reduced denominator. The bounded-rank conclusion requires a nonscalar second input and uniform root bounds. The degree estimate starts at rank two. The example incurs a growing leading coefficient on clearing. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1003 v3](#statement) | Uniform gap for the complete lift at bounded positive rank, degree cost for every higher rank and an explicit rational family with the first four coefficients integral. |
| argument | [Full lift](#lift) | Integrality and the reciprocal pairs. |
| argument | [One exceptional root](#interlace) | Integer moments and the upper resolvent estimate. |
| argument | [Weak limits](#orbits) | Atomic and arcsine components of the limiting measure. |
| argument | [Exact support](#support) | An integer test fixing the support at bounded degree. |
| argument | [Nonzero mean](#moments) | Divisibility at the first higher derivative. |
| argument | [Rank at least two](#bounds) | Uncentered and centered degree bounds. |
| argument | [Explicit family](#average) | Conditional average over coordinates. |
| argument | [Exterior root](#ratio) | Monotonicity and distance from the endpoint. |
| argument | [Denominator](#fifth) | Exact first obstruction and leading coefficient. |
| argument | [Prime condition](#prime) | Derivative obstruction after reduction. |
| argument | [Scope](#limits) | Unresolved growing rank at this step. |
| dependency | [C1003 v1](Yin_C_G1003_v1.md#variance) | Centered kernel comparison. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Finite symmetric additive formula. |
| dependency | [C345 v952](Yin_C_G0345_v952.md#statement) | Reciprocal lift. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total measure. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Real-root preservation. |
| dependency | [C1003 v1](Yin_C_G1003_v1.md#gap) | Lift and denominator convention. |
| dependency | [Bil97](../audits/literature/Bil97/Yin_U001.md#strict-small-points-and-orbit-measures) | Limiting angular distribution. |
| dependency | [C1003 v1](Yin_C_G1003_v1.md#coefficients) | Laurent expansion for a centered kernel. |
| support | [Bil97](../audits/literature/Bil97/Yin_U001.md#bil97-u001) | Scope of the equidistribution statement. |
| review | [R2965](../audits/reviews/Yin_R_G2965_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-finite-rank-cost)
