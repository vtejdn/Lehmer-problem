---
author: Yin
---

# The contribution of a single group of powers to height sums in a number field

<a id="origin"></a>
## Which elements matter at a fixed exponential weight?

I developed this comparison for Sheng Yin on 1 January 2027 UTC under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common question](../tasks/Yin_T_G0002_v1.md#contract).
The question in [S88](../strategies/Yin_S_G0088.md#mechanism) concerns the weight obtained by charging the excess separately at every embedding.
I asked whether the many elements that are multiplicatively independent of the minimizing unit could supply a contribution comparable to that of its powers.
A search on small points of one field, height sums and uniform counting led to [Loher and Masser](../audits/literature/LM04/readme.md#edition).
I give a version of their determinant count with absolute constants left unspecified.
The other input is [Amoroso and David in dimension two](../audits/literature/AD99/Yin_U001.md#ad99-u001).
This argument is independent of the proposed Fourier estimates for the order.

<a id="statement"></a>
## The height sum on the whole multiplicative group

Let \(K\) be any number field of degree \(d\), including \(d=1\).
Let \(W_K\) be the group of roots of unity in \(K\) and \(w_K=|W_K|\).
Use the absolute logarithmic Weil height \(h\) and write
\[
  \ell_K(x)=d h(x),\qquad
  \lambda=\min_{x\in K^\times\setminus W_K}\ell_K(x).
\]
Choose any minimizer \(u\).
Use natural logarithms and the [height convention of BGH21, §2](../audits/literature/BGH21/Yin_U001.md#normalization), so that
\[
 \ell_K(x)=[K:\mathbb Q(x)]m(P_x),\qquad
 m(P_x)=\log a+\sum_{P_x(\beta)=0}\log^+|\beta|
\]
for the primitive integer minimal polynomial \(P_x\) with positive leading coefficient \(a\).
The positive part of the logarithm is denoted by \(\log^+\).
All conjugates count with multiplicity.
The formula agrees with the [integral normalization](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).

There is an absolute \(c>0\) such that, with
\[
                 V_d=\frac{c\sqrt d}{(\log(3d))^{106}},
        \qquad L=\max\{\lambda,V_d^2/\lambda\},
\]
one has
\[
      x\in K^\times,\quad \ell_K(x)<L
             \quad\Longrightarrow\quad x\in W_K u^{\mathbb Z}.       \tag{1}
\]
For every fixed \(s>2\),
\[
 \begin{aligned}
 \mathcal Z_K(s)&=\frac1{w_K}\sum_{x\in K^\times}e^{-s\ell_K(x)},\\
 0&\le \mathcal Z_K(s)-
                 \frac{1+e^{-s\lambda}}{1-e^{-s\lambda}}
       \ll_s\frac{d\log(2d)}{w_K}e^{-(s-2)L}.                         \tag{2}
 \end{aligned}
\]
In particular the error tends to zero uniformly in fields of degree \(d\) as \(d\to\infty\), since \(L\ge V_d\).
Taking the fields of all degrees, a uniform upper bound for \(\mathcal Z_K(s)\) for any one fixed \(s>2\) is equivalent to an absolute positive gap in Lehmer's problem.

<a id="orders"></a>
## The sum of one-sided excesses in an order

Let \(P\) be a [strict record](Yin_C_G0933_v35.md#records) of degree \(d\) and positive measure \(\mu=m(P)<\log\theta_0\), where \(\theta_0>1\) satisfies \(\theta_0^3-\theta_0-1=0\).
Thus \(P\) attains the smallest positive measure among all integer polynomials of degree at most \(d\), strictly improving on smaller degrees.
Use the monic choice.
The cited reduction gives an irreducible reciprocal unit polynomial by [Smyth's theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions).
Take a root \(\alpha\) and now set \(K=\mathbb Q(\alpha)\).
Use any order \(R\) in \(K\) containing \(\alpha\), including \(\mathbb Z[\alpha]\).
Put \(w_R=|W_K\cap R|\) and take all embeddings into \(\mathbb C\), including both members of each complex pair, in
\[
 D(x)=\sum_\sigma (|\sigma x|^2-1)_+,\qquad
 Z_s(R)=\frac1{w_R}\sum_{0\ne x\in R}e^{-sD(x)} .
\]
Here \(t_+=\max(t,0)\).
Then \(\lambda=\mu\), and we can use \(u=\alpha\) in (1).
Write \(c_\sigma=\log^+|\sigma\alpha|/\mu\) and
\[
 F(t)=\sum_{\sigma}\big(e^{2t c_\sigma}-1\big),\qquad
 I_s(F)=2\int_0^\infty e^{-sF(t)}\,dt .
\]
For every fixed \(s>1\),
\[
 0\le Z_s(R)-\left(1+2\sum_{j\ge1}e^{-sF(j\mu)}\right)
          \ll_s\frac{d\log(2d)}{w_R} e^{-2(s-1)L}.                  \tag{3}
\]
With the same uniformity,
\[
 \begin{aligned}
 \left|\mu Z_s(R)-I_s(F)\right|
    &\le \mu+O_s\left(\frac{\mu d\log(2d)}{w_R}e^{-2(s-1)L}\right),\\
 0<2\int_0^\infty e^{-s(e^{2t}-1)}\,dt
    &\le I_s(F)\le 1/s .
 \end{aligned}                                                      \tag{4}
\]
A uniform upper bound on this family of order sums for any one fixed \(s>1\) is again equivalent to the full gap.
One can restrict the orders to \(\mathbb Z[\alpha]\).

<a id="count"></a>
## An explicit partition for the determinant estimate

We need the bound
\[
            \#\{x\in K^\times:\ell_K(x)\le T\}
                        \ll d\log(2d)e^{2T}\qquad(T\ge0).           \tag{5}
\]
This is also the specialization of [Loher and Masser, Theorem 1](../audits/literature/LM04/Yin_U001.md#lm04-u001) to the trivial multiplier.
Here is the argument with a coarse partition for our use.
It uses [their Vandermonde method](../audits/literature/LM04/Yin_U001.md#vandermonde) with the factors of the projective height included in each distance.
We use the absolute values extending the standard ones on \(\mathbb Q\) throughout, avoiding the [normalization ambiguity on p. 277](../audits/literature/LM04/Yin_U001.md#rational).

Write \(d_v=[K_v:\mathbb Q_{v_0}]\) for the local degree over the underlying rational place.
The height formula gives \(\ell_K(x)=\sum_v d_v\log\max(1,|x|_v)\).
The equality \(\ell_K(x^{-1})=\ell_K(x)\) also follows by reversing the primitive minimal polynomial, using its nonzero constant term and the product of the moduli of all roots.
Subtracting the two local expressions gives the product formula.
In particular, for \(x\ne y\) in \(K^\times\), put
\[
       \delta_v(x,y)=\frac{|x-y|_v}
                  {\max(1,|x|_v)\max(1,|y|_v)} .
\]
Then \(\prod_v\delta_v(x,y)^{d_v}=\exp(-\ell_K(x)-\ell_K(y))\).
Every finite factor is at most one by the ultrametric inequality.

Take \(N=\lceil 4d\log(2d)\rceil+1\).
At each infinite place, for \(N\) distinct elements \(x_1,\ldots,x_N\), the product of the \(\delta_v\) over unordered pairs is at most \(N^{N/2}\).
Indeed it is the modulus of the Vandermonde determinant with row \(i\) divided by \(\max(1,|x_i|_v)^{N-1}\).
Each row then has Euclidean norm at most \(\sqrt N\), giving the bound by orthogonal projection.

Fix one infinite place of local degree \(f\in\{1,2\}\).
If the elements have \(\ell_K(x_i)\le T\) and all their pairwise distances there are at most \(\eta\) in the displayed normalization, multiplication gives
\[
      e^{-TN(N-1)}\le \eta^{fN(N-1)/2}\,N^{(d-f)N/2},
 \qquad
      \eta^f\ge e^{-2T} N^{-(d-f)/(N-1)} .
\]
Since \(N\le (2d)^4\) and \(N-1\ge4d\log(2d)\), the last factor is at least \(e^{-1}\).
Choose \(\eta=\exp(-(2T+2)/f)\).
At this place separate the points with modulus at most one from the others and invert the second set.
Inversion of both points preserves \(\delta_v\).
In each set the resulting points lie in the closed unit ball in \(\mathbb R^f\).
Partition its enclosing cube into \(O(\eta^{-f})\) cells of Euclidean diameter at most \(\eta\), for example using coordinate steps at most \(\eta/\sqrt f\).
The normalized distance is bounded by the Euclidean distance.
Each cell contains fewer than \(N\) points of the given set by the last lower bound.
This proves (5).

<a id="direction"></a>
## Separation from an independent element

By the local formula and inversion, \(\ell_K(x^a)=|a|\ell_K(x)\) for every integer \(a\).
It follows from (5) that \(\ell_K(x)=0\) holds exactly on the finite subgroup \(W_K\), since all positive powers then belong to a finite set and conversely every torsion element has height zero.
The choice of \(u\) is possible by (5), using \(2\) as an initial upper comparison.
Multiplication by torsion leaves the height unchanged, as follows by raising to the order of the torsion element.

If \(u,x\) are multiplicatively independent, apply [Amoroso and David, Theorem 1.6](../audits/literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions), in the published edition, pp. 145–148, at rank two.
The simultaneous degree \(D_0=[\mathbb Q(u,x):\mathbb Q]\) is at most \(d\).
With the constant \(c_{\rm prod}(2)>0\) of that result and \(\kappa(2)=3(3!)^2-2=106\) we get
\[
  \lambda\ell_K(x)=d^2 h(u)h(x)
  \ \ge\ \frac{c_{\rm prod}(2)d^2}{D_0(\log(3D_0))^{212}}
  \ \ge\ \frac{c_{\rm prod}(2)d}{(\log(3d))^{212}} .
\]
Choose \(c=\sqrt{c_{\rm prod}(2)}\).
Independence also implies \(\ell_K(x)\ge\lambda\).
Together these bounds give \(\ell_K(x)\ge L\).
The external result is used at the [recorded statement and applicability scope](../audits/literature/AD99/Yin_U001.md#ad99-u001), with fixed rank throughout.

If \(u,x\) are dependent there are coprime integers \(a,b\) with \(a>0\) and a root of unity \(\zeta\in K\) such that \(x^a=\zeta u^b\).
Indeed the exponent of \(x\) in any nontrivial relation is nonzero, and cancellation of the greatest common divisor leaves at most a root of unity.
Take integers \(r,t\) with \(br+at=1\).
Then \((x^ru^t)^a=\zeta^r u\), so the element \(x^ru^t\) has positive length \(\lambda/a\).
By minimality \(a=1\), proving (1).

<a id="tails"></a>
## Removing the rest of the field

For \(p>2\), sum (5) on \(L+j\le\ell_K(x)<L+j+1\) for \(j=0,1,\ldots\).
This gives
\[
       \sum_{\ell_K(x)\ge L}e^{-p\ell_K(x)}
        \ll \frac{d\log(2d)e^{-(p-2)L}}{1-e^{-(p-2)}}.              \tag{6}
\]
The bound and (5) give convergence.
For distinct integers \(j\) the cosets \(W_K u^j\) are disjoint, since \(u\) is nontorsion.
All elements of a coset have length \(|j|\lambda\).
Summing their full geometric series with the normalization \(1/w_K\), then using (1) and (6) on the complement, proves (2).
It is immaterial that the series includes powers whose own lengths exceed \(L\).

For a strict record as in the statement, every nontorsion \(x\in K^\times\) has \(m(P_x)\ge\mu\) by its degree at most \(d\).
The length formula gives \(\ell_K(x)\ge\mu\), and \(\ell_K(\alpha)=\mu\).
The coefficients of the monic \(P\) and its unit constant term give \(\alpha^{-1}\in\mathbb Z[\alpha]\).
In particular
\[
                 R\cap W_K\alpha^{\mathbb Z}
                          =(W_K\cap R)\alpha^{\mathbb Z}.
\]
Indeed if \(\zeta\alpha^j\in R\) then multiplication by \(\alpha^{-j}\) puts \(\zeta\) itself in \(R\).
This is why the normalization in (3) works even if \(w_R<w_K\).

For \(0\ne x\in R\) all finite height contributions vanish, since a root of a monic integer polynomial has modulus at most one at every finite place.
Thus
\[
               D(x)\ge 2\sum_\sigma\log^+|\sigma x|=2\ell_K(x),
\]
using \(e^{2a}-1\ge2a\) for \(a\ge0\).
For \(j>0\) one has \(D(\alpha^j)=F(j\mu)\) and \(D(\alpha^{-j})=D(\alpha^j)\) by the reciprocal pairing.
Torsion factors do not affect these values.
Summing the cosets in the order and applying (6) at \(p=2s\) on their complement proves (3).

<a id="integral"></a>
## The dependence on the expanding conjugates

The \(c_\sigma\) are nonnegative and sum to one.
Consequently \(2t\le F(t)\le e^{2t}-1\) for \(t\ge0\).
The upper bound follows by combining terms using \((e^a-1)(e^b-1)\ge0\) for \(a,b\ge0\).
The integral inequalities in (4) follow.
The function \(g(t)=e^{-sF(t)}\) decreases from one and is integrable.
The lower sum \(\mu\sum_{j\ge1}g(j\mu)\) and the upper sum obtained by adding \(\mu\) bracket \(\int_0^\infty g(t)\,dt\).
The midpoint differs from the integral by at most \(\mu/2\).
Multiplying by two and using (3) gives (4).

If just one embedding is expanding, then \(F(t)=e^{2t}-1\).
At the other extreme, along sequences with \(\max_\sigma c_\sigma\to0\), for each \(t\ge0\)
\[
     0\le F(t)-2t\le 2t^2e^{2t}\sum_\sigma c_\sigma^2
                         \le 2t^2e^{2t}\max_\sigma c_\sigma .
\]
The first upper bound is Taylor's inequality on \([0,2t]\).
This gives uniform convergence of the integrands on compact intervals to \(e^{-2st}\), and the same exponential majorizes the tails.
Thus \(I_s(F)\to1/s\) in that regime.
These comparisons impose no existence claim about either kind of shrinking sequence.

<a id="gap"></a>
## Equivalence and the remaining issue

If the positive logarithmic measures of integer polynomials have a uniform lower bound, then \(\lambda\) has the same lower bound in every number field.
This follows from the length formula and its strict positivity off torsion.
By \(L\ge V_d\), the error bound in (2) is bounded as \(d\) varies for fixed \(s>2\).
The geometric term is bounded too.
Likewise the sum in (3) is bounded for fixed \(s>1\), since \(F(j\mu)\ge2j\mu\) and \(\mu\) has a positive lower bound.

Conversely, failure of the [full gap](../tasks/Yin_T_G0002_v1.md#contract) gives strict records with \(\mu\to0^+\) and \(d\to\infty\) by [C933 v35](Yin_C_G0933_v35.md#records).
That argument minimizes over all nonzero integer polynomials, retaining content and the leading coefficient.
For these fields the geometric term in (2) diverges.
By (3) and the lower integral estimate, \(Z_s(R)\ge I_s(F)/\mu-1\) also diverges for fixed \(s>1\).
This proves both equivalences.

Thus the desired uniform upper bound for these sums already fails on a single group of powers if the measures shrink.
The independent elements together have vanishing total weight in growing degree.
Controlling their contribution alone cannot force a uniform lower bound on \(\lambda\).

## Assessment history

### Decision height-sum-and-one-group-of-powers

| Field | Value |
| --- | --- |
| date | 2027-01-01T07:17 |
| status | proved |
| reason | I accept (1) through (6), the two integral comparisons and both gap equivalences after R3206 and R3207. The partition uses the local degrees and normalized distances at all places. The rank two estimate uses the simultaneous field degree before replacing it by the ambient one. The record is minimal even against elements of smaller degree and with denominators. In the order its inverse removes every power before counting roots of unity. Only the contribution of the independent elements is uniformly negligible. The main geometric series can still diverge along hypothetical shrinking records. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1023 v2](#statement) | A uniform approximation to the height sum on any number field and to the one-sided weight on every order containing a small record, separating the contribution of one group of powers. |
| argument | [Orders containing the unit](#orders) | Record sums and the integral approximation with both complex embeddings. |
| argument | [Counting by height](#count) | Projective partition at one place and the determinant estimate at all other places. |
| argument | [Independent heights](#direction) | Rank two inequality with the actual simultaneous degree and exact classification of dependent elements. |
| argument | [Residual sums](#tails) | Geometric series on powers and summation over the complement in the field and the order. |
| argument | [Radius profile](#integral) | Riemann sum error and the dependence on expanding places. |
| argument | [Comparison with the common problem](#gap) | Equivalences and scope at fixed weight parameters. |
| dependency | [BGH21](../audits/literature/BGH21/Yin_U001.md#normalization) | Absolute logarithmic Weil height with local degrees and the primitive minimal polynomial. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total measure and the leading coefficient. |
| dependency | [C933 v35](Yin_C_G0933_v35.md#records) | Minima at strict decreases for arbitrary integral polynomials. |
| dependency | [Smy71](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Reciprocity below the strict threshold. |
| dependency | [AD99](../audits/literature/AD99/Yin_U001.md#ad99-u001) | Published edition and checked applicability of Theorem 1.6. |
| dependency | [AD99](../audits/literature/AD99/Yin_U001.md#ad99-height-obstruction-conventions) | Product height lower bound for two multiplicatively independent numbers. |
| support | [LM04 edition](../audits/literature/LM04/readme.md#edition) | The source of the counting method. |
| support | [LM04](../audits/literature/LM04/Yin_U001.md#lm04-u001) | Published counting theorem at the trivial multiplier for comparison. |
| support | [LM04](../audits/literature/LM04/Yin_U001.md#vandermonde) | Attribution of the determinant method. |
| support | [LM04](../audits/literature/LM04/Yin_U001.md#rational) | Scope of the normalization sentence avoided in the direct argument. |
| review | [R3206](../audits/reviews/Yin_R_G3206_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3207](../audits/reviews/Yin_R_G3207_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-height-sum-and-one-group-of-powers)
