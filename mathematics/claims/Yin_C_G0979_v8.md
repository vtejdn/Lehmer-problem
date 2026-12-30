---
author: Yin
---

# Exterior roots forced into opposite pairs by an odd order of agreement

<a id="origin"></a>
## The test without an upper bound on the auxiliary exponents

On 30 December 2026 UTC I investigated [the question at the end of v7](Yin_C_G0979_v7.md#placements) for Sheng Yin under [the renewed authority](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) for [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
In [S68](../strategies/Yin_S_G0068.md#product-order) the two small generators can use arbitrarily remote binomials.
An odd part of their quotient is independent of the positions of those binomials.
I test it at one radius.

The argument uses the [meromorphic subtraction in C917 v34](Yin_C_G0917_v34.md#meromorphic) and the [boundary count in C917 v51](Yin_C_G0917_v51.md#matching).
I average the radius of a neighborhood of an arbitrary subset of poles, so that one inequality suffices for all the constraints for an injective matching.
Summing the logarithms of the individual residue bounds also brings in the discriminant of the original polynomial and its negative rotation.

<a id="statement"></a>
## A test at one radius

Use the [hypotheses and construction of v7](Yin_C_G0979_v7.md#statement).
Thus \(P\) is monic, irreducible and reciprocal in \(\mathbb Z[X]\) of degree \(d\), with \(P(0)=1\) and positive total logarithmic Mahler measure \(\mu\).
Every positive power of a root retains degree \(d\).
Write \(\Lambda=\{\beta:P(\beta)=0,\ |\beta|>1\}\), \(k=|\Lambda|\), \(u_\beta=\log|\beta|\), so that
\(\sum_{\Lambda}u_\beta=\mu\).
All logarithms are natural.
Suppose \(0<\mu\le1/10\) and \(N\ge\max(5,d)\) is odd.
With \(P=\prod_{j\ge1}(1-X^j)^{a_j}\) as a formal series and \(b_j=(1-X^j)/(1+X^j)\), put
\[
  U=\frac{P(-X)}{P(X)}
        \prod_{\substack{1\le j\le N\\j\ {\rm odd}}}
                           b_j^{a_j-\mathbf1_{j=N}},\qquad S_N=U^2,
  \qquad r=e^{-1/(2N)}.
\]
Define
\[
  K=\int_{\mathbb T}\left|\log|U(rz)|\right|\,d\nu(z),\qquad
  Q(X)=P(X)P(-X),\qquad \Delta=|\operatorname{disc}Q|,
\]
where \(\nu\) is probability arclength.
By [v7 (16)](Yin_C_G0979_v7.md#placements), **every** placement in [v7 (8)–(9)](Yin_C_G0979_v7.md#construction) gives a third polynomial \(C\) satisfying
\[
                        K\ll 1+m(C).                                  \tag{1}
\]
Indeed \(L=2\) there gives twice the integral above in the numerator.
All constants below are absolute.

**Discriminant bound.**
We have
\[
 2(N-1)\sum_{\beta\in\Lambda}
            \left(u_\beta-\frac{1}{2N}\right)_+
 \ \le\ 2k\log\big(4d+2N^2 K\big)
           +2d\log(2d)-\log\Delta+O(d).
                                                                       \tag{2}
\]
In particular, on shrinking sequences \(\mu\to0^+\), for a sufficiently large absolute \(A\),
\[
 N\ge A\,d\log(2d)/\mu
       \quad\Longrightarrow\quad
        \min\{\log(1+K),\log(1+m(C))\}\gg N\mu/k.                       \tag{3}
\]

**Opposite roots.**
Let \(0<h<1,\ 0<\epsilon\le1/16\), and set
\[
        x_\beta=(r\beta)^{-1},\qquad
        I_h=\{\beta\in\Lambda:1-|x_\beta|\ge h\}.
\]
There is an absolute \(A_0\) such that if
\[
        Nh\ \ge\ A_0\left(
            \log(2N)+\log(1+K)+\frac{\mu}{h}\log\frac{2}{\epsilon}
                          \right),                                    \tag{4}
\]
then there is an injection \(\pi:I_h\to\{\gamma\in\Lambda:|x_\gamma|<1\}\) with
\[
                    |x_\beta+x_{\pi(\beta)}|\le2\epsilon h
                          \quad(\beta\in I_h).                         \tag{5}
\]
Each image is different from its own source since \(|x_\beta|\ge e^{-\mu}\).
No bound on \(k\) or on the number of roots in an angular interval is needed.

<a id="consequences"></a>
## Shrinking sequences and the real exterior root

Suppose \(K\) stays bounded along a shrinking sequence with any choices of \(N\) as above.
For every sequence \(0<h\le1/4\) with \(dh^2/\mu\to\infty\), all the exterior roots with \(u_\beta\ge2h\) admit distinct partners in (5) with
\[
                 \epsilon=\exp(-cNh^2/\mu)                              \tag{6}
\]
for a sufficiently small absolute \(c>0\), eventually.
In particular, if \(k=o(\sqrt{d\mu})\), the deepest exterior root must have such a partner at \(h=\max_\beta u_\beta/2\).
A bounded \(m(C)\) implies the same restrictions by (1).

If \(k=1\), including the Salem case, the answer to [the question in v7](Yin_C_G0979_v7.md#placements) is affirmative.
More precisely on such shrinking sequences, uniformly in \(N\) and all the placements,
\[
                     \min\{K,m(C)\}\gg \frac{\exp(N\mu)}N .           \tag{7}
\]
The remaining case of that question includes roots very close to their negatives in pairs, and many shallow exterior roots.

<a id="subtraction"></a>
## Localizing a logarithmic derivative with signed residues

The [calculation in v7](Yin_C_G0979_v7.md#orders) gives \(U=1+2X^N+O(X^{N+1})\).
The factor \(P(X)\) in the denominator has roots \(\beta^{-1}\) strictly inside the circle for \(\beta\in\Lambda\), by reciprocity.
The numerator contributes their negatives.
The two sets are disjoint by preservation of degree under squaring, and all roots in either set are simple.
The other factors have zeros and poles only on the unit circle.
Thus in the open unit disk the zeros and poles of \(U(rz)\) are
\[
  \mathcal Z=\{\pm x_\beta:\beta\in\Lambda,\ |x_\beta|<1\},
          \qquad e_{-x_\beta}=1,\qquad e_{x_\beta}=-1
\]
with signed orders \(e_t\).
In particular
\[
 \sum_{t\in\mathcal Z}(1-|t|)
        \le\sum_{t\in\mathcal Z}\log(1/|t|)
        =2\sum_{\beta\in\Lambda}(u_\beta-1/(2N))_+
        \le2\mu .                                                       \tag{8}
\]

Put
\[
  D_t(z)=\frac{z-t}{1-\bar t z},\qquad B(z)=\prod_{t\in\mathcal Z}D_t(z),
  \qquad f(z)=\sum_{t\in\mathcal Z}e_t\,\frac{D'_t(z)}{D_t(z)} .
\]
This time the derivative is the ordinary derivative.
Let \(g=U(rz)\prod_{t\in\mathcal Z}D_t(z)^{-e_t}\).
It is rational with no zero or pole in the open unit disk.
On the unit circle \(\log|g|=\log|U(r\,\cdot)|\) almost everywhere.
The coefficient of \(z^j\) in \(\log(g/g(0))\) for \(j\ge1\) is \(2\widehat{\log|g|}(j)\), using \(\widehat v(j)=\int z^{-j}v(z)\,d\nu(z)\).
Indeed this is the [linear factor expansion in C917 v96](Yin_C_G0917_v96.md#boundary) for factors \(1-\lambda z\), \(|\lambda|\le1\), applied to numerator and denominator with the indicated signs.
The formula allows roots on the circle, including a possible coincidence of a radius with \(r\).

Since the logarithmic derivative of \(U(rz)\) has order at least \(N-1\), the Taylor polynomial
\[
               T(z)=\sum_{j=1}^{N-1}[z^{j-1}]f\, z^{j-1}
\]
has coefficient at \(j-1\) bounded in modulus by \(2jK\), by subtracting \(g'/g\).
In particular \(\|T\|_\infty\le N^2 K\) on the circle.
For \(|z|=1\),
\[
           zD'_t(z)/D_t(z)=(1-|t|^2)/|z-t|^2 ,
\]
by direct differentiation, as in [GMR18, p. 14](../audits/literature/GMR18/Yin_U001.md#original-blaschke-author-reading).
The right side has mean one by expanding the two geometric series.
Thus \(F=f-T\) has residues \(e_t\) and
\[
      \int |F|\,d\nu\le 2d+N^2K=:H,\qquad
      |B(z)F(z)|\le \frac{H|z|^{N-1}}{1-|z|}\qquad(|z|<1).            \tag{9}
\]
In fact \(BF/z^{N-1}\) is holomorphic on a neighborhood of the closed disk, with boundary integral of its modulus at most \(H\).
Its Taylor coefficients are bounded by \(H\) by integrating on the circle and we sum the geometric series.

<a id="discriminant"></a>
## Summing the cost of the other points at each residue

Write \(\rho(z,w)=|z-w|/|1-\bar w z|\) on the open unit disk.
At \(t\in\mathcal Z\), the left side in (9) is
\((1-|t|^2)^{-1}\prod_{v\in\mathcal Z\setminus\{t\}}\rho(t,v)\)
by cancellation of a simple pole of residue of modulus one.
Consequently
\[
  (N-1)\sum_{t\in\mathcal Z}\log(1/|t|)
       \le 2k\log(2H)+
              \sum_{t\ne v\in\mathcal Z}\log(1/\rho(t,v)) .          \tag{10}
\]
All sums over distinct indices here use ordered pairs.
The distances do not decrease on replacing the unscaled roots \(rt,rv\) by \(t,v\).
Indeed the identity
\[
    \rho(z,w)^2=\frac{|z-w|^2}{|z-w|^2+(1-|z|^2)(1-|w|^2)}
\]
shows this under simultaneous radial expansion in the disk.

For completeness let \(\alpha_i\), \(1\le i\le D=2d\), denote the roots of \(Q\).
They are distinct by the same degree preservation.
Put \(b_i=\alpha_i/\max(1,|\alpha_i|)^2\).
Then
\[
 \frac{|\alpha_i-\alpha_j|}
      {\max(1,|\alpha_i|)\max(1,|\alpha_j|)}
       \le |1-\bar b_i b_j|.
\]
For two entries inside the disk the ratio of the two sides is \(\rho(\alpha_i,\alpha_j)\).
For two outside, the left side is \(|b_i-b_j|\) and for one inside and one outside there is equality.
Boundary entries follow by continuity.

For \(0<a<1\) and \(|w|\le1\) we have
\(a|1-w|^2\le |1-aw|^2\) by subtraction.
Using the absolutely convergent logarithm series,
\[
 \sum_{i,j}\log |1-a\bar b_i b_j|
      =-\sum_{m\ge1}\frac{a^m}m
                    \left|\sum_i b_i^m\right|^2\le0 .
\]
Deleting the diagonal costs at most \(D\log(1/(1-a))\).
Taking \(a=1-1/D\) gives
\[
            \sum_{i\ne j}\log|1-\bar b_i b_j|\le D\log D+O(D).
\]
The cost of undoing the two normalizing factors in the root differences is \(2(D-1)m(Q)=4(D-1)\mu\).
In the product for the discriminant retain the extra factors \(\rho(rt,rv)\) for the subset \(r\mathcal Z\) and discard all other improvements in the pairwise comparison.
This gives
\[
       \sum_{t\ne v\in\mathcal Z}\log(1/\rho(t,v))
               \le D\log D+O(D)-\log\Delta .
\]
Now (8) and (10) prove (2).
Here \(\Delta\ge1\), since \(Q\) is monic, squarefree and integral and the squared Vandermonde is a symmetric integral polynomial in its roots.

<a id="matching"></a>
## One boundary around a subset of poles

Consider a nonempty subset of \(I_h\) and denote the corresponding set of poles \(x_\beta\) by \(E\).
For \(a\in[\epsilon h,2\epsilon h]\) take the open union
\[
                 \Omega_a=\bigcup_{x\in E}\{z:|z-x|<a\}.
\]
It lies inside the unit disk.
On its boundary, \(1-|z|\ge7h/8\) and
\[
                 |z-t|\ge |a-\operatorname{dist}(t,E)|
                        \qquad(t\in\mathcal Z),
\]
since distance to a set changes by at most the distance between the arguments.
Use \(b_t=1-|t|\).
For \(z\) on this boundary we have
\[
         -\log|D_t(z)|\le \log(1+2b_t/|z-t|)
\]
by writing \(1-\bar t z=1-|t|^2+\bar t(t-z)\).
When \(b_t<h/2\), the separation is at least \(3h/8\), giving a bound \(O(b_t/h)\).
For the other \(t\), a bound uniform in \(z\) is
\[
        \log\left(1+\frac{2b_t}{\epsilon h}\right)
              +\log^+\frac{\epsilon h}{|a-\operatorname{dist}(t,E)|}.
\]
The mean of the second term over \(a\) is at most two by integrating \(\log(1/x)\) on \(0<x<1\) on each side.
Since \(b_t/h\ge1/2\) in this case, the total mean bound for this point is \(O((b_t/h)\log(2/\epsilon))\).
Using \(\sum b_t\le2\mu\) from (8), we can choose \(a\) such that
\[
             \sup_{\partial\Omega_a}\log(1/|B|)
                         \ll (\mu/h)\log(2/\epsilon).                  \tag{11}
\]
Indeed at least half the interval satisfies twice the sum of the mean bounds.
We avoid the finitely many radii giving a point of \(\mathcal Z\) on the boundary, a tangency or a triple intersection of the boundary circles.
The latter radii can only be circumradii of noncollinear triples.

Orient the boundary with \(\Omega_a\) on the left, including all inner curves.
It has length at most \(2\pi a|E|\).
By the [signed count in C917 v34 (4)](Yin_C_G0917_v34.md#meromorphic) in this normalization,
\[
                 \sum_{t\in\mathcal Z\cap\Omega_a} e_t
                       =\frac1{2\pi i}\int_{\partial\Omega_a} F(z)\,dz .
\]
Indeed subtracting \(\sum_t e_t/(z-t)\) from \(F\) leaves a function holomorphic on the closed disk with a primitive there.
The integral of \(1/(z-t)\) divided by \(2\pi i\) is the winding number, one in the union and zero off its closure, including in its holes.
One can count along a ray from \(t\) avoiding tangencies and corners, where successive entries and exits cancel except for an initial interval inside the union.
By (9) and (11) this integer has absolute value at most
\[
       C_1 d H\exp\left(-Nh/2+C_2(\mu/h)\log(2/\epsilon)\right)
\]
for absolute constants \(C_1,C_2\), since \(N\ge5\).
Now \(d\le N\) and \(H\le 3N^2(1+K)\).
Thus (4) with sufficiently large \(A_0\) makes the bound strictly less than one.
The sum vanishes.
The union contains all the poles in \(E\) and hence at least \(|E|\) zeros.
Each such zero is within \(2\epsilon h\) of some member of \(E\).

This verifies the [finite marriage criterion](Yin_C_G0345_v512.md#distinct) for the stated distances.
To recall the argument, take a matching of largest size and suppose some source remains unmatched.
Reach its neighboring targets, then their matched sources, and continue these two steps until no new vertex appears.
An unmatched target reached in this way would give an alternating path increasing the size of the matching.
Otherwise the reached targets are matched to distinct reached sources other than the initial source.
These targets include all the neighbors of the reached sources, contradicting the subset bound.
The empty set of sources is automatic.
This proves (5).

<a id="bounds"></a>
## Applying the two estimates

By [C933 v186 (1)](Yin_C_G0933_v186.md#statement) our hypotheses imply \(\mu\gg(\log(2d))^{-3}\) on shrinking sequences.
In particular \(d\to\infty\), which also follows from finiteness at bounded degree and measure.
From (2),
\[
        (N-1)\mu
             \le k\log(1+K)+O(d\log(2d)+k\log(2N)).
\]
For \(N_0=A d\log(2d)/\mu\), \(\log(2N_0)\le2\log(2d)\) eventually for each fixed \(A\).
Since \(N/\log(2N)\) increases for \(N\ge5\) and \(k\le d\), the error for \(N\ge N_0\) is at most \(N\mu/2\) on taking \(A\) large enough.
This proves (3) by (1).

If \(d h^2/\mu\to\infty\), then \(dh/\log(2d)\to\infty\) by the same lower bound on \(\mu\).
Consequently \(Nh/\log(2N)\to\infty\) uniformly for \(N\ge d\).
Inserting (6) in (4), the term involving \(\mu/h\) is \(cNh+o(Nh)\) before multiplication by \(A_0\).
For bounded \(K\), (4) follows with sufficiently small \(c\).
If \(u_\beta\ge2h\), then \(u_\beta-1/(2N)\ge3h/2\) eventually and \(1-e^{-3h/2}\ge h\) on \(0<h\le1/4\), giving \(\beta\in I_h\).
Since \(\max u_\beta\ge\mu/k\), the asserted condition for the deepest root follows.

Finally suppose \(k=1\).
The sole exterior root \(\beta\) is real by conjugation and \(N\mu\to\infty\).
Put \(x=x_\beta\) and \(j=N-2\), which is odd.
The two terms in \(f\) have signs \(1\) at \(-x\) and \(-1\) at \(x\).
Expansion of \(D'_t/D_t=1/(z-t)+\bar t/(1-\bar t z)\) at zero gives
\[
          2j K\ \ge\ |[z^{j-1}]f|
            =2\left(|x|^{-j}-|x|^j\right)
            =4\sinh\left(j(\mu-1/(2N))\right).
\]
Here \(j(\mu-1/(2N))=N\mu+O(1)\).
Also \(N\mu/\log(2N)\to\infty\) by the lower bound on \(\mu\) and \(N\ge d\).
Together with (1) this proves (7).
It gives divergence of the infimum of the suprema in v7 for these sequences because \(e^{N\mu}/N\) increases on \(N\ge d\) eventually.

The comparison rules out bounded third measure in the stated cases even when the binomials are moved to arbitrarily large orders.
In general (2) permits \(N\) comparable to \(d\), and (4) does not exclude cancellation by actual nearby opposite roots.

## Assessment history

### Decision odd-contact-and-opposite-roots

| Field | Value |
| --- | --- |
| date | 2026-12-30T07:29 |
| status | proved |
| reason | I adopt (1) through (11) after R2826. I checked the residue normalization, both inequalities for the disk distances, the count for a whole subset and the independence of the placements. With one exterior root the estimate at one radius resolves the question in v7. In general the result bounds the permitted order and forces distinct partners under (4). Shallow roots and close pairs remain possible. I separately checked Hall's statement on the rendered journal pages for attribution after the review. The reviewed proof gives the finite matching argument directly. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C979 v8](#statement) | A discriminant estimate, a conditional matching of deep exterior roots and lower bounds on the third measure without restricting the placements. |
| argument | [Shrinking sequences](#consequences) | Deep roots and the case of one real exterior root. |
| argument | [Logarithmic derivative](#subtraction) | Removal of the interior divisor and the boundary norm. |
| argument | [Discriminant](#discriminant) | Residue inequalities and the total cost of the other points. |
| argument | [Subsets of poles](#matching) | Choice of a contour, signed count and distinct representatives. |
| argument | [Consequences](#bounds) | Uniform large orders, exponential accuracy and the Salem estimate. |
| dependency | [C979 v7](Yin_C_G0979_v7.md#statement) | Construction and normalization of the third entry. |
| dependency | [C979 v7](Yin_C_G0979_v7.md#orders) | Odd contact and independence of the placements. |
| dependency | [C979 v7](Yin_C_G0979_v7.md#placements) | Radial bound (16) and the question about arbitrary choices. |
| dependency | [C933 v186](Yin_C_G0933_v186.md#statement) | Inverse logarithmic lower bound on the measure from (1). |
| support | [C917 v34](Yin_C_G0917_v34.md#meromorphic) | Subtraction and signed counting method with changed normalization. |
| support | [C917 v51](Yin_C_G0917_v51.md#matching) | Method of counting signs in a union bounded by circular arcs. |
| support | [C917 v96](Yin_C_G0917_v96.md#boundary) | Fourier expansion of each linear factor including a circle zero. |
| support | [GMR18](../audits/literature/GMR18/Yin_U001.md#original-blaschke-author-reading) | Attribution of the logarithmic derivative on the circle. |
| support | [C345 v512](Yin_C_G0345_v512.md#distinct) | Previous use of the finite matching criterion. |
| support | [Hal35](../audits/literature/Hal35/readme.md#representatives) | Theorem 1 on p. 27, for attribution of the criterion proved here. |
| support | [R2825](../audits/reviews/Yin_R_G2825_v1.md#finding) | Independent review of the construction and the radial comparison. |
| support | [R2309](../audits/reviews/Yin_R_G2309_v1.md#finding) | Independent review of the measure estimate. |
| review | [R2826](../audits/reviews/Yin_R_G2826_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-odd-contact-and-opposite-roots)
