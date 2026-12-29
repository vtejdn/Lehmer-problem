---
author: Yin
---

# Signed logarithmic derivatives on one clustered rational orbit

On 29 December 2026 UTC I investigated [the real norm tests on one orbit](../strategies/Yin_S_G0060.md#tests) in draft D215 as a research delegate for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The coordinating researcher suggested using [the rational construction](Yin_C_G0984_v5.md#statement) to realize the loss of half a logarithm of \(\log b\) in [the bound for signed derivatives](Yin_C_G0983_v2.md#bounds).
The [earlier example](Yin_C_G0983_v3.md#statement) averages over different lists, so a complete resultant can be small on one list and large on another.
Here all the real norm inequalities hold for a single polynomial.
Swapping positive and negative weights gives the estimate even when every pair supplies a pole.
Additional congruences let us prescribe how much a scalar can save while keeping the same real inequalities and the same denominator.

<a id="statement"></a>
## The cost before scaling

Fix a prime \(p\), \(0<s<1\) and \(B\ge1\).
Use any polynomial \(P\) furnished by [C984 v5](Yin_C_G0984_v5.md#statement) at a sufficiently large admissible degree
\[
             d=2b,\qquad b=nl+1,\qquad l=2^h\asymp\log n.
\]
It is monic, rational, irreducible and reciprocal, with denominator \(p^J\), \(J=\lceil d^9\rceil\).
There is one real pair \(e^{\pm\sigma}\) with \(0<\sigma<2\) and \(|\sigma-s|<1/d\).
The remaining \(nl\) inverse pairs lie on the circle.
Use natural logarithms, probability arclength and the uniform distribution on all embeddings \(\tau\) of the splitting field.
The [full signed action](Yin_C_G0984_v5.md#group) permits an independent uniform inversion in each pair followed by a uniform permutation.

Choose \(1\le k\le b\) roots \(a_i\) from distinct inverse pairs, in either orientation, and nonzero integer weights \(w_i\).
Write
\[
 \begin{split}
 A(z)&=\prod_{i=1}^k(z-a_i),\qquad
 F(z)=\sum_{i=1}^k w_i\frac z{z-a_i},\qquad U=AF,\\
 L&=\sum_i|w_i|,\qquad W=\sum_iw_i,\qquad D=\frac{\log(2b)}b,\qquad
 M=\max\left\{|W|,\frac{L}{\sqrt{1+kD}}\right\}.
 \end{split}
\]
As in [the partial product identity](Yin_C_G0983_v1.md#derivative), \(F=zH'/H\) for \(H=\prod_i(z-a_i)^{w_i}\), and \(U(a_i)=w_i a_i A'(a_i)\ne0\).
The residues of \(F(z)\,dz/z\) at the \(a_i\) are the weights \(w_i\).
Write \(m\) for logarithmic Mahler measure and use the [joint height](Yin_C_G0904_v282.md#statement) \(T\), taking its archimedean part \(T_\infty\) in the normalization with monic denominator \(A\).

For every fixed \(C\ge1\), uniformly under \(k\sum_i w_i^2\le C L^2\), we have
\[
 \mathbb E_\tau\int_{\mathbb T}
       \big|\log |F^\tau(z)|-\log M\big|\,dz_{\mathbb T}\ll_C1 .             \tag{1}
\]
Here \(dz_{\mathbb T}\) denotes probability arclength.
Consequently
\[
 \begin{split}
 \mathbb E_\tau m(U^\tau)&=\frac{k\sigma}d+\log M+O_C(1),\\
 T_\infty(F)&=\mathbb E_\tau\int_{\mathbb T}\log\max(|A^\tau|,|U^\tau|)\,dz_{\mathbb T}
                  =\frac{k\sigma}d+\log M+O_C(1),\\
 T(F)-T_\infty(F)&=\frac{kJ\log p}d .
 \end{split}                                                                \tag{2}
\]
Indeed [the circle mean formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001), removing zeros at zero first, gives \(\mathbb E_\tau m(A^\tau)=k\sigma/d\).
Adding either \(\log|F^\tau|\) or its positive part to \(\log|A^\tau|\) proves the first two formulas since \(M\ge1\) for large \(b\).
The last identity is [a finite Gauss norm calculation](#finite).

For balanced signs \(w_i=\pm1\), \(W=0\), this gives
\[
         T_\infty(F)=\log k-\tfrac12\log(1+kD)+O(1).
\]
In particular at \(k=2\lfloor b/6\rfloor\) it gives \(\log k-\tfrac12\log\log b+O(1)\).
The estimates are simultaneous over all the choices for each \(P\).
The constants in (1)–(2) depend only on \(C\), with the absolute choice of the cell parameter in [C984 v3](Yin_C_G0984_v3.md#statement).
The degree threshold for the construction can depend on \(p,s,B\).
Thus the same errors apply on any diagonal sequence with \(s\downarrow0\) and degrees chosen sufficiently large at each step.

<a id="upper"></a>
## Bounding the positive logarithms

We omit \(\tau\) on embedded values and write \(K_a(z)=z/(z-a)\).
For a convex combination \(H_0\) of circle kernels one has \(\int\log^+|H_0|\le\log 2\) by [the exterior half-plane estimate](Yin_C_G0983_v2.md#bounds).
The real pole, if present, has \(|K_a(e^{2\pi i u})|\ll1/\|u\|_{\mathbb R/\mathbb Z}\) uniformly in \(\sigma\), by squaring the distance to \(a>0\) and using \(a\ge e^{-2}\).
Splitting into the two sign classes on the circle and the possible real term now gives
\[
                \int\log^+(|F|/L)\ll1 .
\]
Indeed the modulus after division by \(L\) is at most the maximum of the moduli of the nonempty class averages, using weights proportional to \(|w_i|\) in each class and treating the real pole separately.
This proves the required positive part in (1) when \(k\le n\), since \(D\asymp1/n\).

Suppose \(k>n\).
Condition on inversions and denote the \(b\) resulting kernels by \(K_j\), with average \(\overline K\).
Assign the weights padded with zeros by a uniform permutation \(\pi\).
The same half-plane estimate gives \(\int\log^+|\overline K|\ll1\).
As in [the second moment calculation for the random lists](Yin_C_G0983_v3.md#cost), centering the permutation gives
\[
 \mathbb E_\pi|F-W\overline K|^2
       =\frac{\sum_i w_i^2-W^2/b}{b-1}\sum_{j=1}^b|K_j-\overline K|^2
       \le\frac{C L^2}{k(b-1)}\sum_{j=1}^b|K_j|^2 .
\]
In fact the diagonal covariance is \((\sum_i w_i^2-W^2/b)/b\) and the off-diagonal covariance is its negative divided by \(b-1\), because the total is fixed.

Let \(Y(u)\) be the minimum of one and \(n\) times the circular distance in turns to the nearest angle among all circle roots and zero.
Then
\[
       \sum_j|K_j(e^{2\pi i u})|^2\ll l n^2/Y(u)^2,\qquad
                 \int_0^1\log(1/Y(u))\,du\ll1.                          \tag{3}
\]
Indeed the [original cells](Yin_C_G0984_v3.md#statement) have lengths between \(1/(2n)\) and \(2/n\), with \(l\) points assigned to each.
The [perturbed points](Yin_C_G0984_v5.md#statement) are within \(1/n\) of their cells.
Together with the reflected sets this gives \(O(l)\) points per arc of length \(1/n\).
Bound the nearest terms by \(O(n^2/Y^2)\) each and sum inverse squares over the successive distance intervals of length \(1/n\).
The one real term satisfies the same nearest bound.
For \(0\le j\le h\) each assigned set has a cover by \(O(2^j)\) arcs of length \(O(3^{-j}/n)\), also after reflection.
For \(1\le j\le h\), enlarging the covers by \(3^{-j}/n\) at each end and including zero gives \(\Pr(Y\le3^{-j})\ll(2/3)^j\).
For \(j>h\) the point count gives \(O(l3^{-j})\).
Summing these bounds proves (3).

Now \(M^2\gg L^2n/k\), so \(\mathbb E_\pi|F-W\overline K|^2/M^2\ll_C Y^{-2}\).
Apply concavity of \(\log\) to \(1+|F-W\overline K|^2/M^2\) and use (3).
Since \(|W|\le M\), adding back \(W\overline K\) yields
\[
                   \mathbb E_{\tau,z}\log^+(|F|/M)\ll_C1 .             \tag{4}
\]

<a id="arcs"></a>
## Distance estimates on the rational orbit

Complete the chosen list to \(b\) representatives before taking embeddings.
Write \(t=\sigma/d\), \(R(a)=\max(1,|a|)\), \(\nu(a)=|\log|a||\), and \(\rho(a,a')=|a-a'|/(R(a)R(a'))\).
For distinct indices, (1) of [the simultaneous norm inequalities](Yin_C_G0984_v5.md#statement) with \(m=1\) and monomial \(a_i/a_j\) gives
\[
 \mathbb E_\tau\log|a_i-a_j|\ge0,\qquad
 \mathbb E_\tau\log^-\rho(a_i,a_j)\le\log 2+2t .                       \tag{5}
\]
Indeed \(\mathbb E_\tau\log|a_j|=0\) by inversion, \(\mathbb E_\tau\log R(a_j)=t\), and \(\rho\le2\).
Here \(\log^- u=\max(0,-\log u)\).
Thus the expected log discriminant of the complete list of \(b\) representatives is nonnegative, and \(\mathbb E_\tau\nu(a_i)=2t\).
These are the two inputs to [the reflected energy and arc count](Yin_C_G0983_v2.md#arcs).
The [local reflected inequality](Yin_C_G0345_v628.md#energy) only requires distinct roots.
Its average gives (4) of that arc count with \(D+t\asymp D\), without integrality of the discriminant.

In particular, for \(0<r\le r_*=1/16\), outside probability \(O(D/r)\) in \(\tau,z\) there are at least \(cbr\) near poles and \(cb\) far poles in the complete list, for an absolute \(c>0\).
Near means radial deviation \(\nu\le r\) and angular distance at most \(r\) radians from \(z\).
Far means the corresponding conditions at \(-z\) with radius \(r_*\).
Then \(|K_a-K_{a'}|\gg1/r\) for any near \(a\) and far \(a'\).

<a id="moderate"></a>
## Swapping the two signs near a random point

It remains, in view of (4), to prove \(\mathbb E_{\tau,z}\log|F|\ge\log M-O_C(1)\).
When \(W\ne0\) the leading coefficient of \(U\) gives this lower bound with \(\log|W|\) in place of \(\log M\), since \(\mathbb E_\tau m(A)=kt\le1\).
We can therefore suppose \(|W|<L/2\) and aim for
\[
       \mathbb E_{\tau,z}\log^-|f|\le u_0+O_C(1),\qquad
          f=F/L,\quad u_0=\tfrac12\log(1+kD).                         \tag{6}
\]
Each sign carries mass at least \(L/4\).
The positions of that sign with \(|w_i|\ge L/(8k)\) carry at least \(L/8\), so there are at least \(k/(64C)\) such positions by Cauchy–Schwarz.
Call these positions large.
We treat bounded \(k\) directly [below](#deep), so we may assume \(k\ge256C\).

Pair off \(\gg_C k\) disjoint large positions of opposite signs.
Randomly permute the complete embedded list, then independently swap the two poles in each designated pair with probability \(1/2\).
This preserves the law even for \(k=b\).
Given a radius \(r\) for which the counts above hold, let \(S\) count the designated pairs with first pole near and second pole far before the final swaps.
Conditionally on the original list and \(z\), the mean \(m_1\) of \(S\) satisfies \(m_1\gg_C kr\) and
\[
                   \operatorname{Var}(S)\ll m_1+m_1^2/b .
\]
Indeed the probability for two distinct pairs is at most the product of their probabilities times \(b(b-1)/((b-2)(b-3))\), by discarding disjointness in the numerator.
Thus \(S\gg_C kr\) except with probability \(O_C((kr)^{-1}+1/b)\).

For \(x=e^u\) the swaps express \(xf\) as a constant plus an independent sign sum.
For each counted pair the sign coefficient has modulus
\[
             \frac{x|w_i-w_j|}{2L}|K_a-K_{a'}|\gg\frac{x}{kr}.
\]
The [sign estimate in the moderate range](Yin_C_G0983_v2.md#moderate) bounds the probability of lying in any disk of radius one by a constant times \((1+\sum_j\min(1,|v_j|^2))^{-1/2}\) for sign coefficients \(v_j\).
It applies conditionally on the entire permutation before the swaps.

For \(u_0\le u\le\log k\) take
\[
            y=e^{u-u_0},\qquad r=r_*\min\{1,y(1+kD)/k\}.
\]
Then \(D/r\ll y^{-1}+D\), \(kr\gg y\), and \(x^2/(kr)\gg y\).
Hence on the good events the truncated sum of squares is \(\gg_C y\), giving
\[
                 \Pr(|f|<e^{-u})\ll_C y^{-1/2}+D+1/b .
\]
For \(\log k\le u\le u_2=256\log(k+1)\), take \(r=r_*\) to obtain the bound \(O_C(k^{-1/2}+D+1/b)\).
Integration, with the trivial estimate up to \(u_0\), proves (6) up to \(u_2\), since \(D\log k\ll1\).

<a id="deep"></a>
## Two swaps for the remaining logarithmic tail

For any sum \(g=\sum c_a K_a\) over \(m_0\) distinct poles with nonzero coefficients set \(V_g=g\prod_a\frac{z-a}{R(a)}\).
Use [the elementary polynomial estimates (11)–(12)](Yin_C_G0983_v2.md#deep).
For a measurable set \(E\) of probability arclength \(q>0\) and any pole \(a\) of \(g\) they give
\[
 \begin{split}
 \int_E\log^-|g|&\le q(-m(V_g))_++O(m_0 q\log(e/q)),\\
 m(V_g)&\ge\log|c_a|-m_0\log2-\nu(a)
                         +\sum_{a'\ne a}\log\rho(a,a').
 \end{split}                                                              \tag{7}
\]
The first bound uses \(|z-a|/R(a)\le2\).
Applied to \(f\) at a pole with \(|c_a|\ge1/k\), (7) and (5) prove (6) outright for \(k<256C\).

For larger \(k\) fix two large positive positions and two disjoint pools of large negative positions, each of size \(m\gg_C k\).
For \(I=(i,j)\) in the product of the pools, swap the first positive position with \(i\) and the second with \(j\), obtaining \(f_I\).
Each has the law of \(f\).
This replaces the two pools of unused labels in [the earlier tail estimate](Yin_C_G0983_v2.md#deep).
The same \(k\) poles occur throughout.

At each \(\tau,z\) choose a minimizing \(I_0\) for \(|f_I|\), breaking ties in a fixed order.
The contribution from \(I_0\) to the mean of \(\log^-|f_I|\) is \(O_C(1)\).
In fact at each embedding the minimizing regions have masses \(q_I\) summing to one, so \(\sum_I q_I\log(e/q_I)\le1+2\log m\) with zero terms omitted.
By (7) the desired bound follows after division by \(m^2\), since
\[
  \max_I(-m(V_{f_I}))_+
     \le \log k+k\log2+2+\sum_{a\ne a'}\log^-\rho(a,a')
\]
has expectation \(O(k^2)\) by (5).

For \(u\ge u_2\), any other \(I\) with \(|f_I|<e^{-u}\) satisfies \(|f_I-f_{I_0}|<2e^{-u}\).
For two distinct choices \(I,I'\), the difference \(g=f_I-f_{I'}\) has at most six poles, including the two fixed positions if their coefficients change.
Each pool position chosen by \(I\) and changed from \(I'\) has a coefficient of modulus at least \(1/(4k)\) in \(g\).
Put \(\delta=e^{-u/32}\).
If even one such pole is at normalized distance at least \(\delta\) from all other poles of \(g\), (7) gives \(m(V_g)\ge-u/2\), since \(\nu\le2\).
Then \(|g|<2e^{-u}\) implies \(|V_g|<128e^{-u}\) and holds on a set of arclength \(O(e^{-u/12})\).
Indeed factor \(V_g\) into at most six normalized linear factors and the constant of modulus \(e^{m(V_g)}\).
Some normalized factor must have modulus \(O(e^{-u/12})\), a condition on an arc of this order by the [linear factor estimate](Yin_C_G0983_v2.md#deep).
A constant \(V_g\) cannot meet the bound.
Taking the union over \(O(k^4)\) ordered pairs costs \(O(1)\) after integration from \(u_2\).

Let \(N_u\) count unordered pairs of distinct poles among the \(k\) at normalized distance at most \(4\delta\).
Each fixed pole has \(O(\sqrt{N_u})\) distinct neighbors within \(\delta\), since they and the pole are pairwise within \(4\delta\) by comparison with the chordal metric between \(\rho/2\) and \(\rho\).
For a given \(I_0\), in the remaining cases each changed pool position in \(I\) is near one of the two fixed positions or the two choices in \(I_0\), or the two changed positions of \(I\) are near one another.
In the last case there are \(O(N_u)\) choices.
In the first cases there are \(O(\sqrt{N_u})\) choices for each changed position, hence \(O(N_u)\) choices in total, including single changes and giving zero when \(N_u=0\).
This bound is uniform in \(I_0\).
By (5),
\[
                 \mathbb E_\tau\int_{u_2}^\infty N_u\,du\ll k^2 .
\]
Dividing by \(m^2\) finishes the tail and proves (6).
Together with the leading coefficient comparison and (4) this proves (1).

<a id="finite"></a>
## The finite cost and arbitrary algebraic scalars

Use \(|q|_v=q^{-1}\) over the rational prime \(q\), with weights \(d_v=[K_v:\mathbb Q_q]/[K:\mathbb Q]\) in a number field \(K\) containing the splitting field and any scalar in use.
Let \(\|\cdot\|_v\) be the coefficient maximum norm extended multiplicatively to quotients by [Gauss multiplicativity](Yin_C_G0975_v2.md#height).
At each finite place,
\[
       \|A\|_v=\prod_i\max(1,|a_i|_v),\qquad
       \|F\|_v\le\max_i\frac{|w_i|_v}{\max(1,|a_i|_v)}\le1 .
\]
Thus the unscaled finite maximum equals \(\|A\|_v\).
Each pole has [absolute logarithmic height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization)
\[
                     H_*=\frac{J\log p+\sigma}{d}.
\]
Its mean archimedean contribution is \(\sigma/d\), and all finite places away from \(p\) contribute zero by monicity over \(\mathbb Z[1/p]\).
This proves the last equality in (2).

For \(\lambda\in\overline{\mathbb Q}^{\times}\), retaining the same monic denominator and using (1) gives
\[
 \begin{split}
 T(\lambda F)-kH_*&=
       \mathbb E_{\tau,z}\log^+|\tau(\lambda)F^\tau(z)|
            +\sum_{v\ {\rm finite}}d_v\log^+(|\lambda|_v\|F\|_v)\\
    &=\mathbb E_\tau\log^+(|\tau(\lambda)|M)
            +\sum_{v\ {\rm finite}}d_v\log^+(|\lambda|_v\|F\|_v)+O_C(1).
 \end{split}                                                                \tag{8}
\]
The first equality is exact because the denominator alone contributes \(kH_*\).
For the second, the positive part is Lipschitz with constant one, and extending the field preserves the embedding average in (1).

Define \(c(F)=-\sum_{v\ {\rm finite}}d_v\log\|F\|_v\ge0\).
We claim that
\[
        \inf_{\lambda\in\overline{\mathbb Q}^{\times}}T(\lambda F)
             = kH_*+\max(0,\log M-c(F))+O_C(1).                        \tag{9}
\]
For the lower bound in (9), the two terms in the second line of (8) before the error together dominate both zero and the sum of the corresponding untruncated logarithms.
The product formula cancels the logarithms of \(\lambda\), leaving \(\log M-c(F)\).
For the reverse inequality let \(\mathfrak a\) be the quotient of the coefficient ideals of \(U\) and \(A\), in that order, in the splitting field.
Its exponent at \(v\) is the smallest coefficient order of \(U\) minus that of \(A\), hence nonnegative.
By [finiteness of the ideal class group](../audits/literature/Sut18/readme.md#discriminant), as in [the denominator construction](Yin_C_G0933_v221.md#effective), write \(\mathfrak a^m=(y)\) for some \(m\ge1\).
Then \(\lambda_0=y^{-1/m}\) has \(|\lambda_0|_v\|F\|_v=1\) at all finite places and mean archimedean logarithm \(-c(F)\).
The vector of entries \(-c(F)-\log|\tau(\lambda_0)|\) has mean zero and agrees on conjugate embeddings of the enlarged field.
By [approximation by roots of units](Yin_C_G0981_v5.md#attainment), using [the logarithmic unit lattice](../audits/literature/Con26/Yin_U002.md#con26-u002), multiply \(\lambda_0\) by an algebraic unit to bring every logarithmic modulus within one of \(-c(F)\).
This proves (9).
The [sum of heights of all numerator zeros](Yin_C_G0975_v2.md#height) also equals \(kH_*+\log M-c(F)+O_C(1)\), by (2) and the definition of \(c(F)\).
We next realize different values of \(c(F)\) by rational approximation.

<a id="prescription"></a>
## Prescribing the saving at one auxiliary prime

Fix an odd prime \(\ell\ne p\).
For every sufficiently large admissible \(d\) and every integer \(0\le a\le d^4\) there is a choice in the construction of [C984 v5](Yin_C_G0984_v5.md#statement) retaining **all** its conclusions and satisfying, simultaneously for every selection of \(3\le k\le b\) and all \(w_i=\pm1\),
\[
          \|F\|_v=
          \begin{cases}
           \ell^{-r},&v\mid\ell,\quad r=\min(a,\operatorname{ord}_\ell W),\\
           1,&v\nmid\ell,\quad v\ {\rm finite},
          \end{cases}
             \qquad \operatorname{ord}_\ell 0=+\infty .                   \tag{10}
\]
More generally (10) holds for integer weights of greatest common divisor one and absolute value at most \(b^5\) with at least two weights prime to \(p\).
This assertion about finite norms requires no second moment condition.
The threshold can now depend on \(\ell\), uniformly in \(a\).
If \(k\sum_i w_i^2\le C L^2\) as in (1), this gives \(c(F)=r\log\ell\) in (9), and the rational multiplier \(\ell^{-r}\) realizes the infimum to within \(O_C(1)\) by (8).

Use the monic real trace polynomial of [the approximation argument](Yin_C_G0984_v5.md#approximation), denoted here by \(Q_0(T)\).
We will round \(p^JQ_0\) to \(N\in\mathbb Z[T]\) with leading coefficient \(p^J\).
Write
\[
              Q=p^{-J}N,\qquad P(z)=z^b Q(z+z^{-1}).
\]
Prescribe \(N\bmod p\) to be irreducible of degree \(b-1\) with constant coefficient one, rescaling the irreducible by a field constant.
At the four primes in the approximation argument prescribe exactly its reductions of \(Q\).
These are below \(b^5\) and different from \(\ell\) for large \(b\).
For every other prime \(q\le b^5\) except \(p,\ell\), prescribe \(Q\bmod q\) monic irreducible of degree \(b\).
The [finite field count there](Yin_C_G0984_v5.md#approximation) works also in small characteristic.
For \(a=0\) make the same squarefree choice at \(\ell\).

For \(a>0\) we want the displacements of the roots from one, divided by \(\ell^a\), to be independent modulo \(\ell\) after taking one root per inverse pair.
In an algebraic closure of \(\mathbb F_\ell\) let \(V=\{y:y^{\ell^b}=-y\}\) and \(S(y)=y^\ell\).
This is a vector space of dimension \(b\) over \(\mathbb F_\ell\), since the equation has \(\ell^b\) simple roots and is additive.
There is a \(y\in V\) with \(y_j=S^j y\), \(0\le j<b\), a basis of \(V\).
One can also deduce this by taking differences of opposite conjugates in a normal basis of \(\mathbb F_{\ell^{2b}}\), as in the [normal basis theorem recalled by Milne, version 4.03, Chapter II, proof of Proposition 1.24, p. 67](../literature/pdf/Mil96--v4.03.pdf#page=76).
I checked that statement on 29 December 2026 UTC for attribution and give the needed argument directly.

The minimal polynomial of \(S\) on \(V\) is \(X^b+1\), since a nonzero polynomial in \(S\) of degree \(j<b\) acts by a nonzero polynomial in \(y\) of degree at most \(\ell^j\).
Factor \(X^b+1\) into powers of distinct monic irreducibles.
Bézout identities split \(V\) into the kernels of these powers evaluated at \(S\).
For each factor \(g^e\) its kernel contains a vector not killed by \(g^{e-1}(S)\), since otherwise the minimal polynomial could lose a factor \(g\).
The sum of these vectors has annihilator generated by the product of the powers, proving the basis assertion even if \(\ell\mid b\).

The polynomial \(R(T)=\prod_{j=0}^{b-1}(T-y_j^2)\) has coefficients in \(\mathbb F_\ell\), since \(S^b y=-y\).
Its roots are nonzero and distinct by independence.
With \(\widetilde R\) any monic integer lift, prescribe
\[
          Q(T)\equiv \ell^{2ab}\widetilde R((T-2)/\ell^{2a})
                            \pmod{\ell^{2ab+1}} .                        \tag{11}
\]
The target is monic integral.
As \(z+z^{-1}-2=(z-1)^2/z\), the polynomial \(\ell^{-ad}P(1+\ell^a Y)\) is monic integral at \(\ell\) and reduces to \(R(Y^2)\).
Indeed after multiplying by \(z^b\) each degree \(j\) term from \(\widetilde R\) gives the corresponding multiple of \(Y^{2j}z^{b-j}\) after division by \(\ell^{ad}\), with \(z=1+\ell^aY\).
The error vanishes modulo \(\ell\).
At every place above \(\ell\) the scaled displacements therefore reduce to the distinct roots \(\pm y_j\).
Inversion negates the reduction because \((z^{-1}-1)/\ell^a=-(z-1)/(z\ell^a)\) and \(z\equiv1\).

<a id="large-primes"></a>
## Avoiding two collisions at any larger prime

We can also arrange that for every prime \(q>b^5\) the trace polynomial modulo \(q\) has at most one double root and all other roots simple, over the algebraic closure.
We use two free coefficients for this purpose.
The related [large common prime estimate of Poonen, Lemma 5.1, recorded in C926 v54](Yin_C_G0926_v54.md#sources) concerns fixed relatively prime polynomials.
Here the degrees, coefficients and congruence classes vary, so we give the estimates explicitly.

Let \(D_0\) be the product of the prescribed prime power moduli.
Then \(\log D_0\ll_\ell b^5\log b\), using \(a\le d^4\).
The Chinese remainder theorem prescribes a class modulo \(D_0\) for each lower coefficient of \(N\).
Round to the nearest allowed integers except for the linear and constant coefficients \(u,v\), which we choose independently and uniformly from \(b^{30}\) consecutive allowed values near their targets.
Write
\[
        N(T)=G(T)+uT+v,\qquad
        D_1(u,v)=\operatorname{Res}_T(G'(T)+u,G(T)+uT+v),\qquad
        D_2(u)=\operatorname{Res}_v(D_1,\partial_v D_1).
\]
Here \(G\) is fixed before sampling.
All coefficient errors in \(N\) are \(O(b^{30}D_0)\), and the coefficients have logarithmic size \(O_p(d^9)\) for sufficiently large \(d\) since the original trace roots have modulus below four.
The Sylvester determinants give \(\deg D_1\le 2b-1\) and \(\deg D_2=O(b^2)\).
For any sampled \(u\),
\[
                        \log(1+|D_2(u)|)\ll_p d^{11}.                 \tag{12}
\]
Indeed each coefficient in \(v\) of the first determinant is a sum of at most \((2b-1)!\,2^{2b-1}\) products of \(O(b)\) entries of logarithmic size \(O_p(d^9)\).
The second determinant has size \(O(b)\) with entries of logarithmic size \(O_p(d^{10})\).

Over characteristic zero and every characteristic \(q>b^5\), \(D_1\) has degree \(b-1\) in \(v\) with nonzero constant leading coefficient \((bp^J)^b\), by the product over the roots of \(G'+u\).
Also \(D_2\) is a nonzero polynomial in \(u\) in each such characteristic.
Indeed take \(u\) indeterminate.
The roots \(t\) of \(G'+u\) are simple since \(G''\ne0\) and a common root would be algebraic over the constant field.
The critical values \(G(t)+ut\) are distinct, since their derivatives with respect to \(u\) equal the distinct \(t\).
Here one can extend differentiation successively over the separable splitting field by assigning to each adjoined root \(t\) of its minimal polynomial \(f\) the derivative \(-(\partial_u f)(t)/f'(t)\).
This respects the defining relation, so it induces a derivation on the extension.
Thus \(D_1\) has distinct roots in \(v\) over the algebraic closure of the function field, proving the assertion about \(D_2\).

If \(N\) has a triple root or two different multiple roots modulo \(q>b^5\), the common roots of \(N\) and \(G'+u\), counted with their multiplicities in \(G'+u\), number at least two.
Hence the product for \(D_1(u,\cdot)\) has a repeated root at \(v\), and both \(D_2(u)\) and \(D_1(u,v)\) vanish modulo \(q\).
For \(b^5<q\le b^{20}\) each residue of either sampled coefficient has probability at most \(1/q+b^{-30}\), since \(q\) is prime to \(D_0\).
The probability of this simultaneous vanishing is \(O(b^3/q^2)\), first counting \(u\) and then \(v\).
Summing over the interval costs \(O(b^{-2})\).

The probability of \(D_2(u)=0\) as an integer is \(O(b^2/b^{30})\).
For any other fixed \(u\), (12) leaves at most \(O_p(d^{11})\) primes dividing \(D_2(u)\).
At each such prime above \(b^{20}\) the conditional probability of the second vanishing is at most \((b-1)(b^{-20}+b^{-30})\).
The total tends to zero, proving the simultaneous choice.

Dividing the coefficient errors by \(p^J\) leaves \(O(b^{30}D_0p^{-J})=o(\exp(-2d^7))\).
Even multiplication by \(b5^b\) leaves the error below \(\exp(-d^7)(d^{-61})^{b-1}\).
Hence the [trace root perturbation and denominator argument](Yin_C_G0984_v5.md#approximation) still gives the same angular and radial errors \(\exp(-d^6)\) and the exact denominator \(p^J\).
The four reductions are unchanged.
Thus the [group argument](Yin_C_G0984_v5.md#group), [separation estimates](Yin_C_G0984_v5.md#separation), [large ranges](Yin_C_G0984_v5.md#norms) and [finite range transfer](Yin_C_G0984_v5.md#transfer) apply with the same hypotheses.
In particular the extra congruences preserve the inequalities for all monomials, powers and orders.

<a id="local"></a>
## Local verification and limits

At a finite place where some selected pole is a unit with nonzero reduction distinct from all other selected unit reductions, and its weight is a unit, \(\|F\|_v=1\).
Indeed reduce the rational function in the Gauss norm, scaling each denominator to norm one.
A pole of absolute value above one contributes zero after reduction and a pole of absolute value below one contributes a constant.
The indicated unit pole survives as a simple pole, proving nonvanishing of the reduction.

For \(q\ne p\) all roots are units.
At the prescribed squarefree primes the different selected traces have distinct reductions, so one weight prime to \(q\) suffices.
At \(q>b^5\) all weights are units and at most one pair of traces shares a reduction, leaving an isolated trace since \(k\ge3\).
A repeated root within a single inverse pair causes no problem, since only one pole was chosen from that pair.
At \(p\) the reduction of \(N\) has degree \(b-1\) and is squarefree.
There are exactly \(b-1\) integral trace roots with distinct reductions and one nonintegral trace.
To see this, factor \(N\) into linear factors over the splitting field, scaling each to Gauss norm one.
Their product differs from \(N\) by a unit scalar since \(\|N\|_v=1\).
Each nonintegral root gives a constant reduction, each integral root gives a linear factor, and their product has the stated degree.
Over an integral trace both corresponding reciprocal roots are units, so two weights prime to \(p\) guarantee the required isolated pole.

Finally let \(v\mid\ell\) and \(a>0\).
Since all poles are units,
\[
           F-WK_1=\sum_i w_i\frac{z(a_i-1)}{(z-a_i)(z-1)}
\]
has norm at most \(\ell^{-a}\).
Its coefficient of \(z^{-1}\) at infinity is \(\sum_i w_i(a_i-1)\) of absolute value exactly \(\ell^{-a}\) by (11), independence of the \(y_j\) and primitivity.
This bounds the Gauss norm below by the same value, since multiplication by the monic common denominator of norm one makes this coefficient the leading numerator coefficient.
Moreover \(\|F\|_v\ge |W|_v\) by the coefficient at infinity.
If \(|W|_v<\ell^{-a}\), the ultrametric inequality gives \(\|F\|_v=\ell^{-a}\), and otherwise the leading bound and triangle inequality give \(\|F\|_v=|W|_v\).
This proves (10).

For the balanced signs at \(k=2\lfloor b/6\rfloor\) we therefore have on the prescribed orbits
\[
       \inf_\lambda T(\lambda F)
          = kH_*+\max\{0,\log k-\tfrac12\log\log b-a\log\ell\}+O(1).
\]
At \(a=0\) the entire logarithmic term persists to bounded error under arbitrary nonzero algebraic scaling.
For \(a\ge\lceil\log b/\log\ell\rceil\) it can be removed to bounded error.
The term \(kJ\log p/d\) from the denominator persists in both cases.
In particular neither case gives small positive measures of primitive integer polynomials.
The examples exclude an archimedean lower bound \(\log k-O(1)\) deduced solely from the stated real norm tests, signed group and power stability.
A lower bound of this size for [strict integer records](Yin_C_G0933_v35.md#records) would have to use further information.

## Assessment history

### Decision cost

| Field | Value |
| --- | --- |
| date | 2026-12-29T17:43 |
| status | proved |
| reason | I accept the estimates and the construction. The prescription for all primitive weights in (10) retains the stated support range starting at three. The lower bound on the scalar cost is uniform, and the matching upper bound is for the infimum. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Unscaled cost](#statement) | All choices, weight condition, (1)–(2), balanced signs uniformity, scalar costs and the later existence assertions in (8)–(11). |
| argument | [Positive part](#upper) | Kernel classes, permutation covariance and both cover ranges in (3)–(4). |
| argument | [Distances](#arcs) | Norm test, energy and simultaneous near and far counts. |
| argument | [Moderate tail](#moderate) | Weight cutoff, disjoint swaps, sign estimate and both integration ranges. |
| argument | [Deep tail](#deep) | Bounded support, entropy, six poles, collision count and conclusion of (1). |
| argument | [Scalar infimum](#finite) | Local normalization, zeros, all algebraic scalars and (8)–(9). |
| argument | [Local prescription](#prescription) | Uniform parameters, primitive weights, cyclic vector and scaled reduction. |
| argument | [Large primes](#large-primes) | Resultants, sampling, uniform rounding errors and retention of version 5. |
| argument | [Exact norms](#local) | All prime ranges, equality cases, balanced example and limits. |
| dependency | [Rational orbit](Yin_C_G0984_v5.md#statement) | Degrees, denominator, covers, simultaneous tests and quantitative ranges. |
| dependency | [Approximation](Yin_C_G0984_v5.md#approximation) | Four specified reductions, finite field count, trace error tolerance and denominator. |
| dependency | [Signed group](Yin_C_G0984_v5.md#group) | Frobenius actions, independent inversions, irreducibility and power degrees. |
| dependency | [Separation](Yin_C_G0984_v5.md#separation) | Frequency perturbations and the two exponent ranges with unchanged height bound. |
| dependency | [Large ranges](Yin_C_G0984_v5.md#norms) | Embedding averages and distinct-label normalization. |
| dependency | [Finite ranges](Yin_C_G0984_v5.md#transfer) | Perturbation margins, order factorization and diagonal terms. |
| dependency | [Clustered list](Yin_C_G0984_v3.md#statement) | Absolute choice of cell parameter, lengths, covers and input margins. |
| dependency | [Uniform monomial means](Yin_C_G0984_v4.md#statement) | Applicability thresholds used through version 5. |
| support | [Partial products](Yin_C_G0983_v1.md#derivative) | Identity (5) and evaluation at nonzero distinct poles only. |
| dependency | [Signed estimate](Yin_C_G0983_v2.md#bounds) | Comparison of logarithmic losses and exterior half-plane calculation. |
| dependency | [Arc counts](Yin_C_G0983_v2.md#arcs) | Poisson averages and separation of near and far kernels. |
| dependency | [Disk probability](Yin_C_G0983_v2.md#moderate) | Conditional sign estimate for arbitrary complex coefficients. |
| dependency | [Polynomial estimates](Yin_C_G0983_v2.md#deep) | Normalized factors and (11)–(12), including the earlier two-pool comparison. |
| dependency | [Sign sums](Yin_C_G0531_v1.md#small-ball-quantile-fixed-scope) | Strict norm threshold for the grouped sums in the disk estimate. |
| support | [Random lists](Yin_C_G0983_v3.md#statement) | Comparison with tests averaged over lists. |
| support | [Variance comparison](Yin_C_G0983_v3.md#cost) | Centered permutation and distance-cover method. |
| dependency | [Reflected energy](Yin_C_G0345_v628.md#energy) | Local discriminant inequality before any integrality argument. |
| dependency | [Joint height](Yin_C_G0904_v282.md#statement) | Equation (1) for a coprime pair in one variable. |
| dependency | [Polynomial height](Yin_C_G0975_v2.md#height) | Gauss multiplicativity and (2) for the actual numerator degree. |
| support | [Principalization](Yin_C_G0933_v221.md#effective) | Clearing an ideal by adjoining a root of a generator of a power. |
| dependency | [Unit approximation](Yin_C_G0981_v5.md#attainment) | Conjugate-symmetric mean-zero vectors and arbitrary extensions. |
| support | [Large prime comparison](Yin_C_G0926_v54.md#sources) | Recorded Poonen Lemma 5.1 for fixed coprime polynomials only. |
| support | [Strict records](Yin_C_G0933_v35.md#records) | Integer minimality in (9) as a comparison only. |
| dependency | [Jensen](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula and integrable boundary zeros. |
| dependency | [Absolute height](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Primitive polynomial, finite contributions and embedding weights. |
| dependency | [Class group](../audits/literature/Sut18/readme.md#discriminant) | Corollary 14.18 on page 8 for the splitting field. |
| dependency | [Unit lattice](../audits/literature/Con26/Yin_U002.md#con26-u002) | Weighted logarithmic map for the full ring of integers. |
| support | [Normal basis](../literature/pdf/Mil96--v4.03.pdf#page=76) | Chapter II, proof of Proposition 1.24, printed page 67, for attribution only. |
| review | [R2715](../audits/reviews/Yin_R_G2715_v1.md#finding) | Independent check of the weighted logarithm, the two tails, finite contributions, congruences, large primes and source interfaces. |

## Current assessment

[Selected decision](#decision-cost)
