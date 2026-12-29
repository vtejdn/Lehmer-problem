---
author: Yin
---

# The cost of the joins between long alternating paths

<a id="origin"></a>
## Can the nonreal traces give small measure?

On 29 December 2026 UTC I investigated [the joined integer paths in S65](../strategies/Yin_S_G0065.md#inertia) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
A research delegate's [endpoint calculation](Yin_C_G0989_v2.md#endpoints) excludes real traces outside \([-2,2]\) on these paths.
I let the two ends of each long block separate in its resolvent.
Each join then contributes its own polynomial to the limiting determinant.
The quotient comparing the two determinants is one at zero.
This controls the loss in the mean logarithm even if a small proportion of the blocks remain short.

<a id="statement"></a>
## A lower bound proportional to the number of joins

Take the [paths of C989 v2](Yin_C_G0989_v2.md#statement).
In detail use \(r\ge2\) blocks of lengths \(m_i\ge2\), with total length \(d\).
Within each block of length \(m\) choose a sign \(\sigma\) and set \(h_j=\sigma(-1)^{j-1}\), \(1\le j\le m\).
Use \(h_j\) on the diagonal at the two ends and \(2h_j\) on the interior diagonal, with entries one immediately above and minus one immediately below the diagonal.
At each join the entry above the diagonal is one and that below it is \(b=\pm1\), chosen separately each time.
All other entries vanish.
Write \(J\) for the resulting matrix and
\[
 P(z)=z^d\det((z+z^{-1})I-J)
        =\det((1+z^2)I-zJ).
\]
Use natural logarithms, probability arclength \(\nu\) and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) \(m(P)\).

At each join let \(h,k\) be the diagonal entries of the two ends facing each other.
Associate to it the polynomial
\[
           D_{h,k,b}(z)=(1+z^2)^2-bz^2(1+hz)(1+kz).                  \tag{1}
\]
Every such \(D\) has \(m(D)\ge\log 2\).
For every \(\epsilon>0\) there are constants \(C_\epsilon>0\) and \(0<q_\epsilon<1\), independent of the number of blocks and all the signs, such that
\[
 \boxed{\quad
       m(P)\ge \sum_{\rm joins} m(D_{h,k,b})-\epsilon(r-1)
                              -C_\epsilon\sum_{i=1}^r q_\epsilon^{m_i}.
       \quad}                                                        \tag{2}
\]
In particular, on any sequence on which for each fixed \(M\) the proportion of blocks of length at most \(M\) tends to zero,
\[
                     \liminf \frac{m(P)}{r-1}\ge\log 2 .             \tag{3}
\]
Thus a sequence of positive measures tending to zero within this family needs a positive proportion of blocks of bounded length, with a bound and proportion common to the sequence after deleting a finite prefix.
In fact these two constants can be absolute.

There is also a count without unspecified constants when all lengths are large.
If every \(m_i\ge256\), let \(r_*\) count the joins with \(b=1,\ h=-k\).
Then \(P\) has exactly
\[
                   2(r-1)+2r_*                                     \tag{4}
\]
zeros with \(|z|<9/10\), with multiplicities, and none on that circle.
Each of these zeros contributes more than \(\log(10/9)\) to the centered Jensen sum at radius one.
By the [spectral exclusion in v2](Yin_C_G0989_v2.md#maximum) they all come from nonreal traces.

<a id="determinant"></a>
## Passing to the two endpoints of every block

Set \(t=z+z^{-1}\) and write \(J_0\) for the matrix before inserting the joins.
Let \(U\) have the \(2r\) endpoint coordinate vectors as columns in their natural order.
Thus \(J=J_0+U B U^{\mathsf T}\), where \(B\) consists of the matrices
\(\left(\begin{smallmatrix}0&1\\ b&0\end{smallmatrix}\right)\) at the joins and zeros at the two unpaired ends.
For \(0<|z|<1\), let
\[
 G(z)=U^{\mathsf T}(tI-J_0)^{-1}U,\qquad
                  T(z)=I-G(z)B.
\]
By the [block formula of v2](Yin_C_G0989_v2.md#endpoints), each diagonal block \(A\) of \(J_0\) has \(\det(tI-A)=t u_{m-1}(t)\), where
\[
             u_j(t)=z^{-j}\frac{1-z^{2j+2}}{1-z^2}
                   \quad(j\ge0)
\]
by the three-term recurrence.
Thus \(P_0(z)=\det((1+z^2)I-zJ_0)\) has no zeros in the open unit disk and has constant term one.
The corresponding block of \(G\) is
\[
 G_A(z)=\frac{z}{1+z^2}
   \begin{pmatrix}
          1+h_1 r_m & p_m\\
          (-1)^{m-1}p_m & 1+h_m r_m
   \end{pmatrix},                                                   \tag{5}
\]
with
\[
  p_m=\frac{z^{m-1}(1-z^2)}{1-z^{2m}},\qquad
  r_m=\frac{z(1-z^{2m-2})}{1-z^{2m}}=z-z^m p_m .
\]
This gives a holomorphic extension across zero.
Factoring \(tI-J_0\) gives
\[
                       P(z)=P_0(z)\det T(z).                         \tag{6}
\]
Indeed \(\det(I-XY)=\det(I-YX)\) for compatible rectangular matrices, by eliminating either off-diagonal block of the matrix with identity diagonal blocks and off-diagonal blocks \(X,Y\).
Take \(X=(tI-J_0)^{-1}UB\) and \(Y=U^{\mathsf T}\), and extend (6) by continuity.

For \(G_\infty\) replace \(r_m,p_m\) by \(z,0\) respectively in (5).
Now \(G_\infty\) is diagonal with entries
\[
                    g_h(z)=\frac{z(1+hz)}{1+z^2}
\]
at the ends with diagonal entry \(h\) in \(J\).
Hence \(T_\infty=I-G_\infty B\) has two unpaired identity entries and the disjoint two by two blocks
\[
       \begin{pmatrix}1&-g_h\\-b g_k&1\end{pmatrix},
               \qquad \det T_\infty=
                    \prod_{\rm joins}\frac{D_{h,k,b}(z)}{(1+z^2)^2}.
                                                                    \tag{7}
\]
For \(b h k=-1\) the leading coefficient of \(D\) is two.
For \(b h k=1\) and \(h=k\) we get \(D=1+z^2-2hz^3\), and for \(b h k=1\) and \(h=-k\) we get \(D=1+3z^2\).
This proves \(m(D)\ge\log 2\) by the root formula.

<a id="loss"></a>
## Bounding the loss from the finite lengths

Let \(\mathcal R\) be the finite set of roots of all the possible \(D\)'s in the open unit disk.
On that disk minus \(\mathcal R\) use the holomorphic function
\[
           F(z)=\frac{\det T(z)}{\det T_\infty(z)}
                      =\det\big(I+(T-T_\infty)T_\infty^{-1}\big).
\]
We have \(F(0)=1\).
On any fixed compact subset \(K\) of this open region, for some \(0<q<1\) with \(|z|\le q\) throughout \(K\),
\[
                  \log|F(z)|\le C_K\sum_{i=1}^r q^{m_i}.            \tag{8}
\]
Indeed the maximum absolute row sum of \(T_\infty^{-1}\) is bounded independently of \(r\) on \(K\) by (7).
For a row coming from a block of length \(m\), (5) bounds the absolute row sum of \(G-G_\infty\) by \(C_K q^m\).
Right multiplication by \(B\) cannot increase that sum.
Bound the determinant in absolute value by the product of the absolute row sums, by including all selections of columns in the permutation expansion.
Taking logarithms and using \(\log(1+x)\le x\) for \(x\ge0\) gives (8) since each block supplies two rows.

Take a fixed closed annulus \(\mathcal A=\{r_0\le |z|\le r_1\}\) with \(0<r_0<r_1<1\), disjoint from \(\mathcal R\).
We claim that for suitable \(C>0,\ 0<q<1\) depending only on the annulus and the finite list in (1),
\[
             \int_{\mathcal A}\log|F(z)|\,dA(z)
                              \ge -C\sum_i q^{m_i},                 \tag{9}
\]
where \(dA\) is ordinary area.

To prove this claim, join zero to the annulus by a fixed polygonal arc inside the open region.
Choose \(\rho>0\) so that the closed \(5\rho\)-neighborhood \(K\) of the union of the arc and the annulus is still in that region.
Apply (8) there, and write \(B_0=C_K\sum_i q^{m_i}\) and \(V=B_0-\log|F|\ge0\) on \(K\).
The area mean of \(V\) on any closed disk in \(K\) is at most its center value when that value is finite.
This follows by integrating the circle inequality of [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) over the radii.
The zeros are isolated and their logarithms locally integrable.

Cover the annulus by finitely many disks of radius \(\rho\) centered in the annulus.
Reach each center from zero by a finite chain of points in the union, with steps of length at most \(\rho\), using the connected arc and annulus.
At zero, \(V(0)=B_0\).
If the mean of \(V\) on the disk of radius \(\rho\) at some point of the chain is at most \(H\), choose a point in that disk with \(V\le H\).
The disk of radius \(3\rho\) there is contained in \(K\) and covers the disk of radius \(\rho\) about the next point of the chain.
Thus the mean on the latter is at most \(9H\) by nonnegativity and the area inequality.
The chains and the cover are fixed, so the integral of \(V\) over the annulus is at most a constant times \(B_0\).
This gives (9).

<a id="measure"></a>
## Comparing the mean logarithms

For any possible \(D\) and \(0<s<1\), the root formula gives
\[
             \int \log|D(sz)|\,d\nu(z)
                      \ge m(D)+4\log s
\]
since \(\deg D\le4\) and each factor can lose at most \(-\log s\).
Choose the annulus above so close to one that \(4\log r_0>-\epsilon\), possible since \(\mathcal R\) is finite.
For \(s\in[r_0,r_1]\), both \(P_0(sz)\) and \(1+s^2 z^2\) have logarithmic mean zero, as they have no zeros on the closed unit disk in the variable \(z\) and have constant term one.
The mean of \(\log|P(sz)|\) is at most \(m(P)\) by the root formula.
By (6) and (7) we get
\[
     m(P)\ge \sum_{\rm joins}m(D_{h,k,b})-\epsilon(r-1)
                              +\int \log|F(sz)|\,d\nu(z).
\]
Average over the annulus with normalized area and use (9) to prove (2).
For each fixed \(\epsilon\), the mean of \(q_\epsilon^{m_i}\) tends to zero under the hypothesis of (3), by splitting at a large fixed length.
Since \(r/(r-1)\le2\), letting \(\epsilon\downarrow0\) gives (3).
For the absolute constants in the bounded length conclusion, fix \(\epsilon=(\log 2)/4\).
For \(m(P)<(\log 2)/4\), (2) forces \(r^{-1}\sum_i q_\epsilon^{m_i}\ge(\log 2)/(4 C_\epsilon)\).
Take the length cutoff so large that all later powers are less than half this lower bound, and use \(q_\epsilon^{m_i}\le1\) for the other terms.

<a id="circle"></a>
## The count on a fixed inner circle

Put \(R=9/10\).
We check that on \(|z|=R\) every polynomial (1) satisfies \(|D|>10^{-5}\).
The following list also gives the numbers of zeros inside the circle.

* For \(b=1,\ h=k\), factor \(D=(1-hz)(1+hz+2z^2)\).
  The quadratic roots have modulus \(1/\sqrt2<0.71\), so there are two inside.
  The lower bound is \(2(1-R)(R-0.71)^2\).
* For \(b=1,\ h=-k\), all four roots of \(1+z^2+2z^4\) have modulus \(2^{-1/4}<0.85\), by solving the quadratic in \(z^2\).
  The lower bound \(2(R-0.85)^4\) exceeds \(10^{-5}\).
* For \(b=-1,\ h=-k\), the two roots of \(1+3z^2\) lie inside and \(|D|\ge3R^2-1\).
* For \(b=-1,\ h=k\), replace \(z\) by \(hz\) to take \(h=1\).
  The factors are \(1+z^2\pm\mathrm i z(1+z)\).
  The quadratic formula, with discriminants \(-5\mp4\mathrm i\), gives the two squared moduli
  \[
                 \frac{1+\sqrt{41}\pm2\sqrt{(\sqrt{41}+5)/2}}8 .
  \]
  Using \(6.4<\sqrt{41}<6.41\), the smaller modulus is below \(0.6\) and the larger above \(1.2\).
  Thus there are two roots inside and the lower bound is \(2(0.3)^4\).

Write \(\|\cdot\|_\infty\) for the maximum absolute row sum.
On this circle, \(|g_h|\le 9\), and (7) gives
\[
            \|T_\infty^{-1}\|_\infty
                \le 10(1+R^2)^2\,10^5<4\cdot10^6 .
\]
If \(m\ge256\) then \(R^{m-1}<10^{-11}\) by direct powering and \(|p_m|<2\cdot10^{-11}\).
Hence (5) gives \(\|T-T_\infty\|_\infty<2\cdot10^{-10}\) when all lengths are at least 256.
Thus \(T_\infty+s(T-T_\infty)\) stays invertible on the circle for \(0\le s\le1\), by the norm bound on the perturbation after multiplication by \(T_\infty^{-1}\).
Its determinant is holomorphic throughout the disk and on a neighborhood of its closure.
For nearby parameter values the change of determinant on the circle is smaller than the minimum modulus at the given value, by continuity and compactness.
Thus [Rouché's theorem on the disk](../audits/literature/Sha23/Yin_U001.md#rouche-disk) makes the count locally constant and hence constant on the interval.
Now (6), (7) and the four counts prove (4).
The estimates leave open mixtures with many short blocks and the effect of changing the endpoint entries at the joins.

## Assessment history

### Decision joins

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:35 |
| status | proved |
| reason | I accept the argument and R2774. The determinant quotient equals one at the origin, and the fixed chains of disks control its mean loss independently of the signs and the number of blocks. The separate perturbation estimate gives the stated count with multiplicities. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Real trace exclusion, separated endpoints and the normalized quotient. |
| statement | [Statement](#statement) | All finite chains with at least two blocks, lengths at least two, independent signs, (1)–(4) and all sequence and trace consequences. |
| argument | [Determinants](#determinant) | Block factors, endpoint signs, holomorphy, (5)–(7) and each leading coefficient. |
| argument | [Loss](#loss) | Uniform row estimates, exceptional set, Jensen disks, chain propagation and (8)–(9). |
| argument | [Measure](#measure) | Area normalization, radius losses, order of limits and absolute short-block constants. |
| argument | [Circle](#circle) | All four root counts, strict boundary and perturbation estimates for lengths at least 256, and constancy with multiplicity. |
| support | [Earlier question](Yin_C_G0989_v2.md#origin) | Comparison of the exceptional real trace question with the nonreal case. |
| dependency | [Path family](Yin_C_G0989_v2.md#statement) | Identical diagonal, signs and trace map with a narrower block count in v3. |
| dependency | [Block inverse](Yin_C_G0989_v2.md#endpoints) | Recurrence, both diagonal minors and corner signs for all admissible lengths. |
| dependency | [Spectral exclusion](Yin_C_G0989_v2.md#maximum) | Endpoint maximum and strict bound for the complex spectrum, including the boundary. |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, leading term, radial root formula and integrable boundary zeros. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered formula at nonzero function values including logarithmically integrable boundary zeros. |
| dependency | [Sha23](../audits/literature/Sha23/Yin_U001.md#rouche-disk) | Corollary 7.44 with strict boundary inequality and multiplicity convention of Theorem 7.43. |
| review | [R2774](../audits/reviews/Yin_R_G2774_v1.md#finding) | Independent review of the endpoint limit, the integrated loss, all finite and sequential bounds and the count on the inner circle. |

## Current assessment

[Selected decision](#decision-joins)
