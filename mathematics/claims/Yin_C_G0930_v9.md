---
author: Yin
---

# Complementary sign characters at odd box width

<a id="statement"></a>
## The full quotient with even block masks

This proof draft is a project deduction developed by a research delegate for Yin on 2026-12-13 UTC for the [unrestricted Lehmer problem](../tasks/Yin_T_G0002_v1.md#contract).
When the parity kernel consists of all even masks, the [separate character argument of C930 v8](Yin_C_G0930_v8.md#thresholds) leaves two masks in the same character if all blocks have positive unused width.
We keep both components of their rows and compare the rank of the resulting local pairs with two successive paired degrees.

Use the [full orbits of C930 v6](Yin_C_G0930_v6.md#data) in the independent inversion case, with \(1<|m|\le M\), \(M\mu=o(d)\) and fixed odd \(K\ge3\).
Suppose the [block permutation group and parity kernel](Yin_C_G0930_v6.md#characters) satisfy
\[
               P\supseteq A_u,\qquad
               D\supseteq D_{\rm ev}=\{z\in\mathbb F_2^u:\sum_i z_i=0\}.
\]
**Claim.**
After removing the entire old Galois orbit the new rank \(r\) is positive for sufficiently large records and
\[
                              \mathcal D_+/r=o(d).
\]
Positivity follows from the [paired test of C930 v7](Yin_C_G0930_v7.md#statement) with \(q=1\).
For full \(D\) the estimate at positive new rank holds at every fixed width by [C930 v8](Yin_C_G0930_v8.md#statement).
Positivity here uses \(K\ge3\), since full \(D\) gives zero new rank at \(K=2\).

<a id="reduction"></a>
## Which patterns still require a bound

Assume \(D=D_{\rm ev}\).
Use \(w_{t,e}(i),U_i,V_i\) from [C930 v8, (1)](Yin_C_G0930_v8.md#signed), and \(a_i,v_i(q),r_q\) from [C930 v7](Yin_C_G0930_v7.md#statement).
Put \(v_i(0)=1\) and use primes for the corresponding powered rows.
By the [bounded local rank argument](Yin_C_G0930_v8.md#gram) and the [small group bound](Yin_C_G0930_v6.md#characters) we may assume \(r_1\ge5\) and \(u\to\infty\), passing to subsequences if necessary.
Write \(Q_0=(K-1)/2\).
We can assume \(v'_i(q)\in\langle v_l(q):1\le l\le u\rangle\) for \(1\le q\le Q_0\), since any failure gives the whole result by the one-block test.

Keep the [positive pure patterns](Yin_C_G0930_v8.md#thresholds) of costs
\[
 C_q=s_q c_{2q},\qquad s_q=u-r_q+2\le u-3,\qquad c_t=\log(K/(K-t)).
\]
That argument accounts for all strata with a zero width and all strata with at least \(u-2\) widths of size at least two.
Hereafter all widths are positive and the set \(L\) of width-one positions has size at least three.
Call the other positions \(J\).
Every ordered assignment of distinct labels on \(J\) extends to an even permutation.

In one character class the masks are \(e\) and \(1-e\).
If \(J\) is empty or a singleton, its projected old rank is at most \(2u\).
Indeed each component is a scalar times at most one local row depending on a single label.
Hence [C930 v6, (1) and (3)](Yin_C_G0930_v6.md#characters) give a sublinear cost per new rank on these patterns.
We use any positive gain there also to discard more expensive patterns by the [cost comparison](Yin_C_G0930_v6.md#first).
In particular, if the all-width-one pattern gains rank, every other fully occupied pattern costs at least \(c_2-c_1\) more.
We may suppose the all-width-one pattern has no gain, and consider \(|J|\ge2\).

<a id="ratios"></a>
## When the two components separate

For \(\pi\in P\) let \(\xi(\pi)\) be the product of the signs on any lift to the block and parity image.
This is well defined since \(D=D_{\rm ev}\), and is a character trivial on \(A_u\) by generation by three-cycles.
Put
\[
           \delta_i=V_i/U_i,\qquad T=\prod_i\delta_i.
\]
At a fixed mask pair the old row, up to a common nonzero scalar, is
\[
 \left(\bigotimes_p w_{t_p,e_p}(\pi(p)),\,
        \xi(\pi)\bigotimes_p w_{t_p,1-e_p}(\pi(p))\right).               \tag{1}
\]
Indeed the relative sign is exactly the product of all signs.
All factors are nonzero.
The ratios \(\delta_i^2=(-1)^b F_i(1)/F_i(-1)\) are either all equal or pairwise distinct, since the equality relation is preserved under \(P\supseteq A_u\).
When \(\xi\) is trivial, (1) on the all-width-one pattern for \(e=0\) has direction \((1,T)\).
Absence of gain forces \(T'=T\).
If also \(\delta_i^2\) has common value \(z\), the pattern with one mask bit equal to one has direction \((1,T/z)\).
Here the widths are still all one.
It follows that \((\delta'_i)^2=z\) for every \(i\).

Hold the assignment on \(J\) fixed.
If \(\xi\) is nontrivial, then \(P=S_u\) and exchanging two equally marked positions of \(L\) changes just the relative sign in (1), so both components occur separately in the span.
For trivial \(\xi\), if both marks occur on \(L\) and the squares are distinct, cycle three positions in \(L\) with marks of both kinds.
In the ratio of the two scalar products over \(L\), each mark zero contributes \(\delta_{\pi(p)}\) and each mark one contributes its inverse.
The cycle changes the ratio by a quotient of two distinct squares, so separation again holds for every fixed assignment on \(J\).

In these cases the old space contains both individual component spans for all injections on \(J\).
Apply the [mixed-degree spanning criterion and threshold argument](Yin_C_G0930_v8.md#thresholds) to each component, ignoring its nonzero scalar factors.
Either both powered components are in those spans, or the cost exceeds some \(C_q\) by at least \(\min_{1\le t\le j}(c_t-c_{t-1})\).
The equality pattern in that argument has zero widths outside its pure threshold and cannot have the present width-one positions.

<a id="pairs"></a>
## Lifting a coupled row to a tensor product of pairs

It remains that \(\xi=1\) and either \(e\) is constant on \(L\) or all the squares equal \(z\).
In the first case order the two masks to have \(e=0\) on \(L\).
In (1) take out \(T\) on the right, so that each right local factor is now divided by \(\delta_i\).
At a width-one position the two resulting entries are proportional to \((1,1)\) if \(e_p=0\) and to \((1,z^{-1})\) in the constant-square case if \(e_p=1\).
Thus the total right multiplier after suppressing \(L\) is the same nonzero constant on old and new rows, namely \(T\) times the product of those \(z^{-1}\) factors.

For \(p\in J\) write \(i=\pi(p)\) and suppress this label in the following table.
Up to a common scalar the local pair \((w_{t,e},\delta^{-1}w_{t,1-e})\) is
\[
\begin{array}{c|cc}
 t & e=0 & e=1\\ \hline
 2q &(v(q),U^2v(q-1))&(V^2v(q-1),v(q))\\
 2q+1 &(v(q),v(q))&(V^2v(q),U^2v(q)).
\end{array}                                                           \tag{2}
\]
For example, the last pair before scaling is \((Vv(q),U^2v(q)/V)\).
This is a calculation of field spans only.
For the tensor product of these direct sums, take the linear map keeping the all-left and all-right tensor factors and multiplying the latter by the common constant just computed.
Its outputs give exactly the directions in (1), with the same map for the powered rows.
No height bound on these rescalings is used for a finite-place determinant.

If a powered pair of type \((t,e)\) lies outside the span of its old pairs, use the pattern of width \(t\) at that position and width one everywhere else, with all the other mask bits zero.
In this pattern (2) is followed only by the invertible scaling of its right component by \(T\).
So this character gains rank, the pattern has the already bounded single-position contribution, and our pattern costs at least \(c_2-c_1\) more.
We may therefore suppose all powered pairs used here belong to their respective local spans.

The rank \(R_{t,e}\) of each list in (2) is attained on every subset of that cardinality by Galois transport of the paired coefficients and the [endpoint identities](Yin_C_G0930_v7.md#coordinates).
For the first three entries of (2) it equals \(r_q\), since one projection is \(v(q)\) and the other is a linear function of that vector.
The fourth has rank at most
\[
                         \min(2r_q,r_{q+1}),                             \tag{3}
\]
by its two projections and its linear expression in \(v(q+1)\).
Here \(2q+2\le j\) since \(j\) is even.

Order the positions in \(J\) by nonincreasing pair rank.
If the rank at position \(l\) is at most \(u-l+1\) throughout, the [mixed spanning criterion](Yin_C_G0930_v8.md#interpolation) gives the full tensor product of local spans on the old assignments.
Applying the common linear map then proves containment of the powered rows.
Otherwise take a failing position \(h\) and choose a smallest width among the first \(h\).
Its rank is at least \(u-h+2\).
If this entry has rank at most \(r_q\) at width \(2q\) or \(2q+1\), we have \(s_q\le h\).
The pattern costs at least \(C_q+c_1\) since the first \(h\) widths are at least \(2q\) and \(L\) is nonempty.

<a id="comparison"></a>
## The extra degree in an odd local width

In the remaining case that smallest width is \(2q+1\) with \(q\ge1\) and (3) gives
\[
              s_{q+1}\le h,\qquad s_q\le (u+h)/2+1 .
\]
The cost is at least \((u-h)c_1+h c_{2q+1}\).
We show that it exceeds one of the available positive pure costs by at least a positive constant times \(u\) for large \(u\), with constants depending only on \(K\).

Write \(\theta=h/u,\ A=c_1,\ B=c_2,\ D_1=c_{2q+1},\ E=c_{2q+2}\).
After division by \(u\) the lower bound is \(f(\theta)=(1-\theta)A+\theta D_1\).
We may compare it to \(\theta E\) for \(C_{q+1}/u\).
For \(C_1/u\) we have the upper bound \((1+\theta)B/2+B/u\) if \(q=1\), and \(B\) if \(q\ge2\).
The line \(f\) meets \(\theta E\) at \(\theta_0=A/(E-D_1+A)\) in \((0,1)\).
Before that point \(f>\theta E\).
At the meeting point \(f\) exceeds the other comparison line without \(B/u\) exactly when
\[
 \begin{aligned}
  2A(D_1-B)&>(B-2A)(E-D_1) &&(q=1),\\
    A(D_1-B)&>(B-A)(E-D_1) &&(q\ge2).
 \end{aligned}                                                         \tag{4}
\]
At \(\theta=1\) the same strict comparison follows from \(D_1>B\).
Linearity on \([\theta_0,1]\) and compactness on \([0,1]\) now give a positive minimum of \(f\) minus the lesser comparison line, uniformly over the finitely many \(q\) at fixed \(K\).
The term \(B/u\) is negligible.

For the first inequality in (4) we have \(K\ge5\) and
\[
 A\ge 1/K,\quad D_1-B\ge 1/(K-2),\quad
 B-2A=\log(1+1/(K(K-2)))\le 1/(K(K-2)),\quad E-D_1\le\log 2 .
\]
The first two lower bounds give \(2A(D_1-B)\ge2/(K(K-2))\), strictly larger than the upper bound \((\log 2)/(K(K-2))\) on the other side.
For the second let \(n=K-2q-1\ge2\), so \(K\ge7\).
Integration of \(1/x\) over \([K-1,K]\) gives \(A\ge1/(K-1/2)\) by convexity, and \(B-A\le1/(K-2)\).
Thus \((B-A)/A\le13/10\).
On the other hand
\[
 \frac{D_1-B}{E-D_1}\ \ge\
       \frac{\log(1+3/n)}{\log(1+1/(n-1))}>13/10 .
\]
At \(n=2\) use \((5/2)^{10}>2^{13}\).
For \(n\ge3\), \((1+3/n)/(1+1/(n-1))\ge1+1/n\), and concavity gives \(\log(1+1/n)\ge (n-1)\log(1+1/(n-1))/n\).
This proves (4).

<a id="limits"></a>
## Assembly and the endpoint of the range

Every fully occupied pattern with at least two positions in \(J\) and positive rank is therefore separated by a fixed cost gap from a positive pattern of smaller cost.
For \(J\) empty or a singleton we used the rank bound on each character separately.
Together with the [other patterns](#reduction), the [weighted bound and exponential comparison](Yin_C_G0930_v6.md#first) prove the claim.
The heights are charged on the original integral invariant presentations, including at the prime two.
The comparison of pairs was used solely to decide which patterns can be discarded.

For even \(K\ge4\), the largest possible unused width \(2q+1=j\) has no available width \(2q+2\).
The fourth entry of (2) may require that extra paired degree to justify the comparison with \(C_{q+1}\).
The argument gives no general estimate in that remaining range, or for arbitrary smaller block permutation groups.
The common content estimate does not bound selected minors or settle the unrestricted gap.

## Assessment history

### Decision odd-width-complements

| Field | Value |
| --- | --- |
| date | 2026-12-13T11:01 |
| status | proved |
| reason | Adopt positivity and the estimate for fixed odd widths at least three. The comparison at line 26 of the reviewed text has been qualified in place exactly as in R1718, without changing the claim or argument. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [Odd width](#statement) | Positive rank and sublinear common content per new rank after removal of the full old orbit. |
| argument | [Reduction](#reduction) | Remaining parity and rank regimes. |
| argument | [Ratios](#ratios) | Separation of the two components. |
| argument | [Local pairs](#pairs) | Coupled row representation. |
| argument | [Extra degree](#comparison) | Rank and cost comparison in odd widths. |
| argument | [Assembly](#limits) | Coverage and limitations. |
| dependency | [Orbit data](Yin_C_G0930_v6.md#data) | Actual Galois action and coefficient field. |
| dependency | [Characters](Yin_C_G0930_v6.md#characters) | Group bound and complementary masks. |
| dependency | [First positive stratum](Yin_C_G0930_v6.md#first) | Cost comparison. |
| dependency | [Paired detection](Yin_C_G0930_v7.md#statement) | Positivity with width at least three. |
| dependency | [Full masks](Yin_C_G0930_v8.md#statement) | Estimate when new rank is positive and the bounded local rank case. |
| dependency | [Interpolation](Yin_C_G0930_v8.md#interpolation) | Ordered injections and threshold comparison. |
| review | [R1718](../audits/reviews/Yin_R_G1718_v1.md#finding) | Independent whole proof, including the distinction at width two now explicit in the comparison. |

## Current assessment

[Selected decision](#decision-odd-width-complements)
