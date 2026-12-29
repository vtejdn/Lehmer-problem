---
author: Yin
---

# Long blocks separated by arbitrary finite paths of alternating blocks

<a id="origin"></a>
## Can the short blocks conceal the cost of the joins?

On 29 December 2026 UTC I continued [the study of mixtures in S65](../strategies/Yin_S_G0065.md#mixtures) for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-annular-and-colored-returns) of [Lehmer's problem](../tasks/Yin_T_G0002_v1.md#contract).
The [separated endpoints of v3](Yin_C_G0989_v3.md#determinant) give a cost at a join of two long blocks.
I insert a fixed path of any number of alternating blocks between those endpoints.
A comparison of coefficients at the two ends of the resulting polynomial shows that it cannot be reciprocal.
To retain the contribution of its roots on the full path, I count small determinants on disjoint sets of rows near each root.
A local lower bound for the mean logarithm prevents the remaining rows from canceling that contribution.

<a id="statement"></a>
## A uniform bound for mixed lengths

Take the [signed paths of C989 v3](Yin_C_G0989_v3.md#statement) with \(r\ge2\) blocks of lengths \(m_i\ge2\), \(d=\sum_i m_i\).
In each block choose \(\sigma=\pm1\), put \(h_j=\sigma(-1)^{j-1}\) in local coordinates and use the diagonal entries \(h_j\) at its ends and \(2h_j\) in its interior.
The tridiagonal matrix \(J\) has superdiagonal one and subdiagonal minus one within each block, with either sign independently on the subdiagonal at each join.
Use natural logarithms and [total logarithmic Mahler measure](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization).
Put
\[
 P(z)=\det((1+z^2)I-zJ),\qquad \mu=m(P),\qquad
 u=\log\theta,\qquad v=\log 2 ,
\]
where \(\theta>1\) satisfies \(\theta^3-\theta-1=0\).
For an integer \(M\ge2\) call the blocks of length at least \(M\) long.
Let \(N_M\) count them, \(A_M\) count the adjacent pairs of long blocks, and \(B_M\) count the joins incident to at least one long block.
Define \(D_M=0\) if \(N_M=0\), and otherwise set
\[
           D_M=N_M-1+\mathbf 1_{m_1<M}+\mathbf 1_{m_r<M}.
\]
Thus \(D_M\) counts the successive pairs of long blocks, together with each nonempty part before the first or after the last.
In particular \(A_M\le D_M\), and all three counts \(N_M,A_M,D_M\) are nondecreasing when \(M\) decreases.
Indeed changing an end block to long can remove one end contribution and increases \(N_M\) by one.
For the first change from no long blocks, \(D_M\) becomes at least one.

For every \(\epsilon>0\) there is an \(M\), independent of the path, such that
\[
       \boxed{\quad \mu\ge u(D_M-A_M)+v A_M-\epsilon r .\quad}        \tag{1}
\]
For example, (1) implies \(\mu\ge u B_M/2-\epsilon r\), since each part counted by \(D_M\) accounts for at most two incident joins.
It also gives the following conclusions.

* For bounded \(r\) and \(d\to\infty\), \(\liminf\mu\ge u\).
* On any sequence with \(\mu\to0\) through positive values one must have \(r\to\infty\).
  More generally, if \(r\to\infty\) and \(\mu=o(r)\), then for every \(\eta>0\) some fixed \(M\) gives \(N_M\le\eta r\) eventually.
  This bounds the proportion of long blocks, without controlling the proportion of vertices in them.

There are also absolute constants \(c,C>0\) such that
\[
             \mu<c \quad\Longrightarrow\quad
            \sum_{i=1}^{r-1}\min(m_i,m_{i+1})\le C r.                \tag{2}
\]
The analogous estimate holds across any fixed intervening sequence of signed blocks, summing over occurrences, with constants allowed to depend on that sequence.

<a id="parts"></a>
## The determinant for the intervening blocks

Use \(t=z+z^{-1}\) and [v3, (5)–(7)](Yin_C_G0989_v3.md#determinant).
The holomorphic matrix \(T=I-GB\) on the open unit disk has two rows and columns per block, indexed by the ends.
Here \(G\) is the direct sum of the endpoint resolvents of the individual blocks, and \(B\) consists of the joining matrices with entries one and the chosen sign off the diagonal and zero on the diagonal, with zero rows and columns at the two free ends.
We have
\[
                 F(z)=\det T(z)=P(z)/P_0(z),\qquad F(0)=1,           \tag{3}
\]
where \(P_0\) is the lift before the joins and has no zeros in the open unit disk.
On every disk \(|z|\le R<1\), the absolute row sums of \(T\) are bounded by a constant depending only on \(R\).
For a row of \(G\) from a block of length \(m\) with end sign \(h\), replacing the entire row by the diagonal entry
\[
                         g_h(z)=(1+hz)/t
\]
changes it in absolute row sum by at most \(C_R R^m\) for \(0<R<1\), by the explicit formula there.
All formulas involving \(t\) are used first off zero.

Consider a part of one of these two kinds.

* Between two blocks retain the facing end of each and all ends of the intervening blocks.
  There may be no intervening blocks.
* Before a block retain its left end and all ends of the preceding blocks, or use the reflected choice after a block.
  Require the part to include at least one full block.

The one or two blocks contributing just one end are called the flanks.
Specify the finite pattern by the kind of part, all lengths and signs of its full blocks, the signs on the retained ends of the flanks and all joining signs within the part.
Leave the lengths of the flanks free.
Make the above diagonal replacement in \(G\) at the retained flank ends only.
In the resulting \(T\), all the retained rows are supported on the retained columns.
Write \(T_*(z)\) for that square submatrix and \(f(z)=\det T_*(z)\).
These depend only on the pattern, and \(f(0)=1\).

For just two facing ends of signs \(h,k\) joined with sign \(b\),
\[
                f(z)=1-b g_h g_k
                    =\frac{(1+z^2)^2-bz^2(1+hz)(1+kz)}{(1+z^2)^2}.
\]
The numerator has measure at least \(v\) by [v3, (1)](Yin_C_G0989_v3.md#statement).
Thus \(\sum_{f(w)=0,\ |w|<1}\log(1/|w|)\ge v\), with multiplicities.

In every other pattern let \(K\) be the joined path on the full blocks and \(l\ge2\) its order.
Write \(Q=\det(tI-K)\), with \(Q_L,Q_R,Q_{LR}\) denoting the determinants after removing respectively the left, right or both endpoint vertices.
Use one for the empty determinant.
In the case of one flank we can order the path from that side, since reversing the path preserves the products of opposite off-diagonal entries and hence all corresponding tridiagonal determinants.
Let \(s\) be the number of flanks.
Use \(h,b\) for the left flank sign and its joining sign and \(k,c\) on the right when present.
Define
\[
 \begin{aligned}
    D(z)&=z^l(1+z^2)^s\,Q_e(t,z),\\
    Q_e(t,z)&=
      \begin{cases}
       Q-b g_h Q_L,&s=1,\\
       Q-b g_h Q_L-c g_k Q_R+bc g_hg_k Q_{LR},&s=2 .
      \end{cases}                                                    \tag{4}
 \end{aligned}
\]
Then \(f=D/((1+z^2)^s P_{K,0})\), where \(P_{K,0}\) is the lift on the full blocks with all joins omitted.

Indeed the flank diagonal block of \(T_*\) is the identity.
Eliminating these entries leaves the determinant for the full blocks with the interior joins and with the additions \(b g_h\) and, when present, \(c g_k\) to the endpoint diagonal entries of \(K\).
In the product \(GB\), traveling from the endpoint to the flank and back gives the product of the opposite joining entries times the new flank diagonal of \(G\).
The [determinant identity in v3, (6)](Yin_C_G0989_v3.md#determinant) applies with these diagonal additions in the joining matrix as well.
Expansion in the additions gives \(Q_e\), proving the claim.

<a id="reversal"></a>
## Why the polynomial fails to be reciprocal

In (4), \(D\) is a monic integral polynomial of degree \(2l+2s\) with constant term one.
Indeed \(g_h=z(1+hz)/(1+z^2)\), and a term with \(j\) such factors uses a trace polynomial of degree \(l-j\).
The denominators cancel and all terms with \(j>0\) vanish at zero and have strictly smaller degree than the term with \(Q\).
Reciprocity would require \(Q_e(t,z)=Q_e(t,1/z)\).
Now
\[
           g_h(z)-g_h(1/z)=h(z-z^{-1})/t ,
\]
which proves failure of reciprocity for one flank.
For two flanks the difference of the products \(g_hg_k\) is
\((z-z^{-1})(h+k+hk t)/t^2\).
Consequently reciprocity would imply
\[
             t(bh Q_L+ck Q_R)=bc(h+k+hk t) Q_{LR}.                   \tag{5}
\]
The coefficient of \(t^l\) gives \(bh+ck=0\).
If \(a_1,a_l\) are the endpoint diagonal entries of \(K\), the coefficient of \(t^{l-1}\) on the left now equals \(bh(a_1-a_l)\), by the traces of the two deleted matrices.
This is even since \(a_1,a_l\in\{-1,1\}\).
The corresponding coefficient on the right is \(bc hk=\pm1\), a contradiction.

By [Smyth's nonreciprocal theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) with [its polynomial reduction](../audits/literature/Smy71/Yin_U001.md#smy71-assessment-and-use), \(m(D)\ge u\).
As \(D(0)=1\) and its displayed denominator in \(f\) has no zeros in the disk,
\[
              \sum_{f(w)=0,\ |w|<1}\log(1/|w|)\ge u.                 \tag{6}
\]

<a id="local"></a>
## A local estimate on the full path

Fix any finite list of patterns and any point \(w\) in the open unit disk where at least one of their functions \(f\) vanishes.
Write \(e_p\) for the order of the zero at \(w\) for pattern \(p\), using zero if \(f(w)\ne0\).
Choose \(\eta>0\) so small that \(|w|+\eta<1\), and let \(n_w\) count the zeros of \(P\) in \(|z-w|<\eta\), with multiplicity.
Take any collection of occurrences from the list whose retained sets of ends are pairwise disjoint.
For an occurrence \(i\) of pattern \(p_i\), write \(l_i\) for the minimum of its one or two flank lengths.
There are constants \(C,\lambda>0\), depending only on the list, \(w\) and \(\eta\), such that for every sufficiently large real \(L\)
\[
       \sum_i\min\{e_{p_i}L,\lambda l_i\}\le n_w L+C r.               \tag{7}
\]

First bound \(F\) from above on \(|z-w|=\exp(-L)\).
Take a fixed \(R\) with \(|w|+\eta<R<1\), and take \(\lambda=-\log R\).
On the retained rows at occurrence \(i\) the matrix \(T\) agrees with \(T_*\) extended by zeros, up to errors in absolute row sum bounded by \(C_1 R^{l_i}\).
The number of rows for an occurrence is bounded in terms of the list.
Consequently the sum of absolute values of all maximal minors of this group of rows, using all its rows, is at most
\[
           |f_{p_i}(z)|+C_2 R^{l_i}
                   \le C_3 \exp(-\min\{e_{p_i}L,\lambda l_i\}).
\]
Indeed expand multilinearly in the rows.
The term with no error has just one possible nonzero minor.
For each term containing an error row, the sum of absolute values over column sets is bounded by the product of the absolute row sums, by the permutation expansion.
This uses at least one error factor and the other factors are bounded.
The last inequality follows by factoring out the zero of the stated order.
Expanding the full determinant by these disjoint row groups and using singleton rows elsewhere bounds its modulus by the product of these sums, since one can drop the disjointness constraint on the column sets after taking absolute values.
Thus on the circle
\[
           \log|F(z)|\le C_4 r-\sum_i\min\{e_{p_i}L,\lambda l_i\}.     \tag{8}
\]

For the lower estimate, \(\log|F(z)|\le C_5 r\) on \(|z|\le R\) by the row bounds alone.
Fix an intermediate radius \(R_0\) with \(|w|+\eta<R_0<R\).
There are at most \(C_6r\) zeros \(\xi\) of \(F\) in \(|z|<R_0\) by [Jensen's formula](../audits/literature/Hay59/Yin_U001.md#hay59-u001) on the radius \(R\) circle and \(F(0)=1\).
Divide \(F\) by the product of
\[
                         \frac{R_0(z-\xi)}{R_0^2-\bar\xi z}
\]
over those zeros with multiplicity.
The resulting function \(H\) is holomorphic and zero free in \(|z|<R_0\), continuous on its closure and has \(|H(0)|\ge1\).
The factors have modulus one on the boundary, so \(\log|H|\le C_5r\) inside by the maximum modulus principle.
In fact \(\log|H(w)|\ge-C_7r\).
To see this, \(C_5r-\log|H|\) is nonnegative, has value at most \(C_5r\) at zero and satisfies the disk mean equality by Jensen's formula on disks inside \(|z|<R_0\).
Take a fixed chain of equally spaced points from zero to \(w\) with step at most \(\rho\), where \(2\rho<R_0-|w|\).
The disk of radius \(\rho\) at the next point is inside the disk of radius \(2\rho\) at the current point.
The mean equality bounds the next value by at most four times the current one.
The fixed length of the chain gives the assertion.

On the circle of radius \(e^{-L}<\eta/2\) about \(w\), the mean of \(\log|H|\) is its value at \(w\).
Each removed factor has modulus at least \(|z-\xi|/(2R_0)\).
The mean of \(\log|z-\xi|\) there is \(\log\max(e^{-L},|w-\xi|)\) by the root formula.
Thus the mean of \(\log|F|\) is at least \(-C_8 r-n_wL\), since all zeros at distance at least \(\eta\) cost only a bounded amount per zero and (3) identifies the zeros inside the disk.
Comparison with (8) proves (7).

<a id="transfer"></a>
## Consequences of the local estimate

For (2), fix one pattern of two adjacent ends and one of its zeros \(w\) inside the disk.
If \(\mu<-\log(|w|+\eta)\) then \(n_w=0\) by the root formula for \(P\) with \(P(0)=1\).
All occurrences of the pattern use disjoint pairs of ends, even at consecutive joins.
Letting \(L\) tend to infinity in (7) bounds the sum of the smaller lengths by a constant times \(r\).
There are only finitely many adjacent patterns, so (2) follows.
For a fixed intervening sequence of \(j\) blocks use (6) and partition the occurrences by the index of the first flank modulo \(j+2\), ensuring disjointness.
Again only finitely many choices of flank and joining signs occur.

Now take a sequence of paths, allowing \(r\) to vary.
For a fixed finite list of patterns suppose we have selected occurrences with disjoint retained ends and with all flank lengths at least \(M'\to\infty\).
Let \(a_p\) count the selected occurrences of \(p\).
We have
\[
        \mu\ge \sum_p a_p\sum_{f_p(w)=0,\ |w|<1}
                                      \log(1/|w|)-o(r).             \tag{9}
\]
Indeed use all distinct interior zeros of these functions as centers, a finite set since the functions are rational and nonzero at zero.
Choose fixed small disjoint neighborhoods of radius \(\eta\) as in (7).
At each center take \(L=\sqrt{M'}\), so eventually every minimum on the left of (7) is \(e_{p_i}L\).
Thus \(n_w\ge\sum_p e_pa_p-o(r)\).
Each counted zero contributes at least \(-\log(|w|+\eta)\) to the measure.
Sum this bound and let \(\eta\) decrease to zero after taking the lower limit of the difference in (9) divided by \(r\), using \(\sum_p a_p\le2r\).
This proves (9) even for bounded \(r\).

<a id="thresholds"></a>
## Choosing a single length threshold for all paths

Fix \(\epsilon>0\).
Choose positive integers \(T_0,J_0\) so large that \(v(1/T_0+1/J_0)<\epsilon/2\).
Starting with \(M_0=2\), choose successively \(M_{j+1}>M_j\) for \(0\le j<J_0\).
At step \(j\) use the finite list of all patterns with at most \(T_0\) full blocks, each of length less than \(M_j\).
Choose \(M_{j+1}\) large enough for (9) with error at most \(\epsilon r/2\) whenever all selected flanks have lengths at least \(M_{j+1}\).
This is possible since failure for arbitrarily large thresholds would give a contradicting sequence for that fixed list.

On any path some interval \([M_j,M_{j+1})\) contains at most \(r/J_0\) block lengths, counting occurrences.
Use \(M_{j+1}\) as the temporary threshold for long blocks.
If at least one is long, take the parts counted by \(D_{M_{j+1}}\).
Their retained ends are disjoint, since two parts using the same long block as a flank take opposite ends.
Omit parts with more than \(T_0\) full blocks or with a full block of length at least \(M_j\).
There are at most \(r/T_0+r/J_0\) omissions, since every full block has length below \(M_{j+1}\) and occurs in only one part.
Thus all remaining parts qualify for (9) at step \(j\).
Each adjacent pair contributes at least \(v\) and each other part at least \(u\) by (6), up to the single total error.
Charging at most \(v\) for each omitted part gives
\[
             \mu\ge uD_{M_{j+1}}+(v-u)A_{M_{j+1}}-\epsilon r .
\]
This holds also when there is no long block.
By monotonicity it proves (1) with \(M=M_{J_0}\).

For bounded \(r\) and \(d\to\infty\), any fixed threshold eventually gives \(D_M\ge1\).
Let \(\epsilon\downarrow0\) in (1) to obtain the asserted lower limit.
Positive measures tending to zero require \(d\to\infty\) since there are only finitely many paths in bounded dimension, hence also \(r\to\infty\).
Finally \(N_M\le D_M+1\), so for \(r\to\infty\) and \(\mu=o(r)\) we have \(\limsup N_M/r\le\epsilon/u\) at the threshold in (1).
Choosing \(\epsilon<u\eta\) proves the stated proportion bound.
These tests leave open paths with many short blocks and a small number of very long ones, as well as paths entirely of bounded block lengths.

## Assessment history

### Decision parts

| Field | Value |
| --- | --- |
| date | 2026-12-29T22:50 |
| status | proved |
| reason | I accept the proof and R2777. The end coefficients obstruct reciprocity for every nonempty intervening path. The estimate for disjoint row groups locates the resulting zeros with their multiplicities on the full path, up to the stated error. The finite choice of thresholds is uniform over all paths. |

| Relation | Target | Scope |
| --- | --- | --- |
| argument | [Question](#origin) | Comparison with the separated joins in v3, intervening patterns and the role of local counts. |
| statement | [Statement](#statement) | All lengths at least two, at least two blocks, independent signs, counts, (1), (2), fixed intervening sequences and all stated consequences. |
| argument | [Parts](#parts) | Normalization, row errors, both orientations, adjacent ends, flank elimination and (3)–(4). |
| argument | [Reversal](#reversal) | Degree, end coefficients, both flank counts, parity in (5), factor reduction and (6). |
| argument | [Local count](#local) | Every fixed finite list, center and admissible disk, disjoint rows, uniformity in the path and large real L, (7)–(8). |
| argument | [Transfer](#transfer) | Exclusion thresholds, overlapping patterns, multiplicities, bounded or varying block counts and limits in (9). |
| argument | [Thresholds](#thresholds) | Order of finite lists and cutoffs, omissions, monotonicity, universal threshold and sequence conclusions. |
| dependency | [Earlier bound](Yin_C_G0989_v3.md#statement) | Same path family and the lower bound for each adjacent numerator in (1). |
| dependency | [Separated ends](Yin_C_G0989_v3.md#determinant) | Explicit block inverse, determinant identity, limiting pairs and leading coefficients in (5)–(7). |
| dependency | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Total logarithmic measure, multiplicativity, leading coefficients and circle means with multiplicity. |
| dependency | [Smy71 theorem](../audits/literature/Smy71/Yin_U001.md#smy71-statement-and-conventions) | Monic irreducible case, exceptional roots, reversal convention and cubic constant. |
| dependency | [Smy71 reduction](../audits/literature/Smy71/Yin_U001.md#smy71-assessment-and-use) | Nonzero constant term and reduction to a nonreciprocal irreducible factor. |
| dependency | [Hay59](../audits/literature/Hay59/Yin_U001.md#hay59-u001) | Centered Jensen formula, translated zero-free disks, multiplicities and possible boundary zeros. |
| review | [R2777](../audits/reviews/Yin_R_G2777_v1.md#finding) | Independent review of the fixed patterns, the local zero count, the threshold selection and both bounds with their consequences. |

## Current assessment

[Selected decision](#decision-parts)
