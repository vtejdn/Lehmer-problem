---
author: Yin
---

# A uniform Mahler gap for integral lifts of nontrivial finite free sums

<a id="origin"></a>
## The complete construction test

I combined the three varying-input estimates and derived the description at zero on 30 December 2026 UTC for Sheng Yin under [the individual continuation](../tasks/Yin_T_G0001_v1.md#decision-resume-pencils-and-ternary-multiples) of the [common contract](../tasks/Yin_T_G0002_v1.md#contract).
The question of [S70](../strategies/Yin_S_G0070.md#tests) is whether averaging additive couplings before lifting to reciprocal polynomials can produce arbitrarily small positive total measures with integral coefficients.
The argument below allows all real-rooted integer inputs and imposes no centering or upper bound on the input intervals.
One must exclude a scalar input, since addition of \(X^n\) returns the other polynomial.

<a id="statement"></a>
## The gap and the family at zero

Let \(p,q\in\mathbb Z[X]\) be monic of the same degree \(n\), each with only real roots and with at least two distinct roots.
Use the [finite symmetric additive convolution of MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions), with the signs included in \(a_i,b_j\),
\[
 \begin{split}
      p&=\sum_{i=0}^n a_i X^{n-i},\qquad q=\sum_{j=0}^n b_j X^{n-j},\\
      F&=p\boxplus_n q
       =\sum_{i+j\le n}\frac{(n-i)!(n-j)!}{n!(n-i-j)!}
                          a_i b_j X^{n-i-j},\qquad
      L(Z)=Z^n F(Z+Z^{-1}).
 \end{split}                                                         \tag{1}
\]
The output \(F\) is real-rooted by [MSS15, Theorem 1.3](../audits/literature/MSS15/Yin_U001.md#mss15-u001), used at the recorded statement scope.
Write \(\rho(F)\) for the maximum absolute value of a root and use [total logarithmic Mahler measure](../audits/literature/Den09/Yin_U001.md#mahler-measure) with natural logarithms, including the leading coefficient.
For any nonzero scalar \(c\) with \(cL\in\mathbb Z[Z]\),
\[
                    m(cL)=\log|c|+\sum_{F(x)=0,\ |x|>2}
                                          \operatorname{arcosh}(|x|/2)
                                                                         \tag{2}
\]
by factoring into reciprocal pairs with multiplicities.

There are absolute \(\delta,\epsilon>0\) such that
\[
  \boxed{\quad m(cL)=0\quad\text{or}\quad m(cL)\ge\delta .\quad}        \tag{3}
\]
In fact whenever \(F\) is integral we have
\[
              \rho(F)\le2\qquad\text{or}\qquad \rho(F)\ge2+\epsilon.   \tag{4}
\]
For all sufficiently large \(n\), in the integral case \(\rho(F)\le2\) has the following finite description.
Allow exchanging the inputs, translating their root lists by opposite integers, and reflecting both lists in zero, restoring monicity.
After these choices,
\[
      p=X^{n-1}(X-a),\qquad a\in\{1,2,3\},\qquad
      q=\prod_{b\in S}(X-b)^{n w_b}.                                  \tag{5}
\]
Here \(S\) has at least two elements, all of the form \(b=\zeta+\zeta^{-1}\) with
\[
                \zeta^J=1,\quad \zeta\ne1,\qquad
                      J=\operatorname{lcm}(1,2,\ldots,48).
\]
The weights are positive rational numbers summing to one, constant on each full rational conjugacy class in \(S\), and \(n w_b\) are integers.
With \(S\) a union of such classes the tests on the weights are exactly
\[
      a\sum_{b\in S}w_b b^j\in\mathbb Z\quad(0\le j<|S|),\qquad
                      a\sum_{b\in S}\frac{w_b}{2-b}\le1.              \tag{6}
\]
Only finitely many triples \((a,S,(w_b))\) can occur, independently of \(n\).
Every such choice with the stated conditions gives an integral \(F\) with \(\rho(F)\le2\) for any admissible \(n\ge2\).
For instance \(a=1\) and equal weights at \(1,-1\) give
\((X^2-1)^{n/2-1}(X^2-X-1)\) at even \(n\).

<a id="chain"></a>
## Reduction to one exceptional root

Consider any sequence with integral \(F\), \(n\to\infty\) and \(\rho(F)\le2+o(1)\).
Use
\[
           r=\min_{H\in\{p,q\}}\left(n-
                      \max_{z\in\mathbb Z}\operatorname{ord}_z H\right).
\]
Both inputs are nonscalar, so \(r\ge1\).
By [C1003 v2 (2)](Yin_C_G1003_v2.md#statement), \(r=o(n)\).
At this point both integer means can be unknown.
Exchange the inputs to realize \(r\) on the first one and translate the root of multiplicity \(n-r\) to zero by the opposite shifts in [C1003 v2](Yin_C_G1003_v2.md#bounds).
This preserves \(F\) and integrality.
The translated roots of both inputs lie in a fixed bounded interval by the same comparison.
Indeed the ranges are bounded by the range of \(F\), the first list contains zero, and the sum of the two means is bounded by \(\rho(F)\).
Now \(p=X^{n-r}w\) with \(w\) monic of degree \(r\) and \(w(0)\ne0\).

If \(r\ge2\) infinitely often, restrict to those indices.
By [C1003 v3 (3)–(4) and the degree bounds](Yin_C_G1003_v3.md#bounds) we have \(n=O(r^4)\), since the second input still has at least two distinct roots and the uniform root bound applies.
Thus \(r\to\infty\) on this subsequence.
The simultaneous hypotheses of [C1003 v4 (1)](Yin_C_G1003_v4.md#statement) now hold, contradicting that assertion.
The exclusion there uses the actual smaller exceptional count and applies to these translated polynomials, since integer shifts preserve both counts.
Consequently \(r=1\) eventually.

The fixed-rank gap of [C1003 v3 (2)](Yin_C_G1003_v3.md#statement) already excludes a sequence of positive measures tending to zero at this stage.
For the stronger statement (4) the total measure could in principle grow with the number of roots just outside the interval.
I give the required argument using the extreme roots alone.

<a id="support"></a>
## Excluding a small positive excess at the endpoint

Suppose \(2<\rho(F)\to2\) on integral outputs.
Bounded \(n\) would give only finitely many possible monic \(F\) by the root and coefficient bounds, so we may assume \(n\to\infty\).
By the reduction just proved write \(p=X^{n-1}(X-a)\).
Reflecting both lists if needed preserves the radius and integrality by (1).
The nonzero integer \(a\) is bounded, so take it fixed and positive along a subsequence.
Let \(\nu_n\) be the probability on the roots of \(q\), counted equally with multiplicity.
By the [rank-one calculation in C1003 v3](Yin_C_G1003_v3.md#interlace),
\[
    F=q-\frac an q',\qquad \frac Fq=1-aG_n,\qquad
       G_n(t)=\int\frac{d\nu_n(x)}{t-x},\qquad
          a\int W\,d\nu_n\in\mathbb Z\quad(W\in\mathbb Z[X]).          \tag{7}
\]
The integrality follows by formal division at infinity.
Each multiplicity in \(q\) decreases by one in \(F\).
The remaining roots are one in each gap between successive distinct roots of \(q\) and one to the right of them all, since \(G_n\) strictly decreases between its poles.
The two distribution functions differ by at most \(1/n\).
Pass to a common weak limit \(\nu\) on \([-2,2]\) by boundedness of the lists and [C1003 v2, integral limits](Yin_C_G1003_v2.md#integer).
At every fixed \(t>2\), eventually the rightmost root of \(F\) is to the left of \(t\), and hence
\[
                        a\int\frac{d\nu(x)}{t-x}\le1 .
\]
For this passage the roots of \(q\) are eventually at most \(2+(t-2)/2\) by interlacing.
By (5) of C1003 v2 applied to \(F\), the common limit is atomic plus a multiple of the law of \(2\cos\theta\) at uniform angle.
The Cauchy transform of the latter diverges at \(2\) from above, by integration around \(\theta=0\).
The multiple must be zero.

Use \(H_j(Z+Z^{-1})=Z^j+Z^{-j}\), with \(H_0=2\), \(H_1=X\) and \(H_{j+1}=XH_j-H_{j-1}\).
As in [the integral support test](Yin_C_G1003_v3.md#support), (7) passes to \(\nu\) for each fixed polynomial.
Select finitely many atoms leaving mass less than \(1/(8a)\).
For some \(j\ge1\) every selected point has \(2-H_j(x)<1/(2a)\), by simultaneous approximation of the corresponding angles.
Indeed two of sufficiently many successive integer multiples of the vector of angles divided by \(2\pi\) have fractional parts in the same small cube, and their index difference works.
Since \(0\le 2-H_j\le4\) on \([-2,2]\), we get \(0\le a\int(2-H_j)d\nu<1\).
Integrality gives zero.
Now \(a\int(2-H_j)^2d\nu_n\) is a nonnegative integer tending to zero.
Thus eventually **every** root of \(q\) belongs to the fixed finite set of solutions of \(H_j(x)=2\).
They are traces of \(j\)-th roots of unity and lie in \([-2,2]\).

Let \(Q\) be the monic product on the distinct roots of \(q\).
It is integral by [the primitive product rule](../audits/literature/Hun74/readme.md#primitive-products).
The integer polynomial \(q/Q\) divides \(F\) with a monic integer quotient by (7) and monic division.
These quotients have bounded degree and bounded roots and so form a finite list.
All the roots removed belong to \([-2,2]\).
This contradicts \(2<\rho(F)\to2\), proving (4).

The leading coefficient of \(cL\) is \(c\), so a nonzero integral rescaling requires \(c\in\mathbb Z\setminus\{0\}\).
If \(|c|\ge2\) the total measure is at least \(\log2\).
Otherwise \(F\) is integral by [triangular comparison](Yin_C_G1003_v3.md#lift) and (2)–(4) prove (3) with \(\delta=\min(\log2,\operatorname{arcosh}(1+\epsilon/2))\).

<a id="catalogue"></a>
## Bounding the possible orders when the measure is zero

If there were arbitrarily large degrees with \(F\) integral, \(\rho(F)\le2\) and \(r\ne1\), this sequence would contradict the reduction above.
Thus for all sufficiently large degrees one can use the form in (7) with \(a>0\).
The largest root of \(q\) is strictly below two, the smallest could a priori be less than \(-2\), and the roots of \(F\) all lie in the interval.
We first show that for all sufficiently large degrees no root of \(q\) is below \(-2\) in these coordinates.
Otherwise take a sequence of exceptions.
The input bounds after the opposite shifts allow \(a\) to be fixed along a subsequence.
The proof following (7) up to the exact support of \(q\) uses only \(\rho(F)\le2+o(1)\).
It applies again, giving a contradiction.

Thus \(S\), the set of distinct roots of \(q\), lies in \([-2,2)\).
The inequality \(aG_n(2)\le1\) holds by the rightmost crossing.
Since \(q\) is nonscalar, \(G_n(2)>1/4\), so \(a\in\{1,2,3\}\).
Each \(b\in S\) is the trace of a root of unity.
Indeed all roots of \(Z^n q(Z+Z^{-1})\) have modulus one.
The monic integer polynomials on the lists of their positive powers with multiplicities have bounded coefficients at this fixed degree by elementary symmetry and integrality.
The union of their roots is finite, proving the assertion.

By [cyclotomic irreducibility over the rationals](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree), the trace of a primitive \(l\)-th root is distributed in its conjugacy class as the trace of a uniformly chosen primitive \(l\)-th root.
All fibers have the same size, two for \(l>2\) by the quadratic equation and one for \(l=2\).
A rational polynomial has constant multiplicity on each class.
Let \(s_l\) be the total probability in \(\nu_n\) coming from order \(l\ge2\).
For this uniform class the mean of \(1/(2-b)\) equals
\[
                        \frac{l}{12}\prod_{p\mid l}(1+1/p)
                             \ \ge\ \frac{l}{12},                     \tag{8}
\]
where the product is over prime divisors.
Indeed put \(R_l(X)=1+X+\cdots+X^{l-1}\).
Over all nonidentity \(l\)-th roots of unity the sum of
\[
             \frac{1}{2-\zeta-\zeta^{-1}}
                  =\frac{1}{1-\zeta}-\frac{1}{(1-\zeta)^2}
\]
is
\[
 \frac{R_l'(1)}{R_l(1)}+
 \frac{R_l''(1)}{R_l(1)}-
             \left(\frac{R_l'(1)}{R_l(1)}\right)^2
                  =\frac{l^2-1}{12}
\]
by logarithmic differentiation.
Subtracting the proper orders by inclusion and exclusion over the primes leaves
\(l^2\prod_{p\mid l}(1-p^{-2})/12\) at exact order \(l\), since the constant terms cancel.
Dividing by \(l\prod_{p\mid l}(1-1/p)\) proves (8).

It follows that \(a\sum_{l\ge2}l s_l\le12\).
Thus the integer in (7) for \(W=2-H_J\) satisfies
\[
           0\le a\int (2-H_J)\,d\nu_n
                        \le4a\sum_{l>48}s_l
                        \le48/49<1 .
\]
This forces every \(b\in S\) to be the trace of a \(J\)-th root, proving the order restriction in (5).

<a id="weights"></a>
## The finite test and the boundary of the conclusion

The weights \(w_b\) in (5) are the probabilities in \(\nu_n\), so (6) is necessary by (7) and the upper crossing.
Conversely take the data in (5)–(6) with the stated class and multiplicity conditions.
The polynomials \(q\) and \(Q=\prod_{b\in S}(X-b)\) are monic integral by invariance under conjugation over \(\mathbb Q\) and integrality of the roots.
The polynomial
\[
                     U=Q-a\sum_{b\in S}w_b Q/(X-b)
\]
is integral because its coefficients are determined by multiplying \(Q\) by the Laurent series of \(1-aG_n\) at infinity and retaining the polynomial part.
This uses just the \(|S|\) moments in (6).
Now \(F=(q/Q)U\) is integral and its crossing to the right of \(S\) is at most two by (6).
All other roots are within the interval by (7).
For fixed \(a,S\), the \(|S|\) integer moments in (6) each have absolute value at most \(a2^j\), and the Vandermonde matrix is invertible.
This leaves only finitely many weights and proves the finite description.

The gap (3) concerns the **whole** integral lift.
By additivity of total logarithmic measure it applies to a factor carrying the whole measure when the omitted factors have zero measure.
It gives no positive lower bound for an arbitrary factor when the remaining part has positive measure.
There is no assertion that a general small-measure polynomial occurs in (1), even with factors of measure zero adjoined.
The scalar case and the unrestricted question therefore remain separate from this construction test.

## Assessment history

### Decision two-input-gap

| Field | Value |
| --- | --- |
| date | 2026-12-30T22:26 |
| status | proved |
| reason | I adopt (1)–(8) after the independent chain review R2967. I checked the reduction to rank one, the integer moment test at every fixed power, both crossings at the endpoints, the contribution of the omitted orders, and the converse for each admissible degree. For the attribution requested in R2967 I checked Smy08 p. 322, citing Kronecker [90], on the irreducible factors and used the recorded multiplicity qualification. The proof here uses the elementary finite set of powers directly. This excludes the two nonscalar integral inputs as a source of shrinking positive whole lifts. It leaves unrestricted factors with a complement of positive measure outside this conclusion. |

| Relation | Target | Scope |
| --- | --- | --- |
| statement | [C1003 v5](#statement) | Absolute separation of the spectral radius above two for integral sums, a gap for the entire integral reciprocal lift including scalar multiples, and the finite description at zero for sufficiently large degrees. |
| argument | [Reduction](#chain) | Simultaneous hypotheses through the growing exception estimate. |
| argument | [Exact support](#support) | One exceptional root and the impossibility of a shrinking exterior excess. |
| argument | [Orders](#catalogue) | Restriction of the support by the inverse endpoint moment. |
| argument | [Finite test](#weights) | Converse and finiteness of the weights. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#finite-free-definitions) | Input normalization and finite sum. |
| dependency | [MSS15](../audits/literature/MSS15/Yin_U001.md#mss15-u001) | Real-rootedness at the checked theorem statement. |
| dependency | [Den09](../audits/literature/Den09/Yin_U001.md#mahler-measure) | Total logarithmic measure and multiplicities. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#statement) | The concentration assertion. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#bounds) | Translation and bounded ranges. |
| dependency | [C1003 v3](Yin_C_G1003_v3.md#bounds) | Degree bound with at least two exceptional roots. |
| dependency | [C1003 v4](Yin_C_G1003_v4.md#statement) | Exclusion of a growing exceptional count. |
| dependency | [C1003 v3](Yin_C_G1003_v3.md#interlace) | Rank one formula and interlacing. |
| dependency | [C1003 v2](Yin_C_G1003_v2.md#integer) | Integral weak limits. |
| dependency | [C1003 v3](Yin_C_G1003_v3.md#support) | Integral moment test. |
| dependency | [Hun74](../audits/literature/Hun74/readme.md#primitive-products) | Integral factors. |
| dependency | [Mil22](../audits/literature/Mil22/Yin_U001.md#cyclotomic-degree) | Conjugacy of primitive roots. |
| support | [Smy08](../audits/literature/Smy08/Yin_U001.md#smy08-height-normalization) | Kronecker attribution on p. 322 with the unit-circle implication proved directly above. |
| support | [C1003 v3](Yin_C_G1003_v3.md#statement) | Earlier gap for fixed rank. |
| support | [C1003 v3](Yin_C_G1003_v3.md#lift) | Comparison with the reciprocal lift argument. |
| review | [R2967](../audits/reviews/Yin_R_G2967_v1.md#finding) | Independent assessment of the stated results, arguments and input interfaces. |

## Current assessment

[Selected decision](#decision-two-input-gap)
