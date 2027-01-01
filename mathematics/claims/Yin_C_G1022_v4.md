---
author: Yin
---

# Unbounded degree ratios and large critical value measures for poles at roots of unity

<a id="origin"></a>
## Why the pole orders matter

On 1 January 2027 UTC I developed this construction for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
In [the critical value construction](../strategies/Yin_S_G0086.md#mechanism), the [rational function estimate in C1022 v3](Yin_C_G1022_v3.md#statement) depends on the ratio of the denominator degree to the pole order at infinity.
I constructed denominators satisfying the criterion for monic elimination in C1022 v3, (4), for every integer ratio at least two.
The main research agent proposed comparing the areas of the inverse images at the poles of orders \(n/2\) and \(n/3\) with the area left by the inverse at infinity.
I extend this comparison to all the coprime lists below by taking a geometric mean over the nontrivial \(a_i\)-th roots of unity for each \(i\).

<a id="statement"></a>
## A family with a uniform lower bound for every numerator

Let \(a_1,\ldots,a_t\ge2\) be pairwise coprime integers satisfying
\[
             n=\prod_{i=1}^t a_i,\qquad
             \sum_{i=1}^t\frac1{a_i}=1+\frac1n.                       \tag{1}
\]
Put
\[
 Q_d(X)=\frac{X^d-1}{X-1},\qquad
 B=(X-1)\prod_{i=1}^t Q_{a_i}^{\,n/a_i},\qquad
 S=\operatorname{rad}(B),\qquad G=B/S,
\]
where the radical is monic with each distinct root of \(B\) taken once.
Then \(t\ge3\) and
\[
 \boxed{\quad k=\frac{\deg B}{n}=t-1,\qquad
 U=\frac{B'}{nG}\in\mathbb Z[X],\qquad
 |\operatorname{Res}(U,B)|=1.\quad}                                   \tag{2}
\]
We use the [root product convention for JT26, arXiv v1, §2](../audits/literature/JT26/Yin_U001.md#polynomial-conventions), so for monic \(B\) the absolute resultant with \(B\) is the absolute product of the other polynomial over the roots of \(B\) with multiplicity.

For every monic \(A\in\mathbb Z[X]\) of degree \(\deg B+n\) with \(|\operatorname{Res}(A,B)|=1\), put \(f=A/B\) and use the [full elimination of C1022 v3](Yin_C_G1022_v3.md#elimination).
Thus
\[
 W=\frac{A'B-AB'}G,\qquad h=\deg A+\deg S-1,\qquad
 P(z)=z^hD(z+z^{-1}),\qquad \mu=m(P),
\]
where \(D(Y)\) is the primitive part with positive leading coefficient of \(\operatorname{Res}_X(A-YB,W)\).
We use the [natural logarithm and Haar probability measure of Den09, arXiv v1, §1, pp. 1–2](../audits/literature/Den09/Yin_U001.md#mahler-measure).
The [one-variable formula](../audits/literature/Den09/Yin_U001.md#root-formula-scope) derived from [Hay59, Part I, §1.2, pp. 3–4, (1.2)](../audits/literature/Hay59/Yin_U001.md#hay59-u001) gives
\[
             \mu=\log|\operatorname{lc}P|
                    +\sum_{P(z)=0}\log\max(1,|z|)
\]
with all multiplicities.
Both choices \(A=X^nB\pm1\) give monic \(P\).
For every \(A\) as above we have
\[
                    \boxed{\quad \mu>\frac{n}{2t(t+2)}\ge1.\quad}    \tag{3}
\]

For each \(k\ge2\) take \(t=k+1\) and define
\[
 N_0=1,\qquad a_i=N_{i-1}+1,\qquad N_i=N_{i-1}a_i
 \quad(1\le i\le k),\qquad a_{k+1}=N_k-1.                            \tag{4}
\]
These orders satisfy (1) with \(n=N_k(N_k-1)\).
Both the number of distinct poles and the number of nonzero coefficients of \(B\) tend to infinity.
Whenever (1) includes the orders \(2,3\), in particular for (4), every such numerator satisfies
\[
               \boxed{\quad \mu\ge
                   \frac{n\log(5/3)-3\log3}{8}.\quad}                \tag{5}
\]

<a id="orders"></a>
## Coprime orders and the shared root

In (4) every successive \(a_i\) is congruent to one modulo each earlier order through \(i=k\), and the last order is congruent to minus one modulo all the others.
Since \(N_k\ge6\), all the orders are at least two.
The identity \(1/a_i=1/N_{i-1}-1/N_i\) for \(i\le k\) gives
\[
        \sum_{i=1}^{k+1}\frac1{a_i}
              =1-\frac1{N_k}+\frac1{N_k-1}=1+\frac1n .
\]
The first two lists in (4) are \((2,3,5)\) and \((2,3,7,41)\), with \(n=30\) and \(1722\), respectively.

For pairwise coprime orders the reciprocal identity in (1) already determines the positive integer \(n\).
Indeed if \(N=\prod_i a_i\), then \(N/n=\sum_i N/a_i-N\) is an integer coprime to every \(a_i\), since modulo \(a_i\) only the term \(N/a_i\) survives.
As \(N/n\) divides \(N\), this gives \(N/n=1\).

The sum of at most two reciprocals of integers at least two is at most one, so \(t\ge3\).
The three smallest orders have product at least \(30\), since they are distinct and \(2,3,4\) fail pairwise coprimality.
Thus \(n\ge30\cdot2^{t-3}\).
Each \(Q_{a_i}\) has simple roots, and coprimality makes their root sets pairwise disjoint.
The remaining root of \(B\) at \(1\) is simple, giving
\[
 S=(X-1)\prod_i Q_{a_i},\qquad
 \deg S=1+\sum_i(a_i-1),\qquad
 \deg B=1+\sum_i(n-n/a_i)=n(t-1).
\]
For (4) the pole at \(-1\) has order \(n/2\).
A polynomial with \(v\) nonzero terms of distinct degrees \(d_j\) cannot vanish to order \(v\) at \(-1\).
Indeed applying \((X\,d/dX)^i\) for \(0\le i<v\) there would give a homogeneous system with entries \(d_j^i\) on the coefficients multiplied by \((-1)^{d_j}\).
Its rows are independent since a polynomial of degree less than \(v\) vanishing at all \(d_j\) is zero.
Thus \(B\) has at least \(n/2+1\) nonzero coefficients.

Logarithmic differentiation and (1) yield
\[
 \begin{aligned}
 \frac{B'}{nB}
   &=\sum_i\frac{X^{a_i-1}}{X^{a_i}-1}
      +\left(\frac1n-\sum_i\frac1{a_i}\right)\frac1{X-1}
     =\sum_i\frac{X^{a_i-1}}{X^{a_i}-1}-\frac1{X-1},\\
 U&=\sum_i X^{a_i-1}\prod_{j\ne i}Q_{a_j}-\prod_j Q_{a_j}.
 \end{aligned}                                                       \tag{6}
\]
In particular \(U\) is integral and \(U(1)=\sum_i n/a_i-n=1\).
For \(Q_{a_i}(r)=0\) we have
\[
            U(r)=r^{a_i-1}\prod_{j\ne i} Q_{a_j}(r).
\]
For \(j\ne i\), choose a positive integer \(b\) with \(a_j b\equiv1\pmod{a_i}\).
The identity \(Q_{a_j}(r)Q_b(r^{a_j})=(r^{a_j b}-1)/(r-1)=1\) exhibits each factor as a unit.
Raising to the power \(a_j\) also permutes the nontrivial \(a_i\)-th roots of unity.
Consequently
\[
        \prod_{Q_{a_i}(r)=0} Q_{a_j}(r)
            =\prod_{Q_{a_i}(r)=0}\frac{r^{a_j}-1}{r-1}=1.           \tag{7}
\]
Taking absolute products over each set and then raising to its multiplicity \(n/a_i\) proves (2).

For \(A=X^nB\pm1\) we have \(A(r)=\pm1\) at every finite pole \(r\), and \(A'/n=X^{n-1}B+X^nGU\) is integral.
The calculation for [monic elimination in C1022 v3](Yin_C_G1022_v3.md#denominator) gives
\[
                    W/n=X^{n-1}BS\mp U .
\]
This polynomial is monic integral and has absolute resultant one with \(B\) by (2).
Thus \(W\) has content \(n\) and the leading coefficient formula gives \(\operatorname{lc}P=1\) for either sign.

<a id="area"></a>
## Areas of the inverse images at the poles

For any numerator in the statement write \(m_r\) for the multiplicity of a distinct root \(r\) of \(B\) and \(B_r(X)=B(X)/(X-r)^{m_r}\).
We claim that
\[
        \sum_r \left|\frac{A(r)}{B_r(r)}\right|^{2/m_r}
                   e^{-2\mu(1/m_r+1/n)}\le1.                         \tag{8}
\]
The proof applies to every monic integral pair with positive denominator degree, degree difference \(n>0\) and \(|\operatorname{Res}(A,B)|=1\).

Fix \(s>\mu\).
By [C1022 v3, (5)–(6)](Yin_C_G1022_v3.md#branches), for each pole \(p\) of order \(e_p\) there is an injective holomorphic map \(x_p\) on \(|w|>\exp(\mu/e_p)\) satisfying
\[
       f(x_p(w))=w^{e_p}+w^{-e_p},\qquad e_\infty=n,\quad e_r=m_r.
\]
The images for distinct poles are disjoint.
Indeed the common fiber in (6) there separates all the branches even when their orders differ.
The bound on the critical values used there follows from the full root sum for \(P\) and \(\operatorname{lc}P\ge1\).
Thus the maps apply without a monicity assumption on \(P\).

Put \(R_p=\exp(s/e_p)\).
In the coordinate \(u=1/w\) at a finite pole the expansion from the same construction is
\[
         x_r(1/u)=r+\sum_{j\ge1}b_{r,j}u^j,\qquad
         b_{r,1}^{m_r}=A(r)/B_r(r).
\]
The extension is injective since its value at zero is the pole \(r\) and at every nonzero point of the disk the image has finite \(f\)-value.
Denote the image of \(|u|<R_r^{-1}\) by \(V_r\).
The added centers \(r\) are distinct poles and belong to none of the original images.
The Jacobian of the holomorphic map is the squared modulus of its derivative.
In polar coordinates the mixed terms vanish by angular orthogonality and the radial integral of \(j^2 v^{2j-1}\) from zero to \(R_r^{-1}\) is \(jR_r^{-2j}/2\).
Consequently
\[
     \frac{\operatorname{area}(V_r)}{\pi}
       =\sum_{j\ge1}j|b_{r,j}|^2R_r^{-2j}
       \ge\left|\frac{A(r)}{B_r(r)}\right|^{2/m_r}e^{-2s/m_r}.         \tag{9}
\]

All these disjoint sets lie in the complement \(K_s\) in the plane of \(x_\infty(\{|w|>R_\infty\})\).
Write
\[
                 x_\infty(w)=w+c_0+\sum_{j\ge1}c_j w^{-j}.
\]
The expansion gives a simple pole at infinity, so the extended map covers a neighborhood of infinity on the sphere and \(K_s\) is bounded.
The boundary of \(K_s\) is the simple regular curve \(X=x_\infty(R_\infty e^{i\theta})\).
Indeed the map is injective on the closed exterior including infinity and extends conformally across the circle.
Increasing \(\theta\) places \(K_s\) to the left since the exterior of the circle is on the right.
As in the [boundary integral in C1022 v1, (8)](Yin_C_G1022_v1.md#area) with the identity polynomial, we get
\[
       \frac{\operatorname{area}(K_s)}{\pi}
         =\frac1{2\pi i}\int_{\partial K_s}\overline X\,dX
         =R_\infty^2-\sum_{j\ge1}j|c_j|^2 R_\infty^{-2j}
         \le e^{2s/n}.                                               \tag{10}
\]
For \(X=x+iy\) the boundary term in (10) equals \(\pi^{-1}\int x\,dy\) by integration by parts.
Horizontal slices give the area divided by \(\pi\) since the right and left endpoints enter with opposite signs.
The analytic boundary splits into finitely many arcs monotone in \(y\) because its nonconstant height has only finitely many stationary points on the circle.
The second equality follows by matching equal frequencies, with weight \(-j\) for the coefficient of \(w^{-j}\).
These calculations use the area method of [Hay59, TIFR edition, Part III, §3.1, Lemma 1 and the application on pp. 74–77](../audits/literature/Hay59/readme.md#area).
All series and their derivatives converge uniformly on the circles used here since \(s>\mu\).
Summing (9), applying (10) and dividing by \(e^{2s/n}\) gives (8) with \(s\) in place of \(\mu\).
Letting \(s\) decrease to \(\mu\) in the finite sum proves (8).

<a id="three"></a>
## The poles at minus one and the two nontrivial cube roots

For each \(d=a_i\), the absolute product \(\prod_{Q_d(r)=0}|A(r)|\) is a positive integer by the [monic resultant determinant](Yin_C_G1022_v3.md#elimination).
Its power \(n/d\) occurs in \(|\operatorname{Res}(B,A)|=1\) together with the other such powers and \(|A(1)|\).
Hence every one of these products is one.

Suppose \(2,3\) occur in (1).
At \(-1\) the multiplicity is \(n/2\) and \(|A(-1)|=1\).
We have \(Q_2(X)=X+1\) and every other order \(d\) is odd, so \(Q_d(-1)=1\) and \(|B_{-1}(-1)|=2\).
At the two roots \(r\) of \(Q_3\) the multiplicity is \(n/3\), and \(|A(r)|=1\) since the two values are complex conjugates with product one.
Here \(|r-1|=|Q_3'(r)|=\sqrt3\).
For every other order \(d\), the number \(r^d\) is \(r\) or its conjugate, so \(|Q_d(r)|=1\).
Thus \(|B_r(r)|=(\sqrt3)^{1+n/3}\).
Keeping these three terms of (8) gives
\[
    1\ge 2^{-4/n}e^{-6\mu/n}
          +\frac23\,3^{-3/n}e^{-8\mu/n}
      \ge \frac53\,3^{-3/n}e^{-8\mu/n},
\]
where \(2^4\le3^3\) and \(\mu\ge0\).
This proves (5).
In particular the first sum would tend to \(5/3\) along any such sequence with \(n\to\infty\) and \(\mu=o(n)\).

<a id="products"></a>
## The combined area for an arbitrary list of coprime orders

Fix \(d=a_i\) and put \(M_d=n/d\), the common multiplicity at the roots of \(Q_d\).
At each such root,
\[
 B_r(r)=(r-1)Q_d'(r)^{M_d}
                \prod_{j\ne i}Q_{a_j}(r)^{n/a_j},\qquad
 Q_d'(r)=\frac{d r^{d-1}}{r-1}.
\]
The absolute product of \(r-1\) is \(Q_d(1)=d\), so that of \(Q_d'(r)\) is \(d^{d-2}\).
Using (7) for each other order gives
\[
               \prod_{Q_d(r)=0}|B_r(r)|^{1/M_d}
                           =d^{\,d-2+d/n}.                           \tag{11}
\]
The corresponding product for \(A\) is one by the [resultant calculation](#three).
The sum of the \(d-1\) terms of (8) from these roots is at least \(d-1\) times their geometric mean.
Indeed dividing by the geometric mean makes the logarithms sum to zero, and \(\log x\le x-1\) for \(x>0\).
Omitting the positive term at \(1\), we obtain
\[
 \begin{aligned}
 1&\ge\sum_{d\in\{a_1,\ldots,a_t\}}
          (d-1)d^{-2(d-2+d/n)/(d-1)}e^{-2(d+1)\mu/n}\\
  &=\sum_d\frac1d\exp\left(g_d-\frac{2(d+1)\mu}{n}\right),\\
 g_d&=\log(1-1/d)+\frac{2(1-d/n)}{d-1}\log d .
 \end{aligned}                                                       \tag{12}
\]
All sums over \(d\) below use this same list.

We claim that \(g_d\ge1/d\).
To see this, use \(\log x\ge2(x-1)/(x+1)\) for \(x\ge1\), since the difference vanishes at one and has derivative \((x-1)^2/(x(x+1)^2)\).
For \(d=2\) we get \(g_2=(1-4/n)\log2\ge(13/15)(2/3)>1/2\).
For \(d\ge3\), the product \(n/d\) of the other orders is at least six.
Using \(\log(1-1/d)=-\log(1+1/(d-1))\ge-1/(d-1)\) gives
\[
        g_d-\frac1d
        \ge -\frac1{d-1}+\frac{10}{3(d+1)}-\frac1d
        =\frac{(d-3)(4d-1)}{3d(d-1)(d+1)}\ge0 .
\]

Put \(q=\sum_d1/d=1+1/n\).
Applying \(e^x\ge1+x\) in (12) gives
\[
        \frac{2(t+q)\mu}{n}
           \ge q-1+\sum_d\frac1{d^2}
           \ge \frac1n+\frac{q^2}{t}>\frac1t .
\]
The second inequality follows by expanding \(\sum_d(1/d-q/t)^2\ge0\).
Since \(q<2\), this proves the strict inequality in (3).
Finally \(30\cdot2^{t-3}\ge2t(t+2)\) for \(t\ge3\), with equality at three and \((t+1)(t+3)<2t(t+2)\) at each subsequent step.
The lower bound for \(n\) proves the rest of (3).

<a id="scope"></a>
## Boundary of the construction

The restriction \(a_i\ge2\) matters.
If a positive order equals one in (1), the other reciprocals sum to \(1/n\), and each is at least \(1/n\).
Thus the list is \(1,n\) up to permutation, giving \(B=X^n-1\) and \(k=1\).
For \(A=B^2+1\) we have \(|\operatorname{Res}(A,B)|=1\), \(G=1\) and \(W/n=X^{n-1}(B^2-1)\).
At every root of \(B\) this monic polynomial has modulus one.
The [leading coefficient formula](Yin_C_G1022_v3.md#statement) gives monic elimination.
Since \(B(0)=-1\), every zero of \(W\) has \(B=\pm1\), hence \(f=\pm2\) and \(\mu=0\).

For (4), the arithmetic conditions for monic elimination permit arbitrarily large \(k\).
The area bounds exclude shrinking positive total measures for all the denominators in (1) and all the stated numerators.
They leave open other denominators, the measures of individual factors of the lift and the unrestricted Lehmer problem.

## Assessment history

### Decision unbounded-ratio-and-pole-areas

| Field | Value |
| --- | --- |
| date | 2027-01-01T05:53 |
| status | proved |
| reason | I accept the construction and the estimates for every allowed numerator after R3185 and R3191 at the stated scope. The coprime orders give explicit units in the derivative test. They allow every integer ratio at least two without controlling the critical values. Summing the disjoint areas at the pole preimages, first at three roots and then by full groups of roots, gives the uniform exclusion for these denominators. The order one boundary is recorded separately. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1022 v4](#statement) | A family with unrestricted degree ratio and unit elimination, and the area obstruction for all numerators on that family. |
| argument | [Coprime orders](#orders) | The reciprocal sum and the derivative resultant. |
| argument | [Inverse images](#area) | The area contribution of each finite pole and the outer bound. |
| argument | [Three poles](#three) | A quantitative lower bound from the second and third roots of unity. |
| argument | [Products over orders](#products) | The bound on each complete group of roots and its sum. |
| argument | [Boundary cases](#scope) | The role of the order restriction and the full output. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | The integral normalization. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#root-formula-scope) | The one-variable root formula. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | The centered formula and boundary term. |
| dependency | [JT26](../audits/literature/JT26/Yin_U001.md#polynomial-conventions) | The root product convention for the resultant. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#statement) | The complete lift and measure convention. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#elimination) | The leading coefficient with pole multiplicities. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#denominator) | Integral derivatives and the unit condition. |
| dependency | [C1022 v3](Yin_C_G1022_v3.md#branches) | All the disjoint inverse branches. |
| dependency | [C1022 v1](Yin_C_G1022_v1.md#area) | Area from a polynomial test. |
| support | [Hay59](../audits/literature/Hay59/readme.md#area) | Area calculation by orthogonality for a univalent branch. |
| review | [R3185](../audits/reviews/Yin_R_G3185_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |
| review | [R3191](../audits/reviews/Yin_R_G3191_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-unbounded-ratio-and-pole-areas)
